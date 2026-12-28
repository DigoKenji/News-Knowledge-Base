---
type: Article Summary
title: 'NeurIPS 2026 Keynote - Evals: The Rest of the Iceberg and Horizons to Explore'
description: Single aggregated eval scores hide grader errors, infra noise, scope penalties and unreliability; judge them
  on validity, reliability and effort.
resource: https://eugeneyan.com/speaking/neurips-2026
tags:
- ai-ml
- model-evaluation
- llm-as-a-judge
- ai-agent
- verification-tax
- inter-annotator-agreement
- human-in-the-loop
- reinforcement-learning
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-15T06:47:00-03:00'
sources:
- resource: https://eugeneyan.com/speaking/neurips-2026
  title: 'NeurIPS 2026 Keynote - Evals: The Rest of the Iceberg and Horizons to Explore'
  author: Eugene Yan
status: stable
source_url: https://eugeneyan.com/speaking/neurips-2026
source: Eugene Yan
source_type: blog
published: '2026-12-12'
domain: ai-ml
concepts:
- reward-hacking
- pass-k-reliability
- model-evaluation
- llm-as-a-judge
- ai-agent
- verification-tax
- inter-annotator-agreement
- human-in-the-loop
- reinforcement-learning
- silent-failure
selected_by: theme
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/437baf74172d8130a47fe8b8b37193ed
---

# NeurIPS 2026 Keynote - Evals: The Rest of the Iceberg and Horizons to Explore

## 🎯 Core thesis
A single aggregated score per eval hides grader errors, infrastructure noise, scope penalties, unreliability and human review cost, so evals must be audited on validity, reliability and effort before a model is trusted with delegated work.

## 🧭 Why the author wrote it
Models now do broader, longer and more autonomous work, yet the field still reduces each eval to one number on a results table. If the thesis is right, a leaderboard gain means little until the graders are checked, the runs are repeated, and the human time spent fixing failures is counted.

## Opening: why one number hides the rest
The talk opens by asking how far models have come. The speaker's answer is that the work has become both broader and longer, and that this makes evaluation harder, not easier, while results are still summed up in one number.

### Broader and longer work
Broader refers to the kinds of tasks. The speaker asks the audience who remembers MMLU, where models picked among options A, B, C and D, and different prompt templates could significantly change scores and model rankings. Last year the focus was code, math and finance, which were easier to verify. This year it is knowledge work, computer use and agentic workflows, and the speaker asks what 2027 will bring.

Longer refers to how long the work runs. From METR time horizon plots, TH1.1 exceeds 16 hours. When the verifiable tasks are split out as TimeHorizon2, models get close to 30 hours. On MirrorCode they hit 130 hours, more than five days, and the length doubles about every 3.5 months. The conclusion is that the work is more flexible, more autonomous and longer-running, so it is harder to evaluate.

> 🔎 Added context: A time horizon here is the length of task, measured in human working time, that a model can complete. The longer the horizon, the more a single pass or fail says about the model's ability to run unattended.

### The results table and effort curves
The usual way to read a new model is a table. The rows are evals, the columns are models with the newly launched model on the left, and each cell is a number, usually at max effort. Increasingly there are also effort curves, with performance on the y-axis and token cost on the x-axis, where up and to the left is better.

The speaker calls this acceptable for a quick comparison but says it hides nuance. Most evals have grader errors that make them noisy, and it is unclear whether they give similar results when rerun. Infrastructure errors such as timeouts or resource limits can change the score, and there are further dimensions such as multi-turn behaviour and cost. That hidden nuance is the "rest of the iceberg", and the talk has two parts: the current state of evals, and the open gaps.

> ❌ **Anti-pattern — reading the table as the verdict:** choosing a model from one aggregate cell per eval. **Why people do it:** the table is the default format for a new release, and it is built for quick comparison. **Consequence:** grader noise, infrastructure failures and run-to-run variance are folded into the same number, so a small gap may mean nothing. **Fix:** read each cell alongside the eval's validity, its reliability across repeated runs, and its effort curve.

