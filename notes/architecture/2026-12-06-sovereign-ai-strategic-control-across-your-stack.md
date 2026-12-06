---
type: Article Summary
title: 'Sovereign AI: Strategic control across your stack'
description: Sovereign AI is not owning the whole stack but deciding, layer by layer, where control must stay in your hands.
resource: https://www.cio.com/article/4255828/sovereign-ai-strategic-control-across-your-stack.html
tags:
- architecture
- technology-architecture
- open-weight-model
- large-language-model
- ai-agent
- local-inference
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-06T06:47:00-03:00'
sources:
- resource: https://www.cio.com/article/4255828/sovereign-ai-strategic-control-across-your-stack.html
  title: 'Sovereign AI: Strategic control across your stack'
  author: Sahil Sanghvi
status: stable
source_url: https://www.cio.com/article/4255828/sovereign-ai-strategic-control-across-your-stack.html
source: CIO.com
source_type: blog
published: '2026-12-03'
domain: architecture
subdomain: technology-architecture
concepts:
- open-weight-model
- large-language-model
- ai-agent
- local-inference
- fine-tuning
- architecture-options
- data-governance-quality
selected_by: architecture-lane
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/42ebaf74172d81ed94f0fe2c05427c97
foundation_candidates:
- sovereignty
- accountability-gap
- model-swappability
---

## 🎯 Core thesis
Sovereign AI does not mean owning every part of the AI stack; it means making a deliberate decision, at each layer, about which parts of the stack your organization cannot afford to have someone else change, restrict or switch off.

## 🧭 Why the author wrote it
When organizations adopt large language models, the conversation usually centers on open-weight versus proprietary models, judged by cost, security and performance. The author argues the more consequential question is control. If that is right, leaders must place control deliberately at each layer of the stack and keep reassessing those choices as technology, threats and operational demands change.

## Opening: control, not model choice, is the real question
### Open-weight versus proprietary models
The article frames the usual debate as a trade-off between open-weight models, whose trained weights anyone can download and run, and proprietary models, which a provider hosts and controls. Cost, security and performance "frequently dominate the conversation", according to the author. He does not dismiss these factors. He says that organizations in mission-critical environments "won't succeed by choosing a single model strategy", and that the real task is to decide where control is required and where commercial capabilities can be used without jeopardizing mission outcomes.
> 🔎 Added context: A large language model is a very large neural network trained on text to predict the next token, then tuned to follow instructions. Open-weight means the trained weights are publicly downloadable, subject to the licence.

> ❌ **Anti-pattern — debating open versus proprietary as the main question:** Model selection is framed as the central strategic decision, and control is never asked about. **Why people do it:** cost, security and performance are the factors most easily measured and compared, so they dominate the discussion. **Consequence:** the organization can pick a capable model and still discover, too late, that it cannot change, restrict or replace it when needed. **Fix:** decide where control is required first, then choose models that fit those decisions.

### Sovereignty as a spectrum
The author insists that sovereignty "is not a binary, but a spectrum". The right level can differ across models, platforms and data, depending on mission requirements. Because technologies, threats and operational demands change, the level must be reassessed continuously "to maintain effectiveness, resilience and trust". The practical effect is that sovereignty becomes a design setting with degrees rather than a yes-or-no procurement question. This is what the article means by sovereign AI in practice: deliberate decisions about control at each layer, not a single fixed posture.

## Why sovereignty matters more in an agentic world
The author notes that the concept of sovereignty is much older than modern AI. Generative and especially agentic technologies make it urgent, for three reasons.

### Security, safety and reliability under autonomy
Agentic systems create value through autonomous execution at scale. That autonomy also brings new risks and higher stakes for security, safety and reliability. The author asks how non-deterministic agentic systems can be designed for these qualities. His answer is that organizations must be able to enforce safeguards, monitor behavior and intervene when necessary. For some organizations, greater sovereignty, meaning more direct control over models, data and infrastructure, will be needed to build trustworthy autonomous agents.
> 🔎 Added context: An AI agent is a system in which a language model chooses actions, using tools, observes the results and adapts. "Non-deterministic" means the same input may not always produce the same behavior, which makes monitoring and intervention part of the design.

