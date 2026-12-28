---
type: Review
title: Certification checklist — 2026-12-28
description: 14 draft concepts from the daily runs of 22–27 Dec, not yet in an open checklist, for Kenji to certify or fix.
status: open
generated:
  by: claude (Project_News Monday review)
  at: '2026-12-28T06:47:00-03:00'
---

# Certification checklist — 2026-12-28

Every concept that is still `status: draft` and not already in an open checklist ([2026-11-25 MBA library](/reviews/2026-11-25-mba-library.md), [2026-11-26 Architect Elevator](/reviews/2026-11-26-architect-elevator.md), [2026-11-26 DDIA](/reviews/2026-11-26-ddia.md), [2026-11-30](/reviews/2026-11-30-certification.md), [2026-12-07](/reviews/2026-12-07-certification.md), [2026-12-14](/reviews/2026-12-14-certification.md), [2026-12-21](/reviews/2026-12-21-certification.md)). No foundations here: no new draft foundations since the 2026-11-25 checklist. Nothing here has been certified by the run; only you certify.

**How to answer:** tick a box (`- [ ]` → `- [x]`) to certify, or write what to change after **Fix:**. You can also reply in the project chat by number, for example *"approve all except C07; C07: too narrow"*. An interactive session applies your answers (EN + pt-br).

**Worth a look:** C02 (Architecture governance) is already used by 21 notes, so its definition matters most; it covers reviews and exceptions but does not mention compliance with standards or decision rights. C03 (Evidence gate) and C07 (Fail-open validation) are narrow terms from one article each. C14 (Value object) says the type "exists only inside its parent entity", which comes from the Netflix ads graph; the usual DDD meaning only requires that it has no identity.

## From the daily runs (22–27 Dec) (14)

- [ ] **C01 · [Verification loop](/concepts/ai-ml/verification-loop.md)** (ai-ml › ai-agents) — A cycle in which a verifier checks a model's output and the model regenerates it if the check rejects it, repeated up to a round budget.
  - Introduced by: [Verification Loops in Agentic Workflows: When They Help, When They Hurt, and Where to Place Them](/notes/ai-ml/2026-12-22-verification-loops-in-agentic-workflows-when-they-help-when.md)
  - Used in 2 note(s)
  - Fix: 
- [ ] **C02 · [Architecture governance](/concepts/architecture/architecture-governance.md)** (architecture › architecture-governance) — The rules and review practice that decide which architecture decisions get scrutiny, how exceptions are handled and how reviews run.
  - Introduced by: [The Enterprise Architect’s Paradox: Leading Through Influence, Not Authority](/notes/architecture/2026-12-25-the-enterprise-architects-paradox-leading-through-influence.md)
  - Used in 21 note(s)
  - Fix: 
