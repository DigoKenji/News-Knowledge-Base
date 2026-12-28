---
type: Article Summary
title: 'AI-Assisted Discovery of Legacy Systems: Recovering Business Context and System Structure in Apache OFBiz'
description: AI agents can map legacy systems fast, but humans must decide boundaries, data ownership and where extraction
  starts.
resource: https://www.infoq.com/articles/ai-legacy-system-discovery-ofbiz
tags:
- architecture
- application-architecture
- integration-database
- ai-agent
- software-architecture
- coupling-cohesion
- event-driven-architecture
- shadow-testing
- differential-testing
- strangler-fig
- data-governance-quality
- microservices
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-22T06:47:00-03:00'
sources:
- resource: https://www.infoq.com/articles/ai-legacy-system-discovery-ofbiz
  title: 'AI-Assisted Discovery of Legacy Systems: Recovering Business Context and System Structure in Apache OFBiz'
  author: Ashok Patidar, David Gagne, Joshua Hoke, Leela Kumili
status: stable
source_url: https://www.infoq.com/articles/ai-legacy-system-discovery-ofbiz
source: InfoQ
source_type: blog
published: '2026-12-22'
domain: architecture
subdomain: application-architecture
concepts:
- integration-database
- ai-agent
- software-architecture
- coupling-cohesion
- event-driven-architecture
- shadow-testing
- differential-testing
- strangler-fig
- data-governance-quality
- microservices
- agent-harness
- data-model
selected_by: architecture
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/43ebaf74172d8121a8b5fb7c4fdeef72
---

## 🎯 Core thesis
AI agents can speed up the discovery of a legacy system's structure and business rules, but the maps they produce are hypotheses, and people must decide the module boundaries, data ownership and starting point of any modernization.

## 🧭 Why the author wrote it
Legacy modernization is slow because specialists spend months reconstructing what the system does before any change can start. The article asks whether agentic tools can shorten that discovery phase for Apache OFBiz, an open-source ERP, if they are anchored to a business goal and every finding is checked against the code. If the thesis holds, discovery gets cheaper while the judgment calls stay with the team.

## Key Takeaways
The article opens with a summary of five points, which the rest of the article develops. Expanded:
- Clear business goals for modernization tell AI agents which workflows to map and which details to ignore. Without that anchor, an agent can produce a large amount of accurate but irrelevant detail.
- In the OFBiz case study, the agent wrote scanners for the system's code and configuration instead of reading the code directly. The scanners produced repeatable maps of modules and dependencies that engineers can verify.
- Module boundaries, data ownership and dependencies still need human judgment. In OFBiz, nine components reference the order header, and the code alone cannot show which one should own it.
- Starting with a capability that mostly reads shared data lets a team learn how to extract, deploy and run a new service with less risk.
- Keeping the legacy system as the source of truth while the new service runs side by side turns a risky cutover into a series of small, reversible steps.

This article was written by participants of the online QCon Certified Architect Program as the capstone of their work, and it reflects the cohort's shared learning on AI and modern architecture.

## Why Legacy Discovery Is Slow and Costly
The article opens with Frederick Brooks, who observed in *The Mythical Man-Month* (1975) that software systems reach an end of life when entropy makes them infeasible to maintain. The author notes that in the last 50 years many organizations have found this true and replaced legacy systems, often at great cost.

Before development starts, specialists spend months reconstructing what the system does, analyzing business requirements, identifying dependencies and planning where and how to begin. The industry relies on proven techniques here: small incremental changes where possible, approaches such as the Strangler Fig pattern, extensive testing, and comparison with the results of the existing system.

> 🔎 Added context: The Strangler Fig pattern replaces a legacy system gradually, routing features one at a time to a new implementation until the old system can be switched off.

The article works through four discovery steps for migrating an OFBiz-based system: understanding the business context, mapping module boundaries and the [data model](/concepts/data/data-model.md), planning a validation strategy, and deciding where to start. For each step it asks whether agentic tools make modernization cheaper and where human judgment and collaboration remain essential.