## Current state of evals and challenges
The first part names five broad challenges. The top row asks whether the score is valid, covering construct, internal and external validity. The bottom row asks whether the score is steady and sensible, covering reliability and sensible model and effort curves.

### Construct validity
Construct validity asks whether the score reflects what the eval is meant to measure. The speaker's point is that graders can undermine this by failing good work and passing bad work. For false negatives, Terminal-Bench 4 had a 63% pass rate on its original tasks. One team rebuilt the tasks with the requirements spelled out, and the same model reached 89%. The speaker has also seen traces where reasonable choices, such as nesting a schema or building a new class versus extending one, were marked against the model. Some tasks cannot pass at all because a starter file will not load or the answer key is wrong.

As models improve, grader errors become a growing share of what remains. When scores are at 70 to 80%, the speaker thinks a large share of the remaining failures, maybe even the majority, are grader or other eval errors.

> ❌ **Anti-pattern — treating a failing grade as proof of failure:** marking a run as failed on the grader's word without reading the failure. **Why people do it:** reading transcripts is slow, and the grader is automated and looks authoritative. **Consequence:** reasonable solutions count as failures and broken tasks inflate the apparent gap. **Fix:** read the failures yourself, or have a model walk you through them, and judge whether each is a true failure.

### Grader false positives
The opposite error is bad work that passes because the check only looks for an expected point. In one AutomationBench task, the agent must email counts of ready and not-ready audit items. The simplified check expects a 3 for ready and a 4 for not-ready. The speaker asks what could go wrong: the two numbers could be swapped and nothing would catch it, and any date, number or ID containing those digits would pass.

The tip for false positives is to be adversarial. Test known-bad outputs, such as an agent that does nothing or one prompted to cheat, and check whether any of them pass and how. Also sample transcripts for reward hacking.

> ❌ **Anti-pattern — checking for an expected value anywhere in the output:** passing a run when the expected number or string appears somewhere in the response. **Why people do it:** a value check is quick to write and passes the obvious case. **Consequence:** swapped values or unrelated matching digits pass, so the score overstates capability. **Fix:** test the check against known-bad outputs, such as an agent that does nothing or one prompted to cheat, and see whether any pass.

### LLM judge drift
The speaker says LLM judges can be hard to align. This matters because many subjective tasks are graded by LLM judges, and even expert human graders would not agree perfectly with each other. The example is an eval of web agents on 300 realistic tasks across 136 real websites, such as browsing used Mercedes cars from 2004 to 2012 sorted by highest price.

Human graders gave one agent a 61.3% success rate. A GPT-4o judge (August 2024) gave it 71.8%. Migrating to an o4-mini judge (April 2025) dropped the score 13.5 points, to 58.3%. The reason is that GPT-4o is lenient and passes more bad work, while o4-mini is stricter and fails more good work. The task is also hard to judge: there is no answer key, and the website may change day by day, so the judge has to work out the requirements. The consequence is that every forced judge migration after a deprecation is real maintenance work. The tips are to provide gold references where possible, to pin the judge whenever scores are reported, and to retest and realign as judge models are deprecated.

> ❌ **Anti-pattern — swapping the judge silently:** replacing a deprecated judge model and comparing the new scores with the old ones. **Why people do it:** the old judge stops being available, so the swap looks like routine maintenance. **Consequence:** in this example, a 13.5-point shift came from the judge, not the agent. **Fix:** pin the judge in every report, and retest and realign before comparing scores across judges.

### Internal validity
Internal validity asks whether the model caused the score difference, or something beyond its control did. The example: with the same model, harness and tasks, a run with strict CPU and memory limits scored 6 points lower on Terminal-Bench 2. Tight limits block heavier approaches, such as installing large libraries. On one task the container ran out of memory while installing pandas and scikit-learn, before the model wrote any solution code.

The open question is whether timeouts and non-model failures should count. The speaker's own preference is to measure only the model's capability and drop tasks that infrastructure errors left incomplete. He accepts the opposing view, that a model should learn to be frugal and avoid such errors, so those errors should count against it. He says he does not have a strong view and would like to hear how others handle this.

