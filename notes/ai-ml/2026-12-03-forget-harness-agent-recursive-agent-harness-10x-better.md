---
type: Article Summary
title: Forget Harness Agent. Recursive Agent Harness² 10x Better
description: Harness² improves an agent's execution environment by testing edits against execution traces and learning which
  fixes transfer across tasks.
resource: https://medium.com/data-science-collective/forget-harness-agent-recursive-agent-harness%C2%B2-10x-better-f150c10ad683
tags:
- ai-ml
- agent-harness
- ai-agent
- agent-memory
- prompt-engineering
- large-language-model
- model-evaluation
- observability
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-03T06:47:00-03:00'
sources:
- resource: https://medium.com/data-science-collective/forget-harness-agent-recursive-agent-harness%C2%B2-10x-better-f150c10ad683
  title: Forget Harness Agent. Recursive Agent Harness² 10x Better
  author: Gao Dalie
status: stable
source_url: https://medium.com/data-science-collective/forget-harness-agent-recursive-agent-harness%C2%B2-10x-better-f150c10ad683
source: Medium save
source_type: medium
published: '2026-11-15'
domain: ai-ml
concepts:
- agent-harness
- ai-agent
- agent-memory
- prompt-engineering
- large-language-model
- model-evaluation
- observability
selected_by: medium (PC run)
content: member-session
complete: 'yes'
notion_url: https://app.notion.com/p/42bbaf74172d812a9f96d866a2e2721a
---

## 🎯 Core thesis
An AI agent can improve its own harness by editing it and verifying each edit against execution evidence, so its performance rises without changing the model's weights.

## 🧭 Why the author wrote it
Harness engineering has become a common term, but people and papers disagree on what belongs in a harness, and whether tracing and validation belong there or to observability. The author uses Google's open-source Harness² framework to show what a harness is in practice and how it can be improved automatically. If the thesis is right, work that engineers now do by hand on skills and system prompts can be partly handed to the system itself.

## Introduction
> 🔎 Added context: the opening section has no heading in the original; this title is added for structure.

### Harness engineering
Harness engineering began to spread after February 2026, when Mitchell Hashimoto and others proposed a different way to improve agents. Instead of rewriting the prompt each time the agent errs, the developer fixes the agent's environment and tools so the same mistake stops recurring. A harness is the system built around an AI agent, and it includes memory, tools and guardrails. The article's point is that the boundary is not settled: the author first assumed that tracing and improvement belonged to observability (monitoring), not to the harness, and found that papers draw the line differently.

### Harness² (Harness2)
Harness² is an open-source framework from October 2026 for improving an agent's execution environment automatically. The article credits Google Research and also Google Cloud AI Research with Northwestern University as the collaborators; the affiliation is unclear in the text. Rather than training a new model after each failure, the system analyzes agent execution, validates changes to the harness, and records which changes helped. In the article's example, an agent that finishes without running tests is normally fixed by an engineer editing its skills or system prompt, and Harness² takes over that improvement loop. The authors report that one improvement step in the OpenCode environment raised the average WorkBuddy-Bench score for GLM-5 from 64.2 to 75.7. That is an 11.5-point gain on one evaluation, and the article says it is not a guaranteed gain for other models or applications.

## Two levels of recursion
The core of Harness² is dual-level recursion: two connected loops, one that improves the task run and one that improves the way the improving is done.

### Task-Level Recursion
The system first records a baseline run with the initial harness. It then uses that trace to find weaknesses and to test possible fixes. The loop has three stages: suggestion, verification and synthesis.

#### Suggestion
The editor proposes two kinds of change. General fixes address recurring tool errors and poor context management, while domain-specific changes target the constraints of the current task. Keeping the two apart matters because general fixes should help across tasks, while domain changes are tuned to one job. The output is a set of candidates, and none of them counts until it passes verification.

#### Verification
Each candidate runs on the same task, and its behavior is compared with the baseline trace. The check asks whether the intended weakness improved and whether any new problem appeared. Because the test is comparative, it does not require a perfect answer key. When ground-truth feedback is missing, performance comparison can stand in, but the article says it does not guarantee that the final product is correct, and external benchmarks are still needed to show the method works.

> ❌ **Anti-pattern — Treating comparison as proof:** accepting a harness change because it beat the baseline on one run. **Why people do it:** a better score feels like a finished result (not a claim the article makes about people). **Consequence:** the article says comparison gives no complete guarantee of correctness. **Fix:** measure the change on external benchmarks before trusting it.

