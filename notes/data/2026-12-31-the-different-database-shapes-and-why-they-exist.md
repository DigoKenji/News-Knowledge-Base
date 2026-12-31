---
type: Article Summary
title: The Different Database Shapes and Why They Exist
description: Database shape should follow access patterns and which facts must change together, not SQL or NoSQL labels.
resource: https://blog.bytebytego.com/p/the-different-database-shapes-and
tags:
- data
- data-model
- transactions-acid
- replication-partitioning
- consistency-models
- object-storage
- tiered-storage
- embedding
- semantic-search
- inverted-index
- transactional-outbox
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-31T06:47:00-03:00'
sources:
- resource: https://blog.bytebytego.com/p/the-different-database-shapes-and
  title: The Different Database Shapes and Why They Exist
  author: ByteByteGo
status: stable
source_url: https://blog.bytebytego.com/p/the-different-database-shapes-and
source: ByteByteGo
source_type: blog
published: '2026-12-24'
domain: data
concepts:
- data-model
- transactions-acid
- replication-partitioning
- consistency-models
- object-storage
- tiered-storage
- embedding
- semantic-search
- inverted-index
- transactional-outbox
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/447baf74172d8194ba7ccb25014a42cb
---

## 🎯 Core thesis
The right database shape follows from the access pattern (what a request knows, what it must return, how often it happens and how long the caller can wait) and from which facts must change together, not from the SQL or NoSQL label.

## 🧭 Why the author wrote it
Teams often pick a database by its label and then discover slow reads, stale copies or a missing reverse lookup. The article starts with a music app and then walks through other domains to show that each database shape makes some operations cheap and others expensive. If the thesis is right, the first design step is to write down the questions the system must answer, not to choose a product.

## Introduction: the playlist and the reverse lookup
The article opens with a music app that holds 10 million playlists, each stored as an ordered list of song IDs. Showing a playlist is easy, but when a record label withdraws a song, finding every playlist that contains it means opening all 10 million lists. The article's eight topics are: when you need an index, when data should live together, when a key is enough, what happens when one key leads to millions of records, the spike inside an average case, tracing a faulty item through queries, searching by words and meaning, and when a second database is worth running.

### Index
An index is an extra structure kept beside the data that answers a lookup from a different direction. Here the author keeps a list of playlists for each song, so a song ID leads straight to the relevant playlists. Reads get much faster, but every write must also update the index, and the index occupies storage. The trade is always read speed bought with write work and space.

## When Do You Need an Index?
An overnight scan is a reasonable answer if a label withdraws a song once a year. If every song page displays the playlists featuring it, the index must be ready whenever someone opens the page. The question is therefore how often the lookup happens, not only whether it is possible.

### Access pattern
An access pattern describes what is known when a request arrives, what the response must contain, how often the request is made and how long the caller can wait. The author treats these four facts as the real drivers of design. SQL and NoSQL tell us little about them: SQL is a language for querying and changing data, while NoSQL groups systems that work in very different ways.

### Write frequency
Write frequency matters as much as read frequency. Thousands of people editing a shared playlist during a live event keep its index far busier than a single listener would. An index that is cheap for one user can become the bottleneck under that write load.

By a database type, the author means how the system organises data and which operations that setup makes easy. The first decision is which facts and data points should be kept together.

## When Should Two Data Points Live Together?
A customer moves from New York to San Francisco. Their address can change, but should the address on an invoice issued last year change too? The author's answer is no, and the rest of the section explains how different databases make that answer easy or hard.

### Relational model and joins
A relational database represents facts in tables. Each customer has a row with a unique ID, and each invoice carries that ID; a join matches the IDs to bring both into one result. The model was introduced partly so developers can work independently of the physical layout: you ask which customers bought an item last month and the database chooses which tables and indexes to read. It can also enforce rules, such as a foreign key that stops an invoice from referring to a customer who does not exist.

### Transactions
A transaction can save an invoice and its line items together, so a failure halfway through leaves neither. 🔎 Added context: a transaction is a group of reads and writes that either all take effect or none do; the A in ACID stands for this atomicity.

### Document model
A document database stores a record with nested fields and lists. An invoice document can hold the billing address, the items, their quantities and the prices charged at the time of purchase, plus optional delivery instructions. The whole invoice is fetched in one operation, and individual fields remain queryable. In some of these systems a write to one document is atomic, and transactions across documents exist but generally cost more.

> ❌ **Anti-pattern — Copying a changing value into every record:** copying a customer's current phone number into every invoice. **Why people do it:** it keeps each record self-contained and quick to print. **Consequence:** hundreds of copies must be corrected when the number changes. **Fix:** keep one current copy and reference it, unless the value must be frozen as it was at the time, like a billing address.

