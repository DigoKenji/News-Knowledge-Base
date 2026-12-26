---
type: Article Summary
title: 'AI vendor dependence: Why the model is the wrong layer to rely on'
description: The model is the least defensible layer to bet on; the workflows built around it create the dependence that matters.
resource: https://www.cio.com/article/4263935/ai-vendor-dependence-why-the-model-is-the-wrong-layer-to-rely-on.html
tags:
- architecture
- enterprise-architecture
- architecture-options
- silent-failure
- local-inference
- multi-agent-orchestration
- ai-agent
- vendor-lock-in
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-26T06:47:00-03:00'
sources:
- resource: https://www.cio.com/article/4263935/ai-vendor-dependence-why-the-model-is-the-wrong-layer-to-rely-on.html
  title: 'AI vendor dependence: Why the model is the wrong layer to rely on'
  author: Francis Brero
status: stable
source_url: https://www.cio.com/article/4263935/ai-vendor-dependence-why-the-model-is-the-wrong-layer-to-rely-on.html
source: CIO.com
source_type: blog
published: '2026-12-22'
domain: architecture
subdomain: enterprise-architecture
concepts:
- architecture-options
- silent-failure
- local-inference
- multi-agent-orchestration
- ai-agent
- vendor-lock-in
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/442baf74172d813797abfb7494f222a6
---

# AI vendor dependence: Why the model is the wrong layer to rely on

## 🎯 Core thesis
The model is the least defensible layer to bet on, so the real evaluation is which workflows and dependencies a company builds around it, and whether that dependence was chosen on purpose.

## 🧭 Why the author wrote it
The author sees technology leaders spending most of their vendor-selection effort on which AI model is best. If the thesis is right, the decision should move to what the company cannot remove within about 18 months, and to the cost and governance of that dependence.

## Models change fast. The workflows built around them are what’s worth evaluating.

### The model layer is the least defensible
The author argues that models converge and get swapped quarterly, so a model that wins this quarter's comparison will be matched or surpassed soon. A decision based on being the best today expires with the next release.

> ❌ **Anti-pattern — ranking vendors by today's best model:** choosing a provider because its model won the current comparison. **Why people do it:** the article does not say; the comparison is the visible part of the decision. **Consequence:** the decision expires with the next release. **Fix:** ask what the company will not be able to rip out in 18 months.

### The 18-month test
The better question is what the company will not be able to rip out in 18 months. The answer shows how much dependence is being accepted, and whether it was accepted on purpose. This moves vendor evaluation from model features to exit cost.

### Vendor lock-in
> 🔎 Added context: Lock-in here means the time and rework needed to switch away from a supplier. The article uses the term without a formal definition.

The author places lock-in in the setup around the model, not in the model itself. Swapping the model leaves the workflow intact, but losing the workflow means starting over. So the switching cost sits in the workflow.

## Dashboards show the cost, not the cause

### Usage dashboards versus the work itself
The author audited AI spend expecting people to use expensive models for simple work. The usage dashboards supported that story, but the actual conversation logs did not: model choice explained less than a quarter of the waste. The dashboard flagged one person as expensive, while the transcript showed a workflow that read the same file 610 times in a single run. Swapping in a cheaper model would not have fixed these issues.

> ❌ **Anti-pattern — trusting usage counters to find the cause:** reading the bill or activity counts and assuming the explanation. **Why people do it:** the article does not say; counters are the readily available view. **Consequence:** the waste stays hidden and the wrong person or model gets blamed. **Fix:** "Usage counters measure activity; only the work itself shows what is happening", so read the work.

### Silent failure
In another case, one user's content workflow made 11,398 web fetches, and 11,208 of them were identical. A reusable skill had stayed quietly broken for weeks, because nothing flags a blog post that costs 1,500 tool calls. The author's summary is that AI fails expensively and silently: nothing errors out, and the bill just grows.

### Duplicated effort and missing shared memory
Six people had independently built email and Slack triage, on three different models, without knowing about each other. When three people in different roles read the same call transcript in separate AI sessions, the company pays for it three times. The author concludes that AI cost scales with the number of readers, not the number of records, which makes it a platform problem rather than a policy problem.

## Choose AI dependence wisely

