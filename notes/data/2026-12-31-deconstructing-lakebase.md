---
type: Article Summary
title: Deconstructing Lakebase
description: Lakebase separates Postgres compute from lake storage, enabling instant branching, online buffer resizing and
  in-place lakehouse reads.
resource: https://www.databricks.com/blog/deconstructing-lakebase
tags:
- data
- write-ahead-log
- transactions-acid
- replication-partitioning
- caching
- serverless
- object-storage
- virtualization-containers
- data-warehouse-lake-lakehouse
- oltp-olap
- etl-elt-pipeline
- change-data-capture
- time-travel
- storage-engines-lsm-btree
- fault-tolerance
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-31T06:47:00-03:00'
sources:
- resource: https://www.databricks.com/blog/deconstructing-lakebase
  title: Deconstructing Lakebase
  author: David Wein
status: stable
source_url: https://www.databricks.com/blog/deconstructing-lakebase
source: Databricks
source_type: blog
published: '2026-12-28'
domain: data
concepts:
- write-ahead-log
- transactions-acid
- replication-partitioning
- caching
- serverless
- object-storage
- virtualization-containers
- data-warehouse-lake-lakehouse
- oltp-olap
- etl-elt-pipeline
- change-data-capture
- time-travel
- storage-engines-lsm-btree
- fault-tolerance
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/447baf74172d8184aae9f55f24b7fa64
---

## 🎯 Core thesis
Separating Postgres compute from lake-backed storage lets Lakebase provision, branch and autoscale quickly, and lets lakehouse engines read live Postgres data in place without ETL pipelines.

## 🧭 Why the author wrote it
The article starts from the fact that Lakebase is a serverless Postgres built on disaggregated storage, which creates new systems problems inside Postgres and new options for moving data between Postgres and the lakehouse. If the thesis is right, an operational database can scale elastically and be analysed without copying data, instead of being a fixed-size server fed by pipelines.

## Opening (before Part 1)
The article is adapted from a PGConf.EU 2026 talk. Databricks describes Lakebase as a fully managed, serverless PostgreSQL built on disaggregated storage that lives in the data lake. Per Databricks, this separation gives sub-second database provisioning, instant zero-copy branching, and compute that autoscales with workload demand. The post covers three parts: the Lakebase architecture, dynamic shared buffers, and LTAP (Lake Transactional/Analytical Processing).

> 🔎 Added context: Postgres's write-ahead log (WAL) is the ordered record of every change, and it is what a replica or recovery process replays to rebuild state.

## Part 1: The Lakebase architecture
Everything that follows builds on how Lakebase decouples Postgres compute from distributed storage.

### Disaggregated compute and storage
A traditional Postgres server owns both compute and local disk. Lakebase replaces this with disaggregated compute and multi-tenant distributed storage, which handles WAL ingestion, WAL replay and page materialization. Databricks says the service provisions a new cloud Postgres instance in under a second, supports instant branching and snapshots, and reduces total cost of ownership (TCO) through serverless autoscaling and integration with the Databricks lakehouse. The TCO claim is Databricks' own and the article gives no figures for it.

### Storage lives in the lake: Safekeepers and Pageservers
Storage is made of two distributed services backed by cloud object storage. Safekeepers receive WAL streamed from Postgres compute instead of a local disk, across three availability zones (AZs), so every committed transaction is multi-AZ durable at that layer. Pageservers then stream and replay the durable WAL to reconstruct base Postgres pages and serve page reads to compute. Pageservers persist materialized pages to object storage, such as Amazon S3, as immutable layer files.

The article's summary: transactions become durable at the Safekeeper layer, and materialized pages become durable in object storage. Lossless transcoding, which would convert rows into an open columnar format directly in object storage so analytical engines can query them without ETL, is on Databricks' roadmap and is not described as shipped.

