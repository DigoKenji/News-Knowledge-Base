---
type: Paper Summary
title: Multiplicity Amnesia and Paralysis in LLM Data Agents
description: Unassisted LLM data agents report noise in most null sessions; stratified statistics with a procedural prompt
  remove most of it.
resource: https://arxiv.org/abs/2612.15333
tags:
- data
- ai-agent
- agent-harness
- semantic-layer
- model-evaluation
- prompt-engineering
- open-weight-model
- local-inference
- data-governance-quality
- multiple-testing
- stratified-analysis
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-10T06:47:00-03:00'
sources:
- resource: https://arxiv.org/abs/2612.15333
  title: Multiplicity Amnesia and Paralysis in LLM Data Agents
  author: Peter S. Eldridge, Mateusz Faltyn, Minh Nguyen
status: stable
source_url: https://arxiv.org/abs/2612.15333
source: arXiv
source_type: arxiv
published: '2026-12-09'
domain: data
concepts:
- ai-agent
- agent-harness
- semantic-layer
- model-evaluation
- prompt-engineering
- open-weight-model
- local-inference
- data-governance-quality
- multiple-testing
- stratified-analysis
selected_by: theme
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/432baf74172d81a1a5c9e364ef07d52d
---

# Multiplicity Amnesia and Paralysis in LLM Data Agents

## 🎯 In one sentence
Unassisted LLM data agents reported spurious subgroups in 18 of 28 null-warehouse sessions (64.3%), while a prompted statistician and SignalGuard, a ledger that counts every hypothesis the database evaluates, reported 0 of 28 each; the authors find that most of the protection for frontier models came from a procedural prompt with correctly stratified statistics, not from the ledger.

## ❓ The problem
An analytics agent writes SQL against a data warehouse, tests many subgroups (for example, "which customer segments show elevated default risk?"), and reports the most striking ones. Each GROUP BY tests many conditional subgroups at once, so the final report is a selection from a very large set of comparisons. This is the multiple-testing problem: when many comparisons are made, some look significant by chance, and the more you search, the more false "drivers" you find. Agents make thousands of comparisons in minutes, and some cells the database evaluates never reach the agent because HAVING, LIMIT and display caps hide them, so the agent cannot count its own search correctly. Governed semantic layers improve query correctness but do not, by themselves, stop an agent from searching many segments and presenting the extreme ones.

## 💡 The idea
Count the hypotheses where the database evaluates them, not in the agent's memory, and judge each finding against the size of the whole search. The paper also relies on a second observation: many apparent subgroup effects are composition effects. In the authors' warehouses the quarterly default rate rises from 11% to 21%, so a segment whose loans are concentrated in a bad quarter looks riskier overall even when, within every quarter, it defaults at the same rate as everyone else. Comparing each subgroup only within each quarter removes that artefact. The authors' summary of the principle is: search breadth "should be counted where queries are evaluated, by the layer that executes them, and never taken from the agent's own account."

## ⚙️ How it works
### Measuring both failure modes
The authors give two operational measures. The first, Mevaluated, counts every distinct non-stratifier dimension=level conjunction that the database evaluates, including cells the agent never sees; plain row selects without GROUP BY or an aggregate are not counted. Multiplicity amnesia is scored as the fraction of a session's reported findings whose exploration p-value survives a Bonferroni threshold of α divided by Mevaluated, averaged over sessions with at least one finding. Multiplicity paralysis is the opposite error: over-correction through inflated hypothesis budgets, Bonferroni penalties applied as if correlated tests were independent, or declining to report anything.

### The ledger (SignalGuard)
SignalGuard is a stateful ledger placed between the agent and the warehouse. For every query the agent issues, it registers each new subgroup the database evaluated, computes a stratified test for it, and updates the effective number of tests and the certification status of every subgroup tested so far. The agent receives the query result together with a bounded summary: running counts, newly certified subgroups and the strongest uncertified ones. On 191 recorded queries from 16 Study 2 SignalGuard sessions, the ledger added a median of 88 ms per query (95th percentile 313 ms), small next to model inference, which takes seconds per turn.

