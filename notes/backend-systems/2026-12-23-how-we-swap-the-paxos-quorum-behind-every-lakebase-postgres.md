---
type: Article Summary
title: How we swap the Paxos quorum behind every Lakebase Postgres commit
description: Lakebase swaps safekeepers safely by versioning membership and fencing old quorums, so no committed WAL is lost.
resource: https://www.databricks.com/blog/how-we-swap-paxos-quorum-behind-every-lakebase-postgres-commit
tags:
- backend-systems
- distributed-systems
- consensus
- write-ahead-log
- fencing-token
- distributed-system
- fault-tolerance
- availability-reliability
- transactions-acid
- optimistic-concurrency
- object-storage
- serverless
- idempotency
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-23T06:47:00-03:00'
sources:
- resource: https://www.databricks.com/blog/how-we-swap-paxos-quorum-behind-every-lakebase-postgres-commit
  title: How we swap the Paxos quorum behind every Lakebase Postgres commit
  author: Dmitrii Kovalkov, Arseny Sher, Hans Norheim
status: stable
source_url: https://www.databricks.com/blog/how-we-swap-paxos-quorum-behind-every-lakebase-postgres-commit
source: Databricks
source_type: blog
published: '2026-12-17'
domain: backend-systems
subdomain: distributed-systems
concepts:
- consensus
- write-ahead-log
- fencing-token
- distributed-system
- fault-tolerance
- availability-reliability
- transactions-acid
- optimistic-concurrency
- object-storage
- serverless
- idempotency
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/43fbaf74172d819fb724dd026b3dac20
---

## 🎯 Core thesis
Lakebase Postgres can swap a safekeeper in a live database without losing committed data only if membership is versioned by a generation number and the switch is held at a barrier, so the old and new memberships never decide independently.

## 🧭 Why the author wrote it
Lakebase stores each database's write-ahead log on safekeepers spread across availability zones, so a lost machine or zone does not lose commits. The lost safekeeper must still be replaced while the database keeps writing, and the obvious way to do that (update the member list) can let two quorums confirm conflicting transactions. If the thesis holds, safekeepers become replaceable infrastructure, and patching, hardware retirement and rebalancing can happen without restarting the databases that depend on them.

## Introduction: why replacing a safekeeper is hard

### Safekeepers and zone redundancy
A safekeeper is a storage node that holds the Postgres write-ahead log (WAL) for one or more databases. Each database's safekeepers are spread across availability zones, and every commit is written to a quorum of them before it returns to the client. Together with redundant pageservers, which serve database pages, this makes storage zone-redundant whether or not high availability for compute is turned on. The article's example uses three safekeepers: losing one zone still leaves two of three, which is a quorum.

### Why replacement cannot wait
With three safekeepers, a database keeps committing while one is down, but it then cannot tolerate another failure. Redundancy is restored only by replacing the missing safekeeper while the database is still serving writes. The article lists several reasons to replace one: failures, hosts that need patching, retired hardware, and load that must be rebalanced.

### Why the leader cannot drive the change
In Raft and many Multi-Paxos systems, a membership change runs through the consensus leader and is recorded in the consensus log. In Lakebase the leader is the Postgres compute, and many computes are scaled to zero. Restarting or waking every database just to replace one machine was unacceptable, so the authors moved the change out of the leader's hands and into a separate service.

## How writes work in Lakebase Postgres
The article states the core principle plainly: the WAL defines the database. The WAL captures every change, and the database can be rebuilt from it, so agreeing on the exact WAL sequence under failure is the most critical consensus problem in the system.

### Compute and the WAL proposer
The compute runs Postgres, serves queries and produces WAL. It keeps no persistent local state, because everything it must remember lives in storage, which is what lets computes scale to zero. Inside the compute, a component called the WAL proposer streams each new WAL record to the safekeepers.

### Timeline
A timeline is the WAL history of one database branch. Lakebase can branch a database instantly, but for the post a timeline can be read as one database's WAL. Each timeline gets its own set of safekeepers spread across availability zones, and the timeline is the unit that moves when that set changes. The Storage Controller, described as the scheduler for storage, decides which safekeepers host each timeline and coordinates any change to that set.

### Majority commit and durability
Postgres reports a transaction as committed once a majority of the safekeepers has persisted it. With the default set of three, that is two. The article ties this directly to the D in ACID: once Postgres confirms a transaction, the transaction survives a node failure. The same majority lets the database keep running while a minority of its safekeepers is unavailable, for example during a hardware failure or a rolling upgrade.

