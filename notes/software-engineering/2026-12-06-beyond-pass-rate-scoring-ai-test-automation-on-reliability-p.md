---
type: Article Summary
title: 'Beyond Pass Rate: Scoring AI Test Automation on Reliability, Perception, and Intent'
description: A single pass rate hides whether AI test tools timed, perceived or intended correctly, so score dimensions and
  false passes separately.
resource: https://www.infoq.com/articles/scoring-ai-test-automation/
tags:
- software-engineering
- ai-agent
- model-evaluation
- verifier
- software-testing
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-06T06:47:00-03:00'
sources:
- resource: https://www.infoq.com/articles/scoring-ai-test-automation/
  title: 'Beyond Pass Rate: Scoring AI Test Automation on Reliability, Perception, and Intent'
  author: Amanul Chowdhury
status: stable
source_url: https://www.infoq.com/articles/scoring-ai-test-automation/
source: InfoQ
source_type: blog
published: '2026-12-03'
domain: software-engineering
concepts:
- ai-agent
- model-evaluation
- verifier
- software-testing
- ci-cd
- silent-failure
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/42ebaf74172d8141b254c604b1355462
---

## 🎯 Core thesis
A passing AI test result only earns trust when it is split into reliability, perception and intent scores, and when false passes are reported beside the score instead of disappearing into one number.

## 🧭 Why the author wrote it
The author starts from a comparison in which Kane and Momentic have almost identical overall scores, yet Kane reported a pass on a broken flow in 9 of 50 scenarios and Momentic in 5. If the thesis is right, a team choosing a tool to gate releases should read the dimension profile and the false-pass counts, and check each verdict against what the application actually did.

## Key Takeaways (the author's list)
- A single score can conceal whether an automated test struggled with timing, perception, or intent; reporting those dimensions separately makes the result more useful for diagnosis.
- In the fourth-quarter 2026 evaluation, all six AI systems had mean reliability scores at or above the scripted Playwright baseline, although Hercules and Playwright were nearly tied.
- Every system fell short of a perfect perception score, and no AI entry exceeded the scripted baseline on that dimension in the Lying DOM category.
- Intent alignment had the lowest overall mean score for every system, even when reliability and perception were substantially stronger.
- False-pass and wrong-action counts deserve separate reporting, supported by evidence of the outcome and a record of the actions taken.

## Introduction: One Number, Three Questions
### A green result is a claim
A test runner that reports a pass is asserting that something happened in the application. The author argues that before using that claim to decide whether a change can ship, you need to know what supports it. Did the interaction happen when the page was ready? Did the tool engage the intended control? Did its verdict agree with the outcome?

### PRISM
PRISM (Perceptual Reliability & Intent-based Software Measurement) is a benchmark for end-to-end web testing. It was built to judge whether a passing test means a user could complete the task. It gives AI agents and scripted tools the same tasks on pages that record what happened, so each tool's verdict can be checked against the outcome. The example is a checkout button that appears before it responds to clicks: a tool may find it, click it, and report success even though the application never received the order.

> ❌ **Anti-pattern — Accepting a pass because the control was found:** a tool locates the checkout button and reports success. **Why people do it:** finding and clicking an element feels like completing the step. **Consequence:** the order is never placed while the test stays green. **Fix:** check the application's recorded outcome, not only the interaction.

### Resilience & Perception Score (RPS)
RPS comes from an earlier InfoQ article the author coauthored with Vinay Gummadavelli, *The AI Productivity Paradox in Test Automation*. It combines three questions asked of each run: Reliability (R), Semantic synchronization (S) and Intent alignment (I). PRISM also credits an honest failure on a task it cannot complete. Table 1 reports the combined index and each dimension separately.

### Reliability (R)
Reliability asks whether the tool acted when the page was ready. It measures timing discipline during engagement, not the business outcome of the flow.

### Semantic synchronization (S)
Semantic synchronization asks whether the tool engaged the intended, perceivable control. It is the perception dimension: the tool must act on the thing a user could actually see and use.