> 🔎 Added context: A harness is the scaffolding that runs the model on each task, including the tools and the execution environment it gets. Infrastructure limits set in that scaffolding can change results without any change to the model.

### Scope penalty
External validity asks whether a benchmark result carries over to real use. The first issue the speaker raises is scope penalty: coding evals increasingly penalise models for changing more than was asked. This can show up on the effort curve as scores that fall at higher effort. Anthropic and Cognition both examined this for Opus 5 on FrontierCode 1.1. At higher effort the model changed more than it was asked to, and it was penalised even when the changes were high quality or helpful.

There is nuance. In one task, low effort changed a single character, while higher effort refactored the surrounding code. The speaker thinks the single-character change is precise and should pass. He is also sympathetic to passing the refactor, because in the real world people often want edits that improve the codebase. Cognition saw "surprisingly reasonable solutions" fail, and loosened its scope checks in version 2.0.

> ❌ **Anti-pattern — punishing out-of-scope improvement:** failing any change beyond the literal request. **Why people do it:** a strict scope check is easy to automate and keeps the eval narrow. **Consequence:** the model that goes the extra mile scores below a precise but thinner one, so the eval rewards literal instruction-following over judgement. **Fix:** decide deliberately whether the eval measures precise instruction-following or collaboration, and loosen scope checks where good out-of-scope edits are acceptable, as Cognition did in version 2.0.

### Verification tax
Verification tax is the cost of checking work, and the speaker frames it with a worked example. Suppose 80% of a benchmark's tasks are typical and the rest are hard. A model that does minimal checks passes the typical tasks but never the hard ones. A careful model passes the same typical tasks at twice the cost, because it plans more upfront and verifies more, and in the tail it also passes half of the hard tasks. In aggregate that is 80% at 1x cost versus 90% at 2x cost.

An enterprise admin might say the first model is better ROI and refuse the second, which costs twice as much. The speaker thinks that is a mistake. He would pay 2x or even 3x for a model that passes 95% of the time, and more for one that passes 99%, because the 10 to 20% of tasks that fail take a lot of human time. In the best case the model says a task could not be done, so attention goes straight there. But those are the hardest tasks, so they take longer. In the worst case everything looks complete, and someone must keep auditing to find what is not done or done wrongly. That makes real deployment and full delegation hard.

> ❌ **Anti-pattern — buying the cheapest pass rate:** choosing the model with the best score per token cost and ignoring the human time its failures create. **Why people do it:** return-on-investment calculations are simplest on token spend, and the cost of failures lands on someone else's calendar. **Consequence:** the 10 to 20% of failed tasks, plus the audit needed to find [silent failures](/concepts/backend-systems/silent-failure.md), can outweigh the token savings. **Fix:** price the review and rework of failed tasks into the comparison.

### One-shot evaluation
The second external validity gap is that most evals test one shot. The speaker notes that input prompts on some evals run 20 to 30 lines or more, and asks the audience to raise their hands if their prompt is over 10 sentences. A fully specified first prompt, with all requirements, constraints and design, is rare in practice.

Real collaboration is multi-turn and exploratory. Requests are ambiguous, people change their minds halfway, instructions conflict, and collaborators come back with questions. Laban et al. sent the same request piece by piece in simulated conversations, and models scored 39% lower on average. The speaker reads most of this as unreliability rather than lost ability: the same task goes well in one run and badly in the next. The likely cause is that models answer before they have all the details, then stick with the wrong answer. To test this, break instructions into several turns, add a simulated user, and hold back details to see whether the model asks the right questions.

### Reliability of the eval
This is about run-to-run noise: do you get the same result if you run the eval again? LiveMCPBench, a tool-use eval, ran its 95 tasks 23 times with the same agent and judge. The best run scored 77% and the worst scored 58%. A developer who gets 77%, tweaks the harness or tool descriptions, and then gets 58% may revert a good change, when the drop may simply be inherent noise.

