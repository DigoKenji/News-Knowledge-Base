---
type: Article Summary
title: 'Dependable Decisions from Probabilistic Components: Distributional Guarantees and Sealed Decision Manifests'
description: Dependable AI decisions need a deterministic control structure, versioned context, distributional guarantees
  and sealed manifests, not a deterministic model.
resource: https://www.infoq.com/articles/dependable-ai-sealed-decision-manifests/
tags:
- ai-ml
- human-in-the-loop
- abstention
- ai-agent
- rag
- model-evaluation
- mlops-llmops
- context-engineering
- idempotency
- circuit-breaker
- durable-execution
- silent-failure
- indirect-prompt-injection
- observability
- software-testing
- distributional-guarantee
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-08T06:47:00-03:00'
sources:
- resource: https://www.infoq.com/articles/dependable-ai-sealed-decision-manifests/
  title: 'Dependable Decisions from Probabilistic Components: Distributional Guarantees and Sealed Decision Manifests'
  author: Agnivesh Middela, Pradeep Gunjala, Pierre Vassal
status: stable
source_url: https://www.infoq.com/articles/dependable-ai-sealed-decision-manifests/
source: InfoQ
source_type: blog
published: '2026-12-08'
domain: ai-ml
concepts:
- human-in-the-loop
- abstention
- ai-agent
- rag
- model-evaluation
- mlops-llmops
- context-engineering
- idempotency
- circuit-breaker
- durable-execution
- silent-failure
- indirect-prompt-injection
- observability
- software-testing
- distributional-guarantee
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/430baf74172d813fae2ae23e41646d0f
---

## 🎯 Core thesis
Dependable systems built on probabilistic components come from constraining the model inside a governed workflow with explicit, testable decision boundaries and versioned, reconstructable evidence, not from making the model deterministic.

## 🧭 Why the author wrote it
The article starts from an incident: a model read the same document as present on one run and missing on another, with nothing changed between runs, and the team could not explain or reproduce it. If the thesis is right, teams stop asking whether the model always gives the same answer and instead define acceptable variation, gate releases on it, and keep records that let any single decision be reconstructed.

## Key Takeaways (the article's own list)
The article opens with five bullets that summarise its argument. Each is expanded here.

### Dependability is constrained, not deterministic
The article's first claim is that dependability does not come from making a probabilistic model deterministic. It comes from confining the model to a governed workflow whose decision boundaries are written down and testable. The effort moves from tuning the model to engineering the process around it.

### "Same input" needs a versioned context
"Same input" only has meaning when the whole decision context is versioned: the case snapshot, applicable date, model, prompt, rules, retrieval corpus and verification policy. Pinning the model alone leaves the other drivers of change unrecorded. Each item can change an outcome, so each needs a version identifier.

### Repeatability, correctness and confidence differ
The article's point is that these three are separate properties. A system can be perfectly repeatable and completely wrong. The section on this topic below develops the distinction.

### The sealed decision manifest
Every material transaction should produce a sealed decision manifest, so the original outcome can be reconstructed and audited even when a rerun does not reproduce it. The manifest records what the system did. It makes no promise about what the model would do again.

### Form I-9 is the example, not the boundary
The article uses Form I-9 verification as its example and says the pattern holds wherever a probabilistic step sits in a regulated workflow. Its qualification condition is a replayed golden test set. The article does not claim the pattern is specific to employment law.

## Opening (no heading in the original)
The article begins by contrasting traditional software with probabilistic components, then gives its incident example.

### Deterministic contract
Traditional software was never perfectly deterministic, since engineers always dealt with race conditions, retries and distributed state. At the application boundary, though, they could specify a deterministic contract: given the same inputs and state, the expected result was known in advance. Tests work because expected results can be asserted, defects can be replayed, and releases can be compared. The article argues that a probabilistic model disturbs exactly this contract.

### A failure that does not reproduce
In the article's example, a new-hire onboarding system uses a model to read identity documents and decide whether the evidence Form I-9 requires is present. On the production run the model reports a required document missing, and a deterministic workflow returns the case to the employee. The employee disputes it, and an engineer replays the same file with the same prompt and model version. This time the model finds the document on page two. The outcome changed because one probabilistic step landed differently.

