---
type: Article Summary
title: Using AI to Expand the Cryptanalytic Frontiers of AEGIS-128L
description: Varying where input bytes sit, not only how many, lets AI-assisted cryptanalysis push deeper into AEGIS-128L
  while the full cipher stays unbroken.
resource: https://engineering.fb.com/2026/12/02/security/using-ai-to-expand-the-cryptanalytic-frontiers-of-aegis-128l/
tags:
- security
- security-foundations
- hallucination
- adversarial-review
- encryption
- verification-tax
- distinguisher
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-05T06:47:00-03:00'
sources:
- resource: https://engineering.fb.com/2026/12/02/security/using-ai-to-expand-the-cryptanalytic-frontiers-of-aegis-128l/
  title: Using AI to Expand the Cryptanalytic Frontiers of AEGIS-128L
  author: Rafael Misoczki
status: stable
source_url: https://engineering.fb.com/2026/12/02/security/using-ai-to-expand-the-cryptanalytic-frontiers-of-aegis-128l/
source: Meta Engineering
source_type: blog
published: '2026-12-02'
domain: security
subdomain: security-foundations
concepts:
- hallucination
- adversarial-review
- encryption
- verification-tax
- distinguisher
- architecture-governance
selected_by: theme
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/42dbaf74172d81438cbcdc4f4a2f80bf
---

## 🎯 Core thesis
Where an attacker places the varied input bytes matters as much as how many bytes they vary, and this lets AI-assisted research measure AEGIS-128L's safety margin more precisely while the full-strength cipher remains unbroken.

## 🧭 Why the author wrote it
Confidence in deployed ciphers comes mostly from many skilled researchers failing to break them for years, and those experts are scarce, so many primitives may get less scrutiny than they deserve. The author asks whether AI can expand that expert capacity and reports one experiment to test it. If the thesis holds, AI-assisted cryptanalysis can be run in a checkable way and add to the evidence behind a cipher's margin.

## Opening Summary (no heading in the original)
### Two improvements over published work
The authors say they beat the best published cryptanalysis on two fronts: their attacks reach further into the cipher than earlier published work, and they need only a tiny fraction of the data. The exact figures appear in the sections below. The two fronts are the observable keystream and the internal state.

### The key insight
The article's central observation is that "where you change the input matters, not just how much of it you change." Both improvements follow from this single point. The later section "The Three Ideas Behind the Results" explains the mechanism.

### The full-strength cipher remains secure
The authors state that the full-strength cipher remains secure and there is no need to stop using it. As standard practice for measuring a cipher's safety margin, they attacked deliberately weakened versions that run fewer rounds of scrambling. The complete cipher held up, and the result gives a sharper picture of how much margin it has.

> 🔎 Added context: A "round" is one repetition of the cipher's internal scrambling step, and a cipher with more rounds does more mixing before it produces output. The "safety margin" is the gap between the number of rounds an attack can currently reach and the full round count.

### A cross-checking framework for AI models
One model proposed ideas, a different model was rewarded for proving them wrong, and independent reviews rebuilt the key results from scratch. Only claims that survived this process made it into the post. Because each model worked on different tasks, the article says this is explicitly not a benchmark of AI models.

### Goal: stronger confidence
The authors' stated goal is to strengthen confidence, not undermine it. Even a significant AI-assisted effort to break the cipher left full-strength AEGIS-128L unscathed, and sharing their methods helps the industry make better-informed decisions about the cryptography it depends on.

## Why Advanced AI Matters for Science (no heading in the original)
### Models now do more than write plausible prose
The article argues that advanced models can actively form hypotheses, design a control to try to falsify them, revise when that control fails, write and debug the code that validates them, and eventually converge on a set of sound claims. The authors conclude that in this sense they can meaningfully advance science.