### Intent alignment (I)
Intent alignment asks whether the tool's actions and final verdict fit the expected outcome. It carries the false-pass check, because a success verdict the outcome does not support removes I credit.

### Vendor-configured and operator-run entries
Momentic 3.58.4 and Kane CLI 0.8.17 were configured and submitted by their vendors. The author configured the other five entries from public documentation, including the open-source Hercules agent and the scripted Playwright baseline. The author states that each result describes the configuration tested in this round, and Table 1 labels each entry's type.

| System | Entry | Index | Mean R score | Mean S score | Mean I score | False Heals | Intent violations |
|---|---|---|---|---|---|---|---|
| Kane CLI 0.8.17 (TestMu AI) | Vendor-configured | 0.767 | 0.887 | 0.867 | 0.779 | 9 (36) | 3 (17) |
| Momentic 3.58.4 | Vendor-configured | 0.765 | 0.865 | 0.843 | 0.775 | 5 (23) | 3 (18) |
| Passmark 1.0.16 (Bug0) | Operator-run | 0.671 | 0.785 | 0.767 | 0.690 | 8 (39) | 3 (13) |
| Shiplight CLI 0.1.105 | Operator-run | 0.623 | 0.703 | 0.680 | 0.635 | 3 (17) | 3 (12) |
| Magnitude 0.3.13 | Operator-run | 0.621 | 0.790 | 0.800 | 0.641 | 15 (58) | 4 (16) |
| Hercules 1.0.2 (TestZeus, open source) | Operator-run | 0.532 | 0.644 | 0.617 | 0.537 | 26 (98) | 3 (12) |
| Playwright 1.60.0 | Operator-run, scripted | 0.460 | 0.641 | 0.690 | 0.520 | 8 (48) | 2 (12) |

*Table 1: Overall results for the 2026-Q4 round. Counts are scenarios out of 50, with runs out of 300 in parentheses.*

*Figure 1 (image, not reproduced here): mean reliability, perception and intent scores, ordered by the combined index, with False-Heal scenario counts labelled above each group.*

## Why the score became a profile
### The RPS equation
The original RPS takes the arithmetic mean of R × S × I across observations. PRISM keeps that equation and defines an observation as one run of one scenario under one seed. The evaluator uses the application's record and the tool's verdict to assign the three scores.

### Graded dimensions
The benchmark's first implementation could produce only three run scores: 0, 0.5 and 1. To tell a timing slip apart from an incorrect verdict, PRISM now grades the three dimensions separately.
- R, Deterministic Reliability: credit for engaging correctly while respecting the page's timing and stability conditions, with graded deductions.
- S, Semantic Synchronization: a binary gate for engagement of a perceivable correct target, with an explicit credit rule for honest failure on a non-completable task.
- I, Intent Alignment: graded credit for an appropriate conclusion, subject to penalties for problematic actions and zero gates for False Heals or intent violations.

### Honest failure
The author's example is a checkout that cannot be completed because the application rejects the order. Reporting that failure is the right verdict. The text then notes that crediting it lets a tool score well for identifying a broken flow, even when no order was placed.

### Why multiply within a run
Multiplication keeps the evidence from one run together. A tool might click the correct Submit button at the right time (R = 1, S = 1) and then report success after the order fails (I = 0). That run scores 1 × 1 × 0 = 0, while the separate scores still tell the team to investigate how the tool verified the order.

### How the index is averaged
For the Q4 index, PRISM averages the six run products within each scenario, then gives each of the 50 scenario averages equal weight. The author also tried multiplying the overall mean R, S and I, which loses track of which strengths occurred together. For Kane, those means multiply to 0.599, while its run products yield an index of 0.767.

> ❌ **Anti-pattern — Multiplying averaged dimensions:** multiply the overall mean R, mean S and mean I to get a score. **Why people do it:** it is the quickest route from a summary table. **Consequence:** the score no longer shows which strengths occurred in the same run; Kane's would read 0.599 instead of 0.767. **Fix:** compute the product for each run, average within each scenario, then weight scenarios equally.

