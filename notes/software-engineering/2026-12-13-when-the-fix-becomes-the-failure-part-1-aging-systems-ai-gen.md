---
type: Article Summary
title: 'When the fix becomes the failure, Part 1: Aging systems, AI-generated code and the forgotten discipline of software
  testing'
description: Change velocity outrunning verification capacity is the central systems risk, more than aging systems alone.
resource: https://www.cio.com/article/4257994/when-the-fix-becomes-the-failure-part-1-aging-systems-ai-generated-code-and-the-forgotten-discipline-of-software-testing.html
tags:
- software-engineering
- correlated-failure
- cascading-failure
- blast-radius
- canary-deploy
- software-testing
- verification-tax
- latent-defect
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-13T06:47:00-03:00'
sources:
- resource: https://www.cio.com/article/4257994/when-the-fix-becomes-the-failure-part-1-aging-systems-ai-generated-code-and-the-forgotten-discipline-of-software-testing.html
  title: 'When the fix becomes the failure, Part 1: Aging systems, AI-generated code and the forgotten discipline of software
    testing'
  author: Howard Rubin
status: stable
source_url: https://www.cio.com/article/4257994/when-the-fix-becomes-the-failure-part-1-aging-systems-ai-generated-code-and-the-forgotten-discipline-of-software-testing.html
source: CIO.com
source_type: blog
published: '2026-12-09'
domain: software-engineering
concepts:
- correlated-failure
- cascading-failure
- blast-radius
- canary-deploy
- software-testing
- verification-tax
- latent-defect
selected_by: theme
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/435baf74172d81638693fb3dbd12e7b7
---

## 🎯 Core thesis
Generating code faster than it can be tested, integrated and safely deployed does not solve the software problem; it accelerates the failures, so the remedy is restored independent assurance rather than banning AI or keeping obsolete technology.

## 🧭 Why the author wrote it
In mid-November 2026, critical services such as air-traffic communications, airline operations, bank transactions and collaboration platforms failed in quick succession, and officials blamed upgrades to aging systems. The author accepts that explanation as plausible but argues it is not an adequate account of engineering responsibility. If the thesis is right, the question becomes why engineering and operational controls let the failures spread, and whether AI-accelerated change is widening the gap between output and verification.

## A nation that can generate code faster than it can test, integrate and safely deploy that code has not solved the software problem. It has accelerated it.

The opening section states the author's position in five claims. Officials say old systems were patched, upgraded, reconfigured and connected to newer technology, [with unintended consequences](https://www.reuters.com/business/finance/us-intelligence-chief-predicts-more-tech-outages-systems-undergo-upgrades-2026-11-22/). The author finds this explanation plausible and partly supported by incident-specific evidence, but insists that a failed upgrade is a change that passed, or bypassed, requirements, design review, compatibility testing, safety assessment, deployment control, monitoring and rollback planning.

The section then separates two questions. The first is why old systems broke. The second is whether AI-assisted programming, now routine, is producing more code and patches than human teams can competently review. The evidence justifies concern about the second question, but it does not establish that AI-written code caused the November incidents.

### The aging-systems explanation
Legacy protocols, fragile dependencies, inadequate capacity margins and changes in network behavior can produce widespread failures without any cyberattack. The author calls this explanation credible for the November cluster. The article does not stop there, because the explanation says how the failures happened but not why the controls allowed them to spread.

### Change velocity versus verification capacity
The author's central systems risk is change velocity exceeding verification capacity. The risk is sharpest when new equipment, code, configurations and vendor services interact with poorly understood legacy environments. The problem is not change as such; it is change arriving faster than it can be verified.

### AI-generated code as an open question
AI can accelerate development, and the author cites independent research finding substantial task-completion gains in some contexts. The same research documents security weaknesses, runtime violations, review findings and gaps in agent-written tests. Other studies show [favorable AI outcomes or no measurable difference](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESEM.2026.93), so the author concludes there is no single universal "AI bug rate."

The remedy is neither to ban AI nor to preserve obsolete technology. It is to restore independent engineering assurance, end-to-end testing, controlled deployment and economic accountability for failures.

## What actually failed: Separating incidents from narratives

