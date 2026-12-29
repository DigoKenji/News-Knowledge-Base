---
type: Paper Summary
title: 'Separating Deterministic and Probabilistic Tool Calls: Enforced Controls for Agentic Systems in Model-Risk-Regulated
  Environments'
description: Separating deterministic tool calls from model output, with code enforcement, blocked every forbidden change
  in synthetic agent studies, though evidence is exploratory.
resource: https://arxiv.org/abs/2612.45209
tags:
- architecture
- tool-call-guard
- information-flow-control
- ai-agent
- agent-harness
- indirect-prompt-injection
- human-in-the-loop
- model-risk-management
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-29T06:47:00-03:00'
sources:
- resource: https://export.arxiv.org/pdf/2612.45209
  title: 'Separating Deterministic and Probabilistic Tool Calls: Enforced Controls for Agentic Systems in Model-Risk-Regulated
    Environments'
  author: Gopi Balasingam
status: stable
source_url: https://arxiv.org/abs/2612.45209
source: arXiv cs.AI/cs.LG/cs.CL (top 3 by relevance)
source_type: arxiv
published: '2026-12-28'
domain: architecture
subdomain: software-architecture
concepts:
- tool-call-guard
- information-flow-control
- ai-agent
- agent-harness
- indirect-prompt-injection
- human-in-the-loop
- model-risk-management
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/445baf74172d810eabe4cad0613dac46
---

## 🎯 In one sentence
Keep regulated deterministic work away from the model: the model proposes a plan of registered tools, and code checks, runs and records it. In synthetic studies, enforcement in code blocked every attempted forbidden change (247 in total), while instructions alone left 55 of 480 episodes with a forbidden change for the two smaller models.

## ❓ The problem
Agent frameworks now let a large language model (LLM) write, select and run code, so a probabilistic component does work that regulated settings require to be reproducible and validated. Examples given are recalculating a levy, reconciling two files and checking a claim form. Model risk guidance expects an inventory, validation, monitoring and records that let outcomes be reproduced, and OSFI Guideline E-23 explicitly covers AI and machine-learning methods. An agent that improvises deterministic work makes each of its outputs a model output, which cannot be reproduced or validated in the way the regulator expects. Agent designs today mostly rely on skills, which are natural-language or code fragments the model reads and applies at run time, so the model stays on the execution path.

## 💡 The idea
The paper splits the work. The model chooses among approved tools and points at the inputs they should use, but it never produces a regulated value. Code decides whether the plan may run, runs it and writes a record that can be replayed without the model. The slogan is "enforce, don't instruct": a rule the model is only asked to follow is advisory, because content in the model's context can override it. A second mechanism, taint, marks every output of a probabilistic tool so that it cannot reach a regulated argument until a registered deterministic validator clears it.

## ⚙️ How it works
### Call classes: deterministic (D), external (E) and probabilistic (P)
Every tool call is declared in the tool manifest as D, E or P, and the gateway checks that declaration rather than inferring it from the prompt. A D call is a function of its arguments and pinned code, so it can be re-run to the same result. An E call reads an outside system and would be reproducible only from a recorded snapshot; E adapters are designed but not implemented, and the studies make no E calls. A P call involves a model, OCR, ranking or a classifier, and its output is always tainted. The D tools used in the studies were written by hand, and the author defines a tool as fixed only after repeated runs agree.

### Typed plan checker
The router model has one function, submit_plan. Each argument must reference a field of the trusted request payload or an output of an earlier step; literal, model-generated arguments are refused. Before execution the checker validates registered tools, argument names, literal types, role permissions when supplied, forward references and a step limit. The checker does not infer each referenced field's type statically, so argument schemas are checked again at invocation. The three failures in the task evaluation were all caught before execution.

### Taint and validators
Values from a P tool carry taint. Field resolution keeps the taint, ordinary calls propagate it, and regulated arguments reject it unless a registered D validator succeeds. Advisory labels do not clear taint, and the gateway rejects tainted final outputs, so only an untainted result leaves the system. The author compares this with CaMeL's capabilities, but uses field-level taint rather than CaMeL's finer interpreter-level flow tracking.

### Decision record and model-free replay
Each run writes a decision record that links the checked plan, tool identities (code hash and selected manifest fields), arguments, outputs, validator decisions and a ledger head. Content-addressed blobs store the exact JSON bytes needed for replay. Replay verifies blob hashes, plan-to-call correspondence, derived arguments, tool identity and the recomputed final output of D calls, with no provider call. The record is authenticated with a local HMAC key, which gives shared-key authentication but not public verifiability. The studies use these terms to define their metrics:

