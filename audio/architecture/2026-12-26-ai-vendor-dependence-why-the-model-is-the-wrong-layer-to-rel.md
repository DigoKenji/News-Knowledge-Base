---
type: Narration
title: 'AI vendor dependence: Why the model is the wrong layer to rely on'
description: 'Audio episode (about 7 minutes) on the note "AI vendor dependence: Why the model is the wrong layer to rely on".'
narrates: /notes/architecture/2026-12-26-ai-vendor-dependence-why-the-model-is-the-wrong-layer-to-rel.md
lang: en
order: 1
est_minutes: 7
style: dialogue
notion_url: https://app.notion.com/p/442baf74172d813797abfb7494f222a6
---
A: {Upbeat, curious, leaning in} Today's topic is one a lot of teams get backwards. They spend weeks comparing AI models, meaning artificial intelligence systems, then pick a winner. <short pause> The source is "AI vendor dependence: Why the model is the wrong layer to rely on," by Francis Brero, published on CIO.com.

B: {Calm, confident, with a hint of warning} It matters to an architect because it changes what you evaluate. Vendor lock-in is the time, cost and rework needed to leave a supplier. With AI, that trap often sits in the workflow built around a model, more than in the model itself.

A: {Surprised, half laughing} So the thing we'd be stuck with isn't the thing we're shopping for? <short pause> That's an odd place to put the risk.

B: {Calm, confident explanation with natural pauses} Pretty much. The big idea is that the model is the least defensible layer to bet on. Models converge and get swapped about every quarter. |Right.| So the real evaluation is which workflows you build around the model, and whether you chose that dependence on purpose.

A: {Thoughtful, checking} So in one line: the model is easy to swap, and the work around it is hard.

B: {Warm, quick} Yes. Choose the dependence deliberately, because the model is the easy part.

A: {Upbeat, curious} Where does the article start? It sounds like there's a test.

B: {Calm, confident} There is, the eighteen-month test. Ask what your company won't be able to rip out in eighteen months. <short pause> That answer shows how much dependence you're accepting, and whether you chose it. It moves the conversation from model features to exit cost. Quick detour: architecture as options means treating a design as buying the right, not the obligation, to change later at a known cost. Options are worth most when uncertainty is high, which is exactly when models change every quarter.

A: {Curious, leaning in} Exit cost meaning the price of walking away? Why is the workflow the lock-in, not the model?

B: {Calm, confident explanation with natural pauses} Swapping the model leaves the workflow intact. Losing the workflow means starting over. |Mm-hmm.| So the switching cost lives in the setup around the model. Quick detour: an AI agent is a system where a language model decides, step by step, which actions to take with tools, checks the results, and adapts. Keep that in mind, because the author's internal agents come up later.

A: {Curious, leaning in} Okay, the first main idea. Dashboards show the cost, not the cause, right?

B: {Calm, confident explanation with natural pauses} Right. The author audited AI spend, expecting people to use expensive models for simple work. The usage dashboards seemed to support that. But the conversation logs told a different story. Model choice explained less than a quarter of the waste. One workflow read the same file six hundred and ten times in a single run.

A: {Surprised, half laughing} Six hundred and ten times? That's not a model problem.

B: {Calm, confident} Exactly. Usage counters measure activity. |Yeah.| Only the work itself shows what's happening.

A: {Serious, leaning in} And that's where silent failure comes in?

B: {Calm, confident explanation with natural pauses} Quick detour: silent failure means a system produces no error, but its output looks normal and is wrong, incomplete or stale. Monitoring that watches errors and uptime misses it. In one case, a content workflow made over eleven thousand web fetches, and more than eleven thousand were identical. <short pause> One reusable skill stayed broken for weeks, because nothing flags a blog post that costs fifteen hundred tool calls. The bill just grows.

A: {Thoughtful} So the next idea is about readers, not records?

B: {Calm, confident} Right. Six people independently built email and Slack triage, on three different models, and never knew about each other. The author concludes that AI cost scales with the number of readers, not the number of records. Three people reading the same call transcript in separate sessions pay three times. That's a platform problem, not a policy problem.

A: {Upbeat} So the fix is to process it once, on a shared platform?

B: {Calm, confident} Yes. Next idea: depth and exit cost. Any tool that sits deep in a revenue-critical workflow is real dependence, and should be a deliberate choice. Thin wrappers are features you can replace in an afternoon.

A: {Curious, leaning in} And the proposal workflow is the deep example?

B: {Calm, confident explanation with natural pauses} Yes. Reps struggled to turn calls into proposals that reflected what customers said. The automation pulls every call and email thread, applies the internal framework, and drafts a diagnosis. <short pause> The author reports win rate up about thirty percent, and backs the causal link with two signs: reps produced proposals more often, and diagnostic quality improved first. |Hmm.| Now the workflow sits in the middle of how the company sells.

A: {Skeptical, half smiling} Thirty percent is a big claim.

B: {Calm, confident} It is, which is why those two signs matter. Now, the article's three ways to address dependence.

A: {Upbeat, curious} So how do you actually do that?

B: {Calm, confident explanation with natural pauses} First, keep orchestration separate from model choice. Multi-agent orchestration means coordinating several AI agents with different roles or tools, deciding who acts when and how they hand over work. The company sends search work to a small model, implementation to a mid-tier model, and hard reasoning to the frontier model. <short pause> Because the routing lives in the company's own layer, |Right.| replacing one model means changing one link.

A: {Curious} And the second way?

B: {Calm, confident} Governance. The company chose on-device voice dictation over cloud options, and the author says price and quality weren't the reason. Quick detour: local inference means running a model on hardware you control, so the data stays on that machine. Voice captures things people would never write down. So the rule is: when data is that sensitive, choose the architecture before cost does.

A: {Thoughtful, leaning in} And the third?

B: {Calm, confident} Owning the workflows that are your intellectual property. If you outsource how you operate, you outsource your advantage. The author cofounded MadKudu, which codified its marketing process into agents. Each correction was fed back in, so the agents accumulated judgment. When HG Insights acquired it, those agents were part of what the buyer wanted. Generic templates would have left nothing to buy.

A: {Serious, leaning in} Now, what should we watch out for?

B: {Calm, confident} Two traps matter most. First, trusting usage counters to find the cause. Second, treating deep dependence as a thin wrapper. The company learns how much it depends on a tool only when it has to leave.

A: {Wry, half laughing} So a revenue tool is a thin wrapper right up until we try to leave.

B: {Calm, confident} Exactly. Decide the dependence on purpose, and know the exit cost in advance. Optionality also costs money and attention, so not everything deserves it.

A: {Hushed, reflective} <long pause> Okay, the wrap. The model is the easy part to swap, and the workflow around it is where the lock-in lives. Decide each dependence on purpose, and know its exit cost before you need it. Dependence isn't the risk; unexamined dependence is.

A: {Curious, direct} Two questions for you, Kenji. <short pause> Which of your current AI dependencies would you rate as deep? And what would it actually cost to leave one of them?
