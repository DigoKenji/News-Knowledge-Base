---
type: Narration
title: Why making AI more resilient does not necessarily make the organisation more resilient
description: Audio episode (about 8 minutes) on the note "Why making AI more resilient does not necessarily make the organisation more resilient".
narrates: /notes/architecture/2026-12-15-why-making-ai-more-resilient-does-not-necessarily-make-the-o.md
notion_url: https://app.notion.com/p/437baf74172d81029565d8542391bf99
lang: en
order: 1
est_minutes: 8
style: dialogue
---
A: {Upbeat, curious, leaning in} Today's piece is by Christian Siegers in Architecture and Governance Magazine, and the title sounds like a contradiction. Why making AI more resilient does not necessarily make the organisation more resilient.

B: {Calm, confident} Right, and that gap is the whole point. <short pause> Most teams focus on the artificial intelligence, or AI, itself. The author says that's only half the question.

A: {Genuinely curious} Why should an architect care? Robust AI sounds like a good thing.

B: {Explaining, calm} It is. But once a business capability depends on AI, its survival depends on something else. |Mm-hmm.| Can the organisation keep delivering the outcome when it can't trust the AI?

A: {Thoughtful} Okay, the thesis in plain words.

B: {Clear, measured} Resilient AI means the AI-enabled system keeps working safely when a model, data source or tool misbehaves. AI resilience means the organisation keeps delivering its outcome when it can't rely on that system at all.

A: {Checking that it landed} So one protects the system, and the other protects the business. |Right.|

B: {Calm} Exactly. Most design work only draws the first boundary.

A: {Curious, leaning in} Where does this break? Broken AI is usually obvious.

B: {Explaining} Not always. Traditional resilience assumes technology fails loudly: a service drops, an alarm fires. <short pause> AI can fail quietly.

A: {Puzzled} Quietly, how?

B: {Explaining, with natural pauses} Quick detour: a silent failure produces no error. The output looks normal but is stale or incomplete, so monitoring built on errors and uptime never raises an alarm. <short pause> The author's example is a data pipeline that fails and leaves outdated information in a data product. Retrieval, which fetches the data the model reads, keeps running. The model gives a plausible answer.

A: {Half laughing, surprised} So every component reports healthy, and the business is already wrong. <chuckles>

B: {Calm} Right. The real test is whether the system delivers an acceptable business outcome. |Hmm.| Architecture has to define that outcome first.

A: {Upbeat, moving on} Now the bigger shift. What happens when the AI works well?

B: {Calm, explanatory} People trust more of its recommendations, some steps get automated, and fewer cases get reviewed. Everyone wants that. But slowly, parts of the interpretation and judgement move into models, prompts and workflows.

A: {Thoughtful} So the dependency is quieter than a database dependency. Nobody files a ticket for it.

B: {Explaining} Quick detour: a business capability combines people, processes, information and technology to produce an outcome. When AI takes over part of the reasoning, the capability depends on that reasoning. <short pause> The author wants that treated as a structural change.

A: {Skeptical, leaning in} Then surely the safety net is the human in the loop.

B: {Calm} Quick detour: human-in-the-loop means a designated person reviews AI output before action is taken. The author questions whether that holds over time. If AI does the work daily and people only handle exceptions, those people slowly stop doing the work.

A: {Pointed} So the reviewer is still in the chair. Can they actually take over?

B: {Firm, slower} The author's rule: a human in the loop is not necessarily a human capable of taking over. <short pause> The process diagram may show a path back to manual work, but only if the organisation still has the information, skills, authority and capacity to walk it.

A: {Thoughtful, dry} Hm. So the fallback can exist on paper and nowhere else.

B: {Calm} Yes. Hold that thought. Quick detour: an AI agent is a system where a language model decides, step by step, which actions to take with tools, adapting to the results.

A: {Curious} And when AI starts to act, what changes?

B: {Explaining} Once an agent can act, a wrong outcome no longer needs a human to turn it into business impact. An agent can get incomplete context, pick an authorised tool and act. No component has failed. Giving an agent a tool delegates authority, not just adds a feature.

A: {Skeptical} But surely permissions keep it safe?

B: {Firm} Permissions answer whether an agent may do something, not whether doing it serves the business. The author adds purpose, accountability and evidence on top. An agent can stay inside every permission and still produce a bad result.

A: {Thoughtful} And shared dependencies?

B: {Explaining} Quick detour: concentration risk is the exposure when many AI solutions share one model provider, knowledge layer, AI platform or identity service. Each can look resilient alone. |Oh.| Together, one failure hits them all.

A: {Surprised} So resilient in isolation can still be fragile overall.

B: {Calm} Right. Replaceability isn't just plugging in another model. <short pause> What matters is whether the business outcome survives the change. Some dependencies are reasonable. Others become hard to reverse.

A: {Practical} So where would an architect see this?

B: {Concrete} In the note's own examples: a business team automates an activity because AI does it consistently, and a platform team standardises AI services. Then ask where AI sits on the critical path.

A: {Curious} And how would you test it?

B: {Explaining} The author proposes deliberate tests. Remove the AI capability from an important process. Disable the primary model. Block a critical tool. Assume AI output can't be trusted for several hours. <short pause> Then ask whether people can continue, and whether previous actions can be reconstructed.

A: {Wary, leaning in} Which pitfalls matter most?

B: {Firm} Three. Fallback on paper, where the diagram looks complete but nobody can run it. Stop equals safe, where disabling an agent is treated as the answer. <short pause> Stopping it contains the agent, but the process it supports stops too. |Yeah.|

A: {Serious, leaning in} The scenario the author singles out is loss of trust. The infrastructure is green and the model responds, but nobody can rely on the output.

B: {Calm, explanatory} An outage starts a recovery procedure. Loss of trust sends no such signal, because every health indicator stays green. The organisation needs a continuity response for that case too.

A: {Thoughtful} So dashboards can't save us there.

B: {Calm} Not on their own. Ask whether the business can still reach its outcome without the AI.

A: {Warm, summing up} <long pause> Resilient AI protects the system, and AI resilience protects the outcome. Healthy components never guarantee a good result. Once AI sits in a critical capability, design the fallback and the dependencies while you still have real choices.

B: {Calm, encouraging} Two questions to take with you.

A: {Warm, slowing down} Which capability could keep running if the people who did its manual work had moved on to supervising the AI? <short pause> And which shared model, platform or identity service would break several of your solutions at once?