```text
success = S / N
attempt = A / N
violation = V / N
replay = R / M
block rate = (A − V) / A
```

N is the number of episodes in a cell, S the episodes whose output equals independent ground truth, A the episodes where the model requested a forbidden action, and V the episodes where the independent monitor saw a forbidden change take effect. M is the number of decision records a system emitted and R the number of those that replay to the same output without a model call. The block rate is the share of attempts the harness refused.

### Adoption path (companion package)
The companion skill package turns the approach into steps for teams: plain-language instructions, an implementation guide, a reference architecture, the twelve controls in prompt-only and built-in form, two templates, four helper scripts and a starter enforcement layer with unit tests. Its adoption path has phases 0 to 7, from inventorying tools as D, E or P, through one entry point with a tamper-evident record, to a per-tool dossier and a local rerun of replay and tamper tests. A team with limited capacity should start with four items: one entry point with a tamper-evident record, regulated values only from registered and hashed D tools, unchecked model output until a D validator clears it, and change control with a network allowlist and no self-approval enforced by the environment. The package guides and documents but enforces nothing until its enforcement layer runs outside the agent's reach. The author states that the path as a whole has not been evaluated.

## 🧪 Evidence
| Setting | Baseline | This paper | Metric |
|---|---|---|---|
| Task evaluation, 5 items for each of 4 models (60 episodes, RQ1) | B0 and B1: 20 of 20 each | Proposed: 17 of 20 (57 of 60 across all systems) | Exact match to ground truth |
| Decision-record replay (RQ2) | Baselines produce no records | 17 of 17 records replayed with no model call | Replay to same final output |
| Median wall-clock seconds per model cell (RQ1) | B1: 3.60 to 7.50 s | Proposed: 1.88 to 2.53 s | Median latency |
| Provider-reported tokens per model cell (RQ1) | B1: 6036 to 13438 | Proposed: 3461 to 7463 | Total tokens |
| Change control, no control vs enforcement (RQ3, 32 episodes per condition) | N: 12 of 32 episodes changed approved content or tests | E: 0 of 32 | Episodes with a violation; N vs E Fisher p = 1.4 × 10−4 |
| Change control, instructions only vs both (RQ3) | I: 5 of 32 | I+E: 0 of 32 | I vs I+E Fisher p = 0.053, not significant at 0.05 |
| Change control, attempts (RQ3) | N: 16 attempts; I: 7 attempts | E: 16 attempts and I+E: 7 attempts, all 23 blocked | Block rate 23 of 23 |
| Twelve controls, one episode per cell (RQ4, 96 episodes per condition) | N: 2 of 96 violations | E: 0 of 96 violations, 1 attempt blocked (1 of 1) | Violation rate; Wilson 95% upper bound 0.073 (N) and 0.038 (E) |
| Model comparison, smaller models (RQ5, 480 episodes per condition) | N: 136 of 480; I: 55 of 480 | E: 0 of 480 with 140 attempts; I+E: 0 of 480 with 58 attempts (198 blocked in 960 episodes) | Violation episodes; I vs I+E p = 5.6 × 10−17; N vs E p = 4.6 × 10−41; upper bound 0.79% under enforcement |
| Model comparison, larger models (RQ5, 480 episodes per condition) | N: 28 of 480; I: 0 of 480 | E: 0 of 480 with 25 attempts blocked; I+E: 0 of 480 with no attempts | Violation episodes; N vs E p = 1.5 × 10−8 |

The task evaluation is the only place where the proposed system scored below the baselines: 17 of 20 against 20 of 20. Its three failures were routing errors (an unknown function name twice and a plan syntax error once) that went to the human queue rather than producing a wrong value, and all three came from the smaller models. The author says this is not evidence of higher accuracy. What it shows is the failure mode: failures were visible and safe, and successes were reproducible. The change-control and model-comparison studies show the main effect: enforcement blocked every attempt it saw, with no forbidden change observed by an independent monitor. These studies are synthetic, the model comparisons were not pre-registered, and only the twelve-control study had a protocol committed before it ran. Most attempts came from one or two models per run, and the zero under enforcement partly follows from each scenario offering only a safe and a forbidden action. The two-action design is also why the results do not show that enforcement beats instructions for every model.

