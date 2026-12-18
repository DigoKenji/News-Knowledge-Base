---
type: Article Summary
title: How Meltwater boosted Elasticsearch performance with AWS Graviton4
description: Meltwater moved its Elasticsearch warm tier from I3en to Graviton4 I8ge instances, cutting nodes 13 percent with
  zero code changes.
resource: https://aws.amazon.com/blogs/architecture/how-meltwater-boosted-elasticsearch-performance-with-aws-graviton4/
tags:
- cloud-infra
- scalability
- latency-throughput
- object-storage
- availability-reliability
- cloud-computing
- finops
- tiered-storage
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-18T06:47:00-03:00'
sources:
- resource: https://aws.amazon.com/blogs/architecture/how-meltwater-boosted-elasticsearch-performance-with-aws-graviton4/
  title: How Meltwater boosted Elasticsearch performance with AWS Graviton4
  author: AWS Architecture Blog
status: stable
source_url: https://aws.amazon.com/blogs/architecture/how-meltwater-boosted-elasticsearch-performance-with-aws-graviton4/
source: AWS Architecture
source_type: blog
published: '2026-12-07'
domain: cloud-infra
concepts:
- scalability
- latency-throughput
- object-storage
- availability-reliability
- cloud-computing
- finops
- tiered-storage
selected_by: theme
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/43abaf74172d81e68ffac0a4c2a8bd5c
---

## 🎯 Core thesis
Moving Meltwater's largest Elasticsearch tier from I3en to Graviton4-based I8ge instances improved search, indexing and analytics performance and cut the node count by 13 percent, with no application code changes.

## 🧭 Why the author wrote it
Meltwater's warm tier, the largest and most resource-intensive part of a cluster of more than 300 nodes, was running on aging Intel-based I3en instances that were overloaded by growing data and search volume. The article describes how the team moved that tier to Graviton4 hardware as an infrastructure-only change, and what it gained. If the thesis holds, a JVM-based search cluster can get a large gain in performance and efficiency from a hardware generation change alone.

## Introduction
Meltwater began evaluating AWS Graviton4-based Amazon EC2 instances in early 2025, as the next step in a multi-year Graviton adoption journey. By early 2026 the migration of the warm storage tier was complete. The platform is a self-managed Elasticsearch cluster of more than 300 nodes in the AWS Europe (Ireland) Region. It ingests billions of new documents a day from more than 250,000 sources and serves millions of search requests. The I3en instances in the warm tier were showing signs of overload, and keeping sub-second search latency was getting harder on that hardware. The team evaluated Amazon EC2 I8ge instances as the replacement: storage-optimized instances powered by Graviton4 processors and equipped with 3rd generation AWS Nitro SSDs.

> 🔎 Added context: AWS Graviton is AWS's family of Arm-based processors. The article's "Arm64 transition" refers to moving the workload from x86 to this architecture.

## About Meltwater
Meltwater is presented as a media intelligence company. It covers online news, social media, broadcast and print, and serves over 27,000 customers worldwide with real-time insights. The article stresses that the search tier is the part end users feel directly, which is why the warm tier was chosen as the migration target.

## Background: Meltwater's Elasticsearch architecture
The cluster is split into four tiers, each tuned for a different access pattern.

### Hot tier
The hot tier handles real-time indexing and the most latency-sensitive queries, on compute-optimized instances with local NVMe storage. It has changed several times: C6gd, then C7gd, then M7gd (when the team needed more RAM), then I8g (while M8gd was not yet generally available in Ireland), and most recently M8gd, generally available in Ireland since March 2026. The article shows that the tier's hardware moved through several Graviton generations.

### Warm tier
The warm tier stores the bulk of searchable data. It serves most daily search volume and has the largest instance count. It previously ran on 204 I3en instances, a generation first launched in 2019. Meltwater started 2025 with 165 I3en.6xlarge nodes and had to scale up to 204 during the year because search load kept rising.

### Cold tier
The cold tier holds older data that is queried less often. It has always run on Is4gen instances, which are Graviton-based, and never on Intel.

### Vector tier
The vector tier supports vector search workloads, including the cluster behind Meltwater's multi-turn agent. It runs on I8g instances.

The warm tier was the primary target for the Graviton4 migration because of its scale and its direct effect on end-user search performance.

## Why Graviton4
The team evaluated storage-optimized Graviton4 instances as the warm-tier replacement, based on three factors.

