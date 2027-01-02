---
type: Article Summary
title: 'Presentation: The Rise of the Streamhouse: Idea, Trade-Offs, and Evolution'
description: Modelling streams as queryable tables with a changelog, tiered to open table formats, can replace a chain of
  separate streaming and batch systems.
resource: https://www.infoq.com/presentations/apache-fluss-streamhouse-streaming-lakehouse
tags:
- architecture
- data-architecture
- change-data-capture
- write-ahead-log
- tiered-storage
- object-storage
- batch-stream-processing
- data-warehouse-lake-lakehouse
- feature-store
- stream-table-duality
generated:
  by: claude-haiku (Project_News daily run)
  at: '2027-01-02T06:47:00-03:00'
sources:
- resource: https://www.infoq.com/presentations/apache-fluss-streamhouse-streaming-lakehouse
  title: 'Presentation: The Rise of the Streamhouse: Idea, Trade-Offs, and Evolution'
  author: Giannis Polyzos and Anton Borisov
status: stable
source_url: https://www.infoq.com/presentations/apache-fluss-streamhouse-streaming-lakehouse
source: InfoQ
source_type: blog
published: '2026-12-30'
domain: architecture
subdomain: data-architecture
concepts:
- change-data-capture
- write-ahead-log
- tiered-storage
- object-storage
- batch-stream-processing
- data-warehouse-lake-lakehouse
- feature-store
- stream-table-duality
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/449baf74172d8177b1b3f5a2d6cd8d39
---

## 🎯 Core thesis
A streaming lakehouse should store each stream as a queryable table with a changelog and tier older data to open table formats, so one table abstraction replaces the multi-system pipeline of log, state store, serving database and lake.

## 🧭 Why the author wrote it
The talk starts from a common stack of Kafka, Flink, a real-time OLAP engine and a data lake, where each copy and each specialised system adds cost and latency. Both speakers work on or contribute to Apache Fluss: Giannis Polyzos (Ververica, Fluss PMC) and Anton Borisov (Fresha, Fluss Rust contributor). If the thesis is right, teams can query one copy of the data and vary only its freshness, instead of maintaining copies across systems.

## Speaker introductions
Giannis Polyzos introduces himself as Principal Streaming Architect at Ververica and an Apache Fluss PMC member, and frames the talk as a share of his work on stream processing. Anton Borisov introduces himself as Principal Data Architect at Fresha, working on data, databases, streaming and open source, and as an incubating contributor to the Rust part of Fluss. No other section is introduced this way.

## Chapter 1: The Philosophy
The transcript has no speaker label in this chapter. It follows Giannis's opening and is attributed to him by inference.

### Everything is a stream
The speaker's working philosophy is that events happen continuously and systems must react in real time. To produce meaningful responses, a system must also use historical context, so data systems should be designed to reason over the present event and the past together. He applies this to delivering "the next day of real-time intelligence", meaning decisions that depend on accumulated history.

### Streaming versus batch
The speaker separates the two by who decides: streaming is about machine decisions and batch is about human decisions. He calls them two sides of one coin and says the real question is complexity, cost and engineering effort, since engineers can build almost anything with current tools. He asks readers who already use Kafka and Flink to rethink what they know, and asks newcomers to treat the talk as a foundation for evaluating tools.

## Chapter 2: The Primitives and Architecture
The speaker's line of argument goes back to primitives, so most of this chapter is attributed to Giannis by inference.

### Database table and write-ahead log (WAL)
A database keeps the latest state per key in a primary key table. Each insert, update and delete is first recorded in a write-ahead log, an append-only record of operations. After a failure, the log can be re-read from the start to rebuild the latest state, and the table can also be viewed as it was at earlier points in time. The speaker names the WAL and the primary key table as the two key primitives.

### Change data capture (CDC)
Because the WAL records every operation, a database can be read as a stream. A consumer subscribes to the log and receives each committed record as it arrives, and can forward it to a system such as Kafka. The speaker presents this as the bridge from database to stream, and names Flink CDC later as an ingestion option.