### Paxos election per term
Two computes can briefly be alive for one timeline: a new compute may start while an old one, cut off by a partition, still runs. Safekeepers prevent conflicting WAL with a Paxos protocol that elects one WAL proposer for a term, where a term is a leadership epoch that only increases. A proposer must collect votes from a majority before it can append and commit WAL. A safekeeper refuses messages from an older term and moves to a newer term when it sees one. Because any two majorities of a fixed membership overlap, at least one safekeeper carries what was learned in one election into the next.

> 🔎 Added context: a majority of a set of three is any two members, which is why two of three can commit and any two majorities must share at least one member.

The authors run the Paxos election once per term, not on every commit. Once elected, the proposer streams WAL, and each commit waits only for a majority to persist it, so there is no extra election round on the commit path.

### Pageservers and object storage
Safekeepers are tuned to write WAL to disk as fast as possible, which is what a commit normally waits for. Pageservers then ingest the WAL asynchronously, off the commit path, build an index for fast page reads, and keep long-term history in object storage. Safekeepers hold only the WAL tail not yet in object storage, which keeps the consensus fleet cheap to run and migrations fast.

## You can't just swap a member of a Paxos quorum
Suppose a timeline lives on safekeepers A, B and C, and A should be replaced by D.

### The naive swap
The tempting approach is to update a service-discovery list from {A, B, C} to {B, C, D}. The trouble is that a proposer still using the old list could commit through A and B, while a proposer using the new list commits through C and D. Those two majorities do not overlap, so both writers could believe they hold a quorum.

> ❌ **Anti-pattern — updating the member list in place:** replacing {A, B, C} with {B, C, D} in service discovery and letting each proposer switch whenever it notices. **Why people do it:** it looks like a simple configuration change, and the failure needs a race to show up. **Consequence:** two non-overlapping majorities can each commit, producing two valid but conflicting histories. **Fix:** version the membership and hold the switch at a barrier, as the rest of the article describes.

### The bank example
The article illustrates the race with a customer who has $1,000. A stale compute that has not noticed the membership change processes a $750 transfer to Bob and commits it at LSN 42 through A and B. At the same moment, the new compute processes a $750 transfer from the same account to Alice and commits it at LSN 42 through C and D. Both computes see a $1,000 balance, both transfers pass the check, both reach a quorum, and both report success. The bank has confirmed $1,500 in transfers from an account that held $1,000. Each WAL history is internally consistent, yet whichever history survives, one confirmed transaction disappears.

### Why stopping writes is not the answer
Stopping writes during the swap would avoid most of the race, but it would turn routine storage maintenance into user-visible downtime, and in some failures it is not even possible. The migration also has to survive failures during the migration itself: a process restart, a network outage, a stale compute cut off by a partition, or another safekeeper going down. At every point the system must answer two questions: which membership is current, and when is it safe to switch to a new one?

## Doing it right, part 1: versioning configurations
The article notes that membership change is a solved problem, described in the literature from both theoretical and engineering sides, but that it still takes time to absorb. The first question is which membership is current, and every component must be able to tell, including stale or partitioned ones.

### Logical clocks and the generation
The authors make the membership an explicit configuration and version it with a counter called the generation, which goes up with every change. Distributed systems use such counters as logical clocks, because machines cannot trust each other's wall clocks, so they number events and compare numbers. The article traces the idea to Lamport's 1978 paper. Paxos terms are another logical clock.

### The membership configuration
Every timeline has a membership configuration with three fields:
1. Generation: a number that only increases.
2. Current set: the safekeepers that currently hold the timeline.
3. New set: the safekeepers it is moving to, present only during a migration.

The Storage Controller decides the order in its own database, but no component has to look the configuration up there. A newer configuration spreads instead: each member that receives one moves to it, and safekeepers refuse to work with any other.

### Generations fence off old configurations
The generation is a fencing token. A newer generation supersedes every older one, and two different configurations never share a generation. Safekeepers persist the configuration and refuse vote requests and WAL from any generation other than their own.

### Generations come before terms
The generation adds a second dimension to terms. The term answers "who is the current writer?", and the generation answers "who are the current members?". Members elect the writer, so membership must be settled first. On every received message a safekeeper checks the generation first and the term second.

### Compare-and-swap gives one order
The Storage Controller keeps the authoritative configuration in a strongly consistent database and changes it with an atomic compare-and-swap (CAS): write the next value only if the previous value is still the expected one. Two concurrent migration attempts cannot both create the next generation, so changes have a single durable order even when several controller instances race.

Versioning settles which configuration wins when components disagree: the newer one. It cannot make them all switch at the same moment, because each learns about a new configuration in its own time. That leaves the second question, when it is safe to switch.

