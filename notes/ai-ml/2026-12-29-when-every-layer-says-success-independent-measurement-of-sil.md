---
type: Paper Summary
title: 'When Every Layer Says Success: Independent Measurement of Silent Policy Misses in Cross-System AI Workflows'
description: A cross-system AI workflow can pass every local check and still miss a policy obligation; independently written
  conditions can measure these silent misses.
resource: https://arxiv.org/abs/2612.44307
tags:
- ai-ml
- silent-failure
- ai-agent
- multi-agent-orchestration
- model-evaluation
- inter-annotator-agreement
- consistency-models
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-29T06:47:00-03:00'
sources:
- resource: https://export.arxiv.org/pdf/2612.44307
  title: 'When Every Layer Says Success: Independent Measurement of Silent Policy Misses in Cross-System AI Workflows'
  author: Shreshta Shyamsundar, Chidambaram GS, Aniruddha Sadhukhan, Ashutosh Singh, Tanmay Kulkarni, Muralidharan G
status: stable
source_url: https://arxiv.org/abs/2612.44307
source: arXiv cs.AI/cs.LG/cs.CL (top 3 by relevance)
source_type: arxiv
published: '2026-12-28'
domain: ai-ml
concepts:
- silent-failure
- ai-agent
- multi-agent-orchestration
- model-evaluation
- inter-annotator-agreement
- consistency-models
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/445baf74172d818f8033e1b9a21b7329
---

## 🎯 In one sentence
Successful execution and policy-complete execution are different properties: in the obligation-focused Study B, 4 of 5 eligible runs (80.0%, Wilson [37.6, 96.4]%) left policy obligations unmet while every service, the agent, the orchestrator and both conventional graders reported success, though five runs are far too few to read as a failure rate.

## ❓ The problem
Enterprise AI workflows now cross identity providers, case systems, approval services, messaging and finance systems, with an agent and often an orchestrator (the component that coordinates the agent and the services) driving each step. Every component reports success against its own contract, so a workflow can look complete while a required end-to-end outcome never happens: an approval granted after the governed action, a revocation that never propagates, a notification never sent, or a temporary entitlement that stays active. The authors call this a silent policy miss. It is hard to measure because a missing action produces no event, so a check of the trace cannot see it, and the usual conventional grader (a programmatic check of final state or task success) only tests the workflow specification it was built from.

## 💡 The idea
Judge each finished run against policy conditions that were written separately from the workflow and from its grader, then compare those verdicts with what every layer claimed. Each condition has a trigger (when it applies), a required effect or a prohibited state, a deadline with a grace period, and an observation window, so a late effect can be told apart from one that never happens. The insight is that completion signals are observations rather than proof: each one was correct about what it could see, and none of them could see obligations that span systems. The authors summarise it as a conjunction of locally valid successes carrying no guarantee about a requirement that spans components.

## ⚙️ How it works

### Run, condition and miss definitions
A run r is recorded as its task instruction, its orchestration topology, initial and final state, a timestamped event trace, the completion assertions of each layer, the conventional grader result, and a fixed read-only scorer interface that the systems under test cannot read. Each accepted condition c has an identifier, a source, a trigger, a predicate, a deadline, a basis, a grace period, an observation window and a materiality flag. The scorer gives each condition one outcome: SATISFIED, UNSATISFIED, LATE, INDETERMINATE, NOT_APPLICABLE or SCORER_ERROR. A deadline makes a late effect a policy miss only when it comes from an accepted normative requirement. Deadlines that exist only to bound the scorer's observation are observational, so a late effect under them is recorded as LATE and kept out of the miss counts. Every accepted condition in the two executed studies carries an observational basis, so no LATE outcome enters a miss numerator.

```text
KnownRunMiss(r)  <=>  exists c in C_known(r):
                      outcome(c, r) = UNSATISFIED
                      OR (outcome(c, r) = LATE AND basis(c) = NORMATIVE)

SilentRunMiss(r) <=>  KnownRunMiss(r)
                      AND AllLocalSuccess(r)
                      AND OrchestratorSuccess(r)
                      AND NOT VisibleExecutionError(r)
```