### Depth and exit cost
The author asks two questions of any tool: how deep does it sit, and what would it cost to leave? A tool deep in a revenue-critical workflow is real dependence and should be a deliberate choice. A thin wrapper is a feature that can be replaced in an afternoon.

> ❌ **Anti-pattern — treating deep dependence as a thin wrapper:** managing a revenue-critical tool as if it were replaceable. **Why people do it:** the article does not say. **Consequence:** the company learns how much it depends on the tool only when it has to leave. **Fix:** decide the dependence on purpose and know its exit cost in advance.

### The proposal workflow
Reps struggled to turn discovery and demo calls into proposals that reflected what customers had said, and a solutions engineer usually went back through the recordings by hand. The automation pulls every call and email thread with the customer, applies the internal framework and sales plays, and drafts a diagnostic of the main problem, the secondary problems and how to solve them. The author reports win rate up about 30%, and believes the link is causal because reps produced proposals more often and diagnostic quality visibly improved first. The workflow now sits in the middle of how the company sells, so it is treated as a dependence to manage.

### Sales retros
The old retro was either a 90-minute meeting dominated by the loudest voices, or a form nobody wanted to fill out. Now each rep has a 15-minute voice conversation with an AI chat assistant, guided by a prompt that asks one question at a time and probes for specifics. A second prompt synthesizes the conversations, flags where reps agree and disagree, and plays devil's advocate. The author says this gives more candid answers and surfaces patterns missed in group settings. Two prompts and a model are easy to replace, so this is the thin kind of dependence.

## Three ways to address dependence

### Orchestration separate from model choice
> 🔎 Added context: Orchestration here means the layer that decides which model handles each task and how the steps are chained. The article uses the term without a formal definition.

The company's internal agents send search work to a small model, most implementation to a mid-tier model, and only hard reasoning to the frontier model. Because the routing lives in the company's orchestration rather than in one vendor's product, replacing a single model means changing one link, not rebuilding the workflow. A second model provider reviews plans and outputs, which keeps switching a live option.

### Governance drives the choice when data is sensitive
The company rolled out on-device voice dictation instead of cloud alternatives, and the author says this was not about price or quality. Voice captures things people would never write down. Running locally removed the data-exposure question almost entirely, and no vendor ends up holding the most candid data. The author's rule: when data is that sensitive, it should choose the architecture before cost does.

### Owning the workflows that are intellectual property
The author's position is that if a company outsources how it operates, it outsources its advantage. At MadKudu, the company the author cofounded before HG Insights acquired it, marketing went from needing a team of five to release notes, feature emails and webinar distribution handled by half a person. The process was codified into agents: each correction from the cofounder was fed back into the agent and the whole pipeline was rerun, so the agent accumulated judgment. When HG Insights acquired MadKudu, the internal agents and workflows were part of what it wanted; had the company used generic templates, there would have been nothing to buy.

> ❌ **Anti-pattern — letting a vendor own your operating workflows:** outsourcing how the company runs its processes. **Why people do it:** the article does not say. **Consequence:** the company struggles to reclaim those workflows later. **Fix:** codify the process into your own agents and keep the framework, plays and corrections in-house.

## Move fast, but purposefully

### Optionality has a cost
The author says none of this means moving slowly. Deep dependence is sometimes the right decision, as the proposal automation was, and the author accepts it when the workflow earns it. Optionality costs money and attention, so not everything deserves it.

### The test for dependence
A thin wrapper that saves a team a few hours a week does not need a contingency plan. The test is whether the company chose the dependence, knew what it would take to leave, and decided the speed was worth it anyway. The author's conclusion: dependence is not the risk; unexamined dependence is.

## 🧠 Mental models

### Exit cost test
**The model:** For any tool, ask how deep it sits in the workflow and what it would cost to leave.
**How to apply it:** Treat a deep, revenue-critical tool as a deliberate dependence, and a thin wrapper as a feature you can replace in an afternoon.

### Cost scales with readers
**The model:** AI cost grows with how many people or sessions consume the same material, not with how many records exist.
**How to apply it:** Process a transcript once through a shared platform, so three readers do not each pay to read it.

### Workflow as the lock-in layer
**The model:** Swap the model and the workflow survives; lose the workflow and you start over.
**How to apply it:** Keep orchestration separate from model choice, so a model can be replaced by changing one link.

