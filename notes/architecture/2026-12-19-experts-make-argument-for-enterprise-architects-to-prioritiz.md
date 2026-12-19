---
type: Article Summary
title: Experts Make Argument for Enterprise Architects to Prioritize Cryptographic Agility
description: Enterprise architects should design for cryptographic agility, so replacing encryption algorithms does not require
  redesigning dependent systems.
resource: https://www.architectureandgovernance.com/applications-technology/experts-make-argument-for-enterprise-architects-to-prioritize-cryptographic-agility/
tags:
- architecture
- technology-architecture
- architecture-options
- quality-attributes
- software-architecture
- encryption
- authentication-authorization
- cryptographic-agility
- post-quantum-cryptography
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-19T06:47:00-03:00'
sources:
- resource: https://www.architectureandgovernance.com/applications-technology/experts-make-argument-for-enterprise-architects-to-prioritize-cryptographic-agility/
  title: Experts Make Argument for Enterprise Architects to Prioritize Cryptographic Agility
  author: Holt Hackney
status: stable
source_url: https://www.architectureandgovernance.com/applications-technology/experts-make-argument-for-enterprise-architects-to-prioritize-cryptographic-agility/
source: Architecture & Governance Magazine
source_type: blog
published: '2026-12-15'
domain: architecture
subdomain: technology-architecture
concepts:
- architecture-options
- quality-attributes
- software-architecture
- encryption
- authentication-authorization
- cryptographic-agility
- post-quantum-cryptography
selected_by: architecture
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/43bbaf74172d81b7b9d0dd58efeffc41
---

## 🎯 Core thesis
Enterprise architects should build [cryptographic agility](/concepts/security/cryptographic-agility.md) into their systems, so that [encryption](/concepts/security/encryption.md) algorithms can be replaced without redesigning the systems that depend on them, because post-quantum migration will not be a one-time event.

## 🧭 Why the author wrote it
A call by the U.S. National Security Agency for a faster move to [post-quantum cryptography](/concepts/security/post-quantum-cryptography.md) exposes a problem for enterprise architects: how to adapt technology environments to changing cyber threats without replacing infrastructure at large scale. If the thesis is right, post-quantum work stops being an isolated security project and becomes a question for architecture, procurement and roadmaps.

## Opening: the NSA call and cryptographic agility
The article opens with the NSA's push for quicker post-quantum transition and with cryptography researchers at Monash University, who say recent advances in artificial intelligence and quantum computing make cybersecurity modernization more urgent and make flexible technology architectures more necessary. Their central recommendation is cryptographic agility. The researchers belong to Monash's Post-Quantum Cryptography team, which has contributed to standards developed by the U.S. National Institute of Standards and Technology (NIST).

### Cryptographic agility
Cryptographic agility is the ability to replace encryption algorithms and other cryptographic mechanisms without fundamentally redesigning the systems that use them. It is a property of the architecture, not of a particular algorithm. A system with agility can swap one cryptosystem for another when a weakness is found or a new standard arrives. A system without it must be rebuilt for each change, which is why the authors treat agility as the real goal rather than adopting one new standard.

### Post-quantum cryptography
> 🔎 Added context: Post-quantum cryptography refers to encryption methods designed to resist attacks from sufficiently capable quantum computers. The article names NIST-recommended standards as the baseline organizations should adopt.

## AI Introduces Greater Urgency
Quantum computing has long been seen as a threat to conventional encryption. The article's new point is that advances in AI add another variable to cybersecurity planning.

### AI-accelerated cryptanalysis
> 🔎 Added context: Cryptanalysis is the study of breaking or weakening encryption.

Muhammed Esgin, a researcher at Monash, says AI is speeding up research into the weaknesses of cryptographic systems. His consequence is that organizations may have to change cryptosystems quickly in future, which is the reason to build agility now. Ron Steinfeld, also at Monash, points to improvements in AI models' mathematical reasoning as a factor that makes cryptanalytic breakthroughs more likely. Steinfeld recommends adopting NIST-recommended post-quantum standards while ensuring that systems can accommodate later changes. He puts it directly: organizations should allow for cryptographic agility, meaning fast replacement with alternative cryptosystems. The article notes that this recommendation reaches beyond security into application dependencies, infrastructure modernization, procurement and long-term maintainability.

## Addressing the Risks of Legacy Architecture
Amin Sakzad, an associate professor at Monash, says conventional public-key mechanisms, including RSA encryption, are vulnerable to sufficiently advanced quantum computers.