### Storage density and I/O throughput
I8ge gives a vCPU-to-storage ratio comparable to I3en, and its NVMe performance is significantly better because of the 3rd generation Nitro SSDs.

### Processor generation
Graviton4 improves per-vCPU compute over the I3en's Intel processors, which the article describes as seven years old.

### Operational compatibility
Meltwater's Elasticsearch deployment runs on Linux with no x86-specific dependencies, so the move to Arm64 was expected to be straightforward.

## Migration approach
The migration was executed in phases over several weeks.

> 🔎 Added context: the dated steps below run from August 2025 to March 2026. "Several weeks" describes the cutover phases, not the whole project, which included months of benchmarking and capacity waiting.

### Benchmarking
From August to December 2025, Meltwater ran I8ge instances in a dev environment against production-equivalent workloads. The benchmarks covered search, indexing and analytics.

### Capacity coordination
I8ge was not yet generally available in the Europe (Ireland) Region, so Meltwater worked with AWS to secure capacity reservations across several Availability Zones. Instances arrived in phases: a first batch in January 2026, then more in February and March 2026.

### Data migration over a weekend
In January 2026, over a single weekend, Meltwater decommissioned 136 I3en instances and added 120 I8ge instances. The warm tier went from 204 I3en to 68 I3en plus 120 I8ge. The weekend was chosen because traffic is lower, so the team could check cluster stability before weekday peak load returned.

### Incremental scale-out
From February to March 2026, as more I8ge capacity became available in a third Availability Zone, Meltwater added 60 more I8ge instances and terminated the remaining I3en nodes.

### Completion
In March 2026 the warm-tier migration finished with about 180 I8ge instances replacing the original 204 I3en. The article's summary is "fewer nodes serving the same data with improved performance." No application code changes were required, and the migration was purely infrastructure-level.

## Results
The migration produced measurable gains in performance, operational efficiency and cost. The subsections below follow the article's order.

## Performance

### Search and aggregation latency
Under peak load, the I8ge system kept median search time under 1 second, while the I3en system struggled to keep it under 5 seconds. The gap widens under stress, and the difference is largest at the median when load rises. Meltwater's workloads combine search with aggregations, so these numbers reflect the combined search-plus-aggregation performance end users see.

> Figure 1 (as captioned): the sum of search time across all warm-tier nodes. In November 2025 the tier had 204 I3en.6xlarge nodes. By April 2026 it had 180 I8ge.6xlarge nodes. Load fluctuated during the rollout and has grown steadily since January 2026, so the 180 nodes in April serve about 30 percent higher query volume while spending less combined search time than the 204 nodes did in December and early January.

### 95th percentile search latency
Comparing May 2026 (I8ge) with December 2025 (I3en), using a 6-month time shift, the worst-case 95th percentile latency is significantly better on Graviton4.

> Figure 2 (as captioned): 95th percentile search latency in seconds. December 2025 (I3en era) is red and May 2026 (I8ge era) is yellow. The article notes this production view also includes the hot-tier change from I8g to M8gd, which helps short time-range queries.

### Controlled benchmark (July 2025)
Running the same load at the same time against 2 I3en nodes and 2 I8ge nodes, the I8ge median latency was consistently lower. This is the cleanest comparison in the article because it avoids the hot-tier variable.

> Figure 3 (as captioned): median search latency under identical load, 2 I3en nodes (red) against 2 I8ge nodes (yellow), from July 2025.

### Query throughput
An I8ge.6xlarge handles more than 100 percent higher queries per second than an I3en.6xlarge, while still delivering better median and 95th percentile latency.

### Indexing throughput
Documents indexed per second per core increased by 100 percent.

### Overall characterization
The article summarizes the warm tier as more than 2x the performance of I3en across search, indexing and analytics.

### Vector tier (M7gd to I8g)
The vector cluster went from 35 M7gd.16xlarge instances to 30 I8g.8xlarge instances. That gave a 33 percent cost reduction. The I8g disks are 4x the size of an equivalently sized M7gd, which made filters and queries on body and ingress fields possible, and these depend on the extra local storage. That expanded the feature set for Meltwater's AI-powered search agents. 95th percentile latency for weekly queries is generally faster on I8g, with occasional spikes where I8g is slower because the smaller fleet has fewer total CPU cores.

