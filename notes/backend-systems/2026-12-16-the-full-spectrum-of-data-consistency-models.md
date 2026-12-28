---
type: Article Summary
title: The Full Spectrum Of Data Consistency Models
description: Consistency models are per-operation contracts for what replicated data may show, so guarantees must be chosen
  by consequence and verified along the whole path.
resource: https://blog.bytebytego.com/p/the-full-spectrum-of-data-consistency
tags:
- backend-systems
- consistency-models
- linearizability
- cap-theorem
- distributed-system
- replication-partitioning
- isolation-levels
- caching
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-16T06:47:00-03:00'
sources:
- resource: https://blog.bytebytego.com/p/the-full-spectrum-of-data-consistency
  title: The Full Spectrum Of Data Consistency Models
  author: ByteByteGo
status: stable
source_url: https://blog.bytebytego.com/p/the-full-spectrum-of-data-consistency
source: ByteByteGo
source_type: blog
published: '2026-12-10'
domain: backend-systems
concepts:
- consistency-models
- linearizability
- cap-theorem
- distributed-system
- replication-partitioning
- isolation-levels
- caching
- transactions-acid
- adr
selected_by: theme
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/438baf74172d8175a2e2ff111879ceef
---

## 🎯 Core thesis
A consistency model is a contract about what applications may observe from replicated data, so guarantees must be chosen per operation around specific consequences and then verified across every component on the request path.

## 🧭 Why the author wrote it
The article starts from a familiar experience: after you save a change, the screen should show it, other users and devices should eventually see it, and related updates should appear in the right order. Those expectations are separate, and a distributed database can satisfy some while relaxing others, so the author argues that "consistency" has to be specified rather than assumed. If that is right, teams should stop treating consistency as a single product setting and instead decide, operation by operation, what each read and write is allowed to show.

## Why Replicated Data Needs a Consistency Contract
The article opens with a concrete case. A customer's delivery address is stored on three database servers. These copies are called replicas, and they let the application survive failures and serve requests from locations closer to users. The price of having copies is that they do not always agree at the same moment.

### Replicas and the consistency contract
Suppose the customer changes their address. One replica receives the update while the other two have not yet received it. A read sent to the first replica returns the new address, while a read sent to another may still return the old one. The article's point is that both answers reflect a state that really existed somewhere in the system. Whether either answer is acceptable depends on the consistency model the system promises, not on whether the data is "correct" in an absolute sense.

Replication therefore has to answer three questions:
- When can a write be acknowledged as successful?
- Which replicas are allowed to answer subsequent reads?
- What happens when a server cannot communicate with the others?

A consistency model is the contract that answers these questions for applications. The replication protocol is the mechanism that implements the contract.

### The three dimensions: freshness, ordering, scope
The author separates a guarantee into three independent dimensions:
- **Freshness:** how far behind can a read be?
- **Ordering:** which relationships between operations must every replica preserve?
- **Scope:** does the guarantee cover one item, a client session, a partition, or an entire transaction?

These dimensions explain why consistency models do not form one simple ladder from weak to strong. One model may guarantee recent data without guaranteeing that a client's successive reads move forward. Another may preserve a client's own history without promising the latest changes from everyone else. Comparing models means comparing their positions on these dimensions, not just their names.

## What is Eventual Consistency
Eventual consistency promises convergence, but it leaves many questions open.

### Convergence
The main promise is that if updates stop and replicas can successfully exchange them, the replicas eventually converge to the same state. That is the whole guarantee. It permits temporary disagreement, and it says nothing about how long the disagreement may last. The article's example is a page-view counter that shows 820 on one request and 817 on the next because the two requests reached different replicas. A recently created record may also appear to be missing for a while. Both behaviors are compatible with the basic promise.

"Eventually" also does not mean "within a few milliseconds." Replication may be fast in practice, but normal speed is not a guaranteed upper bound on how long a stale answer can last.

> 🔎 Added context: The article's counter example is illustrative; it does not imply any specific product's behavior.

### Conflicting updates
Convergence raises a harder question when replicas accept conflicting writes. The article's example is two disconnected devices that each change the same display name. When they reconnect, the system needs a rule for reconciling the two changes. The author lists three options: select one value, merge the changes where that is possible, or ask the application to resolve the conflict.

The article also makes a subtle point: convergence does not mean every user's intended change survives. The replicas can agree on a final result that silently discarded one of the competing updates. Agreement and preservation of intent are different properties.

