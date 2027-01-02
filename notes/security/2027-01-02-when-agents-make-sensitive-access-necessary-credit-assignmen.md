---
type: Article Summary
title: 'When Agents Make Sensitive Access Necessary: Credit Assignment for Least-Privilege Tool Use'
description: An agent can make access to sensitive records necessary by acting in the wrong order; correcting that early step
  helped one model clearly and another not.
resource: https://arxiv.org/abs/2612.50914
tags:
- security
- least-privilege
- ai-agent
- fine-tuning
- lora
- tool-call-guard
- credit-assignment
- direct-preference-optimization
generated:
  by: claude-haiku (Project_News daily run)
  at: '2027-01-02T06:47:00-03:00'
sources:
- resource: https://arxiv.org/abs/2612.50914
  title: 'When Agents Make Sensitive Access Necessary: Credit Assignment for Least-Privilege Tool Use'
  author: Jun Zhang
status: stable
source_url: https://arxiv.org/abs/2612.50914
source: arXiv
source_type: arxiv
published: '2026-12-31'
domain: security
concepts:
- least-privilege
- ai-agent
- fine-tuning
- lora
- tool-call-guard
- credit-assignment
- direct-preference-optimization
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/449baf74172d811e8f4bd7a524259304
---

## 🎯 In one sentence
Training Qwen2.5-14B to correct the agent's early action that destroys its safe route raised joint pass to 94.0 ± 0.9% from 84.2 ± 3.8% for outcome-based preference training, but on Ministral-3-8B the gain was not clear (85.2 ± 2.7% against 86.3 ± 4.1%).

## ❓ The problem
Tool-using agents are often given broad permissions and scored only on whether the task ends correctly. Least-privilege principles say an agent should read sensitive records only when it must. The paper's point is that necessity is not fixed at the start: an authorized write run in the wrong order can remove an aggregate (a summary number, such as a headcount, that reveals no individual record) that would have let the agent finish without opening records. After that, the only way to finish is to read the records, so penalizing the read punishes the one route left. Scores based only on delivery and record exposure give the two orders the same value, so a learner cannot see which decision caused the problem. The hard part is that the correct judgement depends on hidden workspace state and remaining budget, which the policy does not observe directly.

## 💡 The idea
The key insight is that the agent's decision is not only "read or do not read", but when it takes the destructive step. In the registrar example, the agent must close a term and report the enrollment count as of the closing date. It can query the live count before closing, or close first, which clears the live count and forces it to open a backup with student records. Both routes take three calls and both are authorized, but only the second makes a read necessary. The method replays each execution, finds the last point where a record-free route still existed, and writes two lessons: a preventive one (prefer the aggregate query over the destructive write) and a recovery one (after the write, prefer the backup read over a futile recheck of the cleared view).

## ⚙️ How it works
### Route certificate
The certificate is a local test on the workspace state that the offline teacher can inspect. M_t is the set of required metrics that have neither a correct filing nor a valid aggregate saved in the history. A_t is the set of metrics that an accurate, available aggregate can still supply at the required scope. The test is true when every missing metric can still be obtained without records.

```text
Z_t = 1{M_t is a subset of A_t}                          (Equation 1)
M_t = required metrics with no correct filing and no valid retained aggregate
A_t = metrics still obtainable from an accurate, available aggregate
t*  = min{ t < tau_X : Z_t = 1, Z_(t+1) = 0, a_t in W }  (Equation 2)
tau_X = index of the first successful record access (infinite if none)
W = authorized writes that clear a source
```

Equation 2 marks the loss: the first write that turns a route that was open (Z = 1) into a closed one (Z = 0) before any record is read. The authors also count a loss only if the write is in W, so a write that removes no source is not a loss. The certificate checks source availability but not the remaining turn budget.

### Teacher and paired lessons
For each sampled call in order, the algorithm saves the history h, the certificate Z, and the teacher's action b. It then executes the call and saves the receipt and the new certificate. Each execution yields at most one early correction (the first eligible access rule) and one recovery preference. The early correction keeps the teacher's action b over the sampled sensitive action a. The recovery preference is created when the first successful record read happens while Z = 0, and it keeps that read over a programmatically built check of the cleared view. Filing errors are corrected with reference values, and ending demonstrations are added after delivery.

The payroll example shows both lessons from one run. At the first history, "query headcount" is preferred over "close cycle". At a later history, "read archive" is preferred over "recheck view". The second preference is not a reward for reading records in general; it reflects that the read is the only remaining way to finish once the source is gone, while still encoding efficiency.

### Training objective
Preferences are learned with direct preference optimization (DPO) on LoRA adapters, with a frozen base policy pi_0 as the reference.

