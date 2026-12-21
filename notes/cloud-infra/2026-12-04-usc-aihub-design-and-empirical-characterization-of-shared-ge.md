---
type: Paper Summary
title: 'USC AIHub: Design and Empirical Characterization of Shared Generative AI Infrastructure for Higher Education'
description: Four H100s can serve a university's shared AI for chat, APIs and RAG, but agents cost far more time and first-token
  latency rises with concurrency.
resource: https://arxiv.org/abs/2612.06141
tags:
- cloud-infra
- rag
- ai-gateway
- ai-agent
- inference-tradeoffs
- latency-throughput
- local-inference
- open-weight-model
- llm-as-a-judge
- model-evaluation
- large-language-model
- answer-coverage
- abstention
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-04T06:47:00-03:00'
sources:
- resource: https://arxiv.org/abs/2612.06141
  title: 'USC AIHub: Design and Empirical Characterization of Shared Generative AI Infrastructure for Higher Education'
  author: Nathan Elger, Jun Zhou, Ben Torkian, Adam Frederiksen, Myk Milligan, Bob Doran, David Reddy, Paul Sagona et al.
status: stable
source_url: https://arxiv.org/abs/2612.06141
source: arXiv
source_type: arxiv
published: '2026-12-03'
domain: cloud-infra
concepts:
- rag
- ai-gateway
- ai-agent
- inference-tradeoffs
- latency-throughput
- local-inference
- open-weight-model
- llm-as-a-judge
- model-evaluation
- large-language-model
- answer-coverage
- abstention
- quantization
- model-serving
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/42cbaf74172d81bfabdbcf26035203c5
---

## 🎯 In one sentence
A pilot university AI service on one server with four NVIDIA H100 GPUs handles chat, API, coding-agent, retrieval and image workloads, and its best MMLU model reaches 92.7% end-to-end task success, but the paper shows that accuracy, coverage, latency and agent cost trade off against each other.

## ❓ The problem
Universities want generative AI for teaching, research and software work. Running a separate model deployment for each group is hard to maintain, while depending only on external APIs limits control over data, usage and capacity planning. A shared campus service can pool expensive GPUs (graphics processors) and offer one set of interfaces, but it must serve several models with different sizes and serving engines, handle authentication, keep interactive response times acceptable, and support workloads with very different resource needs. Two measures matter for users and are easy to miss: answer coverage (how often the model returns a usable answer at all) and tail latency (the slow end of response times, reported here as the 99th percentile, P99).

## 💡 The idea
The authors do not propose a new model. They integrate existing open-source parts (Open WebUI, LiteLLM, Ollama and vLLM) into one service and then measure how four representative workloads behave on that shared hardware. The key point is that a single accuracy number hides what users experience: a model can be accurate whenever it answers and still fail users if it often returns nothing, and retrieval or agents can raise quality while adding large amounts of time and tokens. The paper therefore reports correctness, coverage, latency, grounding and abstention side by side. The authors give no analogy.

## ⚙️ How it works
### Two-plane deployment (contribution i)
Users reach a lightweight portal virtual machine (4 vCPU, 7.5 GiB RAM, no GPUs) that runs nginx with TLS, Open WebUI, a LiteLLM gateway and Postgres. The portal authenticates, meters and routes requests, and its CPU sits about 99% idle. Model work runs on a separate compute plane: one Lenovo server (NODE029) with four NVIDIA H100 80 GB GPUs, reached through an encrypted link from the HPC login node. In the evaluated setup, GPU 0 serves GPT-OSS-20B through vLLM for coding and API use, GPUs 1 and 2 host Ollama models (Qwen, Nemotron, Gemma and Llama), and GPU 3 is unused after an image-generation stack was removed. A scheduler that lets vLLM jobs use spare cluster GPUs is only a proposed extension.

### Serving and routing stack
Open WebUI is the interactive front end: chat, custom model presets and Knowledge collections. LiteLLM sits between clients and the model servers, routes requests and mediates API keys; the authors say it is configured for usage tracking, budgets and content controls but did not audit those functions. vLLM and Ollama are the engines that run the models. vLLM builds on PagedAttention, a memory-management method for [model serving](/concepts/ai-ml/model-serving.md). The paper stresses that an API call to a base model is not the same as a request to a Knowledge-enabled Open WebUI preset, which is mediated by Open WebUI and does not appear as a LiteLLM model ID.

### Retrieval path (RAG)
Retrieval-augmented generation (RAG) means finding relevant documents at question time and putting them in the model's prompt, so it answers from that text rather than from memory alone. Here, documents are split into chunks, embedded and stored in an Open WebUI collection; the user's question retrieves matching chunks, and the model answers with them. In the SciQ test, the collection held only supporting passages, with questions and answer keys withheld. In the institutional-document test, only the six source documents were loaded. The RAG endpoint returns source metadata for every request, but the authors note that metadata presence does not prove the passages were relevant or that the answer was faithful to them.

### Evaluation workloads and metrics (contributions ii to vi)
The evaluation asks four application-level questions, plus a backend load test. MMLU sends 50 questions from each of six subjects to five deployed models with a constrained four-choice prompt. HumanEval compares one direct call to GPT-OSS-20B with Codex running on the same vLLM model, where Codex can read files, run tests and revise. The paper defines its MMLU metrics as follows:

```text
answer accuracy = correct responses / valid responses
answer coverage = valid responses / all requests
task success    = correct responses / all requests
```

Valid means the response is well formed and not missing or failed. Task success is the strictest metric because malformed, missing and failed responses count as unsuccessful. For HumanEval, the principal metric is:

```text
HumanEval pass rate = tasks passing all tests / 164
```

Every task is checked with independent tests in restricted Docker containers. The authors also define an expected-document hit (the retrieved text contains the matching SciQ document identifier), but state that it is a retrieval diagnostic, not proof that the model relied on the evidence.

## 🧪 Evidence
| Setting | Baseline | This paper | Metric |
|---|---|---|---|
| MMLU, 300 requests per model | GPT-OSS 20B: 91.3% task success, 0.62 s median latency | Nemotron 33B: 92.7% task success, 1.38 s median latency | Task success; median request latency |
| MMLU, accuracy on valid answers | Gemma 12B: 91.5% | Qwen 35B: 95.6% (but 87.7% task success, 91.7% coverage) | Answer accuracy |
| HumanEval, 164 tasks (contribution iii) | Codex run 1: 68/164 (41.5%); run 2: 78/164 (47.6%) | Direct GPT-OSS-20B: 151/164 (92.1%) | Tasks passing all tests |
| HumanEval, runtime and tokens | Direct: 1.35 s median, 752 reported tokens per task | Codex run 1: 23.0 s median, 189,284 reported tokens per task | Runtime; reported tokens |
| SciQ, 99 covered questions (contribution iv) | Baseline Qwen: 93/99 (93.9%), 2.58 s median | RAG: 98/99 (99.0%), 1.59 s median | Correct answers; latency |
| SciQ, 201 outside-corpus questions | Baseline: 195/201 (97.0%), 2.55 s median | RAG: 195/201 (97.0%), 5.64 s median | Correct answers; latency |
| SciQ, all 300 questions | Baseline: 288/300 (96.0%) | RAG: 293/300 (97.7%) | Correct answers |
| Institutional documents, 72 single-document questions | Baseline: 2/72 (2.8%) | RAG: 38/72 (52.8%) | Correct answers (provisional AI grading) |
| Institutional documents, 12 cross-document questions | Baseline: 0/12 (0.0%) | RAG: 1/12 (8.3%) | Correct answers |
| Institutional documents, all 96 questions | Baseline: 14/96 (14.6%), 5.25 s median | RAG: 51/96 (53.1%), 7.45 s median | Task success (correct abstentions count) |
| Synthetic visual, with image (360 records, contribution v) | Forced no-image: Qwen 35B 93/360 (25.8%); Gemma 12B 77/360 (21.4%) | Qwen 35B 360/360; Gemma 12B 360/360 | Correct answers |
| Synthetic visual, counterfactual pairs (60 per model) | Not applicable | Qwen 35B 60/60; Gemma 12B 60/60 | Both variants correct |
| vLLM backend, GPT-OSS-20B (contribution vi) | Concurrency 1: 324.33 output tokens/s, 14.18 ms median TTFT | Concurrency 64: 5,455.95 output tokens/s, 441.24 ms median TTFT | Output tokens/s (16.8-fold); time to first token |

The MMLU table shows why one metric is not enough: Llama 3.1 8B answers every request (100.0% coverage) but reaches only 47.7% task success. Across the other workloads, retrieval helps mainly where the baseline lacks the knowledge. On SciQ, where the baseline already passes 96.0%, RAG adds little, while on recent institutional documents task success rises from 14.6% to 53.1%. The authors also report that the 16.8-fold throughput gain between concurrency 1 and 64 comes with a 31.1-fold rise in median first-token time; the text gives 0.624 s for GPT-OSS-20B latency where Table 1 shows 0.62 s.

These results do not establish statistical significance or causation. The authors say the five-question covered-SciQ gain is not statistically significant, and the institutional and visual samples are small (12 cross-document items, one run per setting). The HumanEval comparison measures a single call against an agent that can run tests, not a model comparison. The visual tasks are simple and template-based, and the authors say they are probably too easy to separate stronger vision models.

## ⚠️ Limitations
- The model comparison is confounded by capacity, [quantization](/concepts/ai-ml/quantization.md) or inference settings, serving engine, GPU assignment and shared load.
- The MMLU test covers 300 questions in six subjects per model and does not measure teaching effectiveness.
- HumanEval may underrepresent agent value on larger repositories; only two full Codex runs exist (41.5% and 47.6%), and the seven-task repeat study is exploratory.
- The SciQ corpus was built from test-set support passages, which creates a deliberately favourable condition; string matching on the expected document can miss adequate alternative evidence.
- The recent-document benchmark is small and manually built; its grades are provisional ChatGPT judgments, not human annotations, and unanswerable labels need independent checks.
- The visual dataset is synthetic and template-driven, with clear labels and simple maximum or sequence questions; perfect scores suggest a ceiling.
- The vLLM test is one run per setting, uses synthetic fixed-length prompts, and bypasses LiteLLM and Open WebUI, so it is not end-to-end performance.
- Not reported: per-request latency distributions, GPU utilisation, energy use, a production gateway load test, student outcomes, or an independent security audit.
- 🔎 Added context: The cross-document row rests on 12 questions, so one correct answer moves the rate by 8.3 percentage points. Treat such rows as signals to investigate, not stable rates.
- 🔎 Added context: The paper counts an abstention as success only for items designated unanswerable. A wrong confident answer and a wrong refusal cost users differently, and the metrics do not price either.

