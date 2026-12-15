---
type: Paper Summary
title: 'Active Tool Discovery and Retrieval for LLM Agents: From Relevance to Execution'
description: Showing an LLM agent its unmet prerequisites does not make it retrieve them; letting a dependency model pick
  the next tool lifts completion.
resource: https://arxiv.org/abs/2612.22756
tags:
- ai-ml
- ai-agent
- agent-harness
- model-context-protocol
- embedding
- semantic-search
- model-evaluation
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-15T06:47:00-03:00'
sources:
- resource: https://arxiv.org/abs/2612.22756
  title: 'Active Tool Discovery and Retrieval for LLM Agents: From Relevance to Execution'
  author: Mohammad Asadolahi, Amirfarhad Farhadi, Azadeh Zamanifar, Touraj BaniRostam, Samira Talebi
status: stable
source_url: https://arxiv.org/abs/2612.22756
source: arXiv
source_type: arxiv
published: '2026-12-14'
domain: ai-ml
concepts:
- ai-agent
- agent-harness
- model-context-protocol
- embedding
- semantic-search
- model-evaluation
selected_by: theme (arXiv)
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/437baf74172d813380cfd9b57ed5470e
---

# Active Tool Discovery and Retrieval for LLM Agents: From Relevance to Execution

## 🎯 In one sentence
Shown its unmet prerequisites, an LLM agent still chose an off-frontier next tool in 80.1% of decisions, but letting an execution-dependency model choose the next retrieval target raised PlanBench-XL task completion from 8.3% to 56.7% in a prespecified intervention.

## ❓ The problem
An LLM agent working over a large tool catalog, such as MCP servers or Agent Skills, can see only the tools that retrieval has surfaced so far, and retrieval is budgeted (here, 20 retrievals per task). The usual method ranks tools by how similar their descriptions are to the task text. That works when the task names the capability, but it fails when the step that completes the task needs an input whose producer the task never mentions: a refund-status tool may need a return-request identifier that only another tool can produce. In this note, a producer is a tool whose main output is a given kind of value, and a reference route is a catalogued chain of tools that finishes the task. On PlanBench-XL, a long-horizon retail benchmark with 1,665 tools and noisy look-alikes, task-text retrieval exposed no complete reference route in any of the 146 tasks evaluated. The hard part is deciding, mid-run, which missing capability to fetch next, and whether a language model or the task's dependency structure should make that choice.

## 💡 The idea
The key insight is that the next thing to retrieve should be determined by what execution is missing, not by what the task text sounds like. When a step stalls on an input the agent does not hold, the controller works backward from the goal through the tools it already knows, collects the input kinds still unmet (the "eligible frontier"), and searches for a producer of the first one without yet knowing which tool that will be. The authors give no analogy; their illustration is the refund case. An order ID is held, a return-request ID is needed, so the query asks for a tool that takes the order ID and returns the return-request ID. The central claim is a distinction between exposure and governance: showing the model the frontier is not the same as letting the frontier decide what it retrieves.

## ⚙️ How it works

### Selector and renderer
Each retrieval query is split into two decisions. The selector π picks the output kind the agent needs next, given the agent state, and the renderer ψ turns that kind into query text. The state s_t bundles the task, the inferred goal kind, accepted values, surfaced tools, interaction history, remaining budgets and the current dependency model. Because the two decisions are separate, the authors can swap only the selector while the retriever (Qwen3-Embedding-0.6B, top-50 by cosine similarity) and the query template stay fixed.

```text
q_t = ψ(z_t, s_t)
z_t = π(s_t)
```

Here q_t is the retrieval query at step t and z_t is the output kind sought, a label for a type of value rather than a named tool. π is the target-choice policy under study, ψ is the renderer that writes the query, and s_t is the state both read.

### Backward acquisition (ToolDerive's controller)
When typed execution stalls, the controller regresses from the goal through an incomplete derivation. Its unresolved leaves become candidate kinds, minus those the retry and usability rules exclude, and they are ordered by similarity to what the agent already holds. The first eligible kind becomes the target, and the producer query names up to two held or derivable kinds as anchors. The language model interprets retrieved interfaces and helps resolve aliases, but target selection and query construction happen in code, and each kind gets at most two producer queries.