### What the experiment produced
A few weeks of AI-assisted research produced a PhD-chapter-scale body of work. It included two cryptanalytic distinguishers that improve on existing literature against AEGIS-128L, plus an audited log of validated and refuted claims. A further round of independent clean-room reviews confirmed a theorem with proof for one of the distinguishers. The authors call this more than a productivity gain, saying it "expands our knowledge horizon."

### Why cryptanalysis is a good test
Cryptanalysis is a demanding place to test this capability, and the authors say it is useful to get right. Confidence in deployed ciphers often rests on years of failed attacks rather than on mathematical proof, and the scarcity of expert cryptanalysts means most deployed primitives may get less scrutiny than their importance warrants. The authors argue that if AI lets each expert cover far more ground, the ciphers the industry depends on can improve incrementally with each successful defense.

## Test Case and Terminology (no heading in the original)
### AEGIS-128L as the test case
The team asked several advanced AI models to find weaknesses in AEGIS-128L, a high-speed AES-round-based authenticated cipher standardized in IETF RFC 10032. It is a good test because it is a CAESAR winner backed by active cryptanalysis literature. The effort was inspired by Anthropic's recent work using Claude Mythos Preview for cryptanalysis, which the article traces back to Kristin Lauter et al.'s work attacking lattice cryptography with transformers.

> 🔎 Added context: An authenticated cipher protects both the confidentiality and the integrity of a message in one operation. CAESAR was a public competition that selected authenticated ciphers, so "CAESAR winner" means the cipher was chosen as a strong candidate in that process.

### The distinguisher
Because breaking AEGIS completely is unlikely, cryptanalysts measure strength with a distinguisher, which is a statistical test that separates the cipher's output from random noise. Ciphers repeat an internal scrambling operation (a round) several times, so a distinguisher that works across more rounds represents progress in measuring the security margin. AEGIS-128L uses 10 rounds, and before this work the best distinguisher on the observable output worked for only two of them.

## A Sharper Measure of AEGIS-128L's Safety Margin
### Observable output: four of ten rounds
On the output an adversary actually observes, the authors reach four of 10 rounds. The best published result, by Shiraya et al. (IET Information Security, 2023), reaches 2. They do it with 2¹⁶ queries, which is 65,536 encryptions, against the published 2¹²⁸, which is every nonce the cipher will ever accept.

### Internal level: six rounds with 2⁹⁶ times less data
On an internal level, the authors match the published six-round reach using 2⁹⁶ times less data. This turns a result that previously consumed the entire nonce space into an experiment that runs in minutes.

### One observation behind both results
Both results follow from a single observation that the literature had not made: where an attacker varies the input matters.

### An implementation flaw found along the way
The campaign also turned up a flaw in the most widely used AEGIS library, which never erases secret material. The authors reported it to the maintainers with a proposed fix. Details appear under Campaign 1 below.

### The full-strength cipher: no finding
None of the results impacted the full-strength AEGIS. The full 10-round cipher produced no cryptanalytic finding, and every result targets a deliberately weakened version. All of the results also assume an adversary who chooses the nonce, which real deployments do not grant.

## Structuring an AI-Assisted Cryptanalysis Campaign
The article says the hard problem with AI-generated science is not producing plausible results but telling real results from confident-sounding ones. The campaign was therefore built around that problem: two cryptanalysis campaigns, followed by two whose only job was to invalidate the claims of the first two.

### Campaign 1: the null control against full AEGIS-128L
The team exercised 17 standard attack strategies against full 10-round AEGIS-128L, on a shared reference implementation anchored to the RFC's published test vectors. The result was nothing, and the authors ran this campaign first on purpose. A system that reports a finding every time it is pointed at a cipher is, in the article's words, generating hallucinations, while a clean null on a well-studied target earns credibility for the times it does report something.

The investigation was not empty, though. It noted that libaegis does not erase its internal state after use. If an attacker can already read process memory, leftover state could help them decrypt or forge the affected data, though not recover the AEGIS key. The maintainers consider clearing this state the caller's responsibility, so the team shared an upstream hardening patch that clears it inside the library. A caller who forgets to clear it is no longer exposed.