### Read replicas that share storage
Because storage is disaggregated, a read replica attaches to the primary's shared storage. Adding a reader to a multi-terabyte database requires no data copy, and a new reader adds only compute. Safekeepers act as a WAL distribution service: they stream WAL both to the Pageservers and directly to attached read nodes. Read nodes do not write pages to their own disk. Their WAL replay only advances the replica's Log Sequence Number (LSN) and updates pages already in the buffer cache; a WAL record for a page not in cache is discarded. Replicas are asynchronous, trailing the primary by a small lag while keeping a consistent point-in-time snapshot.

> 🔎 Added context: The LSN is Postgres's position in the WAL stream, so "advancing the LSN" means the replica has applied changes up to that point.

> ❌ **Anti-pattern — full WAL replay to local disk on every replica:** each replica keeps an independent copy of the data and replays every WAL record into it. **Why people do it:** it is the standard Postgres replica design, and the article does not argue otherwise. **Consequence:** each reader multiplies storage cost and replay work in proportion to the data size. **Fix:** attach readers to shared storage so a reader adds compute only, as the article describes.

### Following the durability path
A single commit follows five steps:
1. A client modifies a row and issues COMMIT.
2. Postgres modifies the page in memory and generates the matching WAL records.
3. The WAL is staged and streamed in parallel to three Safekeepers across three AZs.
4. The Safekeepers persist the WAL using a quorum protocol. Once at least two AZs acknowledge durable writes, Postgres returns the transaction as committed without waiting on object storage.
5. The third Safekeeper catches up asynchronously, while quorum durability is already guaranteed.

The article's figure captions describe this as the backend waiting until WAL through the commit record is durable, and "a durable majority completes the commit." The key point is that the commit does not wait on object storage, only on a 2-of-3 AZ quorum.

### A note on local storage and durability
Every committed write in Lakebase is multi-AZ durable by default, so the commit path always crosses availability zones. The article warns that local NVMe benchmarks are misleading in isolation. Writing to local NVMe is fast, but its durability is confined to one node: lose the node and you lose uncommitted or unreplicated data. Matching AZ-failure resilience requires synchronous streaming replication across AZs, which puts cross-AZ network latency back into the commit path. A fair comparison must match durability and availability levels.

> ❌ **Anti-pattern — comparing latency at unequal durability:** benchmarking a single-node NVMe Postgres against a multi-AZ durable service as if they were equivalent. **Why people do it:** the local number is simple to measure and looks faster. **Consequence:** the faster-looking system is not protected against an AZ or node loss, so the comparison overstates its advantage. **Fix:** compare systems at equivalent durability and availability levels.

### Storage stays available across availability zones
Lakebase applies the same multi-AZ model to the read path. Across three AZs, Pageservers cache and apply WAL while three Safekeepers hold the durable write logs. If an entire AZ fails, Lakebase fails over to a warm Pageserver in a surviving AZ, and two Safekeepers keep write quorum. Materialized page layers sit in object storage, which the article describes as inherently multi-AZ available.

### Pageservers: a two-dimensional key space with WAL history
Lakebase Pageservers implement get_page_at_lsn rather than a simple get_page against static disk blocks. Every page read is addressed in two dimensions: the page key (the specific Postgres page, like a key-value lookup) and the LSN (the exact point-in-time version of that page in WAL history). Internally each Pageserver is a log-structured merge tree (LSM tree). Incoming WAL is kept in delta layers without rewriting full pages on every record, and background compaction merges layers into new page images to bound the cost of reconstructing a page. These immutable layers are what get persisted to object storage.

### Branching
The LSN-indexed design enables point-in-time reads and instant, zero-copy branching. A production database keeps a primary timeline of LSNs. Creating a development or schema-migration branch from a specific LSN copies no data. The branch shares all existing historical layers with the parent via copy-on-write storage, then records its own divergent LSN history. Later production writes advance the parent without affecting the branch. The branches are ephemeral.

### Autoscaling and scale to zero
Lakebase runs Postgres inside isolated microVMs with strong security boundaries. Users set minimum and maximum compute bounds rather than a fixed instance size, and Lakebase autoscales CPU and memory to match active demand. When a database is idle, compute scales to zero, which stops compute billing, and wakes quickly on the next connection.