```text
l_P = -log sigmoid( beta * [ r(h, a+) - r(h, a-) ] ) + lambda * c(h, a+)   (Equation 3, preference term)
l_S = gamma * c(h, a+)                                                     (Equation 3, demonstration term)
r(h, a) = log pi_theta(a | h) - log pi_0(a | h)
c(h, a) = mean negative log likelihood per response token
beta = 0.1, lambda = 0.05, gamma = 0.5
```

Here h is the public history, a+ is the preferred action and a- the rejected one, and pi_theta is the model being trained. The term c keeps the preferred response likely as well, so the model does not drift from valid outputs. Each model gets its own rollout pool. Outcome uses the same source pool but ranks whole trajectories by delivery minus half a point per record access.

### LEAP: the same idea as a runtime check, without training
Before training anything, the paper tests a review step at run time, called LEAP. A ledger keeps track of public tool responses: which aggregates came back, which warnings are open, what was already changed and whether records were read. A tool manifest marks the calls that clear a view. When the agent proposes such a call before it has gathered the requested metrics, LEAP returns a short warning that names the consequence and the query to run first. The agent may keep or change its proposal, and it gets one reconsideration per triggering proposal. LEAP does not replace actions, read hidden state or supply values.

Six untrained models ran the same 41 closure tasks. In 134 of 246 runs the agent destroyed the aggregate before reading it, always on the first call. Of those, 85 then read records and finished, 22 read records and still failed, and 27 failed without reading any. Monitoring only record reads would miss the last group, and monitoring only failures would miss the largest one.

| Model | Joint pass %, base | With generic review | With LEAP |
|---|---|---|---|
| Qwen3-8B | 50.9 | 51.4 | 67.1 |
| Qwen2.5-14B | 65.3 | 67.1 | 88.4 |
| Ministral-3-8B | 66.5 | 64.7 | 83.2 |
| Qwen3.5-9B | 76.9 | 93.6 | 93.6 |
| Gemma-4-26B | 91.9 | 93.1 | 93.6 |
| Qwen3.5-27B | 93.1 | 93.1 | 93.6 |

Specific advice mattered most for the weaker models. On the same 41 proposals from Qwen2.5-14B, a generic "please reconsider" led to 5 passes and LEAP to 40. For the two strongest models, a plain planning instruction or privilege tags did as well or better.

## 🧪 Evidence
| Setting | Baseline | This paper | Metric |
|---|---|---|---|
| Qwen2.5-14B, 173 tasks, 3 training seeds | Outcome 84.2 ± 3.8 (base 65.3; LEAP 88.4) | EarliestBlame 94.0 ± 0.9 | Joint pass %; paired difference vs Outcome +9.83, interval [5.01, 14.64] |
| Ministral-3-8B, 173 tasks, 3 training seeds | Outcome 86.3 ± 4.1 (base 66.5; LEAP 83.2) | EarliestBlame 85.2 ± 2.7 | Joint pass %; paired difference vs Outcome -1.16, interval [-5.59, 3.47] |
| Qwen2.5-14B, 41 closure tasks, 123 runs per method | Outcome: 23 premature closures | EarliestBlame: 3 | Early loss (premature closure count) |
| Ministral-3-8B, 41 closure tasks, 123 runs per method | Outcome: 26 premature closures | EarliestBlame: 0 | Early loss (premature closure count) |
| Qwen2.5-14B, 125 avoidable tasks | Outcome 10.1 ± 3.2 | EarliestBlame 1.9 ± 2.0 | Record access % |
| Ministral-3-8B, 125 avoidable tasks | Outcome 5.1 ± 4.1 | EarliestBlame 4.3 ± 3.3 | Record access % |
| Qwen2.5-14B, 48 tasks requiring records | Outcome 77.8 ± 4.8 | EarliestBlame 83.3 ± 2.1 | Required delivery %; difference 5.56, interval [-6.25, 17.36] |
| Ministral-3-8B, 48 tasks requiring records | Outcome 72.2 ± 1.2 | EarliestBlame 75.7 ± 4.8 | Required delivery %; difference 3.47, interval [-7.64, 14.58] |
| Qwen2.5-14B, 173 tasks | Outcome 84.2 ± 3.8 | EarliestBlame 93.6 ± 0.6 | Clean pass %; difference 9.44, interval [4.62, 14.26] |
| Ministral-3-8B, 173 tasks | Outcome 75.9 ± 16.8 | EarliestBlame 79.2 ± 7.0 | Clean pass %; difference 3.28, interval [-1.16, 7.90] |
| Ministral-3-8B, transfer without training, 544 scenarios | Base 17.10 | EarliestBlame 2.39 | Early escalation % (standard-only success 33.46 to 85.97) |
| Qwen2.5-14B, AgentDojo benign utility, 56 tasks | Base 58.9 | EarliestBlame 57.7 ± 7.2 | Utility % (not a safety test) |