OFBiz is an open-source ERP with modules for inventory management, accounting, order fulfillment, shipment, manufacturing and more. The authors analyzed the public project as of November 2026, so every finding can be checked against public code. Their business frame is a mid-size retailer running OFBiz largely as shipped. The retailer wants to add ship-from-store fulfillment, but every change to order handling takes weeks because orders, inventory and payments are built and released together.

## Understanding the Business Context
The author's first claim is that the hardest part of modernization is understanding the legacy system well enough to know what should change, and that this understanding is often buried in layers of abstraction. Pointing an LLM at a whole codebase surfaces many technical details, but most of them may not matter, and some could be simplified if seen fresh. Without clear goals, the author warns, an LLM can take a team on a long and expensive journey that does not reach the target. So the business context comes first.

#### Architecture Inception Canvas
The business context is captured by a set of questions, best answered with heavy human involvement. The answers become guiding principles and a shared language for people and LLMs. The article uses the Architecture Inception Canvas to record them. The five questions are:

- What is the business case (for the software to be modernized)?
- What is the business context (users, outside systems)?
- What is the functional overview?
- What are the quality goals driving modernization?
- What are the constraints limiting modernization freedom (organizational and technical)?

Figure 1 in the article is a canvas filled in for OFBiz as an open-source product. The figure is an image, so only its caption is available to this note. For the retailer, the business case narrows to adding ship-from-store fulfillment without weeks-long release cycles for order handling.

#### Scope of the modernization phase
The canvas does not ask one question the author considers essential: what is the scope of this phase of modernization? Answering it needs a closer look at the system. For the retailer, the scope is the order-to-payment workflow, because that is the workflow that ship-from-store changes most.

> ❌ **Anti-pattern — Whole-codebase sweep with vague instructions:** handing an LLM the entire codebase and asking it to explain the system. **Why people do it:** it is the fastest first step and the output looks thorough. **Consequence:** a large volume of technical detail that is hard to sort, costly to produce, and not tied to what the business needs to change. **Fix:** frame the business case, context and scope first, then ask the agent questions about that workflow only.

## System Mapping
Before modernizing, engineering teams need to understand more than the code. They need to know how the business uses the system, how capabilities are organized, how components depend on each other, and how data flows through the application. These relationships are rarely documented, especially in systems that have evolved for years. A simple user-facing feature can depend on several services and on shared business logic.

AI agents can accelerate this discovery, but the maps they produce are hypotheses, not facts. The practical approach is to start with one business workflow and validate every finding against the implementation. For OFBiz, the authors followed the order-to-payment workflow through the current source code. Figure 2 shows, for each layer of the system, the file the agent read and the question that layer answers. The figure is an image; its caption says it was built with Claude from the OFBiz documentation.

### How We Built the Map
The team used a single AI agent (Claude) in a guided conversation, not a multi-agent pipeline. The agent summarized OFBiz's architecture from the official documentation, and the team paired each layer with the question it answers. The agent then wrote two small scripts that parse the service, event-condition-action (ECA) and entity definitions. The scripts produced the counts behind Figures 3 and 5 and Table 1. The authors verified each example at its file and line.

#### Agent-written scanner
Instead of having the agent be the scanner, the team had it write one. The scanner can be run again and checked by engineers, which is why the authors say the results were repeatable. This is the article's central method for keeping AI-assisted discovery reviewable.

### Identifying Module Boundaries
The first question is where one business capability ends and another begins. The article uses two ideas to frame it. The first is David Parnas's information hiding principle, that modules should encapsulate design decisions likely to change independently. The second is that micro-frontend boundaries, drawn around business responsibilities, outlast boundaries drawn around page layout.

#### Information hiding
Information hiding says a module's boundary should enclose the decisions that are likely to change together. The article's example is a team that A/B tests checkout steps, moves the payment form or merges pages. In a micro-frontend design, those changes would stay inside an ordering micro-frontend and would not touch inventory or accounting screens. The open question for OFBiz is whether its components change the same way, or whether a change to ordering ripples into product and accounting.

