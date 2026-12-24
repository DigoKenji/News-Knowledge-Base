---
type: Article Summary
title: Building a Real-Time Ads Entity Graph
description: Netflix's Ads Entity Graph mirrors federated entities into Neptune, enabling cross-entity traversals GraphQL
  cannot express.
resource: https://netflixtechblog.com/building-a-real-time-ads-entity-graph-68e747e53371
tags:
- data
- change-data-capture
- event-driven-architecture
- idempotency
- knowledge-graph
- ontology
- rdf-triple
- consistency-models
- batch-stream-processing
- data-model
- data-warehouse-lake-lakehouse
- latency-throughput
- scalability
- coupling-cohesion
- value-object
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-24T06:47:00-03:00'
sources:
- resource: https://netflixtechblog.com/building-a-real-time-ads-entity-graph-68e747e53371
  title: Building a Real-Time Ads Entity Graph
  author: Gerard Taylor, George Pesmazoglou, Alejandro Quesada and Nathaniel Navarro
status: stable
source_url: https://netflixtechblog.com/building-a-real-time-ads-entity-graph-68e747e53371
source: Netflix Tech Blog
source_type: medium
published: '2026-12-21'
domain: data
concepts:
- change-data-capture
- event-driven-architecture
- idempotency
- knowledge-graph
- ontology
- rdf-triple
- consistency-models
- batch-stream-processing
- data-model
- data-warehouse-lake-lakehouse
- latency-throughput
- scalability
- coupling-cohesion
- value-object
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/440baf74172d81c1a43ad56ca834e8b3
---

## 🎯 Core thesis
Netflix built a real-time, precomputed graph mirror of its Ads entities, fed by one independent pipeline per entity type, so cross-entity questions that the federated GraphQL schema cannot express become a single traversal.

## 🧭 Why the author wrote it
Ads questions such as "which line items are behind pace this quarter" span accounts, campaigns and line items owned by different teams, and the GraphQL schema only points downward, so answering them means many service calls or cannot be done at all. If the thesis holds, a traversable graph derived from the sources can answer these questions in one call while the owning services keep their boundaries.

## The problem: questions that cross entity boundaries
Ads has about 100M relationships between 245 entity types and about 65M entity instances. An advertiser buys through one or more ad accounts. Each account holds campaigns, which are the contracts that say what the advertiser has bought. Each campaign breaks down into line items, the units that are targeted, priced and delivered. Each entity is easy to describe alone, but the most important questions span several of them:

- Which line items under this advertiser are pacing behind plan this quarter?
- Which advertisers have line items at risk of under-delivering this quarter?
- If a campaign changes, what else changes with it?

These entities are owned by different teams and exposed through Netflix's Federated GraphQL (GQL) Gateway. That brings advantages and drawbacks. Service boundaries and the one-way nature of GQL make the second question hard, because it inverts the entity hierarchy.

**Figure 1 (caption).** Today the entity tree in GQL only points downward (left). Questions like "which advertisers have line items at risk?" need edges that can be walked in both directions (right).

Finding a starting point is also hard. It can be compute-intensive because of the N+1 pattern in the query engine, and sometimes it is practically impossible without playing a game of Boggle or Twister, as shown when going from line item to advertiser. What the team needed was a way to traverse entities in any direction, filter, aggregate and search across a precomputed graph of the Ads slice of the Federated GQL Gateway.

> 🔎 Added context: The N+1 pattern is when a query makes one request for a list and then one more request per item, so the total number of calls grows with the size of the data. Here it describes how the gateway resolves a question that walks many entities.

**Figure 2 (caption).** Walking the red edges answers the inverted question in one traversal.

The natural alternative is to extend each type with a reference to the other, such as adding a line item reference to advertisers, even though the federated schema would allow it. The author argues this becomes prohibitively expensive once entities are several hops apart. It brings human coordination overhead, hidden contracts between layers, and new couplings in storage and services. In an environment where the business changes quickly, this way of expressing an ontology does not scale and works against Netflix's core tenet of being highly aligned and loosely coupled.