### Changelog and the normalized changelog operator
Kafka keeps the immutable log but not the primary key table, so as an append-only log it cannot represent updates. A stream processor such as Flink must therefore add a normalized changelog operator that reasons about keys and emits changelog rows: +I for an insert, -U for the previous value of an update, +U for the new value, and -D for a delete. The speaker describes the changelog as similar to the WAL but recording every update. In Flink and similar engines, "everything is a table", which the speaker presents as Flink's long-standing stream and batch unification.

> ❌ **Anti-pattern — multiple-system taxonomy:** every new requirement is met by adding another specialised system, so data ends up copied across a schema registry, Flink state, a key-value store, a real-time OLAP engine and a lake. **Why people do it:** each system is the best tool for its one job, and Kafka-centric stacks are assembled from such parts. **Consequence:** the speaker lists repeated copies, repeated recomputation, network cost from transmitting whole rows, and cache invalidation between Kafka and a key-value cache. **Fix:** one system that handles streaming, key-value lookups and queries over a single copy of the data, which is the article's proposal.

### Log-centric architecture and the multiple-system taxonomy
In the speaker's log-centric stack, data enters Kafka topics, an external schema registry is maintained because Kafka transmits only raw bytes, and a stateful Flink job keeps its own state. Results go back to Kafka, lookups go to an external key-value store, and real-time queries need a sync into an engine such as ClickHouse, StarRocks or Pinot. On the batch side, Spark jobs run hourly or daily to rebuild the bronze, silver and gold layers. The speaker says Kafka "has zero business value" by itself, being only a pipe, and argues that the systems in use all model data as tables while Kafka uses the topic as its single abstraction, so no common denominator exists.

### Bronze, silver and gold layers
In the lakehouse, the bronze layer holds raw ingested data, the silver layer holds cleaned and processed data, and the gold layer holds business aggregates. The speaker uses this as the batch baseline and points out that scheduled jobs often recompute the same results again and again.

### Streams as tables: topics and partitions become tables and buckets
Fluss models a stream as a table. The Kafka topic and partition, which are the unit of parallelism, become a table and a bucket. Fluss also offers optional partitioning, which the speaker describes as database-style (for example by date or month) rather than Kafka-style.

### Lakehouse foundation and the hot, warm and cold layers
The speaker treats the lakehouse, meaning object storage with open table formats such as Iceberg, as the batch or cold layer, shared by many compute engines. Fluss adds a hot layer on top, so one table can exist across hot, warm and cold layers. The resulting model is "one table, one SQL query", where only data freshness changes. The hot data lives on Fluss (the transcript says "whole data", which is a transcription error). Older data is offloaded with zero copy to the warm and cold layers.

### Data continuity
The speaker calls change propagation between layers "data continuity". Updates flow from the hot layer into the lake, so that an Iceberg user with the strongest update needs gets changes handled by Fluss and then offloaded as Iceberg tables. The speaker notes that table formats such as Apache Paimon also allow a similar pattern.

### Arrow IPC streaming format
> 🔎 Added context: Apache Arrow is a columnar in-memory format, and IPC is its encoding for streaming data between processes.

Fluss's append-only log is based on the Arrow IPC streaming format. The speaker says this is what gives Fluss columnar streaming capabilities, which the later chapters depend on.

### Compute-storage separation and externalized state
Stateful stream jobs accumulate aggregation, join and window state as they run, and over time they spend more effort managing state than processing. Fluss externalizes that state, so it lives as shared state that other jobs can access. The processor can focus on processing, and recovery or rescaling is faster because the state does not have to be rebuilt inside each job. The speaker calls this compute-storage separation and says many Flink users find it attractive.

### Pruning: partition, column and predicate
Pruning means the reader receives only what it needs. Partition pruning skips partitions, column pruning selects only some columns, and predicate pushdown filters rows before transfer. The speaker argues that network transfer is among the heaviest costs in data processing, and that Kafka's opaque bytes rule out this kind of server-side filtering.

### Ecosystem openness
The speaker wants one open, shared streaming storage, similar to Iceberg, reachable from many engines. He reports Flink and Spark support, Trino work in place, StarRocks work started and a DuckDB plugin, and says the ecosystem still needs work.