The November 12–17 cluster involved different mechanisms, and the evidence is not equally mature for each. The author refuses to treat the cluster as one proven common-cause event. The table separates reported causes from open questions, drawing on official FAA material, Reuters reporting and the [Cloud Security Alliance incident analysis](https://labs.cloudsecurityalliance.org/research/csa-research-note-november-outage-cluster-correlated-fragili/).

| Service / dates | Publicly reported mechanism | What this establishes—and does not |
|---|---|---|
| FAA • Nov. 13 | New router work at El Dorado, AR, and instability involving an Amarillo, Texas, site; excess connection attempts flooded legacy telecommunications equipment. | A strong legacy-integration/change-control signal; not evidence of AI-generated code or attack. The FAA reported instability in 17 of 22 en-route centers. |
| Microsoft 365 • Nov. 12–13 | Reported latent gateway-server defect from an earlier update, exposed amid failover traffic. | A plausible software defect and resilience-path interaction; not a proved November AI-writing failure. |
| Workday • Nov. 13–14 | Reported disaster-recovery maintenance/testing connected services unexpectedly to production databases. | A test of recovery infrastructure became an operational hazard. |
| JPMorgan Chase • Nov. 16 | Company attributed transaction disruption to a software bug in on-premises hardware systems. | Evidence of a software-related internal failure; no public AI provenance determination. |
| United Airlines • Nov. 16 | Technology disruption to departing flights; reporting cites a weight-and-balance system issue. | Separate airline operational event; no demonstrated link to the FAA outage. |
| Apple • Nov. 17 | Company cited an internal update affecting some services. | Compatible with a change-related failure, but detailed public root cause remains limited. |
| NSA network • Nov. 17 | Reported degradation during scheduled maintenance, with patching cited in coverage. | An internal maintenance attribution; details remain limited and not independently proven as an AI-code defect. |

Interpretation note: some details reflect preliminary company statements or secondary reporting rather than completed technical postmortems. Neither timing nor simultaneity is evidence of coordination. The FAA expressly distinguishes routine router replacement from its broader modernization program.

### Reading the table's right-hand column
The right-hand column is where the author's discipline shows. The FAA row is a strong legacy-integration and change-control signal, but it is not evidence of AI-generated code or attack. The Microsoft 365 row is a plausible defect interacting with the resilience path, not a proved AI-writing failure. The Apple and NSA rows fit a change-related failure, but public root-cause detail is thin.

### Recovery infrastructure as a hazard
The Workday row reports that disaster-recovery maintenance or testing connected services unexpectedly to production databases. The lesson is that a test of recovery infrastructure became an operational hazard in its own right.

> 🔎 Added context: Disaster recovery (DR) is the set of procedures and infrastructure used to restore service after a major failure, often through a replica or backup site.

### Root-cause attribution under incomplete evidence
Several rows rest on company statements or press coverage, not completed postmortems. The author treats that gap as a reason for caution, not as proof either way. A coincidence of timing does not show coordination, and an official explanation does not exempt the failures from scrutiny.

## Is 'upgrades on aging systems' a plausible explanation? Absolutely. Is it sufficient? No

The author identifies four distinct hazards that can produce the same outage.

### Compatibility failure
A new component can behave in a standards-compliant way that still overwhelms old equipment, or expose assumptions that were never documented. The author notes that a router replacement, configuration change, protocol transition or firmware update can be more consequential than a new application feature.

### Latent defects activated by load
Code that works under ordinary conditions can fail during traffic spikes, failover, retries, network partitions or unusual data combinations. The defect may be months old while the triggering event is new.

### Broken resilience mechanisms
Disaster-recovery tests, replication, backup services and automated failover can cause a cascade themselves when they share dependencies, credentials, databases or management planes with production.

### Change coordination failure
One supplier's upgrade can affect hundreds of downstream organizations. Individually approved changes may be unsafe in combination, and a test of one component is not a test of the whole operating environment.

> ❌ **Anti-pattern — component sign-off as system proof:** each change is approved on the strength of its own tests, and the combination is never exercised. **Why people do it:** each change passes its own review, so it looks safe in isolation. **Consequence:** approved changes interact in ways no single review saw, and the failure appears only at the level of the whole system. **Fix:** test the combined environment, including the interfaces between vendors and legacy components.

### The FAA case
The FAA said its legacy network became unstable amid [approximately 1,000 connection attempts every four to five seconds](https://www.faa.gov/newsroom/nationwide-ground-stop-questions-and-answers). The instability affected 17 of 22 en-route centers. Operations stabilized after sites were isolated and a router broadcasting function was disabled as a precaution. The author reads this as a network-wide integration and containment issue that deserves a full technical postmortem. It does not, by itself, establish whether a source-code bug was present.

> 🔎 Added context: En-route centers are the FAA facilities that manage aircraft in the airspace between departure and arrival terminal areas.

### Old is not the same as unmanaged
Some decades-old platforms are highly reliable because their change discipline and operational behavior are well understood. A brand-new system can be fragile if its dependencies, failure modes and release procedures are poorly governed. Age is a risk factor, not a complete root-cause diagnosis.

## Where AI coding enters the risk equation

AI programming assistants can write functions, refactor code, propose patches, generate infrastructure-as-code, configure pipelines and draft tests. They are useful accelerators, but the article's concern lies in how their output meets a real enterprise environment.

### Productivity is not reliability
A [randomized field study of 4,867 developers across three companies](https://pubsonline.informs.org/doi/10.1287/mnsc.2025.00535) found approximately 26% more completed tasks for developers assigned coding-assistant access. The author treats that as productivity evidence only. It is not proof of superior security or reliability.

### Plausible changes that fail in a specific environment
The danger is not that every AI-generated line is worse than human code. A convincing, compilable and superficially correct change can hide security or operational defects that appear only when it is integrated into a specific environment. AI models do not automatically know which legacy interfaces are undocumented, which safeguards were added after an earlier incident, or how a failure in one plant, network, bank or control center propagates to another.

> ❌ **Anti-pattern — compiling as evidence of correctness:** treating a change that builds and looks right as a change that is safe to deploy. **Why people do it:** clean output is fast to accept and hard to question line by line. **Consequence:** environment-specific defects reach production undetected. **Fix:** integrate and test in the target environment, with human review and independent security verification.

### Guardrails and the model's default output
AI tools can be instructed to follow secure coding practices and checked with security tools. The author stresses that the model's default output is not the same as compliance with NIST guidance, an organization's threat model or its exact operational controls. Guardrails, contextual specifications, secure libraries, human review and independent security verification make a measurable difference.

### Production speed without verification capacity
The author calls the most troubling organizational temptation the use of AI to accelerate production while the testing organization, change board, performance laboratory and incident-response capacity stay essentially unchanged. That changes the economics of producing software but not necessarily the economics of software reliability.

> ❌ **Anti-pattern — accelerating production alone:** adding AI-driven generation while verification, change approval and incident capacity stay fixed. **Why people do it:** the gain in output is visible and immediate, while the cost appears later as failures. **Consequence:** the system accepts more change than it can verify, and reliability does not improve with output. **Fix:** scale verification and change governance with the rate of generated change, or accept the risk explicitly.

## What happened to good old-fashioned software testing?

Software engineering once held that writing the program was only the beginning. Someone had to prove, under demanding conditions, that the program did what it should, did not do what it was forbidden to do, survived abnormal inputs and did not compromise other systems. Humans were imperfect at this, but independent challenge, explicit acceptance criteria, controlled configuration and sign-off were central safeguards.

### Independent judgment in testing
Modern automated testing is indispensable, and human-led testing is not a nostalgic substitute for it. Human-led testing is the independent judgment that decides what must be tested, what failure means and what risk is unacceptable. AI can help create tests, but it must not become the sole author, executor and judge of the same release, particularly in safety-critical environments.

> ❌ **Anti-pattern — AI as sole author, executor and judge:** one AI-driven process writes the tests, runs them and decides the release is ready. **Why people do it:** it is the cheapest path to a green pipeline. **Consequence:** no one independent of the change ever challenges its assumptions. **Fix:** keep an independent party who sets acceptance criteria and holds sign-off authority.

### The assurance stack that critical systems still need
The author lists the layers that critical systems still need:

> 📋 **Checklist — The assurance stack that critical systems still need**
> - [ ] **Requirements and hazard analysis:** define business, safety, cybersecurity and continuity conditions before building the change; explicitly enumerate unacceptable outcomes.
> - [ ] **Independent design and code review:** knowledgeable engineers examine architecture, assumptions, dependencies, data flows, privileged operations and interactions with older components.
> - [ ] **Unit, integration, contract and regression testing:** verify not merely an individual function but interfaces, historical behavior, identity and authorization rules, and cross-vendor compatibility.
> - [ ] **Security testing:** static analysis, dependency and software-supply-chain checks, secrets scanning, dynamic application testing, adversarial testing and review of vulnerability remediation.
> - [ ] **Failure-oriented testing:** stress, soak, fault injection, packet storms, failover, split-brain conditions, malformed input, partial connectivity and recoverability; test performance at realistic peak traffic.
> - [ ] **Release engineering:** representative staging environments, frozen approved artifacts, independent deployment authorization, canary rollout, real-time monitoring, explicit stop conditions and tested rollback.
> - [ ] **Operational learning:** blameless but accountable root-cause analysis, defect escape analysis, independent retesting of fixes and incorporation of lessons into future release gates.

> 🔎 Added context: Split-brain is a failure in which partitioned parts of a system each believe they are the authoritative copy, so they accept conflicting changes.

### Interface and load testing for legacy infrastructure
For legacy infrastructure, interface and load testing may matter more than the code generator. A software patch can be technically secure yet operationally destructive, and a router can behave exactly as configured and still be incompatible with a legacy system. Neither static code analysis nor unit-test pass rates establish national-scale resilience.

> ❌ **Anti-pattern — passing tests as resilience evidence:** treating a high unit-test pass rate or a clean static analysis as proof the system will survive real conditions. **Why people do it:** these signals are automatic and easy to report. **Consequence:** failures in interfaces, load and legacy interaction stay invisible until production. **Fix:** add interface, load and failure-oriented tests that exercise the real environment.

The section closes with the author's plan. In [Part 2 of this two-part series](https://www.cio.com/article/4258003/when-the-fix-becomes-the-failure-part-2-an-integrity-compact-for-ai-era-modernization.html), the author outlines a way forward, including ten requirements for any critical infrastructure operator, major bank, national-scale technology provider or agency deploying high-impact changes.

## 🧠 Mental models
### Change velocity versus verification capacity
**The model:** Risk rises when change arrives faster than it can be verified, and the most dangerous failures come from combinations of changes that each passed on their own.
**How to apply it:** Before expanding generation of code or configuration, compare the throughput of review, testing and release gates with the rate of change they must absorb.

### Age is a risk factor, not a diagnosis
**The model:** An old system can be highly reliable and a new one fragile; age says something about exposure but not about cause.
**How to apply it:** Before blaming a failure on age, ask what its dependencies, failure modes and release procedures are, and whether they were governed.

### A component test is not a system test
**The model:** A component can pass every test and still be destructive in the environment it joins, and a secure patch can be operationally harmful.
**How to apply it:** Test interfaces, load and combinations of changes across vendors and legacy components, not only the component itself.

## 🔑 Key takeaways
- A failed upgrade is a change that got past, or around, the controls. The author's question is why those controls allowed the failure to spread.
- Four distinct hazards (compatibility failure, latent defects activated by load, broken resilience mechanisms and change coordination failure) can each produce the same outage.
- In the FAA case, about 1,000 connection attempts every four to five seconds destabilized 17 of 22 en-route centers, and operations stabilized after sites were isolated and a router broadcasting function was disabled.
- The 4,867-developer field study found approximately 26% more completed tasks. The author treats that as productivity evidence, not proof of security or reliability.
- Accelerating production while the testing organization, change board and incident capacity stay unchanged alters the economics of output, not necessarily the economics of reliability.
- Neither static code analysis nor unit-test pass rates establish national-scale resilience; for legacy infrastructure, interface and load testing may matter more.
- The remedy is to restore independent engineering assurance, end-to-end testing, controlled deployment and economic accountability for failures, not to ban AI or preserve obsolete technology.

## 🏛️ For Kenji
This is my interpretation, not the author's. In an architect's work, the four hazards map directly onto architecture reviews: shared dependencies between recovery paths and production, supplier changes with wide blast radius, and interfaces to undocumented legacy components. The open question is whether your governance has an independent verifier with authority to stop a release, and whether that verifier's capacity grows with the rate of AI-assisted change.

## 📚 Reading plan
### From the article
- [FAA nationwide ground stop questions and answers](https://www.faa.gov/newsroom/nationwide-ground-stop-questions-and-answers) — the primary FAA account of the legacy network instability and its containment.
- [Reuters report on tech outages and system upgrades](https://www.reuters.com/business/finance/us-intelligence-chief-predicts-more-tech-outages-systems-undergo-upgrades-2026-11-22/) — the official explanation the author accepts as plausible but insufficient.
- [Cloud Security Alliance research note on the November outage cluster](https://labs.cloudsecurityalliance.org/research/csa-research-note-november-outage-cluster-correlated-fragili/) — the incident analysis behind the table and its open questions.
- [Dagstuhl ESEM 2026 paper](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESEM.2026.93) — one of the studies showing favorable or no-difference AI outcomes.
- [Randomized field study of 4,867 developers](https://pubsonline.informs.org/doi/10.1287/mnsc.2025.00535) — the source of the 26% task-completion figure.
- [Part 2 of this two-part series](https://www.cio.com/article/4258003/when-the-fix-becomes-the-failure-part-2-an-integrity-compact-for-ai-era-modernization.html) — the ten requirements for operators deploying high-impact changes.

### To go further
- NIST secure software development guidance — the article cites NIST without a link and uses it as the benchmark for secure AI-assisted coding.
- Fault injection and chaos experiments on legacy-integrated systems — a practical way to test the failure-oriented items in the assurance stack.

## 🔗 Concepts
- [Correlated failure](/concepts/backend-systems/correlated-failure.md)
- [Cascading failure](/concepts/backend-systems/cascading-failure.md)
- [Blast radius](/concepts/software-engineering/blast-radius.md)
- [Canary / blue-green deploy](/concepts/software-engineering/canary-deploy.md)
- [Software testing](/concepts/software-engineering/software-testing.md)
- [Verification tax](/concepts/software-engineering/verification-tax.md)
- [Latent defect](/concepts/software-engineering/latent-defect.md)
