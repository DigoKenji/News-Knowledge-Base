---
type: Narration
title: Building a Real-Time Ads Entity Graph
description: Audio episode (about 7 minutes) on the note "Building a Real-Time Ads Entity Graph".
narrates: /notes/data/2026-12-24-building-a-real-time-ads-entity-graph.md
lang: en
order: 2
est_minutes: 7
style: dialogue
notion_url: https://app.notion.com/p/440baf74172d81c1a43ad56ca834e8b3
---
A: {Upbeat, curious, leaning in} Today's pick is "Building a Real-Time Ads Entity Graph," from the Netflix Tech Blog, by Gerard Taylor, George Pesmazoglou, Alejandro Quesada and Nathaniel Navarro. Why should an architect care? <short pause> Because it answers a problem every big platform hits: questions that cross team boundaries.

B: {Calm, confident explanation with natural pauses} Exactly. Netflix's ads data has about 245 entity types, roughly 65 million instances, and around 100 million relationships between them. Some of the most useful questions span several of them. <short pause> Take this one: which advertisers have line items at risk of under-delivering this quarter?

A: {Skeptical, half smiling} Sounds like a simple query. Why can't the API just answer it?

B: {Calm, explanatory} |Mm-hmm.| Quick detour: federated GraphQL means each team exposes its own part of one API, and the schema only points downward. From an advertiser you can walk to accounts, campaigns and line items. Walking back up is the hard part. <short pause> You end up with many service calls, or no clean way at all.

A: {Thinking aloud} So the obvious fix is to add references in both directions?

B: {Firm, a little wary} That's the anti-pattern the author warns about. It can work across one hop, but once entities are several hops apart, coordination cost, hidden contracts and coupling pile up. |Right.|

A: {Curious, leaning in} So what did they build instead?

B: {Calm, confident explanation with natural pauses} It's a separate graph. A real-time, precomputed mirror of the Ads entities. The owning services keep their boundaries and their schemas, and the graph is derived from their data. Then a cross-entity question becomes a single traversal.

A: {Reflective} So the owners stay put, and a derived graph answers questions the schema can't. <short pause> Let's see how it's built.

B: {Upbeat, matter of fact} Sure. It's stored as a labeled property graph in Amazon Neptune. Quick detour: that's a graph where vertices and edges each carry a label and key-value properties. Each campaign is a vertex, and "belongs to" is an edge you can walk in either direction. Queries are written in Gremlin, a traversal language made of chained steps.

A: {Amused, half laughing} <chuckles> Walking edges in either direction is exactly what the schema can't do.

B: {Calm, measured} Right. But Neptune has a single writer. Readers scale out to fifteen read replicas, yet every write goes through one node, so write throughput only grows by making that node bigger. The author flags that as the thing to watch.

A: {Concerned} So the graph becomes a shared dependency.

B: {Calm} Yes. <short pause> Which brings us to freshness, because real-time is a design constraint here.

A: {Curious, pressing} How real-time? Ads decisions need current data, but nothing is instant.

B: {Careful, precise} Typically within about three seconds end to end. Changes flow in as events. Quick detour: in an event-driven design, each source change is emitted as an event, and a pipeline consumes it, enriches it and writes it to the sinks. Nothing waits for a batch window.

A: {Skeptical} Typically, not always.

B: {Firm, precise} Right. The graph is eventually consistent. Quick detour: that means once writes stop, every copy converges, but reads in the meantime can see older data. Under normal load the lag stays small. During a backfill a backlog builds. For one entity, the median delay was about three seconds, and the 99th percentile was ten. Those are the numbers a team should quote. |Yeah.|

A: {Thoughtful} Okay, so how do the pipelines avoid tangling with each other?

B: {Calm, explaining} One pipeline per entity type, each writing only what it owns. Quick detour: a stub vertex holds nothing but an entity's key, so an edge can point at an entity whose owner hasn't loaded yet. Writing a stub never overwrites an existing vertex, so arrival order doesn't matter.

A: {Surprised} So the account pipeline can run before the campaign pipeline?

B: {Calm} |Mm-hmm.| In their example, the account arrives first and its campaigns show up as stubs. Later, the campaign pipeline fills them in. The two never coordinate.

A: {Upbeat, practical} Where would this show up in a system I design?

B: {Calm, confident} Anywhere several teams own data and you need cross-domain reads without asking them to change their APIs. The pattern is a derived, traversal-optimized mirror, fed by per-entity pipelines. Because it mirrors its sources, a corrupt or lost graph is a rebuild problem, not a data-loss problem. Deterministic IDs make replays safe, so rebuilding from events is possible.

A: {Serious, leaning in} What should we watch out for?

B: {Direct, measured} Three things. First, don't make the graph the source of truth. The owners stay authoritative. Second, don't add cross-references to the federated schema. Third, don't use one monolithic ingestion job, because one bad change can corrupt everything else. <short pause>

A: {Wry} |Oh.| So one pipeline per owner, every time.

B: {Calm} Pretty much. Since the graph mirrors its sources, it needs the same authorization rigor they have. |Right.| Capacity matters too. Concurrency divided by busy time, and busy time includes waiting on the sink. One slow sink can cap throughput even when the API is fast.

A: {Impressed, curious} Any numbers on that?

B: {Calm, precise} In their example, peak load was 22.8 events per second. That sits just under the 24.5 maximum and above the 19.6 safe level, which is 80 percent of capacity.

A: {Warm, slower} <long pause> Here's the recap. Netflix kept each owner's schema intact and built a separate, real-time graph of its Ads entities. Cross-entity questions take one traversal instead of many calls. It's eventually consistent, typically about three seconds behind, and it's a mirror, not a system of record. The costs are a shared dependency and Neptune's single writer.

A: {Thoughtful, unhurried} Two questions to think about. First, why did the team avoid cross-references in the federated schema, even though the schema allows them? Second, at what size does a shared graph stop being a read model and become a shared dependency, and who governs its schema?