> ❌ **Anti-pattern — Re-deriving historical facts from current data:** printing every invoice by joining the customer's current address. **Why people do it:** the join keeps a single source of truth, which is the normal relational habit. **Consequence:** last year's invoice now shows San Francisco. **Fix:** store the billing address on the invoice as the value it had at purchase.

The author adds that an invoice address can be preserved in a relational table too. The design question is whether two values that happen to be equal today should always change together.

## When is a Key Enough
When a user clicks a shortened link, the system has the short code, such as "k7p", and needs the destination URL. That is the case a key is built for.

### Key-value store
A key-value database stores a value under a unique key. A distributed store uses the key to work out which server holds the value, so different servers handle different groups of keys. Looking up by anything else, such as a domain name buried inside the destination, means checking every value unless you add an index.

> ❌ **Anti-pattern — Assuming an even spread of keys means an even spread of load:** a million keys distributed evenly across servers. **Why people do it:** hashing spreads keys evenly, so the cluster looks balanced. **Consequence:** one exceptionally popular key, such as a viral link, still sends its traffic to one place. **Fix:** the article names the problem but does not give a fix; hot-key handling is the next topic to research.

### Read consistency
When the owner corrects a destination and someone clicks the link immediately, the question is how soon a reader can see the change. The default read from a table may briefly return the old value, while a strongly consistent read returns the completed change. A global secondary index on the domain name supports only eventual consistency, so it can lag behind the table while updates propagate over the network.

🔎 Added context: eventual consistency means that replicas or indexes catch up once writes stop, so reads in the meantime can return older values. A strongly consistent read waits for or reads from the authoritative state.

> ❌ **Anti-pattern — Treating a lagging index as current:** querying a domain-name index right after a correction and assuming it shows every change. **Why people do it:** the index looks like the table it was built from (implied by the article). **Consequence:** the old destination can still appear in results. **Fix:** use a strongly consistent read for the item itself, and accept the lag knowingly where the index serves discovery only.

### Object storage
A video service knows what to fetch when someone presses Play. The value can be a large recording, and object storage lets the service store a file's contents and metadata under a key and move older recordings to cheaper storage. These stores provide strong read-after-write consistency: once an upload succeeds, a later read can access it. The risk is the gap between stores. If the application crashes before saving the video's catalogue entry in a separate database, viewers have no way to find the file. A periodic check can find these unlisted recordings so they can be published or removed.

## What If One Key Leads to Millions of Records
A chat application could store a whole conversation under one channel ID. For a group with twenty messages that is convenient. Loading five years of history to read the latest fifty messages is not.

### Wide-column database
Wide-column databases grew out of the need to distribute very large tables across machines. One row can have a handful of columns and another thousands, related columns belong to families, and unused columns take no space in a row.

### Partition key and clustering columns
Some of these databases offer a partition key, which determines which rows belong together and which machines store them, and clustering columns, which determine the order of rows inside that partition. Together they let the application find the conversation and then read a small, ordered slice of it.

> ❌ **Anti-pattern — One key for an unbounded history:** storing an entire conversation under a single channel ID. **Why people do it:** it is simple and works for small groups. **Consequence:** reading the latest fifty messages can mean searching five years of history, and a busy channel can overload the machines of its newest partition. **Fix:** split the data with a partition key and order it with clustering columns so a read touches only a small ordered slice.

### Hot partition
A busy channel can overload the machines that serve its newest partition, creating a hot partition. Another cost appears when you frequently need messages by author across all channels: you may have to maintain a second table organised by author and write each message twice.

### Replicas and quorum
Databases can store several copies of a partition, called replicas, on different machines. With three replicas, a write can succeed after one response, and a read from another replica might miss it. Waiting for two replies on both reads and writes ensures that at least one machine that accepted the write takes part in the read; this majority is called a quorum. If only one replica is reachable, these requests can no longer succeed, so availability goes down.

🔎 Added context: with three replicas, two plus two is more than three, so the sets of machines used by a read and a write must overlap on at least one replica.

The article's quorum figure shows the effect. With W=1 and R=1, a read can hit a replica still on v1. With W=2 and R=2, the read and write sets overlap on one replica, so the read sees v2.

## The Spike Inside an Average Case
The chat application used time to locate a few messages. A factory engineer looking at a temperature chart needs to see what happened across an entire interval.

### Time-series database
Take a factory with 1K sensors, each reporting once per second. That is 86.4 million readings a day, while a chart covering the last month may have room for only a few hundred points. A time-series database handles a steady stream of writes and answers questions about intervals, such as how the peak temperature of each motor changed from hour to hour. A query about the previous day can skip the chunks from last month.