## Doing it right, part 2: the switch barrier
If the Storage Controller jumped directly from a generation with {A, B, C} to one with {B, C, D}, the naive swap would return. For a moment, a proposer that has seen the new generation and one that has not could each commit through majorities that do not overlap.

> ❌ **Anti-pattern — direct jump between generations:** moving from {A, B, C} straight to {B, C, D} with no intermediate state. **Why people do it:** the target membership is the only thing that feels important. **Consequence:** a stale proposer keeps committing through {A, B}, which is the bank example again. **Fix:** a two-condition barrier with joint consensus in between.

The safe switch has two phases. The new configuration is announced first, and the switch completes only when two conditions hold, in this order. Together they form the barrier.

### Condition 1: fence the old configuration
A majority of the old set must learn about the switch, so nothing can be committed through the old configuration alone. Without this, a stale proposer keeps committing through the old majority.

### Condition 2: the new majority catches up
Once the old configuration is fenced, the system can tell how far it could have committed. Before the switch completes, a majority of the new configuration must hold all of that WAL. The article's example: a transfer committed on A and B only. {C, D} is a majority of the new set, but if D has no copy yet and C lags, a writer elected through C and D never sees the transfer, and the confirmed transfer quietly disappears.

### Joint consensus
Joint consensus applies for a short period in which every election and every commit needs a majority of the old set and a majority of the new set. Writes keep flowing, and anything committed from then on already sits on a majority of the new set. What remains for condition 2 is the WAL committed by the old configuration before the fence, which the catch-up step handles. In the example, B and C belong to both sets and form a majority of each.

## The migration algorithm
The migration from {A, B, C} to {B, C, D} has two phases: phase 1 enters the joint configuration, and phase 2 finalizes the new one.

### Phase 1: establish joint consensus
1. Create the joint configuration. The Storage Controller uses CAS to write a new generation with current set {A, B, C} and new set {B, C, D}.
2. Fence the old configuration. The controller sends the joint configuration to a majority of the old set. Once that succeeds, a proposer using only the old generation cannot collect an old-set majority, because every possible old majority intersects the majority that has moved forward. From the responses the controller records a sync position, a conservative upper bound on how far the old configuration could have committed WAL.
3. Seed the new member. Safekeeper D pulls a copy of the timeline from the old set. Writes may still arrive, so D can be slightly behind when the copy finishes. The full WAL history is not needed: pageservers already upload WAL to object storage, and WAL that has reached it is no longer needed on safekeepers. Only the most recent records have to be copied, which usually takes well under a second.
4. Make D reachable. The controller gives the compute-management service the addresses for {A, B, C, D}, so compute can reach every member of either set. The timing affects only how soon writes can use D, not safety, because votes count only from members of the configuration.
5. Wait for the new quorum to catch up. The controller does not finalize until a majority of {B, C, D} has reached the sync position. Copying starts the transfer, but proving that the new majority has caught up is the safety condition. The controller also raises the new set's term to the highest term the old majority reported, so two writers cannot be elected with the same term, one in each configuration.

Once the WAL proposer has learned the joint configuration, every election and commit needs an old-set majority and a new-set majority. B and C form a majority of both, so WAL keeps flowing during the joint period even if A is unavailable. The switch has a small cost: commits pause briefly while the proposer moves to the new configuration. This is not a Postgres or compute restart, and client sessions stay connected, which is what makes the approach suitable for planned maintenance without downtime.

### Phase 2: make the new set authoritative
6. Commit the final configuration. Once the sync condition holds, the controller performs another CAS, writing the next generation with {B, C, D} as the current set and no new set.
7. Publish and reconcile. The controller sends the final configuration to a majority of the new set and tells the compute-management service that compute no longer needs A. A background reconciler removes the timeline from A if A becomes reachable.

Cleanup is generation-aware. A delayed request from the past cannot delete a timeline that has since migrated back to the same safekeeper, and the same fencing rule protects every delayed copy or removal request.

## What happens when a migration is interrupted?
The protocol is designed to stop safely at every step. Finalizing still needs a reachable majority of both the old and new sets, so safety does not guarantee progress. What it guarantees is that a timeout, restart or unavailable destination never loses committed WAL and never lets it split into conflicting histories.

### The durable configuration records the stage
A populated new set means the timeline is in joint consensus. The controller also records which generation each downstream service has seen, so a retry knows which notifications are still pending.

### Operations are idempotent
The controller can safely retry publishing a configuration, pulling a timeline, checking the sync position, or notifying the compute-management service.

### CAS resolves races
If two controllers try to migrate the same timeline, only one can create the next generation. The other sees the conflict and either stops or continues the migration already recorded.

