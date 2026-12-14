---
type: Review
title: Certification checklist — 2026-12-14
description: 24 draft concepts from the daily runs of 8–13 Dec, not yet in an open checklist, for Kenji to certify or fix.
status: open
generated:
  by: claude (Project_News Monday review)
  at: '2026-12-14T06:47:00-03:00'
---

# Certification checklist — 2026-12-14

Every concept that is still `status: draft` and not already in an open checklist ([2026-11-25 MBA library](/reviews/2026-11-25-mba-library.md), [2026-11-26 Architect Elevator](/reviews/2026-11-26-architect-elevator.md), [2026-11-26 DDIA](/reviews/2026-11-26-ddia.md), [2026-11-30](/reviews/2026-11-30-certification.md), [2026-12-07](/reviews/2026-12-07-certification.md)). No foundations here: all 10 draft foundations are already in the 2026-11-25 checklist. Nothing here has been certified by the run; only you certify.

**How to answer:** tick a box (`- [ ]` → `- [x]`) to certify, or write what to change after **Fix:**. You can also reply in the project chat by number, for example *"approve all except C13; C13: too narrow, merge into an experiment-measurement concept"*. An interactive session applies your answers (EN + pt-br).

**Worth a look:** C13 (Ghost ads) and C03 (Ralph loop) are narrow terms from one article each; C24 (Vibe coding) and C08/C09 (Admission control, Load shedding) were already used by older notes and are now linked there.

## From the daily runs (8–13 Dec) (24)