## Chapter 3: Anyone Said AI?
The transcript has no speaker label here. The chapter follows Giannis's section, so it is attributed to him by inference.

### Feature store and training/serving skew
Fluss was open-sourced before its authors knew all its use cases, and demand for a feature store came in. A feature store gives training and serving one consistent set of feature definitions. The speaker says teams often use Redis for real-time features and BigQuery or DynamoDB for historical ones, and this split causes training/serving skew. Fluss offers row, columnar and vector stores, with a vector store that integrates with LanceDB, plus automatic schema evolution. The speaker cites Lunar Bank as a company trying this, but the talk gives no outcome.

> ❌ **Anti-pattern — two stores for one feature set:** real-time features served from one key-value store and historical features from a warehouse, so the two disagree. **Why people do it:** each store is picked for its latency or its scale. **Consequence:** training/serving skew, which the speaker names as a central problem. **Fix:** one unified dataset, which the speaker says Fluss's row and columnar stores can provide.

### Multi-modal ingestion
Because Fluss supports vectors and the Lance format, multi-modal data can be ingested and processed in place. The talk gives no volumes, latencies or benchmarks for this.

### Changelog tables for decision auditing
Changelog tables let a team trace how a model reached a state: which changes were applied and which actions followed. The speaker presents this as a way to audit and debug model decisions. The claim is that the changelog records enough to explain each decision, and the talk does not show an example.

## Chapter 4: Log Over State
Anton Borisov is the labelled speaker for this chapter.

### Log table and KV table
Fluss has two table types. A log table is an append-only log, like Kafka but queryable. A KV table is also backed by an append-only changelog, which can be materialized into a durable index (RocksDB) that serves the latest state. The two types let a stream and a table coexist in one entity.

### Stream/table duality
The changelog is the stream, and the optional materialization that aggregates it is the table. Anton says this gives the stream/table duality "exactly in one entity", rather than across two systems, which is the basis for the rest of the chapter.

### RocksDB is a materialization, not the source of truth
Anton says that, despite the "DB" suffix, RocksDB is not the source of truth; the log is. This has a consequence. If a record's latest change has not yet been flushed to RocksDB, RocksDB cannot supply the last state needed to generate the update-before and update-after changelog rows.

> ❌ **Anti-pattern — treating the key-value index as the source of truth:** generating a changelog from the last value found in RocksDB. **Why people do it:** the name suggests RocksDB is the database. **Consequence:** a record that is replicated but not yet flushed has no reliable last state, so its changelog can be wrong. **Fix:** keep the replicated log as the source of truth and hold the unflushed state in the prewrite buffer.

### Prewrite buffer
The prewrite buffer is a simple structure made of two parts. A HashMap gives the exact last state for a key, such as A. A linked list holds the prepared records that will be flushed to build a new RocksDB snapshot; following next pointers flushes them, and following prev pointers truncates them if something went wrong. Anton describes it as the source of truth for records that are not yet durable, which is what allows writes to proceed before replication completes.

### High watermark
The high watermark is the position up to which the log is replicated and therefore consistent across replicas. Only when a record is below the high watermark is it treated as durable, and only then is it flushed to RocksDB.

### Write path
Anton walks through key A, currently holding 42. A write first looks up the last state in the prewrite buffer and falls back to RocksDB if the key is absent. The system generates the changelog from that last state, makes the prewrite buffer the source of truth for the next write, inserts the change into the log and waits for replication. Once replicated, it moves the high watermark and materializes the record into RocksDB.

### Three views of the data
Anton describes three views. The speculative view is the prewrite buffer, which may be rolled back but keeps throughput high because writes need not wait for replication. The durable view is the confirmed log segment bounded by the high watermark. The materialized view is the lookupable RocksDB table that query engines can use as an index.

### Recovery after a leader change
When a new leader is elected, the old leader drops its key-value state and truncates its log to the high watermark, the point it knows is replicated. The new leader recovers from a RocksDB snapshot up to that point, then replays in-flight records into the prewrite buffer, which becomes the source of truth for them.

