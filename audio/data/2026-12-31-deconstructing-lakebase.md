---
type: Narration
title: Deconstructing Lakebase
description: Audio episode (about 8 minutes) on the note "Deconstructing Lakebase".
narrates: /notes/data/2026-12-31-deconstructing-lakebase.md
lang: en
order: 3
est_minutes: 8
style: dialogue
notion_url: https://app.notion.com/p/447baf74172d8184aae9f55f24b7fa64
---
A: {Upbeat, curious, leaning in} Today's pick is "Deconstructing Lakebase," by David Wein at Databricks, adapted from a 2026 Postgres conference talk. Why should an architect care? It argues you can rebuild a database around shared storage and get things normally considered impossible.

B: {Calm, confident} Right. Lakebase is serverless Postgres, meaning you don't manage servers, and its storage lives in the data lake instead of on a disk bolted to one machine. <short pause> That one change makes the rest possible.

A: {Surprised, half laughing} Serverless Postgres living in the lake? That sounds slow.

B: {Reassuring, steady} The article claims the opposite. New instances provision in under a second, and branching is instant with no data copied. |Mm-hmm.|

A: {Thoughtful, slowing down} So what's the thesis, in plain words?

B: {Calm, explaining} Split the Postgres compute from its storage, and you can provision, branch and autoscale quickly. Lakehouse engines can then read live Postgres data in place, with no extract, transform, load, ETL, pipeline in between.

A: {Dry, checking} So the database stops being a fixed server that pipelines keep feeding. Got it.

B: {Calm, explaining} Exactly. Traditional servers own compute and local disk together. Lakebase separates them, and a multi-tenant storage layer handles the write-ahead log and builds pages.

A: {Interrupting, curious} Quick detour first. What's a write-ahead log?

B: {Patient, clear} An append-only record of every change, written before the data itself changes. <short pause> After a crash, you rebuild state by replaying it.

A: {Curious} So where does that log go?

B: {Calm} To Safekeepers, spread across three availability zones, which are physically separate failure domains in one cloud region. |Mm-hmm.| Pageservers replay that durable log into pages and store them as immutable files in object storage, like Amazon S3.

A: {Pushing back} Wait, committed data lives in the log, and pages live in S3?

B: {Calm} Yes. Transactions become durable at the Safekeeper layer, and pages become durable in object storage. Converting rows to an open columnar format in the bucket is only a roadmap item.

A: {Curious, leaning in} What about read replicas? Usually that means copying the whole database.

B: {Explaining} The article calls that an anti-pattern. Here a reader attaches to shared storage, so adding one adds compute, not data. <short pause> Readers update only pages already cached, and each keeps a consistent point-in-time snapshot.

A: {Surprised, half laughing} Uncached records just get dropped? <chuckles> That's bold.

B: {Calm} The article describes that behavior without dwelling on it.

A: {Curious} Walk me through one commit.

B: {Calm} One client changes a row and issues COMMIT. Postgres writes the matching log records, streamed in parallel to three Safekeepers. Once two confirm durable writes, the transaction is committed. <short pause> The third catches up later.

A: {Interrupting} So the commit never waits on object storage?

B: {Emphatic} Right. It waits on a two-of-three quorum, not on S3. That's the key point.

A: {Skeptical} Then why does the article warn about benchmarks against local NVMe, a fast solid-state drive interface?

B: {Explaining} Local NVMe is fast, but its durability lives on one node. Lose that node and you lose anything unreplicated. |Oh.| Matching zone-failure protection means synchronous replication across zones, which puts cross-zone latency back in the commit path. So compare systems at the same durability level.

A: {Half laughing} So one node against a multi-zone service is apples to oranges. <chuckles>

B: {Dry} Exactly. The faster-looking system isn't protected the same way.

A: {Upbeat, moving on} Part two: dynamic shared buffers. Autoscaling sounds simple, more CPU and RAM. What's the catch?