### Mission requirements set where control resides
The key question for an organization is whether it is equipped to deploy agents to missions where it needs more control. Operations differ widely. Less control may be "perfectly fine" for an agent that uses generalist models for non-sensitive tasks in the cloud. Complexity grows quickly as constraints stack up: data sensitivity, operational risk, usage volume, latency, connectivity and resources. Sovereign AI investments, such as mission-specific fine-tuned models, create the optionality to deploy agents across a wider set of missions.

### Accountability requires meaningful control
Delegating work to agents does not delegate accountability. Organizations remain responsible for the outcomes of agent actions, even when external providers deliver them. That dependency creates a gap between responsibility for an outcome and control over it. In many cases the gap is small and can be managed through clear governance arrangements with vendors. Accountable organizations must still identify where more direct control is needed. Sovereignty investments can give stronger, more direct accountability, both for the organization as a whole and for specific workflows.

> ❌ **Anti-pattern — equating delegation with accountability:** Work is handed to an agent or a vendor-hosted model, and the organization assumes the responsibility went with it. **Why people do it:** the agent does the work, so the outcome feels like the system's rather than the organization's. **Consequence:** when an outcome is wrong or harmful, the organization is still answerable but has no direct means to change or stop what happened. **Fix:** name an accountable owner for each agent workflow and check that the vendor arrangement gives that owner enough control to meet the responsibility.

## Evaluating sovereign AI across the stack
The author says organizations must determine where the strategic value of greater control outweighs the convenience and efficiency of commercial solutions. Three scenarios show how to reason about this, one for each layer of the stack.

### Strategic value of control versus commercial convenience
Commercial services are convenient and efficient, and they are often the right choice. The test is whether the value of control in a given layer is greater than that convenience. The article gives no formula for this. It asks leaders to weigh the cost of a disruption in each layer against the cost of keeping control, and to decide case by case.

## Scenario 1 – Platform layer
An agentic capability succeeds and becomes critical, but the organization depends on external providers for infrastructure, compute, runtime and management tools. The author asks what happens when there is a disruption.

### Platform disruption and self-hosting
Disruptions can come from outages, pricing shocks or discontinued services. They can be major or minor, and they are both unpredictable and inevitable. An organization that wants LLMs to be central to its success must estimate the cost of a platform disruption. If that cost is high enough, it should consider self-hosting some or all of the agentic infrastructure.
> 🔎 Added context: Self-hosting, or local inference, means running a model on hardware the organization controls instead of calling a provider's API. The data then stays on infrastructure the organization runs, at the price of operating that infrastructure itself.

## Scenario 2 – Data layer
An enterprise wants to use proprietary models to power agentic workflows and to draw context from its unique, proprietary and sensitive business data. Giving agents this access will likely improve the workflows. In some cases, however, the data would move into the model provider's environment for inference. Changing terms around data retention can also affect where data is stored and how it may be used. The question is how to get the most value from data while protecting it from external exposure.

### Data exposure through inference and retention
Leaders must decide on a combination of technical, contractual and policy controls over data storage, processing, access and use. The aim is a balance between risk and the value extracted. For data that is very sensitive, the author says the "sovereignty dial must be set to maximum", and he gives national security data as the example. In most cases, the right mix of controls gives enough sovereignty without giving up the benefits external vendors offer.
> 🔎 Added context: Data governance is the set of policies, roles and processes that decide who may access, use and keep data. In this article it covers both technical settings and the terms in vendor contracts.

## Scenario 3 – Model layer
An organization builds a powerful proprietary model deeply into several critical workflows. A year later, the provider discontinues the model, restricts access or sharply raises prices. The organization is disrupted and must scramble to respond. The author asks what could have protected operations.