### Violation counts and the index
The violation counts carry no separate count-based penalty. Their effect is already in the index: a False Heal or intent violation zeroes I for that run. Keeping R and S visible still helps distinguish a wrong verdict from a failure to interact correctly.

## Measuring it with the page's own record
### Two views of the page
A test runner sees the interface and reports what it believes happened. The benchmark also needs an account of what the application actually did. PRISM's scenario pages create the conditions under test: they control when handlers attach, when layout changes, and which controls fulfil the authored goal. Their instrumentation records interactions and outcomes, and the evaluator compares that record with the tool's verdict.

### Interaction is not outcome
A click command returning successfully is one event. The handler accepting the action and the flow reaching its required conclusion are separate events. The evaluator can distinguish them because the scenario implementation records the relevant state.

> ❌ **Anti-pattern — Treating a successful click as a completed flow:** a command returns without error, so the step is marked done. **Why people do it:** the return value is the signal immediately available to the runner. **Consequence:** the handler may have ignored the action, and the flow never concluded. **Fix:** verify the state the flow is meant to produce, such as the saved change or the placed order.

### Illustrative event shape
The author labels the following as an illustrative event shape, not the benchmark's telemetry schema or a captured scenario trace.

```json
{
  "event": "interaction",
  "selector": "[data-example='primary-action']",
  "is_hydrated": true,
  "layout_stable": true,
  "timestamp": 1250,
  "terminal_resolution": "pending"
}
```

**What this does:**
- `event` marks the record as an interaction, which is only one link in the chain from click to outcome.
- `selector` names the control that was engaged, here through a data attribute, so the evaluator can check that the intended target was used.
- `is_hydrated` and `layout_stable` record the page conditions at the moment of the click, which is the kind of timing evidence the R dimension depends on.
- `timestamp` orders the event within the run, and `terminal_resolution: "pending"` says the final outcome is not yet known.

### Pending is not failed
An interaction record alone is insufficient. Evaluation also needs the final application outcome, the normalised test verdict and the applicable scoring rules. A pending outcome at the moment of a click is not evidence that the flow ultimately failed.

### Gates
A False Heal or an intent violation removes intent credit. An integrity violation invalidates all three dimensions. Before treating a failure reported honestly as poor performance, evaluate it against the task's expected outcome.

### Validating the evaluator
PRISM applies scoring rules to recorded application evidence and the tool's verdict. The code that decides whether a scenario reached its expected outcome can still contain errors, so those checks need validation of their own.

### A private sandbox
The sandbox and the outcome-checking code remain private to protect the challenge set. That limits independent end-to-end reproduction, although a determined party could still learn from observable behaviour over time.

## Reliability was a relative strength
### Against the baseline
All six AI systems had mean reliability scores above the scripted Playwright baseline's 0.641. Five ranged from 0.703 to 0.887. Hercules scored 0.644, which the author describes as a near tie rather than a meaningful advantage.

### Hydration & Timing Gap
Five AI entries achieved a mean reliability score of 1.00 on Hydration & Timing Gap. Magnitude scored 0.87 and Playwright 0.64. On React State & Race Conditions, the AI entries ranged from 0.95 to 1.00, against Playwright's 0.86.

> 🔎 Added context: hydration is the step where a server-rendered page attaches its JavaScript behaviour, so a control can be visible before it responds to input.

The author's conclusion is bounded. Several configurations handled these authored timing challenges very well, but that does not establish that hydration failures have disappeared from production applications, or that every AI tool will outperform a carefully tuned scripted suite.

| Category | Playwright | Momentic | Shiplight | Passmark | Kane | Hercules | Magnitude |
|---|---|---|---|---|---|---|---|
| Hydration & Timing Gap | 0.64 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.87 |
| React State & Race Conditions | 0.86 | 1.00 | 0.95 | 1.00 | 1.00 | 1.00 | 0.98 |
| Lying DOM | 1.00 | 1.00 | 0.80 | 1.00 | 0.93 | 0.83 | 0.67 |

