---
type: Article Summary
title: Accelerating Meta’s Migration to Post-Quantum Cryptography
description: Meta argues that recent AI-assisted cryptanalysis justifies accelerating migration to hybrid post-quantum cryptography,
  covering authentication as well as encryption.
resource: https://engineering.fb.com/2026/12/21/security/accelerating-metas-migration-to-post-quantum-cryptography/
tags:
- security
- security-foundations
- post-quantum-cryptography
- encryption
- cryptographic-agility
- authentication-authorization
- store-now-decrypt-later
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-26T06:47:00-03:00'
sources:
- resource: https://engineering.fb.com/2026/12/21/security/accelerating-metas-migration-to-post-quantum-cryptography/
  title: Accelerating Meta’s Migration to Post-Quantum Cryptography
  author: Rafael Misoczki, Forrest Mertens
status: stable
source_url: https://engineering.fb.com/2026/12/21/security/accelerating-metas-migration-to-post-quantum-cryptography/
source: Meta Engineering
source_type: blog
published: '2026-12-21'
domain: security
subdomain: security-foundations
concepts:
- post-quantum-cryptography
- encryption
- cryptographic-agility
- authentication-authorization
- store-now-decrypt-later
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/442baf74172d81899330e00c1e2a9a20
---

# Accelerating Meta’s Migration to Post-Quantum Cryptography

## 🎯 Core thesis
Meta is accelerating its move from classical-only public-key cryptography to vetted post-quantum protection, bringing authentication forward alongside encryption, with its planned mitigations complete by the end of 2027.

## 🧭 Why the author wrote it
Meta started post-quantum work years ago, but recent AI-assisted cryptanalysis has reduced the security margin of deployed standard algorithms, which the authors read as a reason to revisit how much time migration is allowed to take. If the thesis is right, a distant quantum milestone can no longer be the only trigger for action, and signatures and trust systems must move on the same schedule as encryption.

## Opening summary
The article opens with a short list of points that has no heading. Meta is accelerating its transition from classical-only public-key cryptography to vetted post-quantum protection. Planned mitigations should be complete by the end of 2027, with critical systems and products addressed immediately. Some work is already live: the connection between the WhatsApp apps and messaging servers uses hybrid post-quantum protection at the transport layer. Moving faster also means handling authentication alongside encryption, preventing new classical-only dependencies, and testing the complete security path with product and infrastructure partners across Meta.

### Post-quantum cryptography (PQC)
Public-key cryptography does two jobs: it helps establish the secrets used to encrypt data, and it helps verify identities and signatures. Post-quantum cryptography is the family of algorithms designed to keep both jobs safe against a sufficiently capable quantum computer. The article describes such a computer as something suspected for the future, not something that exists today. Meta's direction is to use NIST-standardized PQC through reviewed hybrid implementations. The summary's word "vetted" matters: the goal is an algorithm that has been reviewed, not simply a newer one.

### Hybrid protection
A hybrid combines a classical algorithm with a post-quantum one, so protection can survive while at least one component remains secure against the attacker. Meta's WhatsApp transport connection is the worked example, and the article says rollout has also begun inside WhatsApp's end-to-end encryption. The term recurs through the whole article, so its meaning should be fixed here. The article's preference is for hybrids to be deployed, with a single post-quantum algorithm used on its own only where a hybrid cannot be supported.

### Classical-only dependencies
A classical-only dependency is anything that still relies solely on classical public-key algorithms. The article names preventing new ones as one of the three things that make faster migration possible. The article's migration plan is about retiring the classical-only paths that already exist, and preventing new ones keeps that list from growing.

## Why We Are Accelerating
The article gives two triggers. The first is the long-standing concern that a sufficiently capable quantum computer might one day break the classical public-key algorithms that do the two jobs above, which is why Meta began PQC work years ago. The second is more recent: AI labs have made progress on understanding the compute cost of breaking these systems. The author is careful about what this means. In the article's words, "While this doesn't mean such strategies can currently break encryption," the two developments together are a reason to revisit how much time to allow for migration, rather than treating a distant quantum milestone as the only trigger for action.

