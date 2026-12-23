---
type: Article Summary
title: Pinterest Rebuilds Guardian Abuse Platform, Reducing Indexed Data Scale from 20K to 1K Columns
description: Pinterest split its Guardian abuse platform into independent analytics, streaming and replay paths on one shared
  data plane.
resource: https://www.infoq.com/news/2026/12/pinterest-guardian-v2-abuse
tags:
- architecture
- software-architecture
- batch-stream-processing
- scalability
- latency-throughput
- data-governance-quality
- schema-evolution
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-23T06:47:00-03:00'
sources:
- resource: https://www.infoq.com/news/2026/12/pinterest-guardian-v2-abuse
  title: Pinterest Rebuilds Guardian Abuse Platform, Reducing Indexed Data Scale from 20K to 1K Columns
  author: Leela Kumili
status: stable
source_url: https://www.infoq.com/news/2026/12/pinterest-guardian-v2-abuse
source: InfoQ
source_type: blog
published: '2026-12-21'
domain: architecture
subdomain: software-architecture
concepts:
- batch-stream-processing
- scalability
- latency-throughput
- data-governance-quality
- schema-evolution
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/43fbaf74172d814eb4c7d2f6f8ff6bd7
---

## 🎯 Core thesis
Pinterest's Guardian abuse platform works better when live enforcement, interactive analytics and historical replay run as independent execution paths on one shared data plane, instead of inside one combined core.

## 🧭 Why the author wrote it
The news piece reports on Pinterest's rebuild of Guardian, the real-time abuse detection platform that Trust & Safety teams use to find spam, fraud, account takeover and unsafe content. The old single core made each workload hard to scale on its own, and query or indexing failures stopped investigations. If the modular redesign holds, each workload can scale and fail independently while analysts keep one query-to-action workflow.

> 🔎 Added context: The source has no subheadings, so the sections below are titled by what each part of the text covers.

## The lead: what changed
Pinterest rebuilt Guardian by replacing a monolithic architecture with independent execution paths for analytics, continuous event processing and historical replay. The stack is StarRocks, Apache Flink and Apache Iceberg. The effective column scale of indexed datasets falls from 20K to 1K, and selected feature-discovery queries drop to sub-second latency.

## What Guardian does
Guardian lets Trust & Safety teams detect suspicious activity in real-time event streams and turn findings into signals, policies and downstream actions. It supports spam and fraud prevention, account takeover detection and unsafe content enforcement.

## Why the old design struggled
Guardian previously combined interactive queries, continuous event processing and historical backfills in one core. That made workloads hard to scale independently, and query and indexing failures disrupted investigations and abuse evaluations. Its legacy asynchronous database had also grown to hundreds of terabytes outside standard data governance processes.

### Data governance and data quality
> 🔎 Added context: Data governance is the authority and control over how data is managed, covering ownership, policies, standards and accountability. Data quality measures how fit data is for its intended use, using dimensions such as accuracy, completeness, consistency and timeliness.

The article names a legacy database outside those processes as one of the problems behind the redesign but does not say how governance was restored.

> ❌ **Anti-pattern — one combined core:** one system serves interactive queries, continuous processing and backfills at once. **Why people do it:** not stated in the article. 🔎 Added context: one shared system is usually the fastest first build. **Consequence:** workloads are hard to scale independently, and query and indexing failures disrupt investigations and abuse evaluations. **Fix:** split the execution paths and keep a shared workflow on top, as Guardian V2 does.

## Separating workloads behind one query-to-action workflow
Guardian V2 separates these workloads while keeping a unified query-to-action workflow through GSQL V2. A Java-based translation service built with ANTLR4 converts GSQL queries into backend-specific SQL, routing analytics to StarRocks and continuous processing to FlinkSQL. Analysts can investigate patterns and turn detection logic into rules without switching tools or writing queries for each engine. The article refers to a figure titled "Guardian V2 Modular platform architecture", but the figure itself is not in the text.

### Scaling workloads independently
> 🔎 Added context: Scalability is a system's ability to handle more load by adding resources, either bigger machines (vertical) or more machines (horizontal).

Separate paths let each workload scale on its own resources, so a spike in investigations does not compete with continuous event processing. The article gives no capacity figures for the split itself, so the benefit is stated as a goal rather than measured here.

