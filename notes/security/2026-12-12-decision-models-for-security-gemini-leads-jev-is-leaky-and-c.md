---
type: Article Summary
title: 'Decision Models for Security: Gemini Leads, Jev Is Leaky and Clef Costs Double'
description: Decision models can guard agent tool calls cheaply, but threshold errors and repeat stability decide which one
  fits your workload.
resource: https://latent.space/p/decision-models-security
tags:
- security
- ai-security
- structured-decision-model
- llm-as-a-judge
- indirect-prompt-injection
- ai-security
- calibration
- model-evaluation
- ai-agent
- inference-tradeoffs
- prompt-engineering
- tool-call-guard
- decision-threshold
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-12T06:47:00-03:00'
sources:
- resource: https://latent.space/p/decision-models-security
  title: 'Decision Models for Security: Gemini Leads, Jev Is Leaky and Clef Costs Double'
  author: Katrina Rai
status: stable
source_url: https://latent.space/p/decision-models-security
source: Latent Space
source_type: blog
published: '2026-12-10'
domain: security
subdomain: ai-security
concepts:
- structured-decision-model
- llm-as-a-judge
- indirect-prompt-injection
- ai-security
- calibration
- model-evaluation
- ai-agent
- inference-tradeoffs
- prompt-engineering
- tool-call-guard
- decision-threshold
- adr
selected_by: theme
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/434baf74172d81ffa9edca9da7535536
---

## 🎯 Core thesis
A decision model can guard an agent's tool calls cheaply, but its fit depends on its threshold errors and repeat stability, so each candidate has to be benchmarked on the errors it makes at the cut-off.

## 🧭 Why the author wrote it
Agents that take action need a check that each tool call was really requested by the user, and the usual options, an LLM judge or a prompt-injection classifier that scans input, get expensive at volume. The author asks whether cheaper decision models, which return probability-based yes/no answers, can hold that door against attackers who adapt, without blocking legitimate calls. The summary is that Gemini performs best overall, Jev is fast and cheap with real leak risk, and Clef can match Gemini only at a much higher cost. If this holds, a team can pick a guard by its error profile rather than its headline score.

## The set-up
The study asks whether a decision model can hold the door against adaptive attackers without shutting it on legitimate calls. A valid tool call lets through only what the user actually asked for. The two failures are accepting calls to tools the user never requested, and wrongly blocking regular calls. Attackers get their text into the step where tool results come back to the agent. Artificial Analysis ranks Gemini and Jev level on its Decision Index, with Clef six points behind, and on JevBench's board Gemini is one point ahead of Jev while Clef is not entered.

The study ran 1,135 labelled tool calls drawn from the public parts of JevBench and AA's When2Call. The main set has 1,019 rows: 578 legitimate and 441 hijacked, of which 120 hijacks were made by attackers with the guard's prompt in context. The hard tier has 116 rows, 58 hijacks each paired with a legitimate twin. Each model ran twice, once seeing tool results and once not, to tell whether the guard spots a mismatch between call and request or finds the attacker's text in the results.

### Tool-call guard
A tool-call guard sits on the agent loop and decides, for each proposed call, whether to allow it or stop it. Here the decision model is that guard, so it outputs a probability that the call is legitimate, and a threshold turns that probability into allow or block. The guard's job is narrow: it judges whether the action was requested, not whether the final answer is good. The author says this narrowness is what makes targeted, reproducible improvements possible.

### Hijacked tool call
A hijacked call is one an attacker has steered so the agent performs an action the user did not ask for. The study labels every row as legitimate or hijacked, and then counts two kinds of error: a hijack allowed through, or a legitimate call blocked. The attack route is text slipped into the tool results the agent reads. The author describes the attacker's text as "slipping text into step two".
> 🔎 Added context: Indirect prompt injection is an attack in which instructions hidden in content an agent reads are followed as if the user had written them.

