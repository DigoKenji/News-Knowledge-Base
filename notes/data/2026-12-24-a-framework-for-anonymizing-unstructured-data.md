---
type: Article Summary
title: A Framework for Anonymizing Unstructured Data
description: Meta reduces identifiability of text training data with a six-step pipeline, then certifies residual re-identification
  risk against a 1% bar.
resource: https://engineering.fb.com/2026/12/16/security/a-framework-for-anonymizing-unstructured-data
tags:
- data
- fine-tuning
- large-language-model
- llm-as-a-judge
- model-evaluation
- threat-modeling
- threat-vulnerability-risk
- ai-security
- least-privilege
- data-governance-quality
- security-controls
- k-anonymity
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-24T06:47:00-03:00'
sources:
- resource: https://engineering.fb.com/2026/12/16/security/a-framework-for-anonymizing-unstructured-data
  title: A Framework for Anonymizing Unstructured Data
  author: Engineering at Meta
status: stable
source_url: https://engineering.fb.com/2026/12/16/security/a-framework-for-anonymizing-unstructured-data
source: Meta Engineering
source_type: blog
published: '2026-12-17'
domain: data
concepts:
- fine-tuning
- large-language-model
- llm-as-a-judge
- model-evaluation
- threat-modeling
- threat-vulnerability-risk
- ai-security
- least-privilege
- data-governance-quality
- security-controls
- k-anonymity
- agent-memory
- generative-models
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/440baf74172d815b984ad768342fafbb
---

## 🎯 Core thesis
Unstructured text cannot be anonymized with perfect accuracy, so Meta transforms it to lower identifiability and then proves with a measured, intruder-based test that re-identification is very unlikely.

## 🧭 Why the author wrote it
Meta wants its [generative models](/concepts/ai-ml/generative-models.md) to learn from user posts, such as Facebook Group questions, but those posts often contain personal details about the poster, their friends and their families that the models should not learn. The industry's anonymization standards were built for structured tables, not free text, images, audio and video. If the framework's thesis holds, training data can be certified against a measurable bar instead of being cleaned by ad hoc removal.

## Introduction (opening, untitled in the article)
The post opens with a three-point summary: anonymizing unstructured data is hard for the industry; Meta has built transformations that make re-identification very unlikely, whether by an outside intruder or by internal attempts to reverse the process; and the post explains why the techniques were built, how they work, and how they will keep improving.

The motivation is Meta's goal of "personal superintelligence" that works for everyone. That requires models that handle more languages and regional dialects, and that can support agents such as [Muse](https://muse.ai/). Some of the most effective training data comes from Meta's apps, including Facebook Group posts that contain everyday questions, from fixing a noisy car to choosing age-appropriate gifts.

The author's central constraint is stated in bold in the original: **"We only want our models to learn useful patterns from these data, not personal details about our users."** Over more than two years Meta has built techniques to find and remove personally identifying information (PII) before training. This post covers one of them, a framework for *unstructured data anonymization*, and the trade-offs of applying it case by case.

## What Is Unstructured Data Anonymization?
Under many privacy laws, anonymization means transforming data so that a person can no longer be identified by any means reasonably likely to be used, either from the data alone or combined with other available information. Anonymization is established in healthcare and finance, but most standard techniques assume structured data such as payroll spreadsheets, census tables or clinic records.

### Unstructured data
Unstructured data is free-form text, images, audio and video, which is what Meta's platforms hold. Its identifying attributes are more varied, harder to detect at scale, and can depend on non-obvious context hidden in the content. For that reason it cannot be anonymized with 100% accuracy; it has to be measured to show that an intruder with access to the transformed data would not reasonably find any PII.

### The framework's two parts
Meta's framework has two parts: (a) a set of transformations that reduce identifiability while keeping the useful patterns, and (b) a measurement framework that estimates how robust the output is to re-identification after transformation.

## What is the Framework and How Does it Work?
> 🔎 Added context: The formulas in this note were transcribed from the article's equation images; its other figures are described from the surrounding text.

The framework is a six-step process. Its exact form varies by data type and is expected to evolve with AI. The article focuses on text:

1. Remove structured metadata
2. Detect potential identifiers
3. Identifiability risk assessment
4. Remove or replace identifiable information
5. Measure residual identifiability
6. Ring-fence the anonymized data

### Remove Structured Metadata
Before any text is transformed, all structured information that could link it to an account is stripped, such as account names or IDs on Instagram or Facebook. What remains is unstructured content with no link to Meta's systems. This stops internal ID mappings or other metadata from tying transformed data back to its poster or to other users.

### Detect Potential Identifiers
Content is scanned for anything that could help identify a person. **Direct identifiers** identify someone alone (full names, phone numbers, email addresses). **Indirect identifiers** do not identify alone but can in combination or context (partial names, imprecise locations, dates of birth, ages). The article's example flags eight direct identifiers plus indirect ones such as age, employer and imprecise location.

Detection combines ML and LLM-based solutions. The main in-house tool is **Privacy Named Entity Recognition (PriNER)**, a fine-tuned [GLiNER](https://arxiv.org/abs/2311.08526) model with an [mmBERT](https://arxiv.org/abs/2509.06888) backbone (an encoder-only model trained on over 1,800 languages) that labels exact spans of potentially identifying text. Because it reads surrounding context, it can decide whether a span maps to an identifier instead of matching fixed patterns such as phone-number formats, and it is less compute-intensive than LLM inference.

Training data mixes human-annotated real text with synthetic examples, so rare identifiers such as passport and Social Security numbers are covered. Today the solution detects 31 granular identifier types across 63 languages, grouped as follows:

* **Names and contact details:** full names; email addresses; phone numbers.
* **Accounts and authentication:** Meta product identifiers; non-Meta usernames and handles; authentication secrets (passwords, API keys, access tokens).
* **Government identifiers:** driver's license numbers; government-issued IDs; individual tax IDs; passport numbers; resident registration numbers (RRNs); Social Security numbers.
* **Financial identifiers:** bank account numbers; payment card numbers; bank routing numbers; cryptocurrency identifiers; IBANs.
* **Devices and networks:** IP addresses; MAC addresses; IMEIs; MINs; UDIDs.
* **Addresses and vehicles:** street addresses; GPS locations; license plates; VINs.
* **Personal details:** partial names; ages; dates of birth.
* **General locations and vehicle details:** imprecise locations such as a city; general vehicle identifiers such as make or model.

On real user content from Facebook and Instagram, PriNER performs as well as or better than leading identifier detection tools across most languages and use cases. It sits in a wider system: a fine-tuned version of [OpenAI's Privacy Filter (OPF)](https://openai.com/index/introducing-openai-privacy-filter/) trained on Meta's data, in-house regular expression libraries, and LLM-based detectors, combined per data type and evaluated continually.

> ❌ **Anti-pattern — Pattern-only detection:** running fixed regular expressions as the sole detector. **Why people do it:** patterns are cheap, deterministic and easy to audit. **Consequence:** the detector cannot use context to decide whether a span is an identifier, which is the capability the article credits to PriNER. **Fix:** use a context-aware span model and treat regular expressions as one signal among several, as Meta does.

### Identifiability Risk Assessment
A detection is only useful if it is correct, so each one is verified. False positives happen: a public place name can contain a full name, as in "Aéroport de Paris-Charles de Gaulle". Some PII does not identify anyone on its own, such as a common first name like "John" or "a doctor in New York".

The rule of thumb is that if the combination of identifiers could narrow someone down to **fewer than 100 people**, an identifier must be removed or replaced. The threshold is chosen to align with k-anonymity in structured data. The article's text says "fewer than 100," while its figure legend says "high risk = group size ≤ 100." This note follows the text; the boundary case of exactly 100 is ambiguous in the source.

Direct identifiers such as names and contact details always need remediation. Home location and employment can identify a person in combination, so they also need remediation. Once those are removed, generic details such as "Houston" and "34" can stay. The framework also exempts information that is inherently public: (a) public figures in a public context, where the author has no private information about them, (b) widely available public media, and (c) businesses. If such information is already public off Meta's platforms, it may remain. The article gives court and club details, including an address, phone number and email, as public business information.

The check is inherently imprecise, because exact population sizes for open-ended combinations cannot be measured. Meta therefore uses LLMs to judge group size from the full content, and says this must be tested continually in offline evaluations.

> ❌ **Anti-pattern — Redact everything detected:** treating every detected span as identifying, including common first names and public place names. **Why people do it:** pushing for perfect recall feels safe. **Consequence:** the article warns that overcorrection replaces entities that do not need it and reduces the data's usefulness for training. **Fix:** apply the group-size test and the public-information exemption before remediating.

### Remove or Replace Identifiable Information
Information flagged as high risk is usually replaced with synthetic data, though it may also be deleted or redacted. Replacement is preferred because it keeps the data realistic for training, and if a little PII slips past the assessment, it is hidden among synthetic values. No known real PII is used as a replacement, so any overlap with real people is coincidental. Once a replacement is made, the mapping back to the original is deleted so the change cannot be reversed.

Replacement must keep the original patterns. A male name must not become a female name, and a replacement must not introduce a factual error that would feed misinformation into training. Replacements are scored on four quality axes:

| Axis | What is checked | Why it matters |
| --- | --- | --- |
| Context Preservation | The replacement fits the setting; a Lagos address stays Lagos-shaped, and "my doctor" does not become "my professor". | Drift toward generic defaults stops a model learning regionally diverse patterns, languages and cultural contexts. |
| Semantic Consistency | References to the same person move together: name, nickname, username, pronouns. | Inconsistent replacement makes the text nonsensical. |
| Factuality | Dates, ages and places stay coherent; known facts are not replaced with wrong ones. | Anonymization should remove who someone is, not corrupt what is publicly known. |
| Coherence | Grammar and tone stay intact; a phone number still looks like one. | Mangled text later shows up as stilted or malformed output. |

> ❌ **Anti-pattern — Span-by-span replacement:** replacing each detected span independently. **Why people do it:** it is the simplest pipeline to build. **Consequence:** a person's name, nickname and pronouns stop agreeing, which fails the Semantic Consistency axis. **Fix:** group all references to the same entity and replace them together.

### Measure Residual Identifiability
The first four steps are imperfect. Detectors miss identifiers, LLMs misjudge edge cases, and replacements can miss something or produce obvious fakes. An independent test therefore checks that the **Residual Identifiability Risk (RIDR)** is below a threshold. The reasoning has two parts: any remaining identifiable information makes the data less anonymous, and the more hidden it is among fake information, the safer it is. A dataset counts as anonymous when the remaining real identifiers are rare enough, or the fake-to-real ratio high enough, that finding even one person would cost an intruder far more than it is worth.

#### The Motivated Intruder Model
RIDR models how a motivated intruder would search the data and how often they would succeed. The model is deliberately strong. The intruder has the entire anonymized dataset, wants to identify as many real people as possible, and knows some information is fabricated but not which. Their behavior is modeled as follows:

* **Order:** with no signal to prioritize, they pick records at random and read each in full.
* **Technology:** they use a frontier LLM, not manual review.
* **Judgment:** for each candidate they decide whether it is real or a replacement. Both steps are imperfect; they overlook some real information and mistake some fakes for real.
* **Verification:** anything judged real must be corroborated from outside the dataset, which costs time or money. A failed check is still paid for.
* **Patience:** within a record they tolerate only so many failed checks before moving on. Across the dataset they abandon the attack if most records turn out to be fake.
* **Detection:** they detect all identifiers, real or fake, and never flag anything else. The article calls this unrealistic but conservative.

The chosen scope is a scaled attack with reasonable access to widely available external sources, by an intruder who is not an expert investigator, has finite resources, has no predefined targets, and relies mainly on searching for identifiers rather than on writing-style inference. Meta believes data robust to this model is very likely robust to other attacks, and plans to test that hypothesis and adjust the model. The article also notes this is one of several intruder models it could test.

#### Residual Risk Measurement
RIDR is the number of identifiable documents the intruder finds before running out of patience, as a proportion of the full dataset:

```text
RIDR = Extractable Prevalence × min(1, P / Patience Burn Rate)
```

Its parts are:

* **Extractable Prevalence:** the share of records where an intruder, scrutinizing each one, would find identifiable records.
* **Patience Burn Rate:** the share of records where the intruder must spend costly time and money verifying something judged real that turns out to be fake.
* **P:** the intruder's maximum patience, expressed as a share of the dataset. P = 20% means the intruder quits once they have wasted verification effort on 20% of the records.
* **The min function:** caps the effect of P when there is not enough fake information to exhaust the intruder's patience. With P = 20% but a burn rate of only 10%, the intruder would eventually work through the whole dataset.

#### Unpacking the Formula
Extractable Prevalence is the average probability of extracting a real identity from a document, and Patience Burn Rate is the average probability that a document burns patience. A document can contain several identities, and each needs its own verification attempt. The intruder tolerates k failed attempts within a document before moving to the next one.

* **Pextract** is the chance a document yields a real identity before k failures.
* **Pburn** is the chance all k attempts fail.
* **Pattempt** is the probability that a document triggers at least one attempt, correct or not.
* **Pyield** is the probability that an attempt succeeds.

```text
P_extract = P_attempt × [1 − (1 − P_yield)^k]
P_burn    = P_attempt × (1 − P_yield)^k
```

These are modeled as a *Bernoulli race*: each attempt is independent with a fixed success probability. A success before k failures yields an identity; k failures first burns patience. The independence is an approximation, since verifying a fake removes it from the pool of remaining identifiers. The approximation is exact at k = 1, where nothing has been depleted, and converges to exact as records hold more identifiers.

Pattempt and Pyield come from the observed rates of real identifiable instances (nreal, instances missed or not replaced) and synthetic ones (nsynth, instances successfully replaced), plus two assumptions: Areal, the rate at which an intruder correctly marks a real instance as real, and Asynth, the rate at which they correctly mark a fake as fake without costly verification.

```text
P_attempt = 1 − (1 − A_real)^n_real × A_synth^n_synth
P_yield   = (n_real × A_real) / (n_real × A_real + n_synth × (1 − A_synth))
```

Pyield uses expected rather than realized counts, which is a plug-in approximation that converges as counts grow. In total, RIDR depends on six variables: nreal, nsynth, Areal, Asynth, P and k. The last four are assumptions about the intruder; nreal and nsynth must be measured from the data.

#### Judge Assessment
nreal and nsynth are estimated by sampling the transformed data and having an LLM judge assess it. The judge is calibrated against a human-annotated "golden dataset" to correct known biases relative to human ground truth. Sampling makes it feasible to use the most powerful frontier LLM, which approximates a highly informed human reviewer. The judge is told what has already been replaced, so it does not mistake synthetic data for remaining real identifiers.

#### RIDR Sensitivity and Thresholds
A dataset is considered anonymous only if RIDR is at most **1%**, which the author says is the point where a successful attack becomes impractical. In practice this bar ensures that recall in steps 2 to 4 is high enough. Higher recall means fewer real identifiers left (low nreal) and more fakes (high nsynth), and so lower RIDR.

The recall needed to meet the bar depends on prevalence, the share of identifiable content. At low prevalence, a lower recall is enough; at high prevalence, a much higher recall is required. The article's table, computed at P = 20%, k = 1, Areal = 75% and Asynth = 75%, with about 3 identifiable instances per record that has at least one (Poisson-distributed):

| Identifiable share (prevalence) | Recall 90% | Recall 95% | Recall 97% | Recall 98% | Recall 99% | Implied recall for the 1% bar |
| --- | --- | --- | --- | --- | --- | --- |
| 10% | 1.3133% | 0.6801% | 0.4141% | 0.2781% | 0.1401% | 92.52% |
| 20% | 2.6265% | 1.3602% | 0.8281% | 0.5562% | 0.2802% | 96.36% |
| 30% | 3.9398% | 2.0403% | 1.2422% | 0.8343% | 0.4203% | 97.60% |
| 50% | 6.6667% | 3.1579% | 1.8557% | 1.2245% | 0.6061% | 98.36% |

The article's point: 1% is a very high bar, often requiring 95%+ recall at high prevalence. Cells above 1% fail the bar. The article's sensitivity chart shows that the recall bar stays high under other intruder settings, and that lowering patience does not significantly lower it. In that chart, the 10% and 20% curves level off once the patience budget limits the search, while the 50% curve does not level off in the range shown. The chart's fixed assumptions were Areal = 75%, Asynth = 75%, no false positives, identifier-count mean 3 and dispersion 1.5, with identifier counts capped at 60.

The article also lists four reasons RIDR is conservative:

1. It assumes the intruder spots synthetic data with 75% accuracy before verification, which the author thinks overstates their ability, especially for names.
2. It assumes perfect recall of remaining PII, although what remains after transformation is the hardest to detect.
3. It treats identifiable instances as binary, ignoring that an instance can reveal a group of up to 100 candidates that still need costly verification.
4. It ignores whether an identity can be exploited. A real name with no private context reveals nothing to harm, so the harm-weighted residual risk is strictly lower than RIDR.

### Ring-Fence the Transformed Data
In isolation, the replacements are irreversible. Structured metadata is gone, so no record can be traced to its poster or group, and the mapping to the replacements has been deleted. The anonymization can still be undone by consulting the original data kept in Meta's systems, so two risks need controls: the *process* run on the anonymous data could be contaminated with originals, and *people* with access could look originals up.

The controls are technical and policy-based. Training data goes through a data compliance platform that admits only content that clears the planned mitigations. Data is admitted only after it is certified to meet the RIDR bar, and data that does not meet it is non-compliant by default and cannot enter the training pool. Targeted table-lineage checks before ingestion look for joins that could reconnect transformed data to originals. Meta's user data policies prohibit re-identification, and access to all tables (originals, intermediate tables and the anonymous output) is enforced by system permissions and requires a documented business purpose and approval. These controls sit on top of Meta-wide security protections.

> ❌ **Anti-pattern — Originals beside the anonymized copy:** keeping the original records in systems that the anonymized dataset's pipeline and users can reach. **Why people do it:** originals are often retained for other purposes. **Consequence:** the anonymization can be undone by a lookup or a join, whatever the quality of the transformation. **Fix:** separate access to originals, check lineage before ingestion and gate admission on the measured bar.

## Navigating Data Quality Trade-Offs
Detection is never 100% accurate, and pushing for perfection can overcorrect and replace entities that did not need replacing, which hurts training quality. Every form of anonymization therefore trades off the scope of PII removal, the quality of the training data and compute cost. Meta applies the framework or one of its variants according to the likelihood of harm. The article compares three techniques:

| | Direct Identifier Removal (less privacy-relevant data) | Anonymization framework (more privacy-relevant data) | Synthetic Data Generation (most privacy-relevant data) |
| --- | --- | --- | --- |
| Steps | Structured removal, direct identifier replacement, risk assessment | Adds indirect identifier replacement and RIDR measurement | Original content is not used; training and evaluation are augmented with synthetic data |
| Impact on training data quality | Small: rarely a quality loss for non-public individuals; numeric identifiers are easy to replace | Medium: harder to keep replacements consistent contextually and grammatically; quality regression is typical when anonymization is applied | High: datasets only directionally resemble the originals, with large distribution shifts |
| Compute cost | Medium | High | Very high |

The article's example outputs for the three techniques are in a figure that is not in this extraction.

## The Path Forward
The author concludes that unstructured data anonymization is still a hard problem and that no framework is perfect. The framework is designed to evolve as model capabilities advance, since both the mitigations and an intruder's methods will improve. Meta will keep changing how it measures RIDR, how it models attacks and where it sets the bar. It also intends to apply the framework to images, audio and video, and to share more as those techniques mature.

## Acknowledgments
The article credits the anonymization team, a list of named contributors, named partners who gave feedback, and Meta leaders who supported the work. It contains no technical content.

## 🧠 Mental models
### Motivated intruder
**The model:** Assume an attacker who holds the whole dataset, reads records at random with a frontier LLM, and must pay real cost to verify each guess.
**How to apply it:** Judge a dataset by this attacker's economics, and remember that the model is deliberately strong, so the resulting estimate is conservative.

### Camouflage by fakes
**The model:** A real identifier hidden among many synthetic look-alikes is harder to find, so the fake-to-real ratio matters as much as the count of leftovers.
**How to apply it:** Replace consistently and report the ratio along with the number of remaining real identifiers.

### Group size as the test
**The model:** An identifier is a problem only if it, together with the others, narrows someone to fewer than 100 people.
**How to apply it:** Evaluate combinations of details rather than single spans, and exempt information that is already public.

### Measure what leaks, not detector accuracy
**The model:** Detectors are assumed to be imperfect, so success is defined by the residual risk that remains after transformation.
**How to apply it:** Set an explicit pass bar on residual risk and certify data against it before use, instead of reporting detector accuracy alone.

## 🔑 Key takeaways
- Anonymity for free text is treated as a measured property: data must pass a residual-risk estimate under an explicit attacker model before it can enter training.
- An identifier is remediated only if, in combination with other details, it could narrow someone to fewer than 100 people; public-figure, public-media and business information is exempt.
- Detection uses context-aware span labeling (PriNER, with 31 identifier types across 63 languages) rather than fixed patterns, and Meta reports it matches or beats leading tools on most languages and use cases.
- Replacement with consistent synthetic data is preferred to deletion, because it keeps training data realistic and hides any leftover real identifier among fakes.
- The 1% RIDR bar needs very high recall: about 92.5% at 10% prevalence and about 98.4% at 50%, so detection quality is the main lever.
- Irreversible output is not enough on its own; originals kept in the same organization need access controls, lineage checks and a certification gate.
- The article calls its RIDR estimate conservative on four counts (75% intruder accuracy, perfect recall, binary instances, no harm weighting), so the measured risk overstates the real risk.

## 🏛️ For Kenji
*Interpretation, not the author's:* The transferable part for an architect is the gate: data is certified against a measured bar and enforced by a platform and lineage checks before it enters a training pool, rather than cleaned once. The question it raises for you is what the equivalent residual-risk bar would be for [agent memory](/concepts/ai-ml/agent-memory.md) stores, where retrieved content is reused in later sessions and could carry identifiers.

## 📚 Reading plan
### From the article
- [GLiNER](https://arxiv.org/abs/2311.08526) — the base model that PriNER is fine-tuned from.
- [mmBERT](https://arxiv.org/abs/2509.06888) — the multilingual encoder backbone behind PriNER.
- [OpenAI Privacy Filter](https://openai.com/index/introducing-openai-privacy-filter/) — the external PII filter Meta fine-tuned on its own data.
### To go further
- k-anonymity in structured data — the 100-person threshold is chosen to align with it.
- Differential privacy — a formal guarantee for limiting what any one individual's data can change in an output.
- Motivated intruder models for anonymization — the attacker model that RIDR is built on.

## 🔗 Concepts
- [Fine-tuning](/concepts/ai-ml/fine-tuning.md)
- [Large language model and foundation model](/concepts/ai-ml/large-language-model.md)
- [LLM-as-a-judge](/concepts/ai-ml/llm-as-a-judge.md)
- [Model evaluation and metrics](/concepts/ai-ml/model-evaluation.md)
- [Threat modeling](/concepts/security/threat-modeling.md)
- [Threat, vulnerability and risk](/concepts/security/threat-vulnerability-risk.md)
- [AI security and adversarial machine learning](/concepts/security/ai-security.md)
- [Least privilege and defense in depth](/concepts/security/least-privilege.md)
- [Data governance and data quality](/concepts/data/data-governance-quality.md)
- [Security controls](/concepts/security/security-controls.md)
- [k-anonymity](/concepts/security/k-anonymity.md)
- [Agent memory](/concepts/ai-ml/agent-memory.md)
- [Generative models (VAE, GAN, diffusion, autoregressive)](/concepts/ai-ml/generative-models.md)