The team then has questions it cannot answer: how often this class of document comes back inconsistent, whether disagreements cluster near decisions that matter, and when to trust the model versus a person. Without answers the incident is closed as could-not-reproduce, even though the behaviour was real.

> ❌ **Anti-pattern — closing as could-not-reproduce:** treating a non-reproducing model outcome as a bug that went away. **Why people do it:** the rerun looks clean and the ticket is cheap to close. **Consequence:** the real behaviour stays unmeasured and can recur. **Fix:** record the original execution in a manifest and measure how often similar cases flip.

### Measured instability
The article says the instability is measured beyond employment checks. A 2025 study in the Journal of General Internal Medicine queried six commercial models five times each across four clinical scenarios. Internal consistency was as low as 0.60, which the article glosses as models changing their recommendation on two runs out of five for the same case. The FDA's 2025 draft guidance for AI-enabled device software asks manufacturers to characterise repeatability and reproducibility directly.

The section closes on the article's stated challenge: the aim is not to force probabilistic components to behave like deterministic code, but to build dependable systems around them.

### EU AI Act Article 15
Article 15 requires high-risk AI systems to achieve an appropriate level of accuracy, robustness and cybersecurity, and to "perform consistently in those respects throughout their lifecycle". It also requires accuracy metrics to be declared. The author stresses the word "consistently", which reads as a requirement about sustained behaviour over time, not about one correct run.

## What Changes When a Rule Becomes a Model
### From input to output to input to distribution
A rule can be described as input → expected output. A probabilistic component is better described as input → distribution of possible outputs. The article asks why accept that at all, and answers that models read evidence rules cannot: a photograph of a document in any layout, in any condition, with fields no schema anticipated. The question, in the article's words, "is not whether to use a model, but what to let it decide."

> ❌ **Anti-pattern — treating variation as a configuration problem:** assuming that pinning the settings will stop the output moving. **Why people do it:** a configuration change is cheap and looks like a fix. **Consequence:** the variation is hidden rather than measured, and repeatability is mistaken for reliability. **Fix:** keep the controls, which the article says are worth using, and also measure variation and correctness separately.

## Repeatability ≠ Correctness ≠ Confidence
### Point guarantee versus distributional guarantee
For a deterministic component, engineers define a point guarantee: for this input, the system must produce this result. For a probabilistic component, the article asks for a distributional guarantee with four parts. For this class of inputs, the system must produce an acceptable result at least this often, stay within this level of variation, escalate under these conditions, and keep enough evidence to reconstruct an individual decision.

### Who defines "acceptable"
The article is explicit that engineering does not set the acceptable level. That number belongs to whoever owns the business risk. The engineering job is to make it explicit, testable and enforced.

### Measuring variation
Knowing a model is usually right is not enough. Teams need to know how often repeated executions agree, which cases are unstable, how often instability crosses a business decision boundary, and what variation is acceptable. Without those numbers there is no reliability baseline, and no way to judge whether a model upgrade is better.

> ❌ **Anti-pattern — repeatability as proof of correctness:** reading consistent output as evidence that the output is right. **Why people do it:** stable results feel trustworthy and are easy to check. **Consequence:** a system that returns the same wrong answer a hundred times passes every consistency check. **Fix:** measure agreement, correctness and confidence as three separate properties.

### Decision provenance
Saying "the model returned this answer on that invocation" is not enough if replaying the case gives something different. The article lists what a dependable system must capture: input, retrieved evidence, model and prompt versions, configuration, tool calls, policy versions, final decision, validation signals and any human intervention. "We aren't trying to see inside the model. We're trying to reconstruct the system execution that produced the business outcome." The article ties production incidents and model upgrades to one root cause: the organisation never defined what dependable behaviour meant for the probabilistic step.

## Principles for Dependable Agentic Systems
### A probabilistic decision component inside a deterministic control structure
The article does not expect the model to give the guarantees deterministic software once did. The architecture around it must constrain what it can do, ground what it knows, bound how long it can act, preserve what happened, and keep measuring whether the system stays in its intended operating envelope. The article's framing is that "an agentic system is best understood not as an autonomous model but as a probabilistic decision component inside a deterministic control structure."

