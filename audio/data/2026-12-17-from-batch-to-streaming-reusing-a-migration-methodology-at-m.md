---
type: Narration
title: 'From Batch to Streaming: Reusing a Migration Methodology at Meta Scale'
description: 'Audio episode (about 8 minutes) on the note "From Batch to Streaming: Reusing a Migration Methodology at Meta Scale".'
narrates: /notes/data/2026-12-17-from-batch-to-streaming-reusing-a-migration-methodology-at-m.md
lang: en
order: 2
est_minutes: 8
style: dialogue
---
A: {Upbeat, curious, leaning in} Today's episode is a Meta Engineering post called "From Batch to Streaming: Reusing a Migration Methodology at Meta Scale." It came out on December fourteenth, written by Zihao Tao and five colleagues. <short pause> Why should an architect care?

B: {Calm, confident explanation with natural pauses} Because it answers a question you'll face sooner or later. If a migration playbook worked for one kind of system, does it still work for a very different one? Meta tested exactly that with live ads ranking.

A: {Curious, a little skeptical} Ads ranking picks which ads each person sees, right? <short pause> Why is that a hard test?

B: {Calm, confident explanation with natural pauses} Because the signals have to stay fresh. Models score candidate ads using signals like which ads someone engaged with in the past hour. |Mm-hmm.| So streaming pipelines compute them continuously, rather than in periodic batch jobs.

A: {Thoughtful, slowing down} Quick detour first. What's the difference between batch and streaming?

B: {Clear, patient} Batch processing works on a bounded set of data, like last night's logs, and produces a finished result. Stream processing handles an endless flow of events and produces results within seconds of each one. <short pause> Batch has a natural finish line. Streams never stop.

A: {Upbeat, curious} Okay. So what was the big idea?

B: {Calm, confident explanation with natural pauses} The team kept the overall methodology from its earlier data ingestion migration, but rebuilt the parts that depend on time and on pipeline type: cutover, correctness checks, and rollback.

A: {Reflective} So the playbook travels, but the mechanics don't. What was the playbook, then?

B: {Calm, confident explanation with natural pauses} Five ideas: a clear lifecycle for every job, success criteria, side-by-side tests, automation, and batched planning. Each job goes through three phases: shadow, reverse shadow, and cleanup.

A: {Curious, leaning in} Walk me through shadow. What's running where?

B: {Calm, clear} Quick detour: shadow testing runs a new system on a copy of live traffic while the old one still controls real outcomes. Here, each copy reads the same live data, and it moves on only after several clean days.

A: {Skeptical, half smiling} Several days of matching output, on live streams? That sounds brutal.

B: {Calm, confident} It is hard. Two live pipelines are usually a few seconds apart, so exact matches are rare. The checks have to judge differently.

A: {Curious} And reverse shadow?

B: {Calm, confident explanation with natural pauses} Reverse shadow flips the roles. The copy takes over at cutover, while the original keeps running alongside, so you can switch back without rebuilding. Cleanup is the only irreversible step: the original is retired only after the new pipeline has served real traffic cleanly for a week on its own.

A: {Thoughtful} So keep the old path alive until the very last moment. <short pause> That sounds a bit like a strangler fig migration, doesn't it?

B: {Calm} Quick detour: a strangler fig migration moves a legacy system over gradually, routing features one at a time to a new implementation around it, until the old one can be switched off. The note doesn't use that name, but the idea fits.

A: {Curious, leaning in} Okay, now the handover itself. Why is cutover harder for streams than for batch?

B: {Calm, confident} With batch, the old system writes today's data and the new one writes tomorrow's. With streams, both write continuously, and one may be seconds or even minutes behind the other.

A: {Puzzled} So how do you divide the work?

B: {Clear, explanatory} Use a cutover time defined by event time, not the wall clock. Quick detour: event time is when an event happened, while the wall clock is when a machine processes it. |Oh.| Lagging pipelines process events late but keep their original event times.

A: {Upbeat, curious} How does that split things cleanly, then?