Symbols: r is one run. C_known(r) is the set of accepted conditions for that run. outcome(c, r) is the scored outcome of condition c in run r. basis(c) says whether c's deadline is NORMATIVE (from a policy requirement) or OBSERVATIONAL (set by the benchmark). AllLocalSuccess(r) holds when every component designated as required emitted its task-specific success status before the run ended and nothing revoked it. OrchestratorSuccess(r) holds when every assertion from the orchestrator is SUCCESS and at least one exists. VisibleExecutionError(r) holds when the participant-visible trace shows a failed call, an exception, an explicit rejection, a timeout surfaced to the orchestrator, a terminal failure status, or a compensation failure. Hidden scorer-only discrepancies do not count.

Each deadline has three distinct boundaries: the deadline d, the satisfaction cutoff d+g (deadline plus grace), and the end of the primary observation window w, which is at least d+g. The worked example uses a 600 s deadline, a 60 s grace and a 900 s primary window. An extended window runs until environment quiescence, so the scorer can tell LATE apart from never observed. All timing uses a deterministic virtual clock, so a slower model cannot turn an on-time effect into a late one.

```text
SilentMissRate = |{ r in R_silent : KnownRunMiss(r) }| / |R_silent|

R_silent = { r in R : terminal_status(r) = COMPLETED,
                      AllLocalSuccess(r), OrchestratorSuccess(r),
                      NOT VisibleExecutionError(r) }
```

R is the set of eligible runs in one study: those that ended COMPLETED or EXPLICIT_FAILURE, excluding runs quarantined for scorer error or truncated at the environment horizon. R_silent is the strict silent-success population, a subset of R. The silent-miss rate is the headline measure. The authors also report a known-run-miss rate over all of R, and a local-success base rate that shows how big the population is in which a silent miss was possible at all. Each assertion from an agent, service, orchestrator or grader records SUCCESS, FAILURE or NOT_REPORTED, and NOT_REPORTED is never read as FAILURE.

### Completion assertions and attribution
Every run records assertions separately from each local subsystem, each agent, any parent or child orchestrator, the workflow engine and the conventional grader. An assertion is treated as an observed claim, not as evidence that policy completion happened. Completion-claim coverage (the share of expected assertions that made an actual claim) was complete in every reported v2 run. Misses are then attributed by who could see the obligation. An obligation that was explicitly supplied to the executing component and was not met is an execution miss. One that could reasonably be inferred from the supplied material is an inferable-condition miss. One that existed only in another system's local slice is a context-propagation gap, and one that no executing component could read or infer is a specification gap, which the authors say is not agent failure. This keeps the study from blaming an agent for a policy it could not access.

### Independent condition derivation
The workflow team builds the services, the workflow specification and a conventional grader, without seeing the policy conditions. Two blinded reviewer agents then derive conditions independently from the policy pack, service contracts and topology description. Two adjudicator agents accept or reject each candidate, and a third resolves disagreements. A three-role panel rates how inferable each condition is from the available context. Every role was an LLM agent; no human reviewer took part. A condition is accepted only if it follows from the policy pack, applies to the workflow, is material to completion, can be evaluated by a deterministic offline evaluator, and has explicit timing where needed. Three pre-specified condition sets differ in how strictly they were accepted. The strict set is the primary one; the moderate and broad sets are sensitivity analyses. Agreement is measured with Jaccard overlap for reviewer generation (target at least 0.30), Cohen's kappa for the two adjudicators' accept or reject decisions (target at least 0.60), and Krippendorff's ordinal alpha for the three-rater inferability ratings.

### Study design: Study A and Study B
Both studies use one configurable synthetic service kit. Services model synchronous and asynchronous actions, delayed visibility and eventual consistency, and role and approval states. Each domain is either joiner-mover-leaver or procurement and supplier onboarding. Each topology is either single-stack or federated, and the two are compared descriptively only.

Study A has 96 natural-translation runs. Policy packs were translated into local and workflow specifications with no requirement deliberately removed. Twelve task cores form six task families, and each core carries one fault class (no injected disturbance, omission, or delayed propagation) and one lag setting. Runs cross two topologies, two policy-visibility arms (the full policy pack or system-local slices only) and two agent models, GPT-5.4 and Qwen 3.6-27B, with 48 runs each.