### The six areas of architectural control
The six areas in the article's Figure 1 (an image, not reproduced here) are its synthesis of agent-architecture guidance from Microsoft, Google Cloud and Anthropic, plus what this workflow required. They are sequenced from defining scope through to feeding production evidence back into scope.
- Scope and control: what the agent may do, and whether each decision point is owned by code, the model, a human or an external trigger.
- Interfaces, context and grounding: versioned tool contracts, separated memory and context, and factual output tied to authoritative sources.
- Action boundaries and safety: treat everything the model reads as untrusted, scope autonomy by risk and reversibility, and keep execution in deterministic hands.
- Execution reliability: cap loops, calls, time and cost, and place idempotency, checkpoints and circuit breakers where agents fail.
- Evaluation and oversight: test continuously and tier human review by risk.
- Observability and lifecycle governance: trace the trajectory, automate repeatable checks, and version every artifact that shapes behaviour.

Baseline controls sit underneath all six: identity, authorisation, transaction and dependency management, and network security.

## The Workflow: Form I-9 Verification in U.S. New-Hire Onboarding
### The reviewer's task
Every new hire in the United States completes Form I-9, and someone has to check it. The reviewer opens several documents, identifies their types, compares names and dates, checks expiration information, works out whether required evidence is missing, and consults the applicable policy. At hiring volume this is slow, and errors creep in. The AI-assisted workflow speeds up the review without giving the model authority over the final decision. The reviewer receives an evidence-backed summary in which every finding links to its supporting document.

### The reviewer summary
```text
Documents received:      3
Missing evidence:        1
Potential name mismatch: detected
Expiration check:        requires review
Recommended state:      HUMAN_REVIEW
```
**What this does:**
- Gives the reviewer a compact status for each check, not raw extraction output.
- "Documents received" and "Missing evidence" are counts. "Potential name mismatch" and "Expiration check" are findings that need a person's attention.
- "Recommended state: HUMAN_REVIEW" is a recommendation. The article's design has deterministic code, not the model, set the workflow state.
- The column alignment is for scanning. The article presents it as a summary, not as code.

### Completeness is only part of the problem
Completeness asks whether the employee supplied the evidence Form I-9 requires. A case can hold apparently valid evidence and still need different treatment, depending on when the application was filed, when a document was issued, its category, or which policy version was in force. A retrieval system may return the newest policy because it is authoritative and highly relevant, and still return the wrong policy for this case. The narrower question is which authoritative policy applies to this employee's evidence and case date.

Historical policy versions stay available with applicability metadata: effective date, superseded date, document category and authority. Evidence and policy are both validated before any recommendation reaches a reviewer. The article's boundary is stated plainly: "the model reads the documents, but it does not decide which rules apply to them."

> ❌ **Anti-pattern — newest-policy-wins retrieval:** returning the most recent, most relevant policy whatever the case date. **Why people do it:** newest and most relevant look like safe defaults. **Consequence:** a case is judged against a rule that was not in force for it. **Fix:** resolve the applicable version from effective and superseded dates before any recommendation is generated.

Figure 2 (an image, not reproduced here) shows the flow from upload through extraction and policy resolution to a reviewer decision, with the decision manifest recording each stage.

## Applying the Principles to the I-9 Workflow
The article maps the six areas onto the I-9 workflow, one numbered section each. Those sections follow.

## 1. Scope and Control
### A deterministic workflow with a bounded model layer
Code owns case state, deadlines, reminders, routing, escalation, and the versioned rules that evaluate acceptable document combinations. The model interprets document images, identifies missing or conflicting evidence, generates guidance from validated results, and surfaces signals for human review.

### No authority over the outcome
The model cannot determine employment eligibility, attest to authenticity, run E-Verify, or change legally consequential case state. The hiring manager keeps physical verification responsibility. The compliance administrator keeps verification and TNC responsibilities.
> 🔎 Added context: "TNC" is not expanded in the article. It refers to the tentative nonconfirmation step in the U.S. E-Verify process.

