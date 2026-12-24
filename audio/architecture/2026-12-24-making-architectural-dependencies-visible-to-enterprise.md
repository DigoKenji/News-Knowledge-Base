---
type: Narration
title: Making Architectural Dependencies Visible to Enterprise Product Leaders
description: Audio episode (about 8 minutes) on the note "Making Architectural Dependencies Visible to Enterprise Product Leaders".
narrates: /notes/architecture/2026-12-24-making-architectural-dependencies-visible-to-enterprise.md
lang: en
order: 1
est_minutes: 8
style: dialogue
notion_url: https://app.notion.com/p/440baf74172d81cdb61acff6c0323248
---
A: {Upbeat, curious, leaning in} Today's piece tackles a problem most architects have felt but few name clearly. <short pause> It's from Architecture and Governance Magazine, by Mano Prabha Subbarayan, a product specialist working on payments modernization.

B: {Calm, confident} Here's why you should care. A roadmap can show a feature as ready when it's ready for one customer and blocked for another. <short pause> Commit delivery dates from that one line, and you're committing blind.

A: {Surprised, half laughing} Same product, same release, different answers? |Mm-hmm.| That's a very real problem.

A: {Curious, settling in} So what's the big idea?

B: {Calm, confident explanation with natural pauses} The thesis: a shared product's readiness and each customer's implementation readiness are two different conclusions. <short pause> Delivery commitments should be bound to the second, not just the first.

A: {Clear, checking} So the product can be ready while a particular customer isn't. Got it.

B: {Relaxed, explaining} One product serves many institutions, sharing core capabilities but adding customer-specific configuration. So readiness varies from bank to bank.

A: {Curious, leaning in} Give me a concrete case.

B: {Calm, explaining} The example is a change to the structure of payment messages. The product can produce the new format, but each bank's upstream systems must supply the right data, downstream systems must read it correctly, and connectivity, screening and reconciliation may need checking. |Right.| <short pause> Each is a separate dependency, and each can differ per customer.

A: {Quick, curious} Quick detour: what's ISO 20022?

B: {Calm, explaining} It's the messaging standard this example sits on, the agreed format for payment messages themselves.

B: {Calm, confident} The article also ties the problem to the Basel Committee's operational resilience principles, which stress mapping the dependencies behind critical banking operations. <short pause> The question is turning that map into decisions about what can be delivered to whom, and when.

A: {Skeptical, leaning in} What goes wrong when teams skip this?

B: {Calm, confident} The classic mistake is one readiness status for the whole feature. |Hmm.| It's easy to report, but it can hide very different delivery conditions across customers.

A: {Wry} So that's an anti-pattern, a common habit that looks sensible but causes trouble?

B: {Calm, explaining} Exactly. The fix is to separate common dependencies from customer-specific ones before stating readiness.

A: {Curious} The article mentions TOGAF and ArchiMate too. Quick detour?

B: {Calm, explaining} TOGAF is The Open Group's enterprise architecture framework, and ArchiMate is its modeling language. The article names them as established approaches for migration planning, but doesn't say how to use them here.

A: {Surprised, half laughing} So the knowledge exists. The problem is getting it into the product conversation.

B: {Calm, confident} That's the translation gap. Say the backlog shows integration testing is pending. Without knowing which institutions depend on that integration, a product leader can't tell whether to revise one commitment or the whole rollout. The author proposes building on existing tools, not replacing them.

A: {Upbeat, practical} So what are the steps?

B: {Calm, explaining} Five, built on existing architecture practice. First, separate readiness boundaries. The shared product may have passed its tests while a customer's implementation hasn't been verified. Keep those conclusions apart, even on the same roadmap.

A: {Skeptical} Isn't a passing shared test enough to release?

B: {Calm, confident} That's the anti-pattern of releasing on shared test results. <short pause> The shared test is the most visible evidence, but a required control or local interface may never have been verified, and it goes live unchecked.

A: {Curious} Step two?

B: {Calm, explaining} Trace customer-specific differences. Look beyond software versions to local interfaces, data flows, external services and operational controls. Focus on differences that could change the decision. A complete inventory isn't always needed.

A: {Thoughtful} And reusing evidence?

B: {Calm, explaining} A successful test can inform another implementation if its scope and assumptions still apply. Identical version numbers don't prove end-to-end readiness, though. Interfaces, data flows or controls can still be untested.

A: {Quick, curious} Step four?

B: {Calm, explaining} Bind commitments to readiness. Record the conditions each customer's delivery depends on. Where evidence is outstanding, a date stays a planning target, not an unconditional promise.

A: {Wry} And step five?

B: {Calm, explaining} Reopen affected commitments. When a shared service changes, identify the customers in its blast radius, the set of consumers the change can reach. <short pause> Review their evidence. Everyone else doesn't need an automatic delay.

A: {Surprised, half laughing} Pausing every rollout after any change sounds safe, though.

B: {Calm, confident} That's the blanket delay anti-pattern. It avoids deciding who's affected, and customers whose readiness hasn't changed lose time for no reason.

A: {Curious} And the record that holds it together?

B: {Calm, explaining} A short dependency decision record. It captures the customer, the architectural difference, the evidence, the outstanding verification, the accountable owner and the impact on the commitment. It links to existing architecture and test artifacts instead of copying them. It's similar in spirit to an architecture decision record, or ADR.

A: {Thoughtful, slower} And the ISO 20022 example?

B: {Calm, explaining} The author's point is to look at the whole payment journey before any release decision. The article's scenario has three banks. The common capability passed tests in its agreed scope. The first bank has verified its local interfaces and required controls, so it can move toward formal approval. |Right.|

A: {Curious} And the second?

B: {Calm, explaining} It still needs to test a customer-specific interface. It can plan with that testing condition, but it can't release until the condition is met. The third has an unverified required screening control, so its release stays blocked.

A: {Surprised, half laughing} Now suppose a later shared change hits the interface used by the first two.

B: {Calm, confident} Then their evidence and commitments get reviewed. The third bank's blocker stays open, and its exposure to the change must be assessed too. A single product status would capture none of that.

A: {Thoughtful} Where does this fit day to day?

B: {Calm, explaining} In existing reviews, not a new forum. Agree the product boundary during discovery, check evidence before commitments, and review outstanding conditions before release. Update the record whenever an architectural assumption changes.

A: {Upbeat} Watch out. What are the trade-offs?

B: {Calm, explaining} Separate readiness conclusions cost more bookkeeping and a more complex roadmap. The author accepts that to avoid hidden blockers. Concentrating on decision-relevant differences risks missing one that was judged unimportant.

A: {Skeptical, leaning in} And reopening only affected commitments depends on traceability.

B: {Calm, confident} |Right.| If you can't trace a change to the customers it touches, the reopen step falls apart. The article leaves those judgement calls to architects and control owners.

A: {Warm, wrapping up} <long pause> Here's the short version. A shared product can be ready while a customer's implementation isn't, so record those conclusions separately. Tie commitments to each customer's conditions, not only shared test results. And keep the decision record current, so a change reopens only what it actually touches. <short pause> Two questions to think about. First, what four kinds of customer-specific difference does the article say to trace? Second, why doesn't an identical product version prove end-to-end readiness?