> ❌ **Anti-pattern — a tool that always finds something:** a system that reports a finding every time it is pointed at a target. **Why people do it:** the article does not discuss this. **Consequence:** per the article, its reports are hallucinations, so a positive result tells you nothing about the cipher. **Fix:** include a target where the correct answer is "no" and require a clean null there before trusting positive results.

### Campaign 2: weakened AEGIS-128L, where ground truth is computable
The team moved to round-reduced variants, meaning AEGIS-128L with fewer than 10 rounds. In these variants a complete invariant, the cube sum, can be computed exhaustively, so every claim is checkable rather than arguable. The model swept the round count, cube dimension, byte placement, keys and nonce bases. It found that byte placement is a free parameter the literature does not vary, and that it buys rounds: where the varying input bytes are placed can yield a more capable distinguisher.

### Campaign 3: the falsifier adversary
A different advanced model was explicitly rewarded for invalidating claims from Campaigns 1 and 2 rather than extending them. It found four genuine defects. One was a weak-key threshold misstated by a factor of 256. Another was an algebraic identity presented as an independent measurement. The third was a minimality ladder with an uncontrolled variable, and the fourth was a screening criterion restated as a result. The claims were recorded as refuted.

### Campaign 4: clean-room reconstruction
Three independent reviews ran on separate RFC-anchored engines that were built without reading the originals. Each was tasked with either proving or decisively rejecting the claimed results and the mechanisms proposed to explain them. The first review found a genuinely confounded control in the proof, overinterpreted its replacement, and concluded that the proof claim should be refuted. That overarching conclusion was wrong. The two later reviews independently found the error and recovered the correct proof. The authors state that had they stopped after the first review, they would have retracted a true theorem.

> ❌ **Anti-pattern — accepting the first adversarial verdict:** treating one review's rejection as final. **Why people do it:** the article does not discuss this. **Consequence:** a true theorem gets retracted, which is what the first review would have caused. **Fix:** run further independent reviews until the disputed claim is settled, as Campaign 4 did.

### Models used
Campaigns 1 and 2 ran on Anthropic's Claude Opus 5. Campaign 3 ran on an internal Meta model, and Campaign 4 combined Claude Opus 5 with OpenAI Codex GPT-5.6. The models were chosen as advanced at the time, without any specific preference. Because they were pointed at different sets of tasks, the article says this must not be read as a model benchmark, and no conclusion should be drawn about which model is stronger. The lessons came from cross-validating and cross-refuting each other's claims in independent contexts.

## How We Beat the Best Published Results on Round-Reduced AEGIS-128L
The article first introduces three concepts so that no cryptanalysis background is required. It then shows that varying the input changes how deep the analysis reaches, presents two results that improve on the literature, proves the first, and examines what automated tooling makes of the same question.

### The Three Ideas Behind the Results
#### The nonce is the attacker's handle
Every message encrypted with AEGIS-128L carries a 16-byte public value called a nonce. Its job is to ensure that encrypting the same text twice does not produce the same output twice. The nonce is not secret, and in the threat model this literature uses, the attacker is allowed to choose it. Those 16 bytes are the only thing an analyst gets to vary.

> 🔎 Added context: A nonce ("number used once") is a per-message value that must not repeat under the same key, which is why it can be public without weakening the encryption.

#### The zero-sum test is the distinguisher
Pick a few nonce bytes, encrypt under every combination while holding the rest fixed, and sum the results bitwise. A zero sum across all keys indicates non-random structure, which makes a distinguisher. Sweeping these inputs forms a cube: two bytes cost 2¹⁶ encryptions and four bytes cost 2³². The more rounds the zero sum survives, the smaller the cipher's security margin.

> 🔎 Added context: Summing bits modulo 2 is the same as XOR, so a bitwise sum across encryptions is the XOR of their outputs.