B: {Calm} Extra RAM doesn't give Postgres a bigger cache. Its shared buffers are sized at boot. <short pause> So buffers must resize online, or the scale-up is wasted.

A: {Curious} Resizing memory under live queries sounds dangerous.

B: {Explaining} Shrinking is the hard direction. Quick detour: a pin marks a page a backend is actively using, so it can't be evicted. Postgres evicts unpinned pages, waits for pins to clear, then releases the memory. |Right.|

A: {Curious} And the lookup table that maps pages to buffers?

B: {Calm} It's a general-purpose hash table that's hard to shrink. Databricks built DynaTable, which aligns each hash slot with its buffer index, so shrinking means lowering a bound. Its microbenchmarks show inserts about two and a half times faster, and deletes about six times faster.

A: {Dry} Microbenchmarks, though. What about real workloads?

B: {Calm} Databricks says the effect varies. In a test growing from four to sixty-four gigabytes and back, throughput dipped to about ninety-four percent of baseline during growth, and shrinking showed no clear degradation. The patches are proposed, not merged.

A: {Upbeat} Part three: Lake Transactional/Analytical Processing, LTAP. What's the core idea?

B: {Calm} Pages sit in shared object storage, so live Postgres and lakehouse compute touch the same data. Nothing is pushed through ingestion pipelines.

A: {Curious, leaning in} How do teams load lake data into Postgres today?

B: {Explaining} Usually Spark runs parallel COPY into the live primary. That competes with production traffic, so loads wait for off-peak windows.

A: {Pushing} So what's the flip?

B: {Explaining} Spark builds the Postgres pages itself and writes the files to object storage. Lakebase registers them, then swaps the live table's data atomically with attach and detach partition. The primary just publishes the state.

A: {Surprised} One terabyte in four minutes, instead of eight hours?

B: {Emphatic} That's the internal benchmark. One production customer's billion-row load dropped from more than eight hours to ten minutes, with zero impact on live Postgres.

A: {Curious} And the reverse: can analytics read live pages?

B: {Explaining} Lakehouse//RT, Databricks' real-time warehouse engine, reads Postgres pages in place. Normally you'd need change data capture, CDC, which streams committed changes out as events, adding lag.

A: {Skeptical} Reading live pages could return uncommitted rows, though.

B: {Calm} That's why multi-version concurrency control, MVCC, matters. Quick detour: it keeps several versions of each row, and each reader sees only those visible to its snapshot. <short pause> The engine does a metadata handshake, then applies full Postgres visibility rules.

A: {Thoughtful} So no sync pipeline, and the results are still consistent.

B: {Calm} On TPC-H, a standard analytics benchmark, live Postgres pages took about three point three times the query time of native Delta Lake tables. Plain Postgres was about thirty-three times slower. |Right.| Those are Databricks' numbers, on one workload.

A: {Curious, leaning in} Where does this show up in a system you'd design?

B: {Explaining} Anywhere you'd otherwise run a nightly sync or a separate serving store. The article's examples: a gold-layer subset loaded for millisecond lookups, and ephemeral branches for development or schema migrations.

A: {Serious, slowing down} Watch out. Which mistakes does the article flag?

B: {Calm} Scaling the host without the cache, so extra RAM sits idle. Comparing latency at unequal durability. And bulk loading through the live primary.

A: {Curious} And mirroring operational data into the warehouse?

B: {Explaining} That's another one. It creates a second copy and replication lag. The article offers reading shared pages in place as the alternative to CDC, not as a universal rule.

A: {Warm, summarizing} <long pause> Quick recap. Separating compute from storage gives Lakebase fast provisioning, instant branches and scale to zero. Dynamic shared buffers make compute elastic, and LTAP removes pipelines between the lake and live data. The result is an operational database you can scale and analyze without copying it.

A: {Encouraging, slowing down} Two questions to chew on. Why does a commit wait on two of three Safekeepers, not object storage? And why does shrinking wait for pins, and what does DynaTable change?
