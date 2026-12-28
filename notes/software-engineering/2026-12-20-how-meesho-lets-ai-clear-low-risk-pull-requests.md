---
type: Article Summary
title: How Meesho lets AI clear low-risk pull requests
description: AI code review earns trust by verifying its own findings against code and by routing higher-risk changes to humans.
resource: https://openai.com/business/customer-stories/meesho-code-review-codex
tags:
- software-engineering
- delivery
- ai-agent
- multi-agent-orchestration
- adversarial-review
- human-in-the-loop
- large-language-model
- version-control-code-review
- blast-radius
- software-testing
- verification-tax
- tautological-test
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-20T06:47:00-03:00'
sources:
- resource: https://openai.com/business/customer-stories/meesho-code-review-codex
  title: How Meesho lets AI clear low-risk pull requests
  author: OpenAI
status: stable
source_url: https://openai.com/business/customer-stories/meesho-code-review-codex
source: OpenAI News
source_type: blog
published: '2026-12-15'
domain: software-engineering
subdomain: delivery
concepts:
- ai-agent
- multi-agent-orchestration
- adversarial-review
- human-in-the-loop
- large-language-model
- version-control-code-review
- blast-radius
- software-testing
- verification-tax
- tautological-test
- architecture-governance
selected_by: theme
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/43cbaf74172d81cba156ee828f38f2d4
---

## 🎯 Core thesis
An AI code reviewer earns trust only by verifying its own findings against the code, and by routing higher-risk changes to humans, so that auto-approval applies only to low-risk changes with every comment resolved.

## 🧭 Why the author wrote it
As AI writes more code, a change can look safe in one service and still break the services that depend on it. Meesho built mReview to catch these problems while developers are still working on a change, and the article argues that the right test of such a tool is whether engineers act on its comments.

## Introduction (the article's unheaded opening)
### Developer trust as a measured outcome
Meesho is an Indian e-commerce marketplace whose customers often live outside major cities and are buying online for the first time. Meesho tracks two shares for mReview: the share of bugs that mReview catches on its own, and the share of its comments that developers resolve. For principal engineer Vibin Reddy, the second measure is the clearest sign of trust, in his words: "We know the developers are trusting the tool only if they're resolving the comments." The idea is that a comment is only useful if someone acts on it, so resolution is a better signal than volume.

### Cross-service impact
The article's starting point is that a change can be locally correct and still break a dependent service. Reviewing only the diff misses this, because the risk lives in callers and downstream services. This is the problem that the blast radius of a change describes: the set of consumers affected when an interface changes. mReview is designed around this risk.

### GPT-6.1 Sol and the Codex SDK
mReview is built with GPT-6.1 Sol, the model, and the Codex SDK, the tooling used to drive it. The article's reason for choosing the model is that Meesho can have it reason through problems that span large amounts of code.

> 🔎 Added context: An SDK is a library that lets your own program call a product's capabilities from code, rather than through a user interface. The article does not say which SDK calls mReview makes or how they are wired together.

## Checking the evidence before flagging a bug
The bugs that are hardest to catch in review often sit outside the lines an engineer changed. For this reason, mReview's agents read the code around a change, not just the change itself. Three kinds of agents work in parallel: one looks for errors in how the code works, one for security issues, and one for changes that could slow down an application.

### Multi-agent review with specialist agents
Each specialist is a language-model agent with a narrow job, and the agents run side by side rather than as one general reviewer. The article says the detection agents flag possible issues even when they are unsure, because at this stage a missed bug costs more than a false alarm. The design accepts noise at the detection stage and removes it later.

### Verifier agent that requires code evidence
A separate agent checks each finding. It traces the change through the code that calls it and through the services it interacts with. If it cannot point to code that supports the finding, mReview leaves the finding out of the pull request comments. This is an adversarial check: a second agent's task is to find the flaw in the first agent's claim, not to repeat it.

### Deduplication and severity filtering
Another agent combines duplicate findings and selects the most important issues to post. Only blockers and warnings reach the pull request. The article does not define these two levels in detail, so the reader should not assume their exact meaning beyond the fact that they are the only ones posted.

> 🔎 Added context: "Blocker" and "warning" are review severity labels. The article does not describe how the system assigns them, so treat the labels as the article's terms.

> ❌ **Anti-pattern — posting unverified findings:** sending every detector output straight to the pull request. **Why people do it:** detectors that flag uncertain issues look thorough, and each extra comment seems like extra coverage. **Consequence:** reviewers receive many comments that point at no real code, and they stop trusting the tool, which the resolved-comment measure would show. **Fix:** put a verification stage between detection and posting, and drop any finding that cannot cite supporting code.

Vibin's point about cost explains why this design is practical. He says GPT-6.1 Sol lets Meesho "throw very hard problems and also lots of data at it, which previously used to be very costly and just wouldn't scale." Running several agents and a verifier is only affordable if the model can reason over large amounts of code at reasonable cost.

## Catching a blind spot in an automated test
In one example, a pull request added product prices to an analytics report, along with a test meant to check that each price stayed matched with the right item on the page. The test, however, gave every item the same price.