#### Synthesis
The synthesizer combines the modifications that were proven in execution into the final harness. Only edits that survived verification go in, so this stage turns evidence into the new harness version. It is the last step of one task-level round.

#### Parallel and sequential recursion
Recursion can search widely or change step by step. In parallel mode, the system validates k general-purpose candidates and one domain candidate, then produces one composite result. In sequential mode, it makes continuous modifications. The article notes that more candidates mean more computation, which is covered in a later section.

### Harness-level recursion: Learning how to improve it
After a task finishes, the system does a second loop on its own improvement process. The following concepts make this loop work.

### Experience reflector
The experience reflector reviews the baseline trace, the proposed edits, the verification results and the synthesis decisions. It then extracts reusable components and lessons learned. This turns one task's experience into something the next round can use, rather than discarding it after the run.

### EXPERIENCE.md
Lessons and reusable components are saved to a file called EXPERIENCE.md, which the article also says is recorded in the documentation. The next task starts from the base execution harness, but the editing process can draw on what this file holds. What is retained is knowledge of when a modification might help, not a copy of the whole setup from the earlier task.

### Runtime adaptation without weight updates
The model's parameters stay fixed throughout. Adaptation happens at runtime, through files and execution evidence. The article is explicit that this is not autonomous learning of model weights.

