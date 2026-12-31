---
type: Article Summary
title: How Uber Migrated 1.5 Million cores and 750 Petabytes of Datalake to the Cloud
description: Uber moved its 750 PB batch data lake to GCP by running two lakes as one namespace, with per-dataset replication
  and single write authority.
resource: https://www.uber.com/us/en/blog/uber-data-lake/
tags:
- architecture
- technology-architecture
- data-warehouse-lake-lakehouse
- replication-partitioning
- consistency-models
- etl-elt-pipeline
- cloud-deployment-models
- dry-run
- object-storage
- metadata-catalog
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-31T06:47:00-03:00'
sources:
- resource: https://www.uber.com/us/en/blog/uber-data-lake/
  title: How Uber Migrated 1.5 Million cores and 750 Petabytes of Datalake to the Cloud
  author: Kartik Bommepally, Vijay Mann, Abhi Khune
status: stable
source_url: https://www.uber.com/us/en/blog/uber-data-lake
source: Uber Engineering
source_type: blog
published: '2026-12-14'
domain: architecture
subdomain: technology-architecture
concepts:
- data-warehouse-lake-lakehouse
- replication-partitioning
- consistency-models
- etl-elt-pipeline
- cloud-deployment-models
- dry-run
- object-storage
- metadata-catalog
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/447baf74172d81b2bdd7c152c6a2555d
---

## 🎯 Core thesis
Uber moved its entire batch data lake to GCP by running the on-prem and cloud lakes as one namespace during the transition, deciding replication per dataset, and giving each dataset exactly one environment with write authority.

## 🧭 Why the author wrote it
Uber's batch data platform had to leave its on-prem Hadoop zones one zone at a time, under a fixed cloud budget and a limited network link, while production kept running. The article argues that the migration was less a data copy than a three-year exercise in running two data lakes as one. If that is right, a hybrid period can be managed safely without rewriting every workload.

## Introduction
The article is the first in a series and introduces the architecture, the consistency mechanisms and the storage abstractions that made the hybrid data lake work. Uber migrated its batch data lake from on-prem Apache Hadoop to Google Cloud Platform (GCP): 750 PB of data and 1.5 million cores of compute, over three years. The last on-prem zones were decommissioned in November 2026, which completed the migration. The work ran zone by zone across 7 on-prem zones, under a fixed cloud budget and a constrained network link, with production workloads running throughout.

Figure 1 (migration ramp) shows the progress in steps: 10% in December 2023 (zone 1), 30% in late 2024 (zones 2 and 3 decommissioned in December 2024), 50% in June 2025 (zone 4), 75% in July 2026 (zone 5), 90% in October 2026 (zone 6) and 100% in November 2026 (zone 7). It shows three states. Before 2023 was the on-prem lake (HDFS, Kerberos). From 2023 to 2026 was the hybrid lake (HDFS plus GCS, Kerberos plus GCP IAM). From November 2026 is the cloud lake (GCS, GCP IAM). Spark, Presto, YARN and Kubernetes stayed in every state.

### Migration Context
Uber's batch data stack moved from on-prem zones to GCP as a multi-year program. The article calls the program "Cloudlake migration" and the hybrid platform that ran during it "Cloudlake". Compute moved to cloud zones and storage moved from HDFS to GCS. The goal was to make that move invisible to the platform's users, and yearly migration targets had to be met within four constraints:

| Constraint | Description | How we met it |
|---|---|---|
| On-prem zone decommission alignment | Every workload and dataset in a zone had to move before that zone's decommission date | Zone level migration planning, with compute resource pools as the unit of planning |
| Cloud capacity budget | On-prem and cloud could run in parallel only within an approved budget, so over-provisioning was not an option | Selective replication, and planning that minimized data and pools duplicated across environments |
| Network capacity | Bandwidth between on-prem and cloud was limited | Per dataset replication decisions, bandwidth caps in planning, and auto-moving the most I/O heavy pipelines to the cloud |
| No impact to production with zero downtime | Workloads stayed available and correct, with only bounded data delay | One namespace across both environments, a single write primary per dataset, the Routability Service, freshness-based scheduling, storage abstractions, and batch hand-overs with rollback |

Table 1: Constraints to batch data stack migration.

