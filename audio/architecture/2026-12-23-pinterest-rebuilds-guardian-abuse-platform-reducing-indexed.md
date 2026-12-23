---
type: Narration
title: Pinterest Rebuilds Guardian Abuse Platform, Reducing Indexed Data Scale from 20K to 1K Columns
description: 'Audio episode (about 8 minutes) on the note "Pinterest Rebuilds Guardian Abuse Platform, Reducing Indexed Data Scale from 20K to 1K Columns".'
narrates: /notes/architecture/2026-12-23-pinterest-rebuilds-guardian-abuse-platform-reducing-indexed.md
lang: en
order: 1
est_minutes: 8
style: dialogue
notion_url: https://app.notion.com/p/43fbaf74172d814eb4c7d2f6f8ff6bd7
---
A: {Upbeat, curious, leaning in} Today's pick is about Pinterest rebuilding Guardian, its real-time abuse platform. <short pause> Why should an architect care?

B: {Calm, confident explanation with natural pauses} Because it's a clean example of a very common mistake. Guardian is what Trust and Safety teams use to catch spam, fraud, account takeover and unsafe content. For a long time, it ran interactive queries, continuous event processing and historical backfills all inside one core. |Mm-hmm.|

A: {Curious, a little skeptical} And the source is InfoQ, written by Leela Kumili. <short pause> Did the piece come through whole?

B: {Reassuring, matter of fact} It did, and the note marks it complete. It's a news report on the rebuild. Pinterest's own engineering post has more detail, including the architecture figure the article mentions but doesn't include.

A: {Eager, ready to dig in} Okay. So what's the core idea?

B: {Calm, confident explanation with natural pauses} Live enforcement, interactive analytics and historical replay now run as independent execution paths. <short pause> They sit on one shared data plane, instead of being packed into one combined core.

A: {Thoughtful, restating} So three workloads, separate paths, one shared foundation. |Right.| Got it.

B: {Warm, nodding along} Exactly. The rest is about how that split works in practice.

A: {Curious, leaning forward} Start with what actually changed.

B: {Calm, explaining} The monolith was replaced by independent paths for analytics, continuous event processing and historical replay. The stack is StarRocks, Apache Flink and Apache Iceberg. The effective column scale of indexed datasets falls from twenty thousand to one thousand, and some feature-discovery queries now finish in under a second.

A: {Surprised, but measured} Twenty thousand down to one thousand? That's a big cut.

B: {Calm, confident} It is. |Oh.| The article reports the number but doesn't explain every step that got there, so treat it as the reported result.

A: {Curious} Why was the old design struggling?

B: {Explaining, a bit more pace} One core served interactive queries, continuous processing and backfills. When one of those workloads grew, the others suffered. Query and indexing failures also broke investigations and abuse evaluations. And the legacy asynchronous database had grown to hundreds of terabytes, outside standard data governance processes.

A: {Interrupting, curious} Quick detour: what's data governance? <short pause>

B: {Calm, clear} It's the authority and control over how data is managed. That means ownership, policies, standards and accountability. Data quality is the related idea. It measures how fit data is for its purpose, through things like accuracy, completeness, consistency and timeliness.

A: {Thoughtful} So a database that size, sitting outside those processes, is a real problem. The article doesn't say how they fixed it, though.

B: {Matter of fact} Right. It names the problem, not the resolution.

A: {Curious} Separate paths let each workload scale on its own, right? <short pause> What does scalability mean here?

B: {Calm, explaining} It's a system's ability to handle more load by adding resources. You can scale vertically, with a bigger machine, or horizontally, with more machines. The benefit is that a spike in investigations no longer competes with continuous event processing. The article states that as a goal, though, with no capacity figures for the split.

A: {Upbeat, interested} Now the part I like: one query language for analysts.

B: {Calm, explaining} GSQL V2 lets analysts investigate patterns and turn detection logic into rules, without switching tools. Behind it, a Java translation service built with ANTLR4 converts each query into backend-specific SQL. Analytics goes to StarRocks, and continuous processing goes to FlinkSQL.

A: {Skeptical, half smiling} So the translator is doing a lot of work. |Hmm.|