## Benchmark
Harness² was tested on three real-world benchmarks: WorkBuddy-Bench (work automation), JobBench (job performance) and LAB (Harvey's advanced legal benchmark). It was applied to foundation models such as Gemini 3.5 Flash and GLM-5.

### WorkBuddy-Bench
This is a work-automation benchmark. The article reports gains of up to +11.5 points over the baseline harness. "Up to" means the best reported case, not the typical result.

### JobBench
This benchmark covers job performance. The article reports gains of up to +4.5 points over the baseline harness, a smaller improvement than the other two.

### LAB (Legal Benchmark)
LAB is Harvey's advanced legal benchmark. The article reports gains of up to +11.8 points in partial pass rate.
> 🔎 Added context: a partial pass rate gives credit for partly meeting the criteria, rather than counting only fully correct answers.

### Self-improvement experiments
In these runs, the same model both executed the tasks and modified its own harness. The article says that even when models such as Claude Opus 5 changed their own execution environments, they still achieved consistent and substantial gains.

### Transfer across tasks
Harness improvements learned on JobBench also improved WorkBuddy-Bench. The author reads this as evidence that the gains are not overfitting to individual tasks but a general adaptation capability.

## Prompt Engineering Vs Harness Engineering
The article argues that Harness² gives practical guidance for engineers and product managers who build LLM systems and business agents.

### 1. From Prompt Engineering to "Harness Engineering"
Putting all instructions in a single prompt has limits. The article proposes separating responsibilities into eight distinct layers. It names four roles: constraints act as guardrails, procedures are organized into skills, verification is handled by execution scripts, and loop control is managed through middleware. The other four layers are not named in the article. The key idea is a modular architecture in which each component has one clearly defined responsibility.

> ❌ **Anti-pattern — One giant prompt:** all rules, procedures, checks and loop logic packed into a single instruction block. **Why people do it:** it is the simplest place to add a fix (not a claim the article makes). **Consequence:** the article's position is that this design has limits and does not scale with responsibilities. **Fix:** split the work into layers, with guardrails, skills, execution scripts and middleware each owning one job.

### 2. Build Comparative Testing and Differential Verification into Tasks Without Ground Truth
Even when a task has no perfect ground truth, reliability can improve by running several approaches in parallel. The system compares their behavior, which the article calls Behavioral Contrast, and uses those differences to find, extract and combine the safe and effective components. This is differential verification: the comparison itself is the test.

### 3. Turn Meta-Knowledge from Failures into Reusable Assets
Storing error logs is not enough. The system should analyze the execution history to understand why a failure happened and which modules must change to prevent it. That lesson should then go into a knowledge base for future use. Over time, an organization's agent infrastructure learns and adapts through use.

> ❌ **Anti-pattern — Keeping error logs only:** recording failures without analyzing them. **Why people do it:** logs are cheap to keep and feel like progress (not a claim the article makes). **Consequence:** the same failure can recur, because no module is changed to prevent it. **Fix:** analyze each failure for its cause and the module to change, then feed the lesson back into the knowledge base.

## Recursive improvements also require additional computation
Each round of modification needs more candidate generation, execution and editing sessions. As the recursive budget grows, inference cost keeps rising.

### Parallel execution trade-off
Running candidates in parallel cuts waiting time but does not reduce total computation. The article's cost analysis covers only a limited budget and does not offer a single budget that applies everywhere.

### Experience base as future work
The current experience base is a simple index structure. The authors list as future work: merging overlapping components, updating or expiring outdated experience, improving retrieval, and allocating the recursive budget dynamically by task difficulty and existing experience.

## My Thought
The author's central claim is that AI learning is not only about updating model weights. Even with fixed intelligence, a system that updates its working environment and toolbox through trial and error can adapt far better than a static one.

### Adaptability through the environment
The author argues that the surrounding environment, not only the model, determines how an agent adapts. Improving that environment from execution evidence is a path to better agents that does not require new weights.

### Self-evolving harness
The author describes next-generation agent development as designing a self-evolving harness around the model, instead of only waiting for the model to improve. The closing question asks what an AI system you operate learns from its daily execution, and how it evolves.

## 🧠 Mental models
### Fix the environment, not the prompt
**The model:** When an agent repeats a mistake, the lasting fix is usually in its tools, skills, guardrails or memory, rather than in another sentence of prompt.
**How to apply it:** Before editing a prompt, ask which layer (constraint, procedure, verification or loop control) would have prevented the failure.

### Verify against the baseline trace
**The model:** A change counts only if a candidate run on the same task beats the baseline and does not introduce new problems.
**How to apply it:** Keep the pre-change trace and check both the intended weakness and any side effects before accepting an edit.

### Keep when, not what
**The model:** Lessons from past runs should record when a modification helps, not copy an entire earlier setup.
**How to apply it:** Store each lesson with the conditions in which it applies, and start every new task from the base harness.

## 🔑 Key takeaways
- Harness² improves an agent's execution environment by analyzing runs, validating harness changes and recording which changes helped, instead of retraining the model.
- Each improvement round has two loops: a task-level loop (suggestion, verification, synthesis) and a harness-level loop that saves lessons in EXPERIENCE.md.
- Verification compares each candidate with a baseline trace on the same task, and the article says this does not guarantee correctness without external benchmarks.
- One improvement step raised GLM-5's average WorkBuddy-Bench score from 64.2 to 75.7 (+11.5), and the article says this is not a guaranteed gain for other models or applications.
- Reported gains are up to +11.5 (WorkBuddy-Bench), up to +4.5 (JobBench) and up to +11.8 partial pass rate (LAB).
- Gains transferred: lessons learned on JobBench also improved WorkBuddy-Bench, and self-improvement by Claude Opus 5 also worked.
- More recursion costs more inference, and parallel execution cuts waiting time but not total compute.

## 🏛️ For Kenji
> This is your interpretation, not the author's.

In architecture work, the harness is an architectural element: its tools, guardrails and memory decide what an agent can do and how it fails, so it deserves the same review as any other system component. A self-editing harness also changes the governance picture, because configuration can change without a human writing the change. The question it raises is who approves a harness edit that the agent proposed and verified itself, and what evidence an architecture review would require before accepting it.

## 📚 Reading plan
### From the article
- None. The only link in the article is [EXPERIENCE.md](http://EXPERIENCE.md), which names a file and is not a reference.

### To go further
- Harness² paper and open-source project (Google Research and Northwestern University, per the article) — the primary source for the method, the loop design and the benchmark numbers.
- Mitchell Hashimoto's February 2026 work on harness engineering, as cited by the article — the origin of the term; the original source is not named in the text.
- WorkBuddy-Bench, JobBench and LAB (Harvey's legal benchmark) — read the benchmark definitions before trusting the reported point gains.

## Concepts
- [agent-harness](/concepts/ai-ml/agent-harness.md)
- [ai-agent](/concepts/ai-ml/ai-agent.md)
- [agent-memory](/concepts/ai-ml/agent-memory.md)
- [prompt-engineering](/concepts/ai-ml/prompt-engineering.md)
- [large-language-model](/concepts/ai-ml/large-language-model.md)
- [model-evaluation](/concepts/ai-ml/model-evaluation.md)
- [observability](/concepts/cloud-infra/observability.md)