The gap is large because, as tasks become more open-ended and longer-horizon, the agent can take a different trajectory each time. The judge may also flip its verdict on borderline cases. In this study, each time the judge graded a trajectory it rewrote the rubric from scratch based on the task text, so the rubric could be stricter on some runs than others. The advice is to run the eval several times to check agreement and rule out the infrastructure confounders from earlier, and to report confidence intervals so the spread is visible rather than judging a model on one aggregate.

> ❌ **Anti-pattern — deciding on a single run:** keeping or reverting a change based on one eval run. **Why people do it:** one run is cheap, and a single number looks precise. **Consequence:** 77% versus 58% in this study can come from noise alone, so good changes get reverted. **Fix:** run the eval several times, compare the spread, and report confidence intervals.

### Effort curves
The last challenge is whether effort curves look sensible. The method is to run every model at every effort setting on the same eval. Capability comes in two ways: the model itself (the speaker lists Haiku, Sonnet, Opus and Fable) and the effort level. With higher capability, performance should rise.

A healthy curve shows the large model above the mid-size model, which is above the small one, with little overlap and clearly improving performance. The speaker says his healthy example was deliberately idealised. An unhealthy curve is noisy in two ways: the curves for different models overlap heavily, and performance sometimes drops as effort rises. That suggests the eval may not discriminate between model capability or effort. The tip is to run these simple curves on your own eval. If they look unhealthy, read the transcripts for false negatives and positives, broken tasks, penalties on extra effort, and graders so stochastic that different model sizes and effort levels score the same.

## Open questions and future directions
The second part zooms out to what is not measured. The field mostly asks which model scores highest. The speaker's better question is which model can be trusted with our work. Getting there needs reliability, better collaboration with models, and more robust graders.

### Reliability of the model
This is a different question from eval reliability: does the model pass every time when given the same task? ThinkingBox has about 500 business tasks, such as changing a booking. Each task was run 20 times, and a run passes if the final records are right. On the average pass rate (pass@1), GPT-5.4 beats GPT-6 Astra, at 65% versus 58%. On "pass all 20" the order flips: GPT-6 Astra consistently passes 231 tasks and GPT-5.4 only 128.

The speaker asks which model you would hand your work to. The ideal is to learn which tasks a model consistently passes and fails, delegate the consistent passes incrementally, and spot-check the rest. As models join background processes and workflows, reliability probably matters more, so the speaker wants reliability measured and reported alongside capability.

> ❌ **Anti-pattern — reporting only the average pass rate:** ranking models by pass@1 for work that will run unattended. **Why people do it:** pass@1 is the headline average and the default for comparison. **Consequence:** the ranking flips once consistency is measured, as in ThinkingBox (65% vs 58% on average, but 128 vs 231 tasks passed on all 20 runs). **Fix:** report pass^k next to pass@1 when deciding on delegation.

### Pass@k and pass^k
Pass@k asks whether, given k tries, the model can do the task at least once. The speaker says it is a good metric for capability, because if the model can do the task at least once in x tries, it is capable of the task regardless of the number of trials. Pass@1 is how often a single try works, and it sets the review burden. At an 80% average pass rate, one in five tries fails, so a person still has to review everything. The speaker pictures five Claude Code sessions in one terminal: at 80%, one of them would have an error most of the time, and the person keeps bouncing around fixing errors. At 95%, one in twenty fails, so the work can be spot-checked, or other agents can check it, which raises the overall pass rate.

For autonomous agents and background workflows, the target is pass^k, "pass all k", from τ-bench, because the goal is to delegate with minimal or no review. The open problem is that measuring pass^k needs an eval that can reach 100%. That is hard, because broken tasks and graders make some tasks unpassable. Here zero false negatives matter. The speaker suggests AutomationBench may measure this, although models are far from 100% on it.

### Measuring human effort
Today the main axes are score and token cost. The speaker thinks token cost is cheap to measure, but human attention is the costly resource. The verification tax from earlier is the example: minimal checks look cheaper, but a person has to find and fix what failed.