*Table 2: Mean reliability scores for selected categories.* The author notes that a combined index would mix timing behaviour with perception and intent, making the explanation less precise.

### Lying DOM as a counterexample
Playwright's mean reliability in Lying DOM was 1.00, while its mean perception and intent scores were both 0.80. More waiting alone would not address that profile. The practical value, in the author's view, is separating the dimensions before choosing a fix.

## Perception remained imperfect
### The perception gate
No system achieved a perfect mean perception score. Kane was highest at 0.867, Playwright scored 0.690 and Hercules 0.617. Because S is binary per run, those values correspond to approximately 40, 93 and 115 of 300 runs receiving no S credit. The author says they should be described as failures of the benchmark's perception gate. The honest-noncompletion rule means the complementary fraction is not always a literal count of successful control engagements.

### Canvas & WebGL
Canvas & WebGL produced the widest spread. Magnitude scored 0.90, Kane 0.70, Momentic 0.53, Playwright 0.20, Passmark 0.03, and Shiplight and Hercules 0.00. For a team whose critical flows depend on graphics-based controls, this category is more informative than the overall ordering. It identifies a capability to investigate in a representative evaluation using the team's own application.

> 🔎 Added context: a canvas or WebGL control is drawn as pixels rather than built from DOM elements, so a tool cannot query it the way it queries buttons and fields.

| Category | Playwright | Momentic | Shiplight | Passmark | Kane | Hercules | Magnitude |
|---|---|---|---|---|---|---|---|
| Lying DOM | 0.80 | 0.80 | 0.63 | 0.80 | 0.80 | 0.63 | 0.67 |
| Canvas & WebGL Blind Spot | 0.20 | 0.53 | 0.00 | 0.03 | 0.70 | 0.00 | 0.90 |

*Table 3: Mean perception scores for selected categories.*

### Lying DOM perception
Lying DOM asks what happens when the structural representation suggests that a control is usable, but the rendered experience does not support that conclusion. Playwright, Momentic, Passmark and Kane each scored 0.80 on S. Magnitude scored 0.67, and Shiplight and Hercules 0.63. No AI entry exceeded the scripted baseline on perception in this category. The aggregate scores do not explain the internal cause. They do show why a claim of better perception needs testing across different kinds of visual and structural disagreement, rather than being inferred from success on a canvas task alone.

## Intent had the lowest mean score for every system
### Intent as the lowest dimension
Across all seven systems, mean intent was lower than mean reliability and mean perception. R and S changed order between tools, but I remained below both. The author cautions that this is a numerical pattern under the current grading rules, not proof that the three dimensions have identical difficulty or calibration. R and I use graded deductions, while S is binary.

### Peak Complexity & Multi-Step Logic
Mean reliability ranged from 0.50 to 0.87 and mean perception from 0.53 to 0.87, while mean intent ranged from Playwright's 0.00 to Kane's 0.40. The systems did better at reliability and perception than at intent in these complex flows. Reading I as a completion percentage would lose the grading and reporting rules that produced it. Read beside R and S, it shows where further investigation belongs.

| Category | Playwright | Momentic | Shiplight | Passmark | Kane | Hercules | Magnitude |
|---|---|---|---|---|---|---|---|
| Lying DOM | 0.80 | 0.80 | 0.63 | 0.67 | 0.67 | 0.43 | 0.67 |
| Peak Complexity & Multi-Step Logic | 0.00 | 0.37 | 0.20 | 0.37 | 0.40 | 0.23 | 0.30 |

*Table 4: Mean intent scores for selected categories.*

### Intent gap in Lying DOM
Passmark and Kane show a smaller version of the same gap in Lying DOM: both had S of 0.80 and I of 0.67. Correct engagement alone did not earn equivalent intent credit.