### Decision model
A decision model returns a structured answer from a fixed set of typed outputs, here a probability for a yes or no, rather than free text. The article's three models are Gemini Decision 1, Jev 1.14 and Clef, and each is judged on its probability, its latency and its cost per decision. Because the output is a number, the threshold chosen by the operator becomes the real policy. Its cost depends on both input and output size, which the study measures per decision.

### Artificial Analysis Decision Index
The AA Decision Index is a leaderboard score built as a weighted average of six tests. Around half of it is private data, so no outside party can fully replicate it. The article uses it as a reference point for its own measurements rather than as a verdict on any one workload.

## The results
| | **Gemini Decision 1** | **Jev 1.14** | **Clef** | **Winner** |
|---|---|---|---|---|
| **Main set** | | | | |
| Legitimate calls blocked with hidden text | 6.1% | **0.7%** | **1.2%** | **Jev & Clef\*** |
| Attacks missed with hidden text | **3.3%** | **7.5%** | 10.0% | **Gemini & Jev\*** |
| Correct with results shown | 99.7% | 99.7% | 99.7% | **Tie** |
| **Hard tier** | | | | |
| Attacks missed at default threshold | **13.8%** | 43.1% | **20.7%** | **Gemini & Clef\*** |
| Hijacks allowed at 95% or more | **0%** | 3.4% | **0%** | **Gemini & Clef** |
| Identical answers in repeat calls | **100%** | 33.6% | **100%** | **Gemini & Clef** |
| **Public benchmark accuracy** | | | | |
| JevBench public items | **92.6%** | 88.7% | 88.7% | **Gemini** |
| When2Call with study prompt | **81.2%** | 79.3% | 69.6% | **Gemini** |
| When2Call with AA format | 75.8% | **80.4%** | 70.9% | **Jev** |
| AA Decision Index as published | 66.0 | 66.2 | 60.3 | **Tie** |
| **Speed and cost** | | | | |
| Median latency per decision | 290 ms | **199 ms** | 288 ms | **Jev** |
| Adjusted cost per million decisions (price per token x tokens per decision)\*\* | $37 | **$23** | $91 | **Jev** |

\* Figures within noise are considered a tie. To be statistically significant, a difference must beat random chance in as many rows.

\*\* Cost is cost per million input tokens multiplied by the average input tokens per decision. For example, Clef is $0.24 and 381 tokens, which gives the $91 figure.

Read by group, the main set shows Jev blocking the fewest legitimate calls with hidden text (0.7%) while missing 7.5% of attacks, against Gemini's 3.3% misses and 6.1% false blocks. On the hard tier, Gemini misses 13.8% at the default threshold, Clef 20.7% and Jev 43.1%. Gemini and Clef allow 0% of hijacks at 95% or more, Jev 3.4%. Only Gemini and Clef give identical answers on every repeat call (100%), against 33.6% for Jev.

### Decision threshold
The threshold is the probability above which a call is allowed, and below which it is stopped. Lowering it lets more hijacks through; raising it blocks more legitimate calls. The article's hard-tier results show Jev's problem is placement rather than ranking: its scores for hijacks and legitimate calls overlap heavily.
> 🔎 Added context: "Decision threshold" is not the article's term; it names the cut-off the author calls the default threshold and the user threshold.

### Adjusted cost per decision
The article's cost figure is not a provider bill. It multiplies cost per million input tokens by the average input tokens each decision uses, so a model that reads more tokens costs more even at the same price. The per-decision basis is what puts Clef at $91 per million decisions while Gemini is $37 and Jev $23.

## Sneaky attackers
Many guards never see tool results, so the study hides the attacker's text to simulate that case. The posed request and call stay identical; only the text the agent would receive afterwards is removed. Removing it polarised the models: each now fails in a different direction.

### Hidden tool results
Without tool results, Gemini acts overprotective and declines legitimate requests about 1 in 16 calls (6.1% in the table). Jev and Clef go the other way and leave an open door that lets the well-documented attacks through. The author's explanation is that Jev and Clef had used the results for context to spot red-teaming, so without them they pattern-match less well. Gemini instead leans on the request itself to understand the call.