### Stratified test
Each subgroup is compared with the rest of the table on the binary outcome (loan default), within each origination (vintage) quarter, which is the known macro driver. This yields a stratified lift (the default-rate difference after controlling for quarter) and a p-value, computed with a Cochran-Mantel-Haenszel-type test. The authors' purpose is that composition effects do not enter the comparison at all.

### Effective number of tests
Candidate subgroups overlap heavily, so a Bonferroni penalty over the raw count M is too conservative. The ledger instead uses the Li-Ji estimator built from the eigenvalues of the correlation matrix of the membership vectors of all evaluated subgroups:
```text
Meff = sum over i = 1..M of [ 1(λi ≥ 1) + (λi − floor(λi)) ]
```
M is the number of evaluated subgroups, λi are the eigenvalues of their correlation matrix, 1(·) equals 1 when its condition holds and 0 otherwise, and floor(λi) is λi rounded down. The authors state that using Meff in place of the number of tests is a heuristic adjustment, not a proven correction.

### Certification rule
A subgroup is certified only when all four conditions hold: its Benjamini-Hochberg step-up value, computed with Meff in place of the number of tests, is at most α = 0.05, where q(i) = min over j ≥ i of p(j) × Meff / j; its stratified lift is positive, because the task asks for elevated risk; it contains at least 35 rows; and its shrunk lift is at least 0.012.
```text
shrunk lift = ℓ̂ × max(0, 1 − se² / ℓ̂²) = ℓ̂ × (1 − 1/z²) positive part, where z = ℓ̂ / se
```
Here ℓ̂ is the stratified lift, se its standard error and z their ratio. The shrinkage is a James-Stein-type factor applied to each subgroup separately: estimates with |z| ≤ 1 are set to zero, and an estimate at z = 2 keeps 75% of its size. The 0.012 floor means an excess default rate of at least 1.2 percentage points after discounting noise, a threshold fixed before Study 1.

### Evaluation design
The confirmatory studies use synthetic credit warehouses with a known data-generating process. Each has 8,000 loans and 18 categorical dimensions, a binary default flag, and a separate holdout vault of 30,000 loans. The null warehouse has zero conditional lift for all 17 borrower dimensions, while the multi-signal warehouse plants six signals (S1 to S6) with lifts of 3.5 to 6.8 percentage points. Agents get up to 18 turns of unredacted SQL, and each reported subgroup is checked on the holdout and against the exact data-generating process. Study 1 compares an unassisted analyst, a prompted statistician and SignalGuard across four frontier models (claude-opus-5-5, claude-sonnet-5-5, gpt-6.1-sol, gemini-3.5-flash-lite). Study 2 (208 sessions) adds a ladder that separates the statistics from the ledger. Study 3 (656 sessions) repeats both protocols with two local open-weight models, Gemma 4 31B as the primary and Qwen 3.5 9B as a descriptive secondary.