- [ ] **C01 · [Decision threshold](/concepts/ai-ml/decision-threshold.md)** (ai-ml › evaluation) — The probability cut-off above which a model's output is acted on, such as a call being blocked; moving it trades missed cases against false alarms.
  - Introduced by: [Decision Models for Security: Gemini Leads, Jev Is Leaky and Clef Costs Double](/notes/security/2026-12-12-decision-models-for-security-gemini-leads-jev-is-leaky-and-c.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C02 · [Distributional guarantee](/concepts/ai-ml/distributional-guarantee.md)** (ai-ml › evaluation) — A promise that for a class of inputs an acceptable result occurs at least a stated share of the time, within stated variation.
  - Introduced by: [Dependable Decisions from Probabilistic Components: Distributional Guarantees and Sealed Decision Manifests](/notes/ai-ml/2026-12-08-dependable-decisions-from-probabilistic-components-distribut.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C03 · [Ralph loop](/concepts/ai-ml/ralph-loop.md)** (ai-ml › ai-agents) — A naive loop that repeatedly prompts a coding agent from a clean context until a plan's success criteria are met.
  - Introduced by: [What’s a “software factory” anyway?](/notes/software-engineering/2026-12-13-whats-a-software-factory-anyway.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C04 · [Shadow AI](/concepts/ai-ml/shadow-ai.md)** (ai-ml › ml-governance) — Employees using AI tools outside official, approved channels, so company data can reach platforms nobody governs.
  - Introduced by: [Cinco capacidades para sua empresa amadurecer em IA](/notes/architecture/2026-12-09-cinco-capacidades-para-sua-empresa-amadurecer-em-ia.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C05 · [Application portfolio](/concepts/architecture/application-portfolio.md)** (architecture › enterprise-architecture) — The full set of an organisation's systems, mapped to the capabilities they support, their owners, risk and cost, and used to decide what to keep, fix or retire.
  - Introduced by: [Beyond the Architecture Diagram: Understanding How Legacy IT Complexity Takes Root](/notes/architecture/2026-12-13-beyond-the-architecture-diagram-understanding-how-legacy-it.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C06 · [Architecture as code](/concepts/architecture/architecture-as-code.md)** (architecture › architecture-practice) — Describing a system's architecture as versioned, machine-validated files that are checked in CI, instead of hand-drawn diagrams.
  - Introduced by: [Architecture as Code for the Agentic AI Era: Lessons from FINOS CALM](/notes/architecture/2026-12-11-architecture-as-code-for-the-agentic-ai-era-lessons-from-fin.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C07 · [Platform ecosystem](/concepts/architecture/platform-ecosystem.md)** (architecture › business-architecture) — A network of independent participants that connect to a shared platform owner, who sets the interface and the governance rules they must follow.
  - Introduced by: [What an early digital platform can still teach enterprise architects about transformation](/notes/architecture/2026-12-12-what-an-early-digital-platform-can-still-teach-enterprise-ar.md)
  - Used in 2 note(s)
  - Fix: 
- [ ] **C08 · [Admission control](/concepts/backend-systems/admission-control.md)** (backend-systems › reliability) — Deciding, for each incoming request, whether to admit it, queue it or reject it based on current capacity, before the work starts.
  - Introduced by: [Fair and adaptive admission control for multi-tenant systems](/notes/backend-systems/2026-12-09-fair-and-adaptive-admission-control-for-multi-tenant-systems.md)
  - Used in 2 note(s)
  - Fix: 
- [ ] **C09 · [Load shedding](/concepts/backend-systems/load-shedding.md)** (backend-systems › reliability) — Deliberately rejecting or deferring some requests during overload so the rest can finish within their targets.
  - Introduced by: [Fair and adaptive admission control for multi-tenant systems](/notes/backend-systems/2026-12-09-fair-and-adaptive-admission-control-for-multi-tenant-systems.md)
  - Used in 2 note(s)
  - Fix: 
- [ ] **C10 · [Bare metal](/concepts/cloud-infra/bare-metal.md)** (cloud-infra › cloud-platforms) — Physical servers run directly by one operator, without a public cloud provider's virtualised layer on top.
  - Introduced by: [Building a bare-metal cloud provider with 48 people: Railway](/notes/cloud-infra/2026-12-11-building-a-bare-metal-cloud-provider-with-48-people-railway.md)
  - Used in 2 note(s)
  - Fix: 
- [ ] **C11 · [Policy as code](/concepts/cloud-infra/policy-as-code.md)** (cloud-infra › infrastructure-automation · also in architecture/architecture-governance) — Expressing organisational rules, such as security controls and approved patterns, as machine-checked code that fails a build when they are violated.
  - Introduced by: [Architecture as Code for the Agentic AI Era: Lessons from FINOS CALM](/notes/architecture/2026-12-11-architecture-as-code-for-the-agentic-ai-era-lessons-from-fin.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C12 · [Content-addressed storage](/concepts/data/content-addressed-storage.md)** (data › databases · also in backend-systems/distributed-systems) — Storing content under an identifier derived from its bytes, so immutable data can be cached and reused safely.
  - Introduced by: [Who knew Git would one day be replaced](/notes/software-engineering/2026-12-10-who-knew-git-would-one-day-be-replaced.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C13 · [Ghost ads](/concepts/data/ghost-ads.md)** (data › data-science) — An experiment method that withholds an ad from control users inside the live auction and logs a ghost impression instead, giving a counterfactual exposure control.
  - Introduced by: [To Catch an Uplift: Measuring the Impact of Ads on Netflix](/notes/data/2026-12-10-to-catch-an-uplift-measuring-the-impact-of-ads-on-netflix.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C14 · [Inter-annotator agreement](/concepts/data/inter-annotator-agreement.md)** (data › data-science · also in ai-ml/evaluation) — How consistently independent human raters label the same items, measured with statistics such as Cohen's kappa, after correcting for chance.
  - Introduced by: [Many Benign Errors are Better than A Few Severe Ones: Evaluating Hallucination Severity](/notes/ai-ml/2026-12-08-many-benign-errors-are-better-than-a-few-severe-ones-evaluat.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C15 · [Multiple testing](/concepts/data/multiple-testing.md)** (data › data-science) — When many subgroups or variants are compared, some look significant by chance, so each finding must be corrected for the size of the search, for example with Bonferroni or Benjamini-Hochberg.
  - Introduced by: [Multiplicity Amnesia and Paralysis in LLM Data Agents](/notes/data/2026-12-10-multiplicity-amnesia-and-paralysis-in-llm-data-agents.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C16 · [Optimistic concurrency](/concepts/data/optimistic-concurrency.md)** (data › databases · also in backend-systems/distributed-systems) — Detecting conflicting writes at commit time by checking the base version, instead of locking the data up front.
  - Introduced by: [Who knew Git would one day be replaced](/notes/software-engineering/2026-12-10-who-knew-git-would-one-day-be-replaced.md)
  - Used in 2 note(s)
  - Fix: 
- [ ] **C17 · [RDF triple](/concepts/data/rdf-triple.md)** (data › data-science) — A single fact written as subject, predicate and object, the unit from which RDF knowledge graphs are built.
  - Introduced by: [Ontology-Driven Observability: Building an End-to-End Knowledge Graph at Netflix Scale](/notes/data/2026-12-09-ontology-driven-observability-building-an-end-to-end-knowled.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C18 · [Stratified analysis](/concepts/data/stratified-analysis.md)** (data › data-science) — Comparing a subgroup with the rest only within strata such as quarters, so that composition effects do not register as lift.
  - Introduced by: [Multiplicity Amnesia and Paralysis in LLM Data Agents](/notes/data/2026-12-10-multiplicity-amnesia-and-paralysis-in-llm-data-agents.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C19 · [Agent identity](/concepts/security/agent-identity.md)** (security › iam · also in ai-ml/ai-agents) — An account or identity that belongs to an AI agent itself, with its own permissions, separate from any human user.
  - Introduced by: [Why your AI agent permission model might fail, and how we rebuilt ours twice](/notes/security/2026-12-12-why-your-ai-agent-permission-model-might-fail-and-how-we-reb.md)
  - Used in 2 note(s)
  - Fix: 
- [ ] **C20 · [Pseudonymization](/concepts/security/pseudonymization.md)** (security › security-foundations · also in data/data-governance) — Replacing identifiers with reversible tokens whose mapping is held separately, so the data still counts as personal data.
  - Introduced by: [The Istanbul Bridge Pattern: AWS Local Zones as a PII firewall for generative AI](/notes/architecture/2026-12-08-the-istanbul-bridge-pattern-aws-local-zones-as-a-pii-firewal.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C21 · [Tool-call guard](/concepts/security/tool-call-guard.md)** (security › ai-security · also in ai-ml/ai-agents) — A runtime check that decides whether each tool call an agent makes was genuinely requested by the user, allowing or stopping it before it runs.
  - Introduced by: [Decision Models for Security: Gemini Leads, Jev Is Leaky and Clef Costs Double](/notes/security/2026-12-12-decision-models-for-security-gemini-leads-jev-is-leaky-and-c.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C22 · [Latent defect](/concepts/software-engineering/latent-defect.md)** (software-engineering › testing · also in backend-systems/reliability) — A defect that works under ordinary conditions and fails only when a later trigger, such as load, failover or unusual data, activates it.
  - Introduced by: [When the fix becomes the failure, Part 1: Aging systems, AI-generated code and the forgotten discipline of software testing](/notes/software-engineering/2026-12-13-when-the-fix-becomes-the-failure-part-1-aging-systems-ai-gen.md)
  - Used in 2 note(s)
  - Fix: 
- [ ] **C23 · [Software factory](/concepts/software-engineering/software-factory.md)** (software-engineering › process) — A centrally run, standardised system for producing software, with tools, procedures and an organisation built around it; the term dates from 1968.
  - Introduced by: [What’s a “software factory” anyway?](/notes/software-engineering/2026-12-13-whats-a-software-factory-anyway.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C24 · [Vibe coding](/concepts/software-engineering/vibe-coding.md)** (software-engineering › devex) — Prompting an AI, accepting its output, and judging success by whether it seems to work, without formal specs or tests.
  - Introduced by: [Google’s New SDLC Guide Reveals Why Vibe Coding Isn’t Enough for Real AI Engineering](/notes/software-engineering/2026-12-09-googles-new-sdlc-guide-reveals-why-vibe-coding-isnt-enough-f.md)
  - Used in 3 note(s)
  - Fix: 
