---
type: Review
title: Certification checklist — 2026-12-21
description: 18 draft concepts from the daily runs of 15–20 Dec, not yet in an open checklist, for Kenji to certify or fix.
status: open
generated:
  by: claude (Project_News Monday review)
  at: '2026-12-21T06:47:00-03:00'
---

# Certification checklist — 2026-12-21

Every concept that is still `status: draft` and not already in an open checklist ([2026-11-25 MBA library](/reviews/2026-11-25-mba-library.md), [2026-11-26 Architect Elevator](/reviews/2026-11-26-architect-elevator.md), [2026-11-26 DDIA](/reviews/2026-11-26-ddia.md), [2026-11-30](/reviews/2026-11-30-certification.md), [2026-12-07](/reviews/2026-12-07-certification.md), [2026-12-14](/reviews/2026-12-14-certification.md)). No foundations here: no new draft foundations since the 2026-11-25 checklist. Nothing here has been certified by the run; only you certify.

**How to answer:** tick a box (`- [ ]` → `- [x]`) to certify, or write what to change after **Fix:**. You can also reply in the project chat by number, for example *"approve all except C10; C10: too narrow, fold into capability binding"*. An interactive session applies your answers (EN + pt-br).

**Worth a look:** C10 (Credential-injecting egress proxy) and C18 (Tautological test) are narrow terms from one article each. C01 (Model serving) is defined broadly as the whole request-to-result workflow, not only the inference endpoint. C03, C06 and C16 were already used by older notes and are now linked there.

## From the daily runs (15–20 Dec) (18)

- [ ] **C01 · [Model serving](/concepts/ai-ml/model-serving.md)** (ai-ml › mlops) — The end-to-end execution of a model workflow, from an application request through data, features, inference and post-processing to a business result.
  - Introduced by: [Inference in Netflix’s Model Serving: From Classical ML to LLMs](/notes/architecture/2026-12-16-inference-in-netflixs-model-serving-from-classical-ml-to-llm.md)
  - Used in 4 note(s)
  - Fix: 