## Stream splitting and pruning
The redesign adds stream splitting and pruning to reduce data sparsity and downstream processing overhead. Enriched events enter one unified stream, then divide into narrower event-family streams and specialized substreams for high-volume domains. Processing jobs consume only the events they need.

> "Instead of pushing that complexity into every analytics query and every downstream processing job, Guardian V2 handles it once in the shared data plane."

### Batch versus stream processing
> 🔎 Added context: Batch processing runs over a bounded set of data collected over time, such as last night's logs. Stream processing handles an unbounded flow of events as they arrive and produces results within seconds of each event.

Guardian's continuous action evaluation is stream work, so the split streams feed it directly rather than waiting for a batch run.

> ❌ **Anti-pattern — complexity in every consumer:** each analytics query and each processing job handles its own filtering and splitting. **Why people do it:** not stated in the article. **Consequence:** the complexity is pushed into every analytics query and every downstream job. **Fix:** handle it once in the shared data plane, as the article describes.

## Interactive analytics on StarRocks
StarRocks is a distributed SQL engine. Guardian V2's implementation combines duplicate-key tables, optimized sort keys, partitioning and bucketing, with Bloom filter indexes on selected columns. Pinterest reports that feature-discovery queries which took several seconds now run in under a second in some cases.

### Latency and throughput
> 🔎 Added context: Latency is how long one request takes, and throughput is how many requests a system completes per unit of time.

Pinterest's result is about latency: several seconds become under one second in some cases. The article does not report percentiles or throughput numbers, so the gain applies only to the query types it names.

> 🔎 Added context: A Bloom filter is a compact structure that can say quickly that a value is definitely absent from a block of data, so the engine can skip that block.

## Continuous action evaluation on FlinkSQL
Continuous action evaluation runs on FlinkSQL through Pinterest's Flink Unified Driver, which gives SQL applications a common execution foundation. Actions use SQL templates to select qualifying events and write them to downstream sinks. This reduces duplicated processing logic across actions.

> 🔎 Added context: Apache Flink is a stream processing engine, and FlinkSQL lets streaming jobs be written in SQL.

## Historical replay on Apache Iceberg
Historical replay uses Apache Iceberg-backed datasets, filled by Pinterest's Voracity V2 ingestion pipeline, which ingests Kafka events in near real time. The same FlinkSQL model runs both live processing and replay over up to 30 days of history. Rewind jobs can also be deployed automatically against these datasets.

> 🔎 Added context: Apache Iceberg is an open table format that tracks data files and their metadata, so readers see a consistent table state.

> "Replay was no longer treated as a special-case extension of the live system, but as a first-class part of the platform."

> ❌ **Anti-pattern — replay as a special case:** replay is bolted onto the live system as an extension with its own logic. **Why people do it:** not stated in the article. **Consequence:** not spelled out in the article. 🔎 Added context: a separate replay path usually means detection logic maintained twice, which can drift apart. **Fix:** run live and replay on the same execution model, as Guardian V2 does.

## Where the platform goes next
Guardian V2 sets up a common execution foundation for live enforcement and historical reprocessing, and aligns the platform with Pinterest's wider data infrastructure. The team plans to focus on safer schema evolution, richer monitoring and more advanced evaluation capabilities.

### Schema evolution
> 🔎 Added context: Schema evolution changes the structure of data over time without breaking readers or writers. Backward compatibility means new code can read old data, and forward compatibility means old code can read new data. Shared schema-based encodings help with both.

The article only names safer schema evolution as future work; it does not say how the team will do it.

## 🧠 Mental models
### Handle complexity once in the shared layer
**The model:** put cross-cutting logic, such as splitting and pruning events, in the shared data plane instead of in each query or job.
**How to apply it:** before adding logic to a consumer, ask whether every consumer needs it. If yes, move it to the shared layer.

### Replay is part of the platform
**The model:** historical reprocessing is a first-class capability that uses the same execution model as live processing, not an add-on.
**How to apply it:** design the live and replay paths together so one definition of a detection rule produces the same results in both.