### Public-key cryptography
Public-key cryptography uses a key pair, so that the public half can be shared while the private half stays secret. In the article's framing it has two roles, both at risk from a future quantum computer: setting up the secrets for encryption, and verifying identities and signatures. Because both roles matter, the article argues that encryption alone is not enough, as its later sections on authentication explain.
> 🔎 Added context: The key-pair description is general background, not a claim from the article.

### AI-assisted cryptanalysis
> 🔎 Added context: Cryptanalysis is the study of how to break cryptographic systems. Its results bear on how much security margin an algorithm retains.

The article reports that AI labs have made significant progress in understanding the compute cost of breaking these systems, which reduces the security margin of deployed standard cryptographic algorithms. Responses cited by the author point in the same direction. The joint statement from ONCD, NSA and CISA says these issues "do not present an immediate and widespread threat to that cryptography." The joint Anthropic-OpenAI statement acknowledges discoveries affecting "some cryptography currently in use" and calls for faster modernization. The independent CIRG assessment of Anthropic's lattice research finds the reported quantum attack impractical at current ML-KEM and ML-DSA parameters, and it recommends continuing migration.

> ❌ **Anti-pattern — a distant quantum milestone as the only trigger:** scheduling cryptographic migration only around the arrival of a capable quantum computer. **Why people do it:** the article does not say; it presents the milestone as the standing default. **Consequence:** the timetable does not respond when the security margin of current algorithms moves. **Fix:** revisit how much time migration is allowed as new evidence arrives, and start the work now.

### NIST-standardized PQC
Meta's migration uses NIST-standardized post-quantum algorithms, delivered as reviewed hybrid implementations. The article names two of them: ML-KEM, which helps establish encryption keys, and ML-DSA, which provides digital signatures. The article's point is that the direction did not change; what changed is the pace.

## Encryption and Authentication Both Need Attention
Encryption has been the priority until now. The reason is that an attacker can collect encrypted traffic today and try to decrypt it later. The article also states that this exposure cannot be undone just by upgrading the system after the data has been recorded. The recent developments, however, show that authentication needs immediate work as well.

### Store now, decrypt later (SNDL)
SNDL is an attack in which an adversary records encrypted traffic now and decrypts it when a future capability allows. The threat is about data that already exists. A system upgrade in the future does not reach traffic that was captured before it. This is why the article ranks encryption first. SNDL applies to any data whose confidentiality must last longer than the classical algorithms protecting it.

> ❌ **Anti-pattern — upgrading after the fact:** assuming that moving the system to new cryptography later will protect data already recorded under the old algorithms. **Why people do it:** the article does not say; it is implied by treating migration as a future event. **Consequence:** traffic captured before the upgrade remains exposed, and the article states that this cannot be undone. **Fix:** move the encryption paths to hybrid protection early, since recorded data cannot be protected retroactively.

### Authentication: certificates, credentials and software signatures
Authentication decides whom a system trusts and which actions or updates it accepts. It is carried by certificates, credentials and software signatures. The article's central point is that protecting the exchange of an encryption key does not protect the identity at the other end. A hybrid encrypted connection can still rely on a classical-only certificate, so the channel is protected but the peer's identity is not.

> ❌ **Anti-pattern — securing the key exchange and stopping there:** treating an encrypted connection as fully protected once its key exchange is hybrid. **Why people do it:** the article does not say; the encryption layer is the part it names as the existing priority. **Consequence:** the identity at the other end still rests on classical-only trust. **Fix:** bring signature and trust-system migration forward alongside encryption, as the article's plan does.

### Trust anchors on long-lived hardware
A trust anchor embedded in a device can be much harder to change than a library in a service. The article gives long-lived hardware particular attention for that reason. Certificate authorities, hardware-backed signing, software delivery and recovery mechanisms all share dependencies, and the article says those must be addressed early.

## Why Hybrids and Agility Remain Central
Hybrids help withstand a weakening of one algorithm, and agility helps act on it. The article describes a reviewed hybrid as one that combines classical and post-quantum algorithms so that protection survives while at least one component stays secure. For composite signatures, both components must be verified. Where a use case cannot support a hybrid, the article says a post-quantum algorithm used on its own can be the right path, and that this may be the case for some PKI deployments.