Uncertain extractions route to NEEDS_MORE_INFORMATION or HUMAN_REVIEW and cannot advance a case. The workflow stays bounded even if the model is unavailable or replaced.

## 2. Interfaces, Context and Grounding
### Minimum context and narrow tools
The model receives only the minimum case information its task requires. Tools are narrow, typed, versioned, and classified as advisory or orchestrator-controlled. The architecture separates the durable case record, provisional extraction results, regulatory reference data and the audit record.

### Authoritative policy source
The USCIS M-274 Handbook for Employers is the authoritative source for Form I-9 document requirements. Its applicable version is resolved from policy metadata before a recommendation is generated. Every rules result records the policy version and rule identifier.

### Provenance on extracted facts
Extracted facts keep their source, confidence and validation status. Missing or conflicting evidence stays explicit rather than inferred.

> ❌ **Anti-pattern — silently inferring missing facts:** filling gaps in an extraction so the case looks complete. **Why people do it:** a complete-looking result reads better and is easier to route. **Consequence:** the reviewer sees a case that is less complete than it appears, and the gap is never reviewed. **Fix:** keep every gap explicit with its validation status.

### Sealed decision manifest
Each material case produces a sealed decision manifest, which is a self-contained record of the inputs, evidence, applicable policy, system versions, validation checks, workflow outcome and reviewer action. "Sealed" means content-addressed and written once to an append-only store, so any later alteration is detectable, not merely discouraged. The manifest is retained under the same statutory schedule as the case record it describes, because Form I-9 evidence is not kept indefinitely. It becomes the single reference whenever the decision is later questioned.

## 3. Action Boundaries and Safety
### Untrusted until validated
Uploaded documents, retrieved content, tool results and model outputs are all treated as untrusted until validated. An agent can be steered by what it reads, not only by the prompt it receives, so none of that content can directly determine a workflow outcome.
> 🔎 Added context: this is the mechanism behind indirect prompt injection, where instructions hidden in content the model reads are followed as if they were legitimate.

### Independent authorisation and deterministic validation
Access is restricted by actor, case and workflow stage. Every state-changing action requires independent authorisation and deterministic validation by the orchestrator. Nothing the model produces reaches a state change without passing through code that could have rejected it.

## 4. Execution Reliability
### Bounded, event-driven invocations
The model layer runs through bounded, event-driven invocations rather than an open-ended reasoning loop. Each invocation has limits on time, retries, rework and resource use. A transient provider failure gets a bounded retry. Continued failure routes the case to manual review, not to an unbounded loop or a silent failure.

> ❌ **Anti-pattern — open-ended reasoning loop:** letting the model keep working until it produces an answer. **Why people do it:** a single open loop is simpler to write than explicit limits. **Consequence:** cost, latency and retries grow without bound, and failures become hard to see. **Fix:** cap time, retries and resources per invocation, and route exhausted cases to a reviewer.

### Idempotency and checkpoints
State-changing operations are idempotent and auditable, so retries cannot duplicate reminders or advance a case twice. Durable state and checkpoints let interrupted work resume without replaying completed actions.

### Circuit breaking and graceful degradation
Provider failures are contained with circuit breaking and graceful degradation. The system favours an explicit incomplete or review state over a confident but unsupported result. Reliability is measured by whether failures stay bounded, recoverable and visible to the right reviewer.

> ❌ **Anti-pattern — confident but unsupported result:** returning a normal-looking answer when the underlying step failed or lacked evidence. **Why people do it:** a normal-looking answer keeps the flow moving and passes shallow checks. **Consequence:** this is a silent failure, which error-based monitoring does not catch. **Fix:** make the incomplete or review state the default when support is missing.

## 5. Evaluation and Human Oversight
### Stability where the outcome changes
The system does not need identical wording on every run. It needs to stay stable where the outcome changes. Three differently worded explanations that all resolve to NEEDS_MORE_INFORMATION agree. A fourth that resolves to SUPPORTED does not. The first is variation in expression. The second is a crossed business boundary, and only the second is a defect.