### Rollups and retention
You can calculate hourly summaries in advance and keep them after discarding the detailed readings, and a retention policy specifies how long each level of detail is kept. The rollup figure shows the trade-off: 60 one-second readings at about 20 C with a single one-second spike to 80 C give a one-minute average of 21 C, which loses the spike, and a maximum of 80 C, which keeps the spike but loses its exact second.

> ❌ **Anti-pattern — Keeping only the average:** storing only the mean of each interval. **Why people do it:** averages are compact, cheap to store and easy to chart. **Consequence:** a sensor that records 20 C for 59 seconds and 80 C for one second shows an average of just 21 C, and the event the engineer wants to investigate disappears. **Fix:** keep the maximum alongside the average, accepting that its exact timing is lost, and keep the raw readings where you can.

### Late-arriving data
There is a difference between when a reading was taken and when it arrived. A disconnected sensor might send its 10:03 reading at 10:12. The raw reading can be stored safely while the chart still shows an outdated maximum, so you need to decide how far back to recalculate summaries when late readings arrive.

## Tracing a Faulty Item Using Database Queries
A developer traces an overheating temperature to a faulty bearing. The supplier recalls the bearing, so every product containing it must be found, even several assembly layers deep.

### Object database
In an object-oriented design application, a pump object refers to a motor object, which refers to a bearing object, and several designs can share one motor specification. An object database saves these objects and their references, so the program can reopen the design without translating it into tables. Here "object" means an instance of a class in the code.

### Graph database
A graph database represents parts and products as nodes and their connections as relationships. Starting from the bearing, you follow the incoming "contains" relationships until you reach the finished products, and the path also explains why each product appears on the recall list. The graph figure is a worked example. Bearing B-17 is used by motors M2 and M5. M2 feeds fan F3 (air unit Y) and pump P1 (cooler X). M5 feeds pump P1 and compressor C4 (fridge Z). Cooler X is therefore reached by 2 paths.

### Recursive queries
Relational databases can follow these chains with recursive queries that repeatedly join parts to their parent assemblies. A graph becomes the better choice when exploring paths is routine, because the recall starts at the other end and you do not know how many assembly levels you will meet.

> ❌ **Anti-pattern — Enumerating every path when one answer is needed:** returning each path from the bearing to each product. **Why people do it:** the path is the most literal output of a traversal. **Consequence:** if a product uses the bearing in twelve places, you get twelve results where the recall team needed one. **Fix:** shape the query around the question, such as the distinct affected products, rather than around every path.

## Searching by Words and Meaning
A user typing "my headphones keep cutting out" may need the article titled "Troubleshooting intermittent Bluetooth audio". Keys and bearing numbers are a good starting point, but free text needs search.

### Inverted index
A full-text search engine processes articles into searchable terms and builds an inverted index: for each term, the list of articles that contain it. The author notes this is the same idea as looking up playlists by song. A search for "Bluetooth audio" looks up both terms and ranks the matches. A term that appears in only a few articles usually distinguishes relevant results better than one that appears almost everywhere.

### Embeddings and vector databases
An embedding model converts a passage into a list of numbers called a vector, learned so that related passages sit near each other. A vector database indexes these vectors, so a question can be turned into a vector and matched to nearby passages. That finds the Bluetooth article despite the different wording. Each edit to the article also requires an update to its vector.

> ❌ **Anti-pattern — Leaving the vector stale after an edit (implied by the article):** changing the text without regenerating its vector. **Why people do it:** the text is what editors see and review. **Consequence:** the index keeps matching the old meaning of the article. **Fix:** regenerate the vector as part of every update to the content.

### Approximate search and recall
A fully current vector index can still miss a close match if it uses approximate search to save time. You can measure the trade-off by comparing its top ten results with the ten closest results from an exact search. Eight matches give 80% recall at 10 for that query. Checking more candidates can improve recall, though the search may take longer.

## When Is a Second Database Worth Running?
One product can use several database types, which is called polyglot persistence. Each extra system adds work, from monitoring and upgrades to failure recovery, so a few invoices with optional fields hardly justify a separate document database.

Consider a job site where employers publish vacancies and applicants search for them. Both operations start in one relational database. When searches become slow, you inspect the queries, improve the indexes and test again with realistic traffic. If heavy search traffic slows job submissions every morning and tests show a separate search engine would solve it, a second system becomes a real option.

> ❌ **Anti-pattern — Adding a second system before tuning the first:** moving search to a separate engine as the first response to slowness. **Why people do it:** a new engine looks like a quick, decisive fix. **Consequence:** you run two systems, with the monitoring, upgrades and sync work that comes with them. **Fix:** inspect the queries, improve the indexes and test with realistic traffic first, and move a workload only when a measured problem remains.

### Source of truth
Which system should have the final say about whether a job is open? The official vacancy status can stay in the relational database. Search results may briefly show a closed job, but the application checks the status in the database as part of the transaction that accepts a submission.