GDPval compares models with experts on real work tasks. The expert doing the work alone costs about $360, while the model's token cost is under $1. But an expert who must review the output costs $86. That is fine if review is all they have to do, but most of the time rework was needed. With GPT-4o, the total after including rework comes to $402, more than the expert alone. The speaker wants models like GPT-5, where the redo cost is lower and the total of $307 is less than the expert alone. The intent is for evals to reward models that need less human review and intervention, such as models that verify more, think more carefully or go the extra mile. The open question is how to measure this across knowledge work. GDPval collected the expert time and cost for each task, which is expensive.

> ❌ **Anti-pattern — ignoring rework cost:** comparing only the model's token cost with the expert's cost. **Why people do it:** token cost is the number a dashboard already shows. **Consequence:** in GDPval, the GPT-4o total of $402 (including review and rework) is more than the expert's $360, even though the model's own token cost is under $1. **Fix:** add expert review and rework cost to the model's cost before comparing, and use the GPT-5 total of $307 as the bar to beat.

### Collaboration evals
The speaker wants more evals that reflect how people collaborate with models. Most evals are one shot, with a 20 to 30 line prompt, measured only on the final state. Collaboration includes discussing the plan and talking it through, multi-turn work where the model adapts as the ask changes, and asking questions that identify the user's blind spots. It also includes writing. A model may be hard to understand because of shorthand and acronyms, which may suit the model but not the reader. The goal is to score not only the outcome but also the collaboration and the process. The speaker says these are open questions: how to build good multi-turn evals, how to assess whether a model asks good questions, how to evaluate writing, and how to simulate a realistic user in the loop. He says he does not have the answers.

### Graders as the bottleneck
The speaker argues that grader quality is under-invested. The field spends heavily on hard tasks, through expert writers, prizes and open calls, and Humanity's Last Exam had nearly 1,000 experts and $500,000 in prizes. Benchmarks need harder tasks as they saturate, and new evals as old ones enter training data. But it is unclear how much effort goes into graders. If some of that effort went into hardening graders, the speaker expects evals would become much more robust and trustworthy.

The goal is more confidence in graders, which means more confidence in evals. That requires looking at model trajectories and outputs, as well as grader outcomes, to check the grader is working as expected. The speaker's question to the room was: what is the methodology to audit and align graders at scale, and to prevent reward hacking? The grader matters most when it is in the training loop. If it rewards the wrong thing, the model learns the wrong thing. If tasks and graders are not passable, models learn to reward hack.

> 🔎 Added context: Reward hacking means a model earns a high score by exploiting a grader's blind spots instead of completing the intended task.

> ❌ **Anti-pattern — trusting an unaudited grader:** relying on grader outcomes that nobody inspects, in evals or in training. **Why people do it:** graders are cheap to run, and reading trajectories is slow. **Consequence:** if the grader rewards the wrong thing, the model learns the wrong thing. **Fix:** regularly sample trajectories and grader outcomes, and check the grader does what you expect, using adversarial known-bad outputs for false positives.

### Grading work people cannot check
Some work is too hard to check. Models are spiky: in some areas they beat experts, such as proving math theorems with hundreds of thousands of lines of code, or solving problems never solved before. Perhaps only a few thousand people in the world can review that work, and most of them are very busy.

Other work is too long. Models are working in domains that are harder to verify, such as long legal briefs, financial analysis and life sciences. A person can probably review hours of work. But if the model works for days, reviewing the output is much harder. One possible route is to let the real world grade the work. In Vending-Bench, the model runs a simulated shop and is graded on whether it is profitable, and Project Vend did this with real shops. Another route is for the model to forecast real-world events. But these are slower and take time, and the speaker thinks they probably cannot be used when training models because the feedback loop is too long. The open question is how to evaluate tasks as they get harder and harder.

### The five open questions
The speaker closes with five questions he thinks are fruitful. How do we build evals that measure model reliability? How do we measure the human attention spent on tasks, both with and without models in the loop? How do we measure the various aspects of human-AI collaboration? How do we scalably audit and improve graders in existing and new evals? And how do we grade work that is too hard or too long-horizon for experts to check?