### Hybrid Data Lake: Architecture
Each zone decommission reclaimed all of that zone's physical resources. The unit of migration was a compute resource pool (a YARN queue or a Kubernetes cluster), because capacity, quota and ownership are assigned at that level. Pools map to teams, but data follows lineage, the dependency graph of which pipelines produce and consume each dataset. Moving a pool split producers and consumers across environments, and widely consumed datasets had consumers in nearly every pool.

The result was two coexisting data lakes, on-prem and cloud, each authoritative for part of the namespace. Cloud datasets were not just replication targets, since workloads natively produced new data there. Dependencies crossed the boundary in both directions: on-prem jobs read cloud datasets and cloud jobs read on-prem datasets.

Each such dependency could be served remotely, which consumes cross-provider bandwidth on every read, or from a local replica, which consumes bandwidth on every change and costs duplicate storage plus the work of keeping copies consistent. "Remote" here means across providers, not regions, because the on-prem and cloud zones sat in the same geographic region. The trade-off came down to bytes read across the boundary against bytes changed. A dataset read by hundreds of pipelines and rarely changed justified a replica. A large dataset rewritten every hour but read only a few times a day was cheaper to read remotely.

Cloudlake made that choice per dataset and hid the outcome behind a single logical namespace. Spark and Presto queried tables by name, and a table's data could sit on-prem, in GCP or in both without the query changing. Two properties made this work: a namespace spanning both environments, so a table written in one was resolvable and readable from the other, and a policy that decided per dataset whether a second copy was justified.

#### Unified Metadata
Two federated Hive Metastores (HMS), one on-prem and one in the cloud, managed table metadata across the unified namespace. When a workload needed a dataset in the other environment, HMS federation resolved its location transparently, without exposing the physical placement to the job. Replication across environments was managed by HiveSync, which incrementally synced datasets across the on-prem and cloud boundary. Replication was asynchronous and eventually converged, and a reconciliation service caught missed changes. Figure 2 shows three example tables (T_1 replicated, T_2 on-prem only, T_3 cloud only).

### Selective Replication
Full replicas everywhere were never an option, because on-prem capacity shrank with every zone decommissioned. The choice between a local copy and a remote read was made per dataset, based on its access pattern. The decision also weighed available network capacity against storage cost and the consistency overhead that replication introduces. The article points to a separate I/O observability blog for how access patterns are measured at this scale. For the later zones, these decisions came from an offline optimization model built on the ideas in the Moirai paper on placing data and compute in hybrid clouds.

The selective approach produced three data placement patterns:

- **Replicated (T_1 in Figure 2):** the dataset exists in both environments. One copy is the primary, which is actively written to, and the other is the secondary, which is incrementally replicated. Workloads in either environment can read the local copy, subject to freshness constraints.
- **Cloud only (T_3 in Figure 2):** the dataset exists only in GCS. This is the end state. As HDFS capacity was wound down, this category grew with every zone decommissioned until cloud held every dataset. On-prem workloads read these datasets across the boundary through federated HMS resolution.
- **On-prem only (T_2 in Figure 2):** the dataset exists only on-prem and has not been migrated yet. Cloud workloads read it across the boundary until it is migrated or replicated. This category shrank to zero as the last zones were decommissioned.

The mix shifted every quarter. Replicated data grew from under 10% in Q2 2023 to nearly half by Q2 2024, peaking at 54% in early 2025. Cloud-only data then took over, reaching about 70% by Q2 2025 and over 85% by Q2 2026. By Q4 2026 the entire data lake was in the cloud.

Figure 4 (data distribution) matches this: the replicated share peaks at about 54% in Q1 2025.

#### Enforcing Write Consistency
For every dataset, exactly one environment holds write authority: the primary. No other environment may write to it, whether that environment holds a secondary, incrementally synced copy or no copy at all. This is a correctness requirement. Writes landing anywhere other than the primary would create concurrent updates that cannot be cleanly reconciled at scale, so writes are allowed only on each dataset's primary side and blocked everywhere else. The consistency mechanisms below are built on this rule.

Figure 5 (writes) shows the rule in practice. T_1 (replicated) and T_2 (on-prem only) have their primary on-prem, so inserts are allowed on-prem and blocked on GCP. T_3 (cloud only) has its primary on GCP, so inserts are allowed there and blocked on-prem.