### Transactional outbox
Suppose an employer closes a vacancy. The database saves the change, but the application crashes before updating the search engine, and the job stays in search results indefinitely unless the failure was planned for. The transactional outbox pattern saves the change and a record of the update in the same transaction. A background worker delivers pending updates and retries failures. If each change to a vacancy is numbered, the worker tells the search engine to accept only newer versions, so a delayed update cannot reopen a closed job.

The outbox figure shows the sequence. One transaction stores "vacancy closed, v7" and "outbox event v7". A worker fetches pending events, upserts job v7 in search (applied only if v7 is greater than the current version), then marks them sent.

> ❌ **Anti-pattern — Dual writes without a recovery plan:** writing to the database and then calling the search engine as two separate steps. **Why people do it:** it is the most direct code and looks correct when nothing fails. **Consequence:** a crash between the two steps leaves search stale indefinitely. **Fix:** use a transactional outbox and versioned, newer-only updates on the search side.

The author adds two operational checks: monitor how far search falls behind, and practise rebuilding the index. Switching search off for an hour in a test environment answers two questions: can employers still close jobs, and how long does search take to catch up? The closing principle is that a second database must solve a problem worth the cost of keeping two systems in sync.

## 🧠 Mental models
### Access pattern first
**The model:** Before naming a database type, describe what the request knows, what it must return, how often it happens and how long the caller can wait, and count writes as well as reads.
**How to apply it:** For each important read and write path, write those four facts and the rate, then choose the shape that serves the most important path cheaply.

### Should these values change together?
**The model:** Two values that are equal today may represent different facts. If one must follow the other, they belong together as a live reference; if history must stay, store the value as it was.
**How to apply it:** For each copied field, decide whether it is a live reference or a snapshot of a past fact, such as a billing address, and make that choice explicit in the schema.

### Which system has the final say?
**The model:** When the same data lives in two systems, one must own the truth and the other is a derived view that may lag behind it.
**How to apply it:** Name the owner of each fact, state how the derived copy is updated, and plan what happens when an update is lost.

### Keep the extreme, not only the mean
**The model:** An average can hide the one event that matters, so summaries should keep the extremes too.
**How to apply it:** For each rollup, add the maximum (or minimum) and decide how long the raw readings are retained.

## 🔑 Key takeaways
- An index speeds up one read path but adds storage and write work, and a busy write load makes that cost visible quickly.
- The first database design decision is which facts should be kept together, and the author frames it that way.
- A relational join keeps one current source of truth, but a historical fact such as an invoice address should be stored as it was at the time.
- A key-value lookup suits known keys, yet one viral key still overloads one server, and an eventually consistent index can lag behind a correction.
- A partition key and clustering columns let a busy channel's latest messages be read as a small ordered slice instead of loading all its history.
- Averages hide spikes: a summary that keeps the maximum preserves evidence of the event, though not its exact timing.
- Each extra database adds monitoring, upgrades and recovery work, and a transactional outbox with versioned updates is the article's way to keep a search index in sync.

## 🏛️ For Kenji
_This is an interpretation, not the author's._ In AI architecture, a vector index used for retrieval is a second database beside the source documents, so each edit needs a matching vector update, and the outbox question becomes which system owns the truth about a document's status or permissions. The 80% recall figure suggests that answer quality from such an index should be measured rather than assumed. The question it raises: for each AI workload that reads from a derived index, who owns reconciliation, and how would a missed update show up?

## 📚 Reading plan
### From the article
- The article cites no links.
### To go further
- Quorum reads and writes in replicated stores — to see why overlapping read and write sets give fresher reads.
- Transactional outbox pattern — to design reliable publishing from a database to other systems.
- Inverted indexes and ranking in full-text search — to understand how term relevance is scored.
- Approximate nearest-neighbour search and recall measurement — to tune vector retrieval against exact results.
- Polyglot persistence and its operating costs — to judge when a second database pays for itself.

## 🔗 Concepts
- [Data model (relational, document, graph)](/concepts/data/data-model.md)
- [Transaction and ACID](/concepts/data/transactions-acid.md)
- [Replication and partitioning (sharding)](/concepts/backend-systems/replication-partitioning.md)
- [Consistency models](/concepts/backend-systems/consistency-models.md)
- [Object storage](/concepts/cloud-infra/object-storage.md)
- [Tiered storage](/concepts/cloud-infra/tiered-storage.md)
- [Embedding](/concepts/ai-ml/embedding.md)
- [Semantic search](/concepts/ai-ml/semantic-search.md)
- [Inverted index](/concepts/data/inverted-index.md)
- [Transactional outbox](/concepts/backend-systems/transactional-outbox.md)
