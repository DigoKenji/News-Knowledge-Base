---
type: Review
title: Certification checklist — 2026-12-07
description: 11 draft concepts from the daily runs of 1–6 Dec, not yet in an open checklist, for Kenji to certify or fix.
status: open
generated:
  by: claude (Project_News Monday review)
  at: '2026-12-07T06:47:00-03:00'
---

# Certification checklist — 2026-12-07

Every concept that is still `status: draft` and not already in an open checklist ([2026-11-25 MBA library](/reviews/2026-11-25-mba-library.md), [2026-11-26 Architect Elevator](/reviews/2026-11-26-architect-elevator.md), [2026-11-26 DDIA](/reviews/2026-11-26-ddia.md), [2026-11-30](/reviews/2026-11-30-certification.md)). No foundations here: all 10 draft foundations are already in the 2026-11-25 checklist. Nothing here has been certified by the run; only you certify.

**How to answer:** tick a box (`- [ ]` → `- [x]`) to certify, or write what to change after **Fix:**. You can also reply in the project chat by number, for example *"approve all except C01; C01: widen to any automated checker of agent output"*. An interactive session applies your answers (EN + pt-br).

**Note on C01 (Verifier):** the definition is narrow (reward code in agent post-training). Several older notes use "verifier" in a wider sense (an agent that checks another agent's output, the eBPF verifier, attestation verifiers), so the review only linked it where the narrow meaning fits. You may want to widen it or keep it narrow.

## From the daily runs (1–6 Dec) (11)

- [ ] **C01 · [Verifier](/concepts/ai-ml/verifier.md)** (ai-ml › evaluation) — Code that decides whether an agent episode completed its task and what reward it earns.
  - Introduced by: [EnvOpt: Closed-Loop Environment Optimization for Agent Post-Training](/notes/ai-ml/2026-12-01-envopt-closed-loop-environment-optimization-for-agent-post-t.md)
  - Used in 3 note(s)
  - Fix: 
- [ ] **C02 · [Cross-encoder](/concepts/ai-ml/cross-encoder.md)** (ai-ml › rag) — A model that reads a query and a candidate text together so it can model how they interact, which is more accurate than comparing separate embeddings but costs more compute per pair.
  - Introduced by: [How Pinterest Built LLM-Powered Search in 20 Languages With Minimal Training](/notes/backend-systems/2026-12-02-how-pinterest-built-llm-powered-search-in-20-languages-with.md)
  - Used in 2 note(s)
  - Fix: 
- [ ] **C03 · [Local inference](/concepts/ai-ml/local-inference.md)** (ai-ml › llm-engineering) — Running a model on hardware you control instead of calling a provider's API, so the data stays on the machine and the marginal cost per request is near zero.
  - Introduced by: [I Run Qwen3.8–27B as My Local Personal Agent — And It Feels Amazing](/notes/ai-ml/2026-12-02-i-run-qwen3-8-27b-as-my-local-personal-agent-and-it-feels-am.md)
  - Used in 4 note(s)
  - Fix: 
- [ ] **C04 · [Linear attention](/concepts/ai-ml/linear-attention.md)** (ai-ml › deep-learning) — An attention variant whose compute grows roughly linearly with context length by summarising earlier tokens into a fixed-size running state.
  - Introduced by: [I Run Qwen3.8–27B as My Local Personal Agent — And It Feels Amazing](/notes/ai-ml/2026-12-02-i-run-qwen3-8-27b-as-my-local-personal-agent-and-it-feels-am.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C05 · [LLM wiki](/concepts/ai-ml/llm-wiki.md)** (ai-ml › ai-agents) — A persistent set of linked pages that a language model writes and updates from raw sources at ingest time, so questions are answered from the compiled pages instead of re-reading the sources each time.
  - Introduced by: [I Stopped Taking Notes. Claude Code Now Maintains My Second Brain.](/notes/software-engineering/2026-12-02-i-stopped-taking-notes-claude-code-now-maintains-my-second-b.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C06 · [Time travel](/concepts/data/time-travel.md)** (data › data-engineering) — Reading a table's contents as they were at an earlier version or point in time, using the history kept in its transaction log.
  - Introduced by: [Incremental rewind with Spark Declarative Pipelines](/notes/data/2026-12-03-incremental-rewind-with-spark-declarative-pipelines.md)
  - Used in 3 note(s)
  - Fix: 
- [ ] **C07 · [Semantic layer](/concepts/data/semantic-layer.md)** (data › analytics) — A layer that defines business metrics once, so every BI tool and AI agent calculates them the same way.
  - Introduced by: [Ontology vs. Semantic Layer: Why Your AI Agent Needs Both](/notes/architecture/2026-12-03-ontology-vs-semantic-layer-why-your-ai-agent-needs-both.md)
  - Used in 4 note(s)
  - Fix: 
- [ ] **C08 · [Answer coverage](/concepts/ai-ml/answer-coverage.md)** (ai-ml › evaluation) — The share of requests that return a valid answer at all, counted separately from whether those answers are correct.
  - Introduced by: [USC AIHub: Design and Empirical Characterization of Shared Generative AI Infrastructure for Higher Education](/notes/cloud-infra/2026-12-04-usc-aihub-design-and-empirical-characterization-of-shared-ge.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C09 · [Abstention](/concepts/ai-ml/abstention.md)** (ai-ml › evaluation) — Declining to answer because the needed evidence is missing, scored separately from whether the answers given are correct.
  - Introduced by: [USC AIHub: Design and Empirical Characterization of Shared Generative AI Infrastructure for Higher Education](/notes/cloud-infra/2026-12-04-usc-aihub-design-and-empirical-characterization-of-shared-ge.md)
  - Used in 3 note(s)
  - Fix: 
- [ ] **C10 · [Automated reasoning](/concepts/software-engineering/automated-reasoning.md)** (software-engineering › testing · also in security/ai-security) — Checking a system's behaviour against a stated property using logic and a solver, over all possible inputs rather than sampled test cases.
  - Introduced by: [AWS Introduces Greenlight to Draft and Formally Verify Policies for AI Agents](/notes/security/2026-12-05-aws-introduces-greenlight-to-draft-and-formally-verify-polic.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C11 · [Distinguisher](/concepts/security/distinguisher.md)** (security › security-foundations) — A statistical test that tells a cipher's output apart from random noise; the number of rounds it can break measures how much of the cipher's security margin is lost.
  - Introduced by: [Using AI to Expand the Cryptanalytic Frontiers of AEGIS-128L](/notes/security/2026-12-05-using-ai-to-expand-the-cryptanalytic-frontiers-of-aegis-128l.md)
  - Used in 1 note(s)
  - Fix: 
