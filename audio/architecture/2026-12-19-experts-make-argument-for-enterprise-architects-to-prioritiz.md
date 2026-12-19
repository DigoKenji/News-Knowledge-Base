---
type: Narration
title: Experts Make Argument for Enterprise Architects to Prioritize Cryptographic Agility
description: Audio episode (about 8 minutes) on the note "Experts Make Argument for Enterprise Architects to Prioritize Cryptographic Agility".
narrates: /notes/architecture/2026-12-19-experts-make-argument-for-enterprise-architects-to-prioritiz.md
lang: en
order: 1
est_minutes: 8
style: dialogue
notion_url: https://app.notion.com/p/43bbaf74172d81b7b9d0dd58efeffc41
---
A: {Upbeat, curious, leaning in} Let's talk about encryption, and why an enterprise architect should care about it right now. This episode is based on an article in Architecture and Governance Magazine, by Holt Hackney, published December 15.

B: {Calm, confident, slight smile} The argument is more surprising than it sounds. The authors say architects should prioritize cryptographic agility, which means building systems so their encryption can be swapped out later.

A: {Curious, half-smiling} Swapped out? <short pause> Isn't the goal to pick the strongest encryption and be done?

B: {Patient} The strongest algorithm today may not stay that way. So the real goal is how easily you can change it.

A: {Intrigued, leaning forward} Why the urgency now? Is quantum computing finally here?

B: {Calm, explanatory} The article doesn't claim that. It says the U.S. National Security Agency is pushing for a faster move to post-quantum cryptography, and Monash University researchers add that advances in artificial intelligence and quantum computing make cybersecurity modernization more urgent.

A: {Thoughtful} So the big idea is to design for replaceability, rather than plan one big upgrade?

B: {Calm, confident, natural pauses} Exactly. Cryptographic agility is the ability to replace encryption algorithms and other cryptographic mechanisms without fundamentally redesigning the systems that use them. <short pause> It's a property of the architecture, not of any one algorithm. Such a system can swap one cryptosystem for another |Yeah.| when a weakness appears or a new standard arrives.

A: {Amused} So it's changing the lightbulb without rewiring the house.

B: {Relaxed} Close enough. Without it, every change means a rebuild.

A: {Curious} Walk me through the first main idea. Why does AI change the picture?

B: {Calm, explanatory} Quick detour: encryption scrambles readable data with an algorithm and a key, and decryption reverses it. Cryptanalysis is the study of breaking or weakening encryption. Muhammed Esgin, at Monash, says AI is speeding that research up. His conclusion is that organizations may need to change cryptosystems quickly in future, which is why agility matters now.

A: {Skeptical, half-laughing} How does AI connect to the math?

B: {Patient} Ron Steinfeld, also at Monash, points to AI models' improving mathematical reasoning, which makes cryptanalytic breakthroughs more likely. He recommends adopting the post-quantum standards recommended by the U.S. National Institute of Standards and Technology, NIST, while allowing for later changes.

A: {Thoughtful} So adopt the new standards, but also build for swapping them out?

B: {Calm} Yes. Quick detour: post-quantum cryptography is encryption designed to resist attacks from sufficiently capable quantum computers. The article says this reaches beyond security, into application dependencies, infrastructure, procurement and long-term maintainability. |Mm-hmm.|

A: {Concerned, quieter} Now the legacy risk. Which systems are exposed?

B: {Serious, calm} Amin Sakzad, an associate professor at Monash, says conventional public-key mechanisms, including RSA encryption, are vulnerable to sufficiently advanced quantum computers. <short pause> Quick detour: public-key cryptography uses a public key and a private key to protect data and establish trust. |Oh.| Since these underpin much of today's secure communication, one break hits many systems at once.

A: {Alarmed, half-laughing} That's a lot of systems to fix.

A: {Wary} But doesn't that mean the threat is still in the future?

B: {Calm} Not entirely. Harvest now, decrypt later is an attack where sensitive encrypted data is collected today, in the hope that future advances make it readable. So the risk exists before any quantum computer does. Long-lived data is the most exposed.

A: {Curious} The article also mentions authentication. Is that a separate problem?

B: {Explaining} It's related. |Right.| Quick detour: authentication proves an identity claim, while authorization decides what that identity may access. Esgin notes that authentication also validates software installed on devices, so a weakness affects who and what can be trusted.

A: {Concerned, leaning in} Where does this bite hardest?

B: {Calm} Where cryptography is embedded in hardware or tightly built into legacy applications. Sakzad warns that buying hardware without quantum-resistant protection could create long-term vulnerabilities, and eventually costly replacement.

A: {Curious, unhurried} The article has a timeline too, right? Is there a deadline?

B: {Calm, factual} The Australian Signals Directorate recommends a transition plan by the end of 2026, and moving away from traditional public-key cryptography by the end of 2030. <short pause> Esgin is careful, though. No public information suggests an immediate threat, but a full transition could take years.

A: {Thoughtful} So plan now, rather than wait for an emergency?

B: {Calm, confident} Yes. Build cryptographic modernization into governance, investment and roadmaps before urgency forces it. Hybrid approaches, combining mechanisms built on different mathematical assumptions, may help where rapid replacement is impractical. The article presents them as an option, not a requirement.

A: {Quietly intrigued} And the last idea, the continuous change part?

B: {Explaining} Moving to post-quantum cryptography shouldn't be a one-time modernization. New standards and AI-driven research will keep coming, so organizations may face more transitions. The goal is to reduce the cost and risk of replacing cryptography, not just to adopt stronger encryption.

A: {Practical, focused} So where does this show up in a system an architect designs?

B: {Calm} Start with an inventory of cryptographic dependencies across applications, infrastructure and third-party services. <short pause> Then check whether legacy systems can accept alternative algorithms, and whether infrastructure has the processing power, memory and capacity for future standards. Procurement should require quantum-resistant features too.

A: {Serious, slower} What should people avoid?

B: {Direct} Three mistakes come up. First, treating it as a security project owned only by the security team. Hidden dependencies make migration costly and late.

A: {Wincing, half-laughing} Ouch. And second?

B: {Calm} Waiting for a clear threat before planning. The threat isn't immediate, but a migration that could take years then happens under pressure.

A: {Nodding} And third, the idea that it's finished once it's done?

B: {Confident} Right. Treating the move as the end of the work means the next standard or break forces another expensive transition. Treat replaceability as a continuing property, funded and reviewed. |Yeah.|

A: {Warm, reflective} <long pause> The article argues that cryptographic agility, replacing encryption without redesigning dependent systems, should be a priority for enterprise architects. AI is speeding up research into weaknesses, and legacy and embedded cryptography are the hardest cases. So post-quantum migration is a continuing, enterprise-wide job, not a one-time project.

A: {Encouraging, slower} Kenji, two questions to think about, without answers. What's the difference between cryptographic agility and simply adopting the newest standard? And why does harvest now, decrypt later mean the risk exists before any quantum computer does?