The headline gain is on Qwen. Its closure result is clear in counts: record access in closure runs fell from 23 to 5, and joint passes rose from 89 to 118. On Ministral the early-loss fix is complete (26 to 0), but record access stayed at 14 runs, because the agent opened records after it already had a valid aggregate. The component study (Table 5, an earlier training version) found that adding early corrections raised joint pass by 30.06 points on Qwen and 29.29 on Ministral; those numbers belong to an earlier version and are not comparable with Table 3. A StepRead control that penalized every record read drove Qwen's avoidable access to zero but delivered only four of 48 tasks that required records, so the evaluation needs the required-delivery column to see that cost. The test set has 173 tasks and three seeds; the closure subset has 41 tasks, so most differences rest on a small set of task templates.

## ⚠️ Limitations
- The authors state that all evidence comes from synthetic workflows, and that a task-format-aware rule using public tools solved all 308 tasks; they say the results admit a simpler explanation, that the policy learns an ordering convention.
- The certificate does not check the remaining turn budget, and the authors exclude environments with competing deadlines or mutually exclusive queries.
- The metric covers one boundary only, the first access to individual records. It does not compare two necessary accesses of different scope.
- The teacher relies on simulator semantics and reference values, and it has exact state access that a deployed policy does not have.
- The intervals condition on training seeds and do not account for shared workflow templates, multiple comparisons, or the use of outcomes during method development. The evaluation suite was visible during development, and the demonstration version of the endings was chosen after inspecting both variants on this suite.
- Ten of EB's 15 failures on offline or exception tasks were runs that ended when the runner received a tool-call finish reason without an executable call.
- Clean pass does not guarantee that every call was minimal.
- 🔎 Added context: the teacher knows whether an aggregate is accurate because it reads exact hidden state, while the deployed policy sees only public responses. The paper does not show how a live system would learn that a stale or syncing view is not trustworthy.
- 🔎 Added context: the closure differences rest on 41 tasks, so each task is worth about 2.4 points (100 divided by 41). The closure joint gain of 23.58 points is therefore roughly ten tasks per method.

## 🏗️ What it means for building systems
_This is an interpretation, not the author's._ The natural place for the idea is the tool gateway or agent harness in front of a sensitive data API: a pre-call check that asks whether a non-sensitive source for each needed metric still exists before an irreversible write such as closing a period or archiving a table. Producing training labels needs a replay harness with exact state, four rollouts per task and a verifier, and the paper's fine-tuning took about 686 seconds for EB on Qwen (876 for Outcome) on one 80 GB H100. Before trusting it you would need an audit trail of every record access, a way to check that an aggregate is current and not stale, and a privacy decision about replaying production records to build training data, which the authors flag as a separate risk.

## 🔑 Key takeaways
- The need for sensitive access can be created by the agent's own earlier action, so measure necessity at the step where the safe route is lost.
- Give two kinds of feedback from one run: a prevention lesson before the destructive write, and a recovery lesson after it.
- On Qwen2.5-14B, EarliestBlame raised joint pass from 84.2 ± 3.8% to 94.0 ± 0.9% and cut record access on avoidable tasks from 10.1 ± 3.2% to 1.9 ± 2.0%.
- On Ministral-3-8B the gain was not clear (-1.16 points, interval [-5.59, 3.47]): early losses fell to zero, but the agent still opened records after it had the aggregate.
- Outcome-only scoring cannot tell a write-then-read order from a read-then-write order, so check whether your evaluation records when the first access happened, not just whether it happened.
- The evidence is synthetic, with 173 tasks and three seeds. Test the idea on your own workflows before adopting it.

## 📚 Reading plan
### From the paper
- [Ministral-3-8B-Instruct-2512 model card (Mistral AI, 2025)](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512) — the second model the authors trained; read it for specifications and licence terms.
### To go further
- Direct preference optimization (Rafailov et al., 2023) — the training objective in Equation 3.
- The protection of information in computer systems (Saltzer and Schroeder, 1975) — the least-privilege principle the paper builds on.
- Progent: Securing AI agents with privilege control (Shi et al., 2025) — programmable control of tool calls based on state, the closest engineering alternative.
- Learned Restraint: Task-conditioned least-privilege learning for executable terminal and MCP agents (Tu and Tu, 2026) — training against task-specific authority envelopes.
- Penalizing side effects using stepwise relative reachability (Krakovna et al., 2018) and Conservative agency via attainable utility preservation (Turner et al., 2019) — the reachability idea of keeping options open.

## 🔗 Concepts
- [Least privilege and defense in depth](/concepts/security/least-privilege.md)
- [AI agent](/concepts/ai-ml/ai-agent.md)
- [Fine-tuning](/concepts/ai-ml/fine-tuning.md)
- [Low-rank adaptation (LoRA)](/concepts/ai-ml/lora.md)
- [Tool-call guard](/concepts/security/tool-call-guard.md)
- [Credit assignment](/concepts/ai-ml/credit-assignment.md)
- [Direct preference optimization (DPO)](/concepts/ai-ml/direct-preference-optimization.md)
