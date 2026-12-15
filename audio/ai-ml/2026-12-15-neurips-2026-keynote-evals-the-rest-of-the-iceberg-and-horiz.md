---
type: Narration
title: 'NeurIPS 2026 Keynote - Evals: The Rest of the Iceberg and Horizons to Explore'
description: 'Audio episode (about 8 minutes) on the note "NeurIPS 2026 Keynote - Evals: The Rest of the Iceberg and Horizons to Explore".'
narrates: /notes/ai-ml/2026-12-15-neurips-2026-keynote-evals-the-rest-of-the-iceberg-and-horiz.md
notion_url: https://app.notion.com/p/437baf74172d8130a47fe8b8b37193ed
lang: en
order: 2
est_minutes: 8
style: dialogue
---

A: {Upbeat, curious, leaning in} Today's episode comes from a NeurIPS 2026 keynote called "Evals: The Rest of the Iceberg and Horizons to Explore," by Eugene Yan, published on December twelfth. <short pause> Why should an architect care about evals?

B: {Calm, confident, a touch wry} Because a single score on a results table can make a model choice look obvious when it isn't. Evals are the tests that measure how well a model performs. Yan's point is that one aggregate number per eval hides grader errors, infrastructure noise, scope penalties, unreliability, and the human time spent fixing failures.

A: {Curious, slightly skeptical} That's a long list of things one number can hide. So why would a leaderboard gain mean little?

B: {Calm, explanatory} Because until you check the graders, repeat the runs, and count the review effort, you don't know what the gain is worth. The thesis is that evals should be audited on three things: validity, reliability and effort.

A: {Reflective, leaning in} So the score is where you start, not where you stop. First, why is this harder now? Models are doing more, after all.

B: {Calm, explanatory} They are, and the work got broader and longer. Broader means it moved from code, math and finance, which were easy to verify, toward knowledge work, computer use and agent workflows.

A: {Surprised} And longer? How long are we talking?

B: {Calm} One measure is the time horizon, the length of task a model can complete, counted in human working time. On MirrorCode, models hit 130 hours, more than five days. |Oh.| The length doubles about every three and a half months.

A: {Half laughing} Five days of unattended work. Quick detour: what's an AI agent?

B: {Calm, explanatory} It's a system where a large language model, or LLM, decides step by step which actions to take, using tools, observing results and adapting, with limited human supervision. The longer the run, the more a single pass or fail tells you about running unattended.

A: {Skeptical} So what's wrong with the usual results table? That's how every release gets presented.

B: {Calm} It's fine for a quick comparison. But each cell is usually one number at maximum effort, and it folds grader noise, infrastructure failures and run-to-run variance into the same figure. Most evals have grader errors, too.

A: {Curious} Let's take validity first. What does it check?

B: {Calm, explanatory} Construct validity asks whether the score measures what it's meant to. <short pause> Graders can fail good work. Terminal-Bench 4 had a 63% pass rate on its original tasks. One team spelled out the requirements, and the same model reached 89%.

A: {Surprised, half laughing} Twenty-six points from rewriting the tasks?

B: {Calm} Yes. So some of those failures were about the task, not the model. |Right.| Graders can also pass bad work. In AutomationBench, the agent emails counts of ready and not-ready audit items, and the check expects a three and a four. Swap them, and nothing catches it.

A: {Amused} So a check that looks for the right number can be fooled by the wrong one.

B: {Calm, explanatory} Any date or ID containing those digits would pass too. The fix is to be adversarial. Feed the grader known-bad outputs, like an agent that does nothing, and check whether any pass.

A: {Curious} Plenty of tasks get graded by a model, though. What's LLM-as-a-judge?

B: {Calm, explanatory} A strong language model, given a rubric, scores another model's output. It scales, but it has to be checked against human judgment. Even expert human graders don't agree perfectly, which is what inter-annotator agreement measures.

A: {Alarmed} And when the judge gets swapped out?