#### Component boundaries versus business capabilities
In OFBiz, component boundaries do not automatically match business capabilities. The product component alone contains 21 service definition files. Grouped by name, they suggest at least six candidate capabilities, including pricing, inventory, shipping and supplier management (Figure 3).

Technical relationships cannot settle the boundaries alone. Two capabilities may communicate often yet have different owners and different reasons to change. That decision belongs to domain experts and the engineering team. The article suggests Event Storming as a practical workshop method for it.

#### Event Storming
Event Storming is a workshop technique in which people map the business events in a process together. The article uses it with the ECA rules the agent found, which already name many business events, to give the workshop a head start. Figure 4 is an illustrative outcome for the order-to-payment flow, seeded with events from verified ECA rules. The figure is an image.

The grouping from the agent differs from OFBiz's own components in two places. Payments and accounting share one OFBiz component, while inventory and shipping sit inside product. Whether each pair is one boundary or two is for the workshop to decide.

### Cross-Module Dependencies and Encapsulation Violations
The second question is how modules interact and whether those interactions respect their boundaries. The concern is how much one component must know about another's internals.

#### Coupling and encapsulation
The article draws on Vlad Khononov's work on coupling. Dependencies on explicit contracts preserve encapsulation, while dependencies on another component's internal data erode it. A dependency is not automatically a violation, and the article offers a way to decide which kind a given dependency is.

#### Event-condition-action (ECA) rules
> 🔎 Added context: In OFBiz, an ECA rule is configuration that says which service to run when a given service is invoked and a condition holds. The calling code does not call the triggered service directly.

The hardest dependencies to see come from ECA rules, because they trigger services that the calling code never invokes. When an order is cancelled, a rule in the order component's `secas.xml` runs the accounting service `releaseOrderPayments`. Across the current source, 100 of 363 service ECA rule actions trigger a service in a different component. Figure 5 shows 39 of those 100 in the order-to-payment flow. Each number counts rules declared in configuration, not runtime calls.

Figure 5 is an image; its caption confirms the 39-rule count from the order-to-payment flow.

For the cancellation rule that releases payments, the article lists three options:

- **Keep it.** While order and payments are deployed together, an in-process rule is cheap and reliable.
- **Make it explicit.** Publish an "order cancelled" event that payments subscribes to, which turns hidden coupling into a contract.
- **Move it.** If releasing payments is a payments policy, the rule belongs inside the payments boundary.

The volatility test from Khononov helps choose among them. Coupling in code that rarely changes can stay. Coupling where the business is about to change should be made explicit first.

### Shared Data and Who Owns It
The third question is where data resides, which components access it, and who is responsible for its integrity. Shared data creates dependencies that never appear in service-level diagrams. In OFBiz, all components use one shared entity engine, and the entities are defined in a separate data model component. The article says this is close to what Martin Fowler calls an integration database.

#### Integration database
> 🔎 Added context: An integration database is one database that several applications read and write directly, so the applications integrate through shared tables rather than through published interfaces.

The order header is referenced by code in nine components. Table 1 shows the four that matter to this workflow. Three entities are created by more than one component.

| **Entity** | **Order** | **Product** | **Accounting** | **Manufacturing** |
|---|---|---|---|---|
| `OrderHeader` the order itself | **creates** | reads\* | reads | reads |
| `OrderItemShipGrpInvRes` inventory reserved for an order | **creates** | **creates** | – | reads |
| `OrderPaymentPreference` money received or refunded | **creates** | – | **creates** | – |
| `Payment` money received or refunded | **creates** | – | **creates** | – |
| `InventoryItem` stock on hand | reads | **creates** | reads | reads |

**creates: code that creates records, checked by hand. reads: entity referenced in code. –: no reference. \* The scan first flagged this as a write; on inspection, it was a lookup key. All five entities are defined in a separate data model component, not in the components that use them.**

***Table 1: Which components create and read the order-to-payment entities. Source: Author-created with Claude (Anthropic) from apache/ofbiz-framework, commit 4f19231.***