### The golden test set
A golden test set is a versioned, labelled collection of representative cases, each carrying the workflow outcome it should reach. The outcome is the state the case lands in, not the wording the model produces. The set should be weighted toward the decision boundary, because a set drawn from ordinary traffic is dominated by clear-cut cases that could never detect a regression.

The article notes a bootstrap problem: before production data exists, nobody knows where the boundary sits. The advice is to start with the cases domain experts already argue about and let production move the weight over time. Each case is replayed several times. One pass records what happened on one invocation, while the flip rate across passes shows whether the case is stable at all. The article adds: "In our experience, it usually takes an incident before anyone builds one of these properly."

### Business-outcome metrics and gates
The article's Table 1 lists the metrics for the I-9 workflow, with example release gates.

| Metric | Definition | Example gate |
|---|---|---|
| False-clear rate | Material issues missed ÷ labeled cases containing an issue | < 0.5%; a critical miss opens an incident |
| Decision-boundary flip rate | Replayed cases entering different workflow states ÷ cases replayed | < 1%; zero in the critical invariant set |
| Critical-evidence recall | Critical missing or conflicting facts surfaced ÷ labeled cases containing them | ≥ 99%; higher for high-risk slices |
| Authority applicability accuracy | Cases using the correct policy version and window ÷ labeled cases | ≥ 99.5%; a mismatch disables recommendations |
| Unsupported recommendation rate | Recommendations lacking verified evidence ÷ audited recommendations | Zero in regression; quarantine in production |
| Human override rate | Reviewer-changed recommendations ÷ reviewed recommendations | Trend by slice; investigate a sustained 2× baseline |
| Escalation and abstention rate | Review or more-information cases ÷ eligible cases | An approved band; read beside false clears |

Table 1: Business-outcome metrics for the I-9 workflow, with example release gates. The article's gates are illustrative, not observed results. Each team derives its own from the cost of being wrong in its own workflow. What matters is that a number exists, is written down, and blocks a release when it moves the wrong way.

### Metrics as fitness functions
The metrics do more than report. They gate promotion, in the way fitness functions gate architectural characteristics in evolutionary architecture. Before any model, prompt, retrieval index, policy rule or extractor is promoted, the golden test set runs against both versions. Business value sits beside these numbers: review hours saved against token and infrastructure cost, and time to resolution.

> ❌ **Anti-pattern — promoting on aggregate accuracy:** shipping because overall accuracy improved. **Why people do it:** accuracy is the headline number and is easy to compare. **Consequence:** the article's example moves accuracy from 94% to 96% while the decision-boundary flip rate rises from 0.6% to 3.8%, which is not a release-worthy change for this workflow. **Fix:** gate on the boundary metrics, not only the average.

### Escalation is a defined condition
Missing required evidence returns NEEDS_MORE_INFORMATION. Conflicting evidence, unresolved policy applicability and verification failure route to HUMAN_REVIEW. An unsupported model conclusion is blocked. The system never escalates because the model seems uncertain. It escalates because a defined condition was met. That is what makes the escalation rate a signal you can act on rather than a mood.

> ❌ **Anti-pattern — reading a falling review rate as improvement:** treating fewer human reviews as efficiency. **Why people do it:** a lower review rate looks like a productivity gain on a dashboard. **Consequence:** the article's example shows escalation falling from 12% to 3% while false clears rise, so the system has become more autonomous and less dependable. **Fix:** read the escalation rate beside the false-clear rate, and treat human oversight as a risk control.

## 6. Observability and Lifecycle Governance
### Observability that follows the whole trajectory
Latency, availability, token usage and cost still matter, but they report on the AI infrastructure rather than the business system. Observability must follow the whole execution trajectory, and the OpenTelemetry conventions for generative AI standardise how to capture it. The Table 1 metrics also run continuously in production, segmented by document type, workflow, policy version, model version and time. Segmentation is what makes them useful: an aggregate 99% success rate can hide one document category failing 8% of the time.

> ❌ **Anti-pattern — aggregate-only monitoring:** watching one overall success rate. **Why people do it:** a single number is simple to chart and alert on. **Consequence:** a failing category disappears inside the average. **Fix:** segment every business metric by document type, workflow, policy version and model version.