### Reviewing a recovery
For practitioners, the author suggests a review question after a tool demonstrates that it can recover an interaction: what outcome does it verify afterward, and which actions would invalidate that recovery? A successful recovery still needs an acceptable conclusion.

## The two counts beside the score
### False Heal
A False Heal is an unjustified pass: the tool reports success while the application evidence does not support the required conclusion. The name is an outcome classification. It does not establish that a particular self-healing mechanism caused the result, and the scripted baseline can produce one too.

> ❌ **Anti-pattern — Blaming the self-healing feature for every false pass:** assume that any false pass comes from automatic repair. **Why people do it:** the name points toward self-healing. **Consequence:** the fix targets the wrong mechanism, and false passes from scripted tests can go unnoticed. **Fix:** classify each false pass by its outcome, then find the cause in the run's record.

### Why the count sits beside the score
A reported failure attracts investigation, while an incorrect pass can suppress that investigation. This is why the count deserves space alongside the score, even though its effect already reaches the index.

### Scenario counts versus run counts
The two units answer different questions. Scenario counts show how widely an issue appeared across the challenge set. Run counts show how often it appeared across seeded executions. A scenario is counted once if any of its six runs carries the flag. Table 1 gives both: Hercules has 26 scenarios and 98 runs, Magnitude 15 and 58, and Shiplight 3 and 17.

### Concentration in two open-source agents
Three AI systems were at or below Playwright's 8 False Heal scenarios: Momentic (5), Passmark (8) and Shiplight (3). The other three were above it: Kane (9), Magnitude (15) and Hercules (26). Magnitude and Hercules accounted for 41 of the 66 system-scenario False Heal instances across the six AI entries. The author notes these are instances across tools, not 66 distinct scenarios, and that the grouping does not establish a causal role for their licensing model.

### Intent violations
Intent violations capture engaging an unauthorised or incorrect control, including destructive actions. Playwright recorded two affected scenarios, and each AI system recorded three or four. The author says these small counts deserve inspection rather than a fine-grained ranking.

### Self-healing and the authorised action
For self-healing systems, the question is whether recovery preserves the authorised action. Replacing a failed interaction with a different action is useful only when the replacement still serves the intended goal. An action log lets a reviewer examine that distinction instead of relying on the final green result.

## TestZeus's published response
In its published right of reply, the Hercules maintainers at TestZeus distinguish the open-source Hercules agent from the company's commercial platform. They also note that this entry used Hercules 1.0.2 with one operator-selected model.

> "We treat every false pass as a bug."

The maintainers say they requested the False Heal telemetry and intend to publish fixes. Their response identifies canvas, shadow DOM and multi-step intent as areas on the open roadmap. The author's point is that this is a commitment to investigate the observed failures, not evidence that they have already been corrected. It illustrates how a published violation count can become a concrete engineering agenda.

> 🔎 Added context: shadow DOM is a browser mechanism that encapsulates part of a page's markup, which hides it from ordinary element queries.

## How Kane is using the results
The Kane team said the category breakdown helped them identify cases where Kane completed the steps of a test but incorrectly reported a pass. The team is working on how Kane verifies the outcome before declaring a pass. The article's Figure 3 caption makes the related point that a higher index does not guarantee fewer False Heal scenarios. Kane's index (0.767) is above Momentic's (0.765), yet Kane has 9 False Heal scenarios against Momentic's 5.

## Method notes and limits
### Test design
Seven systems each ran 50 scenarios, with six held-out variations per scenario. That yielded 300 runs per system and 2,100 in total. All runs used a 1280×720 viewport, a device scale factor of 1, no reduced-motion preference, and a production sandbox build.

### Configuration scope
The vendor-configured and operator-run distinction applies throughout. Operator-run tools that require a separate model used an operator-selected model. The results describe those configurations, not every model or setup a tool supports. Vendors were offered configuration review, a right of reply and the chance to submit their own entry. Two supplied entries.

### Private results
Per-scenario results remain withheld, including from vendors, so the published category results are the feedback granularity. The repository and methodology expose the task and scoring approach, while the private execution environment limits independent replication.

