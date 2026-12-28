---
type: Article Summary
title: Why making AI more resilient does not necessarily make the organisation more resilient
description: AI resilience concerns whether the organisation can keep delivering outcomes when it cannot trust its AI, not
  just whether the AI keeps working.
resource: https://www.architectureandgovernance.com/artificial-intelligence/why-making-ai-more-resilient-does-not-necessarily-make-the-organisation-more-resilient
tags:
- architecture
- enterprise-architecture
- ai-agent
- human-in-the-loop
- silent-failure
- correlated-failure
- availability-reliability
- architecture-options
- observability
- least-privilege
- software-architecture
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-15T06:47:00-03:00'
sources:
- resource: https://www.architectureandgovernance.com/artificial-intelligence/why-making-ai-more-resilient-does-not-necessarily-make-the-organisation-more-resilient
  title: Why making AI more resilient does not necessarily make the organisation more resilient
  author: Christian Siegers
status: stable
source_url: https://www.architectureandgovernance.com/artificial-intelligence/why-making-ai-more-resilient-does-not-necessarily-make-the-organisation-more-resilient
source: Architecture & Governance Magazine
source_type: blog
published: '2026-12-14'
domain: architecture
subdomain: enterprise-architecture
concepts:
- concentration-risk
- ai-resilience
- ai-agent
- human-in-the-loop
- silent-failure
- correlated-failure
- availability-reliability
- architecture-options
- observability
- least-privilege
- software-architecture
- vendor-lock-in
selected_by: architecture
content: open
complete: 'yes'
foundation_candidates:
- business continuity
- concentration risk
- resilience
notion_url: https://app.notion.com/p/437baf74172d81029565d8542391bf99
---

# Why making AI more resilient does not necessarily make the organisation more resilient

## 🎯 Core thesis
Making AI more resilient does not by itself make the organisation resilient, so the organisation must be able to keep delivering a business outcome when it cannot rely on its AI.

## 🧭 Why the author wrote it
Most organisations focus on making AI systems robust against model outages, poor context, unreliable output and agents that take action. The author thinks this system boundary is too narrow, because AI changes what the organisation can do when the AI is absent. If the thesis is right, resilience work must cover the business capability that depends on AI, including its people, fallback paths and decisions, not only the AI system.

## Introduction: two kinds of resilience
The author notes that AI is moving out of experimentation and into existing applications, data platforms and business processes, and that agents are starting to take more active roles. As that happens, resilience becomes a more serious consideration. Most attention goes to the AI itself: what happens when a model is unavailable, how its behaviour is monitored, how poor context or unreliable output is handled, and which controls apply when an agent can act. The author treats these as important questions, and sees organisations starting to address them. Yet he is not convinced the system boundary is drawn wide enough.

### Resilient AI and AI resilience
The author separates two perspectives. **Resilient AI** is concerned with the resilience of AI-enabled systems: whether they keep working safely when a model, data source, context, tool or other dependency behaves differently from what was expected. **AI resilience** is concerned with the resilience of the organisation that increasingly depends on those systems: whether it can keep operating when it cannot rely on them. The author says the distinction may look subtle but has significant architectural consequences. The two perspectives are not in competition; the point is that each one answers a different question about a different boundary.

## When healthy technology produces the wrong outcome
Traditional resilience engineering starts from the assumption that technology will fail. A service becomes unavailable, a network connection drops, capacity runs out, or a dependency stops responding. These events are undesirable but recognisable, and decades of architectural patterns exist to detect them, contain their impact and recover from them. AI complicates this model because failure does not necessarily look like failure. In conversations about AI and data observability, teams can show that the model is available, the AI service is healthy and the application is running. It can still be much harder to establish whether the information reaching the model is complete, current and appropriate for the decision being made.

The author gives an example. A failed data pipeline may leave outdated information in a data product. Retrieval keeps working, the model receives context and produces a plausible answer. From the view of each component, very little seems wrong, but from the view of the business the system may already have failed. The author adds that AI is not introduced into a clean landscape. It is added to large application and data estates built over many years, where cloud platforms run alongside older technology, SaaS services, integration layers, data platforms, and systems with very different ownership and operating models. AI inherits those dependencies together with their limitations and failure modes. So the resilience question extends beyond the availability of infrastructure, models and AI services to whether the resulting information, recommendations and actions can still be trusted. Resilient AI addresses this by making AI-enabled systems robust when their inputs or dependencies behave unexpectedly. The author says the organisational consequences extend further.