#### Position of the bytes
The article explains that AES-style ciphers mix bytes laid out in a 4×4 grid, column by column, after the rows are shifted. Four bytes on the same diagonal feed into one column, while four bytes on different diagonals feed into four distinct columns. Input position therefore determines how bytes spread through the cipher and how long balance survives.

### Byte Placement Matters
Indexing AEGIS-128L's 16 nonce bytes by AES diagonal shows that byte placement significantly affects distinguisher performance. Classical attacks use a diagonal cube, with four bytes in one diagonal. Selecting a transversal cube, with one byte in each of the four diagonals, achieves balance (Σ S[3] = 0) after six rounds at 2³² encryptions. At the keys the authors tested, diagonal and partial-diagonal placements fail.

In these tests, every configuration varies four nonce bytes and costs 2³² encryptions: about 4 billion, or a few minutes of one machine's time.

#### Diagonal coverage has a sharp threshold
Diagonal coverage counts how many distinct diagonals the four varied bytes occupy when testing for a zero sum after six rounds on one internal state word. A zero sum indicates a distinguisher, and a non-zero sum means the output looks random. The threshold is sharp at coverage 4, meaning one varied byte in each of the four diagonals, and is not a gradient. Three diagonals buy nothing that one diagonal does not.

#### The winning shape is a family
The winning shape is not a lucky individual choice. All 256 members of the transversal family balance, and the proof covers every one of them.

#### Placement is a free parameter
The evaluations vary cube dimension but hold placement fixed. The mechanism fits in one sentence: where you place the varied input bytes matters, not just how many you vary. Placement is free, and it is worth rounds.

### The Impact of the New Distinguishers
There are two places to run the test, and they are not equally meaningful. The cipher has eight internal state words that nothing outside the algorithm sees, and it produces a keystream, the value combined with the message and therefore what an adversary can observe. A keystream result is worth more than an internal-state result. The authors have one of each, and each improves on a different published baseline.

#### Internal state: six of 10 rounds at 2³² data
The best published integral result reaches the same six rounds but requires 2¹²⁸, the entire nonce space, with no data margin above it. The new result reaches the same round count with 4 billion queries instead of all of them. The authors do not claim to beat the round count, only to reach it practically. As they put it, a distinguisher that consumes every nonce is a statement about the design, while one that runs in minutes on a laptop is an experiment. The result is also proved: it holds for every key, every nonce base and every transversal placement, and two independent clean-room reviews reconstructed the proof (Campaign 4).

#### Observable keystream: four of 10 rounds at 2¹⁶ data
This result uses two nonce bytes in different diagonals. The published comparator is two rounds at 2¹²⁸. The authors reach twice as far on 65,536 queries, a number a laptop gets through in under a second. That is two additional rounds, 4 against 2, and the authors consider it the more consequential result because the keystream is what an adversary actually observes. For an all-zero message, the RFC's own published ciphertext is this value. The internal-state result lives on a word nobody sees, which the authors note is a limitation the published work also applies to its own results. This result was established by measurement rather than proof: the sum came out zero in all 480,000 tests across 5,000 random keys.

> 🔎 Added context: The keystream is the pseudorandom stream combined with the plaintext to produce ciphertext. When the plaintext is all zeros, the ciphertext equals the keystream, which is why the article says the RFC's ciphertext is this value.

#### Why this works
For the internal-state result, the zero-sum balance survives because the cipher's internal complexity grows gradually enough over the early rounds. Spreading the input across different diagonals keeps the core mathematical operations from mixing the input bytes too quickly. This keeps algebraic complexity low enough that the inputs cancel out completely up to round 6, before the feedback loop scrambles the state at round 7.

#### Why automated tools missed this
Traditional security evaluations rely heavily on automated analysis tools. When the authors ran standard automated models, they detected no difference between byte placements and predicted identical outcomes where real tests showed a clear contrast. The authors say the tools are not incapable of seeing the distinction, but standard configurations overlook it. This raises a broader question: how many published security limits reflect the boundary of automated tools rather than the algorithm itself?

