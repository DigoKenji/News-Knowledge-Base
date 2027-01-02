---
type: Narration
title: 'Presentation: The Rise of the Streamhouse: Idea, Trade-Offs, and Evolution'
description: 'Audio episode (about 7 minutes) on the note "Presentation: The Rise of the Streamhouse: Idea, Trade-Offs, and Evolution".'
narrates: /notes/architecture/2027-01-02-the-rise-of-the-streamhouse-idea-trade-offs-and-evolution.md
lang: en
order: 1
est_minutes: 7
style: dialogue
notion_url: https://app.notion.com/p/449baf74172d8177b1b3f5a2d6cd8d39
---
A: {Upbeat, curious, leaning in} Today's pick is "The Rise of the Streamhouse: Idea, Trade-Offs, and Evolution", an InfoQ presentation by Giannis Polyzos and Anton Borisov. <short pause> Why should an architect care?

B: {Calm, confident explanation with natural pauses} Because it attacks a very common stack. Kafka carries events, Flink processes them, and the results get copied into a key-value store, a real-time analytics engine and a data lake. Every copy adds cost and latency.

A: {Thoughtful, slightly skeptical} So the pitch is one copy, where you only change how fresh it is. Is that really the claim?

B: {Steady, friendly} That's the claim. Both speakers work on or contribute to Apache Fluss, the system they're pitching, so treat their comparisons as their own view, not an independent review.

A: {Curious, reassured} Fair enough. Give me the thesis in plain words.

B: {Calm, confident explanation with natural pauses} Store each stream as a table with a changelog, then tier older data out to open table formats. <short pause> One table abstraction replaces the log, the state store, the serving database and the lake.

A: {Satisfied, summarizing} So one table, with different freshness levels. Where do they start?

B: {Explaining, patient} With the primitives. First, the write-ahead log, or WAL: an append-only record where every change is written before it's applied. If the database crashes, you replay that log to rebuild the latest state.

A: {Leaning in} Quick detour: how does that become a stream?

B: {Explaining} That's change data capture, CDC. Because the WAL records every operation, you can read it as a stream and forward each committed insert, update and delete downstream. |Right.|

A: {Skeptical, smiling} Kafka is a log too. Why not just use it?

B: {Calm} Kafka is append-only, so it can't express an update. It keeps the log, but not a primary key table. A processor like Flink has to add a normalized changelog operator. <short pause> That emits plus I for an insert, minus U and plus U for the old and new value of an update, and minus D for a delete.

A: {Half laughing} Minus U, plus U. <chuckles> Okay, that's a lot of symbols. Why does the speaker care so much?

B: {Explaining} Because with a changelog, the stream and the table are two views of one thing. That's stream-table duality. The changes are the stream, and the state they produce is the table. The talk says Fluss's key-value tables give this "exactly in one entity", not across two systems.

A: {Thinking aloud} And the storage side? Where does the lake fit?

B: {Explaining} Object storage, like S3, keeps named objects in flat buckets you reach over HTTP. On top of it sit open table formats such as Iceberg. That's a lakehouse: a data lake with warehouse features like transactions and schemas. Fluss adds a hot layer, and older data moves to warm and cold tiers. That's tiered storage. |Mm-hmm.|

A: {Surprised} Offloaded with zero copy? That sounds too good.

B: {Cautious} The talk says it, and I wouldn't push it further. <short pause> It gives no benchmarks. Now, the state problem. A stream-to-stream join usually keeps both inputs inside the processor, and that gets heavy.

A: {Curious} So how does Fluss help?

B: {Explaining} With Delta Join. Take orders joined with payments. Read the changelog of one side, then look up the matching key on the other side in Fluss, instead of holding both sides in Flink. Anton says this is related more to Flink, and it's possible today.

A: {Skeptical} RocksDB sounds like the real database, though.

B: {Firm, calm} By the talk's account, it isn't. RocksDB is a materialization, and the replicated log is the source of truth. A write looks up the last state, generates the changelog, and waits for replication. Until then, records sit in a prewrite buffer. |Hmm.|

A: {Quick, curious} What decides when a record counts as safe?

B: {Explaining} The high watermark. It's the position up to which the log is replicated. Only records below it count as durable and get flushed into RocksDB. After a leader change, the new leader recovers from a snapshot and replays the in-flight records.

A: {Gasping slightly} Wait, so writes go ahead before replication finishes?

B: {Calm} Yes, to keep throughput high. That's the speculative view, and it can roll back. <short pause> That's the trade-off.

A: {Upbeat} Now the columnar part. Why does the layout matter?

B: {Explaining} Arrow is a columnar memory layout, and Fluss's log uses the Arrow IPC streaming format. Because the data is columnar, the server can prune columns and partitions, and send only what's asked for. Kafka payloads are opaque bytes, so the client has to receive the whole record and filter it.

A: {Eager} Where does this show up in a real design?

B: {Confident, explaining} The Fresha case. Fresha is a booking provider in beauty, wellness and healthcare. Its dashboards handle 600,000 bookings, and the talk doesn't state the time window, at 3,000 requests per second. Some models have 20 to 30 joins.

A: {Dismayed} And the old design?

B: {Calm} CDC into Snowflake, with a materialization every 20 minutes, alongside Postgres. Timeouts at fifteen seconds meant clients reloaded pages when data wasn't cached. The new design uses StarRocks over hot native tables and cold lakehouse data, with a DBT view splitting them at a three-month boundary. The speaker says they saved a lot of money, but gives no figures.

A: {Curious, leaning in} And the AI angle? Feature stores come up.

B: {Explaining} A feature store serves one set of feature definitions to both training and online inference. The talk says teams often split Redis for real-time features from BigQuery or DynamoDB for history, and that split causes training/serving skew. Fluss offers row, columnar and vector stores. The talk gives no outcome for the company it cites.

A: {Serious, leaning in} What should make me nervous?

B: {Calm} Three things. Stacking specialised systems copies data, and cache invalidation gets harder. Then, DBT unification shifts the burden onto engineers shaping queries and analysts designing models. <short pause> And the speakers admit Fluss is still young, and that it "sometimes doesn't work". Monitor external tiering.

A: {Wry} Honest, at least. Geo-replication?

B: {Explaining} Nothing out of the box. You can mirror clusters with a Flink job, use object-storage paths, or try a multi-cloud setup.

A: {Warm, summarizing} Quick recap. The talk says a streamhouse should store each stream as a queryable table with a changelog. It tiers older data into open table formats. And it replaces a chain of streaming and batch systems with one abstraction. <long pause>

B: {Playful, inviting} Two to think about, Kenji. What's the difference between the replicated log and RocksDB, and which one is the source of truth? And in a Kafka stack, why does the client end up receiving whole records?