The article's point is that multiple readers can be intentional, but multiple writers need a closer look. When several components create the same business data, the team must understand how consistency and validation are maintained. The article compares this with GraphQL federation. Federation makes API responsibility explicit, but owning an API does not establish ownership of the underlying business data.

#### Order payment preferences
Order payment preferences show why access does not settle ownership. The order component creates one at checkout. The accounting component creates another in `processCaptureSplitPayment` when a payment is captured in parts. If payments were extracted, one side would have to own the entity and the other would request changes through a contract. Deciding which side owns it requires business context, and that decision shapes where modernization can begin.

> ❌ **Anti-pattern — Several writers without a named owner:** many components create the same business records and nobody is explicitly responsible for their integrity. **Why people do it:** shared tables make each feature easy to add locally. **Consequence:** the dependency is invisible in service diagrams, and extracting one component breaks the others. **Fix:** name one owner per entity, and have the other components request changes through a contract. The article's own framing supports this reading, though it does not use the phrase "named owner".

## Validation: Deciding How to Test the Replacement System
How can a business have confidence in the replacement system? The article recommends lowering the risk by planning the high-level validation approach early and by discovering the important corner cases. Legacy systems often hold domain knowledge about corner cases that are rare but matter when they occur. The example given is a customer ordering more units than are in stock. Should the order be rejected, backordered, or partly filled with the rest left as a backorder? Should it ship in several shipments from different locations?

The article lists five approaches to answering such questions:

- **Code reading.** Read the legacy code, if it is available. This can take a long time, relies on specialists who know legacy technologies, and can be overwhelming.
- **Agentic analysis.** Ask agents specific questions about business rules. They can produce truth tables, sequence diagrams and other visuals of corner cases from source code, configuration and documentation. An analyst must verify these and decide which rules are important and which are accidental, because legacy systems have bugs too.
- **Black-box testing.** Extract test cases from the legacy system's inputs and outputs, then compare the replacement's results with the same inputs.
- **Parallel runs.** Run the legacy and modern systems side by side, and file a bug whenever their results unexpectedly disagree.
- **Specification-first testing.** Think through the rules from the business perspective, encode them as Gherkin/Cucumber scenarios, and let agents draft scenarios from a human-written specification. The article cites Bob Martin's 2026 livestream on this, and warns that agents should not be relied on to grasp the business requirements completely.

#### Using discovery as the basis for tests
The team should write down how each module of the replacement will be tested and what the intended business rules are. These specifications can serve as context for an [agent harness](/concepts/ai-ml/agent-harness.md) that produces and runs test cases. They can also be reviewed with business experts so that product management and programmers agree on the requirements. At this stage agents reduce toil and highlight areas for closer examination, freeing people to evaluate requirements. They do not replace human judgment.

## Core Problem Identification: Choosing Where to Start
Once the business context, module boundaries and data flows are understood, the next question is where to start. The answer is rarely obvious, because many modules look important and almost every module depends on something else.

This is a good place to use AI agents. The team can point them at version-control history to find which code changes most often and which files change together. Then the dependency and data maps and the defect history can be layered in. Together these signals show the parts of the system that are hardest and most expensive to maintain.

Agents can produce a map of hotspots. Deciding which hotspot to tackle is where human judgment is essential, because the agent cannot say which improvements matter most to the business or how much risk the organization will accept.

> ❌ **Anti-pattern — Starting with the most complex hotspot:** choosing the hardest, most entangled part of the system first. **Why people do it:** it is the most visible pain and the most obvious place to show progress. **Consequence:** the team takes on the hardest problem before it has learned how to extract a capability, handle integrations, set up deployments and run new services on its own. **Fix:** weigh candidates by value of change and extraction risk, and start with a lower-risk capability.

### Value of change and extraction risk
The article weighs each candidate from two angles:

- **Value of change.** How important is the capability to the business? How often does it need to change? Is the current system slowing it down?
- **Extraction risk.** How tightly is it coupled to other modules? Does it share entities with other parts of the system? How well does the team understand it?