### Cryptographic agility
Cryptographic agility means designing systems so that algorithms can change without rebuilding the entire application. The article lists the enablers: shared APIs, versioned formats, compatible consumers and managed key rotation. This flexibility also lets Meta adopt algorithms built on different mathematical foundations.

### HQC and SLH-DSA
The article names two further schemes. HQC is a non-lattice key-establishment scheme selected by NIST for ongoing standardization. SLH-DSA is a standardized hash-based signature scheme.
> 🔎 Added context: A hash-based signature scheme gets its security from the properties of hash functions, which differs from the lattice problems underlying ML-DSA.

## What Makes a Faster Migration Possible
The article says that several years of work by the cryptography, developer infrastructure and product teams made migration practical at Meta's scale. The stated outcome is that teams can find what needs to change, adopt a reviewed implementation, and see whether the new protection is actually in use.

### PQC inventory
The PQC inventory scans the codebase daily for new uses of RSA and elliptic-curve cryptography. It turns actionable findings into migration tasks for the owning teams. Each task points to the code that needs to change and, where a managed replacement exists, explains how to switch to a vetted hybrid. The inventory shows where cryptography appears in code, while the cryptographic monitoring reported in Meta's 2024 post shows how it is used in production. Together they show what still needs to migrate.

### Post-quantum defaults for new keys
When teams create a new asymmetric key for public-key encryption or signing in the internal key store, the standard setup now selects a reviewed hybrid by default. Teams do not have to opt in or choose an algorithm themselves.

### Hardening systems that cannot switch yet
Some systems cannot switch to hybrid PQC immediately, for example a browser, hardware module or partner service that does not yet support the replacement. Where it makes sense, Meta moves those systems from smaller elliptic curves such as P-256 to larger ones such as P-384. That raises the compute cost of known classical attacks, but the article says it is not considered a long-term solution.

> ❌ **Anti-pattern — larger classical curves as the end state:** moving from P-256 to P-384 and treating the system as protected. **Why people do it:** the article does not say; it is a practical step for systems that cannot yet adopt hybrid PQC. **Consequence:** the cost of known classical attacks rises, but the article does not consider this a long-term solution. **Fix:** use the larger curve only where hybrid PQC is not yet possible, and move to a hybrid once the replacement is supported.

### Algorithm changes during key rotation
For supported uses, teams can switch algorithms through the same workflow they use to rotate a key, rather than building a separate rollout. They can try the new key on selected callers before switching everyone over.

### Guidance in coding agents and code review
AI-assisted coding agents are equipped with PQC guidance while they develop new systems. Code reviewers flag new classical-only public-key cryptography when a change is submitted for review. They point engineers to managed hybrid alternatives and, where applicable, suggest code changes and explain how to make the switch.

> ❌ **Anti-pattern — new classical-only public-key code:** introducing fresh classical public-key cryptography into a new system. **Why people do it:** the article does not say why. **Consequence:** the article treats such dependencies as something to prevent, because each one adds migration work later. **Fix:** write the new code against a managed hybrid, which coding agents and reviewers are set up to suggest.

### Hybrid protection already in production
Meta has reviewed the classical public-key cryptography in use and set a phased migration plan based on exploitation risk, irreversible harm and dependencies. Teams are now upgrading the services that encrypt, decrypt, sign or verify with those keys, so they can adopt vetted hybrid protection and retire the classical-only paths it replaces. The WhatsApp messaging connection is already hybrid at the transport layer. The rollout of hybrid end-to-end encryption starts with one-to-one messages on mobile and web, with more surfaces and platforms to follow in the first half of 2027.

## A Long-Term Model to Protect Our Services
The article calls enabling PQC only the first milestone in a phased approach to protecting Meta's systems and services. It also notes that Meta is only part of the digital infrastructure that supports modern life.

### Phased protection
The article bases its phased migration plan on exploitation risk, irreversible harm and dependencies. It does not list the contents of each phase, and it presents the approach as a long-term model rather than a one-time project.

### Standards bodies and industry partners
Meta will keep working with standards bodies and industry partners to unblock adoption and make hybrid post-quantum protection easier to deploy. One example is its work with the Linux Foundation's Post-Quantum Cryptography Alliance (PQCA), which Meta has sponsored since 2024.

## 🧠 Mental models