### Delta Join
A stream-to-stream join has to react to changes and quickly find the matching record on the other side, and that is why join state is usually heavy. Fluss already provides the changelog and a lookup by key, so a join can use the changelog of one side and look up the matching key on the other side instead of holding both sides in the processor. Anton's example is orders joined with payments. He says this is "related more to Flink" and is currently possible with Fluss.

> ❌ **Anti-pattern — keeping join state inside the stream processor:** holding both inputs of a stream-to-stream join in the processor's own state. **Why people do it:** the speaker frames this as the conventional way to write such a join. **Consequence:** the speaker says this state is very hard to manage, and in Fresha's case the largest table was duplicated across Flink states. **Fix:** Delta Join, where the lookup reads the other side from Fluss.

## Chapter 5: Columnar Streaming Analytics
The speaker is not labelled here. Attribution to Anton is inferred from the chapter's content and his role on the Fluss Rust SDK.

### Arrow as a memory layout
Arrow is not only a serialization format; it also defines a memory layout, and that layout is columnar, whereas streaming is usually associated with row layouts. The speaker says this choice enables server-side column pruning and partition pruning, and that predicate pushdown in Fluss works differently from other systems. He picks column pruning as the clearest example.

### Record batch structure
A Fluss record batch begins with a wrapper and a batch header. Fluss, as coordinator, reads the header to decide how to write and filter the batch, whether it is needed, how many records it holds and its sequence. After the header comes the CDC side vector, then the Arrow IPC payload, which holds FlatBuffers metadata and column buffers with validity and data.

### CDC side vector
Systems like Debezium store a changelog mark alongside each row. Fluss stores a separate CDC side vector of 1 byte per row. The speaker says this gives a cleaner schema, and append-only records pay no storage or complexity cost because they carry no CDC data. To filter out deleted records, the server reads only this vector, not the row data.

### Server-side column pruning
For a projection of columns 0 and 3, the server finds the exact buffers for those columns, builds new FlatBuffers metadata that points only to them, rewrites the wrapper header and sends the response. The speaker contrasts this with Kafka, where the payload is opaque bytes, so a client that needs part of a record must receive and filter the whole record.

### Zero-copy transfer
If the column buffers are in the page cache, the process can use a file system call to send them to the network interface directly by DMA, so the data is not copied from kernel space to user space. The only bytes that cross into the JVM are the few needed to build new headers. The speaker calls this "zero cost". The talk does not name the system call.

> ❌ **Anti-pattern — transmit the whole row and filter on the client:** in Kafka the payload is opaque, so needing one chunk of a record still means sending the full record. **Why people do it:** the broker cannot see inside the payload, so the client filters. **Consequence:** network transfer, which the speaker calls the heaviest cost in data processing. **Fix:** server-side column and predicate pruning over a columnar layout.

## Chapter 6: Unified Streaming and Lakehouse
The speaker is not labelled. Attribution to Anton is inferred from the operational detail and the first-person description of the protocol.

### External versus embedded tiering
The speaker describes two ways to tier data to the lake. An embedded tiering service runs inside the system, which he gives Kafka as an example of. An external tiering service runs as a separate Flink job, which is what Fluss uses. He says the external approach gives better resource isolation at the cost of extra orchestration, so heavy tiering should not affect the main Fluss cluster.

### Tiering protocol
A Flink tiering job generates splits per bucket. Each split reads data up to given offsets and sends the offsets and data to a tiering committer with parallelism one, so the commit is atomic. The committer merges the incoming offsets into a candidate commit, writes it to object storage as JSON, creates a lakehouse snapshot whose offset property points to that file, and then notifies the coordinator, which updates its metadata. The transcript's "PPS phase" is unclear and is not expanded.

### Failure between snapshot and notification
If the process fails after the lake snapshot is committed but before the coordinator is told, the data is consistently in the lake while the coordinator does not know it. The next tiering round detects the inconsistency during its first step and runs an empty loop until the coordinator has been notified of the snapshot.

### Union read
Different tiers have different offsets. A reader can read the lakehouse up to some offset and then switch to streaming reads from Fluss's real-time tables, not from the lakehouse. The speaker calls this union read and presents it as the basis for another feature.

