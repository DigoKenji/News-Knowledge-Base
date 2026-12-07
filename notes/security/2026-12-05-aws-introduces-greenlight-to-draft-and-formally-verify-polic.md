---
type: Article Summary
title: AWS Introduces Greenlight to Draft and Formally Verify Policies for AI Agents
description: AWS Greenlight drafts, formally checks and enforces tool-call policies outside the agent, but its proofs are
  narrower than launch material implies.
resource: https://www.infoq.com/news/2026/12/aws-greenlight-agents/
tags:
- security
- ai-security
- ai-agent
- agent-harness
- authentication-authorization
- human-in-the-loop
- ai-security
- automated-reasoning
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-05T06:47:00-03:00'
sources:
- resource: https://www.infoq.com/news/2026/12/aws-greenlight-agents/
  title: AWS Introduces Greenlight to Draft and Formally Verify Policies for AI Agents
  author: Daniel Dominguez
status: stable
source_url: https://www.infoq.com/news/2026/12/aws-greenlight-agents/
source: InfoQ
source_type: blog
published: '2026-12-04'
domain: security
subdomain: ai-security
concepts:
- ai-agent
- agent-harness
- authentication-authorization
- human-in-the-loop
- ai-security
- automated-reasoning
- idempotency
selected_by: theme
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/42dbaf74172d813f883bfc1a28e0c3a1
---

## 🎯 Core thesis
AWS Greenlight moves an agent's tool-call rules out of the system prompt and into formally checked policies enforced outside the agent, but the proofs cover less than launch material suggests.

## 🧭 Why the author wrote it
The article starts from a developer problem: a rule such as a refund cap can live only in a prompt the model may ignore. It reports on AWS's preview of a service that drafts, checks and enforces such rules, and adds hands-on and expert reactions to what the checks really prove.

## What AWS Greenlight is
AWS has introduced AWS Greenlight, an automated reasoning service that drafts policies for an agent's tool calls, checks them formally, and enforces the ones you approve outside the agent. It ships as a power for Kiro and a plugin for Claude Code and Codex, and deploys approved policies to Amazon Bedrock AgentCore Gateway or Strands Box.

### Automated reasoning
Automated reasoning uses logic and a solver to check a system against a stated property, instead of running a sample of test cases. The solver explores the space of possibilities, so it can find a failing case that no test happened to hit. This matters when the number of possible action sequences is too large to enumerate by hand. Greenlight applies it to tool calls, which is why the article describes a solver searching every possible sequence of calls in a session.

### Enforcement points
The article names two places where approved policies run: AgentCore Gateway and a Strands Box.

> 🔎 Added context: A gateway here is a service that sits between the agent and the tools it calls, so each call can be checked on its way through. The article does not explain Strands Box beyond naming it as an enforcement point.

## Turning rules out of the system prompt
The hook for developers is that a rule such as `deny any refund over $500`, one of the two rules in AWS's refund sample agent, no longer has to live in a system prompt the model can ignore. A prompt such as `govern my agent` starts a review loop. Greenlight drafts policies from procedures, regulations and recorded traces, including unwritten rules, then looks for gaps, conflicts and risky combinations of access. Nothing is applied until a person approves a policy set. Enforcement runs on the gateway or in the box, so the agent keeps working if the Greenlight service is unavailable. A gateway can start in log-only mode; a Strands Box has no log-only mode.

> ❌ **Anti-pattern — Prompt-only rules:** a limit such as a refund cap written only as a line in the system prompt. **Why people do it:** the simplest place to state a rule is the prompt; the article does not discuss motive. **Consequence:** the rule holds only as long as the model follows it, and nothing outside the agent checks it. **Fix:** draft the rule as a policy, check it, and enforce it at the gateway or in the box.

### Human approval gate
In this design a person sits between drafting and enforcement. Greenlight can propose policies from procedures and traces, but none takes effect until a reviewer approves the whole policy set. Approval is therefore a deliberate step, not a side effect of model output. The article does not say who should approve or how review should be staffed.

### Log-only mode
A gateway can run policies in log-only mode, which records decisions without blocking calls, as the name suggests. The article gives no further detail on it. A Strands Box has no such mode, so enforcement there is immediate once the policies are live.

