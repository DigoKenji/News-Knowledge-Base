---
type: Review
title: Certification checklist — 2026-11-30
description: 38 draft concepts not yet in an open checklist (17 from the daily runs of 24–29 Nov, 21 from core vocabulary batch 2), for Kenji to certify or fix.
status: open
generated:
  by: claude (Project_News Monday review)
  at: '2026-11-30T06:47:00-03:00'
---

# Certification checklist — 2026-11-30

Every concept that is still `status: draft` and not already in an open checklist ([2026-11-25 MBA library](/reviews/2026-11-25-mba-library.md), [2026-11-26 Architect Elevator](/reviews/2026-11-26-architect-elevator.md), [2026-11-26 DDIA](/reviews/2026-11-26-ddia.md)). No foundations here: all 10 draft foundations are already in the 2026-11-25 checklist. Nothing here has been certified by the run; only you certify.

**How to answer:** tick a box (`- [ ]` → `- [x]`) to certify, or write what to change after **Fix:**. You can also reply in the project chat by number, for example *"approve all except C06, C20; C06: narrow to video world models"*. An interactive session applies your answers (EN + pt-br).

## Part 1 — From the daily runs (24–29 Nov) (17)

- [ ] **C01 · [Adversarial review](/concepts/ai-ml/adversarial-review.md)** (ai-ml › ai-agents) — A separate agent or reviewer whose job is to try to disprove a proposed diagnosis or fix before it is accepted.
  - Introduced by: [How OpenAI’s Performance Factory keeps ChatGPT fast](/notes/backend-systems/2026-11-25-how-openais-performance-factory-keeps-chatgpt-fast.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C02 · [Logit](/concepts/ai-ml/logit.md)** (ai-ml › deep-learning) — The raw, unnormalised score a model assigns to each vocabulary token before softmax turns the scores into probabilities.
  - Introduced by: [Jev Clearly Explained](/notes/ai-ml/2026-11-25-jev-clearly-explained.md)
  - Used in 4 note(s)
  - Fix: 
- [ ] **C03 · [Performance regression](/concepts/software-engineering/performance-regression.md)** (software-engineering › testing) — A measurable slowdown or reliability drop from a baseline, usually after a change, that must be traced to its cause before it can be fixed.
  - Introduced by: [How OpenAI’s Performance Factory keeps ChatGPT fast](/notes/backend-systems/2026-11-25-how-openais-performance-factory-keeps-chatgpt-fast.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C04 · [Shadow testing](/concepts/software-engineering/shadow-testing.md)** (software-engineering › testing) — Running a new system on a copy of live production traffic while the old system still controls the real outcomes.
  - Introduced by: [DoorDash Dispatch: Building a Lightning-Fast Delivery System](/notes/backend-systems/2026-11-25-doordash-dispatch-building-a-lightning-fast-delivery-system.md)
  - Used in 3 note(s)
  - Fix: 
- [ ] **C05 · [Spec-driven development](/concepts/software-engineering/spec-driven-development.md)** (software-engineering › devex) — A practice in which a written specification drives how agents plan and build software.
  - Introduced by: [After waterfall, agile, and DevOps — Anthropic’s AI-Native SDLC playbook](/notes/software-engineering/2026-11-25-after-waterfall-agile-and-devops-anthropics-ai-native-sdlc-p.md)
  - Used in 5 note(s)
  - Fix: 
- [ ] **C06 · [World models](/concepts/ai-ml/world-models.md)** (ai-ml › deep-learning) — AI models that learn how environments and objects interact so they can predict what happens next, given an action.
  - Introduced by: [10 Upcoming AI Projects in 2027 That Could Change the Future of Technology](/notes/ai-ml/2026-11-27-10-upcoming-ai-projects-in-2027-that-could-change-the-future.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C07 · [Circuit breaker](/concepts/backend-systems/circuit-breaker.md)** (backend-systems › reliability) — A resiliency pattern that stops calls to an operation likely to fail instead of repeating them, so the failing dependency can recover and the caller is protected.
  - Introduced by: [EP234: Docker vs Kubernetes](/notes/cloud-infra/2026-11-27-ep234-docker-vs-kubernetes.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C08 · [Visibility timeout](/concepts/backend-systems/visibility-timeout.md)** (backend-systems › messaging-and-workflows) — How long a received queue message stays hidden from other consumers, so it can be processed once or redelivered if it is not acknowledged in time.
  - Introduced by: [AWS Lambda Doubles Its Timeout to 30 Minutes after Eight Years at 15](/notes/cloud-infra/2026-11-27-aws-lambda-doubles-its-timeout-to-30-minutes-after-eight-yea.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C09 · [Text watermarking](/concepts/security/text-watermarking.md)** (security › ai-security) — Embedding a secret-keyed statistical signal in model output by constraining which tokens may be chosen, so the text can later be detected as machine-generated.
  - Introduced by: [EP234: Docker vs Kubernetes](/notes/cloud-infra/2026-11-27-ep234-docker-vs-kubernetes.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C10 · [Hallucination](/concepts/ai-ml/hallucination.md)** (ai-ml › llm-engineering) — A model producing fluent, confident output that is factually wrong, because it generates plausible text rather than looking up facts.
  - Introduced by: [OKF + RAG: The Ultimate AI Agent Architecture](/notes/ai-ml/2026-11-28-okf-rag-the-ultimate-ai-agent-architecture.md); [Ontologies, Knowledge Graphs, and a Semantic Layer: The Architecture That Makes AI Stop Guessing](/notes/architecture/2026-11-28-ontologies-knowledge-graphs-and-a-semantic-layer-the-archite.md)
  - Used in 4 note(s)
  - Fix: 
- [ ] **C11 · [Human-in-the-loop](/concepts/ai-ml/human-in-the-loop.md)** (ai-ml › ml-governance) — A governance practice in which a designated person reviews or approves AI outputs before action is taken, keeping human responsibility for the decision.
  - Introduced by: [À procura da HRO, a organização muito confiável (em que pesem os paradoxos)](/notes/architecture/2026-11-28-a-procura-da-hro-a-organizacao-muito-confiavel-em-que-pesem.md)
  - Used in 3 note(s)
  - Fix: 
- [ ] **C12 · [Ontology](/concepts/data/ontology.md)** (data › data-science) — A formal model of the kinds of things in a domain, the legal relationships between them and the rules that make combinations valid.
  - Introduced by: [Ontologies, Knowledge Graphs, and a Semantic Layer: The Architecture That Makes AI Stop Guessing](/notes/architecture/2026-11-28-ontologies-knowledge-graphs-and-a-semantic-layer-the-archite.md)
  - Used in 7 note(s)
  - Fix: 
- [ ] **C13 · [Differential privacy](/concepts/security/differential-privacy.md)** (security › security-foundations) — A mathematical limit on how much a release's output can change when one individual's data is added or removed, usually achieved by adding random noise.
  - Introduced by: [Model Weights, Airlocks and Sandboxes: A Call for Technical Validation of Re-identification Tests under the EDPB Anonymisation Guidelines](/notes/security/2026-11-28-model-weights-airlocks-and-sandboxes-a-call-for-technical-va.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C14 · [Membership inference](/concepts/security/membership-inference.md)** (security › ai-security) — An attack that guesses whether a given record was in a model's training data from how the model behaves on it.
  - Introduced by: [Model Weights, Airlocks and Sandboxes: A Call for Technical Validation of Re-identification Tests under the EDPB Anonymisation Guidelines](/notes/security/2026-11-28-model-weights-airlocks-and-sandboxes-a-call-for-technical-va.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C15 · [Open-weight model](/concepts/ai-ml/open-weight-model.md)** (ai-ml › llm-engineering) — A model whose trained weights are publicly downloadable, so anyone can run or modify it, subject to its licence.
  - Introduced by: [The American DeepSeek Is Here, and It Just Beat Opus 5 on a Viral Test](/notes/ai-ml/2026-11-29-the-american-deepseek-is-here-and-it-just-beat-opus-5-on-a-v.md)
  - Used in 3 note(s)
  - Fix: 
- [ ] **C16 · [Turn detection](/concepts/ai-ml/turn-detection.md)** (ai-ml › ai-agents) — Working out from a live conversation when a speaker has finished, so a voice agent knows when to respond.
  - Introduced by: [20 Open-Source Projects for AI Agents In Production](/notes/ai-ml/2026-11-29-20-open-source-projects-for-ai-agents-in-production.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C17 · [Blast radius](/concepts/software-engineering/blast-radius.md)** (software-engineering › design) — The set of consumers, repositories or services that are affected when a component's interface changes, which shows how risky a change is and who must be involved.
  - Introduced by: [Netflix Builds Quasar to Measure the Blast Radius of Library API Changes](/notes/software-engineering/2026-11-29-netflix-builds-quasar-to-measure-the-blast-radius-of-library.md)
  - Used in 4 note(s)
  - Fix: 

## Part 2 — Core vocabulary batch 2 (24 Nov, not in any checklist yet) (21)

- [ ] **C18 · [API and API design](/concepts/architecture/api-design.md)** (architecture › software-architecture) — An API (application programming interface) is the contract through which software components or systems talk to each other; API design is choosing its resources, operations, data formats, errors and versioning so it is easy to use and safe to evolve.
  - Introduced by: [core vocabulary seed list](/reviews/2026-11-24-core-vocabulary.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C19 · [Architectural style](/concepts/architecture/architectural-style.md)** (architecture › software-architecture) — A named family of architectures that share the same kinds of components, connectors and constraints - such as layered, monolith, microservices, event-driven or client-server - each with known strengths and weaknesses.
  - Introduced by: [core vocabulary seed list](/reviews/2026-11-24-core-vocabulary.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C20 · [Coupling and cohesion](/concepts/architecture/coupling-cohesion.md)** (architecture › software-architecture) — Two measures of modular design - coupling is how much one module depends on others (aim low), cohesion is how strongly the elements inside one module belong together (aim high).
  - Introduced by: [core vocabulary seed list](/reviews/2026-11-24-core-vocabulary.md)
  - Used in 0 note(s)
  - Fix: 
- [ ] **C21 · [Domain-driven design (DDD)](/concepts/architecture/domain-driven-design.md)** (architecture › software-architecture) — An approach to software design that models the code closely on the business domain, using a shared language with domain experts and dividing large systems into bounded contexts with explicit boundaries.
  - Introduced by: [core vocabulary seed list](/reviews/2026-11-24-core-vocabulary.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C22 · [Microservices](/concepts/architecture/microservices.md)** (architecture › software-architecture) — An architectural style that builds an application as a suite of small, independently deployable services, each owning its data and a business capability, communicating over the network.
  - Introduced by: [core vocabulary seed list](/reviews/2026-11-24-core-vocabulary.md)
  - Used in 4 note(s)
  - Fix: 
- [ ] **C23 · [Caching](/concepts/backend-systems/caching.md)** (backend-systems › performance) — Keeping a copy of data in a faster or closer store so repeated reads avoid the slow original source - trading memory and the risk of serving stale data for lower latency and less load.
  - Introduced by: [core vocabulary seed list](/reviews/2026-11-24-core-vocabulary.md)
  - Used in 13 note(s)
  - Fix: 
- [ ] **C24 · [Load balancing and backpressure](/concepts/backend-systems/load-balancing-backpressure.md)** (backend-systems › reliability) — Load balancing spreads incoming requests across many servers; backpressure lets an overloaded component signal upstream to slow down, so excess load is rejected or delayed early instead of causing collapse.
  - Introduced by: [core vocabulary seed list](/reviews/2026-11-24-core-vocabulary.md)
  - Used in 0 note(s)
  - Fix: 
- [ ] **C25 · [Deployment models (public, private, hybrid)](/concepts/cloud-infra/cloud-deployment-models.md)** (cloud-infra › cloud-platforms) — Who the cloud infrastructure is provisioned for and where it runs - public (open to anyone, run by a provider), private (one organisation), community (a group with shared concerns) or hybrid (two or more combined) - plus the common multi-cloud practice.
  - Introduced by: [core vocabulary seed list](/reviews/2026-11-24-core-vocabulary.md)
  - Used in 0 note(s)
  - Fix: 
- [ ] **C26 · [Container orchestration (Kubernetes)](/concepts/cloud-infra/container-orchestration.md)** (cloud-infra › containers) — Automating the deployment, scaling, networking and healing of containers across a cluster of machines; Kubernetes is the dominant open-source orchestrator, where you declare the desired state and controllers keep reality matching it.
  - Introduced by: [core vocabulary seed list](/reviews/2026-11-24-core-vocabulary.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C27 · [FinOps and cloud cost](/concepts/cloud-infra/finops.md)** (cloud-infra › cloud-platforms) — An operational framework and cultural practice that brings engineering, finance and business together to manage variable cloud spending - making costs visible, allocating them to teams and optimising them for business value.
  - Introduced by: [core vocabulary seed list](/reviews/2026-11-24-core-vocabulary.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C28 · [Observability (logs, metrics, traces)](/concepts/cloud-infra/observability.md)** (cloud-infra › observability) — The ability to understand what is happening inside a running system from the signals it emits - mainly logs (events), metrics (numbers over time) and distributed traces (the path of one request across services) - so unknown problems can be investigated, not just known ones alerted on.
  - Introduced by: [core vocabulary seed list](/reviews/2026-11-24-core-vocabulary.md)
  - Used in 16 note(s)
  - Fix: 
- [ ] **C29 · [Serverless](/concepts/cloud-infra/serverless.md)** (cloud-infra › cloud-platforms) — A cloud model where developers deploy code or use services without provisioning or managing servers; the provider runs, scales (including to zero) and bills them per request or execution time. Functions as a service (FaaS) is the best-known form.
  - Introduced by: [core vocabulary seed list](/reviews/2026-11-24-core-vocabulary.md)
  - Used in 7 note(s)
  - Fix: 
- [ ] **C30 · [Data governance and data quality](/concepts/data/data-governance-quality.md)** (data › data-governance) — Data governance is the exercise of authority and control over how data is managed - ownership, policies, standards and accountability; data quality is how fit the data is for its intended use, measured by dimensions such as accuracy, completeness, consistency and timeliness.
  - Introduced by: [core vocabulary seed list](/reviews/2026-11-24-core-vocabulary.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C31 · [Metadata and data catalog](/concepts/data/metadata-catalog.md)** (data › data-governance) — Metadata is data about data - what a dataset contains, where it came from, who owns it and how it may be used; a data catalog is the searchable inventory of an organisation's datasets built from that metadata, often with lineage.
  - Introduced by: [core vocabulary seed list](/reviews/2026-11-24-core-vocabulary.md)
  - Used in 0 note(s)
  - Fix: 
- [ ] **C32 · [Agile and Scrum](/concepts/software-engineering/agile-scrum.md)** (software-engineering › process) — Agile is a set of values and principles for developing software in short iterations with close customer collaboration and openness to change; Scrum is the most used agile framework, organising work into fixed-length sprints with defined roles and events.
  - Introduced by: [core vocabulary seed list](/reviews/2026-11-24-core-vocabulary.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C33 · [Continuous integration and continuous delivery (CI/CD)](/concepts/software-engineering/ci-cd.md)** (software-engineering › delivery) — Continuous integration merges every developer's changes into the main branch frequently and verifies each one with an automated build and tests; continuous delivery keeps the software always releasable, with an automated pipeline to production.
  - Introduced by: [core vocabulary seed list](/reviews/2026-11-24-core-vocabulary.md)
  - Used in 4 note(s)
  - Fix: 
- [ ] **C34 · [Design pattern](/concepts/software-engineering/design-pattern.md)** (software-engineering › design) — A named, reusable solution to a problem that recurs in a given context, described with its trade-offs - from code-level object-oriented patterns to architecture and integration patterns.
  - Introduced by: [core vocabulary seed list](/reviews/2026-11-24-core-vocabulary.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C35 · [Software development life cycle (SDLC)](/concepts/software-engineering/sdlc.md)** (software-engineering › process) — The sequence of activities that takes software from idea to retirement - requirements, design, implementation, testing, deployment, operation and maintenance - and the process model (waterfall, iterative, agile) that organises them.
  - Introduced by: [core vocabulary seed list](/reviews/2026-11-24-core-vocabulary.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C36 · [Software engineering](/concepts/software-engineering/software-engineering.md)** (software-engineering › process) — The systematic, disciplined and measurable approach to developing, operating and maintaining software - applying engineering principles so software is built reliably, on time and at scale, by teams.
  - Introduced by: [core vocabulary seed list](/reviews/2026-11-24-core-vocabulary.md)
  - Used in 4 note(s)
  - Fix: 
- [ ] **C37 · [Requirements and quality attributes](/concepts/software-engineering/software-requirements.md)** (software-engineering › process) — Statements of what a system must do (functional requirements) and how well it must do it (non-functional requirements or quality attributes such as performance, security, availability and maintainability).
  - Introduced by: [core vocabulary seed list](/reviews/2026-11-24-core-vocabulary.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C38 · [Software testing](/concepts/software-engineering/software-testing.md)** (software-engineering › testing) — Executing software under controlled conditions to find defects and gain confidence it meets its requirements - at several levels (unit, integration, system/end-to-end) and with automated tests run on every change.
  - Introduced by: [core vocabulary seed list](/reviews/2026-11-24-core-vocabulary.md)
  - Used in 2 note(s)
  - Fix: 