B: {Calm} In one web-agent study, humans gave an agent 61.3%. A GPT-4o judge gave it 71.8%. Moving to an o4-mini judge dropped it 13.5 points, to 58.3%. The lenient judge passed more bad work, and the stricter one failed more good work. |Oh.| The judge moved the score, not the agent.

A: {Thoughtful} So pin the judge in every report.

B: {Calm} Right, and retest whenever a judge model is retired.

A: {Curious} Now the bottom row. Do you get the same result on a rerun?

B: {Calm, explanatory} The example is LiveMCPBench, a tool-use eval. Its 95 tasks ran 23 times, with the same agent and judge. The best run scored 77%, the worst 58%. A developer who sees 77%, tweaks the harness, then gets 58% might revert a good change. The drop may just be noise.

A: {Surprised} Quick detour: what's a harness?

B: {Calm, explanatory} It's the scaffolding that runs the model on each task, including its tools and environment. In one study, strict processor and memory limits scored six points lower on Terminal-Bench 2, with the same model. On one task, the container ran out of memory installing libraries, before any solution code was written.

A: {Curious} Now pass at k and pass all k. What's the difference?

B: {Calm, explanatory} Pass at k asks whether a model succeeds at least once in k tries. Pass all k asks whether it succeeds on every one. For background workflows, pass all k matters, because the goal is delegating with no review. At an 80% average pass rate, one try in five fails, so everything needs review. |Right.|

A: {Thoughtful} And ThinkingBox shows why the average misleads.

B: {Calm} GPT-5.4 led on average, 65% to 58%. But on pass all 20, GPT-6 Astra passed 231 tasks, and GPT-5.4 only 128. Measure consistency, and the ranking flips.

A: {Curious, leaning in} Where does this land in a system you'd design?

B: {Calm, explanatory} Say your team picks a model for a background agent. Pin the judge, rerun the eval to see the spread, check the harness limits, and count the review cost of failures. <short pause> The GDPval example makes the point. An expert's work cost about three hundred and sixty dollars, and the model's token cost was under one dollar. Add expert review and rework, and the GPT-4o total reached four hundred and two dollars.

A: {Skeptical} And the watch-outs?

B: {Calm, explanatory} First, scope penalties. Coding evals increasingly punish models for changing more than was asked. Anthropic and Cognition found that Opus 5, on FrontierCode 1.1, was penalized at higher effort, even when its extra changes were helpful. Cognition loosened its scope checks in version 2.0.

A: {Curious} And the cost side? Quick detour: what's verification tax?

B: {Calm, explanatory} It's the cost of checking work, the time spent reviewing, testing and correcting it, which can cancel out the speed gained by generating it. Picture one model that passes 80% of tasks at one times the cost, and another that passes 90% at twice the cost. The cheaper one looks better, until you count the failures.

A: {Skeptical} Which one is actually better?

B: {Calm} The speaker would pay two or even three times for a model that passes 95% of the time. <short pause> The 10 to 20% of tasks that fail take a lot of human time, and silent failures need auditing. Price that review into the comparison. When a person reviews output before anything acts on it, that's human-in-the-loop.

A: {Thoughtful} And the last one?

B: {Calm, explanatory} Trusting an unaudited grader. Quick detour: reinforcement learning is training where a model learns by trial and error, guided by a reward. <short pause> If the grader rewards the wrong thing, the model learns the wrong thing. That's reward hacking: scoring well by exploiting a grader's blind spots instead of doing the task. |Hmm.|

A: {Half laughing} So the model games the test and wins the score.

B: {Calm} Right. So sample transcripts regularly, and check the grader does what you expect.

A: {Reflective, slower} <long pause> Okay, the recap. A single score hides grader errors, infrastructure noise and run-to-run variance, so check validity first and pin your judges. Then check reliability with repeated runs and pass all k, because a model that passes every time can be worth more than a higher average. Finally, price in human review and rework, since token cost alone can mislead. Two questions to think about. First, what's the difference between pass at k and pass all k, and which one matters for unattended work? Second, in the judge example, why did the score drop when the judge changed?
