---
type: Narration
title: How we swap the Paxos quorum behind every Lakebase Postgres commit
description: 'Audio episode (about 8 minutes) on the note "How we swap the Paxos quorum behind every Lakebase Postgres commit".'
narrates: /notes/backend-systems/2026-12-23-how-we-swap-the-paxos-quorum-behind-every-lakebase-postgres.md
lang: en
order: 2
est_minutes: 8
style: dialogue
notion_url: https://app.notion.com/p/43fbaf74172d819fb724dd026b3dac20
---
A: {Upbeat, curious, leaning in} Today's piece is "How we swap the Paxos quorum behind every Lakebase Postgres commit," from Databricks, by Dmitrii Kovalkov, Arseny Sher and Hans Norheim. Why should an architect care?

B: {Calm, confident explanation with natural pauses} Because replacing a machine in a live database looks routine, and it can quietly lose confirmed transfers. <short pause> Lakebase keeps each database's write-ahead log, or WAL, on safekeepers spread across availability zones. Quick detour: a write-ahead log records every change before it touches the data, so the database can be rebuilt after a crash.

A: {Curious, a little skeptical} If a machine dies, the database just keeps going, right?

B: {Calm, measured} Mostly. With three safekeepers, losing one leaves two, which is a quorum: a majority that must agree before a commit counts. But you can't survive another failure, so the missing one must be replaced while writes continue. |Right.|

A: {Thoughtful} So why not let the leader drive the swap, like Raft does?

B: {Explaining, matter-of-fact} Here the leader is the Postgres compute, and many computes scale to zero. Waking every database just to swap one machine was unacceptable, so the change moved into a separate service, the Storage Controller. Quick detour: a consensus protocol like Paxos lets nodes agree on one ordered log, even when some crash.

A: {Upbeat, leaning in} So what's the big idea?

B: {Calm, clear} Lakebase can swap a safekeeper in a live database without losing committed data, but only if membership is versioned by a generation number and the switch is held at a barrier. That way the old and new memberships never decide independently.

A: {Upbeat, quick} So: versioning, a barrier, and no independent decisions. Let's start with the tempting fix.

B: {Calm, confident, a little ominous} The tempting fix is to update the service-discovery list from the old three to a new three. Say the timeline lives on the old node and two others. One stale proposer, the part of compute that streams log to safekeepers, still commits through the two it knows. Another proposer on the new list commits through the other two. <short pause> Those majorities don't overlap, so both believe they hold a quorum.

A: {Genuinely surprised} Two majorities that don't overlap? That breaks the whole point of a quorum.

B: {Explaining, slowing down} It does. Quick detour: two majorities of one fixed membership always share a member, so anything committed in one is visible to the next. Majorities from different memberships may share nothing. |Hmm.|

A: {Half laughing} Sounds abstract. Give me the money version.

B: {Amused, relaxed} <chuckles> The customer has a thousand-dollar balance. One stale compute sends seven hundred and fifty to Bob, committed through two safekeepers. Meanwhile the new compute sends seven hundred and fifty to Alice from the same account, committed through the other two. Both see a thousand-dollar balance, and both report success.

A: {Shocked, half laughing} <gasp> Fifteen hundred dollars out of a thousand-dollar account?

B: {Calm, serious} Each history is consistent on its own, yet one confirmed transfer disappears. That's the anti-pattern: updating a member list in place and letting each proposer switch whenever it notices.

A: {Thoughtful} Can't you just stop writes during the swap?

B: {Calm, matter-of-fact} You could, but routine maintenance would become user-visible downtime, and some failures make it impossible. The migration must also survive restarts, outages and stale computes cut off by a partition. So the system must always answer two questions: which membership is current, and when is it safe to switch?

A: {Upbeat, leaning in} Take the first question. How does everyone know which membership is current? <short pause>

B: {Explaining} Each membership carries a generation number that only goes up. Machines can't trust each other's clocks, so counters like this act as logical clocks. The generation is also a fencing token: a number that only increases, so storage can refuse requests from an older holder.

A: {Curious} And safekeepers refuse anything from an older generation?

B: {Calm, confident} Right. Two different configurations never share a generation. Changes go through the Storage Controller, using compare-and-swap, or CAS: write the next value only if the previous one is still the expected one. That gives changes one durable order. |Mm-hmm.|

A: {Thoughtful} Versioning settles which configuration wins: the newer one. But it can't make everyone switch at the same instant. So, when is it safe?

B: {Explaining, slower} The answer is a two-condition barrier. First, fence the old configuration: a majority of the old set must learn about the switch, so nothing commits through the old group alone. <short pause> Second, once the old set is fenced, a majority of the new set must catch up and hold everything the old set might have committed. |Yeah.|

A: {Curious} And joint consensus fills the gap in between?

B: {Calm, confident} Yes. For a short time, every election and commit needs a majority of both sets. Writes keep flowing, and new commits already sit on the new majority.

A: {Upbeat, eager} Walk me through the migration, old three to new three.

B: {Calm, step by step} Phase one writes the joint configuration with compare-and-swap, then fences the old set and records a sync position. The new node copies only the recent log, because older records already sit in object storage. Then the controller waits until a majority of the new set reaches that position. Copying starts the transfer, but proving the new majority caught up is what makes it safe. <short pause>

A: {Curious} And phase two?

B: {Calm} One more compare-and-swap writes the next generation with only the new set. Then the controller publishes it, and a background reconciler removes the timeline from the old node when it's reachable. Cleanup is generation-aware, so a delayed removal can't delete a timeline that has since migrated back.

A: {Thoughtful} And if it breaks halfway?

B: {Reassuring, careful} Each stage is recorded durably, and each operation is idempotent, meaning repeating it has the same effect as doing it once. Abort is safe before finalization: a higher generation drops the new set, and generations never move backward. Safety doesn't guarantee progress, though, since finalizing needs reachable majorities of both sets. <short pause> |Right.|

A: {Upbeat, leaning in} In practice, where does this matter for me?

B: {Confident, practical} Draining a whole safekeeper. The controller stops assigning timelines to it, picks replacements that keep failure domains spread, and migrates many at a time. An interrupted drain resumes where it stopped. That's how failures, patching and hardware retirement become controller operations, not outages. |Oh.|

A: {Serious} Now the watch-outs.

B: {Calm, firm} Two big ones. Updating a member list in place. And jumping straight from one generation to another with no intermediate state. Both let a stale writer keep committing through a majority that no longer overlaps.

A: {Surprised, thoughtful} So the fix is always a barrier with joint consensus?

B: {Explaining} Yes, plus versioning. Before any quorum change, ask whether every old majority and every new majority intersect, or whether the old set was fenced first.

A: {Calm, summing up} <long pause> Lakebase swaps a safekeeper in a live database without losing committed data, but only when membership is versioned and the switch is held at a barrier. The old set is fenced, the new set proves it holds everything that might have committed, and only then does the old membership retire. Joint consensus keeps writes flowing while the barrier waits. Kenji, two questions to think about. What are the two conditions of the barrier, and why does their order matter? And why can't the compute, the leader in this design, drive the change itself?