### Silent failure at system level
A silent failure produces no error. Here the system returns output that looks normal but is incomplete or stale, so monitoring built on errors and uptime does not raise an alarm. The author's pipeline example is of this kind: every service reports healthy while the business outcome is already wrong. The practical consequence is that a system can be green on every dashboard and still be failing the business.

> ❌ **Anti-pattern — Healthy-component reassurance:** Showing that the model, the AI service and the application are all running, then concluding the AI-enabled system works. **Why people do it:** these are the familiar health signals, and the author's examples start from them. **Consequence:** the business can be failing while every component reports healthy. **Fix:** also check whether the information reaching the model is complete, current and appropriate for the decision it supports.

### Component health versus business outcome
The author's test is whether the system delivers an acceptable business outcome, not whether each part works. Components can all behave as designed, while the chain between them, the data it carries or the decision it supports produces an unacceptable result. Architecture therefore needs to define what an acceptable outcome is for each AI-supported process, and then observe and test against that outcome.

## The dependency we are creating
The author argues that the more interesting change happens when AI works well. An AI capability first assists employees by gathering information, producing analysis and recommending an action, while people interpret the result and decide. As the AI improves, people trust more of its recommendations, some steps are automated, fewer cases need detailed review, and employees spend less time doing the process themselves. This is what many organisations are looking for. Over time, however, it changes the dependency structure of the organisation. A capability that once existed across people, processes and technology begins to shift, as parts of its interpretation, knowledge and judgement become embedded in models, prompts, knowledge sources and automated workflows.

The author notes that architects already think well about an application depending on a database, an identity platform or a cloud service. It is much less common to ask what happens when a business capability depends on an AI system for part of the reasoning behind it. That is where the distinction matters. Resilient AI asks whether the AI-enabled system can keep operating safely when something goes wrong. AI resilience asks whether the organisation can keep operating when it cannot rely on that system. The difference lies in the system boundary and in what is considered necessary to preserve.

### Capability dependency on AI reasoning
A business capability brings together people, processes, information and technology to produce an outcome. When AI takes over part of the interpretation or decision-making, the capability's dependency moves from the technology supporting it to the reasoning inside it. This is subtler than a technical dependency, because the organisation can lose the ability to interpret information even while every system is running. The author asks architects to treat this shift as a structural change, not as a feature added to a process.

### System boundary: resilient AI versus AI resilience
Drawing the boundary around the AI-enabled system leads to resilient AI questions. Drawing it around the business capability leads to AI resilience questions, such as whether the capability can keep delivering the outcome without the AI. The author's point is that the first boundary is necessary but not sufficient. Choosing the boundary explicitly decides which risks get designed for and which are never looked at.

## The human fallback problem
The author sees this distinction most clearly where human intervention is discussed. Organisations often treat a human in the loop as an architectural control: if the AI cannot determine what to do, or the consequences are significant enough, the decision returns to a person. The author questions whether that assumption holds over time. If AI performs the work every day and a human handles only occasional exceptions, the human capability cannot be assumed to stay the same. People gain experience by doing the work, and if they stop, their knowledge of the process changes too. An experienced employee may at first be able to challenge an AI recommendation because they understand how the conclusion should have been reached. A few years later the same role may be mainly supervision. That person may know how to work with the AI but no longer routinely does the work it has taken over. The author states the rule plainly: a human in the loop is not necessarily a human capable of taking over.

This matters for fallback design. A process diagram may show a path back to manual operation, but that path exists only if the organisation keeps the information, skills, authority and capacity to use it. The author does not argue for preserving every manual activity indefinitely. He argues for being deliberate about which capabilities can be lost and which must remain available when AI can no longer perform its role. For critical processes, he says, being able to continue operating becomes part of the architecture of the business capability itself.

### Human in the loop as a control
Human-in-the-loop is often described as a safeguard, and it is one, but only while the human can actually do the work. The author's concern is that oversight can slowly change from performing the process to supervising a system that performs it. The control then depends on a skill that the organisation has stopped exercising. Reviewing this control over time, not only at design, is the author's implied recommendation.