### Cold-to-frozen tier (Is4gen to searchable snapshots on S3)
Meltwater decommissioned all Is4gen instances, about 100 nodes, and moved older data to Elastic's searchable snapshots feature backed by Amazon S3. Storage and compute are decoupled: older data lives on S3 and stays fully queryable. The article reports $500,000 in annual savings and says historical data remains searchable with acceptable latency for typical access patterns on older content.

> 🔎 Added context: a searchable snapshot is an Elasticsearch feature that stores index data in a snapshot repository, here S3, and can still query it without restoring it to local nodes.

## Operational efficiency

### Node reduction
180 I8ge instances replaced 204 I3en instances, a 13 percent node reduction, while keeping the same data capacity. That means fewer nodes to monitor, patch and replace.

> 🔎 Added context: 180 out of 204 is a reduction of about 11.8 percent by simple arithmetic. The article's 13 percent figure is reported here as written.

### Zero downtime
The migration had no service interruption. Data was rebalanced across the new nodes while the cluster kept serving production traffic.

### Zero code changes
The article reports no changes to Elasticsearch configuration, application code or deployment pipelines.

## Cost

### Warm-tier cost
The reduction from 204 to about 180 instances, combined with Graviton4's better price-performance, produced an 8 percent cost reduction for the warm tier.

### Savings Plans
I8g and I8ge reached general availability in the Europe (Ireland) Region in February 2026. AWS Savings Plans now apply to them, which the article presents as an extra cost optimization opportunity.

## Broader Graviton adoption at Meltwater
The warm-tier migration is part of a broader Graviton adoption strategy. The article ties infrastructure efficiency to business agility: it lets Meltwater scale its media intelligence platform while managing costs. Meltwater is also evaluating next-generation Graviton instances as they become available.

## Lessons learned

### Benchmark on representative workloads first
Meltwater ran I8ge against production-equivalent data and query patterns for several months before committing. That removed uncertainty from the decision.

> ❌ **Anti-pattern — committing to new hardware on spec sheets alone:** deciding on an instance type from its advertised specs before testing it on your own data and query patterns. **Why people do it:** the spec sheet looks like a safe bet. **Consequence:** the team cannot tell whether the gain holds for its workload. **Fix:** benchmark the candidate against production-equivalent workloads first, as Meltwater did.

> 🔎 Added context: the article does not describe this as an anti-pattern. It is inferred from the lesson's contrast between benchmarking and committing without it.

### Plan for regional instance availability
New instance types may not be available in every Region or Availability Zone at launch. Meltwater worked with AWS to coordinate capacity reservations ahead of general availability, which took lead time and planning.

> ❌ **Anti-pattern — assuming launch-day availability:** treating a new instance type as deployable everywhere on the day it is announced. **Why people do it:** it is a normal assumption for mature instance families. **Consequence:** the migration stalls waiting for capacity. **Fix:** secure capacity reservations early and plan for phased delivery, as Meltwater did.

> 🔎 Added context: this anti-pattern is inferred from the lesson, not stated as one by the author.

### Migrate in low-traffic windows
Running the bulk data move over a weekend let the team check cluster health before weekday peak traffic. The article presents this as a way to reduce risk.

### Fewer, more capable nodes simplify operations
The move from 204 to about 180 instances reduced the operational surface area. There are fewer nodes to monitor, patch and replace, with no loss of capacity or performance.

### Graviton migrations for Elasticsearch are infrastructure-only
Elasticsearch runs on the JVM, and Meltwater's deployment had no x86-specific dependencies, so the migration needed no code changes. The article says teams running similar JVM-based workloads can expect a comparable experience.

## Looking ahead
Meltwater will keep evaluating new AWS Graviton-based instance types as they become available. With the cold-tier transformation complete, the team is exploring Elastic's stateless architecture for future cluster designs. The article repeats that the cold-tier change saved $500,000 a year by replacing Is4gen nodes with S3-backed searchable snapshots.

The article closes this section with a quote from Karl Neyvaldt, Director of Search at Meltwater. The points that matter most in it:

### Benchmarks exceeded expectations
Meltwater expected I8ge to be faster than I3en, but was "pleasantly surprised" by how much better it was in every aspect the team cares about. Once the benchmarks finished, the priority was securing enough I8ge capacity in the right Region as fast as possible.

### Demand growth during the wait
Meltwater launched popular features at the end of 2025, which raised system load. The team had to increase its estimate of how many I8ge instances it needed, by more than 30 percent, while it waited for them to arrive.