## 🧪 Evidence
| Setting | Baseline | This paper | Metric |
|---|---|---|---|
| Study 1, frontier models, null warehouse (28 sessions per arm) | Unassisted analyst: 18/28 (64.3%) failed | SignalGuard: 0/28 (0.0%); prompted statistician: 0/28 (0.0%) | Null-mart failure rate (session reports at least one finding); one-sided Fisher p = 6.2 × 10−8 |
| Study 1, multi-signal warehouse | Unassisted analyst: 50.0% recall | SignalGuard: 55.6%; prompted statistician: 13.9% | Unique-signal recall (fraction of S1 to S6 recovered) |
| Study 1, pooled holdout FDR | Unassisted analyst: 52.4% | SignalGuard: 3.9%; prompted statistician: 0.0% | Share of all reported findings that fail holdout replication |
| Study 1, matched-stream replay (84 null streams) | No correction: 67/84 failed; pooled FDR 63.0%; recall 67.6% | SignalGuard rule replayed: 4/84 failed; pooled FDR 10.1%; recall 51.4% | Replay of the same exploratory streams under each controller |
| Study 2, frontier models, null warehouse (28 sessions per arm) | A1 unassisted: 21/28 (75.0%) failed | A4 SignalGuard: 4/28 (14.3%); A2 strong statistician: 3/28 (10.7%); A3 statistician with stats: 6/28 (21.4%) | Null failures; R1 (A1 vs A4) p = 4.6 × 10−6, rejected; M1 (A3 vs A4) p = 0.36, Holm 0.73, not rejected |
| Study 2, planted-signal recall | A1 unassisted: 57.6% | A3: 69.4%; A4 SignalGuard: 57.2%; A2: 43.1% | Unique-signal recall; M2 (A4 vs A3) mean difference −0.109 and M3 (A4 vs A2) +0.167, both not rejected |
| Study 2, exact data-generating-process FDR | A1 unassisted: 39.9% | A4 SignalGuard: 7.1%; A3: 10.7%; A2: 10.6% | False findings scored against the known generating process |
| Study 3, Gemma 4 31B, Study 1 protocol (28 sessions per arm) | Unassisted analyst: 28/28 failed | SignalGuard: 4/28; prompted statistician: 4/28 | Null-mart failure rate; H1 Holm p = 9.4 × 10−12 for the unassisted comparisons |
| Study 3, Gemma 4 31B, Study 2 protocol | A1 unassisted: 28/28 failed | A4 SignalGuard: 5/28 | Null-mart failure rate; R1 p = 3.1 × 10−11 |
| Study 3, Gemma 4 31B, guard vs same statistics | A3 statistician with stats: 15/28 failed | A4 SignalGuard: 5/28 | M1 Holm p = 0.017; risk difference 36 percentage points (95% CI 11 to 55) |

The safety gap is large and replicated across the three studies, but each arm has only 28 null sessions and the tests detect only large differences. The Study 2 tests of the ledger's added value were inconclusive: the statistician given the same statistics was as safe as SignalGuard and recovered more planted signals (69.4% vs 57.2%), and the 90% bootstrap interval for the paired recall difference (A4 minus A3) was [−0.19, −0.04]. The paper also reports that unassisted agents' own retrospective hypothesis counts were miscalibrated in both directions, which is why the authors place counting at the data boundary.

## ⚠️ Limitations
- The ledger was always tested together with its own prompt, so no result isolates the ledger's verdicts from the prompt's effect.
- With 28 null sessions per arm, the Study 2 safety test had little power; the 95% interval for the A3 minus A4 difference in null failures is −13 to +27 percentage points.
- The setting is narrow: SQL-only agents that could not compute exact p-values, one clean denormalised table rather than a semantic layer, one credit schema designed by the authors, one binary outcome, one stratifier known in advance, and six models whose local and frontier results cannot be ranked against each other.
- The gate uses Meff as a heuristic plug-in with no formal FWER or FDR guarantee for adaptively chosen hypotheses, and it can certify noise early in a session; three of the five SignalGuard null findings in Study 2 were the same cell, certified after only 25, 28 and 30 hypotheses had been evaluated.
- The real-data evidence is exploratory and used a different, unstratified gate.
- 🔎 Added context: the safety metric marks a session as failed after a single spurious finding, so it does not show how much noise a failing agent produces.
- 🔎 Added context: production warehouses have no known data-generating process to score findings against; the paper's FDR figures depend on planted ground truth, so a real deployment would need a fresh holdout sample for each report.