### Public-key cryptography and RSA
Public-key cryptography uses a pair of keys, one public and one private, to protect data and to establish trust between parties. RSA is the example the article names. Because these mechanisms underpin much of today's secure communication, a break in them affects many systems at once. The article treats them as the exposed element that architects must be able to replace.

### Harvest now, decrypt later
This is an attack pattern in which sensitive encrypted data is collected today with the expectation that future advances will make it readable. The risk is therefore present before any quantum computer exists. Data with a long confidentiality lifetime is most exposed, because it is stolen now and read later.

### Authentication and trust
Another concern the article raises is the possible compromise of digital authentication and trust mechanisms. Esgin notes that authentication controls access to enterprise systems and also validates the software installed on devices. A weakness here affects who and what can be trusted, not only what is secret.

### Hardware and legacy integration
The article says the challenge is greatest when cryptography is embedded in hardware or tightly integrated into legacy applications. Sakzad warns that buying hardware without adequate quantum-resistant protection could create long-term vulnerabilities and eventually require costly replacement.

> ❌ **Anti-pattern — buying unprotected hardware:** purchasing devices with cryptography fixed in hardware and no quantum-resistant protection. **Why people do it:** the purchase is judged on today's requirements and unit cost. **Consequence:** the vulnerability persists for the device's whole life, and replacement becomes the only fix. **Fix:** make quantum-resistant requirements part of the procurement criteria.

### Enterprise-wide, not isolated
The article's conclusion for architecture teams is that post-quantum work should not be treated as an isolated security initiative but as an enterprise-wide architectural challenge. The article lists five priorities that follow from the legacy risks:

> 📋 **Checklist — Enterprise architecture priorities for cryptographic change**
> - [ ] Identifying cryptographic dependencies across applications, infrastructure and third-party services.
> - [ ] Evaluating the ability of legacy systems to accommodate alternative cryptographic algorithms.
> - [ ] Incorporating quantum-resistant requirements into technology procurement.
> - [ ] Ensuring infrastructure has sufficient processing power, memory and capacity to support future cryptographic standards.
> - [ ] Developing modernization roadmaps that account for the complexity of cryptographic migration.

> ❌ **Anti-pattern — isolated security initiative:** handling post-quantum work as a project owned only by the security team. **Why people do it:** the threat looks like a security problem. **Consequence:** application, hardware and procurement dependencies stay hidden, so migration is costly and late. **Fix:** treat it as an architecture-wide program covering applications, infrastructure, procurement and roadmaps.

## Establishing a Governance Framework for Migration
The article reports that the Australian Signals Directorate recommends preparing a transition plan by the end of 2026 and moving away from traditional public-key cryptography by the end of 2030. Esgin warns against reading recent developments as proof of an immediate threat: no public information suggests an immediate threat to currently deployed systems. He does add that a full transition could take years, depending on the size and complexity of the organization's digital environment.

### Governance before urgency
The timeline argues for building cryptographic modernization into governance, investment planning and technology roadmaps before an urgent migration is forced on the organization.

> ❌ **Anti-pattern — deferring until urgent:** waiting for a clear threat before planning migration. **Why people do it:** the current threat is not immediate and budgets are finite. **Consequence:** a migration that could take years must then be done under pressure. **Fix:** plan the transition now, with milestones tied to the regulator's dates.

### Hybrid cryptographic approaches
Organizations may also need hybrid approaches that combine mechanisms built on different mathematical assumptions. This is especially relevant where rapid replacement of existing systems is impractical. The article presents hybrids as a possible option rather than a required one.

## Designing for Continuous Change
The article's most significant implication is that moving to post-quantum cryptography should not be a one-time modernization. AI will keep accelerating research and new standards will keep appearing, so organizations may face more transitions over the operational life of their technology assets. The architectural objective is therefore to reduce the cost, complexity and operational risk of replacing cryptography, not merely to adopt stronger encryption.

### Migration as a one-time exercise
> ❌ **Anti-pattern — one-time migration:** treating the move to post-quantum cryptography as the end of the work. **Why people do it:** a finished migration project is easy to report and fund. **Consequence:** the next standard or break forces another expensive transition. **Fix:** treat replaceability as a continuing architectural property, funded and reviewed over time.

Sakzad puts it plainly: moving to post-quantum cryptography should not be the only finish line, and being able to change tools in an agile manner should be the real goal in real-world systems. The article closes by saying this distinction helps shape a resilient approach that prioritizes adaptability alongside protection.

## 🧠 Mental models
### Cryptographic agility as a replaceable part
**The model:** Treat each cryptographic mechanism as a replaceable component behind a stable interface, so the algorithm can change without changing the systems that call it.
**How to apply it:** When reviewing a system, ask how long it would take to replace its encryption algorithm and whether that change would force a redesign.