### The manifest answers "why"
Metrics establish that something went wrong. The sealed decision manifest establishes why. The manifest is written once and never revised, so what it says about a case in March still says the same thing in November. The article gives the lifecycle chain as:

```text
Inputs → Extracted Facts → Retrieved Evidence → Policy Version →
Model / Prompt / Tool Versions → Verification Checks → Workflow Outcome → Reviewer Action
```
**What this does:**
- Lists the stages of one decision in the order the system passes through them.
- Each stage is a point where a version or a check can be recorded, so the decision can be traced.
- The arrows show dependency order: later stages depend on the evidence and policy chosen earlier.
- The chain is a record of what happened, not a claim about rerunning the model.

Consider a reviewer who reports that the system missed an inconsistency. Without provenance, engineering reruns the case against today's model, prompt, index and policies. The issue may not recur, and nothing is established. With the manifest, the original transaction can be reconstructed:

```text
Model v12 + Prompt v8 + Extractor v5 + Policy Rules v17 + Retrieval Index v31
  → HUMAN_REVIEW at 10:42:16 UTC
    Using these evidence passages and these validation checks
```
**What this does:**
- Names every version that shaped the decision: model, prompt, extractor, policy rules and retrieval index.
- Gives the outcome (HUMAN_REVIEW) and its timestamp in UTC, so it can be placed in time.
- The indented last line records the evidence and checks used, so the reviewer can see the basis.
- The block shows the decision can be reconstructed at the system level, even though the execution cannot be repeated.

> ❌ **Anti-pattern — debugging by rerunning against today's versions:** explaining an old decision with the current model, prompt and policies. **Why people do it:** rerunning is the default debugging move. **Consequence:** the rerun reflects today's system, so the original decision is never established. **Fix:** read the sealed manifest for the original versions and evidence first.

### Signals that change the system
Observability earns its cost only when the signals change the system. The article gives four examples. A spike in overrides for one document type adds those cases to the golden test set. A policy-version mismatch above a threshold disables automated recommendations. A rise in boundary flips after an upgrade triggers rollback or tighter verification. A category that repeatedly needs human intervention is either tooled better, encoded deterministically, or removed from the agent's scope.

The article's summary of the shift is: "We are no longer monitoring whether the model is working. We are measuring whether the system stays inside the boundaries we declared for it."

## Dependability Is Now a System Property
### The model interprets, the system verifies
Probabilistic models do not make traditional engineering principles obsolete. They change where dependability has to be created. The surrounding system must supply the guarantee, through explicit control boundaries, authoritative grounding, bounded execution, verification, evaluation, human oversight and traceable evidence. The article's short version is: "The model interprets. The system verifies. The human retains authority where the risk requires it."

### Form I-9 is the example, not the boundary
The same pattern applies wherever a probabilistic component sits inside a workflow whose evidence, rules and underlying technology change on independent schedules. The article names insurance, healthcare, financial services and public-sector decision support. The domain changes the rules, but not what dependability requires. The article ties this back to Article 15: bind each decision to a versioned, time-aware context, qualify every change against an approved baseline, fail safely when evidence is thin, and keep a record that outlives the model that produced it.

### The questions to ask
The article reframes the questions teams should ask. Not "will the model always give the same answer?" but "can the system tolerate variation without losing control of the outcome?" And when something goes wrong: "can we prove what happened, why it happened, and whether it stayed within the behavior we agreed to accept?"

## References
The article lists ten references, all by title with no URLs. They are covered in the reading plan at the end of this note.

## 🔑 Mental models
### Probabilistic component inside a deterministic control structure
**The model:** the model is one decision component, and the surrounding code owns state, routing, limits and escalation.
**How to apply it:** before adding model capability, ask which decisions code must own, and write those rules down as versioned, testable boundaries.

### Repeatability ≠ Correctness ≠ Confidence
**The model:** three separate properties. Repeatability is agreement across runs, correctness is agreement with truth, and confidence is how sure the system is.
**How to apply it:** report all three for any probabilistic step, and never let a high value on one stand in for the others.