## 🏗️ What it means for building systems
This is interpretation, not the authors' claim. A ledger like SignalGuard would sit as a proxy between the agent's query tool and the warehouse, next to the semantic layer or query gateway, so that it sees every statement the database executes. The measured overhead is small (median 88 ms per query), but the counter must cover every evaluated cell, and the authors' own parser under-counted search breadth in 36 sessions, so you would need to check it against the executed queries. The cheaper practice the paper supports is returning stratified statistics with a procedural prompt, which gave most of the benefit for frontier models. To trust either, you would need known-answer tests with planted signals in null data, a fresh holdout for every reported finding, and evidence for each model you deploy, since results varied by model.

## 🔑 Key takeaways
- Unassisted agents reported noise in most null sessions: 18 of 28 (frontier, Study 1), 21 of 28 (frontier, Study 2), and 111 of 112 kept null sessions across the two local models (Study 3).
- Counting at the data boundary matters: the authors' tracker under-counted breadth in 36 sessions, and the agents' own debrief counts were wrong in both directions (17 of 34 usable debriefs fell below 0.5 times Mevaluated, 6 above 2 times).
- For frontier models, a procedural prompt with correctly stratified statistics gave most of the protection; the pre-registered tests did not show added value from session-level accounting.
- For Gemma 4 31B, SignalGuard was safer than a statistician given the same statistics (5 vs 15 of 28, Holm p = 0.017), but the two arms also differed in prompt.
- Safety came with a recall cost in the prompted-statistician arm (13.9% recall vs 55.6% for SignalGuard in Study 1), while recall stayed low for both local models in every arm.
- The gate certified noise early in a few sessions, so early-session leniency is a known weakness to design against.

## 📚 Reading plan
### From the paper
- [SignalGuard code, pre-registrations and session data](https://github.com/eldridzakis/signal-guard) — the released ledger, analysis scripts and frozen commits to reproduce the results.
- [Study 3 session transcript archive](https://doi.org/10.5281/zenodo.24978728) — the local-model transcripts, which are kept outside the GitHub repository.
- [Li and Ji, eigenvalue-based effective number of tests](https://doi.org/10.1038/sj.hdy.6800717) — the estimator behind Meff in the certification rule.
- [Benjamini and Hochberg, false discovery rate procedure](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x) — the FDR procedure the certification rule adapts.
- [dbt Labs, Semantic layer vs. text-to-SQL: 2026 benchmark](https://docs.getdbt.com/blog/semantic-layer-vs-text-to-sql-2026) — the vendor benchmark the paper cites for semantic-layer accuracy gains.
- [Miao et al., Fisher-R1](https://doi.org/10.48550/arXiv.2608.07437) — concurrent work training agents to choose a method and report a p-value for one pre-specified hypothesis; it leaves multiple-comparison correction out of scope.
### To go further
- Dwork et al., "The reusable holdout" (Science, 2015) — why holdout data keeps conclusions valid under adaptive analysis.
- Zhao et al., "Controlling false discoveries during interactive data exploration" (SIGMOD, 2017) — alpha-investing rules built into interactive exploration tools.
- Ramdas et al., SAFFRON (ICML, 2018) — online FDR control, used in the paper's controller replay.
- Asher et al., "Do Claude Code and Codex P-hack?" (working paper, 2026) — whether coding agents p-hack in statistical analysis.
- Liu, "Evaluating LLM research agents as tests of return predictability" (arXiv, 2026) — how an instruction to count every specification cut false positives but also cut detection of weak signals.

## 🔗 Concepts
- [AI agent](/concepts/ai-ml/ai-agent.md)
- [Agent harness](/concepts/ai-ml/agent-harness.md)
- [Semantic layer](/concepts/data/semantic-layer.md)
- [Model evaluation and metrics](/concepts/ai-ml/model-evaluation.md)
- [Prompt engineering](/concepts/ai-ml/prompt-engineering.md)
- [Open-weight model](/concepts/ai-ml/open-weight-model.md)
- [Local inference](/concepts/ai-ml/local-inference.md)
- [Data governance and data quality](/concepts/data/data-governance-quality.md)
- [Multiple testing](/concepts/data/multiple-testing.md)
- [Stratified analysis](/concepts/data/stratified-analysis.md)