#### An implementation fix
Campaign 1 found that libaegis never erases its secret state, in upstream HEAD across all six AEGIS variants. A leftover state snapshot would let an attacker who can already read process memory decrypt or forge the affected data, though not recover the AEGIS key. The article notes that the obvious patch is worse than useless on the hot path. Wiping a working copy that the compiler was keeping in vector registers forces it to spill, which manufactures the exposure the wipe was meant to remove. The authors' rule is to erase a secret once the code is finished with it, and to treat a copy written back into a live state object as still in use. They shared this with the libaegis maintainers as a proposed fix.

> ❌ **Anti-pattern — naive secret wipe on the hot path:** clearing a working copy of a secret inside the hot loop, as the obvious patch does. **Why people do it:** the article calls the patch obvious and does not explain further. **Consequence:** the compiler keeps the copy in vector registers, so the wipe forces a spill and creates the exposure it was meant to remove. **Fix:** erase a secret once the code is finished with it, and treat a copy written back into a live state object as still in use.

### What This Means for the Industry and Cryptographic Communities
#### For the cryptographic community
Placement is a knob the standard evaluation does not turn. Analyses of AES-round-based designs vary how many input bytes are swept but hold their positions fixed. Turning the placement knob doubled the best published keystream reach on AEGIS-128L, from two rounds to four. It cut the data from 2¹²⁸ to 65,536 queries and matched the published six-round internal result on 2⁹⁶ times less data. The measured margin on the quantity an adversary observes is now six rounds rather than eight, which the authors describe as still wide and still out of reach without the nonce control that real deployments do not grant.

The mechanism is a property of how AES rounds route bytes rather than of AEGIS itself, so any design in this family can be re-examined for the computational cost of changing byte indices. The article also reports that the automated tooling the field uses to certify this class of property returns the same verdict for both placements. The published byte-level method stops three rounds short of what the cipher actually does, and a finer bit-level model stops two rounds short. The authors' conclusion is that a published bound can measure the reach of the method that produced it rather than the strength of the primitive.

#### For the AI and scientific communities
A machine produced these results, and a human can independently re-check every headline number on a single laptop. The work was built to be falsifiable, not merely reported. A few weeks produced a PhD-chapter-scale body of work, which the authors say puts the binding constraint on AI-assisted science on verification rather than generation. They list four lessons that generalize:

1. A null-result control is worth more than a finding. Any AI-for-science pipeline needs a target where the correct answer is "no." Campaign 1 returning nothing against the full cipher is what makes Campaign 2 credible.
2. Ground truth should be computable, so claims can be verified exhaustively instead of debated.
3. Expect adversarial passes to introduce errors as well as remove them. Campaign 3 deleted four false claims, and Campaign 4's first review refuted a true theorem, which took two further independent reviews to repair.
4. Independence of context matters as much as independence of model. Re-running a review on the same model with no memory of the earlier work surfaced mischaracterizations that it had defended the first time.

The authors summarize that the models did the exploration and generated both the results and the errors, and that the burdensome part was verification.

#### For Meta, and organizations in the same position
The authors argue that the industry depends heavily on cryptography and so should be discovering where its limits are. Attacking promising industry-standard primitives and publishing the outcome, whether a finding or a null, is in their view a more efficient way to learn those limits than reading them in someone else's paper. The same logic applies to the capability itself. If AI makes original cryptanalysis more accessible, it is equally accessible to the other side, so the useful response is to build the capability early. The authors say the campaign left the ecosystem better than it found it: the standardized primitive has a sharper published margin, and the libaegis gap was reported to its maintainers with a proposed fix.

## 🧠 Mental models
### Null control first
**The model:** Run the pipeline on a target where the right answer is "no" before trusting it on targets where it reports something. A clean null on a well-studied target is what earns credibility for later positive reports.
**How to apply it:** Choose a well-studied, secure target and require a clean null from the system before you read its findings.