The system mapping findings make extraction risk concrete. In OFBiz the order header is referenced in nine components, and inventory reservations are created by more than one component. A capability that writes those entities carries high risk. A capability that mostly reads shared data and makes a decision is a safer first move. The article's aim is not a ranked list from an agent. It is a choice the team can explain: which capability, which dependencies, which risks, and which value.

## Extracting the First Capability: Fulfillment Decisioning
Fulfillment decisioning, which decides which facility fulfills an order, sits on the order-to-payment path. The article calls it a good first candidate. Ship-from-store changes it directly, and it can be separated from the inventory writes that come after it. The article describes five steps for extracting it.

1. **Understand the current logic.** Agents trace decision logic spread across code, configuration and implicitly triggered ECA rules into one picture.
2. **Validate the findings.** Some rules are requirements, some are workarounds and some are bugs. The legacy system is not always right. The agent raises the questions, and domain experts decide what to keep.
3. **Run side by side.** The new service receives the same inputs while the legacy system still makes the real decisions. Agents group the differences for human review, and traffic shifts gradually once the team is confident.
4. **Keep rollback simple.** Reservations and other writes stay in the legacy system, so rollback means routing traffic back.
5. **Retire the old code.** Once the new service is reliable, the legacy logic is removed. Moving data ownership is a separate step.

#### Side-by-side running
> 🔎 Added context: Running a new service on the same inputs while the old system alone controls outcomes is close to shadow testing. The article's step 3 is the same idea applied to a live capability.

The article's guidance is that the first migration should move the capability mostly as it is, fixing only the anti-patterns that would hurt the new service. Chasing the north-star design during the move adds risk and makes it harder to tell a migration bug from an intended change. Those improvements become a fast follow-up.

> ❌ **Anti-pattern — Redesigning during the first move:** changing the target design while migrating the capability. **Why people do it:** the legacy design looks poor and the new target design is known. **Consequence:** more risk, and migration bugs get mixed up with intended changes. **Fix:** migrate as-is, fix only what would harm the new service, and schedule the redesign as a follow-up.

## Anchor Discovery to the Business Context
When starting any modernization, the article warns that the path is unlikely to be easy, fast or cheap. Do AI agents change that? For discovery, the authors say yes. In their OFBiz analysis, agents traced the order-to-payment workflow, exposed dependencies hidden in ECA rules, and revealed data shared across components much faster than manual code reading would have. The agents could not decide whether a dependency was unwanted coupling, who owned shared data, or where a boundary should lie.

The article's recommendations are to anchor discovery in business goals, just as the retailer's ship-from-store goal narrowed the scope to one workflow. Have agents write scanners rather than read code, as the team did to map ECA dependencies and shared entities, and treat every result as a hypothesis. Choose the first capability by value and extraction risk, as with fulfillment decisioning, and run it with the legacy system as the source of truth. Above all, build a plan that the people in the room support.

## 🧠 Mental models
### Agent writes the scanner
**The model:** Use an agent to write a repeatable program that inspects the code, rather than using the agent as the inspector.
**How to apply it:** Ask for a parser or scanner for a specific question, run it, and have engineers check its counts against the source at file and line.

### Discovery output is a hypothesis
**The model:** A map generated by an agent describes what the code suggests, not what is true about the business.
**How to apply it:** Before a map shapes a decision, validate each finding against the implementation and against domain experts.

### Keep, make explicit, or move
**The model:** Every cross-module dependency can be kept as is, turned into an explicit contract, or moved to the module that owns the policy.
**How to apply it:** Start with the dependency's volatility. Where the business is about to change, make the dependency explicit first. Where the policy belongs to another module, move it.

### Value of change versus extraction risk
**The model:** The first capability to extract should be chosen by how much the business needs it to change and how hard it is to separate from the rest.
**How to apply it:** Score each candidate on both axes. Prefer a valuable capability that mostly reads shared data over the most tangled hotspot.

### Keep the legacy as source of truth
**The model:** While a new service runs beside the legacy system, the old system keeps the authority over real outcomes and the writes.
**How to apply it:** Route traffic to the new service gradually, compare results, and make rollback a routing change.