#### Non-Linear Migration Ordering
The conventional model for migrating a data platform follows the dependency graph, either bottom-up (leaf consumers first, then source tables) or top-down (source datasets first, letting downstream workloads follow). Both are intuitive because data crosses the boundary in only one direction. The Uber migration did not follow this model. It moved in a non-linear order that cut across the dependency graph instead of traversing it, because of how compute capacity is organized and released.

Each on-prem zone hosted compute pools that had to be fully evacuated before the zone could be decommissioned. A pool's workloads are spread across many parts of the dependency graph, so following the graph would not guarantee that a pool's workloads migrated together. That would leave pools partially evacuated indefinitely, and a partially evacuated pool cannot be decommissioned. Pools are sized for peak load, and batch workloads peak at different times of day, so moving half of a pool's workloads does not free half its capacity. Shrinking a pool early risks capacity failures for the workloads left behind.

Migration also followed team and business-unit boundaries. Teams migrated their workloads and datasets together, whatever their position in the graph. This was operationally pragmatic and further decoupled migration order from lineage. The result was that at any point a workload could depend on datasets in different environments, some on-prem, some in cloud and some replicated across both. The split was expected and by design.

#### Consistency Model
Replication was asynchronous and incremental, so the system did not offer read-after-write semantics across environments. A workload reading a secondary copy could see a state behind the primary. The model was therefore differentiated by workload. Ad hoc and interactive reads tolerated bounded staleness and could be served from whichever environment held a copy within acceptable freshness bounds. Scheduled ETL pipelines could not, because a pipeline's output is the input of downstream pipelines, so running against a lagging replica spreads the error through the graph.

Three mechanisms implemented this. The first two governed reads, differing by whether a local copy existed. The third governed when scheduled pipelines could start.

- **Routability Service (datasets replicated in both environments):** the service tracked each dataset's health in each environment, based on replication lag relative to the primary. The compute scheduler used it to place a query where every source dataset it reads is healthy. If no environment qualified, the query still ran on an available copy and the user saw a data freshness warning. Among eligible environments, placement could still follow compute availability, so freshness acted as a bound rather than forcing every query onto the most current copy. This mattered most for the most popular datasets, since compute was split across environments by design. Sending every query on them to the side holding the primary would have overloaded that side while capacity on the other went unused.
- **Federated remote reads (datasets with no local copy):** the Hive Metastores in both environments formed a federated namespace. A table without a local copy was still resolvable, and the read crossed the network boundary without any change to the job. As on-prem zones were decommissioned, more datasets existed only in the cloud, so remote reads became structural rather than occasional. The network link therefore had to be managed continuously. The team monitored link utilization closely and reactively auto-moved the most I/O-heavy pipelines to the cloud, so most heavy reads stayed local.
- **Freshness-based scheduling (scheduled ETL pipelines):** before a pipeline started, the scheduler checked the health of its upstream datasets. If they were still catching up, the run was held and re-checked, then released once the upstreams were healthy or after a bounded delay, so no pipeline waited indefinitely. Eligibility was configurable, and very high-frequency pipelines were exempt. The cost was a short, bounded delay in exchange for fresh output.

Together these let production keep running. No query was rewritten, no pipeline read data behind its upstream without first being held back, and the only visible cost was a short delay on some runs. The remaining task was to make the storage layer invisible to workloads, now that the data sat on GCS rather than HDFS.

> ❌ **Anti-pattern: migrating along the dependency graph.** It looks like moving workloads bottom-up or top-down along lineage. **Why people do it:** it is the intuitive model, since data crosses the boundary in one direction. **Consequence:** pools stay partially evacuated, so zones cannot be decommissioned. **Fix:** migrate by compute pool and team, and accept a dependency graph split across environments.

> ❌ **Anti-pattern: full replicas everywhere.** It looks like copying every dataset to both environments. **Why people do it:** it makes every read local and simple. **Consequence:** the article says it was never an option, because on-prem capacity shrank with every zone and cloud capacity was budgeted. **Fix:** decide per dataset, using access pattern, network capacity, storage cost and consistency overhead.