B: {Calm, confident explanation with natural pauses} Think of two mail carriers splitting a route by postmark. One delivers everything postmarked before Monday, and the other takes Monday and later. Each letter has one postmark, so exactly one carrier owns it, however fast either one works.

A: {Thoughtful} And at the boundary? Do both pipelines write there?

B: {Calm, confident} Deliberately, yes, as a safety margin. Results labeled exactly at the cutover are written by both, since both compute them from the same events. Processing lag never moves the boundary, because it's fixed in event time.

A: {Puzzled} Wait. What if the store just keeps whatever write arrives last?

B: {Calm, confident explanation with natural pauses} Quick detour: a consistency model is the promise a distributed store makes about what reads will return. This store is last-write-wins: it keeps the most recent arrival, not the value with the newest timestamp. <short pause> So a late write from the original can overwrite a newer one.

A: {Alarmed, half laughing} That sounds like a real bug.

B: {Calm} The note calls it stale, not wrong. The value was correct as of its own time and only missing one user's events from the gap. The next update recomputes that user's whole window from raw events, so the value gets restored.

A: {Upbeat, curious} Now correctness. The note's big risk is subtly wrong data, not a crash. Isn't that a silent failure?

B: {Calm, confident} Quick detour: a silent failure produces no error. The system returns output that looks normal but is wrong, incomplete, or stale. Monitoring built on errors and uptime never sees it. <short pause> And a running pipeline isn't a healthy one.

A: {Thoughtful} So they judged the data, not the status.

B: {Calm} Right. Every verdict came from what each pipeline actually wrote. Exact matching was out, so they compared values only where both pipelines wrote the same user at nearly the same instant.

A: {Curious, leaning in} How tight is that window?

B: {Calm, confident explanation with natural pauses} Each hourly check allows at most two percent of compared users to differ. Over thirty days, ninety-eight point five percent of hourly checks on healthy pipelines stayed under it. |Hmm.| The small remainder is what a correct pipeline produces when two writes land a moment apart.

A: {Skeptical} So one bad hour isn't a verdict?

B: {Calm} Not on its own. Healthy pipelines can briefly cross two percent, then drop back within a few checks. Staying above it points to a real problem. Everything else is checked for presence: every user the original writes must appear in the new pipeline, and a volume check catches a copy quietly dropping output.

A: {Upbeat, curious} Now the one that surprised me: "no verdict" as its own result.

B: {Calm, confident} If a check compares two empty datasets, everything matches, and a broken pipeline passes. <short pause> So every check now needs a minimum amount of data before it can say yes. Thin hours get escalated to a fuller source, and sparse pipelines are judged day by day.

A: {Thoughtful} And if something goes wrong after cutover?

B: {Calm, confident} The way back is prepared in advance. The original saves its state to a backup while the copy warms up, and the copy can't write until that backup covers a full history window, such as a week.

A: {Surprised, half laughing} So the copy can't even start without a safety net.

B: {Calm} Right. Rollback is then one command. The copy stops, the original takes over, and a repair job replays events and rewrites what the copy wrote. The longer the copy ran, the longer the repair.

A: {Curious, leaning in} Where does this show up in a system an architect designs?

B: {Calm, confident explanation with natural pauses} Meta's pipelines kept state in ZippyDB, a remote database, so every lookup was a network hop. They moved it onto local disk with RocksDB, an embedded storage engine, plus periodic backups. Embedded means it runs inside the pipeline, so reads skip the network. |Mm-hmm.| The note frames it as a trade between network cost and recovery complexity.

A: {Serious, leaning in} Okay, what are the traps?

B: {Calm, confident} Three stand out. Cutting over on the wall clock, which misplaces results when one pipeline lags. Stopping the original at cutover, which forces a rebuild if you need to roll back. And treating empty data as a pass.

A: {Warm, slower, summarizing} <long pause> Recap time. The playbook carried over to streaming, but the time-dependent parts had to be rebuilt. Cutover runs on event time, checks compare only nearly simultaneous values, and rollback is prepared before the copy writes. The note argues the pattern applies to any stateful system you migrate. Two questions to think about: what decides which pipeline owns a result at cutover, and why must the copy wait for its backup?