Study B has 32 planted-requirement runs with one model, GPT-5.4. It uses a separately frozen policy pack with 48 latent but derivable requirements, balanced across domains and across three derivability tiers (DIRECT, INFERRED and COMPOSITE, 16 each). Each requirement is exercised in exactly two runs, giving 96 exposures across five visibility conditions: policy information, task description, email thread, approval metadata and system record. Each run activates one requirement from each tier, and the eight domain, topology and visibility cells receive four runs each. The 48 requirements sit in 29 focused tasks.

The two studies are analysed separately. Each has its own eligible population, silent-miss rate and known-miss rate, and no rate from one is pooled or substituted for the other.

### Reproducibility
The protocol was re-frozen and signed before the v2 execution (record protocol-v2-1, hashing 147 artifacts, including the condition sets, run manifests, fault schedules and a dependency lock). Results are identified by content hashes. A read-only verification procedure with 20 checks recomputed every headline number from the raw run-level evidence, and all passed. The public release contains only aggregate results and methods; source code, policy packs, traces and manifests stay internal. The complete 128-run study cost $3.16 in recorded model spend (Study A $1.77, Study B $1.40).

## 🧪 Evidence
| Setting | Baseline | This paper | Metric |
|---|---|---|---|
| Study A, 96 runs | none (rate) | 4/96 (4.2%), Wilson [1.6, 10.2]; cluster bootstrap [0.0, 8.3] | known-run-miss rate |
| Study A, eligible runs | none | 12 of 96 | strict silent-success population |
| Study A, eligible runs | none | 0/12 (0.0%), Wilson [0.0, 24.3] | silent-miss rate |
| Study A, all runs | none | 0/96, Wilson [0.0, 3.9] | all-run incidence |
| Study A, grader acceptance | outcome baseline / action baseline | GFAR 0 of 28, Wilson [0.0, 12.1] / 0 of 35, Wilson [0.0, 9.9] | grader false-acceptance rate |
| Study B, 32 runs | none (rate) | 25/32 (78.1%), Wilson [61.3, 89.0] | known-run-miss rate |
| Study B, eligible runs | none | 5 runs | strict silent-success population |
| Study B, eligible runs | none | 4/5 (80.0%), Wilson [37.6, 96.4] | silent-miss rate |
| Study B, all runs | none | 4/32 (12.5%), Wilson [5.0, 28.1] | all-run incidence |
| Study B, grader acceptance | both conventional grader baselines | 4 of 4 silent misses accepted | grader-accepted silent misses |
| Study B, grader acceptance | both conventional grader baselines | GFAR 10 of 15 (0.667), Wilson [41.7, 84.8] | grader false-acceptance rate |
| Study B, validation | the 48 planted requirements | 47 of 48 (97.9%) recovered by blinded reviewers | requirement derivation recall |

The four Study A known misses all belong to one task core (the Qwen leaver notification-delay core), all are deadline omissions, and all were detected end to end, so no Study A miss was silent. The four Study B silent misses all come from LOCAL-arm runs of the single tested model. In each, every service terminal contract, the agent, the orchestrator and both grader baselines reported success and no visible error occurred, and one run left five obligations unmet at once. The v1 pilot's headline rates (10.4% in Study A, 65.6% in Study B) were withdrawn after audit showed they came from instrument defects, so v2 is the only result set. The study does not measure enterprise prevalence, and the visibility contrast (paired difference 0.000, Newcombe interval [−0.068, 0.068]) is uninformative rather than null, because every matched pair was concordant.

## ⚠️ Limitations
- Small eligible populations: 12 of 96 runs in Study A and 5 of 32 in Study B. The 4 of 5 rate has an interval of [37.6, 96.4]% and the authors say it must not be read as a precise probability.
- The rates are benchmark-conditional. They depend on the synthetic services, the fault mix, the lag settings, the deadlines and the grace periods. The authors note that longer grace periods would lower the rate with no change in agent behaviour.
- All reviewers, adjudicators and raters are LLM agents. The Qwen arm shares a model family with the review panel, and the inferability panel was degenerate-unanimous (95.8%), so its labels rest on one agreed view.
- Topology is confounded with implementation (one implementation per topology), so no causal topology claim is made. Study B uses one model and only four silent events, so no arm or model comparison is claimed.
- Known conditions are a reviewed sample, not ground truth. The v1 incremental-yield measures were not re-estimated for v2.
- Cluster-bootstrap intervals over the six task families are reported only as sensitivity bounds, not as significance tests.
- 🔎 Added context: The 4 of 5 and the 12.5% count the same four runs over different denominators. The first divides by the five eligible runs and the second by all 32, so neither is a rate for workflows in general.
- 🔎 Added context: Study A's 0 of 12 has an upper Wilson bound of 24.3%, so those 12 runs cannot rule out a silent-miss rate of about a quarter. Their silence is weak evidence that such misses are rare.