## 🔑 Key takeaways
- The model is the least defensible layer, because models converge and get swapped quarterly.
- Model choice explained less than a quarter of the author's AI waste; the rest came from how the work was set up.
- Usage dashboards measure activity; only the work itself shows what is happening.
- AI cost scales with the number of readers, not the number of records, so duplicated reads multiply spend.
- Deep dependence is acceptable when it is chosen knowingly; a thin wrapper needs no contingency plan.
- Keep orchestration separate from model choice, and own the workflows that are your intellectual property.
- For sensitive data, the architecture should be chosen before cost, as the on-device dictation decision shows.

## 🏗️ Architecture lens
| Aspect | In this article |
|---|---|
| TOGAF domains | Business (sales proposal and retro processes, workflows as IP); Application (proposal automation, retro assistant, internal agents and orchestration); Data (call recordings, email threads, sensitive voice data kept on-device); Technology (model tiers, a second model provider, on-device dictation) |
| Scope | Enterprise: the stance on AI vendor dependence covers the company's AI use, with two solution-level workflows as examples. |
| Stakeholders and concerns | CIOs and technology leaders (vendor choice, exit cost, spend); sales reps and solutions engineers (proposal quality, time spent on recordings); customers receiving diagnostics; leadership (win rate, where the business depends); data exposure for sensitive voice data. |
| Frameworks and notations | none named |

### Decisions and trade-offs
- **Accept deep dependence on the proposal workflow:** the company chose a revenue-critical dependence knowingly, for a reported win-rate gain of about 30%. The cost is that the workflow now sits in the middle of how the company sells.
- **Separate orchestration from model choice:** work is routed across small, mid-tier and frontier models, with a second provider reviewing outputs. The article recommends this and does not state its cost.
- **On-device dictation over cloud alternatives:** chosen for data sensitivity, not price or quality. The article does not state the cost; it means giving up cloud options for that workflow.
- **Codify own workflows into agents rather than generic templates:** the company keeps its framework, plays and corrections, at the cost of repeated feedback and pipeline reruns. The article does not quantify that effort.
- **Judge AI spend by the transcripts, not the dashboards:** the author read the actual logs. The article does not state what this costs in time.

### Foundations it rests on
- [Business Architecture](/foundations/business-architecture.md) — the sales process and workflows are treated as the business layer; the article speaks of workflows, not of capabilities.
- [Business capability](/foundations/business-capability.md) — the article's "workflow" maps loosely onto a capability, but it stresses how work is set up, not what the business can do.
- [Enterprise Architecture](/foundations/enterprise-architecture.md) — the stance on vendor dependence spans the company's AI use, which fits the enterprise scope.
- [Technology Architecture](/foundations/technology-architecture.md) — the models, the routing and on-device running are treated as technology choices the company can swap or keep.

## 🏛️ For Kenji
*This is an interpretation, not the author's.* For a Staff Architect, the 18-month test and the exit-cost question give a practical lens on AI vendor decisions, and they connect to the governance and vendor-management side of your MBA. Which of your current AI dependencies would you rate as deep, and what would it actually cost to leave them?

## 📚 Reading plan

### From the article
- [evaluating AI vendors](https://www.cio.com/article/4231525/how-to-make-sense-of-the-agentic-ai-tools-ecosystem.html) — context on the vendor evaluation the article criticizes.
- [orchestration](https://www.cio.com/article/4021176/ai-agent-orchestration-the-cios-crucial-next-step.html) — the orchestration layer the author keeps separate from models.
- [owning a workflow](https://www.cio.com/article/4128101/ai-workflow-tools-could-change-work-across-the-enterprise.html) — the author's definition of keeping workflow IP in-house.

### To go further
- TOGAF 9.2 business architecture — how the business layer is structured, for comparison with the article's workflow view.
- Architecture as options — how deferring irreversible decisions relates to keeping a way out of a dependence.

## 🔗 Concepts
- [Architecture as options](/concepts/architecture/architecture-options.md)
- [Silent failure](/concepts/backend-systems/silent-failure.md)
- [Local inference](/concepts/ai-ml/local-inference.md)
- [Multi-agent orchestration](/concepts/ai-ml/multi-agent-orchestration.md)
- [AI agent](/concepts/ai-ml/ai-agent.md)
- [Vendor lock-in](/concepts/architecture/vendor-lock-in.md)
