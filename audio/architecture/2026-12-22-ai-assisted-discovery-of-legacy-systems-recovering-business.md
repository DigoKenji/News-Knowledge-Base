---
type: Narration
title: 'AI-Assisted Discovery of Legacy Systems: Recovering Business Context and System Structure in Apache OFBiz'
description: 'Audio episode (about 7 minutes) on the note "AI-Assisted Discovery of Legacy Systems: Recovering Business Context and System Structure in Apache OFBiz".'
narrates: /notes/architecture/2026-12-22-ai-assisted-discovery-of-legacy-systems-recovering-business.md
lang: en
order: 1
est_minutes: 7
style: dialogue
notion_url: https://app.notion.com/p/43ebaf74172d8121a8b5fb7c4fdeef72
---
A: {Upbeat, curious, leaning in} Today's piece is "AI-Assisted Discovery of Legacy Systems", from InfoQ, by Ashok Patidar, David Gagne, Joshua Hoke and Leela Kumili. Why should an architect care?

B: {Calm, confident explanation with natural pauses} Because discovery is where legacy projects stall. Specialists can spend months just working out what the system does. The authors test this on Apache OFBiz, an open-source enterprise resource planning system, or ERP. |Mm-hmm.|

A: {Interested, nodding along} What's an AI agent, in this piece?

B: {Patient, clear} Quick detour: an agent is a model that picks actions and tools step by step toward a goal, watching results and adapting, with limited supervision.

A: {Thoughtful} So can it speed up discovery without making the decisions for you?

B: {Warm, thoughtful} That's the thesis. The maps agents produce are hypotheses. People still decide module boundaries, data ownership and where to start.

A: {Checking the point, slightly amused} So the agent drafts, and the team judges. <short pause> Is that the one-liner?

B: {Quick, agreeing} Yes. |Right.| That's the whole thesis.

A: {Curious, leaning forward} Why not just point the AI at the whole codebase?

B: {Calm, cautionary} That's the anti-pattern. It produces accurate detail nobody needs. <short pause> The authors frame the business first, using the Architecture Inception Canvas: business case, context, functional overview, quality goals and constraints.

A: {Surprised, half laughing} Five questions to start?

B: {Calm} Quick detour: software architecture is a system's fundamental structure, its main parts, how they relate, and the principles behind its evolution. The canvas misses one question the authors consider essential, scope. Their retailer's scope is order-to-payment.

A: {Thoughtful} Why is scope so vital there?

B: {Calm, explaining} Because every order-handling change takes weeks. Orders, inventory and payments are built and released together. |Mm-hmm.| So the scope is one workflow.

A: {Curious, leaning in} How did the agent map it?

B: {Calm, confident} It didn't act as the scanner. The team had it write one, so engineers can rerun it and check its counts against the source. That keeps the results repeatable and reviewable.

A: {Curious} And module boundaries?

B: {Calm, confident} Information hiding helps. Each module should enclose decisions likely to change together. <short pause> A checkout experiment should stay inside ordering, not ripple into accounting.

A: {Skeptical} Component boundaries don't always match capabilities, though, right?

B: {Calm} Right. The product component alone has twenty-one service definition files, hinting at at least six candidate capabilities. |Hmm.| Two capabilities can talk constantly and still have different owners. That's for domain experts, using Event Storming, a workshop that maps business events together.

A: {Puzzled, leaning in} Where do the hidden dependencies come from?

B: {Calm, explaining} Often from event-condition-action rules, or ECA. <short pause> Quick detour: an ECA rule is configuration saying which service runs when another is invoked and a condition holds. The caller never calls it directly.

A: {Thoughtful} Like an order cancellation releasing its payments?

B: {Calm} Yes. Across the source, 100 of 363 rule actions trigger a service in another component. But those are declared configuration counts, not observed runtime calls.

A: {Skeptical, interested} So what do you do with that cancellation rule?

B: {Calm} Three options. Keep it, since in-process rules are cheap while everything deploys together. Make it explicit, with an event, a record that something happened, that payments subscribes to. Or move it into payments, if it's a payments policy.

A: {Curious} How do you choose?

B: {Patient, explaining} Coupling is how much a module depends on others, so aim low. Khononov's volatility test helps. <short pause> If the code rarely changes, coupling can stay. If the business is about to change, make it explicit first.

A: {Interested} And the data side?

B: {Calm, confident} The order header is referenced in nine components. That's an integration database: several applications read and write one database directly. Three entities have more than one creator.

A: {Surprised} Several writers?

B: {Calm, cautionary} Anti-pattern, yes. Quick detour: data governance means authority over how data is managed, its ownership and accountability. The article's framing points to one owner per entity, with others requesting changes through a contract, though it never says "named owner."

A: {Reflective} How would a team trust the replacement?

B: {Calm, explaining} Plan validation early and find corner cases. <short pause> Say a customer orders more than is in stock. Reject it, backorder it, or ship part now?

A: {Half laughing} Five ways to answer that. <chuckles> I'd guess none is enough alone.

B: {Calm} Right, and the article picks none. Code reading is slow and needs scarce specialists. Agents are faster, but an analyst must verify them.

A: {Thoughtful} And black-box testing?

B: {Calm, explaining} It's close to differential testing: run old and new code on the same recorded inputs, then compare outputs. |Mm-hmm.|

A: {Upbeat} Where do you start, out of all those hotspots?

B: {Calm} Look at version control: which files change most, and which change together? Agents can map those hotspots. Choosing among them is human work, because the agent can't judge business value or risk appetite.

A: {Skeptical} So the most tangled hotspot is the obvious first target?

B: {Cautionary} That's the anti-pattern. Weigh candidates by value of change and extraction risk, and start with a lower-risk capability.

A: {Upbeat} Like fulfillment decisioning?

B: {Confident} Yes. It decides which facility fulfills an order, and ship-from-store changes it directly. Quick detour: a strangler fig migration routes features, one at a time, to a new implementation around the legacy system, until the old one can be switched off.

A: {Thoughtful} How do they run it safely?

B: {Calm} Side by side. The new service gets the same inputs, while the legacy system still decides outcomes. That's close to shadow testing. <short pause> Reservations and other writes stay in the legacy system, so rollback is routing traffic back.

A: {Half laughing} Rollback is a routing change. Tidy.

B: {Calm, explaining} In practice, that's the retailer's first step. Fulfillment decisioning can become a microservice, a small, independently deployable service that owns its data and one business capability.

A: {Serious, leaning in} And the biggest risk?

B: {Calm} Redesigning during the first move. <short pause> Migration bugs get tangled with intended changes. So move as-is, and schedule the redesign as a follow-up.

A: {Warm, summarizing} <long pause> Let's wrap. AI agents speed up discovery, but their maps are hypotheses. People decide boundaries, data ownership and where to start. The legacy system stays the source of truth while the new service runs beside it.

B: {Calm, quietly} That's the piece in one breath.

A: {Inviting, curious} Two questions to think about. First, what decides whether a cancellation rule stays, becomes an event, or moves? Second, why is a read-mostly capability a safer first extraction?