### Migration as a continuing process
**The model:** Cryptographic change is a recurring operating activity rather than a project with an end date.
**How to apply it:** Put cryptographic replacement into the roadmap as a recurring capability, with a budget and an owner, instead of as a single program.

## 🔑 Key takeaways
- The article's central recommendation is cryptographic agility: replacing algorithms without redesigning the systems that depend on them.
- AI is accelerating cryptanalysis research, so organizations may need to change cryptosystems quickly in future.
- "Harvest now, decrypt later" means sensitive data encrypted today can be at risk before any quantum computer exists.
- Hardware and legacy applications with embedded cryptography are the hardest case, and buying unprotected hardware can force costly replacement.
- The Australian Signals Directorate recommends a transition plan by the end of 2026 and moving away from traditional public-key cryptography by the end of 2030.
- A full transition could take years, so governance and investment planning should start before an urgent migration is forced.
- Post-quantum migration is an enterprise-wide architectural challenge, and it should not be treated as one-time or as an isolated security project.

## 🏗️ Architecture lens
| Aspect | In this article |
|---|---|
| TOGAF domains | Application and Technology are the main domains (application dependencies, legacy applications, hardware, processing capacity). Data is touched through sensitive encrypted information at risk from harvest-now attacks. Business is touched only indirectly through governance, investment planning and roadmaps. |
| Scope | Enterprise-wide. The article calls post-quantum work an "enterprise-wide architectural challenge" and addresses enterprise architecture teams. |
| Stakeholders and concerns | Enterprise architecture teams (dependencies, modernization complexity); procurement (quantum-resistant requirements, hardware lifetime cost); security and trust owners (authentication, software validation); governance and investment planners (timelines, funding). |
| Frameworks and notations | None named as an architecture framework. NIST (cryptographic standards) and the Australian Signals Directorate (transition timeline) are named, but they are not architecture notations. |

### Decisions and trade-offs
- **Cryptographic agility versus adopting the NIST standards alone:** the author recommends both, with agility as the architectural property that lets systems change again later. The cost is design effort and abstraction work in systems that do not yet support it.
- **Hybrid cryptographic approaches:** the article suggests combining mechanisms based on different mathematical assumptions where rapid replacement is impractical. The cost is added complexity, which the article does not quantify.
- **Quantum-resistant requirements in procurement versus buying hardware as is:** the author recommends requiring them. The cost is a higher purchase requirement now, set against the costly replacement the article warns of later.
- **Start governance and roadmaps now versus wait for urgency:** the author recommends starting before urgency forces the work. The cost is investment before a threat is immediate, which Esgin says the public evidence does not yet show.

### Foundations it rests on
- [Enterprise Architecture](/foundations/enterprise-architecture.md) — the article applies enterprise-scope thinking to a security topic, which stretches the foundation's focus on strategy and change.
- [Architecture](/foundations/architecture.md) — the article's view of agility as a property of design and evolution matches the foundation's "principles of its design and evolution".
- [Architecture Domain](/foundations/architecture-domain.md) — the article's concerns map onto the Application and Technology domains.
- [Application Architecture](/foundations/application-architecture.md) — the article's concern with application dependencies and legacy applications.
- [Technology Architecture](/foundations/technology-architecture.md) — the article's concern with hardware, processing power, memory and capacity.

## 🏛️ For Kenji
> This is your interpretation, not the author's. Cryptographic agility is a design question you can ask in any architecture review: which algorithms are hard-coded, which vendors own the crypto, and what a replacement would cost. Given that today is 19 December 2026, the end-2026 transition-plan milestone is almost here, which may be worth checking against any roadmap you own. Question: how would you show a steering committee the cost of the agility you are asking for?

## 📚 Reading plan
### From the article
- No links are cited in the article body.
### To go further
- NIST post-quantum cryptography standards — the baseline standards the article recommends adopting, and what they specify.
- Crypto-agility as an architecture property — how to design interfaces so algorithms can be swapped.
- Hybrid cryptography — how combining two schemes works and when it is worth the cost.

## 🔗 Concepts
- [Architecture as options](/concepts/architecture/architecture-options.md)
- [Quality attributes and trade-offs](/concepts/architecture/quality-attributes.md)
- [Software architecture](/concepts/architecture/software-architecture.md)
- [Encryption](/concepts/security/encryption.md)
- [Authentication vs authorization](/concepts/security/authentication-authorization.md)
- [Cryptographic agility](/concepts/security/cryptographic-agility.md)
- [Post-quantum cryptography](/concepts/security/post-quantum-cryptography.md)
