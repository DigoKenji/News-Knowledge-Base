---
type: Narration
title: Before connecting AI to ERP systems, answer these 5 questions
description: Audio episode (about 7 minutes) on the note "Before connecting AI to ERP systems, answer these 5 questions".
narrates: /notes/architecture/2026-12-20-before-connecting-ai-to-erp-systems-answer-these-5-questions.md
lang: en
order: 1
est_minutes: 7
style: dialogue
---
A: {Upbeat, curious, leaning in} Today's piece is from CIO.com, called "Before connecting AI to ERP systems, answer these 5 questions," by Eamonn O'Neill. <short pause> Why should an architect care? Because AI requests very often land right on top of an existing system of record.

B: {Calm, confident explanation with natural pauses} Exactly. The author is an ERP modernization consultant. He keeps hearing from CIOs who want AI wired into old ERP software, with no clear problem to solve. So the piece works as a checklist for that moment.

A: {Surprised, half laughing} Wait, so the ERP is where the valuable data is? |Mm-hmm.|

B: {Calm, measured} Yes. Many organizations keep some of their most valuable business data in ERP platforms. The article says that data should be part of virtually every enterprise AI strategy.

A: {Curious, leaning in} Okay, what's the big idea?

B: {Calm, confident explanation with natural pauses} Connecting AI to an ERP won't create value by itself. <short pause> Without a clear business case and a competitive edge, you're just adding cost and complexity.

A: {Thoughtful, slowly} So, in one line: no problem, no value. |Right.|

B: {Patient, explaining} Pretty much. And the first question isn't technical at all. It's what problem the business is trying to solve with AI.

A: {Curious, leaning in} Walk me through the main ideas. Where do we start?

B: {Calm, confident explanation with natural pauses} Quick detour first. ERP means Enterprise Resource Planning. It's a family of business applications that runs things like finance, purchasing and inventory, and records the transactions behind them. <short pause> Many of those systems were deployed years, sometimes decades, ago. So they weren't built with generative or agentic AI in mind.

A: {Skeptical, teasing} So the old system is the first thing AI bumps into. |Hmm.|

B: {Calm, measured} Right. Which brings us to the first warning. The author cites a figure that "something like 95% of enterprise AI projects end up failing." His suspicion is that companies treat AI as a technology in search of a problem.

A: {Surprised, half laughing} So they ask "how can we use AI," instead of "which challenges can AI help us with."

B: {Calm, confident explanation with natural pauses} Exactly. And the pressure is real. Executives, boards, shareholders and customers push hard, and there's a feeling that not using AI means being left behind. The article calls this AI for AI's sake. <short pause> Cost and complexity go up, and the author says that's worse than not using AI at all.

A: {Thoughtful, slowly} So the fix is a checklist. Five questions.

B: {Calm, confident explanation with natural pauses} Five questions. First: which challenges do we need to solve? The author calls this the most critical one. If stakeholders can't state the problem in clear, specific terms, he reads that as a sign the project is driven by what everyone else is doing.

A: {Curious, leaning in} And the second?

B: {Calm, measured} Is AI the right solution at all? Being able to solve a problem doesn't make AI the best answer. <short pause> His example is SAP, which has long offered scripting, low-code development and robotic process automation, RPA. Those tools automate work by following explicit rules, without AI's cost.

A: {Curious} RPA is the software robots that repeat steps, right?

B: {Explaining, friendly} Yes. They copy the steps a person would take in an application, following fixed rules. The author says AI earns its place in two cases: when a problem needs weighing more variables than simple automation can handle, or when the context can't be written as code, like a customer's sentiment.

A: {Upbeat, curious} That's a useful test. Third question?

B: {Calm, confident explanation with natural pauses} Are the business processes mature and healthy enough? Some operational problems come from badly designed processes or low-quality data. Adding AI, the author says, is likely to make those worse. <short pause> Process maturity means how well defined, stable and controlled a process is. Data quality is how fit the data is for its intended use.

A: {Thoughtful} So data preparation is part of the AI decision, not a task for later.

B: {Calm, measured} That's the point. Check the process before the use case is approved, not after.

A: {Curious, leaning in} Fourth question sounds more technical.

B: {Calm, confident explanation with natural pauses} It is. Which AI capabilities does our ERP platform support? ERP platforms differ widely, mainly depending on how current they are. The article points to businesses on SAP's RISE initiative, who get a range of SAP-native AI capabilities that older SAP versions can't run.

A: {Surprised, half laughing} So on an old version, the built-in AI just isn't there. |Oh.|

B: {Calm, measured} Mostly, yes. Native features are easy to deploy, but they depend on the platform version. <short pause> The author's team regularly builds complex AI on top of legacy ERP for SAP customers. That may mean custom integrations or agents, and he presents it as a workable path, not a compromise.

A: {Upbeat} Good, so legacy isn't a dead end. Last question.

B: {Calm, confident explanation with natural pauses} What will we do with AI that our competitors can't? <short pause> This one is subtle. Native ERP AI is easy to deploy, and that's its weakness. Competitors can buy the same features. Custom capabilities built on the organization's own ERP data are different.

A: {Thoughtful, slowly} So the native stuff is the baseline, and the edge is custom. |Right.|

B: {Calm, confident} Yes. Native features are a shared floor. <short pause> Custom capability is where the advantage comes from.

A: {Curious, leaning in} Now the practical side. Where does this show up in a system an architect designs?

B: {Calm, measured} It shows up whenever an AI request meets an older ERP. The article's own case is a company with an old SAP system that wants AI wired in. Before any design, you ask which challenge it solves. Then you check whether SAP's scripting, low-code or RPA would do. If not, you check whether the installed version has native AI, and plan custom integrations where it doesn't.

A: {Thoughtful} So the five questions work as a gate, before any integration design starts.

B: {Calm, confident explanation with natural pauses} That's the idea. The order is clear. Problem, then the simplest adequate tool, then process and data, then platform.

A: {Curious, leaning in} Let's talk about where people get burned.

B: {Calm, measured} Four traps. Using AI where simple automation is enough. Adding AI to a broken process or poor data. Assuming the ERP can do something natively when the installed version can't. And relying only on vendor-native AI, which gives no advantage. <short pause> Each has a fix: start from a stated challenge, check the platform, repair the process, and pair native features with custom work.

A: {Surprised, half laughing} The vendor demo problem again. Roadmaps and demonstrations make native features look universal.

B: {Calm, confident explanation with natural pauses} Right. And the result is that the plan stalls when the feature turns out not to exist on the installed version.

A: {Thoughtful, slowly} Okay. There's one more trade-off, right? Modernize the ERP, or build on what we have?

B: {Calm, measured} Yes. Modernizing is the ideal, but the author says it's often not feasible. So building on the existing platform is the practical option, with the cost of custom integrations. <short pause> Those are the decisions in the note.

A: {Curious, leaning in} And the author's bottom line?

B: {Calm, confident explanation with natural pauses} Deploying AI on ERP systems without a clear plan and ROI analysis is, in his words, a recipe for failure. The business case is the condition for any ERP-connected AI work.

A: {Upbeat, curious} Let's wrap it up. <chuckles> Okay, here's the recap. Connecting AI to an ERP creates value only with a clear business case and a competitive edge. Start with the problem, then pick the simplest adequate tool. Fix processes and data before approving the use case, and check what the platform really supports. <long pause>

A: {Curious, leaning in} Two questions for you, Kenji, to think about. First: how would you set an architecture gate that forces these five questions to be answered before any AI integration design starts? <short pause> Second: who should own the answers?