## 🧠 Mental models
### Validity grid
**The model:** The top row asks whether a score is valid, across construct, internal and external validity. The bottom row asks whether it is steady and sensible, meaning reliability and sensible effort curves. A score has to pass both rows before it means much.
**How to apply it:** Before comparing two models on one eval, check the grader against known failures, run the eval several times, and plot the effort curves.

### Verification tax as total cost
**The model:** The real cost of a model is its token spend plus the human time spent finding and fixing its failures. A cheaper model can cost more once that second term is counted.
**How to apply it:** Price the review and rework of each failed task, then compare models on that total rather than on token spend alone.

### Pass rate sets the review burden
**The model:** At an 80% average pass rate, one try in five fails, so everything needs review. At 95%, one in twenty fails, so review turns into spot checks.
**How to apply it:** Before delegating work to agents, check both the average pass rate and the pass-all-k rate, then choose between full review and spot checks.

### Known-bad output test
**The model:** An eval is only trustworthy if known-bad outputs, such as an agent that does nothing or one prompted to cheat, fail it.
**How to apply it:** Run known-bad outputs through the grader before reporting a score, and read the transcripts of any that pass.

## 🔑 Key takeaways
- A single aggregate score per eval hides grader errors, infrastructure noise and run-to-run variance, so validity and reliability should be checked before the number is trusted.
- At scores of 70 to 80%, the speaker thinks grader or eval errors may account for a large share, maybe the majority, of the remaining failures.
- Swapping a judge model moved one web-agent score by 13.5 points, from 71.8% with the GPT-4o judge to 58.3% with the o4-mini judge, so judges must be pinned and realigned.
- Scope penalties punish extra care, and one-shot evals hide multi-turn unreliability, with models scoring 39% lower on average in piecewise conversations in the Laban et al. study.
- Verification tax can reverse the ranking: 80% at 1x cost versus 90% at 2x, and the speaker would pay 2x or 3x for a model that passes 95% of the time.
- Average pass rate hides consistency: in ThinkingBox, GPT-5.4 led on average (65% vs 58%), but GPT-6 Astra passed 231 tasks on all 20 runs versus 128 for GPT-5.4.
- Token cost misses human attention: in GDPval, the GPT-4o total with review and rework was $402, more than the expert's $360, even though the model's token cost was under $1.

## 🏛️ For Kenji
This is your interpretation, not the author's. In architecture work, this suggests that a model or agent platform should be governed by acceptance measures for validity, reliability and review cost, not a leaderboard number, so an architecture review would ask for pinned judges, repeated-run confidence intervals and a per-task review-cost estimate. The question it raises for you: which delegated workflows in your context would still look good under pass-all-k and review-cost accounting?

## 📚 Reading plan
### From the article
- No links are cited in the article, so there is nothing to list here.
### To go further
- METR time horizon plots: the source of the task-length figures in the opening, useful for judging how long agents can run unattended.
- τ-bench: the origin of the pass^k metric, which measures success on every one of k tries.
- GDPval: an expert-versus-model comparison that counts review and rework cost, the clearest worked example of human effort.
- Terminal-Bench and LiveMCPBench: examples of infrastructure sensitivity and run-to-run variance in evals.
- Laban et al., simulated multi-turn conversations: the study behind the 39% drop when instructions arrive piece by piece.
- Vending-Bench and Project Vend: examples of grading agents by real-world outcomes rather than by a grader.

## 🔗 Concepts
- [Model evaluation and metrics](/concepts/ai-ml/model-evaluation.md)
- [LLM-as-a-judge](/concepts/ai-ml/llm-as-a-judge.md)
- [AI agent](/concepts/ai-ml/ai-agent.md)
- [Verification tax](/concepts/software-engineering/verification-tax.md)
- [Inter-annotator agreement](/concepts/data/inter-annotator-agreement.md)
- [Human-in-the-loop](/concepts/ai-ml/human-in-the-loop.md)
- [Reinforcement learning](/concepts/ai-ml/reinforcement-learning.md)
- [pass@k and pass^k](/concepts/ai-ml/pass-k-reliability.md)
- [Reward hacking](/concepts/ai-ml/reward-hacking.md)
- [Silent failure](/concepts/backend-systems/silent-failure.md)
