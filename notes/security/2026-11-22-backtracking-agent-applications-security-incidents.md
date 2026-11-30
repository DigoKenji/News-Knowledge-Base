---
type: Paper Summary
title: Backtracking Agent Applications Security Incidents
description: Origin backtracks agent-application incidents to their entry point using inferred function regions, correct in
  all eight tested incidents.
resource: https://arxiv.org/abs/2611.26525
tags:
- security
- ai-agent
- agent-memory
- indirect-prompt-injection
- rag
- multi-agent-orchestration
- memory-poisoning
- information-flow-control
generated:
  by: claude-haiku (Project_News Monday review, re-expanded from the full text)
  at: '2026-11-30T06:47:00-03:00'
sources:
- resource: https://arxiv.org/abs/2611.26525
  title: Backtracking Agent Applications Security Incidents
  author: Yicheng Cai, Taegyu Kim, Peng Liu
status: stable
source_url: https://arxiv.org/abs/2611.26525
source: arXiv
source_type: arxiv
published: '2026-11-19'
domain: security
concepts:
- ai-security
- indirect-prompt-injection
- memory-poisoning
- ai-agent
- rag
- incident-response
- information-flow-control
- observability
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/420baf74172d8139a64adaef06d9f6e4
---

## 🎯 In one sentence
Across eight attack incidents in five popular agent applications, an analyst using Origin identified the compromise entry point in all eight, while Joern and CodeQL, even when handed the correct answer, failed to verify it in every case.

## ❓ The problem
Agent applications wrap a language model in code that calls tools, reads web pages and files, and keeps memory. The authors cite a Gartner forecast that enterprise apps with task-specific agents will rise from under 5% in 2025 to about 40% by the end of 2026. Two attack classes lead the OWASP list for agents: [indirect prompt injection](/concepts/security/indirect-prompt-injection.md) (IPI), where instructions hidden in content the agent reads, such as a web page, take over its behaviour, and memory and context poisoning (MC-Poison), where malicious data is written into memory or a knowledge base and retrieved later. After an incident, responders must find the compromise entry point (CEP), meaning the one function call whose return value first carried the malicious data into the application. The usable evidence is a trajectory log, which records agent steps such as planning, tool calls and memory recall, plus the source code, but the log names agent functions and not the code call that fetched the bad content. Static taint analysis, which follows untrusted data through variables, can trace the flow, yet in GPT-Researcher it produced 1,895 candidate API calls, log-guided pruning left 1,518, and an analyst would need hours of manual reading to choose one.

## 💡 The idea
The key observation is that agent functions fall into a few groups according to the kind of information source they touch: internal sources such as knowledge bases and memory, and external sources such as user input, web pages and LLM output. The authors call each group a region and attach a region to every function in a graph that is also linked to the variables taint analysis tracks. An analyst can then ask a question at the region level, such as whether data from the web reaches the prompt, and the graph returns only the functions on those flows, before any code is read. Regions are not hand-typed for every function: a developer labels only the functions that touch information sources, and rules propagate those labels along tainted paths, imitating the four questions an analyst asks when reading code. The paper gives no separate analogy; its framing is a semantic gap between the agent-functionality layer, where trajectory logs live, and the code-execution layer, where CEPs live.