> ❌ **Anti-pattern — cross-linking entities in the federated schema:** Adding a reference from one owned type to another owned type so that both directions can be queried. **Why people do it:** It looks like the most direct way to answer a cross-entity question inside the existing API. **Consequence:** Coordination cost grows across teams, hidden contracts appear, and storage and services become coupled. **Fix:** Keep each owner's schema as it is and build a separate traversable representation derived from the sources.

## Enter Ads Entity Graph
Ads Entity Graph is an entity-centric platform for reads and writes over an Amazon Neptune cluster. Today it holds 245 entity types, about 65M vertices and about 100M edges (about 165M graph elements). It absorbs up to about 8k element upserts per second across all entities and stays seconds behind its sources. The team expects it to grow 10x. It is a queryable mirror of the source-of-truth datastores, not a replacement for them, and it is optimized for traversal and secure access. The author points to a similar solution in the search space. The post covers how the real-time graph is built. The next post covers a query layer that lets people and agents ask natural-language questions.

## Building The Graph
The Ads Entity Graph is stored in Amazon Neptune as a labeled property graph (LPG) and queried with Gremlin. Neptune has a single-writer architecture, so the writer must scale vertically. Its readers can scale horizontally to 15 read replicas. The author says this fits the current workload and forecast. Writes are a steady stream of change data capture (CDC) upserts with occasional backfill bursts, and reads come from many services and agents at once.

### Labeled property graph (LPG)
An LPG stores vertices and edges, each with a label and a set of key-value properties, so a node such as a campaign and a relation such as "belongs to" both carry named data. This suits traversal because the edges are first-class and can be walked in either direction. The article uses it because the graph is built from many entity types with their own fields. Each vertex and edge maps to a concept in the domain model, which decides its label and property names.

### Gremlin
Gremlin is the traversal language used to query and write the graph. A query is a chain of steps that move from vertices to edges and back, filtering and aggregating along the way. Writes are also expressed as steps, which is what lets the graph sink use idempotent merge operations.

> 🔎 Added context: Gremlin is part of the Apache TinkerPop project, which defines a common graph traversal language across graph databases. Neptune supports it as one of its query languages.

### Single-writer architecture
Neptune has one writer, so all writes pass through one node. Adding read replicas helps reads, but write throughput can only grow by making the writer larger. The author names the single writer as something to watch, since the graph becomes a shared dependency.

**Figure 3 (caption).** One enrichment feeds two sinks, so Iceberg and Neptune receive identical records. Each entity gets its own Data Mesh pipeline, which is Netflix's platform for data movement and processing pipelines. The pipeline has a CDC source, a GraphQL enrichment processor, and the two sinks.

**Real-time is a design constraint**

Ads decisions are made on short timelines, so the data used to ground them should reflect the current status as closely as possible. The team chose an event-driven write pipeline over temporal batches. Changes flow from source systems into the graph continuously, typically landing within about 3s end to end rather than hours. The author is precise about what this "real-time" does and does not guarantee.

- **The graph is eventually consistent.** Changes in the sources of truth take time to appear in the graph. When updates arrive faster than the pipeline can process them, a backlog builds and the graph falls further behind, typically during a backfill. Given enough capacity and time, the pipeline catches up. For one entity, new changes arrived within a 3s P50 and a 10s P99.

### Event-driven write pipeline
Each source change is emitted as an event, and a pipeline consumes the event, enriches it and writes it to the sinks. Nothing is batched on a schedule, so latency is set by processing time and queueing rather than by a batch window. The cost is that the consumer must handle bursts and retries, which is why idempotent writes matter later.

