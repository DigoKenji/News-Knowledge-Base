---
type: Article Summary
title: The Enterprise Architecture Model Was Designed for Humans. What Happens When Its Primary Consumers Are Agents?
description: Enterprise architecture should move from comprehensive modelling toward connected context, provisioned by task
  for both people and AI agents.
resource: https://www.architectureandgovernance.com/uncategorized/the-enterprise-architecture-model-was-designed-for-humans-what-happens-when-its-primary-consumers-are-agents
tags:
- architecture
- enterprise-architecture
- ai-agent
- context-engineering
- adr
- architecture-diagrams
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-11-29T06:47:00-03:00'
sources:
- resource: https://www.architectureandgovernance.com/uncategorized/the-enterprise-architecture-model-was-designed-for-humans-what-happens-when-its-primary-consumers-are-agents
  title: The Enterprise Architecture Model Was Designed for Humans. What Happens When Its Primary Consumers Are Agents?
  author: Holt Hackney
status: stable
source_url: https://www.architectureandgovernance.com/uncategorized/the-enterprise-architecture-model-was-designed-for-humans-what-happens-when-its-primary-consumers-are-agents
source: Architecture & Governance Magazine
source_type: blog
published: '2026-11-27'
domain: architecture
subdomain: enterprise-architecture
concepts:
- ai-agent
- context-engineering
- adr
- architecture-diagrams
- ontology
- architecture-governance
selected_by: architecture-lane
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/427baf74172d81669598c74a5f5096ed
---

## 🎯 Core thesis
Enterprise architecture should move from comprehensive modelling toward connected context, provisioned for each task to both people and AI agents.

## 🧭 Why the author wrote it
Enterprise architecture has been organised around models that humans can navigate, which leaves much architectural knowledge in documents, discussions and decision records outside the repository. The author, Renjith Madathum Padikkal, a Principal Enterprise Architect at AstraZeneca, says the views are his own, and argues that AI agents can follow connections across that scattered knowledge. If he is right, a repository should be judged less by how completely it models the enterprise and more by how well it connects and provisions context to whoever, or whatever, is doing the work.

## Opening: the balancing act between comprehensiveness and simplicity
The article frames enterprise architecture as a trade-off: a representation must be comprehensive enough to support decisions, yet simple enough to understand. The profession has answered with models, viewpoints, abstractions, metamodels and visualisations, which the author says makes sense while humans are the main consumers. People have finite attention, so a model holding every detail would rarely be useful as a single view. The knowledge left outside the models was, in the author's words, a practical constraint rather than a failure of the discipline.

### Enterprise architecture models
The models represent applications, capabilities, integrations, technology platforms and business processes, so that architects can navigate complexity and communicate intent. Viewpoints select what a given reader sees, and abstraction hides detail the reader does not need. The article's point is that these tools are shaped by human cognitive limits.
> 🔎 Added context: a metamodel is the schema that defines which kinds of element and relationship a model may contain.

### Architecture repository
Repositories have traditionally focused on structured representations of the enterprise. They are where the models above are kept, and they support governance and analysis. The article's critique concerns scope, not purpose: the repository holds the structure but not the wider body of architectural knowledge.
> 🔎 Added context: "repository" here means a store of architecture models, not a source-code repository.

## Agents have a different relationship with context
AI models can research, synthesise, interpret and reason across sources. Connected to tools and information, they retrieve evidence, follow relationships and assemble what a task needs, which the author contrasts with a human navigating a repository. The worked example is an agent designing an integration between two enterprise applications. It needs the application landscape, integration patterns, technology standards, security constraints, past decisions, interface contracts and solution designs, which may be spread across dozens of artefacts.

### AI agent
The article's agent is a model connected to tools that explores a problem, retrieves evidence and assembles information for the task in hand. Its context use is fundamentally different from a person browsing views. The integration example shows why: the task needs many artefacts at once, not one document.
> 🔎 Added context: see the ai-agent concept; an agent is a system in which a model chooses tool actions step by step toward a goal.

### Connected context
The author notes that a conventional architecture diagram is a useful starting point but is unlikely to hold everything. The relevant context may be a decision record, an HLD (a high-level design document for a solution), an API specification, a repository, a technical discussion or an operational observation. The opportunity is to let the agent access, navigate and synthesise the connected context around the relevant entities.

> ❌ **Anti-pattern — diagram-only context:** giving an agent a diagram or application inventory and treating that as the architecture. **Why people do it:** the article does not say; a diagram or inventory is usually the artefact a repository already holds (my reading). **Consequence:** the agent misses decisions, constraints and contracts held elsewhere, which the article says it would need. **Fix:** connect each entity to the documents, decisions and evidence that explain it.