### Measure what the attacker controls
**The model:** A security margin depends on which inputs an attacker can choose and where they go, not only on how many. In this work, placement was a parameter that the standard evaluation held fixed.
**How to apply it:** List every input dimension in your evaluation, mark the ones you hold fixed, and vary the unexamined ones before you trust the bound.

### Computable ground truth
**The model:** A claim that can be checked exhaustively is worth more than one that can only be argued.
**How to apply it:** Move the test to a smaller regime, such as a round-reduced variant, where the invariant can be computed and every claim can be checked.

### Adversarial passes in independent contexts
**The model:** Independent context, not just an independent model, catches errors. A dedicated falsifier removes false claims, but its own verdicts can also be wrong.
**How to apply it:** Reward a separate reviewer for refutation, rerun reviews without the earlier context, and require convergence before retracting a result.

### Measure the method, not only the primitive
**The model:** A published bound may reflect how far the tool that produced it can see, rather than the real strength of the algorithm.
**How to apply it:** Re-check a published bound with a finer model before treating it as the primitive's limit.

## 🔑 Key takeaways
- Varying where the attacker's input bytes sit, not just how many, reached six rounds on internal state with 2³² data, while diagonal placements failed at the keys tested.
- On the observable keystream, the authors reach four of 10 rounds with 2¹⁶ queries, against a published two rounds that needed 2¹²⁸.
- The full 10-round AEGIS-128L produced no finding, and that clean null is what gives the weakened-cipher results their credibility.
- Adversarial passes removed four false claims but also refuted a true theorem, so verification, not generation, is the binding constraint.
- Standard automated tools predicted identical outcomes for both placements, which the authors take as evidence that a published bound can measure a method's reach rather than the primitive's strength.
- libaegis does not erase secret internal state, and the obvious wipe would itself create exposure through a register spill, so the rule is to erase a secret once the code is finished with it.
- The authors say the models are not a benchmark, so no conclusion about which model is stronger should be drawn from this work.

## 🏛️ For Kenji
*This is your interpretation, not the author's.* In [architecture governance](/concepts/architecture/architecture-governance.md), analyses and security assessments that go in front of decision-makers need the same structure the authors used: a null control, a checkable ground truth and an independent refutation step before a claim is accepted. The article also suggests that a published limit can reflect the evaluation tool rather than the system, which matters whenever an architect relies on third-party security or compliance evidence. The question it raises: which of our own assurance evaluations hold a key parameter fixed without anyone having decided to?

## 📚 Reading plan
### From the article
- None. The extracted article text contains no hyperlinks, so there are no links to list. Its citations appear under "To go further."

### To go further
- Shiraya et al., IET Information Security (2023) — the published AEGIS-128L comparator behind every "published" baseline in the article; read it to check the two-round and six-round reference points.
- IETF RFC 10032 — the standard that specifies AEGIS-128L and publishes the test vectors the campaign was anchored to.
- Kristin Lauter et al., work attacking lattice cryptography with transformers — the origin the article credits for the AI-cryptanalysis approach.
- Anthropic's Claude Mythos Preview cryptanalysis work — the recent effort that inspired this experiment; the article gives no details.
- CAESAR authenticated-cipher competition — context for why AEGIS-128L was a strong candidate and a good test case.
- Shay Gueron's forthcoming proof and the authors' full paper, which the article says is in preparation and will include the proof and the full limitations discussion.

## Concepts
- [Hallucination](/concepts/ai-ml/hallucination.md)
- [Adversarial review](/concepts/ai-ml/adversarial-review.md)
- [Encryption](/concepts/security/encryption.md)
- [Verification tax](/concepts/software-engineering/verification-tax.md)
- [Distinguisher](/concepts/security/distinguisher.md)
- [Architecture governance](/concepts/architecture/architecture-governance.md)