### Eventual consistency
Eventual consistency means that after writes stop, all replicas or derived copies converge to the same state, but reads may see older data in the meantime. Here the graph is a derived copy that lags its sources. The lag is small under normal load, can grow during a backfill, and shrinks once capacity exceeds the arrival rate. Teams using such a graph should state the expected lag, for example the 3s P50 and 10s P99 quoted here.

**Figure 4 (caption).** Pipeline capacity is approximately concurrency divided by how long each slot stays busy, so a slow sink can limit throughput as much as a slow API (i.e. C ≈ N / (L̄ + S̄eff)). C is the estimated pipeline processing capacity in events/s. N is processor concurrency; L̄ is average API processing time; S̄eff is additional average time a processor slot remains occupied waiting for batch flush and sink completion. Time is in seconds.

**Figure 5 (caption).** Measured against the model in Figure 4 for one unlabeled entity over 24 hours: load peaks at 22.8 events/s, close to the 24.5 max capacity and above the 19.6 safe level (i.e. Csafe = C * 80%). Once the max capacity is exceeded a backlog will build. One event expands to N graph elements (vertices and edges).

**Figure 6 (caption).** To get L̄ we have to look at the average latency of the GQL enrichment calls. The visual depicts said enrichment calls latency (P50, P90, P99) for the unlabeled entity in Figure 5.

### Pipeline capacity model
Capacity is modeled as concurrency divided by the average time a slot is busy. The busy time includes the API call and the extra time a slot waits for a batch flush and sink completion. In the example, the entity's peak load of 22.8 events/s sits just under the 24.5 events/s maximum, and above the 19.6 events/s safe level, which is 80% of capacity. The lesson is that the sink's wait counts as much as the API's latency, so a slow sink can cap throughput even when the API is fast.

- **The graph is not the source-of-truth.** No entity in the graph is owned by the graph. This is a deliberate boundary: the graph can be optimized for traversal without taking on the responsibility of being the authoritative source. The graph can therefore be rebuilt from events. Because it mirrors the sources, it must apply the same authorization rigor as the source-of-truth systems, so it must hold a superset of the authoritative relations needed to make an authorization decision.