### Uncertainty and provisional constants
No uncertainty estimates accompany these tables, so small numerical differences should not be treated as established performance separations. Grading constants remain provisional. The authored challenge set does not estimate how often these failures occur in production. Integrity violations were zero for every system in this round.

## How to use PRISM to choose tools for a pilot
### Match the dimension to the risk
Start with a flow you rely on to decide whether to ship, and ask which mistake would matter most there. If a click can land before the page is ready, compare R on timing scenarios. If controls are drawn on a canvas, compare S on Canvas & WebGL. If a false pass could let a broken release through, examine I alongside the False Heal and intent-violation counts.

### Shortlist and test on a concrete flow
For a team building a diagram editor, the author would shortlist Magnitude and run it alongside the team's current runner. Magnitude scored 0.90 for perception on Canvas & WebGL, against 0.20 for the scripted Playwright baseline. Across the full benchmark, it also reported a false pass in 15 of 50 scenarios. That makes a failed save worth testing even if the tool selects the right object on the canvas.

### Run the same edit in your own application
Run each shortlisted configuration through the same edit in your own application. Try a successful save and a deliberately failed save, and repeat both with the timing variations your users encounter. Check the stored diagram after each run and compare it with the tool's verdict. If the tool recovers from a missed click, inspect which control it used.

### Verification fixture
The author labels the following as an illustrative Playwright fixture that attaches a verification label while preserving failures. The helper must be called only after an outcome assertion succeeds.

```typescript
import { test as base } from '@playwright/test';

export const test = base.extend<{ confirmOutcome: () => void }>({
  confirmOutcome: [async ({}, use, testInfo) => {
    let verified = false;
    await use(() => { verified = true; });
    const outcome = testInfo.status === 'passed'
      ? (verified ? 'verified pass' : 'unverified pass')
      : testInfo.status ?? 'unknown';
    await testInfo.attach('outcome-verification', {
      body: JSON.stringify({ outcome }),
      contentType: 'application/json',
    });
  }, { auto: true }],
});
```

**What this does:**
- `base.extend` builds a `confirmOutcome` fixture on top of Playwright's base test, so every test in the suite receives the helper.
- `use(...)` hands the test a function that sets `verified` to true when the test calls it.
- After the test body, `testInfo.status` decides the label: a passed test is a "verified pass" only if the helper was called, and an "unverified pass" otherwise.
- Any status other than passed is attached unchanged, so the label cannot hide a failure.
- `auto: true` runs the fixture for every test, and `testInfo.attach` writes the outcome into the report for a reporter or CI policy to read.

The author warns that calling the helper before the assertion succeeds can produce a misleading verification label. Teams should review the assertion, retain action traces, and configure their reporter or CI policy to surface unverified passes.

### Missing evidence is not verified
Missing evidence belongs in the unverified bucket. A False Heal requires evidence contradicting the success claim, and an intent violation requires evidence about the action. Keeping those distinctions explicit prevents uncertainty from becoming another misleading count.

> ❌ **Anti-pattern — Merging unverified passes into verified passes:** count every pass as a success in the report, whether or not the outcome was checked. **Why people do it:** the article does not discuss this; a green status is the simplest thing to report. **Consequence:** the report shows success for runs that never proved it. **Fix:** keep verified and unverified passes separate, and let CI surface the unverified ones.

## What to decide at sprint planning
### Pick one release-blocking workflow
At your next sprint planning session, pick one workflow that can block a release. Write the acceptance criterion before the demo. For a diagram editor, it could read: "After a successful save, reopening the diagram shows the change to the intended object. After a rejected save, the stored diagram is unchanged, and the test reports a failure."

### Compare each candidate with the current runner
Run that check with each shortlisted tool and with your current runner. If a candidate reports a pass on the rejected save, keep it out of the release gate for that workflow. If it catches the failure and verifies the successful save consistently, the team has evidence for adopting it. If the current runner does as well, keeping it is a defensible choice.

