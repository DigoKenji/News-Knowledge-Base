---
type: Article Summary
title: 'From Batch to Streaming: Reusing a Migration Methodology at Meta Scale'
description: Meta reused a batch migration playbook for streaming ads pipelines, but cutover, correctness checks and rollback
  needed time-aware redesign.
resource: https://engineering.fb.com/2026/12/14/data-infrastructure/from-batch-to-streaming-reusing-a-migration-methodology-at-meta-scale/
tags:
- data
- batch-stream-processing
- shadow-testing
- silent-failure
- consistency-models
- data-governance-quality
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-17T06:47:00-03:00'
sources:
- resource: https://engineering.fb.com/2026/12/14/data-infrastructure/from-batch-to-streaming-reusing-a-migration-methodology-at-meta-scale/
  title: 'From Batch to Streaming: Reusing a Migration Methodology at Meta Scale'
  author: Zihao Tao, Morteza Hamzi, Weijia Deng, Brock M, Henry Hu, Jack Hsueh
status: stable
source_url: https://engineering.fb.com/2026/12/14/data-infrastructure/from-batch-to-streaming-reusing-a-migration-methodology-at-meta-scale/
source: Meta Engineering
source_type: blog
published: '2026-12-14'
domain: data
concepts:
- batch-stream-processing
- shadow-testing
- silent-failure
- consistency-models
- data-governance-quality
- strangler-fig
- dry-run
- machine-learning
selected_by: theme
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/439baf74172d81f791e1cdf8fe1fe83b
---

## 🎯 Core thesis
Meta's batch-data migration methodology carried over to streaming ads-ranking pipelines as an overall process, but the parts that depend on time and on pipeline type (cutover, correctness checks and rollback) had to be rebuilt.

## 🧭 Why the author wrote it
The team had already moved Meta's data ingestion system with a methodology described in an earlier post, and this post tests whether it works for a very different system: real-time ads-ranking pipelines whose state moved from a remote database to local disk. If the thesis holds, a shared migration framework can serve future migrations, with each team writing only three system-specific pieces.

## Opening: what this post covers
The post describes how the team applied the methodology from its data ingestion migration to ads ranking data pipelines. It covers what was reused, what had to be built from scratch, and where the team sees room to make the next migration easier still.

The earlier methodology came down to five ideas: give every job a clear migration lifecycle, define objective success criteria, test new jobs side by side with old ones, automate the process, and plan migrations in batches. The ads ranking migration was the test of whether those ideas hold for a different kind of system.

### Ads ranking
Ads ranking is how Meta decides which ads to show each person. [Machine learning](/concepts/ai-ml/machine-learning.md) models score candidate ads using signals about recent activity, such as which ads someone engaged with in the past hour or week. Those signals must stay fresh, so they are computed continuously by streaming pipelines rather than by periodic batch jobs.