## The model is no longer the entire knowledge representation
Structured models remain essential. They give a foundation for identifying entities, establishing relationships, navigating dependencies, supporting governance and enabling analysis. Without structure, enterprise knowledge becomes an unmanageable collection of documents. But structure need not be the sole representation: an application can be a structured entity while linked to the documents, decisions, evidence, assumptions, constraints and observations that explain it.

### Structured model and connected knowledge
Some knowledge may be formally modelled, and the rest may stay in its original form with meaningful connections to the relevant entities. The author says the distinction matters because the objective is not to convert every document into a modelling element. The objective is a connected body of enterprise context that keeps what structured models do well while making the wider knowledge accessible. He adds that AI can make these connections at a scale that predominantly manual approaches have struggled to reach.

> ❌ **Anti-pattern — converting every document into a model element:** turning each decision, document and observation into formal modelling elements. **Why people do it:** the article does not say; a single uniform representation looks tidy (my reading). **Consequence:** the article states none; the implied cost is modelling effort for every artefact, which leaves much knowledge outside the model anyway. **Fix:** model the entities that need structure and link the rest in its original form.

## Provision context for the task, not just for the viewer
If humans and agents consume knowledge differently, the author asks, repositories should reconsider how they provision information. A human exploring a landscape may need a capability map, an application landscape, a dependency diagram and a direction summary. An agent running an architecture review may need approved patterns, relevant decisions, design constraints, technology standards, evidence, dependencies and unresolved questions. The context may be shared, but its assembly should reflect the consumer and the task. The design principle is stated in bold: **Provision context for the task, not just for the viewer.** Doing this requires more than document retrieval, because context must be connected, governed, permission-aware, evidence-backed and assembled dynamically. The author concludes that context provisioning becomes an architectural capability in its own right.

### Context provisioning
Context provisioning is assembling, for one consumer and one task, the connected knowledge that consumer needs, in a form it can use. The contrast is with a fixed view built for every viewer. Because assembly depends on permissions and governance, the author treats it as something architecture must design, not only a retrieval feature.
> 🔎 Added context: this is close to context-engineering, the discipline of choosing what a model sees at each call. The article does not use that term.

### Trust in retrieved artefacts
Agents must distinguish approved architecture from proposals, observations from assumptions, and current information from potentially outdated knowledge. They should not treat every retrieved artefact as authoritative. Status and currency therefore have to travel with the artefact rather than be guessed by the reader.

> ❌ **Anti-pattern — treating every retrieved artefact as authoritative:** an agent that quotes a proposal or an old design as the current architecture. **Why people do it:** the article does not say; retrieval returns relevant text, and relevance is easy to mistake for approval (my reading). **Consequence:** the article states none; the implied risk is decisions resting on unapproved or outdated material. **Fix:** record status, origin and currency with each artefact so the consumer can weigh it.

## Towards agent-first context infrastructure
The author says an agent-first approach does not mean human-last architecture, nor abandoning established modelling. It means designing enterprise context with agent consumption as a first-class consideration. Repositories could evolve from manually maintained representations toward connected context infrastructures that support both human understanding and agentic work. The implications reach solution design, architecture reviews, software development, technology assessments and impact analysis. The closing argument is that the role of Enterprise Architecture extends beyond maintaining models to establishing the structures, connections, governance and provisioning through which people and agents use knowledge. The final line asks "how effectively we can make its knowledge available to the people and agents responsible for understanding, designing and evolving it."

### Agent-first design
The concept is to design the context with agent consumption in mind from the start while keeping human understanding. The article is explicit that this does not reject modelling. The test it implies is whether an agent can find the connected knowledge a task needs.

> ❌ **Anti-pattern — human-last architecture:** designing the repository only for agents and dropping the models people use. **Why people do it:** the article does not say. **Consequence:** the article states none; it explicitly rejects this direction. **Fix:** keep the established models and build the connected context beside them.

### Continuous loop of evidence
Work done by agents and teams can generate new architectural evidence and knowledge. That output can be evaluated and incorporated into the evolving context, which the author describes as a possible continuous relationship between enterprise context and the work that changes the enterprise. He presents this as a possibility, not an established mechanism.

## 🧠 Mental models
### Provision for the task
**The model:** The same enterprise knowledge should be assembled differently for each consumer and task, rather than shown once to every viewer.
**How to apply it:** Before building a view or retrieval path, name the consumer and the decision it must support, then select the connected artefacts that decision needs.

