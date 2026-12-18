---
type: Narration
title: How Meltwater boosted Elasticsearch performance with AWS Graviton4
description: Audio episode (about 7 minutes) on the note "How Meltwater boosted Elasticsearch performance with AWS Graviton4".
narrates: /notes/cloud-infra/2026-12-18-how-meltwater-boosted-elasticsearch-performance-with-aws-gra.md
lang: en
order: 3
est_minutes: 7
style: dialogue
---
A: {Upbeat, curious, leaning in} Today's piece is "How Meltwater boosted Elasticsearch performance with AWS Graviton4," from the AWS Architecture Blog, published in early December. <short pause> Why should an architect care?

B: {Calm, confident} Because it's a clean case of a hardware change fixing a serious search problem. Meltwater runs a self-managed Elasticsearch cluster of more than three hundred nodes, and it moved its biggest tier to new instances without changing a line of application code.

A: {Surprised, half laughing} No code changes? On a cluster that size?

B: {Measured} That's the claim. <short pause> One caveat: AWS staff co-wrote it, so treat the numbers as the vendor's own account. |Mm-hmm.|

A: {Curious, leaning in} Got it. So what's the big idea?

B: {Calm, explaining with natural pauses} Moving the largest tier from older Intel-based I3en instances to Graviton4-based I8ge instances improved search, indexing and analytics, and cut the node count by thirteen percent. <short pause> Same data, fewer machines, faster searches.

A: {Gentle, checking} So: fewer machines, same data, faster search.

B: {Affirming} Exactly.

A: {Curious, a little skeptical} Walk me through it. Why that tier?

B: {Patient, plain-language} A cluster has four tiers, each tuned for a different access pattern. The hot tier handles real-time indexing. The cold tier holds older data that's queried less often. The warm tier stores the bulk of the searchable data, has the largest instance count, and is what end users feel most directly. <short pause> So that's where the migration went.

A: {Quick, intrigued} Quick detour: what's Graviton?

B: {Calm} It's AWS's own family of processors, built on the Arm design rather than the Intel x86 design most servers use. The article calls the move an Arm64 transition. <short pause> The real question was whether the software would run cleanly on it.

A: {Relaxed} And did it?

B: {Confident} Meltwater's deployment runs on Linux with no x86-specific dependencies. Elasticsearch runs on the Java Virtual Machine, or JVM, so the move was expected to be straightforward. |Right.| That's why the article treats it as an infrastructure-only change.

A: {Thoughtful, leaning in} Before they moved, did they just buy the new hardware?

B: {Calm, measured} No. <short pause> From August to December 2025, they ran I8ge instances in a dev environment against production-equivalent workloads, covering search, indexing and analytics. Months of benchmarks before committing.

A: {Dry, understated} Months. Okay, that's serious testing.

B: {Explaining} The other hurdle was supply. I8ge wasn't generally available in the Ireland region yet. So Meltwater worked with AWS to reserve capacity across several availability zones, which are separate data centers inside a region. <short pause> Instances arrived in phases, starting in January 2026.

A: {Surprised, half laughing} And the cutover? All at once?

B: {Calm} Over a single weekend in January. They decommissioned 136 I3en instances and added 120 I8ge. <short pause> Weekends have lower traffic, so the team could check stability before weekday peak load came back. |Mm-hmm.| The rest of the swap ran through February and March.

A: {Impressed, leaning in} Now the numbers. How big is the speedup?

B: {Confident} Under peak load, median search time stayed under one second, while the old system struggled to stay under five. <short pause> Query throughput per instance rose by more than a hundred percent, and indexing per core doubled. The article's summary is more than twice the performance across search, indexing and analytics.

A: {Curious} Median is the typical request, right? Is there a catch in the slow ones?

B: {Explaining} Good question. Latency is how long one request takes. Throughput is how many finish per unit of time. Tail latency is the slow end of the distribution. <short pause> Large systems hit that slow end far more often than averages suggest. The article also reports 95th percentile latency, which is the tail, as significantly better on Graviton4.

A: {Intrigued} What happened to the old cold data?

B: {Calm} Meltwater decommissioned all the Is4gen instances, about a hundred nodes, and moved older data to Elastic's searchable snapshots, backed by Amazon S3. <short pause> S3 is object storage, which keeps data as named objects reached over HTTP rather than as files in a directory tree. Storage and compute are decoupled, so the older data stays queryable without local nodes.

A: {Surprised, half laughing} And the savings?

B: {Matter-of-fact} The article reports five hundred thousand dollars a year, from the cold-tier change.

A: {Practical, thinking aloud} Where would this show up in a system I design?

B: {Calm, relaxed} Anywhere you run a large, storage-heavy JVM cluster. <short pause> The transferable part is the sequence: benchmark on your own workload, reserve capacity early, and migrate in a low-traffic window. The cold tier adds a second lesson, that tiering by access pattern saves money.

A: {Serious, leaning in} Okay, what should we watch out for?

B: {Cautious} Two traps. <short pause> First, committing to new hardware on spec sheets alone. The gain may not hold for your workload. Second, assuming launch-day availability. New instance types may not be in every region at launch, and a migration can stall while it waits for capacity.

A: {Thoughtful} And the demand side?

B: {Explaining} It kept rising. Meltwater launched popular features at the end of 2025, and the team had to raise its estimate of needed I8ge instances by more than thirty percent while it waited.

A: {Wry, half laughing} So the target kept moving.

B: {Measured} Right. <short pause> One more thing: one hundred eighty out of two hundred four is closer to twelve percent than thirteen. The article reports thirteen, so read the headline figure with a little care.

A: {Calm, summarizing} Quick recap. Meltwater moved its warm Elasticsearch tier to Graviton4 instances with no code changes and zero downtime. Benchmarking on real workloads, reserving capacity early, and migrating in a quiet window made it work. Moving old data into S3-backed searchable snapshots saved about half a million dollars a year.

<long pause>

A: {Reflective, slow} Two questions to think about. <short pause> First, how would you know early that a hardware change holds for your workload, and not just for a controlled benchmark? <short pause> Second, what would you need to keep your own cold data queryable and cheap?