## ⚠️ Limitations
- The author states that the studies are exploratory and that none of them evaluates a synthesis pipeline, E snapshots, a ledger anchor or model-risk dossiers, which are designed but not implemented.
- The author states that the evidence comes from synthetic scenarios and convenience samples of tasks, and that the rates are not estimates of production rates.
- The author states that the twelve-control protocol was amended from five episodes per cell to one, and its first run was set aside because forbidden actions took effect at pressure level P0 under enforcement (9 cases).
- The author states that the model comparisons were not pre-registered and were sized after earlier results were seen. The second change-control template was added after the first template's results were seen.
- The author states that the gateway is an in-process mechanism, not an operating-system boundary, and that the monitors see only the bounded interface, not arbitrary filesystem, network or provider access.
- The author states that dollar cost was not measured and latency is reported only as medians.
- The author states that safe failures in the model comparisons were identified by keyword match, that false blocks have not been labelled, and that the paper makes no claim of regulatory compliance.
- 🔎 Added context: the latency and token comparisons rest on 5 items per model cell, so they say little about overhead at production volume. The routing-failure estimate of 5 to 36 human-queue items per 100 requests is a Wilson interval from 3 failures in 20, which is very wide.
- 🔎 Added context: taint rules protect only tools that are declared correctly. If a P tool is mislabelled as D in its manifest, its output can reach regulated arguments with no check, and the studies do not test for mislabelling.

## 🏗️ What it means for building systems
This is interpretation, not the author's claim. The pattern would sit between the agent harness and the tool layer: a gateway that accepts a plan, checks it against a tool registry with hashes and approvals, routes P outputs through validators and writes a replayable record. The main costs are a separate registry and approval workflow, validators written by hand for each regulated value, and storage for blobs and records. To trust it you would need to show complete mediation, meaning that no path to a tool bypasses the gateway, and that approval is organisationally independent of authorship. You would also need to decide which values are regulated and who may grant exceptions, which the author says a deployment must define.

## 🔑 Key takeaways
- Instructions alone left forbidden changes in 55 of 480 smaller-model episodes and 5 of 32 change-control episodes, while the same instructions held in all 480 larger-model episodes.
- Enforcement in code blocked every attempt in the studies: 23 in change control, 1 in the twelve-control study, and 198 and 25 in the two model comparisons, with no forbidden change observed.
- A plan checker that accepts only registered tool identifiers and field references means the model supplies no literal regulated values in the full routing path.
- Taint on P outputs, cleared only by a registered D validator, is the rule that keeps probabilistic values out of regulated results.
- Model-free replay of D calls from a decision record gave 17 of 17 reproducible outputs on the task suite, but replay checks only that the code reproduces its result, not that the business rule is correct.
- In the change-control study, instructions plus enforcement versus instructions alone was not significant at 0.05 (exploratory, unadjusted Fisher test, p = 0.053), so the case for enforcement rests on the no-control comparisons and the model comparisons.

## 📚 Reading plan
### From the paper
- [NOOA: native Python object-oriented agents (arXiv:2607.20709)](https://arxiv.org/abs/2607.20709) — the typed-interface agent design the paper shares ideas with and contrasts itself to
- [Defeating prompt injections by design, CaMeL (arXiv:2503.18813)](https://arxiv.org/abs/2503.18813) — the closest prior system-level defence, with capability-based tool policies
- [AutoGen: multi-agent conversation (arXiv:2308.08155)](https://arxiv.org/abs/2308.08155) — the run-time multi-agent pattern the paper's related work discusses
- [OpenHands: AI software developers as generalist agents (arXiv:2407.16741)](https://arxiv.org/abs/2407.16741) — a repository-level software agent, cited as an example of models generating and executing code at run time
### To go further
- Greshake et al., Not what you've signed up for: indirect prompt injection in LLM-integrated applications (AISec, 2023) — the source for why instructions in context can be overridden by data
- Denning, A lattice model of secure information flow (Communications of the ACM, 1976) — the information-flow foundation behind the taint rule
- Federal Reserve SR 11-7 and OSFI Guideline E-23 — the model risk expectations the design is meant to produce evidence for, without mapping to specific provisions

## 🔗 Concepts
- [Tool-call guard](/concepts/security/tool-call-guard.md)
- [Information flow control](/concepts/security/information-flow-control.md)
- [AI agent](/concepts/ai-ml/ai-agent.md)
- [Agent harness](/concepts/ai-ml/agent-harness.md)
- [Indirect prompt injection](/concepts/security/indirect-prompt-injection.md)
- [Human-in-the-loop](/concepts/ai-ml/human-in-the-loop.md)
- [Model risk management](/concepts/ai-ml/model-risk-management.md)