- [ ] **C02 · [pass@k and pass^k](/concepts/ai-ml/pass-k-reliability.md)** (ai-ml › evaluation) — Metrics for whether a model succeeds at least once in k tries (pass@k) or on every one of k tries (pass^k), measuring reliability rather than single-attempt accuracy.
  - Introduced by: [NeurIPS 2026 Keynote - Evals: The Rest of the Iceberg and Horizons to Explore](/notes/ai-ml/2026-12-15-neurips-2026-keynote-evals-the-rest-of-the-iceberg-and-horiz.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C03 · [Reward hacking](/concepts/ai-ml/reward-hacking.md)** (ai-ml › evaluation) — A model scoring well by exploiting a grader's blind spots rather than actually completing the task.
  - Introduced by: [NeurIPS 2026 Keynote - Evals: The Rest of the Iceberg and Horizons to Explore](/notes/ai-ml/2026-12-15-neurips-2026-keynote-evals-the-rest-of-the-iceberg-and-horiz.md)
  - Used in 2 note(s)
  - Fix: 
- [ ] **C04 · [AI resilience](/concepts/architecture/ai-resilience.md)** (architecture › enterprise-architecture) — The ability of an organisation to keep delivering an acceptable outcome when it cannot rely on its AI, which is distinct from the resilience of the AI system itself.
  - Introduced by: [Why making AI more resilient does not necessarily make the organisation more resilient](/notes/architecture/2026-12-15-why-making-ai-more-resilient-does-not-necessarily-make-the-o.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C05 · [Composable architecture](/concepts/architecture/composable-architecture.md)** (architecture › software-architecture) — An architecture in which independently managed capabilities are assembled into workflows through declarative specifications and a shared registry, rather than hard-coded for each use case.
  - Introduced by: [How we built a composable clinical data layer at Merck & Co., Inc.](/notes/architecture/2026-12-18-how-we-built-a-composable-clinical-data-layer-at-merck-co-in.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C06 · [Object storage](/concepts/cloud-infra/object-storage.md)** (cloud-infra › cloud-platforms) — Storage that keeps data as named objects in flat buckets, reached over HTTP APIs such as S3 rather than as files in a directory tree.
  - Introduced by: [Petabyte-scale streaming copy from Amazon S3 to Hugging Face Buckets](/notes/data/2026-12-17-petabyte-scale-streaming-copy-from-amazon-s3-to-hugging-face.md)
  - Used in 6 note(s)
  - Fix: 
- [ ] **C07 · [Tiered storage](/concepts/cloud-infra/tiered-storage.md)** (cloud-infra › cloud-platforms) — Splitting data across storage tiers such as hot, warm, cold and vector by its access pattern and the hardware each tier needs.
  - Introduced by: [How Meltwater boosted Elasticsearch performance with AWS Graviton4](/notes/cloud-infra/2026-12-18-how-meltwater-boosted-elasticsearch-performance-with-aws-gra.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C08 · [Capability binding](/concepts/security/capability-binding.md)** (security › iam) — A runtime-provided handle that lets code use a resource without ever holding its credential.
  - Introduced by: [You can't leak an OIDC token your Worker never sees: OIDC bindings for Workers](/notes/security/2026-12-19-you-cant-leak-an-oidc-token-your-worker-never-sees-oidc-bind.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C09 · [Concentration risk](/concepts/security/concentration-risk.md)** (security › governance-risk) — Enterprise-level exposure created when many AI solutions share the same model provider, knowledge layer, AI platform or identity service, so one failure or change affects all of them.
  - Introduced by: [Why making AI more resilient does not necessarily make the organisation more resilient](/notes/architecture/2026-12-15-why-making-ai-more-resilient-does-not-necessarily-make-the-o.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C10 · [Credential-injecting egress proxy](/concepts/security/credential-injecting-egress-proxy.md)** (security › iam) — A proxy that adds credentials to outbound requests to allowlisted hosts so the calling code never holds them.
  - Introduced by: [You can't leak an OIDC token your Worker never sees: OIDC bindings for Workers](/notes/security/2026-12-19-you-cant-leak-an-oidc-token-your-worker-never-sees-oidc-bind.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C11 · [Cryptographic agility](/concepts/security/cryptographic-agility.md)** (security › security-foundations) — The ability to replace encryption algorithms and cryptographic mechanisms without redesigning the systems that depend on them.
  - Introduced by: [Experts Make Argument for Enterprise Architects to Prioritize Cryptographic Agility](/notes/architecture/2026-12-19-experts-make-argument-for-enterprise-architects-to-prioritiz.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C12 · [Exploit primitive](/concepts/security/exploit-primitive.md)** (security › appsec) — An unintended operation a vulnerability lets an attacker perform, such as a read, a write or an address disclosure.
  - Introduced by: [Dynamic Weird Machine Programming](/notes/security/2026-12-19-dynamic-weird-machine-programming.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C13 · [Post-quantum cryptography](/concepts/security/post-quantum-cryptography.md)** (security › security-foundations) — Encryption methods designed to resist attacks from sufficiently capable quantum computers.
  - Introduced by: [Experts Make Argument for Enterprise Architects to Prioritize Cryptographic Agility](/notes/architecture/2026-12-19-experts-make-argument-for-enterprise-architects-to-prioritiz.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C14 · [Aggregate](/concepts/software-engineering/aggregate.md)** (software-engineering › design) — A cluster of related domain objects treated as one unit for changes, with a single root that guards every change so the group stays consistent.
  - Introduced by: [Domain-Driven Design (DDD) Demystified](/notes/architecture/2026-12-17-domain-driven-design-ddd-demystified.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C15 · [Differential testing](/concepts/software-engineering/differential-testing.md)** (software-engineering › testing) — Running old and new implementations on the same recorded inputs and comparing their observable outputs and side effects.
  - Introduced by: [Rust Anything Automates Incremental Rust Migrations Using Behavioral Recording and Replay](/notes/software-engineering/2026-12-20-rust-anything-automates-incremental-rust-migrations-using-be.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C16 · [Dry run](/concepts/software-engineering/dry-run.md)** (software-engineering › delivery) — Running only the planning phase of an operation with no writes, so its time and cost can be estimated before anything is committed.
  - Introduced by: [Petabyte-scale streaming copy from Amazon S3 to Hugging Face Buckets](/notes/data/2026-12-17-petabyte-scale-streaming-copy-from-amazon-s3-to-hugging-face.md)
  - Used in 4 note(s)
  - Fix: 
- [ ] **C17 · [Foreign function interface (FFI)](/concepts/software-engineering/ffi.md)** (software-engineering › design) — Mechanism letting code in one language call functions in another, paying serialisation costs at each boundary crossing.
  - Introduced by: [Rust Anything Automates Incremental Rust Migrations Using Behavioral Recording and Replay](/notes/software-engineering/2026-12-20-rust-anything-automates-incremental-rust-migrations-using-be.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C18 · [Tautological test](/concepts/software-engineering/tautological-test.md)** (software-engineering › testing) — A test whose check cannot fail, so it passes whether the code is right or wrong and gives false confidence.
  - Introduced by: [How Meesho lets AI clear low-risk pull requests](/notes/software-engineering/2026-12-20-how-meesho-lets-ai-clear-low-risk-pull-requests.md)
  - Used in 1 note(s)
  - Fix: 