### The fallback path
A fallback is an alternative route to the outcome when the primary route, here the AI, cannot be used.
> 🔎 Added context: "Fallback" here means the manual or alternative process that runs when the AI cannot perform its role. The article's point is that this process must be executable in practice, not just drawn.

> ❌ **Anti-pattern — Fallback on paper:** A process diagram shows a path back to manual operation, and the design treats the human in the loop as the fallback. **Why people do it:** the path is drawn and a review step exists, so the design looks complete. **Consequence:** when the AI is unavailable or untrustworthy, nobody holds the information, skills, authority or capacity to run the path. **Fix:** verify that the fallback can be executed with the people and information that will exist when it is needed, and decide which capabilities must stay available.

## When AI starts to act
The author says agentic AI makes this more urgent. Once AI can act, a wrong outcome no longer needs a human to turn it into business impact. An agent can receive incomplete context, produce a coherent course of action, select an authorised tool and execute an action that is wrong for the business. That action may update another system or trigger another automated process, and no technical failure is needed anywhere in the chain. Every component may operate as designed while the overall outcome remains unacceptable. This is why architecture and governance increasingly come together around agentic AI. Giving an AI system access to tools is not only adding functionality. It delegates a degree of authority within a business process, and that authority must be connected to the purpose for which it was granted.

The author divides the work. Architecture establishes what an agent can observe, which actions it can perform and under which conditions. Governance establishes who is accountable for the delegated authority, what counts as an acceptable outcome and when human intervention is required. Observability provides enough evidence to reconstruct what happened, including the context, decisions and actions involved. An agent can operate entirely within its technical permissions and still act outside the intended business purpose, so access control alone cannot resolve that distinction. Approval mechanisms, constrained permissions and mechanisms to stop unreliable agents are necessary, because they contain unwanted behaviour and limit its consequences.

### Delegated authority
Giving an agent a tool is delegating authority, not just adding a feature. The author asks that the authority be bounded by purpose, observation rights, permitted actions and conditions. Without those bounds, the agent's authority can drift away from what the business meant to grant. Architects are therefore designing a grant of authority as well as a technical integration.

### Access control is not enough
Permissions answer whether an agent may do something, not whether doing it serves the business purpose. An agent can stay inside every technical permission and still produce an unacceptable result. The author's answer is to add purpose, accountability and evidence on top of access control.

> ❌ **Anti-pattern — Permissions as purpose:** Assuming an agent that stays within its technical permissions is acting correctly. **Why people do it:** permissions are the control most architects already have in hand. **Consequence:** the agent can act outside the intended business purpose and nothing in the design flags it. **Fix:** tie authority to purpose, define acceptable outcomes and when humans must intervene, and keep enough evidence to reconstruct decisions and actions.

### Kill switch versus continuity
A kill switch can stop the agent. The author is clear that it does not keep the business running. Once an agent is part of how a capability operates, disabling it becomes a continuity event. The surrounding process must still be able to continue, possibly with reduced functionality, slower decisions or additional human intervention. The author asks for the resilience of the business capability to be considered alongside the controls applied to the agent.

> ❌ **Anti-pattern — Stop equals safe:** Treating the ability to disable an agent as the answer to a failure. **Why people do it:** stopping the agent is the most direct containment control. **Consequence:** the business process it supports stops as well. **Fix:** design a degraded-mode process for the capability, with a defined level of reduced service, slower decisions or extra human effort.

## When resilience creates concentration risk
The author observes that as AI becomes more reliable, organisations become more comfortable depending on it. This is a rational response: reliable systems create trust, trust leads to wider adoption, and wider adoption creates chances to simplify processes and automate work that once needed human intervention. Each individual decision makes sense. A business team automates an activity because AI performs it more consistently. A platform team standardises AI services because common services reduce technical complexity. An operations team relies on AI-supported analysis because it considerably shortens the time needed to understand an incident. The architectural consequences appear only when the combined effect is considered. The organisation can gradually concentrate its operational knowledge, interpretation and decision support in a small number of AI platforms and capabilities, while alternative ways of doing the work become less relevant and eventually disappear.