> ❌ **Anti-pattern: letting every query hit the primary side.** It looks like routing all reads on popular datasets to the environment holding the primary. **Why people do it:** the primary is the most current copy. **Consequence:** that side is overloaded while capacity on the other side goes unused. **Fix:** treat freshness as a bound and let placement follow compute availability among healthy copies.

### Making GCS Transparent to Existing Workloads
The consistency mechanisms assumed that once a workload was routed to the right data, it could read or write it without issue. That assumption needed significant engineering. HDFS and GCS have meaningfully different object models, write semantics and path conventions. Thousands of existing pipelines and tools were built on HDFS assumptions and hardcoded paths accumulated over years. Simply pointing them at GCS would have broken many of them in subtle ways. Rather than updating each pipeline, the team built storage abstractions that closed the semantic gap at the platform level.

#### Spark Write Semantics: Optimized Committers
Spark's default write path on HDFS relies on atomic directory renames to commit job output. For GCS, Spark moved onto an optimized file committer that coordinates output commits through a manifest instead of a directory-tree rename, which preserves the commit semantics pipelines depend on. The team is now adopting Google's native object move API to remove the remaining copy overhead.

#### GCS Connector Enhancements
The connector between compute frameworks and GCS was extended with networking improvements, particularly around Private Service Connect (PSC) endpoints. These route GCS traffic through Google's private network rather than the public internet.

#### Hardcoded Path Translation
Many scripts and pipeline configurations referenced HDFS paths directly, of the form hdfs://namenode/path/to/data, baked into job configs, scheduler definitions and tooling. The team registered a proxy FileSystem that intercepts every HDFS path reference at runtime, resolves the matching GCS location from the Path Translation Service (PTS), a dedicated mapping service, and rewrites the path transparently. The security model that bridges HDFS Kerberos authentication with GCS IAM, including token exchange, is covered in a separate Uber post on securing Hadoop data lakes on GCS.

### Moving Workloads: Planning and Migrating in Batches
Each zone had targets for how much storage and compute had to be freed by its decommission date. Deciding which pools, pipelines and datasets to move was a planning problem, solved with a mixed integer linear programming (MILP) formulation of each zone's migration, built on the Moirai ideas. Each workload, pool and dataset could be placed on-prem, in the cloud or, where supported, in both. The hybrid lake's rules became hard constraints: workloads had to run where their pools were available, and datasets had to be writable where their writers ran. Cross-environment reads consumed finite bandwidth, so the model capped traffic in both directions throughout the day while meeting each zone's reduction targets, and it minimized the data and pools duplicated across environments. The solver produced a migration plan for the whole zone.

The plan said where everything should end up, but moving workloads needed a different approach. Because each dataset had one authoritative writing environment, pipelines sharing output datasets had to migrate together, even when they belonged to different pools. The pool stayed the unit of planning, but the unit of each move became a batch of pipelines. Starting from one pipeline, the team identified its output datasets (including those referenced through symlinks), then recursively found other pipelines writing to those datasets until none were left. The result was a self-contained batch that could migrate safely as a unit.

A dedicated migration orchestrator handled each batch. It first validated the batch with a dry run that changed no state. Then datasets were replicated to the cloud, pipelines were paused on-prem between scheduled runs and allowed to drain, write authority moved to the cloud, and pipelines resumed there. After the first successful cloud run, the cloud copies became authoritative and replication reversed from cloud to on-prem, keeping remaining on-prem consumers current. If the hand-over failed partway, the batch was rolled back, so it was never left half migrated. Consumers changed nothing. They kept reading the same table names, served from a local replica or through a remote read, and the next scheduled run of each migrated pipeline simply started in the cloud. For a pipeline owner, a move meant a pause between two scheduled runs rather than an outage.

## Conclusion
Moving 750 PB and 1.5 million cores was less a data copy than a three-year exercise in running two data lakes as one. Zones were decommissioned on their own schedule, so the platform had to tolerate a dependency graph split arbitrarily across on-prem and cloud. A federated namespace, selective replication and a single write primary per dataset made the split safe. The Routability Service, federated remote reads and freshness-based scheduling made eventual consistency workable. The storage abstractions (optimized Spark committers, the GCS connector and the Path Translation Service) let existing workloads move largely unmodified. Zone-level planning decided which pools, pipelines and datasets moved within network limits, and batch migration meant no dataset was written from two environments at once.