### Fine-tuned open models as a hedge
The author states that building workflows around proprietary models is not necessarily a mistake. The mistake is failing to think through sovereignty and leaving the organization exposed to several sources of risk. In the first half of 2026, he says, many government agencies found themselves in exactly this situation. He recommends investigating whether fine-tuned open models could reach comparable performance with lower risk.
> 🔎 Added context: Fine-tuning means further training a pre-trained model on a smaller, task-specific dataset. A fine-tuned open-weight model is one the organization can run and adapt itself, which is why the author links it to lower dependence on a provider.

### Model swapping as an architecture option
The second recommendation is to explore architectures that let models be swapped quickly. Designing for swapping treats model choice as a reversible decision instead of a permanent one. The article does not describe how such an architecture is built.

> ❌ **Anti-pattern — single-model dependency with no swap path:** A proprietary model is wired deeply into several critical workflows with no tested alternative. **Why people do it:** the article notes that building on proprietary models is not necessarily wrong, and a model that performs well is tempting to integrate deeply. **Consequence:** a discontinuation, access restriction or price increase causes significant operational disruption, and the organization has to scramble. **Fix:** assess whether fine-tuned open models can match performance at lower risk, and design the workflows so that the model can be replaced.

## The leadership imperative
The author restates his main point: AI sovereignty does not require owning every component of the technology stack. It is achieved through disciplined decisions about where control matters most.

### Maintaining the control needed for trusted outcomes
The organizations that succeed will be the ones that move beyond the open-versus-proprietary debate and adopt a deeper principle: maintain the level of control necessary to achieve trusted outcomes. Organizations that decide deliberately, the author argues, will be better placed to realize value while preserving trust, accountability and operational advantage.

## 🧠 Mental models
### The sovereignty dial
**The model:** Sovereignty is a continuous setting, not a switch, and different layers, missions or datasets can sit at different points on it.
**How to apply it:** Set the level for each mission from its constraints (sensitivity, risk, volume, latency, connectivity, resources), and revisit it when those constraints change.

### Control is set per layer
**The model:** The stack has separable layers (platform, data, model), and the control decision is made for each one rather than once for the whole stack.
**How to apply it:** For each layer, ask what happens if the provider changes, restricts or switches it off, and decide whether that outcome is acceptable.

### Delegate the work, not the accountability
**The model:** Handing work to an agent or a provider does not hand over responsibility for the result.
**How to apply it:** For every agent workflow, name the accountable owner and confirm that the vendor terms and technical controls let that owner meet the responsibility.

## 🔑 Key takeaways
- Sovereign AI means keeping direct control over the models, data and infrastructure you cannot afford to have changed, restricted or switched off. It does not mean owning the whole stack.
- Sovereignty is a spectrum, and the right level can differ by layer, model and mission. It must be reassessed as conditions change.
- Agent autonomy raises the stakes for security, safety and reliability, so organizations must be able to enforce safeguards, monitor behavior and intervene.
- Delegating work to agents does not delegate accountability. Organizations stay responsible for outcomes that external providers deliver.
- Each layer needs its own decision. At the platform layer, consider self-hosting if disruption costs are high enough. At the data layer, combine technical, contractual and policy controls. At the model layer, evaluate fine-tuned open models and architectures that allow fast swapping.
- Maximum sovereignty is for very sensitive data, such as national security data. In most cases a mix of controls is enough.
- The real strategic principle is to maintain the level of control needed for trusted outcomes, which matters more than the open-versus-proprietary debate.

## 🏗️ Architecture lens
| Aspect | In this article |
|---|---|
| TOGAF domains | Technology (platform layer: infrastructure, compute, runtime, management tools, self-hosting). Data (storage, processing, access, use and retention, inference exposure). Business (mission requirements, accountability, leadership decisions). Application is touched lightly (agents in workflows, swapping models) and is not treated in depth. |
| Scope | Enterprise principle, applied mission by mission and layer by layer. The author describes one organization with many missions, not a single solution. |
| Stakeholders and concerns | Organization leaders (where control must sit, strategy). Accountable owners of agent outcomes (responsibility without control). Mission and operations owners (sensitivity, risk, volume, latency, connectivity, resources). External providers (infrastructure, model access, data terms). Government agencies (discontinued or restricted models, per the 2026 example). |
| Frameworks and notations | none named |