Consolidation can amplify this. Several AI solutions may each have their own recovery mechanisms and operational controls, yet ultimately depend on the same model provider, knowledge layer, AI platform or identity service. Each solution may look resilient in isolation, while the shared dependencies create concentration risk at enterprise level. The author notes that this concern appears under different labels, such as [vendor lock-in](/concepts/architecture/vendor-lock-in.md), sovereignty, business continuity or platform strategy. The terms differ, but the architectural question underneath is the same: how much control does the organisation keep over a capability it increasingly depends on?

### Concentration risk
Concentration risk is the exposure created when many capabilities share one dependency. Its danger is that it is invisible when each solution is reviewed separately. The author's remedy is enterprise-level visibility of shared dependencies, so that architects can see where many processes would fail together.

> ❌ **Anti-pattern — Resilient in isolation:** Each AI solution has its own recovery mechanisms and controls, while all of them depend on the same model provider, knowledge layer, AI platform or identity service. **Why people do it:** each team optimises its own solution, and the individual decisions can all make sense. **Consequence:** a shared failure, or a loss of control over that shared dependency, affects the whole enterprise at once. **Fix:** map shared dependencies across solutions and assess them at enterprise level.

### Replaceability
The author is precise about replaceability. It is not simply the technical ability to connect to another model or provider. Different models may produce different results, interpret instructions differently, or require changes to the surrounding application and data architecture. What matters is whether the organisation can preserve an acceptable business outcome when a dependency changes. The author does not require every AI component to be interchangeable, and he does not reject long-term platform commitments. Some dependencies are reasonable and economically justified. Others may create risks that are hard to reverse once processes have been adapted around them. Architecture has to make those trade-offs visible before technical choices harden into organisational constraints.

## Resilience beyond the AI system
The author states that this brings AI resilience into the domain of enterprise architecture. The business capability is the useful unit of analysis, because it brings together the people, processes, information and technology needed to produce an outcome. As AI takes over parts of that capability, its resilience depends not only on whether the AI system can recover, but on whether the capability can keep delivering an acceptable outcome when AI cannot be trusted or used. That changes the questions to ask.

> 📋 **Checklist — Questions to ask**
> - [ ] Where has AI become part of the critical path?
> - [ ] Which business capabilities depend on a particular model, provider or knowledge service?
> - [ ] Which fallback paths exist only on paper?
> - [ ] Where do we assume people can take over?
> - [ ] What happens when the AI remains technically available but its output can temporarily no longer be trusted?

The author singles out the last scenario. A complete outage is relatively easy to recognise: the service is unavailable and recovery procedures can start. Loss of trust is harder to manage. The infrastructure is running, the model is responding and integrations are healthy, yet the organisation can no longer rely on the AI outcome. The cause could be compromised underlying information, a change in model behaviour, or a security issue that means generated actions must be reviewed. Whatever the cause, the organisation has to continue without trusting a capability that is still technically available. This scenario exposes the difference between an architecture that contains a fallback and an organisation that can actually fall back.

The author also says decisions about models, platforms, automation and human oversight cannot be made independently of business continuity once AI is part of a critical capability. Architects need to establish which dependencies are acceptable, which capabilities must remain recoverable and where alternative execution paths are genuinely required. These decisions should be made during design, while the organisation still has meaningful choices, not after processes have become dependent on one implementation.

The author then proposes that the assumptions behind those decisions be tested.

> 📋 **Checklist — Resilience tests**
> - [ ] Remove the AI capability from an important process.
> - [ ] Disable the primary model.
> - [ ] Prevent an agent from using a critical tool.
> - [ ] Assume that AI-generated recommendations cannot be trusted for several hours.

After each test, the author asks the following, and stresses that the question covers the business as well as the technology:

> 📋 **Checklist — Follow-up questions**
> - [ ] Can people continue the process?
> - [ ] Do they still have access to the information they need?
> - [ ] Can another model or provider genuinely be substituted while preserving an acceptable business outcome?
> - [ ] Can previous actions be reconstructed and, where necessary, reversed?

The author expects two kinds of result. The tests may show that the organisation can continue, at reduced capacity or with additional controls. They may also reveal dependencies that were never considered when the AI solution was designed. Either result is valuable architectural evidence. The purpose is not to prove that every capability can run indefinitely without AI. It is to establish whether the organisation understands the consequences of losing a capability and has made deliberate decisions about how much disruption it can tolerate. The author calls these resilience tests for the organisation, not only for its AI technology.

