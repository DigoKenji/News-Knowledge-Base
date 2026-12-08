---
type: Paper Summary
title: 'Many Benign Errors are Better than A Few Severe Ones: Evaluating Hallucination Severity'
description: Hallucinations in LLM summaries vary in severity; severity-aware evaluation reverses model rankings, and LLM
  judges miss plausible errors.
resource: https://arxiv.org/abs/2612.11636
tags:
- ai-ml
- hallucination
- llm-as-a-judge
- model-evaluation
- large-language-model
- open-weight-model
- inter-annotator-agreement
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-08T06:47:00-03:00'
sources:
- resource: https://arxiv.org/abs/2612.11636
  title: 'Many Benign Errors are Better than A Few Severe Ones: Evaluating Hallucination Severity'
  author: Sanjana Ramprasad, Pranav Mani, Chenhao Tan, Byron C. Wallace, Elisa Ferracane
status: stable
source_url: https://arxiv.org/abs/2612.11636
source: arXiv
source_type: arxiv
published: '2026-12-07'
domain: ai-ml
concepts:
- hallucination
- llm-as-a-judge
- model-evaluation
- large-language-model
- open-weight-model
- inter-annotator-agreement
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/430baf74172d81deb956f7eb9abe87b8
---

## 🎯 In one sentence
Hallucinations in LLM summaries differ in severity, and rating severity can reverse a model ranking: GPT-4 has more flagged hallucinated spans per summary than Mistral-7B (3.63 vs 2.75), yet its spans are rated less implausible and less impactful.

## ❓ The problem
Summarization factuality is usually scored as binary: a claim is either supported by the source document or it is not. Modern LLMs often write inferences that go beyond the source, such as a reasonable conclusion the text never states. A binary label treats a harmless inference and a fabricated medication dose the same way, so a team that ranks models by hallucination rate can pick the wrong model. Here a "span" is the shortest piece of summary text that is wrong, and "inter-annotator agreement" (Cohen's kappa) measures how often two human raters agree after correcting for chance. Severity is hard to measure because human raters apply different internal thresholds for what counts as an error, so the same text can get different labels.

## 💡 The idea
The authors split severity into two questions instead of one score. Implausibility asks how reasonable the claim is given the source and general knowledge, meaning whether a reader would arrive at the same interpretation. Impact asks how much harm or misunderstanding would follow if the claim were believed. Their pilot showed raters were answering different questions with one scale: some judged how likely an inference was, others how harmful an error would be. Rating each span on both separate axes keeps distinctions that a single score collapses, so a claim can be plausible and dangerous, or implausible and harmless.

## ⚙️ How it works
### Severity framework and annotation protocol
Annotators first mark the minimal inconsistent spans in each summary, then rate each span independently on two dimensions. Implausibility has three answers: Likely (the only possible interpretation), Somewhat likely (several interpretations are comparably plausible), and Not likely (other interpretations are more plausible). Impact has two answers, low or high. The data are GenAudit's split of 504 summaries from six generating models over XSum news, Reddit posts and ACI-Bench doctor-patient conversations, each annotated by three linguistically trained annotators selected by a screening test on 10 examples. The result is a released benchmark with severity labels for source-grounded claim verification.

### Severity-based model comparison
For each generating model, the authors compute the conventional rate (hallucinated spans flagged per summary) and the mean implausibility and impact of its spans. To test whether the two rankings agree, they run 2,000 bootstrap resamples of source documents, keeping all six model summaries of a document together so comparisons stay paired. Their claim is that a model can rank worse on rate and better on severity, and this holds across resamples for the GPT-4 comparisons.

### LLM as span detector and severity rater
Ten judge models are prompted with the source and the summary to list inconsistent spans and to rate each span's implausibility and impact in a single pass. Detection is scored as span-level F1 against spans marked by all annotators, with precision and recall reported separately. Severity is scored as agreement with the majority human label, but only on spans that both the judge and at least two humans flagged. The authors then split recall by human-rated implausibility and impact to see which kinds of errors the judges miss.

## 🧪 Evidence
| Setting | Baseline | This paper | Metric |
|---|---|---|---|
| GPT-4 vs Mistral-7B | Spans per summary: GPT-4 3.63, Mistral 2.75 (GPT-4 looks worse) | GPT-4 has lower implausibility in 100% and lower impact in 96.8% of bootstrap resamples | Spans per summary; mean severity ratings |
| GPT-4 vs LLaMA-7B | Spans per summary: GPT-4 3.63, LLaMA-7B 2.89 | GPT-4 has lower implausibility in 98.9% and lower impact in 98.0% of resamples | Spans per summary; mean severity ratings |
| GPT-4 vs Falcon-7B | Spans per summary: GPT-4 3.63, Falcon-7B 3.73 (overlapping intervals, indistinguishable) | Implausibility 1.78 vs 2.40; impact 1.40 vs 1.69 (non-overlapping CIs) | Mean implausibility and impact |
| Severity of all hallucinated spans | Binary: every span counts as one hallucination | 29.2% highly implausible and high impact; 34.9% plausible and low impact; 29% moderately implausible, 57% of those high impact | Share of spans |
| Annotator agreement on spans flagged by all three vs. one | Presence only (binary) | Implausibility 0.83 vs 0.58; impact 0.88 vs 0.68 | Mean severity rating |
| Annotator 2 threshold | Flags about half as many spans as the other two | 85% of its flagged spans rated high impact; 67% of these highly implausible | Share of flagged spans |
| Human annotator agreement | None reported | Kappa 0.48 (implausibility, moderate); 0.25 (impact, fair) | Pairwise Cohen's kappa |
| LLM span detection | Llama3.1-70B: F1 0.47 (next best) | GPT-5.1 (reasoning): F1 0.49 | Span-level F1 |
| Implausible high-impact spans | Plausible and somewhat plausible: mean recall 0.28 and 0.32 | Implausible: mean recall 0.5 | Recall |
| Judge severity agreement | GPT-5.1: 37.5% implausibility, 51.3% impact | Qwen2.5-72B: 80.9% implausibility, 83.1% impact (despite F1 0.21) | Percent agreement with humans |

The severity result rests on one dataset with 504 summaries, three annotators per summary, and six generating models of 64 to 89 summaries each. The ranking reversal is shown for GPT-4 against three models, and the Falcon-7B comparison is an overlapping-interval case. The paper runs no ablation that tests two dimensions against one score; the case for splitting them rests on the pilot discussion. Judge severity agreement is computed only on spans both sides found, so those percentages describe the easier errors.

## ⚠️ Limitations
- The authors note that implausibility and impact may not capture every relevant severity aspect, and that domain-specific changes may be needed for real risk assessment.
- The authors note that severity ratings may depend on annotator background and domain expertise, and that annotation is time-intensive and costly ($25-$30/hour for linguistically trained annotators), which limits scale.
- The authors say LLM severity ratings need further validation on spans that humans found and LLM judges missed.
- 🔎 Added context: The paper describes linguistic training for its annotators but not clinical training, yet the doctor-patient domain is where the paper's own examples say severity matters most.
- 🔎 Added context: Severity agreement for judges is measured only on spans the judge also detected, and recall is lower for subtle errors. The headline agreement figures therefore likely overstate how well judges rate the subtle errors they miss.

## 🏗️ What it means for building systems
This is interpretation, not the authors' claim. A severity label could sit beside a binary faithfulness check in an evaluation pipeline: each flagged claim gets an implausibility and an impact label, and the release gate looks at high-impact spans rather than total span count. The costs are human annotation up front (the paper used three trained raters per summary plus a screening round) and ongoing validation of any LLM judge against those humans. To trust it you would need labels on your own domain, measured agreement on your own content (the paper's fair impact kappa of 0.25 is a warning), and evidence that judges catch high-impact errors that they currently miss.