### Structured core, connected periphery
**The model:** Formal models hold the entities and relationships that need governance, while other knowledge stays in its original form, linked to them.
**How to apply it:** Model the entities that drive governance and analysis, and link decisions, documents and evidence to those entities rather than converting them.

### Status travels with the artefact
**The model:** Every retrieved item should show whether it is approved, a proposal, an observation or an assumption, and how current it is.
**How to apply it:** Tag each artefact with status, source and date when it is created, so consumers can filter and weigh it.

## 🔑 Key takeaways
- Knowledge an architect needs for a decision may sit outside the model, in decision records, HLDs, API specifications, repositories and discussions.
- Structured models stay essential for identifying entities, relationships, dependencies and governance; the author does not propose replacing them.
- Documents need not become modelling elements; the author prefers meaningful connections to their original form.
- Context should be provisioned for the consumer and task, for example approved patterns, decisions, constraints and evidence for an agent's architecture review.
- Context must be connected, governed, permission-aware, evidence-backed and assembled dynamically, so retrieval alone is not enough.
- Agents must separate approved architecture from proposals, observations from assumptions, and current from potentially outdated knowledge.
- Work done by agents can feed new evidence back into enterprise context, which the author presents as a possible continuous loop.

## 🏗️ Architecture lens
| Aspect | In this article |
|---|---|
| TOGAF domains | Business (capabilities and business processes named as modelled elements), Application (applications and integrations), Technology (technology platforms). Data is not covered as a domain; knowledge and artefacts are discussed, but not data assets. |
| Scope | Enterprise: the argument concerns how the enterprise as a whole is represented and provisioned. The integration example is a solution-level case inside that scope. |
| Stakeholders and concerns | Enterprise architects maintaining repositories (keeping models useful without losing wider knowledge); solution architects designing an integration; AI agents as consumers (need relevant, trustworthy context); architecture reviewers and governance (need approved versus proposed status, currency and permissions). |
| Frameworks and notations | None named. The article uses "models", "viewpoints", "metamodels" and "visualisations" generically and names no TOGAF, ArchiMate or BPMN. |

### Decisions and trade-offs
- **Structured model alone vs. connected knowledge:** The author chooses to keep structured models and connect the wider knowledge to them, rather than model everything or leave documents unlinked. Cost: connections need governance, and the author says AI can help build them at scale; the article gives no effort estimate.
- **Viewer-oriented views vs. task-provisioned context:** The author recommends assembling context per consumer and task. Cost: dynamic assembly must respect permissions, governance and evidence, which makes provisioning a capability to design and run.
- **Human-first vs. agent-first design:** The author makes agent consumption a first-class consideration but explicitly keeps human understanding and established modelling. Cost: one repository must serve two kinds of consumer with different needs.

### Foundations it rests on
- [Enterprise Architecture](/foundations/enterprise-architecture.md) — the article treats the repository of structured models plus a connected context layer as the job of EA, stretching the working definition (steering change) toward provisioning knowledge to people and agents.
- [Enterprise](/foundations/enterprise.md) — the article treats the whole enterprise as the scope that context must cover, consistent with the working definition.

## 🏛️ For Kenji
This is your interpretation, not the author's. The article's distinction between approved architecture and proposals resembles the status and provenance questions that AI governance faces when an agent reads internal documents, which bears on [architecture governance](/concepts/architecture/architecture-governance.md) in your MBA and on your AI governance background. The question it raises: who is accountable for marking an artefact as approved, and how does that status reach an agent before the agent acts on it?

## 📚 Reading plan
### From the article
- The article cites no outside links, so there is nothing to follow from its text.
### To go further
- TOGAF architecture repository — the course baseline's own account of where architecture artefacts are held, to compare with the article's view of a repository.
- Context engineering for LLM agents — how to choose what an agent sees at each call, the mechanism behind task-based provisioning.
- Architecture decision records — the short documents behind the "decision records" the article mentions; the ADR concept in this [ontology](/concepts/data/ontology.md) gives the baseline.
- Knowledge graphs and ontologies — a data-side way to represent entities and typed links, one implementation route for connected context.

## Concepts
- [AI agent](/concepts/ai-ml/ai-agent.md)
- [Context engineering](/concepts/ai-ml/context-engineering.md)
- [Architecture decision record](/concepts/architecture/adr.md)
- [Architecture diagrams and diagram-driven design](/concepts/architecture/architecture-diagrams.md)
- [Ontology](/concepts/data/ontology.md)
- [Architecture governance](/concepts/architecture/architecture-governance.md)