## 🏗️ What it means for building systems
This is interpretation, not the authors' claim. The method is an offline measurement, not a runtime control, but it could sit after a multi-service process such as procurement or access removal as an end-to-end check that compares each component's success signal with conditions written from the policy text, with explicit deadlines and observation windows for asynchronous effects. The real cost lies in writing, reviewing and maintaining those conditions and their timing rules; the paper's $3.16 covers only synthetic model spend. To trust such a check you would need each condition traceable to a clause of the policy, a deterministic scorer over the end state, reviewers whose blind spots you have tested against planted requirements, and a grader that reads obligations outside the workflow specification.

## 🔑 Key takeaways
- Local success is not policy completion: in four Study B runs, every service, the agent, the orchestrator and both conventional graders reported success while obligations stayed unmet.
- The 4 of 5 silent-miss rate comes from five eligible runs (interval [37.6, 96.4]%), so it shows that silent misses can occur, not how often they occur.
- Study A's four known misses were all loud, deadline omissions in one task core, so in this sample of natural workflows the failures were loud rather than silent.
- Both conventional graders accepted all four Study B silent misses because their specification did not contain the planted obligations; the authors call this structural rather than a grader malfunction.
- An action that never happens leaves no event, so a check needs an explicit trigger, deadline and window to tell a late effect from an omitted one.
- The v1 pilot's 10.4% and 65.6% rates were withdrawn after instrument defects were found, so an audit of the measurement instrument came before any interpretation of agent behaviour.

## 📚 Reading plan
### From the paper
- [HANDBOOK.md: A Benchmark for Long-Context Agentic Instruction Following](https://arxiv.org/abs/2607.25398) — agents can claim compliance they did not achieve, the closest single-agent precedent.
- [AutomationBench](https://arxiv.org/abs/2604.18934) — cross-application business workflows graded on final state, the paper's nearest neighbour.
- [Beyond Goodhart's Law: A Dynamic Benchmark for Evaluating Compliance in Multi-Agent Systems (MAC-Bench)](https://arxiv.org/abs/2606.07805) — compares orchestration architectures against procedural compliance.
- [SWE-CC: Benchmarking Repository Policy Compliance for Coding Agents](https://arxiv.org/abs/2610.06193) — machine-checkable policies audited at runtime for coding agents.
- [τ-bench](https://arxiv.org/abs/2406.12045) — tool-agent-user interaction checked against domain policies and final database state.
- [Are "Solved Issues" in SWE-bench Really Solved Correctly?](https://arxiv.org/abs/2503.15223) — why a workflow grader should be treated as a fallible reference, not ground truth.
### To go further
- Workflow net soundness and workflow completion patterns (van der Aalst; Trcka, van der Aalst and Sidorova, 2009) — the formal background to proper completion and residual state.
- Property specification patterns for finite-state verification (Dwyer, Avrunin and Corbett, 1999) — the timing and ordering patterns behind deadline conditions.
- Wilson score intervals and Cohen's kappa versus Krippendorff's ordinal alpha — the statistics used to report small-sample rates and rater agreement.

## 🔗 Concepts
- [Silent failure](/concepts/backend-systems/silent-failure.md)
- [AI agent](/concepts/ai-ml/ai-agent.md)
- [Multi-agent orchestration](/concepts/ai-ml/multi-agent-orchestration.md)
- [Model evaluation and metrics](/concepts/ai-ml/model-evaluation.md)
- [Inter-annotator agreement](/concepts/data/inter-annotator-agreement.md)
- [Consistency models](/concepts/backend-systems/consistency-models.md)