### A family of behaviors
For this reason, "eventually consistent" usually describes a family of practical systems rather than one behavior. Several systems may converge while offering different guarantees during the period of disagreement. One might preserve each user's writes. Another might preserve causal dependencies. A third might provide neither.

### Benefit and cost
The benefit is flexibility. An operation can complete locally while replication continues in the background, which reduces coordination on the request path. The cost lands in conflict handling and application behavior. The author places the responsibility on developers to decide how the application handles missing updates, stale reads, and temporary disagreement.

The article then uses linearizability as the reference point for stronger contracts, and it describes the other models as relaxations of it.

## What is Linearizability
In simple terms, linearizability makes a set of replicas behave like one current copy.

### Linearizability
Linearizability gives the illusion that each operation takes effect at a single instant between the moment its request is sent and the moment its response arrives. Requests may reach different machines, but the observed results can always be fitted into one sequence that respects real time.

The article's example is an administrator who changes a configuration value from enabled to disabled. The write succeeds. Another client then reads the value. If no later write changes it, a linearizable read must return disabled. It cannot return the earlier value merely because it was served by a replica that had fallen behind.

### Real-time ordering and overlapping operations
Timing is what makes this work. The write must finish before the read begins. If the two operations overlap, either the earlier or the updated value can be valid, depending on where each operation falls in the permitted sequence.

Linearizability also does not mean a response stays current forever. A new write can happen right after the read's effective instant, possibly before the read's response reaches the client. The guarantee concerns the instant of the operation, not the freshness of the answer once it is delivered.

To provide the illusion, the system must prevent a server with insufficient information from answering as if it knew the latest state. Implementations commonly use leaders, replication quorums, or other coordination mechanisms. Coordination is expensive: communication across distant regions adds latency to every such operation.

### The CAP trade-off
During a network partition, a system cannot guarantee both linearizable behavior and successful completion of every request at every functioning node. Some requests must wait or fail, because the system cannot decide on a fresh answer. If the system returns an error, it preserves the consistency contract and gives up availability for those requests.

> 🔎 Added context: A network partition is a break in communication between nodes that are still running, so each side cannot see the other's updates.

### Benefit and a limit
The benefit appears when a later operation must respect a decision that has already completed. The article also warns that linearizing individual operations is not the same as linearizing a workflow. A separate read followed by a separate write remains two operations, and another client can act between them. That limit is developed further in the section on choosing guarantees.

## The Use of Sequential Consistency
Sequential consistency preserves a shared order without enforcing real time.

### Sequential consistency
Sequential consistency requires that all operations fit one shared sequence, and that the sequence preserves the order of operations performed by each individual client. The difference from linearizability is that the shared sequence does not have to respect the real-time order of operations issued by different clients.

The article's example has a configuration setting initially equal to normal. Client A changes it to maintenance and receives a success response. Afterwards, Client B reads the setting and receives normal. Linearizability rejects this outcome, because the read started after the write completed and so must see it. Sequential consistency can allow the outcome, because the shared sequence may place B's read before A's write, as long as that placement does not contradict either client's own order of operations.

Sequential consistency still imposes a real restriction. If Client A writes maintenance and then reads the setting, the system must preserve that order, and A cannot read the earlier value without an intervening write. Clients cannot each invent an incompatible history. All observations must fit a common sequence, even though that sequence may not match the wall-clock order between clients.

The article draws a practical lesson from this. Assigning one consistency label to an entire product can be misleading, because different operations within the same system may offer different guarantees.

## What is Causal Consistency
Causal consistency deals with dependencies between operations.

### Causal consistency
Sequential consistency requires one shared order for all operations. Causal consistency keeps the order of operations that depend on one another, and it lets unrelated operations appear in different orders to different observers.

The article's example is a social platform. Alice publishes a discussion post. Bob reads it and writes a reply. Bob's reply depends on his read, and that read depends on Alice's post, so there is a dependency chain. A causally consistent view must respect that chain. After a client observes Bob's reply, it should not move to a database state that has not yet incorporated Alice's original post.

Now suppose two unrelated users publish posts independently, without seeing each other's. Causal consistency does not require everyone to observe those two posts in the same order. This reduces the amount of ordering the system has to impose. It preserves relationships that operations establish through their execution and reads, and it leaves independent work free.

Dependencies can also chain across several clients. If a third user reads Bob's reply and responds, that new response depends indirectly on Alice's original post, and causal consistency must preserve that indirect link too.