> ❌ **Anti-pattern — treating the graph as a source of truth (implied by the article's boundary):** Letting the derived graph become the place where an entity's data is first written or owned. **Why people do it:** A central graph looks like a convenient place to hold everything. **Consequence:** The graph must then carry the full responsibility of an authoritative store, which removes the freedom to optimize it purely for traversal and authorization. **Fix:** Keep each owner's store authoritative and derive the graph from its events.

### Mirror, not system of record
A mirror is a derived copy that is optimized for a different use from the original. Here the graph is optimized for traversal and authorization, while the owning services stay authoritative. Because the mirror can be rebuilt from events, a corrupt or lost graph is a rebuild problem, not a data-loss problem.

## Entities and the model
Netflix runs much of its business on GraphQL. Each team exposes its data through its own GQL (DGS) service, and a federation layer composes them into one API, where an entity's full current state can be assembled across services. Netflix's Unified Data Architecture (UDA) lifts each service schema into a formal domain model, written in RDF. The model captures what each type is, how it is identified and how it relates to other types. Once a type is modeled, it can be projected into any representation a system needs: the GQL query that fetches it, the Avro schema of the Iceberg table that stores its history, and the graph elements that represent it.

Federation already has an entity: a type with a key that lets any service resolve it. In the UDA model, each entity becomes a keyed concept, and this is what the post means by an entity: a business object with its own identity, such as an advertiser, an ad account or a line item. Everything else hangs off entities. Some values have no key and only make sense inside their parent, such as an address; these are value types. Others are references to other entities, such as the ad account a line item belongs to.

The entity is also the unit of ingestion. A pipeline ingests a small tree rooted at one entity: its own fields, its complex values in full, and only the keys of the entities it references. The full graph is many such trees joined wherever one entity's reference matches another entity's key. Every entity type in the Ads domain gets its own small, declarative pipeline on Data Mesh, instead of one monolithic ingestion job. A bad change to one entity's projection cannot corrupt another's, and an entity type can be added, changed or retired without touching the rest.

> ❌ **Anti-pattern — one monolithic ingestion job:** Ingesting every entity type through a single job. **Why people do it:** It is one thing to build and deploy. **Consequence:** A bad change to one entity's projection can corrupt the others, and every change touches everything. **Fix:** Use one small declarative pipeline per entity type, derived from the model.

The same model drives every pipeline end to end. Once an entity is recognized as a subgraph of the model, it is used to generate the enrichment query, the Iceberg table schema, the vertex and edge labels, the vertex and edge IDs, the fields the pipeline owns, and the names the read side queries by. Any concept in the model can be onboarded programmatically as a new, independent pipeline without affecting the others.

### Entity
An entity is a keyed business object with its own identity, and the keyed type is the unit of ingestion, enrichment, storage and querying. A pipeline is built around one entity and only references other entities by key. This keeps each entity's data owned by one team and makes the graph a join of keyed trees.

### Value type
A value type has no key and exists only inside its parent entity, so it has no identity of its own. In the example, Flight is a value type under Campaign, and it is stored as a vertex under its campaign. Value types are enriched inline with their parent, which keeps them consistent with it.

### Identifier: @key versus @primaryKey
GraphQL federation uses @key as a lookup key, but a type can have several keys, so @key alone does not identify one entity. The team added a separate @primaryKey annotation. The CDC source key, the enrichment query argument and the IDs of the graph's nodes and edges all derive from this primary key.

> ❌ **Anti-pattern — using @key as the identifier:** Treating the federation lookup key as the entity's identity. **Why people do it:** Federation already provides it, so it looks sufficient. **Consequence:** A type with several keys has no single identity, so the CDC key, the enrichment argument and the graph IDs can disagree. **Fix:** Declare one @primaryKey per entity and derive everything from it.

The example below shows two services. The account service owns AdAccount, which is already in the graph and lists its campaigns. The campaign service owns Campaign, which is being onboarded. Flight has no @key, so it has no identity of its own and exists only through the Campaign that carries it.

```graphql
# Already in the graph: owned by the account service (other fields omitted)  
type AdAccount @key(fields: "id") @primaryKey(fields: "id") {  
  id: ID!  
  name: String  
  campaigns: [Campaign]  
}  
  
# Being onboarded: owned by the campaign service (other fields omitted)  
type Campaign @key(fields: "id") @primaryKey(fields: "id") {  
  id: ID!  
  name: String  
  flight: Flight  
}  
  
# Value Type  
type Flight {  
  startDateUTC: DateTime  
  endDateUTC: DateTime  
}
```

**What this does:**
- `AdAccount` is already in the graph and lists its campaigns, so the account pipeline only needs to know that campaigns are referenced by key.
- Both types declare `@primaryKey(fields: "id")` next to `@key`, which marks the single identity the pipeline uses for CDC keys, enrichment arguments and graph IDs.
- `Flight` has no `@key` or `@primaryKey`, so it is written as a value type that belongs to its `Campaign` rather than as an entity in its own right.

**The domain model**

UDA lifts the schema into a domain model. The model below is a superset shape of the graph and is written in Upper, the domain modelling language. Upper's small vocabulary covers classes, keys, attributes and relationships, and `graphql:name` ties each concept back to the GQL schema it came from.

```turtle
adscampaigns:Campaign  
      a              upper:DirectClass ;  
      graphql:name   "Campaign" ;  
      upper:primaryKey  ( adscampaigns:Campaign-id ) ;  
      upper:lookupKey ( adscampaigns:Campaign-id ) ;  
      upper:property adscampaigns:Campaign-id , adscampaigns:Campaign-name ,  
                     adscampaigns:Campaign-flight .  
  
  # id and name are defined the same way (flight points at Flight, below)  
  
  adscampaigns:Flight                         # no key: value type  
      a              upper:DirectClass ;  
      graphql:name   "Flight" ;  
      upper:property adscampaigns:Flight-startDateUTC, adscampaigns:Flight-endDateUTC .  
  
  # In the account model: AdAccount links to an entity owned by another model  
  adsaccounts:AdAccount-campaigns  
      a              upper:Relationship ;  
      graphql:name   "campaigns" ;  
      upper:class    adscampaigns:Campaign ;  
      upper:minCount 0 .
```

**What this does:**
- `upper:DirectClass` declares `Campaign` as a class, and `upper:primaryKey` and `upper:lookupKey` both name `Campaign-id`, which mirrors the `@primaryKey` and `@key` annotations.
- `Flight` is a class with no key, so the model itself records it as a value type.
- `adsaccounts:AdAccount-campaigns` is a relationship owned by the account model that points at a class owned by the campaign model, which is how a cross-model edge is expressed without either model importing the other.

> 🔎 Added context: RDF expresses facts as subject, predicate and object triples, and the W3C RDF 1.1 Concepts document defines that model. Upper and its `a` keyword follow that style, so `a` means "is of type".

**Source**

To onboard an entity type, the only input needed is a change data capture (CDC) source. It must emit an entity's key whenever the entity changes, and it must be keyspace-complete, meaning that replaying it from the start emits every key at least once. That lets a new pipeline backfill by replay, and because upserts are idempotent, replays are safe to repeat.

**Enrichment**

A GraphQL enrichment processor, built on Flink, hydrates each key with source-of-truth data by running the entity's enrichment query against the federated API. The query is a projection of the domain model. It expands value types inline and stops at any type that has its own key, selecting only that key. The generated fragment for AdAccount shows that its properties are enriched but its campaigns are **not** enriched. The campaigns are returned only as stubbed references.

```graphql
fragment AdAccountInstance on AdAccount {  
   __typename  
   id  
   name  
   # Generates Stubbed References to related Campaigns  
   campaigns { __typename id }  
}
```

**What this does:**
- The fragment selects the account's own scalar fields, `id` and `name`, so the account record is fully enriched.
- `campaigns { __typename id }` selects only the type name and key of each referenced campaign, which is the stub that the account pipeline writes.
- The inline comment states the intent: related campaigns are stubs, not full records, so the account pipeline never reads campaign data.

Campaigns are enriched by their own pipeline and their own fragment. The Campaign type has no knowledge of the AdAccount that references it, so the two are decoupled.

```graphql
fragment CampaignInstance on Campaign {  
   __typename  
   id  
   name  
   # value type that is fully enriched on each campaign  
   flight { startDateUTC endDateUTC }  
}
```

**What this does:**
- The fragment fetches the campaign's own fields and expands `flight` inline, because `Flight` is a value type with no key of its own.
- The fragment does not mention `AdAccount` anywhere, which is what keeps the campaign pipeline independent of the account pipeline.

> ❌ **Anti-pattern — enriching nested keyed entities inline (implied by the fragments):** Expanding every referenced entity inside one enrichment query. **Why people do it:** One large query looks simpler than several pipelines. **Consequence:** Each pipeline would read and write data owned by other teams, which couples them and lets one owner's change break another's graph. **Fix:** Stop at each key and let the owning entity's pipeline enrich its own data.

**The enriched record**

When the CDC source emits the key `c-1`, the enrichment processor runs the query and produces the record below. It travels as Avro and is shown here as JSON.

```json
{  
    "__typename": "Campaign",  
    "id": "c-1",  
    "name": "foo",  
    "flight": {   
      "startDateUTC": "2026-09-01T00:00:00Z",   
      "endDateUTC": "2026-10-01T00:00:00Z"   
    }  
}
```

**What this does:**
- `__typename` and `id` identify the record as a `Campaign` with key `c-1`, which is the key every downstream sink uses.
- `name` is a plain scalar, and `flight` is nested inline with its two dates, as a value type is expected to be.
- Both dates are UTC timestamps with the `Z` suffix, which keeps the record unambiguous for both sinks.

**Sinks**

Data Mesh passes the enriched output, as Avro records, to two sinks.

1. The Iceberg sink writes the record to the data warehouse for history, batch analysis and audits.
2. The Neptune sink is new. It converts each Avro record into labeled property graph elements, consulting the UDA model for the shape. Each record becomes one idempotent Gremlin request built from mergeV and mergeE, so replays need no coordination. In benchmarks, the writer on an r8g.24xlarge instance reached about 130k graph elements/s with a batch size of 50. Regenerating the whole graph from scratch at a steady 130k elements/s, for about 165M Ads elements and no upsert contention, would take about 21 minutes, assuming zero sink overhead.

Both sinks receive the same records, so comparing the Iceberg tables with Neptune is a deterministic health check. It validates compositional symmetry and allows some leeway for in-flight changes. The check frequency can be tuned per entity and defaults to every 30 minutes. Because the Iceberg sink is more mature, triage of gaps should start with the Neptune sink.

**From Avro to a property graph**

The Avro-to-LPG conversion, which is the Neptune sink, is where most of the engineering went. For every record, the graph sink has to do four things.

- **Give every vertex and edge a deterministic, unique ID.** A keyed entity's ID is built from its domain, type and key values, in the form `urn:nflx:uda:<domain>:<entity type>:<encoded key values>`, for example `urn:nflx:uda:bfg_adscampaigns:Campaign:c-1`. A value type's ID is built from its parent and its position, or from a hash of its content when it sits in a list. An edge is named by its two endpoints and its label. Because IDs are deterministic, writes are idempotent, and replaying an event changes nothing.
- **Map each record onto the model.** Every field is matched to the concept it represents, which determines vertex labels, property names and native types. Fields typed as a union or interface are resolved to their concrete type at runtime.
- **Respect ownership and limits.** Each sink rewrites only the fields and relationships the model says it owns, so a delete removes only what that pipeline wrote. A reference to another entity becomes an edge to a stub vertex that holds only the entity's key. Writing a stub never overwrites an existing vertex, so it does not matter whether the stub or the owner's full vertex lands first. GraphQL types can be extended by other DGS services, and those extensions are onboarded by separate pipelines. Updates must tell a base type apart from its extension and upsert only the relevant fields.
- **Remove noise.** Users may want to thin out the graph. Parts of an entity that are not of interest can be trimmed, and whole records that are not useful can be dropped. UDA mints a unique URI for every concept or field in its model, so a user can name a specific field to drop, or an entire entity to drop when that field holds a given value.

> ❌ **Anti-pattern — a stub that overwrites the owner's data (implied by the ownership rule):** Writing the referenced entity's fields from a pipeline that only knows its key. **Why people do it:** It seems simplest to fill in whatever data is at hand. **Consequence:** The owner's data is replaced by partial data, and the result depends on arrival order. **Fix:** Write stubs only when no vertex exists, and let the owning pipeline write the full fields.

## An End to End Example
The example uses one ad account, a-42, with two campaigns, c-1 and c-2. The account pipeline is onboarded first and the campaign pipeline later, so the order matters: the account refers to campaigns that have not been ingested yet. In production, the pipelines run side by side and handle thousands of events per second.

**Figure 7 (caption).** At t0 (or time 0), the account pipeline is created and in the backfill, account a-42 is upserted, which also writes a stub for each campaign referenced if it does not already exist. The stub holds the campaign's key, so the account pipeline never touches campaign data.

**Figure 8 (caption).** At t1, before the campaign pipeline is created and runs, campaigns c-1 and c-2 only exist as keys, and the account vertex for a-42 is already complete.

**Figure 9 (caption).** At t2 and t3, the campaign pipeline is created and fills in the stubs for campaigns c-1 and c-2 without touching the account. The two pipelines never need to coordinate.

**Figure 10 (caption).** At t4 and t5, campaigns c-1 and c-2 have enriched. With both pipelines running, this slice of the graph is complete. Flight has no key, so it lives as a vertex under its campaign.

### Stub vertex
A stub vertex holds only an entity's key and exists so that an edge can point at an entity whose owner has not yet been ingested. The pipeline that owns the referencing entity writes the stub and never writes the referenced entity's data. When the owner's pipeline arrives, it fills in the full vertex, and nothing already running is touched. This is what lets pipelines start in any order.

### Independent pipelines
Each entity type runs as its own pipeline, and two pipelines never need to coordinate with each other. Each one writes only what it owns, and the shared graph is the result of their combined writes. The author notes that the value of the graph grows with the connections these pipelines create.

Onboarding an entity follows the same mechanical process every time. A team contributes a new pipeline from an existing CDC source and the entity's model. The enrichment query, schema, IDs and edges are all derived from the model.

## What this bought us
The Ads domain now has a physically connected representation of its source-of-truth datastores: 245 entity types from many services, joined by their real relationships into one graph that typically stays within about 3s of its sources. Every vertex and edge is derived from the same UDA model, so the graph has one consistent shape. Because it is a mirror, not a system of record, it can be optimized purely for traversal and authorization.

For the author's first example, "which line items under this advertiser are at risk of under-delivering this quarter", GraphQL requires at least 4 service calls (advertiser, then account, then campaign, then line item). Through Ads Entity Graph the answer is 1 call. The inverted question, "which advertisers have line items at risk of under-delivering this quarter", cannot be expressed in GQL today, because the schema only points downward. The graph answers it in a single traversal without asking owning teams to take on more complexity.

### Graph traversal versus service-call fan-out
A question's cost no longer grows with the number of services or teams it crosses, so reads can be scaled in one place. The trade-off is that the graph becomes a shared dependency, and Neptune's single writer is something the team will keep an eye on. The next post covers the query layer that lets people and agents ask natural-language questions without learning Gremlin or the schema.

## Credits
The article thanks 17 named contributors. It is a credits section only and carries no technical content.

## 🧠 Mental models
### Entity as an ingestion tree
**The model:** An entity is a small tree rooted at one keyed type. It contains the entity's own fields, its value types in full, and only the keys of the entities it references, and the whole graph is these trees joined on matching keys.
**How to apply it:** When onboarding a type, choose the keyed root and stop at every other keyed type. Check that each reference is a key the other owner will provide.

### Pipeline capacity as concurrency over busy time
**The model:** Capacity is roughly the number of concurrent processor slots divided by how long each slot stays busy, and busy time includes waiting for the sink, not only the API call.
**How to apply it:** Measure the API latency and the sink wait separately before scaling. A slow sink can cap throughput even when the API is fast, and the peak load should stay under the safe level, which is 80% of capacity in the article.

### Mirror, not system of record
**The model:** A derived graph can hold everything needed for traversal and authorization without owning any entity. Because it can be rebuilt from events, it can be optimized freely.
**How to apply it:** Before adding a field to the mirror, ask whether the owner still holds the authoritative copy and whether the mirror can be rebuilt from events.

### Deterministic IDs make replays safe
**The model:** When an identifier is derived from the domain, type and key, the same event always writes the same element, so a replay changes nothing.
**How to apply it:** Derive IDs from business keys, never from arrival order or random values, and make every write an upsert.

## 🔑 Key takeaways
- Federated GraphQL points only downward, so inverse questions across entity boundaries need a separate, traversable representation rather than extra cross-references in the schema.
- Real-time here means eventual consistency with a typical end-to-end lag of about 3s, a 3s P50 and a 10s P99 for one entity, and a backlog builds whenever arrivals exceed capacity.
- Capacity is modeled as concurrency divided by the time each slot is busy, including sink waits. In the example, the 22.8 events/s peak sat under the 24.5 events/s maximum and above the 19.6 events/s safe level.
- Each entity gets its own declarative Data Mesh pipeline, and stub vertices let the pipelines run in any order without coordination.
- Deterministic IDs and idempotent mergeV and mergeE writes make replays safe. In the author's benchmark, a full rebuild of about 165M elements at about 130k elements/s would take about 21 minutes, assuming zero sink overhead.
- A question's cost no longer grows with the services it crosses. The example drops from 4 service calls to 1 traversal.
- The trade-off is a shared dependency, and Neptune's single writer is the constraint the author will watch.

## 🏛️ For Kenji
> 🔎 This is your interpretation, not the author's. In architecture work, a derived, traversal-optimized mirror fed by per-entity pipelines is one way to add cross-domain reads without asking owning teams to change their APIs or their boundaries. The open question is at what size the shared graph stops being a read model and becomes a shared dependency, and who governs its schema and its authorization rules when many teams feed it.

## 📚 Reading plan
### From the article
- [How Netflix scales its API with GraphQL federation, part 1](https://netflixtechblog.com/how-netflix-scales-its-api-with-graphql-federation-part-1-ae3557c187e2) — the federated gateway this graph sits beside.
- [How Netflix content engineering makes a federated graph searchable](https://netflixtechblog.com/how-netflix-content-engineering-makes-a-federated-graph-searchable-5c0c1c7d7eaf) — the search-space solution the author compares to.
- [Data Mesh](https://netflixtechblog.com/data-mesh-a-data-movement-and-processing-platform-netflix-1288bcab2873) — the pipeline platform each entity type runs on.
- [Unified Data Architecture (UDA)](https://netflixtechblog.com/uda-unified-data-architecture-6a6aee261d8d) — where the domain model and the Upper language come from.
- [Amazon Neptune](https://aws.amazon.com/neptune/) — the graph store and its single-writer design.
- [Gremlin](https://tinkerpop.apache.org/gremlin.html) — the traversal language used for queries.
- [Apache Iceberg](https://iceberg.apache.org/) — the table format behind the history sink.
- [Gremlin reference (mergeV and mergeE)](https://tinkerpop.apache.org/docs/current/reference/) — the idempotent write steps used by the Neptune sink.
- [W3C RDF 1.1 Concepts](https://www.w3.org/TR/rdf11-concepts/) — the modelling basis for the UDA domain model.
- [Netflix DGS](https://netflix.github.io/dgs/) — the framework each team uses for its GraphQL service.

### To go further
- Little's law and queueing capacity estimates — to check the pipeline capacity formula independently.
- Idempotent writes and deterministic identifiers in event-driven systems — the basis for safe replays.
- Ontologies and RDF modelling — to read Upper models and reason about relationships.
- Stream processing with Apache Flink — the engine behind the enrichment processor.

## 🔗 Concepts
- [Change data capture](/concepts/data/change-data-capture.md)
- [Event-driven architecture](/concepts/architecture/event-driven-architecture.md)
- [Idempotency](/concepts/backend-systems/idempotency.md)
- [Knowledge graph](/concepts/data/knowledge-graph.md)
- [Ontology](/concepts/data/ontology.md)
- [RDF triple](/concepts/data/rdf-triple.md)
- [Consistency models](/concepts/backend-systems/consistency-models.md)
- [Batch vs stream processing](/concepts/data/batch-stream-processing.md)
- [Data model (relational, document, graph)](/concepts/data/data-model.md)
- [Data warehouse, data lake and lakehouse](/concepts/data/data-warehouse-lake-lakehouse.md)
- [Latency, throughput and tail latency](/concepts/backend-systems/latency-throughput.md)
- [Scalability (vertical and horizontal)](/concepts/backend-systems/scalability.md)
- [Coupling and cohesion](/concepts/architecture/coupling-cohesion.md)
- [Value object (value type)](/concepts/software-engineering/value-object.md)