### Business capability as unit of analysis
The capability is the right level for AI resilience because it is where people, process, information and technology meet. AI resilience is judged by whether the capability still produces an acceptable outcome when AI is unavailable or untrusted. This moves the question from the component to the outcome.

### Loss of trust versus outage
An outage starts a recovery procedure. A loss of trust gives no such signal, because every health indicator stays green. The author's point is that organisations need a continuity response for the second case as well as the first, and that it is harder to design.

### Resilience testing of the organisation
The author's tests are deliberately destructive: remove the capability, disable the model, block the tool, distrust the output. Their purpose is to find dependencies and fallback gaps before a real incident does. The results are evidence for architectural decisions, whatever they show.

## A broader view of resilience
The author insists that the organisation should keep investing in resilient AI. Models, agents and AI platforms need to be engineered to handle failure, uncertainty and unexpected behaviour, with better observability, stronger boundaries around autonomous action, and architectures that do not assume every dependency will behave as expected. But resilient AI does not automatically create a resilient organisation. As AI becomes embedded in business processes, it changes where knowledge resides, how decisions are made, which capabilities people keep, and how dependent the organisation is on particular systems and providers. The author argues that those changes must be understood and governed as architectural decisions.

The aim is not to remove dependence on AI, which the author considers neither realistic nor desirable. The aim is to understand where the dependence is acceptable, where it creates unacceptable risk, and which options the organisation needs to keep. The section ends with the author's central line: AI resilience is not just about whether the AI keeps working. It is about whether the organisation does when it does not.

### Governing dependency as an architectural decision
Dependency on AI should be recorded, reviewed and approved as a structural choice, not left to emerge through individual automation projects. The author's concern is that many small decisions add up to a large, hard-to-reverse dependency. Governance is the mechanism that makes the sum visible.

### Options the organisation must keep
Some options are worth preserving even when AI works well: a person who can still do the work, a process that can run without the AI, and an alternative provider or platform for the capabilities that matter most. The author does not specify which options to keep. He asks the organisation to decide which ones it cannot afford to lose.

## 🧠 Mental models
### Two perspectives on resilience
**The model:** Resilient AI protects the AI-enabled system. AI resilience protects the organisation's ability to deliver an outcome when it cannot rely on that system. The boundary you draw decides which one you are designing for.
**How to apply it:** For each AI-supported capability, ask separately whether the system recovers, and whether the business can continue without it.

### A human in the loop is not necessarily a human able to take over
**The model:** Human oversight is a fallback only if the person still has the knowledge, skills, authority and capacity to do the work.
**How to apply it:** Check when the people in the review role last performed the underlying work, and whether they could run the process without the AI.

### A kill switch stops the agent, not the business
**The model:** Disabling an agent is a containment action and, for any process that depends on it, a continuity event.
**How to apply it:** Pair every stop mechanism with a defined degraded-mode process, with reduced functionality, slower decisions or extra human intervention.

### Healthy components do not guarantee a good outcome
**The model:** A system can have every component healthy and still produce an unacceptable outcome, because the failure sits in the chain between components, in the data they carry, or in the authority they exercise.
**How to apply it:** Define the acceptable business outcome first, then monitor and test against that outcome as well as against component health.

## 🔑 Key takeaways
- The author separates resilient AI, the robustness of AI-enabled systems, from AI resilience, the ability of the organisation to operate when it cannot rely on its AI.
- A failed data pipeline can leave a data product outdated while retrieval and the model keep working, so the business system fails without any component reporting an error.
- A human in the loop is only a real fallback if the organisation keeps the information, skills, authority and capacity to take over, and those erode when people stop doing the work.
- Once an agent can act, a wrong outcome can become business impact with no technical failure anywhere in the chain, so delegated authority must be tied to purpose.
- A kill switch contains an agent but does not keep the business running; the surrounding process needs its own continuity path.
- Shared dependencies such as a model provider, knowledge layer, AI platform or identity service create concentration risk even when each solution is resilient on its own.
- Loss of trust in technically available AI output is harder to manage than an outage, because nothing in the infrastructure signals the problem.

