---
type: Narration
title: How Uber Migrated 1.5 Million cores and 750 Petabytes of Datalake to the Cloud
description: Audio episode (about 7 minutes) on the note "How Uber Migrated 1.5 Million cores and 750 Petabytes of Datalake to the Cloud".
narrates: /notes/architecture/2026-12-31-how-uber-migrated-1-5-million-cores-and-750-petabytes-of-dat.md
lang: en
order: 1
est_minutes: 7
style: dialogue
notion_url: https://app.notion.com/p/447baf74172d81b2bdd7c152c6a2555d
---
A: {Upbeat, curious, leaning in} Today's topic is how Uber moved its entire batch data lake to Google Cloud. The source is Uber Engineering, written by Kartik Bommepally, Vijay Mann and Abhi Khune, published in mid-December. <short pause> So why should an architect care?

B: {Calm, confident explanation with natural pauses} Because it's a hybrid period at a scale most of us will never touch. Seven hundred and fifty petabytes and one and a half million cores, moved over three years, with production running the whole time.

A: {Half laughing} Three years of running two data lakes at once. <short pause> That's either a nightmare or a masterclass.

B: {Amused, relaxed} |Mm-hmm.| Probably both. Most of us have lived some version of that in-between state.

A: {Curious, settling in} Okay. So what's the big idea?

B: {Calm, confident explanation with natural pauses} Uber didn't just copy data across. They ran the on-prem lake and the cloud lake as one namespace during the transition, decided replication dataset by dataset, and gave each dataset exactly one environment with write authority. <short pause> That's the thesis.

A: {Thoughtful} So, less a data copy, more running two lakes as one. Right?

B: {Warm, matter-of-fact} Exactly.

A: {Curious, leaning in} Quick detour: what's a data lake, compared with a warehouse?

B: {Calm, explaining} A data lake keeps raw data of any format, cheaply, in object storage. Object storage holds data as named objects in flat buckets, not as files in folders. A warehouse holds cleaned, structured data built for analysis. Uber's lake sat on the Hadoop Distributed File System, HDFS.

A: {Upbeat} Let's take the ideas in the note's order. First, what did they actually move?

B: {Calm, explaining} Compute resource pools, which are YARN queues or Kubernetes clusters. Capacity, quota and ownership are assigned at that level, so the pool is the unit that frees hardware. Each on-prem zone had to be fully evacuated before it could be switched off. <short pause> A half-moved pool releases nothing.

A: {Puzzled} Why not follow the dependency graph, consumers first or sources first?

B: {Patient, explaining} That's the intuitive model, and most people reach for it. But a pool's workloads are spread across the whole graph. Batch jobs also peak at different times of day, so moving half a pool's jobs doesn't free half its capacity.

A: {Curious} Lineage being the map of which pipelines produce and consume each dataset?

B: {Calm} |Right.| Exactly. Teams moved their own workloads and datasets together, so the graph ended up split across both environments. The article says that was expected, and by design.

A: {Surprised, half laughing} Split by design. Okay.

A: {Upbeat} Second idea: the data itself. Did everything get copied?

B: {Calm, explaining} No. Full replicas everywhere were never an option, because on-prem capacity shrank with every zone. Each dataset got its own decision. Take a dataset read by hundreds of pipelines and rarely changed. That justifies a local replica. Huge datasets rewritten hourly but read a few times a day are cheaper to read across the boundary. <short pause> The rule is bytes read across the boundary against bytes changed.

A: {Curious} And the people querying just see one table name?

B: {Calm, explaining} Yes. The query engines, Spark and Presto, ask for tables by name. Two federated Hive Metastores, one on each side, hold the table metadata and resolve where the data actually lives. Quick detour: metadata is data about data, such as what a dataset contains and where it sits.

A: {Serious, leaning in} This is the part I'd put on a whiteboard. One write primary per dataset.

B: {Firm, calm} Exactly one environment may write to each dataset. Secondary copies are synced incrementally, and nobody else may write. <short pause> The article calls it a correctness requirement, because concurrent writes at that scale can't be reconciled cleanly.

A: {Thoughtful} So one table's primary might be on-prem, while another's is in the cloud.

B: {Calm} |Mm-hmm.| Yes. Writes are allowed on the primary side and blocked everywhere else.

A: {Curious} Replication is asynchronous, though. What about reads?

B: {Calm, explaining} Right, so there's no read-after-write guarantee across environments. Someone reading a secondary can see a state behind the primary. The answer was to differentiate by workload. Quick detour: eventual consistency means copies converge once writes stop, but until then they can disagree.

A: {Thoughtful} So ad hoc queries accept some staleness.

B: {Calm} Yes. Scheduled ETL can't. ETL, extract, transform and load, is a pipeline that moves and reshapes data on a schedule. Its output feeds downstream pipelines, so running against a lagging copy spreads the error through the graph. <short pause> Three mechanisms handled that.

A: {Upbeat} Name them.

B: {Calm, explaining} The Routability Service tracks each dataset's health in each environment, based on lag behind the primary, and places queries where their sources are healthy. Federated remote reads let a table with no local copy still resolve across the boundary. And freshness-based scheduling holds a pipeline until its upstream datasets catch up, with a bounded delay so nothing waits forever.

A: {Surprised} Holds the pipeline?

B: {Calm} |Oh.| Yes. The cost is a short, bounded delay in exchange for fresh output. Very high-frequency pipelines were exempt.

A: {Upbeat, curious} Where does this show up in a system an architect designs?

B: {Calm, explaining} Anywhere you run two environments through a transition, or spread data across providers. The network link was limited, so the team watched utilization closely and moved the most input-output heavy pipelines to the cloud. That kept most heavy reads local.

A: {Serious} Okay, the watch-outs.

B: {Firm, calm} Three stand out. Migrating along the dependency graph, which leaves zones stuck. Full replicas everywhere, which blows the budget. And sending every query on a popular dataset to the primary, which overloads one side while the other sits idle.

A: {Thoughtful} And the fixes?

B: {Calm} Migrate by pool and team. Decide replication per dataset. Treat freshness as a bound, so queries follow spare compute among healthy copies.

A: {Curious} And the move itself?

B: {Calm, explaining} In batches. The migration orchestrator first runs a dry run, which changes no state and only validates the batch. Then it replicates the datasets, pauses pipelines between scheduled runs, moves write authority, and resumes them in the cloud. If the hand-over fails partway, the batch rolls back. <short pause> For a pipeline owner, that's a pause between two runs, not an outage.

A: {Surprised, half laughing} Dry run meaning planning only, with no writes?

B: {Calm} Right. Estimate before you commit.

A: {Warm, reflective} <long pause> Quick recap. Uber moved 750 petabytes and 1.5 million cores by running two lakes as one. One write primary per dataset kept writes correct, while bounded staleness kept production working. Batches with dry runs and rollback made each move safe. <short pause> Two questions to think about, Kenji. What does the one write primary rule protect against? And which of the three consistency mechanisms would you reach for first in a platform you design?