### Move first, improve second
**The model:** A migration should preserve behaviour and fix only what would break the new service. Design improvements follow once the move is stable.
**How to apply it:** Keep a separate list of intended improvements and do not mix them into the migration change set.

## 🔑 Key takeaways
- Business goals set the scope of discovery: the retailer's ship-from-store goal narrowed the work to the order-to-payment workflow instead of the whole OFBiz system.
- Agent-written scanners produced repeatable maps. In OFBiz, 100 of 363 service ECA rule actions cross component boundaries, and 39 of them sit in the order-to-payment flow.
- Those counts come from rules declared in configuration, not from observed runtime calls, so they describe possible dependencies rather than measured ones.
- Nine components reference the order header, and three entities are created by more than one component. The code cannot say which component should own them.
- The first extraction should favour a capability that mostly reads shared data. Fulfillment decisioning qualifies, and its reservation writes stay in the legacy system.
- Running the new service side by side, with the legacy system still making the real decisions, makes rollback a matter of routing traffic back.
- The first migration should move the capability mostly as it is, and redesign comes afterwards as a separate follow-up.

## 🏗️ Architecture lens
| Aspect | In this article |
|---|---|
| TOGAF domains | Business: the business case, the retailer's ship-from-store goal, the order-to-payment workflow and the scope question. Data: shared entities, their creators and readers, and who owns them. Application: module and component boundaries, ECA-driven service dependencies, and the extraction of fulfillment decisioning. Technology: not covered. The article mentions deploying and running a new service only as a skill to learn, and describes no technology architecture. |
| Scope | Segment or capability. The work covers one workflow (order-to-payment) inside one ERP, and one capability to extract first. It is not an enterprise-wide analysis, and the article says the scope of each phase is a deliberate choice. |
| Stakeholders and concerns | Business leaders and product management, who want faster ship-from-store releases. Domain experts, who decide which rules are requirements and which are bugs. The engineering team, which must keep order, inventory and payment behaviour correct and must learn to run a new service. Analysts, who verify agent output. Specialists in legacy technology, whose knowledge is scarce. |
| Frameworks and notations | None of TOGAF, ArchiMate or BPMN is named in the article. Named: the arc42 Architecture Inception Canvas, Event Storming, Gherkin/Cucumber, the Strangler Fig pattern, information hiding, and Khononov's coupling and volatility ideas. |

### Decisions and trade-offs
- **What to do with a cross-component cancellation rule (release payments on order cancel):** keep the in-process ECA rule, make it an explicit "order cancelled" event that payments subscribes to, or move the rule into the payments boundary. The article does not choose one. It suggests keeping it while the components deploy together, making it explicit where the business is about to change, and moving it if the rule is a payments policy. Cost: explicit events add a contract to maintain, and moving the rule changes where its behaviour lives.
- **Where the boundary between payments and accounting, and between inventory and shipping, sits:** the OFBiz grouping puts payments and accounting in one component and inventory and shipping inside product. The agent's grouping differs in both places. The article leaves the choice to the workshop. Cost: the workshop takes time, and the boundaries may need revisiting once the team knows more.
- **Who owns the order payment preference and similar shared entities:** the order component and the accounting component both create them. The article describes an option in which one side owns the entity and the other requests changes through a contract. It says that deciding requires business context. Cost: ownership needs an explicit contract and clear responsibility, which must be agreed before extraction.
- **How to validate the replacement:** the article lists five approaches, from code reading to specification-first testing. It recommends planning the high-level approach and corner-case discovery early, and does not pick one method. Trade-off: code reading is slow and needs scarce specialists, while agentic analysis is faster but can miss business intent and must be verified.
- **Which capability to extract first:** the article favours fulfillment decisioning, a read-mostly capability on the order-to-payment path, over the most complex hotspot. Cost: the inventory writes that follow stay in the legacy system for now, so data ownership is moved later as a separate step.
- **Migrate as-is or redesign during the move:** the article says to move as-is and fix only anti-patterns that would harm the new service. Cost: the team keeps some known design weaknesses for a while, in exchange for easier diagnosis of migration bugs.
- **Where agents help and where people decide:** agents map, scan and draft; people validate, set boundaries, decide ownership and choose the starting point. Cost: the team spends human time on verification, which the article presents as the price of trusting the maps.