## How the policies are written and checked
Greenlight writes the policies in Dogwood, an open-source language that extends Cedar with temporal conditions over earlier calls in the same session. According to AWS, an LLM drafts the rules, then automated reasoning, the same family of techniques used in IAM Access Analyzer, translates the set into formal logic and a solver searches every possible sequence of calls in a session for one that breaks a rule. Before a set is turned on, Greenlight can validate policies against the tool schema, replay recorded calls, and run property checks that return Verified, Not verified, or Inconclusive.

### Dogwood
Dogwood is the policy language Greenlight writes its output in. Its main addition over the base language is temporal conditions, which let a rule depend on what the agent did earlier in the same session. The article presents it as open source.

> 🔎 Added context: Cedar is AWS's policy language for access decisions. IAM Access Analyzer is an AWS service that reasons about who can access what, which is the family of techniques the article compares to automated reasoning.

### Temporal conditions
A temporal condition ties a rule to earlier calls in one session, not to the current call alone. In the refund example, a refund depends on a prior order lookup, and that lookup has to be recent. On an AgentCore gateway, temporal policies typically look back only 24 hours within a session.

### Property checks
A property check asks whether a stated property holds across the modelled behaviour of the agent. Each check ends as Verified, Not verified or Inconclusive. Inconclusive is a third outcome, and the article notes that checks can time out and return it.

## What the proofs do not cover
Those proofs are narrower than some launch posts imply. The official limitations say the analyzer treats tool inputs as any value of their type, does not read IAM or a company directory, and assumes any well-typed tool return is possible, so a trace shows that the policies would not stop a sequence, not that it will happen. Checks can time out as Inconclusive. On an AgentCore gateway, amounts are rounded to four decimal places, and temporal policies typically look back only 24 hours within a session.

### Assumptions behind a proof
A proof is only as wide as its model. Here the model lets any value of the right type stand for a tool input, ignores IAM and directory data, and treats any well-typed return as possible. Under those assumptions, a check shows what the policies would not stop, not what the agent will do.

> ❌ **Anti-pattern — Reading a proof as a guarantee:** treating a Verified result as proof that the agent will not break the rule. **Why people do it:** a passing check sounds like a guarantee, and launch posts can frame it that way. **Consequence:** gaps outside the model, such as cases the assumptions exclude, go unnoticed. **Fix:** list the model's assumptions, then replay real recorded traces against the policy set.

## A first-impressions test run
In a first-impressions review, Fabio Douek ran AWS's refund sample in his own account. The $500 cap was verified, but a lookup first rule was not: the first draft only looked for the lookup's response, so a request just outside the 24-hour window still counted. After a fourth policy required the request itself inside the window, the checks passed. When he asked whether the set blocked a second refund of the same order, the service showed that never more than $500 did not mean never refund an order twice. Most of his time, he wrote, went into preview setup rather than into Greenlight itself.

### Lookup-first rule
A lookup-first rule requires that an order lookup happen before a refund, within a time window. The first draft checked only that a lookup response existed, so a request sent just after the 24-hour window still passed. The fix was a fourth policy requiring the request itself to fall inside the window. The case shows that the time bound has to attach to the action being checked, not only to the earlier step.

### Duplicate-action gap
Each rule can pass its own check while the set still misses a case. The $500 cap limits the amount but does not stop the same order from being refunded twice.

> 🔎 Added context: Refunding the same order twice is an [idempotency](/concepts/backend-systems/idempotency.md) concern, the property that repeating an operation has the same effect as doing it once. The article does not use that term.

## Doubts from outside AWS
André Platzer, a professor at Karlsruhe Institute of Technology, made a similar point in IEEE Spectrum saying:

> There is no formal way to go from the informal to the formal, so you're never really sure whether the informal natural English language was rendered correctly in logic.

Separately, platform engineer Aditya Aggarwal commented on X:

> AWS says Greenlight checks every tool call and enforces the policy outside the harness, on AgentCore Gateway or Strands Box. Does that mean it sees the bash command, or the API call the command turns into? An agent with a shell can reach the same action ten ways.

### Translation from natural language to logic
Platzer's point is that no formal method checks the step from an informal rule to a logic formula. A verified policy therefore proves the formula, not that the formula says what the English rule meant. Teams have to review the translation as well as the solver's result.