B: {Measured} It is. That's a real maintenance cost, but it keeps one workflow.

A: {Curious} What about stream splitting and pruning?

B: {Explaining} Enriched events enter one unified stream. That divides into narrower event-family streams, plus specialized substreams for high-volume domains. Processing jobs consume only the events they need. The point is to handle that filtering once, in the shared layer, instead of in every query and every job.

A: {Curious} The note also contrasts batch and stream processing. <short pause> Remind me of the difference?

B: {Calm, clear} Batch runs over a bounded set of data collected over time, like last night's logs. Stream processing handles an unbounded flow of events as they arrive, with results within seconds. Guardian's continuous action evaluation is stream work, so the split streams feed it directly.

A: {Curious} Now StarRocks. What makes the queries faster?

B: {Explaining, measured} StarRocks is a distributed SQL engine. This setup combines duplicate-key tables, optimized sort keys, partitioning and bucketing, plus Bloom filter indexes on selected columns. <short pause> Bloom filters are compact structures that can quickly say a value is definitely absent from a block of data, so the engine skips that block.

A: {Surprised} Several seconds down to under one second, in some cases. |Oh.|

B: {Careful} In some cases, yes. The article reports no percentiles or throughput numbers, so the gain applies only to the query types it names.

A: {Curious} Quick detour: latency versus throughput? <short pause>

B: {Calm, explaining} Latency is how long one request takes. Throughput is how many requests the system completes per unit of time. Tail latency is the slow end of that distribution, the p99 and p99.9 numbers. Large systems hit those slow requests far more often than the averages suggest.

A: {Upbeat} Okay, live enforcement. How does that run?

B: {Explaining} Continuous action evaluation runs on FlinkSQL, through Pinterest's Flink Unified Driver. Apache Flink is a stream processing engine, and FlinkSQL lets streaming jobs be written in SQL. Actions use SQL templates to pick qualifying events and write them to downstream sinks. That cuts duplicated processing logic across actions.

A: {Curious} And replay, looking back at history?

B: {Calm} It uses Apache Iceberg-backed datasets, filled by Pinterest's Voracity V2 pipeline, which ingests Kafka events in near real time. The same FlinkSQL model runs live processing and replay over up to thirty days of history. <short pause> Rewind jobs can also be deployed automatically against those datasets.

A: {Thoughtful} Iceberg again. What is it, in one line?

B: {Explaining} It's an open table format that tracks data files and their metadata, so readers see a consistent table state. And the article's point is that replay became a first-class part of the platform, not a special-case extension. |Yeah.|

A: {Curious} And the future work? Schema evolution sounds like the hard part.

B: {Explaining} It's changing data structure over time without breaking readers or writers. Backward compatibility means new code reads old data. Forward compatibility means old code reads new data. Schema-based encodings like Protocol Buffers, Thrift or Avro help with both. The article only says the team plans safer schema evolution, without saying how.

A: {Serious, leaning in} Okay, the trade-offs. Give me the big ones.

B: {Calm, explaining} First, one combined core. It's usually the fastest first build, but workloads can't scale independently, and failures spread. The fix is splitting execution paths and keeping one shared workflow on top.

A: {Thoughtful} And second, complexity in every consumer?

B: {Explaining} Right. Each query and job handles its own filtering. The fix is to handle it once in the shared data plane. But that shared layer then becomes a common dependency that every consumer relies on.

A: {Surprised, but not laughing} So a shared layer removes duplication, but it also becomes one place you have to govern. |Mm-hmm.|

B: {Calm} And third, replay bolted on as a special case. That usually means detection logic is maintained twice, and the two copies can drift apart.

A: {Warm, summarizing} <long pause> Here's the recap. Pinterest split Guardian into analytics, continuous processing and replay, so each workload scales on its own. One GSQL V2 query becomes StarRocks SQL or FlinkSQL, so analysts keep one workflow. And the shared data plane handles stream splitting once, instead of in every job.

A: {Calm, closing} Two questions to carry with you. <short pause> First: if one team owns the shared streams and the translation layer, who decides which event families get their own substreams, and how is that reviewed? <short pause> Second: where in your own systems could a separate replay path quietly drift from the live one?