### Vendor support
The quote credits AWS enterprise support and the team's Technical Account Manager with making the transition faster and easier to plan.

## Conclusion
The article's conclusion repeats the core result: migrating the warm tier of an over-300-node Elasticsearch cluster from I3en to I8ge improved search, indexing and analytics performance and cut the total node count by 13 percent. The move needed no code changes and had zero downtime. The gains also helped Meltwater redesign the cold tier, which brought total annual savings to $500,000. Across all tiers, the total node count fell by 23 percent. The article's advice is that organizations running large-scale Elasticsearch or similar storage-intensive workloads can use Graviton4-based instances as a direct path to better performance and efficiency. It points readers to the AWS Graviton and storage-optimized Amazon EC2 instance type documentation.

## About the authors

### Zubin Thomas
Zubin is a Senior Technical Account Manager at AWS. He helps media and entertainment customers optimize the performance, cost and resilience of their workloads.

### Karl Neyvaldt
Karl is Director of Search at Meltwater. He leads the architecture and vision for a petabyte-scale, Elasticsearch-powered platform and works with a team of about 20 engineers.

### Helior Colorado
Helior is a Senior Solutions Architect at AWS. He helps customers design and build scalable, cost-efficient architectures.

## 🧠 Mental models

### Benchmark against production-shaped load
**The model:** a new instance type is a hypothesis about your workload, and only a test on representative data and query patterns can confirm it. The article's benchmarks ran for months against production-equivalent data.
**How to apply it:** before committing to a hardware change, reproduce your real query and indexing mix on the candidate and measure the median and tail latency under load.

### Weekend cutover for stateful clusters
**The model:** when moving data between nodes, schedule the bulk move in the lowest-traffic window, so the team can check stability before peak demand returns.
**How to apply it:** pick the quietest window, rehearse the rebalance, and set explicit health checks to confirm stability before the next peak.

### Decouple storage from compute for old data
**The model:** the article's cold-tier change moves older data to object storage while keeping it queryable, so you no longer pay for dense local storage to hold rarely queried data.
**How to apply it:** classify data by access frequency, and move the cold share to a cheaper store that the query layer can still reach.

## 🔑 Key takeaways
- Moving the warm tier from I3en to I8ge cut median search time under peak load from more than 5 seconds to under 1 second, according to the article.
- The warm-tier migration doubled indexing throughput per core and more than doubled query throughput per node, with no application code changes.
- The node count dropped 13 percent (204 to about 180) in the warm tier, with zero downtime, and the warm tier's cost fell 8 percent.
- Capacity planning was the hard part: instance availability by Region and Availability Zone, and demand growth of more than 30 percent during the wait, shaped the timeline.
- Moving the cold tier from Is4gen nodes to S3-backed searchable snapshots saved $500,000 a year while keeping old data queryable.
- Benchmark on production-equivalent workloads, migrate in a low-traffic window, and secure capacity before general availability.

## 🏛️ For Kenji
This is your interpretation, not the author's. In an architect's work, the transferable part is the sequence: benchmark on your own workload, reserve capacity early, and migrate in a low-traffic window, all of which can be written into a capacity and migration decision record. The question it raises is how you would know early that a hardware generation change will hold for your workload and not just for a controlled benchmark, which the article's own production results only partly answer.

## 📚 Reading plan
### From the article
- The article contains no hyperlinks. It names AWS Graviton and the storage-optimized Amazon EC2 instance types in its conclusion without URLs, so use those names to find the official pages.
### To go further
- AWS Graviton processors — to understand the Arm-based family this migration relies on.
- Storage-optimized Amazon EC2 instance types, including I8ge and I3en — to compare the storage and I/O options the article evaluated.
- Elastic searchable snapshots backed by Amazon S3 — to see how the cold tier keeps data queryable off local disks.

## 🔗 Concepts
- [Scalability (vertical and horizontal)](/concepts/backend-systems/scalability.md)
- [Latency, throughput and tail latency](/concepts/backend-systems/latency-throughput.md)
- [Object storage](/concepts/cloud-infra/object-storage.md)
- [Availability and reliability](/concepts/backend-systems/availability-reliability.md)
- [Cloud computing](/concepts/cloud-infra/cloud-computing.md)
- [FinOps and cloud cost](/concepts/cloud-infra/finops.md)
- [Tiered storage](/concepts/cloud-infra/tiered-storage.md)