### Implementing causal ordering
Systems track these relationships with metadata, such as logical timestamps or dependency information. A receiving replica may delay exposing an update until the updates it depends on have arrived. The costs are the metadata, the work of tracking dependencies, and possible waiting when required updates have not yet arrived. Independent work can usually proceed without establishing one global order.

### Causal context across the application boundary
The database cannot discover every dependency. A dependency communicated through another service, a message queue, or a separate client is invisible to the store. The application may therefore need to pass causal context between the operations that depend on each other.

### No freshness deadline
Causal ordering does not itself provide a freshness deadline. A client can observe an old view as long as that view is causally valid. Freshness is a separate dimension, covered later under bounded staleness.

## The Role of Session Guarantees
Session guarantees preserve a single client's experience.

### Sessions
Many applications need guarantees centered on one client's activity. When you change a profile, refresh a page, or save several edits, you expect the application to remember your progress even if your requests reach different replicas. Session guarantees express these expectations. A session is a sequence of related operations whose context the system tracks. The article warns that a session is not the same thing as a website login. The guarantees cover four relationships between reads and writes.

### Read-your-writes
After a successful write, later reads in the same session must reflect that write, or a later update that supersedes it. The article's example is uploading a profile photo. If you refresh, you should not see the previous photo just because the refresh reached an outdated replica.

This guarantee does not promise that everyone else sees the new picture immediately, and it does not prevent someone else from changing it afterwards. It concerns only the writer's own session.

### Monotonic Reads
Once a session has observed a particular state, its subsequent reads must not return an earlier state. The example is a delivery application that shows a parcel has shipped. If the network connection changes, the application must not return an older database version that shows the parcel still being packed.

"Monotonic" refers to progress through the database's history. It does not mean that numeric values only increase. A newer account balance can legitimately be lower than an older one.

### Monotonic Writes
Writes from the same session must take effect in their original order. The article's example is a user who disables notifications, receives confirmation, and then enables them again. Replication must apply those writes in that order. The earlier "disable" must not be applied after the later "enable" just because it arrived late.

This guarantee concerns the relationship between a session's writes. It does not promise that the session's next read will include them.

### Writes-follow-reads
A write must be ordered after the updates the session previously observed. The example is a reviewer who reads a revised proposal and then approves it. The approval should follow the revision on which it was based. This connects a read to a later write across clients, and the author notes that it is closely related to the causal ordering discussed earlier.

## Bounded Staleness
Bounded staleness puts a limit on how far reads can lag.

### Bounded staleness
Causal consistency and session guarantees mainly constrain ordering. Bounded staleness constrains freshness. The article's first example is a time-based bound that permits reads from a snapshot no more than five seconds behind. A version-based bound instead permits a replica to lag by no more than a specified number of updates.

### Time-based and version-based bounds
These two bounds answer different questions. Ten versions could be a fraction of a second on a busy record, or a long period on a rarely updated one. So the right bound depends on how the data changes. The article gives an operational dashboard as an example: it may tolerate a snapshot that is several seconds old. This flexibility lets the database serve the request from a nearby replica rather than coordinating to obtain the freshest result.

The age of a snapshot is also different from the age of a field's last update. A record that last changed a year ago can still be completely current if no newer change exists.

### Enforcing the bound
A staleness bound is not the same as an observation that replication usually finishes quickly. If a guaranteed bound cannot be met, the system must act. Depending on the implementation, it may wait, route the request elsewhere, reject it, or slow down writes.

A freshness bound also does not establish the other guarantees. Two reads can both satisfy a five-second bound while the second one uses an older snapshot than the first. Bounded staleness does not stop time from moving backwards across reads.

## How to Choose the Right Guarantees
Choosing guarantees means choosing the behavior of each operation.

### Choosing per operation
The main question is what each operation must be able to assume. The article's examples map needs to guarantees:
- A public popularity counter can tolerate temporary disagreement.
- A profile editor needs read-your-writes.
- A discussion system may need causal ordering so messages appear in a sensible order.
- A reporting screen may accept bounded staleness.
- A decision that depends on an already completed update may require linearizability.

Database products expose these choices through different combinations of account settings, request options, session state, and transaction APIs, so the same operation may need to be configured explicitly rather than inherited from a default.

### Atomicity beyond single operations
The article describes two checks before choices become application behavior. The first is that consistent individual operations do not make a sequence of operations atomic. Imagine two customers who each read that one seat remains and then each try to reserve it. Even if every individual read and write is linearizable, both reads can occur before either write, and both customers can believe they have the seat.