## Chapter 7: Ecosystem
The speaker is not labelled here. The attribution to Anton follows his statement that he contributes heavily to Fluss Rust.

### Fluss Rust SDK and other clients
The speaker says the Fluss Rust SDK plays for Fluss the role that a Kafka client ecosystem plays for Kafka, and that the ecosystem is what made Kafka popular. Rust was chosen so that clients can work natively with Arrow without extra copying, since Arrow is a memory layout choice and Rust gives strong control over memory. The talk mentions a native Rust client, a C++ client and a Python client for data scientists. The transcript says "Liberty-Kafka", most likely a garbled librdkafka, the C client library that many Kafka clients build on.

## Chapter 8: Evolving to Streamhouse
The speaker is not labelled here. Attribution to Anton is inferred from his statement that he works for Fresha.

### Fresha's workload
Fresha is a booking provider in beauty, wellness and healthcare, serving partners whose customers book appointments. Its dashboards and widgets handle 600k bookings (the talk does not state the time window) and 3,000 requests per second. The models are complex: 20 to 30 joins and many subqueries are common.

### BI-driven pipeline and its materialization interval
The earlier design streamed data with Debezium CDC into Snowflake and ran a materialization every 20 minutes, alongside Postgres. The speaker says this cannot serve the real-time dashboards clients expect.

> ❌ **Anti-pattern — fixed-interval batch materialization for interactive dashboards:** refreshing the serving data on a 20-minute cycle. **Why people do it:** it is the simple route for a BI warehouse. **Consequence:** the speaker says it is not real-time and cannot serve clients' dashboards. **Fix:** the tiered streaming design described below.

### Postgres timeouts
The Datadog charts show high p99 and p99.9 latencies, and the talk points to timeouts at 15 seconds. If the data is in the Postgres buffer cache the query is fine; if not, the query can time out and the client must reload the page. The talk gives no p99 values.

### New architecture with StarRocks
The new design has a compute plane (Flink and Spark), a lakehouse plane for historical and canonical data, and StarRocks as the analytical engine that provides one interface to the data. The speaker says the architecture shows several places where StarRocks appears, and that it models hot data in native tables, deep history as mostly immutable lakehouse data, and warm data in between.

### Hot, warm and cold tiers with a three-month boundary
StarRocks federates sources: a MySQL source (the word in the transcript; earlier the talk names Postgres) and cold lakehouse data are referenced, while hot data sits in StarRocks native tables. A DBT view applies a three-month boundary and presents hot and cold data as a union. Warm data needs staging tables for changes that have not yet reached the cold layer, such as Iceberg. The speaker says the team saved a lot of money because data is not duplicated and more of it sits in the data lake.

## Chapter 9: The Dark Side of the Moon
The speaker is not labelled. Attribution to Anton is inferred from the Fresha context.

### DBT as a unification layer
The speaker says DBT unifies the tiers but places a burden on engineers, who must send queries that return data in a shape suitable for each consumer, and on analysts, who design the models in DBT.

### Flink state reuse
Fresha's Flink jobs need state, which the speaker describes as very hard to manage. The biggest table was present in every Flink job's state, which is a problem. The speaker asks whether that state can be reused, and presents it as the reason the team started looking at Fluss. The transcript refers to "DeltaDroid" at this point; this is probably a transcription error for Delta Join.

> ❌ **Anti-pattern — duplicating the largest table in every job's state:** each stateful job keeps its own copy of the biggest table. **Why people do it:** each job is built to be self-contained. **Consequence:** the speaker calls it a problem in the Fresha case, with duplicated storage and heavy state management. **Fix:** shared, externalized state in Fluss, as in Chapter 2.

### Fluss as a more generic solution
The team found that Fluss could address more than its original problem, for example other query engines and point queries. The speaker says the Streamhouse analytical pattern could support both, and that the team is testing Fluss and it is "working fine so far". The talk gives no measurements for this.

## Key Takeaways (article section)
The article closes with three claims. Streamhouse is an architectural pattern around stream and batch unification. Fluss is a tool designed for the niche of streaming lakehouse architectures. Streamhouse emerges when a team tries to remove ETL, provides a single interface, and externalizes data for other query engines. The article gives no further detail on these points.