## 🔑 Key takeaways
- Hallucination rate alone can rank models wrongly. GPT-4 flags more spans per summary than Mistral-7B (3.63 vs 2.75), but its spans are rated less implausible and less impactful in 100% and 96.8% of bootstrap resamples.
- Two models can have the same error rate and different risk. GPT-4 and Falcon-7B have overlapping rates (3.63 vs 3.73), but Falcon's implausibility is 2.40 against 1.78 and its impact is 1.69 against 1.40.
- Disagreement among annotators is concentrated in borderline cases. Spans flagged by all three annotators average 0.83 on implausibility and 0.88 on impact, against 0.58 and 0.68 for spans flagged by only one.
- LLM judges catch obvious errors better than plausible ones. Recall on implausible high-impact spans is 0.5, against 0.28 and 0.32 for plausible and somewhat plausible spans.
- Detection and severity rating come apart. The best detector (GPT-5.1 reasoning, F1 0.49) is among the weakest raters on implausibility (37.5%), while Qwen2.5-72B (F1 0.21) reaches 80.9% and 83.1% agreement.
- Treat severity labels as a noisy signal. Impact agreement between humans is only fair (kappa 0.25), and judges underestimate impact far more often than they overestimate it.

## 📚 Reading plan
### From the paper
- [Hallucination severity annotations dataset (Hugging Face)](https://huggingface.co/datasets/srampras/hallucination-severity-annotations) - the released benchmark; check the agreement and per-model numbers yourself.
- [Ramprasad et al., 2024, circumstantial hallucinations in dialogue summarization](https://aclanthology.org/2024.acl-long.677/) - the authors' earlier work on inferences that are not literally in the source.
- [TofuEval (Tang et al., 2024)](https://aclanthology.org/2024.naacl-long.251/) - source of the Figure 1 example and of the view that hallucinations are nuanced meaning shifts.
- [Cao et al., 2022, hallucinated but factual](https://aclanthology.org/2022.acl-long.236/) - the factuality-versus-hallucination framing the paper contrasts with.
- [Pavlick and Kwiatkowski, 2019, inherent disagreements in textual inference](https://aclanthology.org/Q19-1043/) - the argument that annotator disagreement signals ambiguity, which the paper uses to read its agreement data.
- [Vectara blog, why DeepSeek-R1 hallucinates so much](https://www.vectara.com/blog/why-does-deepseek-r1-hallucinate-so-much) - the authors' motivation for the rate debate; a vendor blog, not peer-reviewed.

### To go further
- GenAudit (Krishna et al., 2024, arXiv:2402.12566) - the span-level factuality benchmark this dataset extends.
- Goyal and Durrett (2021), annotating fine-grained factuality in summarization (arXiv:2104.04302) - the paper's source for why inferences and implicatures are hard to label.
- Cohen's kappa and how to read it - needed to judge whether 0.48 and 0.25 are good enough for your own labels.
- Validating LLM-as-a-judge against human labels - how to check a judge on the spans humans found, including the ones the judge missed.

## Concepts
- [Hallucination](/concepts/ai-ml/hallucination.md)
- [LLM-as-a-judge](/concepts/ai-ml/llm-as-a-judge.md)
- [Model evaluation and metrics](/concepts/ai-ml/model-evaluation.md)
- [Large language model and foundation model](/concepts/ai-ml/large-language-model.md)
- [Open-weight model](/concepts/ai-ml/open-weight-model.md)
- [Inter-annotator agreement](/concepts/data/inter-annotator-agreement.md)