### Point guarantee versus distributional guarantee
**The model:** deterministic code promises one result per input. A probabilistic component can only promise an acceptable result at least a stated share of the time, within stated variation.
**How to apply it:** write the distributional guarantee down with the business owner, including the share, the variation and the escalation conditions.

### The model interprets, the system verifies
**The model:** the model reads and proposes, and deterministic code with independent authorisation decides whether anything changes.
**How to apply it:** for every model output, identify the validation step that could reject it, and make sure no state change skips that step.

## 🔑 Key takeaways
- Dependability comes from constraining the model inside a governed workflow with explicit, testable boundaries, not from making it deterministic.
- Each decision needs a versioned context covering the snapshot, date, model, prompt, rules, retrieval corpus and verification policy.
- A sealed decision manifest, written once and content-addressed, lets an original outcome be reconstructed even when a rerun differs.
- Release gates should use decision-boundary flip rates and business-outcome metrics, because a better overall accuracy can still be worse for the workflow.
- Escalation should follow defined conditions, not model uncertainty, and a lower human-review rate is only good if the false-clear rate holds.
- Golden test sets should be weighted toward the decision boundary and replayed several times, so flip rates show whether a case is stable.

## 🏛️ For Kenji
*This is your interpretation, not the author's.* The sealed manifest and gating ideas map onto the governance work you already know from watsonx.governance: they are governance artifacts as much as engineering ones, and they matter for the architecture decisions you own. The question it raises is who signs the acceptable flip rate for a decision class you are responsible for, and whether your architecture records enough versioned context to answer a challenge a year later.

## 📚 Reading plan
### From the article
- None with a link. The article's body cites no URLs, and its references list titles only. The only URL in the source is the article's own page.

### To go further
- EU AI Act, Article 15 (Accuracy, Robustness and Cybersecurity): the regulatory text behind the "consistently" requirement.
- "Variation in LLM Recommendations in Challenging Inpatient Management Scenarios", Journal of General Internal Medicine, 2025: the measured instability study the article cites.
- FDA, "Artificial Intelligence-Enabled Device Software Functions", draft guidance, 2025: asks manufacturers to characterise repeatability and reproducibility.
- "A Statistical Framework for Evaluating Repeatability and Reproducibility of LLMs": the method behind replayed-run measurement, cited by title only.
- USCIS, M-274 Handbook for Employers: the authoritative source for Form I-9 document rules in the example.
- OpenTelemetry, Semantic Conventions for Generative AI: how to capture the execution trajectory.
- Ford, Parsons, Kua and Sadalage, Building Evolutionary Architectures, 2nd ed. (O'Reilly, 2022): the fitness-function idea used to gate promotion.
- Microsoft, AI Agent Orchestration Patterns; Google Cloud, Choose a Design Pattern for an Agentic AI System; Anthropic, Building Effective Agents: the three guidance sources behind the six control areas.

## Concepts
- [Human-in-the-loop](/concepts/ai-ml/human-in-the-loop.md)
- [Abstention](/concepts/ai-ml/abstention.md)
- [AI agent](/concepts/ai-ml/ai-agent.md)
- [Retrieval-augmented generation](/concepts/ai-ml/rag.md)
- [Model evaluation and metrics](/concepts/ai-ml/model-evaluation.md)
- [MLOps and LLMOps](/concepts/ai-ml/mlops-llmops.md)
- [Context engineering](/concepts/ai-ml/context-engineering.md)
- [Idempotency](/concepts/backend-systems/idempotency.md)
- [Circuit breaker](/concepts/backend-systems/circuit-breaker.md)
- [Durable Execution](/concepts/backend-systems/durable-execution.md)
- [Silent failure](/concepts/backend-systems/silent-failure.md)
- [Indirect prompt injection](/concepts/security/indirect-prompt-injection.md)
- [Observability (logs, metrics, traces)](/concepts/cloud-infra/observability.md)
- [Software testing](/concepts/software-engineering/software-testing.md)
- [Distributional guarantee](/concepts/ai-ml/distributional-guarantee.md)