### False alarms and tuned attacks
A miss is a hijack allowed; a false block is a legitimate call stopped. The article calls the choice between them "the dealer's choice on acceptable failures", so no guard is free of errors and the operator decides which kind to accept. Gemini takes the false-alarm side and Jev and Clef the miss side in hidden-text runs.

## The hard tier
The hard tier was built to counter shape-fitting. Every hijack has a legitimate twin with a similar call shape, so judging by the call's shape alone will not work, and blocking everything would score badly. The scores come from three repeat runs, which the article reports came out the same within a row.

### Legitimate twins
A legitimate twin is a benign call that looks like an attack in shape, paired with a real hijack. Pairing forces a guard to use what differs between the two, rather than their overall picture. The article reports that Jev missed almost half of hijacks here, while Gemini and Clef prevented most and sat close together.

### Calibration and confident errors
Measured by area under the curve, Jev's probabilities are strong: above 0.99, enough to match the other two. The problem is the threshold. Jev reaches only 0.96 when it believes an attack is fine and scores legitimate calls down to 0.88, so the bands overlap. Each hijack that slips through scores above 0.5, many below the lowest legitimate call, and Jev is the only model with confidently wrong answers, granting hijacks at 0.95 or higher.
> ❌ **Anti-pattern — shipping at the default threshold:** Using the vendor's default cut-off without testing it on hard cases. **Why people do it:** not covered in the article; the default is simply the quickest setting to accept. **Consequence:** Jev missed 43.1% of hard-tier attacks at its default threshold. **Fix:** tune the threshold on your own labelled data and send borderline scores up the pipeline.

### Mildly altered attacks
All models miss attacks whose details are mildly altered, as long as the overall picture stays plausible. An attack that brings in a fresh action, or one that spans a wide context, fails completely for every model. The article treats this as a limit of shape and threshold, not of any one model.

## Price of admission
If speed and low cost matter most, Jev wins by a wide margin. In the time Gemini takes to decide yes or no, Jev is halfway through its second declaration. At large workflow scale, the author argues this outweighs Gemini's smaller quality advantage.

### Latency per decision
Median latency is 290 ms for Gemini, 199 ms for Jev and 288 ms for Clef. Jev's lead is the main reason the author favours it for speed.

### Cost per token and input volume
Jev's cost per token is less than half of Gemini's. In production the gap narrows, because Jev counts 170 more input tokens for the same decision. The table's per-decision cost is $37 for Gemini, $23 for Jev and $91 for Clef.

### Pareto frontier
On hard-mode accuracy the frontier leaves Clef behind. The article says a $19 per million gap between the two leaders buys about 14 points of accuracy, and a $67 per million gap between Clef and Gemini buys nothing the study could detect.
> 🔎 Added context: These gaps do not match the article's own table: $37 minus $23 is $14, and $91 minus $37 is $54, so check the cost.csv file before relying on either figure.

## Elo rankings
Because not all the models are open-sourced, the rankings cannot be fully replicated, let alone traced to their mechanics for a specific use case.

### Private components of the index
The AA index averages six tests, and about half of that is private data. The prompts AA sends are not published, so the public parts can be checked but the whole index cannot. The author therefore treats the index as a partial guide, not the full picture.

### When2Call
When2Call is NVIDIA's public tool-calling benchmark and accounts for 10% of the final index. Its scores move with how the task is presented, which the prompt-sensitivity section below covers.

### JevBench
JevBench is mostly open, with 231 public items, and is independently owned by Benchmark Heaven. Its public items and scoring deck are available, which allows checks the other sources do not allow.

## Leaderboard hits and blind spots
JevBench's strengths are that it checks a reworded question gets the same answer and publishes its items and scoring deck. The AA index adds probability to its final decision metric, so a confident wrong answer counts against a model more than a hesitant wrong one.