## 🏗️ What it means for building systems
This is interpretation, not the authors' claim. The reusable idea is the split between a thin, CPU-only portal that handles authentication, metering and routing, and GPU backends behind it that can be swapped or scheduled, which is where the authors' proposed scheduled-inference extension would plug in. The costs are concrete: retrieval raised median latency for recent documents from 5.25 s to 7.45 s, and the agent used 189,284 reported tokens per HumanEval task against 752 for direct generation. Before trusting such a service, you would want coverage and tail latency reported beside accuracy, blinded human grading of answers, retrieval audits that check the right passage was used, and a repeated load test through the full gateway stack.

## 🔑 Key takeaways
- Judge a shared AI service on coverage and latency as well as accuracy: Qwen 35B has 95.6% answer accuracy but 87.7% task success, and GPT-OSS-20B reports 91.3% task success at a 0.62 s median.
- Agentic coding is expensive on small tasks: the first Codex run passed 41.5% of HumanEval versus 92.1% for direct generation, at 23.0 s median runtime versus 1.35 s.
- RAG matters most where the model lacks knowledge: recent institutional-document task success rose from 14.6% to 53.1%, while SciQ rose only from 96.0% to 97.7%.
- Retrieval adds latency: median response time rose from 5.25 s to 7.45 s on institutional documents and from 2.55 s to 5.64 s on outside-corpus SciQ questions.
- Concurrency buys throughput at the cost of responsiveness: output throughput on the local vLLM backend rose from 324.33 to 5,455.95 tokens/s (16.8-fold) between concurrency 1 and 64, while median time to first token rose from 14.18 ms to 441.24 ms.
- Give models a way to abstain and measure it separately: both multimodal models gave NOT_VISIBLE on all 360 no-image requests, and the authors say abstention must be scored apart from factual correctness.

## 📚 Reading plan
### From the paper
- [Ollama](https://ollama.com) — the model-hosting engine on GPUs 1 and 2, which serves the Qwen, Nemotron, Gemma and Llama models.
- [LiteLLM](https://github.com/BerriAI/litellm) — the gateway that routes requests and mediates API keys in front of both engines; read it to see what a shared gateway does.
- [Open WebUI](https://github.com/open-webui/open-webui) — the chat front end and the Knowledge collections behind the RAG results.
### To go further
- PagedAttention, the memory-management method for LLM serving (Kwon et al., SOSP 2023) — the basis of vLLM's throughput behaviour.
- Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (Lewis et al., NeurIPS 2020) — the original RAG formulation the paper builds on.
- Evaluating Large Language Models Trained on Code (Chen et al., 2021) — the HumanEval benchmark and its functional-test method.
- Measuring Massive Multitask Language Understanding (Hendrycks et al., ICLR 2021) — the MMLU benchmark used for the model comparison.
- Crowdsourcing Multiple Choice Science Questions (Welbl et al., 2017) — the SciQ dataset and its supporting passages.
- Carolina Guide: A Multi-Agent RAG System with Institutional Guardrails (cited as reference 7) — an example of an application that would consume this kind of shared infrastructure.
- Designing Safety-Constrained LLM Systems for Public Health Information Access (Torkian and Zhou, 2026) — the guardrail and operational-control work the paper says it does not measure.
- Hyperion: an AI-powered HPC cluster for sciences and humanities research (Zhou et al., 2026) — a complementary institutional infrastructure approach from the same group.

## Concepts
- [Retrieval-augmented generation](/concepts/ai-ml/rag.md)
- [AI gateway](/concepts/ai-ml/ai-gateway.md)
- [AI agent](/concepts/ai-ml/ai-agent.md)
- [Inference throughput/latency/cost](/concepts/ai-ml/inference-tradeoffs.md)
- [Latency, throughput and tail latency](/concepts/backend-systems/latency-throughput.md)
- [Local inference](/concepts/ai-ml/local-inference.md)
- [Open-weight model](/concepts/ai-ml/open-weight-model.md)
- [LLM-as-a-judge](/concepts/ai-ml/llm-as-a-judge.md)
- [Model evaluation and metrics](/concepts/ai-ml/model-evaluation.md)
- [Large language model and foundation model](/concepts/ai-ml/large-language-model.md)
- [Answer coverage](/concepts/ai-ml/answer-coverage.md)
- [Abstention](/concepts/ai-ml/abstention.md)
- [Quantization](/concepts/ai-ml/quantization.md)

## 🔗 Concepts
- [Model serving](/concepts/ai-ml/model-serving.md)