## Part 2: Dynamic shared buffers
From the outside, autoscaling is simple: the microVM receives more CPU and RAM. Inside PostgreSQL, using that memory is harder, because Postgres needs shared buffers that can grow and shrink while the database is live.

### Why scaling compute isn't enough
Adding RAM to the VM does not give PostgreSQL more buffer cache. Without online resizing, the host has scaled but Postgres stays at the memory size it booted with. Effective autoscaling therefore requires dynamic shared buffers.

> ❌ **Anti-pattern — scaling the host without scaling the cache:** adding memory to the VM and assuming Postgres will use it. **Why people do it:** the host metrics improve, so the scale-up looks complete. **Consequence:** the database keeps its boot-time buffer size and gains nothing from the extra RAM. **Fix:** make shared buffers resizable online, as the article proposes.

### A quick review of Postgres shared buffers
Postgres allocates shared memory so every backend process can reach a common cache of data pages. It has four main parts: the buffer pool (page-sized frames where rows are read and modified), buffer descriptors (metadata for each buffer's contents and state), a buffer lookup hash table (mapping page tags to frames), and auxiliary shared structures. In stock Postgres all of these are sized once at startup through the shared_buffers parameter and cannot be resized without a restart.

### What it takes to make shared buffers dynamic
The article lists five capabilities a dynamic design needs:
- OS memory reclamation: returning unused physical pages to the operating system.
- Online pool resizing: growing and shrinking the buffer and descriptor arrays.
- Concurrent backend coordination: resizing safely while backends read, write and pin buffers.
- A resizable buffer hash table: a lookup table that shrinks with the pool instead of holding dead memory.
- Zero steady-state regression: buffer access is one of the hottest paths in Postgres, so the design must add no overhead when no resize is happening.

### A community effort
Dynamic shared buffers is an open PostgreSQL community initiative. The design began in 2024 with an initial proposal from an outside community contributor, followed by several design iterations with another community collaborator. In 2026 a PostgreSQL community developer validated and refined the shared memory model, and foundational primitives for shared memory allocation and shrinking were committed for PostgreSQL 19. After discussions at PGConf.dev 2026, the Databricks team contributed two complementary patches on top of the PG19 groundwork: shared buffer resizing, which advances the existing community proposal rather than competing with it, and a resizable hash table called DynaTable. The article's timeline figure gives: 18 Oct 2024 initial proposal; 2025 to Jan 2026 rework; Feb 2026 onward design review; spring 2026 shared-memory groundwork merged (PG19); summer 2026 Databricks patches submitted, proposed and not merged.

### Managing shared memory: mmap, madvise, and mprotect
The new design adds a static GUC, max_shared_buffers, which sets the ceiling for shared buffers rather than the active allocation. Three Linux system calls manage the physical memory behind that ceiling. At startup Postgres uses mmap to reserve the full virtual address space for max_shared_buffers without backing it with pages. At boot it backs only the static structures (such as those sized by max_connections) plus the initial shared_buffers. To grow, it calls madvise with MADV_POPULATE_WRITE to back more of the range. To shrink, it calls madvise with MADV_REMOVE to release pages to the OS. Because the virtual address space never moves, core Postgres structures stay largely unchanged; the design plugs and unplugs physical memory behind them. Each backend uses mprotect to set page permissions (PROT_NONE, read-only or read-write) in step with population and removal, so no backend touches unbacked memory during a resize. Early proposals used per-backend address spaces with pointer indirection, which the article says added substantial complexity.

### How the shared buffer data structures are laid out
Shared buffers are fast because they are flat arrays indexed from 0 to N (now max_shared_buffers). A buffer is addressed directly by its slot: descriptor 7 always maps to frame 7. The descriptor records the page identity and runtime state (dirty or clean, I/O state, locks, pin count), and the frame holds the 8 KB page. Other proposals allocated segmented groups of arrays on each resize; the settled design keeps the flat layout and tracks how much of each array is populated versus reserved.

### Growing
Growing is straightforward. To expand from 100 to 1,000 buffers, Postgres calls madvise(MADV_POPULATE_WRITE) to back slots 100 through 1,000, updates mprotect permissions, and publishes the new upper bound so backends can allocate into the new range immediately.

### Shrinking
Shrinking is harder because active backends may hold references to pages in the retiring range. Shrinking from 1,000 buffers to 100 runs in four coordinated stages:
1. Halt new allocations: backends stop placing newly read pages into slots 100 to 1,000.
2. Drain unpinned buffers: once all backends acknowledge the lower ceiling, Postgres evicts unpinned buffers in the range.
3. Wait for pinned buffers: a backend holds a buffer pin while it uses a direct pointer into a page's tuples, which prevents vacuum or eviction from moving that memory. Postgres does not abort active queries; it keeps evicting unpinned pages and waits for pins to release.
4. Protect and unplug: when all pins clear, every backend applies mprotect to block access to the range, and Postgres calls madvise(MADV_REMOVE) to return the memory to the OS.

The article says that once the protocol is in place, shrinking the buffer and descriptor arrays is the cleanest part of the project. The harder bottleneck is the buffer lookup hash table.

### The buffer table: from DynaHash to DynaTable
Postgres uses DynaHash, a general-purpose bucket-splitting hash table, for its buffer lookup table. The article calls DynaHash poorly suited to this hot path and very hard to shrink. Keeping it statically sized at max_shared_buffers, as earlier patch sets did, wastes memory when a database scales down. Databricks reports the following DynaHash footprint when shared_buffers scales down to 1 GiB of active buffers:

| max_shared_buffers | DynaHash memory footprint | Overhead at 1 GiB active shared_buffers |
| --- | --- | --- |
| 1 GiB | ~8 MiB (figure), under 10 MB (text) | ~0.78% (figure), under 1% (text) |
| 2 GiB | ~16 MiB | ~1.56% |
| 4 GiB | ~32 MiB | ~3.13% |
| 8 GiB | 64 MB | ~6% (figure: ~6.25%) |
| 16 GiB | ~128 MiB | ~12.5% |
| 32 GiB | ~256 MiB | ~25% |
| 64 GiB | 512 MB | ~50% |

The article's comment: spending 512 MB on a hash table to index 1 GB of active buffers is untenable for serverless autoscaling. A Databricks intern implemented DynaTable, a shrinkable hash table built around the linear-array pattern of shared buffers. Most DynaHash memory goes to scattered elements of about 48 bytes each, linked by C pointers and managed through free lists. DynaTable removes both free lists and pointer chasing by aligning hash elements one-to-one with the buffer array: buffer frame 7, buffer descriptor 7 and hash element 7 share one index. Bucket heads and chain links store integer indexes rather than pointers, with -1 marking the end of a chain. Shrinking from 9 buffers to 5 means lowering the max entry index and unplugging slots 6 to 9 with the same madvise and mprotect mechanism.

Databricks' microbenchmarks show these results (the figure gives ns per operation and CPU cycles):
- Lookup: 20.0 ns (58 cycles) down to 16.2 ns (47 cycles), 1.23x faster. The text puts this at 23% faster, about 11 cycles saved per lookup.
- Insert: 29.2 ns (85 cycles) down to 11.1 ns (32 cycles), 2.63x faster.
- Delete: 77.2 ns (224 cycles) down to 12.5 ns (36 cycles), 6.18x faster.

Databricks says end-to-end query impact varies by workload. It says DynaTable is fully shrinkable while making one of Postgres's hottest paths faster. The patch is on the pgsql-hackers mailing list, and the team is working with community developers to target PostgreSQL 20.

### Performance impact of resizing
To test the zero-regression requirement, Databricks ran continuous pgbench workloads across a 4 GB to 64 GB grow and a 64 GB to 4 GB shrink. Throughput stayed within normal baseline jitter. During growth it dipped to a minimum of 0.94 of the pre-resize mean, and shrinking showed no discernible degradation. Per Databricks, growing and shrinking the buffer pool and DynaTable causes no measurable disruption to active queries.

## Part 3: LTAP
Dynamic shared buffers make the compute layer elastic. Part 3 returns to storage. Because Lakebase persists Postgres pages in cloud object storage, operational Postgres and lakehouse compute can share data directly, without moving it through traditional ingestion pipelines. This underpins LTAP, Lakebase's architecture for unifying lakehouse data and live Postgres workloads over shared object storage.

### Bulk loading lake data into Postgres
A common pattern is feature serving. Teams keep large datasets in open lakehouse formats such as Delta Lake or Apache Iceberg, and load a gold-layer subset into Postgres for millisecond point lookups by online applications. Traditionally this means Apache Spark runs parallel reads and parallel COPY operations into the live primary. The primary must parse rows, build heap pages, update indexes, generate and flush WAL and push writes to storage, while still serving production queries. This ingestion cost competes with live traffic, so teams usually schedule bulk loads in off-peak maintenance windows.

> ❌ **Anti-pattern — bulk loading through the live primary:** running parallel COPY from Spark into the same Postgres writer that serves the application. **Why people do it:** it is the standard way to get data into Postgres, and the article does not argue it is unusual. **Consequence:** the load competes with live traffic and forces off-peak scheduling. **Fix:** build the Postgres pages offline and attach them, as in the next section.

### Flipping it: building Postgres pages in Spark
With LTAP, synced tables have their Postgres pages built offline in Spark and attached to Postgres through object storage, bypassing the primary writer. Spark executors run a sandboxed Postgres engine to read the lakehouse dataset and construct native Postgres heap pages and primary key indexes, then write the page files straight to object storage. Lakebase coordinates metadata in three steps:
1. Before Spark builds the pages, Lakebase creates a hidden table in Postgres and gets its Object Identifier (OID), which Spark embeds in the page structures.
2. When Spark deposits the page files in object storage, Lakebase tells the Pageservers to register and cache them.
3. Inside Postgres, Lakebase atomically swaps the live table's data with ATTACH PARTITION and DETACH PARTITION.

Applications see the new snapshot at once, with zero downtime and no compute or WAL load on the active primary. The article's phrase: with LTAP, the primary becomes a client of storage. Spark builds the Postgres state, and the primary only publishes it.

### No impact on Postgres, and much faster
Comparing CPU, memory and WAL bandwidth during a traditional COPY import against an LTAP synced-table load, COPY drives heavy resource use on the primary, while LTAP registers no measurable load on Postgres. Databricks reports these load times:

| Workload | Traditional method | LTAP synced tables |
| --- | --- | --- |
| Internal benchmark (1 TB) | 8 hours (COPY) | 4 minutes |
| Production customer (about 1B rows) | more than 8 hours (JDBC pipeline) | 10 minutes (zero impact on live Postgres) |

### Shared storage works in both directions
Because Postgres pages sit in shared object storage, data flows both ways. Spark can write Postgres pages into the lake, and analytical engines can read live Postgres pages directly from it. Lakehouse//RT, Databricks' real-time data warehouse engine, reads Postgres pages from object storage and Pageservers while coordinating with the primary to return up-to-date, transactionally consistent analytical results. The article contrasts this with most integrations, such as pg_duckdb, which pull lakehouse data into Postgres to run analytics locally. LTAP reverses the direction: live Postgres data goes into the warehouse engine without copying or duplicating storage.

### Reading Postgres data in place
In a traditional setup, querying operational data from a warehouse needs Change Data Capture (CDC) or mirroring pipelines, which add operational overhead and replication lag. With LTAP, Lakebase compute handles OLTP writes to shared storage, and Lakehouse//RT reads those pages in place. The engine parses native Postgres page layouts and applies Postgres Multi-Version Concurrency Control (MVCC) visibility rules to filter rows, which the article says gives fresh, consistent analytical reads with no sync pipelines.

> ❌ **Anti-pattern — mirroring operational data into the warehouse:** copying live Postgres tables into the analytics store through CDC or mirroring jobs. **Why people do it:** the warehouse cannot read the operational store directly. **Consequence:** operational overhead and replication lag between the two copies. **Fix:** read the shared pages in place, as LTAP does. The article presents this as the alternative to CDC pipelines, not as a general rule.

### MVCC snapshots for correct, consistent reads
Reading live pages safely needs more than reading storage at an LSN. Pages at a given LSN can contain uncommitted or aborted tuples, so visibility depends on Postgres transaction state, including the commit log (CLOG). Before scanning storage, Lakehouse//RT does a lightweight metadata-only handshake with Postgres:
1. The driver requests table catalog metadata, statistics, a read LSN and an MVCC snapshot.
2. The MVCC snapshot is a small structure with active transaction IDs (XIDs) and visibility boundaries, so no data is copied.
3. The engine reads the pages from Pageservers and object storage and applies full Postgres MVCC filtering to return a consistent result set.

> 🔎 Added context: A transaction ID (XID) identifies one database transaction; MVCC visibility uses XIDs to decide which row versions a given reader is allowed to see.

### Performance: TPC-H
Databricks benchmarked TPC-H at scale factor 10 (SF10) in three configurations, normalized to Lakehouse//RT on native Delta Lake tables:

| Execution engine and storage format | Relative total query time (lower is better) |
| --- | --- |
| Lakehouse//RT on Delta Lake (native columnar) | 1x |
| Lakehouse//RT on live Postgres pages (LTAP) | 3.3x |
| PostgreSQL (row-oriented execution) | 33x |

Per Databricks, reading row-oriented Postgres pages is slower than native columnar Delta execution, but Lakehouse//RT on live Postgres storage runs about 10x faster than executing the same queries on Postgres. The claim is that teams can join lakehouse tables with live operational data in one engine without ETL. These are Databricks' own benchmark results on one workload.

## Wrapping up
Separating compute from storage gives Lakebase its serverless experience: sub-second provisioning, instant zero-copy branches and compute that autoscales to zero. It also drives core changes inside PostgreSQL and enables storage-level integration with the lakehouse.

- Dynamic shared buffers address the compute side. A running instance can grow and shrink shared_buffers as compute scales, with no restart and, per Databricks, no measurable workload disruption. Databricks' shared buffer resizing and DynaTable patches are being developed in the open on pgsql-hackers.
- LTAP addresses the data movement side. Postgres and the lakehouse share object storage, so data moves both ways without pipelines. Spark writes Postgres pages directly to load terabytes in minutes through synced tables, and Lakehouse//RT reads live pages in place with full MVCC visibility, removing duplicate copies and CDC lag.

## 🧠 Mental models
### Separate raw speed from durability
**The model:** A fast local disk is not the same as a durable commit. Durability depends on how many failure domains hold the data.
**How to apply it:** Compare systems at the same durability and availability level, such as single-node NVMe against a multi-AZ quorum.

### Flat arrays where the index is the identity
**The model:** Buffer descriptor 7, buffer frame 7 and hash element 7 share one array index, so nothing needs pointers or free lists to find them.
**How to apply it:** When a structure must shrink, prefer index-addressed arrays over pointer-linked nodes, so shrinking means lowering a bound and unmapping the tail.

### Reserve the ceiling, populate on demand
**The model:** Reserve the full address range at startup without backing it, then back or unback pages as load changes, with access permissions enforcing what is valid.
**How to apply it:** Separate a static maximum from the active allocation, and make every change to the active part go through one coordinated protocol.

### Branch on a timeline, not a copy
**The model:** A branch shares history with its parent up to a point in time, then records its own divergent history.
**How to apply it:** Create development or migration environments from a chosen point in the timeline, and accept that they are often ephemeral.

### The primary as a client of storage
**The model:** Build the expensive state elsewhere and let the primary only publish it by attaching it.
**How to apply it:** Move bulk loads out of the write path, so the live writer serves traffic and does not also absorb ingestion cost.

## 🔑 Key takeaways
- Lakebase separates Postgres compute from multi-AZ storage: commits are durable on a 2-of-3 AZ Safekeeper quorum, and pages persist in object storage.
- Read replicas attach to shared storage, so a new reader adds compute, not a copy of the data.
- Postgres must be taught to resize shared buffers online, because adding host RAM alone leaves the cache at its boot size.
- A general-purpose hash table keeps much of its memory after a scale-down; DynaTable's index-aligned design removes that cost and speeds lookups, inserts and deletes in Databricks' microbenchmarks.
- Synced tables build Postgres pages in Spark and attach them to the live database, which Databricks reports cuts 1 TB loads from 8 hours to 4 minutes with no measurable load on the primary.
- Lakehouse//RT can read live Postgres pages in place, applying MVCC rules through a metadata-only handshake, so analytics needs no CDC pipeline. Databricks reports this at 3.3x Delta time on TPC-H SF10 in its own benchmark.

## 🏛️ For Kenji
_This is an interpretation, not the author's._ For an architect, the useful pattern is the split between a durable shared storage layer and replaceable compute, which changes where scaling, backup and analytics decisions can be made. Where lakehouse and operational data currently meet through CDC or nightly jobs, LTAP's model is worth comparing against those pipelines on lag, cost and blast radius. The open question it raises is how much of the design depends on one vendor's storage layer, and how portable the shared-page approach would be if the data had to leave the platform.

## 📚 Reading plan
### From the article
- [LTAP overview](https://docs.databricks.com/aws/en/oltp/projects/ltap-overview) — the architecture this post builds toward, from the product docs.
- [Lakebase architecture](https://docs.databricks.com/aws/en/oltp/projects/architecture) — the reference for the Safekeeper and Pageserver layers.
- [Neon architecture overview](https://neon.com/docs/introduction/architecture-overview) — the upstream design that Lakebase builds on.
- [Dynamic shared buffers patch](https://commitfest.postgresql.org/patch/6652/) — the open patch that the Part 2 design is tracked in.
- [Rethinking read replicas in the Lakebase architecture](https://www.databricks.com/blog/rethinking-read-replicas-lakebase-architecture) — how Safekeepers distribute WAL to read nodes.
- [Dispelling LTAP myths](https://www.databricks.com/blog/dispelling-ltap-myths) — the vendor's rebuttal of common objections to LTAP.
- [Synced tables](https://docs.databricks.com/aws/en/oltp/projects/sync-tables) — the bulk-load mechanism behind the 10-minute and 4-minute load figures.
- [pg_duckdb](https://github.com/duckdb/pg_duckdb) — the contrasting approach that pulls lakehouse data into Postgres.
### To go further
- Postgres shared memory and buffer manager internals — needed to judge the dynamic buffers design on its merits.
- Copy-on-write storage and LSN-indexed page reconstruction — the core ideas behind instant branching and point-in-time reads.
- Multi-Version Concurrency Control (MVCC) and the commit log — required to follow how an external engine reads live pages correctly.

## 🔗 Concepts
- [Write-ahead log](/concepts/data/write-ahead-log.md)
- [Transaction and ACID](/concepts/data/transactions-acid.md)
- [Replication and partitioning (sharding)](/concepts/backend-systems/replication-partitioning.md)
- [Caching](/concepts/backend-systems/caching.md)
- [Serverless](/concepts/cloud-infra/serverless.md)
- [Object storage](/concepts/cloud-infra/object-storage.md)
- [Virtualisation and containers](/concepts/cloud-infra/virtualization-containers.md)
- [Data warehouse, data lake and lakehouse](/concepts/data/data-warehouse-lake-lakehouse.md)
- [OLTP vs OLAP](/concepts/data/oltp-olap.md)
- [ETL / ELT and data pipeline](/concepts/data/etl-elt-pipeline.md)
- [Change data capture](/concepts/data/change-data-capture.md)
- [Time travel](/concepts/data/time-travel.md)
- [Storage engines: LSM-trees and B-trees](/concepts/data/storage-engines-lsm-btree.md)
- [Fault tolerance and redundancy](/concepts/backend-systems/fault-tolerance.md)