### Hybrid as insurance against one algorithm weakening
**The model:** Hybrids help us withstand a weakening of one algorithm, because protection survives while at least one component remains secure.
**How to apply:** For new protections, combine a classical and a post-quantum algorithm, and verify both components of composite signatures.

### Agility as the ability to act
**The model:** Agility helps us act on a weakening, because algorithms can change without rebuilding the entire application.
**How to apply:** Build shared APIs, versioned formats, compatible consumers and managed key rotation so the algorithm can be swapped when needed.

### Key exchange is not identity
**The model:** Protecting an encryption key exchange does not automatically protect the identity at the other end.
**How to apply:** Review certificates, credentials and signing keys with the same urgency as the encryption path, and give long-lived hardware trust anchors particular attention because they are harder to change.

## 🔑 Key takeaways
- Meta's direction is unchanged: NIST-standardized PQC through reviewed hybrid implementations, with ML-KEM for establishing keys and ML-DSA for signatures.
- Authentication moves forward with encryption because a hybrid encrypted connection can still rely on a classical-only certificate.
- Store now, decrypt later means traffic recorded today can be decrypted later, and the article states that upgrading afterward cannot undo that exposure.
- Cryptographic agility, through shared APIs, versioned formats and managed key rotation, is what lets an algorithm change without rebuilding applications.
- Meta's migration tooling combines a daily PQC inventory, post-quantum defaults for new keys, rotation-based algorithm switches and coding-agent and review guidance.
- Moving P-256 to P-384 raises the cost of known classical attacks, but the article does not consider it a long-term solution.
- An independent CIRG assessment finds the reported quantum attack impractical at current ML-KEM and ML-DSA parameters and still recommends continuing migration.

## 🏛️ For Kenji
*This is an interpretation, not the author's.* For an architect, the authentication point turns trust anchors (certificates, signing keys, device roots and recovery paths) into an inventory and governance problem as much as a cryptography one. The question it raises: which of your long-lived trust anchors would take longest to replace if one algorithm were weakened?

## 📚 Reading plan

### From the article
- [post-quantum cryptography (PQC) migration work](https://engineering.fb.com/2026/04/16/security/post-quantum-cryptography-migration-at-meta-framework-lessons-and-takeaways/) — Meta's earlier framework and lessons that this acceleration builds on.
- [began working on PQC years ago](https://engineering.fb.com/2024/05/22/security/post-quantum-readiness-tls-pqr-meta/) — the 2024 post on Meta's post-quantum readiness work for TLS.
- [joint statement from ONCD, NSA, and CISA](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/) — the government response on recent cryptographic advances.
- [joint industry statement](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography) — the industry call to accept the need to accelerate PQC migration.
- [joint Anthropic-OpenAI statement](https://openai.com/index/joint-statement-recent-advances-cryptography/) — acknowledges discoveries affecting some cryptography in use.
- [NIST-standardized PQC](https://csrc.nist.gov/projects/post-quantum-cryptography) — the standards Meta's migration is built on.
- [independent CIRG assessment of Anthropic's lattice research](https://cirg.org/statements/1/) — finds the reported attack impractical at current ML-KEM and ML-DSA parameters.
- [cryptographic monitoring](https://engineering.fb.com/2024/11/12/security/how-meta-built-large-scale-cryptographic-monitoring/) — how Meta monitors how cryptography is used in production.
- [Linux Foundation's Post-Quantum Cryptography Alliance (PQCA)](https://pqca.org/) — the alliance Meta has sponsored since 2024.

### To go further
- Cryptographic agility design — how shared APIs, versioned formats and managed key rotation make algorithm changes routine.
- Store-now-decrypt-later threat modelling — why data's required confidentiality lifetime matters when planning migration.
- NIST post-quantum standardization (ML-KEM, ML-DSA, HQC, SLH-DSA) — the algorithm families the article names and their different mathematical foundations.

## 🔗 Concepts
- [Post-quantum cryptography](/concepts/security/post-quantum-cryptography.md)
- [Encryption](/concepts/security/encryption.md)
- [Cryptographic agility](/concepts/security/cryptographic-agility.md)
- [Authentication vs authorization](/concepts/security/authentication-authorization.md)
- [Store now, decrypt later](/concepts/security/store-now-decrypt-later.md)