Operationally the approach held. Individual updates replicated between on-prem and cloud with P90 lag under two minutes in both directions. Pipelines waiting on complete input started within an hour in four out of five cases. About 99% of migrated pipelines moved without any change from their owners. With the last on-prem zones decommissioned, the hybrid lake has done its job. The article is part of a series on Uber's large-scale infrastructure, and it points to related posts on modernizing the data infrastructure with GCP and on data mesh.

### Acknowledgments
The article thanks the many Uber teams and Google Cloud partners involved.

## 🧠 Mental models
### One namespace, two physical homes
**The model:** a table keeps one logical name that queries use, while its data can live on-prem, in GCP or in both. The location can change without the query changing.
**How to apply it:** during any migration, separate the name and contract that consumers depend on from the physical location, which may move later.

### Move the unit that capacity is bound to
**The model:** the unit of migration is the unit that frees capacity when it finishes. Here that was the compute pool, not the dependency graph, because a half-evacuated pool releases nothing.
**How to apply it:** before choosing a migration order, ask what a finished move releases. Plan around that unit, then move work in batches that keep each dataset's writers together.

### Replicate by bytes, not by habit
**The model:** whether to copy a dataset or read it remotely depends on bytes read across the boundary against bytes changed. Heavily read, rarely changed data justifies a replica. Large, frequently rewritten data read a few times a day is cheaper to read remotely.
**How to apply it:** measure access patterns per dataset and decide per dataset, not per platform.

## 🔑 Key takeaways
- The migration moved 750 PB and 1.5 million cores over three years, zone by zone, with production running throughout and the last on-prem zone decommissioned in November 2026.
- Each dataset had exactly one primary environment allowed to write it, which the article calls a correctness requirement, because concurrent updates cannot be reconciled cleanly at this scale.
- Replication was per dataset: a replica when bytes read across the boundary exceed bytes changed, remote reads otherwise.
- Consistency was workload-differentiated: ad hoc reads tolerated bounded staleness, while scheduled ETL was held until its upstream datasets were healthy or a bounded delay expired.
- Migration ran in a non-linear order by compute pool and team, because a pool frees no capacity until it is fully evacuated.
- Pipelines migrated in self-contained batches with a dry run, a paused hand-over, rollback on failure, and a reversed replication path afterwards.
- Storage abstractions, not per-pipeline rewrites, carried most workloads over: about 99% of migrated pipelines moved without owner changes.

## 🏗️ Architecture lens
| Aspect | In this article |
|---|---|
| TOGAF domains | Technology (HDFS and GCS, compute pools, the cross-environment network link, PSC endpoints) and Data (datasets, metadata, lineage, replication and write authority) are central. Application covers Spark, Presto, the scheduler, the Routability Service and the migration orchestrator. Business is touched only indirectly, through team and business-unit boundaries shaping migration order. |
| Scope | Segment or capability: the batch data platform. It is larger than one project and spans many teams, but it is not the whole enterprise. |
| Stakeholders and concerns | Pipeline owners (a pause between runs, ideally no change), downstream consumers (same table names), the platform team (correctness and reproducibility), capacity and budget owners (a fixed cloud budget and zone decommission dates), and network operations (a limited, shared link). These concerns are stated or clearly implied. |
| Frameworks and notations | None named. The article cites the Moirai paper on data and compute placement, which is an optimization method rather than an architecture framework. TOGAF is not mentioned. |

### Decisions and trade-offs
- **Remote read or local replica, per dataset:** the options are cross-provider reads on every read or replicas that cost storage and consistency work. The author chose per dataset, decided by bytes read against bytes changed, at the cost of a policy and continuous link monitoring.
- **One write primary per dataset:** the option is concurrent writes in both environments with reconciliation later. The author chose a single writer and blocked writes elsewhere, at the cost of writes being unavailable on the non-primary side.
- **Non-linear migration order by pool and team:** the option is dependency-graph order, bottom-up or top-down. The author chose pool and team order because pools free capacity only when fully evacuated, at the cost of a dependency graph split across environments.
- **Eventual consistency with three mechanisms:** the options were strong cross-environment consistency or accepting staleness. The author chose bounded staleness through the Routability Service, federated remote reads and freshness-based scheduling, at the cost of staleness for ad hoc reads and delays for some scheduled runs.
- **Proxy path translation instead of pipeline rewrites:** the option was updating each HDFS-hardcoded pipeline. The author chose a runtime proxy filesystem backed by a mapping service, at the cost of a new runtime dependency on PTS for every path reference.
- **Batch hand-over with dry run and rollback:** the option was moving pipelines one at a time without a validation step. The author chose batches, validated first and rolled back on failure, at the cost of a pause between scheduled runs for every pipeline in the batch.
- **Optimized committer now, native object move next:** the article says the team is adopting Google's native object move API to remove the remaining copy overhead, which implies the current committer still carries some copy cost.

