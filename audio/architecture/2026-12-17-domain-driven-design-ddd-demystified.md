---
type: Narration
title: Domain-Driven Design (DDD) Demystified
description: Audio episode (about 7 minutes) on the note "Domain-Driven Design (DDD) Demystified".
narrates: /notes/architecture/2026-12-17-domain-driven-design-ddd-demystified.md
lang: en
order: 1
est_minutes: 7
style: dialogue
---
A: {Upbeat, curious, leaning in} Today's topic is domain-driven design, or DDD, from ByteByteGo. <short pause> Sounds like buzzword territory, right?

B: {Calm, confident explanation with natural pauses} It can be. But the article makes a blunt claim. Most software doesn't break on syntax or clever algorithms. It breaks when the model drifts away from the business.

A: {Half skeptical, half intrigued} So it's a modeling problem, not a tooling problem.

B: {Warm, steady} That's the author's exact line. And it's why an architect should care. Every large system eventually argues with itself about what its words mean. <chuckles> Usually in a meeting nobody enjoys.

A: {Leaning in} Okay. <short pause> Give me the big idea.

B: {Calm, confident} Keep the business domain at the centre of design, make the code speak the business's language, and draw explicit boundaries around where each meaning applies. DDD is a way of thinking, not a framework. Nothing to install.

A: {Checking, quick} So in one line?

B: {Brisk, friendly} Model the meaning, not the database.

A: {Satisfied} Got it. <short pause> Let's walk through the ideas, starting with bounded contexts.

B: {Calm, explanatory} Big systems become what the article calls a semantic battleground. One team's "Customer" is a paying subscriber. Another team's "Customer" is anyone with a profile, even someone who never paid. |Mm-hmm.| Both are right in their own setting.

A: {Amused} So the word is doing double duty.

B: {Calm} Exactly. <short pause> Quick detour: a bounded context is a boundary inside which one domain model and its language apply consistently. Outside it, the same term can mean something else. It's a boundary of meaning, not just a module or a service.

A: {Skeptical} Why not use one model everywhere?

B: {Calm, explanatory} Because that's the most common mistake. Teams assume one unified model will scale across the whole system. It won't. As the business splits into subdomains, one model stretched over all of them produces tangled abstractions and endless edge cases. So treat each subdomain as its own bounded context. In payments, an invoice might be immutable and tied to tax rules. In customer support, the same invoice might be editable and cancellable.

A: {Curious} How do the contexts talk to each other?

B: {Explaining} Through a context map, which shows how contexts integrate, who depends on whom, and which pattern governs each link. The article names three. The first is a shared kernel, where two contexts share a subset of the model. The second is customer/supplier, where one context depends heavily on another's model. The third is an anti-corruption layer, where one context translates another's data, so outside assumptions can't contaminate its logic.

A: {Half laughing} Three flavors of neighbor drama.

B: {Calm} Pretty much. <short pause> Next idea: ubiquitous language.

A: {Thoughtful} Sounds fancy.

B: {Calm, explanatory} It's just a shared vocabulary across the whole team: developers, domain experts, testers and analysts. The business says clients, the codebase says users, and the database says accounts. Everyone nods along until a bug slips through.

A: {Pressing} So the fix is better variable names?

B: {Explaining} More than names. The language lives in the model. Class names match business concepts, like Booking or Invoice. Methods reflect domain actions, like cancel or reschedule. Events describe business facts, like OrderPlaced. The article's line is that this language is the model, and it evolves alongside the domain.

A: {Upbeat, leaning in} Third idea, aggregates. <short pause> That word again.

B: {Calm} Not the reporting kind. An aggregate is a consistency boundary: a cluster of related objects, changed as one unit, with a single root that guards every change. Outside code can refer to it only by the root's identifier.

A: {Curious} Why bother? Why not just link everything to everything?

B: {Explaining} Because then changing one thing breaks ten others, and loading one entity hydrates half the database. Aggregates protect invariants, rules like "a booking can't be confirmed without payment," inside one transaction. |Right.| In the e-commerce example, an order aggregate holds line items and shipping details. You add an item through the order's own method, never by touching line items directly.

A: {Thoughtful} And the catch?

B: {Cautionary} Oversized aggregates. Too much inside one transaction causes lock contention, which means transactions queue behind each other for the same locked data. You also get slow loads and tight coupling between unrelated ideas. So size aggregates by consistency needs. If two entities don't have to change in the same transaction, separate them, and connect them with domain events, which we'll get to.

A: {Curious} Next, entities and value objects. Sounds like jargon again.

B: {Calm} Simpler than it sounds. An entity has identity over time. A user can change their email and still be the same user. A value object has no identity. It's defined by its attributes. Two money objects with the same amount and currency are effectively the same.

A: {Quick} So an address is a value?

B: {Explaining} Usually. The article's rule is "Entities have identity. Value Objects have meaning." Value objects are immutable, which prevents accidental changes and makes debugging easier. The pitfalls are giving everything an ID just in case, and passing a mutable address around several aggregates. |Yeah.| The article says that almost guarantees future data integrity problems.

A: {Leaning in} Domain events next. <short pause> Are those just logs?

B: {Firm} No. A line saying "email queued" is not a domain event. A domain event records a business occurrence that already happened, named in the past tense, like PaymentReceived or OrderPlaced. Instead of one service calling another, the system emits the event, and any service that cares subscribes and reacts with its own rules.

A: {Wary} Sounds great. What's the cost?

B: {Calm} Three things. Order and timing aren't guaranteed in distributed systems. Failures in a consumer must not break the producer, so resilience matters. And once events are in the wild, changing their shape is risky.

A: {Quick} Last core idea: repositories.

B: {Calm, explanatory} A repository gives a collection-like interface to aggregate roots, hiding how they're loaded, saved and queried. The domain says "I need this order to apply a discount," and the repository delivers that order without exposing the database. |Hmm.| The article warns against a generic repository, one class for every entity, because it erases domain meaning.

A: {Upbeat} Okay, where does this show up in a system I design?

B: {Explaining} Mostly in the boundaries. The CRM context says a customer is a potential lead. Billing says it's someone who has signed a contract. Same word, two models, and explicit integration points between them. It also shapes how you split services. The article's order is DDD first, microservices second, because teams that split first end up with tiny services and meaningless models. For a startup, a modular monolith, several bounded contexts in one deployable unit, gives clean separation without the cost of a distributed system.

A: {Thoughtful} So contexts first, deployment later.

B: {Calm} Right. Deployment is a separate decision.

A: {Serious} Give me the traps.

B: {Calm} Three stand out. First, DDD applied everywhere. On simple CRUD features, aggregates and events make the model heavier, not clearer. The article says teams end up designing abstractions instead of shipping features.

A: {Half laughing} Been there.

B: {Calm} Second, treating every bounded context as a repo or a microservice by default. The boundary is about meaning, not code layout. Third, firing events from everywhere without modeling. The article says that leads to chaos, not clarity.

A: {Warm, summarizing} Quick recap. DDD keeps software aligned with business meaning, not with schemas or frameworks. Bounded contexts draw the lines of meaning, aggregates guard consistency, and events and repositories keep the model clean. Use it where the domain is deep, ambiguous and changing, and skip it for simple CRUD.

<long pause>

A: {Slower, reflective} Two questions to think about. <short pause> Which word in your own systems means different things to different teams? And which aggregate in your design holds more than it needs to?
