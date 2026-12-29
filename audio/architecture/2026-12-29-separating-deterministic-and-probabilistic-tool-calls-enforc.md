---
type: Narration
title: 'Separating Deterministic and Probabilistic Tool Calls: Enforced Controls for Agentic Systems in Model-Risk-Regulated
  Environments'
description: 'Audio episode (about 7 minutes) on the note "Separating Deterministic and Probabilistic Tool Calls: Enforced
  Controls for Agentic Systems in Model-Risk-Regulated Environments".'
narrates: /notes/architecture/2026-12-29-separating-deterministic-and-probabilistic-tool-calls-enforc.md
lang: en
order: 1
est_minutes: 7
style: dialogue
notion_url: https://app.notion.com/p/445baf74172d810eabe4cad0613dac46
---
A: {Upbeat, curious, leaning in} Today's paper has a long title: "Separating Deterministic and Probabilistic Tool Calls: Enforced Controls for Agentic Systems in Model-Risk-Regulated Environments." It's an arXiv preprint from December twenty-eighth, written by a single author, Gopi Balasingam.

B: {Calm, confident explanation with natural pauses} And it's worth your time. If you design agents that touch regulated numbers, the paper argues the model should never be the thing producing them.

A: {Leaning in, a little wary} Why should an architect care right now? <short pause> Agent frameworks let a large language model, or LLM, write and run code on the fly. So a regulated calculation can quietly become something nobody can reproduce.

B: {Serious, measured} Exactly. Model risk guidance expects inventories, validation, monitoring, and records that let outcomes be reproduced. <short pause> An agent that improvises deterministic work breaks that. |Mm-hmm.| Every output becomes a model output.

A: {Curious, half-smiling} Okay. So what's the fix? <short pause>

B: {Calm, confident explanation with natural pauses} The big idea is to split the work. The model chooses from approved tools and points at the inputs they should use. But it never produces a regulated value. Code decides whether the plan may run, runs it, and writes a record.

A: {Thoughtful} So the model is more planner than calculator. Right?

B: {Quick, agreeing} Right. The slogan is "enforce, don't instruct." A rule you only ask the model to follow is advisory. Content in its context can override it, which is the danger of indirect prompt injection, where instructions hidden in a document the model reads get obeyed as if they were commands.

A: {Brisk, nodding} Got it. Enforce in code, don't just ask in the prompt. <short pause> Walk me through the pieces.

B: {Patient, clear} Start with the call classes. Every tool is declared in a manifest as deterministic, external, or probabilistic. The gateway checks that declaration instead of guessing from the prompt. A deterministic call is a function of its arguments and pinned code, so re-running it gives the same result.

A: {Curious, leaning forward} And the probabilistic ones?

B: {Calm} They involve a model, a ranker, or a classifier. Their outputs are always tainted. Quick detour: taint is a label that travels with a value. This comes from information flow control, which tracks labels like untrusted as data moves through a system.

A: {Surprised, half laughing} Always tainted? <short pause> Even from a good model?

B: {Calm} Yes, always. <short pause> It's the class of the call that sets the mark. Ordinary calls pass the mark along, and a regulated argument rejects tainted input unless a registered deterministic validator clears it.

A: {Upbeat} And the plan itself? How do you check what the model proposes?

B: {Calm, confident explanation with natural pauses} The router model has one function, submit plan. Each argument must reference a trusted input field or an earlier step's output. Literal values the model made up are refused. Then the checker validates tool names, argument types, permissions, and the step limit before anything runs.

A: {Relieved} So the model can't smuggle a number in. Got it.

B: {Quick, agreeing} Right. And in the paper's task tests, all three failures were caught before execution.

A: {Curious} Now the hard one. Months later, someone asks why a number came out the way it did.

B: {Calm, confident explanation with natural pauses} Each run writes a decision record. It links the checked plan, the identity of each tool's code, the arguments, the outputs, and the validator decisions. Replay then re-runs the deterministic steps with no model call at all. |Oh.| In the task suite, seventeen of seventeen records replayed to the same output.

A: {Skeptical, leaning in} But that only proves the code reproduces its result, right?

B: {Measured} Right. It doesn't prove the business rule is correct. And the record is signed with a local key, so it gives shared-key authenticity, but outsiders can't verify it themselves.

A: {Practical, grounded} Where does this show up in a system you'd actually design?

B: {Calm} The pattern sits between the agent harness and the tool layer. Quick detour: an agent harness is the software around a language model. It builds context, exposes tools, runs the loop, enforces rules, and keeps state. The paper's examples are recalculating a levy, reconciling two files, and checking a claim form.

A: {Thoughtful} So nothing reaches a tool without passing through the gateway. <short pause>

B: {Calm} That's complete mediation, and it's the requirement you'd have to prove. No path should bypass the gateway, and approval has to be organisationally independent of whoever wrote the code.

A: {Skeptical, leaning in} What's the catch?

B: {Measured} The studies are synthetic. The author says the model comparisons weren't pre-registered, and the adoption path as a whole hasn't been evaluated. Also, each scenario offered only one safe action and one forbidden action, so the zero violations partly follow from that design.

A: {Surprised} So the safety result is strong, but the evidence is exploratory.

B: {Calm, confident explanation with natural pauses} Yes. |Yeah.| Instructions alone left fifty-five of four hundred eighty smaller-model episodes with a forbidden change. Enforcement blocked every attempt it saw. But with the larger models, instructions alone already held, and enforcement added nothing you could observe.

A: {Thoughtful} And where do the blocked cases go?

B: {Calm} In the routing failures, to a human queue. That's human-in-the-loop, a designated person reviewing before action is taken. Failures were visible and safe, though not more accurate. Another risk is mislabeling. If a probabilistic tool is declared deterministic in its manifest, its output can reach regulated arguments with no check, and the studies don't test for that.

A: {Calm, summarizing} <long pause> Let me recap in three sentences. The model proposes a plan from approved tools but never produces a regulated value. Code checks the plan, runs it, and keeps probabilistic outputs tainted until a validator clears them. Every run leaves a record that replays without the model.

B: {Calm} Here are two recall questions to think about. No answers this time.

A: {Thoughtful} First, what are the three call classes? <short pause> Second, why did instructions alone fail, and what's the paper's slogan?