### Decisions and trade-offs
- **Self-host the platform or buy it commercially (Scenario 1):** The author recommends estimating the cost of a platform disruption and self-hosting some or all agentic infrastructure if that cost is high enough. The cost is the operation of infrastructure the organization would otherwise rent. The article does not quantify it.
- **Mix of controls for data (Scenario 2):** The author recommends a combination of technical, contractual and policy controls, with maximum sovereignty only for the most sensitive data. The cost is the risk that remains after the controls and the value given up by not using vendor services for that data.
- **Fine-tuned open models versus proprietary models (Scenario 3):** The author recommends investigating whether fine-tuned open models can deliver comparable performance with lower risk. The cost of fine-tuning and running them is not discussed.
- **Governance arrangements with vendors versus direct control:** The author says the accountability gap is often small enough to manage through governance with vendors. Where it is not, he recommends more direct control. The cost is the investment that direct control requires.
- **Sovereign investment versus optionality:** Mission-specific fine-tuned models are presented as an investment that creates the option to deploy agents across more missions. The cost is the upfront investment. The article does not estimate the return.
- **Architecture that allows model swapping:** The author recommends designing for rapid swapping. The article does not describe the design or its cost.

### Foundations it rests on
- [Enterprise Architecture](/foundations/enterprise-architecture.md) — the article applies the idea of aligning technology choices with mission and strategy. It never uses the term, and its only use of "enterprise" is as a loose synonym for "organization".
- [Technology Architecture](/foundations/technology-architecture.md) — Scenario 1 concerns the infrastructure, compute, runtime and management services the organization depends on, which matches this definition.
- [Data Architecture](/foundations/data-architecture.md) — Scenario 2 treats storage, processing, access and use as decisions to be governed. The article also relies on contract and policy levers, not only technical structure.
- [Architecture](/foundations/architecture.md) — the author's call to reassess decisions continuously matches the definition's "evolution" element. The article uses "architectures" informally for designs that allow model swapping.
- [Architecture domain](/foundations/architecture-domain.md) — the article's layers map onto TOGAF domains, but the article does not name the domains. The mapping in this note is the note's, not the author's.

## 🏛️ For Kenji
This is my interpretation, not the author's. For a Staff Architect, the layer-by-layer frame is a usable checklist for AI platform and vendor reviews: for each AI component, record its layer, what it would cost to lose it, and who answers for its outcomes. It also connects to the governance and risk strands of an MBA in architecture. The question it raises for your own work: which current AI dependency would you be unable to replace within weeks if its provider changed terms, restricted access or repriced it?

## 📚 Reading plan
### From the article
- [Sovereign AI: Strategic control across your stack](https://www.cio.com/article/4255828/sovereign-ai-strategic-control-across-your-stack.html) — the full original text. The article cites no other links, so read it to see the argument in the author's own words.

### To go further
- Shared responsibility models for cloud and AI services — how responsibility is split with providers, which is the basis of the article's accountability gap.
- Architecture as options — designing for the right, not the obligation, to change later, which underlies the model-swapping recommendation.
- Vendor lock-in and exit planning for LLM providers — practical ways to keep a model replaceable.
- TOGAF 9.2 architecture domains — the course baseline for mapping the article's layers to Business, Data, Application and Technology.

## Concepts
- [Open-weight model](/concepts/ai-ml/open-weight-model.md)
- [Large language model and foundation model](/concepts/ai-ml/large-language-model.md)
- [AI agent](/concepts/ai-ml/ai-agent.md)
- [Local inference](/concepts/ai-ml/local-inference.md)
- [Fine-tuning](/concepts/ai-ml/fine-tuning.md)
- [Architecture as options](/concepts/architecture/architecture-options.md)
- [Data governance and data quality](/concepts/data/data-governance-quality.md)