### Foundations it rests on
- [Architecture domain](/foundations/architecture-domain.md) — The article uses the four-domain split implicitly: its Data and Technology material is far more detailed than its Business material.
- [Data Architecture](/foundations/data-architecture.md) — The article applies this to a hybrid lake, where datasets have locations, lineage, replicas and one write authority; the working definition describes a single enterprise's data assets, so this is a stretch to a multi-environment platform.
- [Technology Architecture](/foundations/technology-architecture.md) — Used for the HDFS-to-GCS storage stack, compute pools, network link and PSC endpoints, which are the technology services and components the migration had to keep consistent.
- [Solution Architecture](/foundations/solution-architecture.md) — The article's program is multi-year and spans teams, which is wider than the working definition's single project or release scope, so this is a stretch in scope.
- [Architecture](/foundations/architecture.md) — The hybrid lake is an architecture in the working sense: its elements, relationships and design principles (one namespace, one write primary) govern how it evolves.

## 🏛️ For Kenji
_This is an interpretation, not the author's._ The article is a close case study of a hybrid platform in which the migration plan is shaped by capacity release rather than by lineage, which is a useful lesson for any architect planning a multi-year move. It maps to MBA disciplines such as operations and programme management: a fixed budget, a decommission schedule and a zero-downtime constraint, all handled by batching and rollback. The question it raises is this: where else in your architecture work does the unit that releases capacity differ from the unit that carries the dependencies, and who decides which one governs the order of change?

## 📚 Reading plan
### From the article
- [HiveSync: building Uber's data lake batch data replication](https://www.uber.com/in/en/blog/building-ubers-data-lake-batch-data-replication-using-hivesync/) — The mechanics of the incremental, cross-environment replication the article relies on.
- [Moirai: Optimizing Placement of Data and Compute in Hybrid Clouds](https://dl.acm.org/doi/10.1145/3731569.3764802) — The paper behind the offline placement model that decided which datasets to replicate.
- [Enabling Security for Hadoop Data Lake on Google Cloud Storage](https://www.uber.com/in/en/blog/securing-hadoop-on-gcp/) — How Kerberos credentials are bridged to GCP IAM during the hybrid period.
- [Modernizing Uber's Data Infrastructure with GCP](https://www.uber.com/in/en/blog/modernizing-ubers-data-infrastructure-with-gcp/) — The broader context for why the platform moved.
- [Data Mesh at Uber](https://www.uber.com/in/en/blog/datamesh/) — The organizational model that the data platform sits within.
### To go further
- I/O observability for Uber's petabyte-scale data lake — the article's cited blog on how access patterns are measured, which drives the per-dataset replication decisions. The link in the extracted article is malformed, so search by title.
- Hybrid cloud data placement as an optimization problem — the MILP framing used to plan zone migrations, useful for judging when a solver is worth the cost.
- Strangler fig migration — the gradual, route-by-route replacement pattern that the batch hand-over resembles.

## 🔗 Concepts
- [Data warehouse, data lake and lakehouse](/concepts/data/data-warehouse-lake-lakehouse.md)
- [Replication and partitioning (sharding)](/concepts/backend-systems/replication-partitioning.md)
- [Consistency models](/concepts/backend-systems/consistency-models.md)
- [ETL / ELT and data pipeline](/concepts/data/etl-elt-pipeline.md)
- [Deployment models (public, private, hybrid)](/concepts/cloud-infra/cloud-deployment-models.md)
- [Dry run](/concepts/software-engineering/dry-run.md)
- [Object storage](/concepts/cloud-infra/object-storage.md)
- [Metadata and data catalog](/concepts/data/metadata-catalog.md)