### Abort is safe before finalization
During joint consensus every commit still needs a majority of the original set, so that set keeps all committed WAL. If D becomes unavailable mid-migration, or the wrong target was chosen, the controller can write a higher generation that drops the new set and returns to {A, B, C}. Generations only move forward, so an abort never rewinds them.

### Fenced asynchronous cleanup
A migration does not wait forever to remove data from an unreachable old member, and a stale cleanup request cannot override a newer membership.

The article points to the full protocol in a design RFC, and says its core is model-checked in TLA+.

## How other systems do it
The article's summary: every solution puts configurations in order and holds the switch at a barrier until it is safe.

### Raft
Raft keeps configurations as entries in its replicated log, the counterpart of Lakebase's WAL, so the log orders them and no separate number is needed. To switch, Raft can use joint consensus or change one server at a time, which the thesis recommends.

### MongoDB
MongoDB keeps configurations outside its log, like Lakebase, but its primary (the counterpart of the compute) issues each one, numbered by term and version. With one node changing at a time, old and new majorities always overlap, so no joint consensus is needed. The barrier sits between changes: the next change starts only after the current one has fully taken hold.

### Amazon Aurora
Aurora numbers memberships with epochs and lets a second change start before the first has finished. Writes then need a quorum in every member set the two changes can produce, which is four in the paper's example. Lakebase runs one change at a time.

### Vertical Paxos
In Vertical Paxos an external master orders configurations, but each one belongs to a leader term, and that leader carries out the change. Lakebase's configurations belong to no term, so the Storage Controller carries out the change itself.

The article's comparison: joint consensus lets Lakebase move a timeline to any configuration in one change, as Raft does, while MongoDB needs two changes to replace A with D. Generations let it do so without a live compute. In Raft and MongoDB the leader drives the change.

## From one timeline to draining a node
Each migration moves one timeline, but the operational goal is larger: draining a whole safekeeper when it fails or is due for retirement.

### Draining a safekeeper
To drain a node, the Storage Controller stops assigning new timelines to it, picks replacements that keep the intended spread across failure domains, and migrates the affected timelines, many at a time. Because each timeline's migration stage is durable, an interrupted drain resumes where it stopped: finished timelines stay finished, and half-done ones are resumed or safely aborted. The article describes this as turning safekeeper replacement from a coordinated database outage into a controller operation, with the same mechanism serving failure recovery, maintenance, hardware rotation and capacity rebalancing.

## Bonus: detaching idle timelines completely
Live migration can also detach a timeline from safekeepers entirely. This helps when a database has scaled to zero and its timeline has been idle for a long time, since keeping local files and in-memory state on several safekeepers wastes resources and slows future drains.

### Detach as a membership change to object storage
Detaching is a special case of the same protocol. The timeline first enters a joint configuration whose destination is object storage instead of another safekeeper set. Compute cannot speak the safekeeper consensus protocol to object storage, so it cannot reach the destination quorum and writes are effectively frozen. For an idle, scaled-to-zero timeline no compute is expected anyway, and the freeze also blocks a stale compute hidden behind a partition. The most up-to-date source safekeeper uploads the remaining WAL with the metadata needed to restore the timeline. An atomic final configuration makes the object-storage state authoritative, and generation-fenced cleanup removes local state from every safekeeper.

### Attach on wake
When the database starts again, the inverse operation picks a fresh safekeeper set, restores WAL and metadata from object storage, and only then enables writes. The same generation and CAS safeguards make detach and attach retryable and safe even if several computes exist at once. The result is that idle databases leave no timeline state on safekeepers, which shrinks their steady-state footprint.

## Changing the membership without changing the contract
Dynamic membership sounds like "replace A with D", but the real operation is a carefully ordered transfer of authority. Versioning puts configurations in one order and fences off stale ones. The switch barrier makes the move from one configuration to the next safe, and joint consensus keeps writes going while the barrier waits.

The order matters: first the old quorum learns that the new quorum is required, then the new quorum proves it holds every WAL record that might already be committed, and only then is the old membership retired. At no point can a committed WAL record be lost. The article's closing point is that safekeepers become replaceable infrastructure, swapped for failures, patching, hardware retirement or rebalancing, without restarting or waking the databases on them.

## 🧠 Mental models

### Overlapping majorities
**The model:** Two majorities of the same fixed membership always share at least one member, so whatever was committed in one quorum is visible to the next. Two majorities drawn from different memberships may not overlap at all.
**How to apply it:** Before changing any quorum, check that every possible old majority and every possible new majority intersect, or that the old set has been fenced first.