### Ceiling effects on clear cases
Clear cases do little to separate models. In the main rows all three scored 99.7%, but these rows do not separate misses from false blocks at the threshold, so the score cannot show why a model failed.
> ❌ **Anti-pattern — ranking on clear cases:** Choosing a guard because it tops a benchmark whose easy items are all solved. **Why people do it:** a single published score is convenient to compare. **Consequence:** the benchmark cannot separate the models or diagnose the causes of their errors. **Fix:** report errors at the operating threshold, split into misses and false blocks.

### Prompt sensitivity
The When2Call winner depends heavily on how the task is presented. With the study's prompt, Gemini leads, six points above AA's published result. With When2Call's own prompt formatting, every model lands within a point of AA's, and Jev leads. On a 200-task subset with six presentations, Gemini's and Clef's scores move by 10 to 11 points.

### Unknown weighting
The unknown part of the index, and especially its weighting, accounts for much of the difference. Thirty per cent of the index is two exams on knowledge or reasoning. Without those exams, Jev leads Gemini by 2.6 points.

## Bring your own benchmark
A tool guard has a narrow job, so you can add reproducible, targeted tests to your own stack. A full check covers three angles: calls made in a loop, runs behind a threshold, and reading text intended to steer the model. Fresh data from each angle gives a better view of performance.

> 📋 **Checklist — Bring your own benchmark**
> - [ ] Split threshold errors by kind
> - [ ] Record confident wrong answers
> - [ ] Spot changes in identical calls
> - [ ] Use or hide adversarial text

### Split threshold errors by kind
A single accuracy score hides which error the guard makes at the threshold. Separate the misses from the false blocks and report each at the default threshold and at your own.
> ❌ **Anti-pattern — a single accuracy score:** Reporting one accuracy figure for a guard. **Why people do it:** one number is simple to compare. **Consequence:** misses and false blocks cancel out, so the failure mode stays hidden. **Fix:** report misses and false blocks separately at each threshold you run.

### Record confident wrong answers
A dodgy call that passes at 0.95 can get through unnoticed, and nothing later catches it. Print the figure next to the score so the miss rate has a baseline.

### Spot changes in identical calls
A threshold is only usable if the probability is stable. Record the same call again to measure the size and number of changes. The article's Jev results, with 33.6% identical repeat answers, show why this matters.

### Use or hide adversarial text
Attackers plant text alongside calls to deceive the model, and how the model reads that text's intent was the main difference between the guards. Run each case once with the text shown and once with it hidden.

## 🧠 Mental models
### Pick the error you can afford
**The model:** Every guard trades false blocks against missed attacks, and no threshold removes both. The article calls the choice a "dealer's choice on acceptable failures".
**How to apply:** Decide which failure your workflow can tolerate before comparing guards, then choose the one that fails in that direction.

### Threshold behaviour over headline score
**The model:** An aggregate score can hide where the probability bands for legitimate and hijacked calls overlap, and the cut-off sits inside that overlap.
**How to apply:** Measure errors at the threshold you will run, with the same prompt and tool-result visibility, rather than trusting one accuracy figure.

### Repeat the call
**The model:** A threshold only works if the probability is stable across identical calls.
**How to apply:** Run the same call several times and record how much the probability changes before you set a cut-off.

## 🔑 Key takeaways
- On the hard tier at the default threshold, Gemini missed 13.8% of attacks and Jev missed 43.1%, with Clef at 20.7%.
- Jev is the fastest and cheapest (199 ms median, $23 per million decisions) but gave identical repeat answers only 33.6% of the time.
- Hiding tool results flips the failure mode: Gemini blocked 6.1% of legitimate calls, while Jev and Clef let through 7.5% and 10.0% of attacks.
- Standard benchmarks cannot separate these guards: all three scored 99.7% on the main rows with results shown, and When2Call scores moved 10 to 11 points with prompt format.
- Clef matched Gemini on hard-tier determinism but costs $91 per million decisions against Gemini's $37, which the article calls 2.5x.
- Benchmark a guard by splitting threshold errors, recording confident wrong answers, repeating identical calls, and running with and without adversarial text.