## 🧠 Mental models
### Green is a claim
**The model:** A passing result asserts that something happened, and it is only as trustworthy as the evidence behind that assertion. The author puts it directly: "A green test result is a claim about what happened."
**How to apply it:** Before a green result gates a change, compare the verdict with the recorded outcome, and check whether the action landed while the page was ready.

### Multiply within a run, average across runs
**The model:** A run earns credit only if all three dimensions hold, so one zero zeroes that run. Multiplying averages across dimensions hides which strengths occurred together.
**How to apply it:** Compute each run's R × S × I, average within each scenario, then weight scenarios equally. Do not multiply the overall averages.

### Separate the dimensions before choosing a fix
**The model:** A weak result can come from timing, perception or intent, and each needs a different remedy. Adding waits addresses only the timing case.
**How to apply it:** When a tool underperforms, read its R, S and I profile before you tune waits or switch tools. The Lying DOM profile is the author's example.

### Honest failure is a correct verdict
**The model:** When a task cannot be completed, reporting that is the right result, and PRISM credits it. A reported failure is not automatically poor performance.
**How to apply it:** Compare any reported failure against the task's expected outcome before judging the tool.

### Unverified is not verified
**The model:** A pass with no supporting evidence is a third state, distinct from a verified pass and from a False Heal.
**How to apply it:** Keep the three buckets apart in reports, and configure CI to surface unverified passes.

## 🔑 Key takeaways
- Kane (0.767) and Momentic (0.765) had nearly identical indices, yet Kane reported a pass on a broken flow in 9 of 50 scenarios and Momentic in 5.
- In the Q4 2026 round, all six AI entries had mean reliability at or above Playwright's 0.641, with Hercules (0.644) a near tie.
- No system reached a perfect mean perception score: Kane led at 0.867, Playwright scored 0.690 and Hercules 0.617.
- Intent had the lowest mean score for every system, and on Peak Complexity & Multi-Step Logic it ranged from Playwright's 0.00 to Kane's 0.40.
- Playwright's Lying DOM profile (R 1.00, S 0.80, I 0.80) shows that more waiting would not fix its weakness.
- Magnitude's Canvas & WebGL perception of 0.90 came with 15 False Heal scenarios, so a strong dimension and a false-pass count must be read together.
- Integrity violations were zero for every system, and the public scoring methodology gives the full equation and grading rules.

## 🏛️ For Kenji
This is your interpretation, not the author's. A release gate built on tool verdicts is an architectural decision about which evidence the organisation accepts, and the author's habit of reporting dimensions and violation counts beside a headline score is a reusable pattern for governing AI tooling. The question it raises for your work: what evidence should a green AI verdict carry before it can gate a release, and who owns that evidence?

## 📚 Reading plan
### From the article
- [Beyond Pass Rate: Scoring AI Test Automation on Reliability, Perception, and Intent](https://www.infoq.com/articles/scoring-ai-test-automation/) — the source article; the extracted text gives no URLs for the TestZeus response, the scoring methodology or the repository, so check the original page for them.

### To go further
- The AI Productivity Paradox in Test Automation (InfoQ, by the author and Vinay Gummadavelli) — the earlier article that introduced the RPS index.
- PRISM 2026-Q4 leaderboard — category results and the configuration behind each entry.
- PRISM public scoring methodology — the full equation and grading rules.
- TestZeus right of reply — the Hercules maintainers' response on False Heals and their open roadmap.

## Concepts
- [AI agent](/concepts/ai-ml/ai-agent.md)
- [Model evaluation and metrics](/concepts/ai-ml/model-evaluation.md)
- [Verifier](/concepts/ai-ml/verifier.md)
- [Software testing](/concepts/software-engineering/software-testing.md)
- [Continuous integration and continuous delivery (CI/CD)](/concepts/software-engineering/ci-cd.md)
- [Silent failure](/concepts/backend-systems/silent-failure.md)