Preventing this double booking needs an atomic conditional update or a suitable transaction. Serializable isolation makes transactions behave as if they ran one at a time. Strict serializability additionally preserves real-time ordering between completed transactions. These transaction guarantees address a broader unit of work than any single read or write.

> 🔎 Added context: A conditional update changes a record only if it still matches the value the caller expects, so two concurrent reservations cannot both succeed against the same unchanged seat count.

### Guarantees along the whole request path
The second check is that the application must keep the guarantee along the entire request path. A strong database read cannot stop a cache from returning an older response. A session-aware database cannot connect operations whose session context was discarded along the way. An asynchronously updated search index may stay behind its source database even when the database itself is strongly consistent.

The article concludes that you should choose guarantees around specific consequences, then verify that every component involved actually supports them.

## 🧠 Mental models
### One contract per operation, not per product
**The model:** Consistency is a property of each operation's contract, so a single system can offer different guarantees to different reads and writes.
**How to apply it:** For each important flow, name the operation and the consequence of a stale or reordered answer, and set the guarantee for that operation alone.

### Three dimensions: freshness, ordering, scope
**The model:** Every guarantee can be described by how far behind a read may be (freshness), which relationships must be preserved (ordering), and what it covers (scope: item, session, partition, or transaction).
**How to apply it:** When someone says a store is "strongly consistent" or "eventually consistent," ask which dimension they mean and over what scope before accepting the label.

### Consistent operations are not an atomic workflow
**The model:** Making each read and write linearizable does not make a multi-step business action safe, because another client can act between the steps.
**How to apply it:** For any invariant that spans several operations, such as a seat reservation, use an atomic conditional update or a transaction, and do not rely on the individual operations' guarantees.

### A guarantee holds only as far as the weakest component
**The model:** A strong database guarantee is lost if any cache, session layer, or asynchronously updated index on the path does not preserve it.
**How to apply it:** Trace each request from the client to the data store, and for each hop write down whether it preserves the guarantee you chose.

## 🔑 Key takeaways
- A consistency model is a contract that defines what reads may return when data is copied across replicas, and the replication protocol is the mechanism that enforces it.
- Eventual consistency guarantees only that replicas converge once updates stop; it sets no time limit on disagreement and does not guarantee that every user's intended change survives a conflict.
- Linearizability makes replicas behave like one current copy, at the cost of coordination and latency, and during a partition the system must sacrifice availability for some requests to keep the contract.
- Sequential consistency keeps one shared order that respects each client's own operations but not real time, while causal consistency orders only dependent operations and lets unrelated work proceed in different orders.
- Session guarantees (read-your-writes, monotonic reads, monotonic writes, writes-follow-reads) protect one client's experience, and bounded staleness limits freshness separately from ordering.
- Choose guarantees per operation, not per product, and recognize that consistent single operations do not make a multi-step transaction atomic.
- Verify the chosen guarantee at every component on the request path, since caches, session context and asynchronous indexes can silently break it.

## 🏛️ For Kenji
In an architect's work, this framing turns vague requirements such as "it must be consistent" into per-flow decisions that can be recorded in [architecture decision records](/concepts/architecture/adr.md) and checked against the design. It is also useful when reviewing a system where a strong database is paired with caches or search indexes, because the weakest hop defines what users actually see. One question it raises: for each user-facing flow in our architecture, which component on the request path could silently weaken the guarantee we think we have? *(This is your interpretation, not the author's.)*

## 📚 Reading plan
### From the article
- The article cites no links, so there are no sources to list from it.

### To go further
- Definitions of linearizability and sequential consistency (the original formal treatments by Herlihy and Wing, and by Lamport) — to see the precise statements behind the article's intuitions.
- Session guarantees for weakly consistent replicated data (the Terry et al. work on read-your-writes and related guarantees) — to see the session model in its original form.
- Jepsen-style consistency testing of distributed databases — to learn how claimed guarantees are checked against real failures.

## 🔗 Concepts
- [Consistency models](/concepts/backend-systems/consistency-models.md)
- [Linearizability](/concepts/backend-systems/linearizability.md)
- [CAP theorem](/concepts/backend-systems/cap-theorem.md)
- [Distributed system](/concepts/backend-systems/distributed-system.md)
- [Replication and partitioning (sharding)](/concepts/backend-systems/replication-partitioning.md)
- ['Transaction isolation levels'](/concepts/data/isolation-levels.md)
- [Caching](/concepts/backend-systems/caching.md)
- [Transaction and ACID](/concepts/data/transactions-acid.md)
- [Architecture decision record](/concepts/architecture/adr.md)