### Action coverage
Aggarwal's question is whether a policy sees the shell command or the API call the command turns into. One action can be reached many ways, so a rule written for one tool may miss another path to the same effect. The article raises this as an open question and does not answer it.

## Where Greenlight sits in AWS's stack
Greenlight sits on top of AgentCore Policy, which already authorizes tool calls at the gateway with Cedar and, since August, Dogwood. Amazon Bedrock Guardrails Automated Reasoning checks evaluate what a model says, not whether a tool call may proceed. Teams that write policies by hand can use the Dogwood CLI or more general engines such as Open Policy Agent. NVIDIA NeMo Guardrails takes a programmable, largely model-in-the-loop approach rather than a solver over every call sequence.

### AgentCore Policy
AgentCore Policy is the layer that decides tool-call authorization at the gateway, using Cedar and, since August, Dogwood. Greenlight adds drafting and checking on top of it. In the article's split, AgentCore Policy authorizes calls, while Greenlight produces and verifies the policies.

### Open Policy Agent
> 🔎 Added context: Open Policy Agent is a general-purpose policy engine that services query for allow or deny decisions. The article names it only as an option for teams writing policies by hand.

### Model-in-the-loop guardrails
NeMo Guardrails is described as a programmable approach in which a model is largely in the loop. The article sets it against Greenlight's solver, which searches every possible sequence of tool calls. The two address different questions: what the model says, versus whether a tool call may proceed.

## 🧠 Mental models
### Enforce outside the loop
**The model:** A rule the agent can read and ignore is advice. A rule checked and enforced by a component outside the agent's control is a gate.
**How to apply:** Keep hard limits, such as a refund cap, at the gateway or in the box, and use the prompt for guidance only.

### A proof answers the question it was given
**The model:** A Verified result holds for the modelled inputs, types and returns. It says nothing about behaviour outside that model.
**How to apply:** Before trusting a check, write down its assumptions, then test each policy against a recorded trace that tries the cases the model left out.

## 🔑 Key takeaways
- Greenlight drafts policies from procedures, regulations and recorded traces, and nothing is enforced until a person approves the set.
- Enforcement runs on AgentCore Gateway or in a Strands Box, so it does not depend on the agent's own compliance.
- Dogwood extends Cedar with temporal conditions over earlier calls in one session, so rules can refer to sequence.
- The three check outcomes are Verified, Not verified and Inconclusive, and Inconclusive can come from a timeout.
- Passing each rule does not mean the set covers every case: the refund cap did not stop a second refund of the same order.
- Translating an informal rule into logic is a step that no formal check verifies, so the translation needs review.
- Greenlight sits on top of AgentCore Policy, which already authorizes tool calls with Cedar and Dogwood.

## 🏛️ For Kenji
In architecture work this sits in agent governance: where tool-access rules live, who approves them, and where they are enforced. A useful design question is how the approved policy set stays current as procedures and traces change, and who owns the gap between a rule's English wording and its formal encoding. This is your interpretation, not the author's.

## 📚 Reading plan
### From the article
- [AWS Introduces Greenlight to Draft and Formally Verify Policies for AI Agents](https://www.infoq.com/news/2026/12/aws-greenlight-agents/) — the source news piece, for the exact wording of the quotes and the stated limitations.

### To go further
- Cedar policy language — the base language Dogwood extends; read it to see what temporal conditions add.
- IAM Access Analyzer — the AWS service whose reasoning family the article compares Greenlight to.
- Open Policy Agent — a general-purpose policy engine, the article's named alternative for hand-written policies.
- NVIDIA NeMo Guardrails — the model-in-the-loop contrast to a solver over tool calls.
- Automated reasoning and the informal-to-formal gap — the core problem Platzer raises.

## Concepts
- [AI agent](/concepts/ai-ml/ai-agent.md)
- [Agent harness](/concepts/ai-ml/agent-harness.md)
- [Authentication vs authorization](/concepts/security/authentication-authorization.md)
- [Human-in-the-loop](/concepts/ai-ml/human-in-the-loop.md)
- [AI security and adversarial machine learning](/concepts/security/ai-security.md)
- [Automated reasoning](/concepts/software-engineering/automated-reasoning.md)
- [Idempotency](/concepts/backend-systems/idempotency.md)