## Questions and Answers
Participants are labelled as Participant 1, 2 and 3 in the transcript.

### Converting a Kafka stream to a changelog
Participant 1 asks how a Kafka stream becomes a changelog and how the key is configured. Giannis doubts that Kafka Streams generates a changelog, and says correctness at scale is the real issue. Anton says Fluss can generate changelogs: read the Kafka stream with Flink, then insert it into the key-value tables with the mechanism he described, which he believes should work.

> 🔎 Added context: Kafka Streams does keep changelog topics, which it uses to restore its state stores. Giannis was answering from memory, so check the Kafka Streams documentation before relying on that part of the answer.

### Geo-replication and sampling
Participant 2 asks about geo-replication and about sampling one point every five minutes from a per-second stream. Giannis says there is no out-of-the-box geo-replication. Options are separate clusters with a Flink job that mirrors data, or object-storage paths, or a multi-cloud setup that the team is proposing. He says Fluss keeps only the hot data on local disk. The sampling question is not answered directly.

### Retrieving less data than stored
Participant 2 asks what happens when the data is larger than what is wanted, such as one row in ten. Giannis answers with predicate pushdown, querying as you would in a database. Anton adds that the server can prune by column and skip batches whose statistics show no matching values, and the client can filter further.

### The orchestration burden
Participant 3 asks how much orchestration is needed and whether Fluss hides it. Giannis says it happens behind Fluss and users need not manage it. Anton says the aim is to hide complexity and extra ETL, that Fluss is still young and "sometimes doesn't work", and that external tiering should be monitored. He also describes remote segment steering: a node stores the least data locally and tiers each closed segment to S3, with many trade-offs.

### Reusing Flink state
Participant 3 asks whether this removes the pain of Flink state. Giannis says that is the idea, that Fluss began by gathering Flink use cases, and that the team found more use cases than expected. He says that for Flink he does not know a better streaming storage today, while acknowledging that Kafka is everywhere. Both speakers work on Fluss, so these comparative claims are the speakers' own view and not an independent assessment.

## 🔑 Key takeaways
- The talk's streamhouse is a lakehouse-native architecture that combines streaming storage and open table formats in one system.
- Kafka is append-only and cannot express updates, so Flink needs a normalized changelog operator to reason about keys.
- The replicated log is the source of truth; RocksDB is a materialized index, and the prewrite buffer holds state that is not yet replicated.
- A CDC side vector costs 1 byte per row and is absent for append-only records, which lets readers filter on change type without reading row data.
- External Flink tiering adds orchestration but isolates resources; union reads join lakehouse history with real-time data.
- At Fresha, per the speakers, moving from a 20-minute materialization pipeline to StarRocks over tiered data with a three-month boundary cut cost and avoided duplicate copies, though the talk gives no figures.

## 🏗️ Architecture lens
| Aspect | In this article |
|---|---|
| TOGAF domains | Data (primary: one copy, changelog tables, hot/warm/cold tiers, lakehouse tiering); Application (Flink, Spark, StarRocks, Fluss as shared state, Kafka as the contrast); Technology (object storage, page cache, network interface, JVM boundary, Arrow memory layout). Business only indirectly: client-facing dashboards and auditing of model decisions. |
| Scope | Solution, with a broader claim. The Fluss design and the Fresha case are solution-level; the "single system for everything" claim is an enterprise-pattern claim supported by one company's case. |
| Stakeholders and concerns | Data engineers (orchestration, state, correctness at scale); analysts (DBT modelling burden); ML and feature teams (training/serving skew, auditing); platform operators (resource isolation, recovery, monitoring); Flink users (state management); end users of booking dashboards (latency and timeouts). |
| Frameworks and notations | None named as an architecture framework (no TOGAF, ArchiMate, BPMN or C4 mention). The article names the bronze/silver/gold layering convention and the Streamhouse pattern. |