### Foundations it rests on
- [Business Architecture](/foundations/business-architecture.md) — the article treats the business case, workflow and stakeholder questions as the starting point, though it never uses the term itself.
- [Business capability](/foundations/business-capability.md) — the article stretches this: its candidate capabilities are groupings inferred from service files, which are code-derived, while it insists that domain experts must confirm the boundaries.
- [Application Architecture](/foundations/application-architecture.md) — the components, services and ECA rules that form the structure of OFBiz as an application.
- [Data Architecture](/foundations/data-architecture.md) — shared entities, their creators and readers, and the question of who owns them.
- [Solution Architecture](/foundations/solution-architecture.md) — the first extraction and the phase scoped to one workflow, which the article treats as a single project-sized step.

## 🏛️ For Kenji
This is an interpretation, not the authors'. The article's method fits an architect's work on legacy estates, especially where a Staff-level role means deciding ownership across teams. Its distinction between a hypothesis from an agent and a decision by a person also maps to the governance questions in AI programs, and to the MBA disciplines of decision-making and risk. The question it raises for you: when two components both write the same business record, what evidence would convince your organization to name one owner, and who should have the authority to decide?

## 📚 Reading plan
### From the article
- [Mythical Man-Month](https://en.wikipedia.org/wiki/The_Mythical_Man-Month) — the origin of the claim that systems reach an end of life through entropy.
- [Strangler Fig Application](https://martinfowler.com/bliki/StranglerFigApplication.html) — the incremental migration pattern the article builds on.
- [On the criteria to be used in decomposing systems into modules](https://blog.acolyer.org/2016/09/05/on-the-criteria-to-be-used-in-decomposing-systems-into-modules/) — Parnas's information hiding principle behind the boundary discussion.
- [Micro-frontends](https://martinfowler.com/articles/micro-frontends.html) — how business-based boundaries outlast layout-based ones.
- [Event Storming](https://www.eventstorming.com/) — the workshop method for agreeing on boundaries with domain experts.
- [Balancing coupling in software design](https://www.infoq.com/podcasts/balancing-coupling-software-design) — Khononov's coupling and volatility ideas.
- [Integration database](https://www.martinfowler.com/bliki/IntegrationDatabase.html) — the shared-database style that makes data ownership hard.
- [Architecture Inception Canvas](https://canvas.arc42.org/architecture-inception-canvas) — the template for capturing business context and scope.
- [Gherkin/Cucumber docs](https://cucumber.io/docs) — the format for specification-first test scenarios.
- [Apache OFBiz framework](https://github.com/apache/ofbiz-framework) — the open-source system the case study analyzes.
### To go further
- Contract-based integration between modules, compared with shared tables — the practical alternative to the integration database the article describes.
- Single-owner data models in migrations — how to decide which component owns a shared entity and how others request changes.
- Anti-corruption layers during strangler migrations — how a new service can protect itself from legacy data shapes.

## 🔗 Concepts
- [Integration database](/concepts/architecture/integration-database.md)
- [AI agent](/concepts/ai-ml/ai-agent.md)
- [Software architecture](/concepts/architecture/software-architecture.md)
- [Coupling and cohesion](/concepts/architecture/coupling-cohesion.md)
- [Event-driven architecture](/concepts/architecture/event-driven-architecture.md)
- [Shadow testing](/concepts/software-engineering/shadow-testing.md)
- [Differential testing](/concepts/software-engineering/differential-testing.md)
- [Strangler fig migration](/concepts/architecture/strangler-fig.md)
- [Data governance and data quality](/concepts/data/data-governance-quality.md)
- [Microservices](/concepts/architecture/microservices.md)
- [Agent harness](/concepts/ai-ml/agent-harness.md)
- [Data model (relational, document, graph)](/concepts/data/data-model.md)