## 🏗️ Architecture lens
| Aspect | In this article |
|---|---|
| TOGAF domains | Business and Data are the most explicit: capabilities, processes, people and decisions, and the completeness and currency of information. Application and Technology appear as the estates AI inherits: application and data estates, SaaS, integration layers, cloud platforms, identity services and model providers. |
| Scope | Segment or capability. The unit of analysis is the business capability, with an enterprise-level concern about dependencies shared across solutions. |
| Stakeholders and concerns | Capability owners (continuity and an acceptable outcome); operations and platform teams (recovery, common AI services, incident analysis); governance and accountable owners (delegated authority, acceptable outcomes, intervention rules); staff who run fallback work (skills and capacity); enterprise architects (dependency structure and retained options). |
| Frameworks and notations | none named |

### Decisions and trade-offs
- **Human review as control versus retained fallback capability (implied):** The article questions treating a human in the loop as an architectural control. The author recommends being deliberate about which capabilities can be lost, rather than keeping all manual work. The cost is that keeping skills and capacity for work AI already does takes effort, while losing them removes the ability to take over.
- **Agent authority and stop mechanisms versus continuity (implied):** Approval mechanisms, constrained permissions and stop mechanisms limit unwanted behaviour. The cost, which the author accepts as a possibility, is that the surrounding process may have to run with reduced functionality, slower decisions or extra human intervention when an agent is disabled.
- **Standardising and consolidating AI services versus concentration risk:** Common services reduce technical complexity, but shared dependencies concentrate risk. The article says some dependencies are reasonable and economically justified, while others become hard to reverse. The author recommends making these trade-offs visible before technical choices become organisational constraints. The article does not recommend a specific provider strategy.
- **Continuity testing during design (implied):** The author proposes removing the AI capability, disabling the model, blocking a critical tool and distrusting output for several hours, then examining the business as well as the technology. The cost is the effort and disruption of the tests, which the author accepts because the results may reveal dependencies nobody considered.

### Foundations it rests on
- [Business capability](/foundations/business-capability.md) — The article uses the capability as its unit of analysis and includes people, processes, information and technology, which stretches the working definition that treats a capability as independent of who does it or how.
- [Enterprise Architecture](/foundations/enterprise-architecture.md) — The author explicitly brings AI resilience into the domain of enterprise architecture, applying the enterprise-scope idea to organisational dependency and concentration risk.
- [Architecture](/foundations/architecture.md) — The article treats AI dependency changes as architectural decisions to be governed, using the term in the sense of design principles and how a system evolves, without defining it.
- [Architecture domain](/foundations/architecture-domain.md) — The article spans the business capability and the data, application and technology estates beneath it, which fits the four-domain split.

## 🏛️ For Kenji
This is your interpretation, not the author's. In an architect's work, the article applies to any capability where an AI component now shapes decisions: it asks for an explicit definition of the acceptable outcome, a fallback tested in practice, and a record of shared model, platform and identity dependencies. For the MBA it connects to business continuity and strategic risk, and for your AI governance background it links agent authority directly to accountability and evidence. The question it raises: in a capability you know well, which fallback would fail first if the people who did the manual work had moved on to supervising the AI?

## 📚 Reading plan
### From the article
No links are cited in the article text. Read the article in full for the critical-path questions and the resilience tests in its final sections.
### To go further
- Resilience engineering and silent failure — why: background for the argument that failure does not always look like failure.
- Architecture as options — why: explains the idea that architectural decisions should be made while choices remain open.
- Concentration risk and vendor lock-in in cloud and AI platforms — why: explores the shared-dependency argument in more depth.
- Business continuity planning and testing — why: gives method for the continuity tests the author proposes.

## 🔗 Concepts
- [AI agent](/concepts/ai-ml/ai-agent.md)
- [Human-in-the-loop](/concepts/ai-ml/human-in-the-loop.md)
- [Silent failure](/concepts/backend-systems/silent-failure.md)
- [Correlated failure](/concepts/backend-systems/correlated-failure.md)
- [Availability and reliability](/concepts/backend-systems/availability-reliability.md)
- [Architecture as options](/concepts/architecture/architecture-options.md)
- [Observability (logs, metrics, traces)](/concepts/cloud-infra/observability.md)
- [Least privilege and defense in depth](/concepts/security/least-privilege.md)
- [Software architecture](/concepts/architecture/software-architecture.md)
- [AI resilience](/concepts/architecture/ai-resilience.md)
- [Concentration risk](/concepts/security/concentration-risk.md)
- [Vendor lock-in](/concepts/architecture/vendor-lock-in.md)