- [ ] **C03 · [Evidence gate](/concepts/architecture/evidence-gate.md)** (architecture › architecture-governance) — A predefined readiness condition, such as a verified baseline or measured adoption, that must be met before further funding is released.
  - Introduced by: [The AI Change Radar for governing your portfolio and scaling value](/notes/architecture/2026-12-27-the-ai-change-radar-for-governing-your-portfolio-and-scaling.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C04 · [Integration database](/concepts/architecture/integration-database.md)** (architecture › application-architecture) — One database that several applications read and write directly, integrating them through shared tables.
  - Introduced by: [AI-Assisted Discovery of Legacy Systems: Recovering Business Context and System Structure in Apache OFBiz](/notes/architecture/2026-12-22-ai-assisted-discovery-of-legacy-systems-recovering-business.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C05 · [Vendor lock-in](/concepts/architecture/vendor-lock-in.md)** (architecture › enterprise-architecture) — The time, cost and rework needed to leave a supplier, which makes an earlier choice hard to reverse; with AI it can sit in the workflow built around a model more than in the model itself.
  - Introduced by: [AI vendor dependence: Why the model is the wrong layer to rely on](/notes/architecture/2026-12-26-ai-vendor-dependence-why-the-model-is-the-wrong-layer-to-rel.md)
  - Used in 3 note(s)
  - Fix: 
- [ ] **C06 · [Anycast routing](/concepts/backend-systems/anycast-routing.md)** (backend-systems › web-platform) — A routing method in which many servers share one IP address and the network delivers each request to the nearest one.
  - Introduced by: [Introducing global rate limiting](/notes/backend-systems/2026-12-23-introducing-global-rate-limiting.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C07 · [Fail-open validation](/concepts/backend-systems/fail-open-validation.md)** (backend-systems › reliability) — Accepting input whose validation result is unknown (for example, routes without a usable signed record), so that a failure of the validator does not become an outage.
  - Introduced by: [Observing BGP during an RPKI outage](/notes/cloud-infra/2026-12-25-observing-bgp-during-an-rpki-outage.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C08 · [Fencing token](/concepts/backend-systems/fencing-token.md)** (backend-systems › distributed-systems) — A number that only ever increases and is attached to each request, so a storage system can refuse requests from an older holder of a lock or role that has since been replaced.
  - Introduced by: [How we swap the Paxos quorum behind every Lakebase Postgres commit](/notes/backend-systems/2026-12-23-how-we-swap-the-paxos-quorum-behind-every-lakebase-postgres.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C09 · [Rate limiting](/concepts/backend-systems/rate-limiting.md)** (backend-systems › reliability) — Limiting how many requests one client may make within a time window, so that no single caller can overuse a shared resource.
  - Introduced by: [Introducing global rate limiting](/notes/backend-systems/2026-12-23-introducing-global-rate-limiting.md)
  - Used in 4 note(s)
  - Fix: 
- [ ] **C10 · [Service mesh](/concepts/cloud-infra/service-mesh.md)** (cloud-infra › containers) — An infrastructure layer of proxies that carries the traffic between services, giving each connection an authenticated identity, encryption and enforced policy without changing application code.
  - Introduced by: [Scaling Service-to-Service Authorization at Uber](/notes/security/2026-12-26-scaling-service-to-service-authorization-at-uber.md)
  - Used in 2 note(s)
  - Fix: 
- [ ] **C11 · [Write-ahead log](/concepts/data/write-ahead-log.md)** (data › databases) — An append-only log where every change is written down before it is applied to the data, so the database can be recovered or rebuilt from it after a crash.
  - Introduced by: [How we swap the Paxos quorum behind every Lakebase Postgres commit](/notes/backend-systems/2026-12-23-how-we-swap-the-paxos-quorum-behind-every-lakebase-postgres.md)
  - Used in 4 note(s)
  - Fix: 
- [ ] **C12 · [k-anonymity](/concepts/security/k-anonymity.md)** (security › security-foundations) — A privacy model in which each record cannot be told apart from at least k-1 other records on its identifying attributes.
  - Introduced by: [A Framework for Anonymizing Unstructured Data](/notes/data/2026-12-24-a-framework-for-anonymizing-unstructured-data.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C13 · [Store now, decrypt later](/concepts/security/store-now-decrypt-later.md)** (security › security-foundations) — An attack that records encrypted traffic today to decrypt it once the cryptography can be broken, an exposure that upgrading the system afterwards cannot undo.
  - Introduced by: [Accelerating Meta’s Migration to Post-Quantum Cryptography](/notes/security/2026-12-26-accelerating-metas-migration-to-post-quantum-cryptography.md)
  - Used in 1 note(s)
  - Fix: 
- [ ] **C14 · [Value object (value type)](/concepts/software-engineering/value-object.md)** (software-engineering › design) — A type with no identity of its own, defined only by its attributes, that exists only inside its parent entity.
  - Introduced by: [Building a Real-Time Ads Entity Graph](/notes/data/2026-12-24-building-a-real-time-ads-entity-graph.md)
  - Used in 2 note(s)
  - Fix: 