### Two-axis ordering: generation, then term
**The model:** The generation answers who the members are, and the term answers who the writer is. Members must be settled before they elect a writer, so every message is checked on generation first and term second.
**How to apply it:** When a system has both a configuration and a leader, give each its own monotonic number and define which one is compared first.

### Fence, then catch up
**The model:** A switch is safe only after the old configuration is fenced so it can commit nothing new, and the new majority holds everything the old one might have committed.
**How to apply it:** Treat any topology change as a two-condition barrier, and write down what each condition proves before the next step runs.

### Interruptible state machine
**The model:** Every migration stage is recorded durably, every step is idempotent, and each abort or retry moves the version forward. A crash then resumes or aborts the work rather than corrupting it.
**How to apply it:** Design long operations so that the stored state alone tells a retry exactly what remains, and so that no step rewinds a version counter.

## 🔑 Key takeaways
- Swapping one member of a quorum in place can let two non-overlapping majorities commit conflicting transactions, as the $1,000 account example shows.
- Membership is versioned by a generation number that only increases, and changes are applied with compare-and-swap so concurrent changes have one order.
- The switch needs a barrier in two steps: fence a majority of the old set first, then wait for a majority of the new set to hold everything the old one might have committed.
- Joint consensus requires a majority of both old and new sets during the migration, which keeps writes going without restarting the compute.
- Moving membership outside the leader's consensus log lets scaled-to-zero databases stay asleep during safekeeper migrations.
- Every stage is durable and idempotent, so interrupted migrations and node drains resume or abort without losing committed WAL.

## 🏛️ For Kenji
Where this applies: in any architecture where a replicated store, a cluster or a set of coordinators changes membership under live traffic, the handover order matters more than the target state, and a durable stage record is what makes a failed handover recoverable. Question it raises: which of your systems changes membership or ownership by updating a list, and does its design ever let two sub-groups act on different views of that list? This is an interpretation, not the author's.

## 📚 Reading plan
### From the article
- [How Lakebase architecture stays resilient to cloud failures](https://www.databricks.com/blog/how-lakebase-architecture-stays-resilient-cloud-failures) — the companion post on how storage survives failures, which this article builds on.
- [Lamport's 1978 paper on time and clocks](https://lamport.azurewebsites.net/pubs/time-clocks.pdf) — the origin of the logical-clock idea behind generations and terms.
- [Ongaro's Raft thesis](https://github.com/ongardie/dissertation) — sections 4.1 to 4.3 cover joint consensus and single-server membership change.
- [Schultz et al., MongoDB reconfiguration (OPODIS 2021)](https://arxiv.org/abs/2102.11960) — the one-change-at-a-time approach and its logless TLA+ specification.
- [Verbitski et al., Amazon Aurora (SIGMOD 2018)](https://doi.org/10.1145/3183713.3196937) — section 4.1 on epochs and overlapping membership changes.
- [Vertical Paxos](https://lamport.azurewebsites.net/pubs/vertical-paxos.pdf) — an external master orders configurations, with leaders carrying out each change.
- [Design RFC 035, safekeeper dynamic membership change](https://github.com/neondatabase/neon/blob/main/docs/rfcs/035-safekeeper-dynamic-membership-change.md) — the full protocol, including the corner cases the post skips.
- [TLA+ model of the proposer and acceptor reconfiguration](https://github.com/neondatabase/neon/blob/main/safekeeper/spec/ProposerAcceptorReconfig.tla) — the model-checked core of the protocol.
### To go further
- Paxos and multi-decree consensus — the baseline election protocol the article builds on, useful before reading the membership sections.
- Consensus log configuration changes in Raft — how configurations live as log entries, for comparison with an out-of-log design.
- Compare-and-swap for coordinating configuration changes — a common primitive for ordering changes across competing controllers.

## 🔗 Concepts
- [Consensus](/concepts/backend-systems/consensus.md)
- [Write-ahead log](/concepts/data/write-ahead-log.md)
- [Fencing token](/concepts/backend-systems/fencing-token.md)
- [Distributed system](/concepts/backend-systems/distributed-system.md)
- [Fault tolerance and redundancy](/concepts/backend-systems/fault-tolerance.md)
- [Availability and reliability](/concepts/backend-systems/availability-reliability.md)
- [Transaction and ACID](/concepts/data/transactions-acid.md)
- [Optimistic concurrency](/concepts/data/optimistic-concurrency.md)
- [Object storage](/concepts/cloud-infra/object-storage.md)
- [Serverless](/concepts/cloud-infra/serverless.md)
- [Idempotency](/concepts/backend-systems/idempotency.md)