## 🔑 Key takeaways
- Guardian V2 separates analytics, continuous processing and historical replay so each workload can scale independently.
- One GSQL V2 query is translated into StarRocks SQL for analytics and FlinkSQL for continuous processing, so analysts keep one workflow.
- Stream splitting and pruning handle event-family separation once in the shared data plane, not in every query or job.
- StarRocks cuts some feature-discovery queries from several seconds to under one second, according to Pinterest.
- Replay runs on the same FlinkSQL model as live processing, against up to 30 days of Iceberg-backed history.
- The effective column scale of indexed datasets drops from 20K to 1K.
- The legacy database had grown to hundreds of terabytes outside standard data governance, and the article does not say how that was resolved.

## 🏗️ Architecture lens
| Aspect | In this article |
|---|---|
| TOGAF domains | Application (the split platform, the GSQL V2 translation service, the Flink Unified Driver); Data (Iceberg datasets, StarRocks tables, stream splitting, the legacy database); Technology (StarRocks, FlinkSQL, Iceberg, Kafka). Business is covered only as the Trust & Safety use case. |
| Scope | Segment or capability: one abuse detection capability on Pinterest's shared data infrastructure, not the whole enterprise. |
| Stakeholders and concerns | Trust & Safety teams (detection and investigation); analysts (one workflow, no tool switching); the engineering team (independent scaling, failure isolation); data governance (the legacy database outside standard processes). |
| Frameworks and notations | none named |

### Decisions and trade-offs
- **Separate execution paths instead of one core:** the author chose independent paths for analytics, continuous processing and replay. The article gives no explicit cost, but the implied cost is operating several engines.
- **One query language over several engines:** GSQL V2 is translated into StarRocks SQL and FlinkSQL. This keeps the analyst workflow, at the cost of maintaining a translation service built with ANTLR4.
- **Handle stream splitting in the shared data plane:** this centralizes the complexity once. The trade-off is that the shared layer becomes a common dependency that every consumer relies on.
- **Replay on the live execution model:** this keeps live and historical results consistent. The article caps replay at up to 30 days of history.

### Foundations it rests on
- [Application Architecture](/foundations/application-architecture.md) — the article describes the platform's applications and how they interact as groups of capabilities, close to this definition.
- [Data Architecture](/foundations/data-architecture.md) — the article covers the data assets (legacy database, Iceberg datasets, event streams) and their management.
- [Technology Architecture](/foundations/technology-architecture.md) — StarRocks, FlinkSQL and Iceberg are the technology services and components the design depends on.
- [Architecture](/foundations/architecture.md) — the principle of handling complexity once in the shared data plane is a design principle in this sense.

## 🏛️ For Kenji
This is an interpretation, not the author's. The same tension appears in any shared data platform: a shared layer removes duplicated logic but also becomes a common failure domain, which an architect has to govern. The overlap with your AI governance work is direct, since Trust & Safety detection is a governed decision system. Question it raises: when one team owns the shared streams and the translation layer, who decides which event families get their own substreams, and how is that decision reviewed?

## 📚 Reading plan
### From the article
- [Pinterest engineering post on rebuilding Guardian](https://medium.com/pinterest-engineering/rebuilding-guardian-how-pinterest-upgraded-its-real-time-abuse-platform-to-modern-infrastructure-56e45ee8f471) — the original account, with the architecture figure and more detail.
- [StarRocks](https://www.starrocks.io/) — the distributed SQL engine behind interactive analytics.
- [Apache Iceberg](https://iceberg.apache.org/) — the table format behind historical replay datasets.
- [ANTLR4](https://en.wikipedia.org/wiki/ANTLR#ANTLR_4) — the parser generator used by the GSQL translation service.
- [Apache Flink](https://en.wikipedia.org/wiki/Apache_Flink) — the engine that runs FlinkSQL continuous processing.
### To go further
- Schema evolution with compatible encodings — why stable schemas matter for both live and replay data.
- Bloom filter indexes and sort keys in columnar analytics engines — how pruning decides which data is read.
- Stream processing versus batch backfills — when one streaming model can replace separate backfill jobs.

## 🔗 Concepts
- [Batch vs stream processing](/concepts/data/batch-stream-processing.md)
- [Scalability (vertical and horizontal)](/concepts/backend-systems/scalability.md)
- [Latency, throughput and tail latency](/concepts/backend-systems/latency-throughput.md)
- [Data governance and data quality](/concepts/data/data-governance-quality.md)
- [Schema evolution and data compatibility](/concepts/data/schema-evolution.md)