mReview flagged the problem in a comment that it marked as a blocker. Swapping two items would not change the result, so the test would pass even if the order was wrong, and it never checked which item each price belonged to. The engineer gave each item its own price, added the missing check, and pushed the fix within a few seconds, before the change was merged.

### A test that cannot fail
A test that cannot fail gives false confidence. Its assertion holds whether the code is right or wrong, so the test runs green while the bug it is meant to catch remains. The article's point is that this kind of test is easy to miss in review, because nothing visibly breaks. The example shows the mechanism clearly: when all items share one price, a test that checks "price matches item" reduces to a check that does not distinguish items at all.

> ❌ **Anti-pattern — test data that cannot distinguish outcomes:** using identical values for every input, so the assertion passes for any correct-looking output. **Why people do it:** uniform fixture data is quick to write and makes the setup look simple. **Consequence:** the test passes when the logic is wrong, such as a swapped order, and it gives no signal. **Fix:** give each case distinct data, and check that a deliberately wrong implementation makes the test fail.

The article notes that catching such tests matters more as coding agents write more of the tests themselves. This connects to the verification tax, the growing share of engineering time spent checking AI-generated code. Tests written by agents need the same scrutiny as the code they cover.

## Reserving human review for higher-risk changes
mReview also rates the risk of each pull request. When it is uncertain, it assigns a higher risk level, so that an engineer can take a closer look. The article describes an approval gate: mReview approves a pull request automatically only when it is rated low risk and every comment on it has been resolved.

The purpose is to direct scarce reviewer attention. Low-risk changes move faster, and reviewers focus their time on changes that could affect other services. Note that both conditions must hold: low risk alone is not enough, and resolved comments alone are not enough.

## 🧠 Mental models
### Verify before you post
**The model:** a detector's output is a hypothesis, not a finding, until a second process traces it to code that supports it. Findings without evidence are dropped.
**How to apply:** in any automated reviewer or scanner, add a stage that must cite the code path behind each finding, and count findings that fail this stage as a quality signal.

### Measure acceptance, not output
**The model:** the useful measure of a review tool is whether its comments are acted on, such as resolved, not how many comments it writes.
**How to apply:** track the share of comments resolved and the share of bugs found before merge, and treat a rising comment count with a flat resolution rate as a warning.

### Gate autonomy on risk and resolution
**The model:** an automated system may approve a change only when its risk is low and all of its findings are closed. Uncertainty about risk counts as high risk.
**How to apply:** default ambiguous changes to human review, and require both conditions before any automatic approval.

## 🔑 Key takeaways
- Meesho measures mReview by the share of its comments that developers resolve, because resolution shows that engineers trust the tool.
- mReview's agents read the code around a change, since the hardest bugs sit outside the changed lines.
- Detection agents flag possible issues even when unsure, and a separate agent drops any finding it cannot tie to supporting code.
- Only blockers and warnings reach the pull request, after duplicates are merged and the most important issues are selected.
- A test that gives every item the same price cannot detect swapped items, and mReview flagged it as a blocker before merge.
- mReview raises the risk level when uncertain, and it auto-approves only low-risk pull requests with every comment resolved.

## 🏛️ For Kenji
This is your interpretation, not the author's. The pattern applies directly to [architecture governance](/concepts/architecture/architecture-governance.md): a review control that checks cross-service blast radius and routes uncertain changes to people is a governance mechanism, not only a tooling choice. Your work on AI governance could define the evidence standard that an automated finding must meet before it counts. The question it raises for you is what evidence threshold and what risk rating your own organisation would accept before letting an agent approve a change without a human.

## 📚 Reading plan
### From the article
- [Meesho](https://www.meesho.com/) — the company and its customer context, to understand the scale of the systems involved.
- [GPT-6.1 Sol](https://openai.com/index/introducing-gpt-6-1-sol/) — the model mReview reasons with across large codebases.
- [Codex SDK](https://developers.openai.com/codex/sdk/) — the SDK used to build the review agents.
### To go further
- Adversarial review — the pattern of a second agent trying to disprove a finding before it is accepted.
- Blast radius of interface changes — how to measure which consumers a change can affect.
- Verification tax — how much engineering time goes to checking AI-written code and tests.

## 🔗 Concepts
- [AI agent](/concepts/ai-ml/ai-agent.md)
- [Multi-agent orchestration](/concepts/ai-ml/multi-agent-orchestration.md)
- [Adversarial review](/concepts/ai-ml/adversarial-review.md)
- [Human-in-the-loop](/concepts/ai-ml/human-in-the-loop.md)
- [Large language model and foundation model](/concepts/ai-ml/large-language-model.md)
- [Version control and code review](/concepts/software-engineering/version-control-code-review.md)
- [Blast radius](/concepts/software-engineering/blast-radius.md)
- [Software testing](/concepts/software-engineering/software-testing.md)
- [Verification tax](/concepts/software-engineering/verification-tax.md)
- [Tautological test](/concepts/software-engineering/tautological-test.md)
- [Architecture governance](/concepts/architecture/architecture-governance.md)