## ⚙️ How it works
### Component 1: Developer labels on information sources
The developer supplies a table that marks each function as EXT (it interacts with external sources such as users, LLMs or public web content) or INT (it touches internal sources such as the application's stored history or knowledge base). The table is collected once per application and reused across investigations, and only functions that call built-in or library APIs need a label. Labeling by hand means checking every remaining API call, which is slow: 353 of GPT-Researcher's 607 functions need examination. To reduce that work, the authors prompt an LLM with each function's calls and code, and it returns a report with one decision per call: EXT, INT, both, application_call, no_source_access or unresolved. The developer then checks the report rather than labeling from scratch.

### Component 2: Variable-level taint graph
Origin runs context-, flow- and field-sensitive forward taint propagation from the return value of every API call in the application. The result is the variable plane: every variable that can receive tainted data, with edges showing how taint moves between variables. The same variable in two different statements is two nodes. Because propagation starts from every API call, any CEP that matches the definition must lie on a path in this plane. A function enters the function plane if any of its variables appears in the variable plane, and each function is linked to its variables. The implementation patches three Joern gaps: generator expressions, taint stored in instance attributes (self.x), and incomplete call graphs under dynamic dispatch, the last addressed with type-informed indirect call resolution.

### Component 3: Region inference
Every function receives one of five regions. Perceiving (Per) passively reads external input. Planning and Acting (PA) stores LLM responses and makes application-initiated calls to outside systems. Recalling and Reflecting (RR) reads internal sources or stores summaries of past activity. Prompt Kitchen (PK) assembles the prompt sent to the model. Unknown (UNK) covers everything else. Three label propagation rules carry labels forward from reads, backward from writes, and keep prompt-assembly labels inside one function. Nine condition-action rules, listed in Table 1, turn the answers to four questions (does it touch a source, does it read or write, which kind dominates, does it assemble a prompt) into one region. For example, a function that reads an external source and does not assemble a prompt is Rule 2, which assigns Per. Rule 9 was added after case studies showed that prompt assembly can begin right after reading any source, which the first rule set did not cover.

### Component 4: The cross-layer graph and query language
The CLDG joins the function plane and the variable plane. In the paper's notation:

```text
G = (R, V_fn, λ, E_cross, V_var, E_var)
R        regions, each a set of agent functionalities and their functions
V_fn     function nodes reachable from an API call by taint propagation
λ        maps each function node to its region, or to UNK
E_cross  links each function node to the variables it defines or uses
V_var    variable nodes reachable from an API call by taint propagation
E_var    taint edges between variable nodes
```

Queries begin with CHECK and combine DEPENDS_ON atoms with AND and OR. DEPENDS_ON asserts that taint flows from one term to another. A term can be a region or a variable identifier, so the analyst moves from region level to variable level. For example:

```text
CHECK (PK DEPENDS_ON PA) AND (PA DEPENDS_ON PK)
```

asks whether data from PA, such as a crawled web page, can reach PK, and whether PK data can flow back into PA. A region-level query intersects forward reachability from source-region variables with backward reachability from sink-region variables. A variable-level query then uses the call graph and control-flow graph to keep only control-flow-feasible paths, which are returned as function-level paths. A typical investigation uses two queries: a region query to narrow the scope, then a variable query to fix the source and sink. The arrow operator (->) evaluates a second formula only on the result of the first.

## 🧪 Evidence
| Setting | Baseline | This paper | Metric |
|---|---|---|---|
| CEP backtracking, 8 incidents in 5 apps | Joern and CodeQL given the true CEP and sink: fail 8 of 8. Pysa: succeeds on 1 (MetaGPT IPI) | Origin: correct CEP and path in 8 of 8; two queries in five incidents, four in three | Analyst recovers the ground-truth CEP and path |
| Region inference accuracy | Not reported | Precision 0.6960 (aider) to 0.8750 (SWE-agent); recall 0.7068 (aider) to 0.8798 (MetaGPT) | Per-function precision and recall against ground truth |
| Inspection scope | Full variable plane (100%) | 6.49% to 35.76% of variable-plane nodes per region query | Nodes in query result divided by variable plane |
| Developer labeling effort | Not reported | 2.4% to 8.9% of functions labeled (17 to 119 functions per app) | Labeled functions as a share of application functions |
| Labeling with LLM report (human study) | Manual labeling, same participants | Speed +15.4% to +75.0%; accuracy 88.9% to 100.0% (+8.3 to +50.4 points) | Functions labeled in 10 minutes; accuracy against reference |
| Runtime cost | Not reported | CLDG build 6.38 s to 109.09 s; region inference 0.03 s to 1.97 s; query 5.63 ms to 89.38 ms; peak memory 2.51 GB to 7.00 GB | Per application, on one 128 GB machine |

The results show that the tool recovers a known answer in each of the eight incidents, and each incident had a single CEP candidate after the queries. The contributions list also states a 64–94% reduction in inspection scope against the full taint graph. The Joern and CodeQL failures came from unresolved indirect call targets, lost taint through language constructs and API calls, and stored data (Table 11). The results do not show that the tool finds unknown entry points, since every incident had a known answer, and the paper reports no ablation of the nine region rules. The human study covers only labeling, with four participants each labeling a 200-function set for 10 minutes.

## ⚠️ Limitations
- Scope: the approach covers only predefined-workflow agents, where application code decides control flow (C1). Agents where the LLM picks the next function at runtime (C2, such as OpenClaw-like agents) and agent library frameworks are out of scope.
- Framework dispatch: static analysis cannot resolve framework-induced indirect call targets, such as LangChain tool dispatch, so those taint paths are missing from the graph.
- Agentic loops: for LLM-driven loops, the authors say static analysis alone cannot determine which tool introduced malicious data, except in one case they discuss in Section 9.3.
- Rules: the region rules are "practical rather than exhaustive". Region precision ranges from 0.6960 to 0.8750.
- Labels: developers still need to label functions, and LLM-generated reports still need human validation.
- Tooling: Joern's gaps needed patches, and the baseline comparison used modified source copies for some tools to test their behaviour.
- 🔎 Added context: the backtracking results come from one analyst workflow on eight incidents, and the four-person study tests only labeling, so the paper does not measure how different analysts perform backtracking with the tool.
- 🔎 Added context: analysts skip nodes by region colour (Section 9.2). In aider, about 30% of predicted labels are wrong (100 false positives among 329 predictions in Table 6), so a misassigned function could drop an entry point out of view.

## 🏗️ What it means for building systems
This is interpretation, not the authors' claim. The natural home is the incident-response runbook: run the tool offline against the repository and the agent's trajectory logs, after triage has ruled out the model itself. The cost is modest for a one-time build, with CLDG construction of 6.38 s to 109.09 s and peak memory of 2.51 GB to 7.00 GB, plus 17 to 119 labeled functions per application, which a team could keep current through code review. Before trusting it, I would plant known poisoned memory or web content in a staging copy, confirm the tool returns the planted entry point, and check the region labels on the functions that matter. The authors' advice to log a function's arguments just before the entry-point call is a cheap rule to adopt for any agent you run.

## 🔑 Key takeaways
- Trajectory logs name agent functions but not the code call that let malicious data in, so backtracking needs the code layer.
- The CLDG links region-labeled functions to a variable-level taint graph, and region queries cut the inspected graph to 6.49% to 35.76% of its nodes.
- Developers label only 2.4% to 8.9% of functions, and an LLM-drafted report raised labeling speed by 15.4% to 75.0% in the authors' test.
- In eight incidents across five apps, the analyst identified every entry point, while Joern and CodeQL failed to verify them even when given the answer.
- Region assignment is a hint, not proof: precision runs from 0.6960 to 0.8750 across the five apps.
- Scope is predefined-workflow agents; LLM-driven loops and framework-dispatched calls remain open.

## 📚 Reading plan
### From the paper
- [GPT Researcher](https://gptr.dev) — the open-source research agent used as the motivating case.
- [Securing AI Agents with Information-Flow Control](https://arxiv.org/abs/2505.23643) — the preventive approach the paper contrasts with backtracking.
- [Defeating Prompt Injections by Design](https://arxiv.org/abs/2503.18813) — a design-level defence to compare with post-incident analysis.
- [Where LLM Agents Fail and How They can Learn From Failures](http://arxiv.org/abs/2509.25370) — the trajectory-log work the authors build on.
- [Joern](https://joern.io/) — the static analyzer Origin is built on.
- [Pysa basics](https://pyre-check.org/docs/pysa-basics/) — the other taint analyzer evaluated.
### To go further
- Backtracking Intrusions (King and Chen, SOSP 2003) — the origin of backtracking as dependence analysis, which the paper adapts.
- Not What You've Signed Up For (Greshake et al., 2023) — the source of indirect prompt injection as a threat class.
- AgentPoison: Red-teaming LLM Agents via Poisoning Memory or Knowledge Bases (Chen et al., NeurIPS 2024) — the memory-poisoning attack class used in the evaluation.
- Panorama: Capturing System-Wide Information Flow for Malware Detection and Analysis (Yin et al., CCS 2007) — the taint-tracking reference behind the CEP definition.

## 🔗 Concepts
- [AI security and adversarial machine learning](/concepts/security/ai-security.md)
- [Indirect prompt injection](/concepts/security/indirect-prompt-injection.md)
- [Memory poisoning](/concepts/security/memory-poisoning.md)
- [AI agent](/concepts/ai-ml/ai-agent.md)
- [Retrieval-augmented generation](/concepts/ai-ml/rag.md)
- [Incident response](/concepts/security/incident-response.md)
- [Information flow control](/concepts/security/information-flow-control.md)
- [Observability (logs, metrics, traces)](/concepts/cloud-infra/observability.md)