### Decisions and trade-offs
- **External versus embedded tiering:** Fluss uses an external Flink tiering job, against an embedded option the speaker gives Kafka as an example. Cost: an extra job, a committer with parallelism one and more orchestration. Benefit: heavy tiering does not affect the main cluster.
- **Prewrite buffer for speculative writes:** writes proceed before replication to keep throughput high. Cost: a speculative view that may be rolled back, plus recovery logic for in-flight records.
- **CDC side vector versus per-row CDC mark:** Fluss stores a separate 1-byte-per-row vector. Cost: a second structure to maintain. Benefit: no cost for append-only data and server-side filtering without reading rows.
- **Externalized Flink state:** state moves to Fluss for shared reuse and faster recovery. Cost: jobs now depend on another system for their state.
- **Remote segment steering:** a node keeps the least data locally and tiers each closed segment to S3. Cost: recovery depends on remote storage; the speaker says there are many trade-offs.
- **Geo-replication:** none out of the box. Options are mirrored clusters with a Flink job, or object-storage paths, or a multi-cloud proposal. Cost: extra clusters and mirroring jobs.
- **Rust SDK for clients:** native Arrow handling without copies. Cost: maintaining several clients (Rust, C++, Python).
- **Fresha's DBT union view versus duplicating data:** the union view with a three-month boundary avoids duplicate copies and cost. Cost: modelling complexity for engineers and analysts, and staging tables for warm data.

### Foundations it rests on
- [Data Architecture](/foundations/data-architecture.md) — the talk's central concern is how data is structured and kept in one copy across hot, warm and cold tiers, which matches the definition; it applies to one streaming design, not to an enterprise inventory of data assets.
- [Architecture domain](/foundations/architecture-domain.md) — the talk covers the data and application domains in most depth, and touches technology through memory layout and network transfer.
- [Technology Architecture](/foundations/technology-architecture.md) — the talk discusses technology components in detail (page cache, DMA, object storage), which goes beyond the foundation's high-level description.
- [Application Architecture](/foundations/application-architecture.md) — Flink, Spark, StarRocks and Fluss are described as applications that share tables and state, which fits the definition.
- [Solution Architecture](/foundations/solution-architecture.md) — the Fresha case is a single, discrete solution, which is the scope the definition describes.
- [Enterprise Architecture](/foundations/enterprise-architecture.md) — the talk claims a single pattern could cover a whole data estate, which the definition's enterprise scope covers, though the evidence is one company; the article uses "enterprise" only for this broader claim.
- [Architecture](/foundations/architecture.md) — the talk uses "architecture" for the design of one system and its trade-offs, which is narrower than the foundation's general definition.

## 🏛️ For Kenji
> _This is an interpretation, not the author's._ For an architect, the useful question is where operational and analytical data should sit, and whether one copy reduces risk or concentrates it. It maps onto AI feature stores and governance, where the talk's changelog audit trail supports explaining model decisions. For the MBA, it touches the cost and ownership trade-offs of consolidating systems. The question it raises: if one system holds hot, warm and cold data, which governance controls (ownership, retention, lineage) follow the data between tiers?

## 📚 Reading plan
### From the article
- [Presentation: The Rise of the Streamhouse: Idea, Trade-Offs, and Evolution](https://www.infoq.com/presentations/apache-fluss-streamhouse-streaming-lakehouse) — the original transcript, to check the exact wording of any claim in this note.
### To go further
- Stream/table duality and changelogs — the model behind Fluss's log and KV tables.
- Write-ahead logs and change data capture — the primitives the talk builds on.
- Apache Arrow columnar format — why the column pruning and zero-copy claims depend on it.
- Federated serving over hot, warm and cold tiers — compare the Fresha design with other tiered serving patterns.

## 🔗 Concepts
- [Change data capture](/concepts/data/change-data-capture.md)
- [Write-ahead log](/concepts/data/write-ahead-log.md)
- [Tiered storage](/concepts/cloud-infra/tiered-storage.md)
- [Object storage](/concepts/cloud-infra/object-storage.md)
- [Batch vs stream processing](/concepts/data/batch-stream-processing.md)
- [Data warehouse, data lake and lakehouse](/concepts/data/data-warehouse-lake-lakehouse.md)
- [Feature store](/concepts/ai-ml/feature-store.md)
- [Stream-table duality](/concepts/data/stream-table-duality.md)