## Why We Migrated Our Ads Ranking Data Pipelines
The real-time pipelines run on XStream, Meta's stream processing platform. The article points to the Turbine paper for background on how Meta runs stream processing at scale: [Turbine: Facebook's Service Management Platform for Stream Processing](https://research.facebook.com/publications/turbine-facebooks-service-management-platform-for-stream-processing/).

### Stateful stream processing
Many XStream pipelines are stateful, meaning they must remember what they have already seen to compute a signal. For example, a count of how many times a person interacted with a kind of ad in the past week requires the pipeline to keep that running state between events. The state is the thing being migrated, not just the code.

### ZippyDB
Until the migration, each pipeline's state lived in [ZippyDB](https://engineering.fb.com/2021/08/06/core-infra/zippydb/), Meta's distributed key-value database. Every lookup or update the pipeline made was a network request to that database. ZippyDB is the baseline the new design is measured against.

> ❌ **Anti-pattern — remote store for high-locality state:** sending every lookup and update of a stream pipeline to a general-purpose remote database, with capacity reserved per shard for peak load. **Why people do it:** the remote database is the shared default, and one database that serves every workload is simpler to operate. **Consequence:** the article says the stream workload "exhibit[s] high locality," so the network round trip and idle peak capacity add up to a significant share of overhead, and every new real-time signal becomes more resource intensive to launch. **Fix:** keep state close to where it is used, as the XStream team did (see the next section).

Stream processing workloads show high locality: each pipeline reads and updates the same keys over and over. A general-purpose database must serve many access patterns well, so it treats this one like any other, and the capacity it maintains stays in place whether or not it is fully used.

### Local state with RocksDB and backups
The XStream team built an alternative in which each pipeline keeps its state on the local disk of the machine it runs on, using the open-source [RocksDB](https://rocksdb.org/) storage engine. The pipeline periodically backs that state up to cloud storage, and if a machine fails it restores from the most recent backup. The article says this fully leverages the high locality of stream processing database access and reduces the amount of storage needed.

> 🔎 Added context: RocksDB is an embedded key-value library that runs inside the process using it, so state reads and writes avoid the network hop to a separate database. This is the property that makes the local-disk design possible.

The new system was ready. The hard part was moving hundreds of live pipelines onto it without any downtime.

## Same Methodology, Different Problem
The two migrations share important traits. In both, the output should not change, only the machinery underneath does. The main risk is not a crash but subtly wrong data, which is why both need data-level checks. Both also involve far too many jobs to check by hand. The article then lists five differences, and concludes that the team kept the overall process but rebuilt the parts that depend on time and on pipeline type.

### No finish line
A batch job produces a daily or hourly table that is either right or wrong, so there is a natural moment to compare it. A streaming pipeline never stops, so there is no natural moment at which to compare its results. The team had to find a different point of comparison for every check.

### Pipelines rarely agree exactly
Two live pipelines processing the same stream are usually a few seconds apart. Their latest results can therefore differ slightly even when both are correct. Any check that expects equal values at the same moment will report false failures.

### Warm-up time
A new pipeline that counts the past week of activity is not useful until it has seen a week of data. A copy therefore starts empty and must build a full window before its output can match the original. This sets how long each copy takes to become trustworthy.

### Health checks are complex
A pipeline's status tells you whether it is running, not whether its output is complete and correct. So every judgment in this migration came from the data each pipeline actually produced, not from its status alone.

> ❌ **Anti-pattern — judging by status:** treating a running pipeline as a healthy one. **Why people do it:** the article does not say, but a running status is the signal operators see first. **Consequence:** a pipeline can run cleanly while its output is missing or wrong, which is the failure this migration fears most. **Fix:** compare the data the pipeline wrote against the original's output.

### Several pipeline kinds
XStream runs several kinds of pipelines that compute and deliver results differently. They differ in where they send results (some feed several destinations at once, and a copy must reproduce every one), how they record time, and where their output appears downstream. A single rule rarely fit them all, so every step, from turning off the original's output to deciding whether two results match, had to adapt to the pipeline's kind.

> ❌ **Anti-pattern — one rule for every pipeline kind:** applying a single cutover, comparison or output rule to all pipelines. **Why people do it:** one rule is easier to build and to explain. **Consequence:** a rule that fits one kind breaks another, such as a copy that misses one of several destinations. **Fix:** let each step take the pipeline's kind into account.

## What We Reused

### A Clear Migration Lifecycle
The team carried over the lifecycle idea from its data ingestion migration. Every job went through three phases: shadow, reverse shadow, and cleanup. A job moved to the next phase only after its output matched the old system exactly, with no slowdown and no extra resource use, for several days in a row. All three phases were kept; what changed is how each phase works, because streaming pipelines behave differently from batch jobs.

#### Shadow
A copy of each pipeline runs on the new system and reads the same live data as the original, while the original keeps serving everyone. The two are compared, and the copy moves on only after the checks stay clean for several days in a row. What changed is the check: the shadow pipeline must warm up before checks can start, and because two live pipelines are always a few seconds apart, their results rarely match exactly. The article's replacement for exact matching is covered in "Checking Correctness Without an Exact Match" below.

#### Reverse shadow
The two pipelines swap roles during cutover. The copy takes over, and the original keeps running alongside it, so the team can keep comparing them and switch back without rebuilding anything. Last time the old job simply started writing to the shadow table. Here both pipelines write continuously, so the handover needed a new design, described in "A Clean Cutover" below.

#### Cleanup
Once the two pipelines have agreed for long enough, the original is retired. This is the only step that cannot be undone. The original keeps running until the end, so until the last step a migration can be undone without rebuilding. The irreversible step comes only after the new pipeline has served real traffic cleanly for a week on its own.

### Automation and a Shared View
Last time, the team learned that spreadsheets cannot track thousands of moving parts, so it used the same two kinds of tools again. A command-line tool performs every stage change, checks that it is safe first, and records it. A dashboard shows every pipeline's stage and health, so engineers and leadership see the same picture. Engineers still approve each promotion, and starting a rollback is a single command.

> ❌ **Anti-pattern — tracking migrations in spreadsheets:** following thousands of pipelines' stages and health in a sheet. **Why people do it:** the article does not say, but a sheet is the simplest shared tracker. **Consequence:** the article's experience is that it cannot keep up with that many moving parts. **Fix:** a command-line tool that records every stage change, plus a dashboard that shows one shared picture.

### Planning Capacity in Batches
Running a copy of every pipeline means maintaining two versions for a while. The copy needs its own compute and storage. While it warms up, the original also copies every state change into a separate backup store, so there is always something to roll back to. After cutover, the original is designed to keep running in the background for at least a week, still holding its full state in the old database.

That safety window is a real trade-off. While the original stays warm, rollback needs no rebuilding, but every extra day means maintaining two systems. So the team planned in batches again. This time it grouped pipelines by type and by how much history they need, from about a week up to a month, because that history length decides how long a copy takes to warm up. The groups due first were started first, with the smallest pipelines inside each group, so the process could be proven quickly. Capacity for later groups was sized from what the running copies actually used, plus headroom, because later pipelines did not always look like the early ones.

## What We Built From Scratch

### A Clean Cutover
With batch data, switching is easy: the old system writes today's data and the new one writes tomorrow's. A streaming pipeline writes results continuously to a store that ranking models read in real time, and two live pipelines are never in perfect step, so one may be seconds or even minutes behind the other. The team needed a handover in which every result is written by one pipeline or the other, however far behind either is running.

The solution is a cutover time, defined by when events happened rather than by the wall clock. Each pipeline produces results for windows of time and checks every result against the cutover time on its own. The original drops any result for a window that ends after the cutover, and the new pipeline drops any result for a window that ends before it.

> 🔎 Added context: "Event time" is the timestamp recorded when an event happened, while "wall clock" is the time at which a machine processes it. The article's cutover depends on that difference, because a lagging pipeline processes events late but keeps their original event times.

The article illustrates the rule with two mail carriers splitting a route by postmark. One delivers every letter postmarked before Monday, and the other delivers every letter postmarked Monday or later. Because each letter has a single postmark, exactly one carrier is responsible for it, however fast either works. The cutover applies the same principle to pipeline output, in four parts:

- **Every result has an owner.** Each result is labeled with the time its events happened, so it falls on one side of the cutover or the other, and the responsible pipeline writes it. The migration tool does not turn off the original's writes until the cutover time has passed, so the original always completes its side.
- **The two sides overlap only at the cutover itself.** The original writes only results labeled at or before the cutover, and the new pipeline writes only results labeled at or after it. A result labeled exactly at the cutover is written by both, deliberately, as a safety margin, since both compute it from the same events.
- **Processing lag does not move the boundary.** A lagging pipeline writes its results later, but the boundary is defined by event time, so the division between the two pipelines stays fixed.
- **Results at the boundary correct themselves.** Around the cutover, both pipelines can write the same user's data, and the store keeps whichever write arrives last, not whichever is newest. If the original runs behind, its last pre-cutover result can arrive after the new pipeline's first result and replace it. That value is stale, not wrong: it was correct as of its own time and is missing only that user's events from the gap between the two pipelines. The lag and data quality checks that gate the cutover keep that gap small, and because every update recomputes the user's entire time window from raw events, the user's next update restores the complete value without losing data.

> 🔎 Added context: A last-write-wins store keeps the most recent arrival rather than the value with the latest timestamp. Out-of-order arrivals can therefore overwrite newer data, which is the reason the article's boundary design and recomputation step matter.

> ❌ **Anti-pattern — cutting over on the wall clock:** switching over at a fixed clock time, so the boundary moves whenever one pipeline lags. **Why people do it:** the wall clock is the simplest shared reference, and it is the one that batch cutovers use. **Consequence:** a lagging pipeline can write results on the wrong side of the handover, so results can be missing or duplicated. **Fix:** define the cutover in event time, so the division between pipelines does not depend on processing lag.

After the cutover, the original keeps running in the background as a [dry run](/concepts/software-engineering/dry-run.md). It still processes every event, keeps its state current, and logs exactly what it would have written, but it no longer writes to the store that ranking models read. Switching back then needs no rebuilding, because the original is fully up to date. The team can also keep comparing the new pipeline against the original's log after cutover. Because every write records which pipeline made it, gaps and overlaps can be checked afterward.

> ❌ **Anti-pattern — stopping the original at cutover:** shutting the original pipeline down or letting it stop processing once the new one takes over. **Why people do it:** a retired system is the default end state of a migration. **Consequence:** when a problem appears, the original has stopped writing and the live stream has moved on without it, so rollback requires rebuilding. **Fix:** keep the original processing and logging as a dry run until the final cleanup step.

### Checking Correctness Without an Exact Match
In the previous migration, success meant a 100% match between old and new output. That is impossible here, because two live pipelines are rarely in perfect step. Comparing them naively shows differences everywhere, and real bugs disappear into the noise.

The team changed what it compares. It judges values only where both pipelines wrote the same user at nearly the same instant. Measured on its pipelines, the old and new outputs almost always agree at the same instant, and differences grow only with the time gap between them. Each hourly check allows at most 2% of compared users to differ, and only counts if the hour has a minimum number of comparisons.

The 2% figure came from measurement. Over 30 days, 98.5% of hourly checks on healthy pipelines stayed under 2%, and 99.7% of users had matching values. The small remainder is what a correct pipeline produces when the two write a moment apart. A healthy pipeline can briefly cross 2% when a few users land on that timing edge, but it drops back within a few checks. A pipeline that stays above 2% points to a real problem.

Everything else is checked for coverage rather than value. Every user the original writes must also appear in the new pipeline. The checker compares one time slice at a time, so a small allowance covers records whose partner falls just outside the slice. Every week, thousands of users on a typical pipeline get an exact value comparison, and on healthy pipelines 99.8% to 100% of them match. Every other user the original writes is checked for presence, and more than 99.7% of them also appear in the new pipeline. A simpler write-volume check runs alongside, because it catches a copy that quietly drops part of its output, a failure the value comparison alone could miss. The team also asks whether the new pipeline is keeping up.

> ❌ **Anti-pattern — exact-match validation of live output:** requiring that old and new results be identical at every check. **Why people do it:** exact equality is the clearest success test, and it worked in the ingestion migration. **Consequence:** correct pipelines fail on timing noise, and genuine bugs are lost among the false alarms. **Fix:** compare values only where both pipelines wrote the same user at nearly the same instant, and check presence and volume separately.

The article notes that every one of these checks fought the clock. When one pipeline runs even a few minutes behind the other, the edges of each comparison window slice its records in half, and a healthy pipeline looks like it is losing data. The window cannot simply be widened: the fast log keeps full detail for only about 90 minutes, while the complete copy arrives two days late. Every verdict is therefore a trade between fresh and complete data.

Time itself was not consistent either. One family of pipelines stamps records with the wall clock and another with a logical time, so the same rule cannot judge both. The sparsest pipelines produce so little in an hour that there is nothing to judge at all.

### "No verdict" as its own result
The most important lesson, according to the article, was that "no verdict" must be a result of its own. If a check accidentally compares two empty datasets, everything matches, and a broken pipeline passes. So every check now requires a minimum amount of data before it can say yes. When an hour is too thin to judge, the team looks deeper. A slower check reads a full day of the complete log, and for the sparsest pipelines it adds up earlier days, judging each day on its own so that a clean history cannot hide a bad day.

> ❌ **Anti-pattern — treating empty data as a pass:** letting a check report success when both sides have no data. **Why people do it:** the comparison runs without an error, so the check looks like it succeeded. **Consequence:** a broken pipeline passes every check because there is nothing for the checks to disagree about. **Fix:** require a minimum amount of data before a yes is possible, and report "not enough data" as its own verdict.

Because every verdict is backed by per-pipeline evidence, the team could tell a problem caused by the migration apart from an issue already present in the original, and route each to the right owner.

### Rolling Back Safely
A cutover is only safe if it can be undone. In a streaming system that is harder than it sounds: by the time a problem shows up, the original has stopped writing and the live stream has moved on without it. So the way back is prepared before it is needed.

While the new copy warms up, the original also saves its memory to a separate backup database, drawn from a shared pool owned by the migration tool. The tool will not let the copy start writing results until that backup has been filled for at least one full history window, such as a week for a pipeline that counts the past week. The original therefore always has a complete starting point. When the copy starts writing, the backup pauses and the tool records exactly when.

If something goes wrong, rollback is a single command that can target one pipeline or a whole batch:

- The copy stops writing results, and the original immediately takes over again. The original's own state never stopped updating, so its results are correct from the first write.
- The tool repairs what the copy wrote. A temporary backfill job starts from the backup, replays every event since the copy began writing, and rewrites those results with the original's values. Until a user's result has been rewritten, by this repair or by the original's next update for that user, readers can still see the value the copy wrote. The repair takes longer the longer the copy was writing, because there are more events to reprocess.
- Only after the repair completes does the backup start saving again. The migration returns to the first stage, so it has to earn its promotion again.

> ❌ **Anti-pattern — starting the copy before its backup is ready:** letting a copy write results before the way back exists. **Why people do it:** the article does not say, but a copy that is already correct looks ready to serve. **Consequence:** there is no complete state to return to, so a rollback cannot restore correct results. **Fix:** block the copy's writes until the backup has covered a full history window.

## Toward Reusable Migration Tooling
Side by side, the migration tools for data ingestion and stream processing do mostly the same things. Both group work into batches, move each job through a fixed set of stages, and promote a job only when its checks pass. Both can undo any step before the last one and record every action so everyone sees the same progress. Both share safety valves: a dry run that shows what would happen without changing anything, and a way to set a single job aside while someone investigates.

Only a few parts differ. Each system has its own way of deciding whether the new version is correct: the ingestion tool expects an exact match on each day's table, while the streaming tool compares against normal variation. Each also has its own handover from old to new. The streaming tool also applies changes differently. Instead of acting right away, it records the stage a job should be in, and a background process makes the change and confirms it worked. That makes retries safe when something fails partway.

### Record-then-confirm
A tool that writes the intended stage first, then lets a background process carry it out and confirm the result. The article presents this as what makes it safe to retry when something goes wrong partway through a change. It is the piece the team proposes to share across both tools.

The article proposes a shared migration framework that would own everything the two tools have in common: batches, stages, the gate that holds a job until its criteria pass, one-command rollback, progress tracking with a dashboard, and the safety valves, all using record-then-confirm. A team starting a new migration would then write only three pieces specific to its system:

- Promotion criteria, meaning what a job must pass before moving to the next stage.
- How to move a job forward, including the cutover.
- How to move it back to an earlier stage when something goes wrong.

The ingestion tool already has the start of this design: a common step runner that asks each system two questions, "Is this job ready?" and "How do I move it?" The article says building on that would give the next team a working, tested migration process on day one.

## 🧠 Mental models

### The postmark rule
**The model:** Assign every result to exactly one owner by the time its events happened, not by when it was processed. A lagging owner is late, but it does not change who owns what.
**How to apply it:** Before any handover between two live writers, define the boundary in event time, decide which side each writer owns, and check that overlaps are deliberate and recorded.

### Keep the old path alive until the last irreversible step
**The model:** A migration is reversible only while the original still runs with current state. Retiring the original is the one step that cannot be undone, so it comes last.
**How to apply it:** Keep the original processing and logging after cutover as a dry run, and gate its retirement on a fixed period of clean solo operation, such as a week.

### No verdict is its own result
**The model:** A check that passes on empty input proves nothing. "Not enough data" must be a distinct outcome, not a pass.
**How to apply it:** Set a minimum data requirement for every check, escalate thin windows to a longer or more complete source, and judge each sub-period on its own so a clean average cannot hide a bad day.

### Record, then confirm
**The model:** Write the intended change as a stored state first, then let a background process apply it and verify the result. Partial failures can then be retried safely.
**How to apply it:** Make every stage change idempotent and recorded, so a dashboard and a rollback command always work from the same record.

## 🔑 Key takeaways
- Streaming pipelines need an event-time cutover: a boundary fixed by when events happened gives each result exactly one owner, regardless of how far behind either pipeline runs.
- Exact-match validation is the wrong test for two live pipelines; the article judges values only where both wrote the same user at nearly the same instant, and checks presence and volume separately.
- The 2% per-hour difference allowance was set from 30 days of measurement, where 98.5% of hourly checks on healthy pipelines stayed under it.
- A pipeline's running status says nothing about whether its output is complete and correct, so every verdict must come from the data it produced.
- Rollback must be prepared before cutover: the backup must cover a full history window, the original must keep running as a dry run, and a rollback replays events to repair what the copy wrote.
- Only three pieces are system-specific in a shared migration framework: promotion criteria, the forward move, and the backward move. The rest is common across ingestion and streaming.

## 🏛️ For Kenji
Your interpretation, not the author's: the article's pattern applies to any stateful system you migrate, where the hard parts are the handover boundary, the definition of "no verdict," and the rollback window rather than the code change. Moving state from a shared remote store to local disk, as XStream did, is an architectural trade between network cost and recovery complexity, which you may face when a platform's state grows. The question it raises for your own work is who owns the verdict when the evidence is thin, and whether the record of each stage change is enough for an auditor to reconstruct why a promotion was approved.

## 📚 Reading plan
### From the article
- [Migrating data ingestion systems at Meta scale](https://engineering.fb.com/2026/05/12/data-infrastructure/migrating-data-ingestion-systems-at-meta-scale/) — the earlier methodology this post reuses; read it first.
- [Turbine: Facebook's Service Management Platform for Stream Processing](https://research.facebook.com/publications/turbine-facebooks-service-management-platform-for-stream-processing/) — background on how Meta runs stream processing at scale.
- [ZippyDB](https://engineering.fb.com/2021/08/06/core-infra/zippydb/) — the remote key-value store the pipelines moved away from.
- [RocksDB](https://rocksdb.org/) — the embedded storage engine that now holds pipeline state locally.
### To go further
- Event-time processing and watermarks in stream processors — how systems decide when event-time windows are complete, which the cutover depends on.
- Shadow traffic and dual-run migration patterns — general practice beyond this article's specific design.
- Last-write-wins conflicts in replicated stores — how out-of-order writes are resolved and why recomputation helps.

## Acknowledgements
The article credits a joint effort across Meta's feature engineering, stream processing, storage, and capacity teams, and names 22 contributors. The names appear in the original post.

## 🔗 Concepts
- [Batch vs stream processing](/concepts/data/batch-stream-processing.md)
- [Shadow testing](/concepts/software-engineering/shadow-testing.md)
- [Silent failure](/concepts/backend-systems/silent-failure.md)
- [Consistency models](/concepts/backend-systems/consistency-models.md)
- [Data governance and data quality](/concepts/data/data-governance-quality.md)
- [Strangler fig migration](/concepts/architecture/strangler-fig.md)
- [Dry run](/concepts/software-engineering/dry-run.md)
- [Machine learning](/concepts/ai-ml/machine-learning.md)