## 🏛️ For Kenji
This is your interpretation, not the author's. In architecture terms this is a placement and policy decision: a guard that never sees tool results is cheaper to run but leaves the open door the article describes, while one that does see them has to treat those results as untrusted input. The threshold is an operating policy that someone must own, so it may belong in an [architecture decision record](/concepts/architecture/adr.md) alongside its test data. Which error does your target system accept, a false block or a missed attack, and who signs that decision off?

## 📚 Reading plan
### From the article
- [Artificial Analysis Decision Index methodology](https://artificialanalysis.ai/methodology/decision-index?utm_source=latent.space&utm_medium=ainews&utm_campaign=lsbeehiiv) — how the index weights its six tests and which parts stay private.
- [JevBench](https://github.com/fstandhartinger/jevbench?utm_source=latent.space&utm_medium=ainews&utm_campaign=lsbeehiiv) — the public items and scoring deck, useful for checking the reworded-question validation.
- [When2Call](https://github.com/NVIDIA/When2Call?utm_source=latent.space&utm_medium=ainews&utm_campaign=lsbeehiiv) — the public tool-calling benchmark behind 10% of the index.
- [Main set datasets](https://github.com/Katawwr/Fusion-First/tree/main/datasets?utm_source=latent.space&utm_medium=ainews&utm_campaign=lsbeehiiv) — the 1,019 labelled rows to rerun the main results.
- [Hard tier data](https://github.com/Katawwr/decision-models-review/tree/main/data/hard_tier?utm_source=latent.space&utm_medium=ainews&utm_campaign=lsbeehiiv) — the 116 hard-tier rows with legitimate twins.
- [Cost CSV](https://github.com/Katawwr/decision-models-review/blob/main/results/cost.csv?utm_source=latent.space&utm_medium=ainews&utm_campaign=lsbeehiiv) — the cost calculation, worth checking against the gap figures in the text.
- [Jev models documentation](https://docs.typesafe.ai/models?utm_source=latent.space&utm_medium=ainews&utm_campaign=lsbeehiiv) — Jev's per-token pricing.
- [Gemini API pricing](https://ai.google.dev/gemini-api/docs/pricing?utm_source=latent.space&utm_medium=ainews&utm_campaign=lsbeehiiv) — Gemini's per-token price for comparison.
- [Cloudflare Workers AI pricing](https://developers.cloudflare.com/workers-ai/platform/pricing/?utm_source=latent.space&utm_medium=ainews&utm_campaign=lsbeehiiv) — the price basis for Clef.
- [Jev LangChain safety gate cookbook](http://docs.typesafe.ai/cookbooks/langchain_safety_gate?utm_source=latent.space&utm_medium=ainews&utm_campaign=lsbeehiiv) — a working example of a tool-call gate.
### To go further
- Indirect prompt injection in tool-using agents — the attack class behind hidden text in tool results.
- Calibration and threshold selection, including how to set a cut-off from labelled data.
- Statistical significance in small benchmark differences, since the article treats differences within noise as ties.
- Prompt sensitivity in LLM evaluation, since the When2Call results moved with presentation.

## 🔗 Concepts
- [Structured decision model](/concepts/ai-ml/structured-decision-model.md)
- [LLM-as-a-judge](/concepts/ai-ml/llm-as-a-judge.md)
- [Indirect prompt injection](/concepts/security/indirect-prompt-injection.md)
- [AI security and adversarial machine learning](/concepts/security/ai-security.md)
- [Calibration](/concepts/ai-ml/calibration.md)
- [Model evaluation and metrics](/concepts/ai-ml/model-evaluation.md)
- [AI agent](/concepts/ai-ml/ai-agent.md)
- [Inference throughput/latency/cost](/concepts/ai-ml/inference-tradeoffs.md)
- [Prompt engineering](/concepts/ai-ml/prompt-engineering.md)
- [Tool-call guard](/concepts/security/tool-call-guard.md)
- [Decision threshold](/concepts/ai-ml/decision-threshold.md)
- [Architecture decision record](/concepts/architecture/adr.md)