```text
c_t(z) = max over h in A_t of sim(h, z)      (c_t(z) = 0 when A_t is empty)
z_t    = first(F_t)
L_t    = Top≤2(A_t ; h ↦ sim(h, z_t))
query  = "tool that takes [anchors] and returns [target]"
```

A_t is the set of kinds held or currently derivable, sim is a similarity score between kind labels, and F_t is the ordered eligible frontier. L_t is the set of at most two anchor kinds, and the input clause is omitted when no anchors exist.

### Measuring the gap and the route gain
The gap is a counting measure: over a set S of evaluated states, it counts how often the target a writer actually declares falls outside the frontier. Route gain asks how much one retrieval reduces the number of tools still missing from the closest official route. Both are averaged within each task first and then across tasks, so every task carries equal weight. The gap of 80.1% reported below is this count over 321 states.

```text
Gap(W)        = |S|^-1 * sum over s_t in S of 1{ẑ_W(s_t) not in F_t}
m_i(D)        = min over P in P_i of |P \ D|
Δ_i(D_t, q_t) = m_i(D_t) − m_i(D_t ∪ R_k(q_t))
```

ẑ_W(s_t) is the target writer W declares at state s_t, F_t is the frontier, and 1{·} equals 1 when its condition holds. P_i is the set of surviving official routes for task i, and m_i(D) is the fewest tools still missing from the best route given the retrieved set D. R_k(q_t) is the top-k result of query q_t, and Δ_i is the one-step route gain.

## 🧪 Evidence

| Setting | Baseline | This paper | Metric |
|---|---|---|---|
| Writer shown the frontier, no instruction (321 states) | Free-form request: 47/321 (15%) on-frontier | Frontier-exposed writer: 64/321 (19.9%) on-frontier; 257 off-frontier (80.1%) | On-frontier target selection |
| Explicit frontier instruction (321 states) | Frontier-exposed writer: 64/321 (19.9%) | Explicit instruction: 246/321 (76.6%) | On-frontier target selection (abstract: 77%) |
| Route gain, six policies (321 states, top-50) | Frontier-exposed writer: 0.2825 | Execution-grounded controller: 0.6907 | Task-equal one-step route gain |
| Fixed-template replay (319 states) | Matched non-frontier alternative: 0.5288 | Execution-derived target: 0.6677, +0.1389 (95% CI [0.0905, 0.1921]) | Task-equal route gain |
| Prespecified end-to-end (60 tasks) | Frontier-exposed writer: 5/60 (8.3%) | Execution-grounded controller: 34/60 (56.7%) | Tasks solved; +48.3 points, 95% paired CI [33.3, 63.3], exact McNemar p = 4.2 × 10⁻⁷ |
| Shared harness, official scorer (75 tasks) | BRIA released code: 13/75 (17.3%) | ToolDerive: 53/75 (70.7%) | Official success; +53.3 points, paired CI [38.7, 66.7] |
| Shared harness, BRIA-style scorer (75 tasks) | BRIA released code: 12/75 | ToolDerive: 51/75 | BRIA-style success; +52.0 points, paired CI [37.3, 65.3] |
| Full PlanBench-XL set (146 tasks) | Task-text retrieval: no complete route in any task | ToolDerive: 103/146 (70.5%); complete route in 117 (80.1%) | Official success, Wilson 95% CI [62.7, 77.3] |
| MCP-Atlas (49 tasks) | MCP-Zero: 0.547 (20/49 passed); BRIA: 0.401 (15/49) | ToolDerive: 0.797 (34/49 passed) | Mean claim coverage, primary judge |

The fixed-state results isolate target choice. With query rendering held constant, the execution-derived target beats the matched alternative by +0.1389 and a within-task shuffle of targets by +0.1247, which the authors read as evidence that a target must match the current state, not only be generally useful. The cleanest causal test is the prespecified 60-task intervention, where the only changed element is who picks the target. The 75-task gap is far larger but compares against BRIA's released code under one backbone (gpt-6-luna at maximum effort) and one retriever, and the Gemini 3.1 Flash-Lite run is reported only in the appendix.

## ⚠️ Limitations
- The controlled evidence comes from PlanBench-XL, a single retail benchmark whose typed tasks are identifier lookups through linked records and whose tools expose one main output datatype. Generalization to interfaces without declared types is untested.
- Label consistency is within-sample: the 99.0% output and 95.2% input agreement with canonical datatypes uses mappings fitted on the same cards.
- Adherence is measured by normalized-label matching rather than semantic equivalence, so paraphrases may count as off-frontier. The authors also note that an off-frontier target is not necessarily incorrect.
- The frontier held a single unmet kind in 316 of 321 states, so prioritization among several simultaneous prerequisites is barely tested.
- Execution-grounded acquisition does not minimise model usage per attempted task, and the paper does not compare directly with other dependency-aware retrieval methods.
- The MCP-Atlas evaluation does not isolate the contribution of execution-grounded target selection.
- 🔎 Added context: PlanBench-XL runs its tools in a simulated environment, so the behaviour of real APIs (authentication, rate limits, partial outages) is not tested here.
- 🔎 Added context: the MCP-Atlas judges (gpt-6-luna as primary, gpt-6-sol as blinded second) come from the same model family as the agent backbone; the second-judge check only partly addresses this shared family.

## 🏗️ What it means for building systems
This is my interpretation, not the authors' claim. The controller would sit between the agent loop and the tool registry, deciding which tool to fetch when a step stalls, and it needs a dependency model built from each tool's input and output types. The method depends on declared output types, so an MCP catalog with free-text descriptions would need a labelling pass first, which is a cost in itself. Expect more model calls per attempted task (38.2 versus 24.7 for BRIA), though fewer per successful task (54.0 versus 142.4). Before trusting it, I would replay my own tool catalog in shadow mode and log every acquisition decision, so that a wrong retrieval target can be traced.

## 🔑 Key takeaways
- Showing an agent its unmet prerequisites is not enough: when the writer chose freely, 257 of 321 targets (80.1%) fell off the frontier.
- Explicit instruction lifted on-frontier selection to 246/321 (76.6%), but the controller that takes the target directly from the frontier reached the highest route gain, 0.6907 against 0.2825 for the frontier-exposed writer.
- Backward acquisition did most of the discovery work: 70 of 73 complete-route discoveries (95.9%) happened during it, with a median of 8 retrievals.
- In the prespecified 60-task intervention, only the target-selection policy changed, and completion moved from 5/60 (8.3%) to 34/60 (56.7%).
- On 75 PlanBench-XL tasks, official success was 53/75 (70.7%) against 13/75 (17.3%) for BRIA's released code, at a higher model-request count per attempted task (38.2 versus 24.7).
- The evidence covers one benchmark family and one main backbone, so treat it as strong support for the design choice rather than a general result.

## 📚 Reading plan
### From the paper
- [BRIA (released code)](https://github.com/megagonlabs/BRIA) — the principal comparator, where the language model chooses the retrieval target; read it to see the design the paper argues against.
- [Explore Separately, Adopt Selectively (BRIA paper)](https://arxiv.org/abs/2610.22688v2) — the method and reasoning behind the main baseline.
- [MCP-Zero](https://arxiv.org/abs/2506.01056) — model-directed active tool discovery, the second baseline.
- [MCP-Atlas](https://arxiv.org/abs/2602.00933v3) — the real-MCP-server benchmark behind the second set of results.
- [PlanBench-XL](https://aclanthology.org/2026.emnlp-main.385/) — the long-horizon tool-use benchmark that carries the controlled experiments.
- [Reverse Chain](https://aclanthology.org/2024.findings-naacl.22/) — backward reasoning for multi-API planning, the closest older idea.
### To go further
- Backward service composition in semantic web services — the lineage of requirement-driven discovery the paper builds on.
- Retrieval completeness for tool retrieval (Qu et al., CIKM 2024) — why task-text retrieval can miss the intermediate tools a task needs.

## 🔗 Concepts
- [AI agent](/concepts/ai-ml/ai-agent.md)
- [Agent harness](/concepts/ai-ml/agent-harness.md)
- [Model Context Protocol (MCP)](/concepts/ai-ml/model-context-protocol.md)
- [Embedding](/concepts/ai-ml/embedding.md)
- [Semantic search](/concepts/ai-ml/semantic-search.md)
- [Model evaluation and metrics](/concepts/ai-ml/model-evaluation.md)
