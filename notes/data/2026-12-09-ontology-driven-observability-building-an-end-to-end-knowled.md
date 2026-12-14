---
type: Article Summary
title: 'Ontology-Driven Observability: Building an End-to-End Knowledge Graph at Netflix Scale'
description: Observability investigations slow down because systems never agree on entities, so a shared, typed knowledge
  graph makes root cause analysis queryable.
resource: https://medium.com/netflix-techblog/ontology-driven-observability-building-an-end-to-end-knowledge-graph-at-netflix-scale-421392cf5adf
tags:
- data
- knowledge-graph
- ontology
- data-model
- semantic-layer
- observability
- ai-agent
- multi-agent-orchestration
- structured-decision-model
- hallucination
- human-in-the-loop
- performance-regression
- rdf-triple
- etl-elt-pipeline
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-09T06:47:00-03:00'
sources:
- resource: https://medium.com/netflix-techblog/ontology-driven-observability-building-an-end-to-end-knowledge-graph-at-netflix-scale-421392cf5adf
  title: 'Ontology-Driven Observability: Building an End-to-End Knowledge Graph at Netflix Scale'
  author: Netflix Technology Blog
status: stable
source_url: https://medium.com/netflix-techblog/ontology-driven-observability-building-an-end-to-end-knowledge-graph-at-netflix-scale-421392cf5adf
source: Medium save
source_type: medium
published: '2026-10-16'
domain: data
concepts:
- knowledge-graph
- ontology
- data-model
- semantic-layer
- observability
- ai-agent
- multi-agent-orchestration
- structured-decision-model
- hallucination
- human-in-the-loop
- performance-regression
- rdf-triple
- etl-elt-pipeline
- load-shedding
selected_by: saved-backlog
content: member-session
complete: 'yes'
notion_url: https://app.notion.com/p/431baf74172d8110a1bac29623fb5c34
---

## 🎯 Core thesis
End-to-end observability at Netflix scale is mainly a data-modelling problem: when operational entities are written down as one shared, machine-readable ontology in a knowledge graph, an investigation becomes a query, and agents can reason over the same vocabulary instead of guessing.

## 🧭 Why the author wrote it
The article starts from a regression that makes the home screen take about 1.5 seconds longer to render, and an investigation of roughly four hours, most of it spent rebuilding relationships the systems already knew but never recorded in a readable form. If the thesis holds, the bottleneck is not missing data but the lack of an explicit agreement about what the data refers to, and that agreement is what lets AI agents work without hallucinating.

## Opening: scale and the needle problem
When Jake Paul and Mike Tyson fought in November 2024, the delivery reached roughly 65 million concurrent streams. On an ordinary day the infrastructure takes in more than 2 billion requests and handles upwards of 38 million real-time logging events every second. At that size, no single team holds the whole picture and no single dashboard shows it. The authors describe finding a cause as searching for a needle in a haystack, in a dark jungle, blindfolded, and the article is about that search.

## The Four hours before a fix
The example is a regression in which the home screen, a list of lists of movies, starts taking about 1.5 seconds longer to render. An alert fires, and the team must find the cause and the fix. The suspects can sit anywhere: a client app regression from a new version deployment or an A/B test rollout, [load shedding](/concepts/backend-systems/load-shedding.md) in the infrastructure, or a GraphQL query returning bad data because a service rolled out six hops downstream. Answering "what caused the issue?" needs insight from across the system, which means combing through layers of data carefully.

### Cross-system root cause analysis
Root cause analysis traces a symptom back through the components that could have produced it. Here the symptom is visible in one place, while the cause may sit several dependencies away and in a different tool. The article's point is that the difficulty is navigation rather than computation: each hop requires knowing who owns a component, what shipped recently, and how components are wired together. Most of the four hours went into that navigation, so it is the part worth automating.

## The MELT Layer
MELT stands for Metrics, Events, Logs and Traces. The authors say these are the right raw materials, with each answering roughly a quarter of the question. Netflix collects all four and unifies them into a single observability data layer, so engineers can see in real time what users experience, how applications behave, and what backend services are processing and returning. The two figures in this section are referenced but their content is not in the text.

## The timeline of an investigation
The four-hour timeline is restated. Very little of that time went into hard computation. Most of it went into reconstructing relationships that the observability systems already knew but had never written down where a human or machine could read and discover them.

## The disagreement underneath
Around 2023 the natural instinct would have been more data or better dashboards. The authors say both help at the margins but neither addresses what makes investigations slow. In 2026 the instinct is to bring in agents, but without the right context they hallucinate, and during on-call work the team cannot let inaccurate analysis point them the wrong way. The aim is "the right needle, not any needle."

Each system is internally coherent and externally isolated. Atlas, the telemetry platform, knows applications and their time series. Radar knows thresholds and firing history. incident.io knows severities and responders. PagerDuty knows rotations. Spinnaker knows what shipped and when. Slack history knows which engineer solved something similar last quarter, in a form no query engine can reach.

The systems disagree about what they are talking about. An application in one is a service in a second and a cluster in a third, with names differing by a suffix, a casing convention, or a rename known to a few people. Joining across them needs a person holding the mapping in their head, and that person becomes the bottleneck. The hard part of end-to-end observability is therefore a data-modelling problem, and what was missing was an explicit, machine-readable agreement about the entities in the operational world.

> ❌ **Anti-pattern — more data or better dashboards as the fix:** adding telemetry or panels when the slowness comes from missing relationships. **Why people do it:** it is the familiar response to an observability gap, and each addition looks like progress. **Consequence:** per the article, neither option "addresses what makes these investigations slow," so investigation time stays about the same. **Fix:** model the entities and relationships first, then attach data to them.

## The Ontology
The agreement has a name, an ontology: a formal specification of types, the properties they carry, and the relationships they may have. Its unit is the triple, one fact written as subject, predicate and object. The example below encodes facts about an application and an incident.

```javascript
api-gateway   rdf:type       ops:Application .
api-gateway   ops:ownedBy    "Team Bedrock" .
api-gateway   ops:deployedIn "us-east-1" .

INC-5377      rdf:type       ops:Incident .
INC-5377      ops:affects    api-gateway .
INC-5377      ops:severity   "SEV 2" .
```

**What this does:**
- Each line is one fact (subject, predicate, object), so the block encodes six facts.
- `rdf:type` gives each entity a type, which lets queries and validation treat entities consistently.
- `ops:ownedBy` and `ops:deployedIn` put ownership and location on the application, information that previously lived in other tools.
- `ops:affects` links the incident to the application, the edge that lets one query cross from incidents to applications.
- The `ops:` prefix is a shared namespace, one per operational domain in the authors' design.

The payoff: "Which incidents affected applications owned by Team Bedrock in us-east-1?" becomes one query, in place of looking up incidents, Spinnaker and Radar separately. The authors call the layer the Observability Ontology, the schema, rule set and shared agreement for entities such as applications, services, incidents and deployments.

### Ontology
An ontology is a formal model of the kinds of things in a domain, the relationships they can have, and the rules that govern them. Here it is the contract: every system that writes facts uses the same types and predicates, and every reader can rely on those definitions. The authors keep the concept layer, which changes slowly and is reviewed like code, separate from instance data, which changes continuously. That separation lets many teams contribute without breaking one another.

### RDF, OWL, SHACL and SPARQL
The ontology is built on the W3C stack. RDF is the data model of triples, OWL defines the ontology's types and relationships, SHACL validates data against shape constraints, and SPARQL queries it. The authors chose these because they are well specified and widely implemented, which keeps the model portable across graph stores.

> 🔎 Added context: These are separate published W3C standards, each with its own role, so the stack is a set of cooperating specifications rather than one product.

### Triple (subject-predicate-object fact)
A triple is the smallest unit of an RDF graph: one statement that a subject has a predicate with an object value. Because every fact has the same shape, a graph can hold data from many sources and still be queried uniformly. The value comes from how many facts connect, not from any single one.

### QuipuDB and the knowledge graph store
The ontology data is stored as a knowledge graph in QuipuDB, a homegrown RDF graph database. The article describes it as a distributed quad store built on redb, a Rust-based embedded key-value database. Facts are produced by parsing raw telemetry, logs and incident discussions into triples. Each harvest also writes a full Turtle serialization, a human-readable, diff-friendly text format that proved more useful for debugging than the authors expected.

> 🔎 Added context: A quad store adds a fourth element to a triple, usually the named graph it belongs to. The article does not say what the fourth element holds here.

The ontology has twelve namespaces, each owning one operational domain; the namespace figure is referenced but not reproduced.

Two design decisions mattered. The first refused a generic Service type, because "Service" meant four different things across the tooling. Applications resolve to exactly one type, ops:Application, validated against the software catalog of roughly 49,000 entries before creation. Dependency names scraped from network topology never become applications, and dependency edges are capped in both directions so one popular service cannot dominate the graph with thousands of reverse dependencies.

> ❌ **Anti-pattern — generic Service type:** one type name reused for applications, components, clusters and other things. **Why people do it:** the word is convenient and tools already use it. **Consequence:** the article says "Service" means four things, so joins and counts silently mix unrelated entities. **Fix:** give each kind of entity one type, validated against an authoritative catalog.

> ❌ **Anti-pattern — unvalidated strings become entities:** creating an application from any name seen in logs, team lists or topology. **Why people do it:** it skips a lookup and captures everything. **Consequence:** usernames, team names and scraped dependency names pollute the graph. **Fix:** create entities only after they pass catalog validation.

> ❌ **Anti-pattern — unbounded dependency edges:** recording every dependency with no limit. **Why people do it:** the full topology looks more accurate. **Consequence:** one popular service can carry thousands of reverse dependencies and dominate the graph. **Fix:** cap edges in both directions.

The second decision concerns what to model. Incident chat carries the reasoning behind an incident: hypotheses tried and discarded, the mitigation that worked, who knew why. That knowledge evaporates when the channel goes quiet. A 200-message, 50-person, 15-service incident channel becomes ordered triples, converting operational chaos into structure; the conversion figure is referenced but not reproduced.

## Creating determinism from non-determinism
The graph is built with inherently stochastic tools: LLMs summarize discussions, fuzzy matching resolves service names, and a probabilistic engine proposes causal chains. None returns the same output with certainty, yet the result answers a SPARQL query the same way every time. The authors frame the pipeline as a ladder that drives entropy down, where entropy is the share of information still trapped in unstructured form.

The key move is constraining the output space. An LLM may write any prose, but it cannot emit a triple that violates the type system.

```javascript
# The model may produce any prose. Its output MUST fit these predicates:
category  IN ["incident", "question", "discussion", "decision"]
sentiment IN ["positive", "neutral", "negative", "urgent"]

# Result — a deterministic triple:
thread:123  slack:category          "incident" .
thread:123  slack:isIncidentRelated "true"^^xsd:boolean .
```

**What this does:**
- The first two lines are the contract: free-form reading of a thread must map onto closed sets of category and sentiment values.
- The `IN [...]` lists are the whole output space, so anything outside them cannot enter the graph.
- The result lines are what the pipeline stores, so downstream queries see only typed values.
- `isIncidentRelated` is a boolean literal with an explicit XML Schema datatype, so consumers need not parse text to interpret it.
- The stochastic step is bounded by the contract, which is what makes its stored output deterministic.

Five layers move the system down the ladder. Any single step is non-deterministic, but in aggregate the chain is deterministic, which the authors call "the whole trick." The five-layer figure is referenced but not reproduced.

### Determinism from stochastic tools
The pattern is to accept that a component is probabilistic and then limit what it may produce. The contract, not the model, carries the guarantee, so output is trusted only as far as its type. Validation happens at the boundary, and once a fact passes, consumers treat it as fixed. Models are useful where determinism is impossible, so the design uses them there and nowhere else.

> ❌ **Anti-pattern — unconstrained LLM output as data:** storing a model's free text directly in the graph. **Why people do it:** the answer is rich and easy to obtain. **Consequence:** the graph fills with values no query can filter on, because the model "could say anything." **Fix:** define predicates and allowed values before the model runs, and reject output that does not fit.

## Enrichers: Agents as entropy reducers
Enrichers reduce entropy across the graph. Dozens run over it. Each takes noisy input, emits typed triples, and can read what earlier enrichers wrote. The contract is deliberately narrow.

```javascript
class Enricher:
    async def _enrich_async(self, ...):
        raw    = await self.fetch(...)      # 1. read noisy input
        result = self.analyze(raw)          # 2. process (may be stochastic)
        graph.add((uri, RDF.type, OPS.X))   # 3. emit TYPED triples
        graph.add((uri, OPS.pred, Literal(result.value)))
        return EnrichmentResult(success=True, triples_added=count)
```

**What this does:**
- `fetch` reads the noisy source, such as a telemetry query, log extract or thread.
- `analyze` is the only step that may be stochastic, so it is the one place an LLM or fuzzy matcher can sit.
- The two `graph.add` calls write typed output: first the `rdf:type`, then the predicate and value, matching the rule that every entity carries a type.
- The return value reports `success` and `triples_added`, so runs are measurable and partial results are visible.
- The block is labelled javascript but is Python-style pseudocode; the intent is the contract, not the language.

Three invariants hold across enrichers: every entity carries an rdf:type, every URI follows a single naming scheme, and the catalog gates every ops:Application.

The pipeline runs sequentially: load the graph, add triples, save. The authors accept slower wall-clock time to remove a whole category of race conditions. External calls to metrics, logs and events are best-effort, so a slow API does not block the harvest, though some degradation is accepted. The team is also translating those systems into the ontology, such as a Metrics Ontology and an Alerts Ontology.

### Enricher (pipeline stage that adds typed facts)
An enricher is one stage that reads noisy input, performs a possibly stochastic analysis, and writes typed triples. Its defining constraint is the output contract: it may only add facts that carry types and follow the naming scheme. Because each enricher reads what earlier ones wrote, order matters, and the article treats ordering as a deliberate trade against parallelism.

> ❌ **Anti-pattern — enrichment that blocks on a slow dependency:** waiting for an external metrics, logs or events call before the graph can be saved. **Why people do it:** complete data feels safer than a partial graph. **Consequence:** one slow API stops the harvest and the graph goes stale. **Fix:** make external calls best-effort.

> ❌ **Anti-pattern — parallel enrichers on one graph:** running stages concurrently against a shared store. **Why people do it:** parallelism looks like free speed. **Consequence:** the article says sequencing "removes an entire category of race conditions," so concurrency brings those back. **Fix:** run sequentially and accept the slower wall-clock time.

## The Correlation Engine: finding the correlation chains
The correlation engine condenses signals from many inputs into causal or correlated chains of events. It reads thirteen signal types: log errors, metric anomalies, slow and failed traces, alerts, incidents, deployments, config changes, experiments, autoscaling, commits, end-to-end bottlenecks, and error patterns. Some ordered pairs are known to be causal and carry a high prior weight, such as deployment before log error, config change before metric anomaly, and failed trace before incident. Chains are scored on temporal proximity and severity inside a ten-minute window, and anything under 0.6 confidence is discarded. The engine figure is referenced but not reproduced.

The engine proposes with evidence rather than drawing conclusions. It stores each chain with the graph records used to build it. In the example, a 0.87 chain is a strong hypothesis for a human or agent to check, and the graph records the confidence beside the claim so consumers can weigh their options.

### Correlation chain
A correlation chain is an ordered path of events linked because they occur close together in time and share severity, with a confidence score. Some links are treated as causal because a known ordering is assumed; others are only correlated. A chain is a hypothesis, not a finding. The ten-minute window and 0.6 cutoff are the authors' thresholds, and the article does not explain how they were chosen.

> ❌ **Anti-pattern — presenting a correlation as a conclusion (implied by the article):** returning a chain as the cause, with no evidence attached. **Why people do it:** one ranked answer is easier to act on. **Consequence:** a wrong chain gets trusted unchecked, which the authors flag because ranked hypotheses "are sometimes wrong." **Fix:** attach supporting records and confidence to every chain.

## The knowledge flywheel
Each harvest cycle runs four phases, and each rotation leaves the graph richer. Observe collects signals. Enrich adds typed triples. Infer finds patterns invisible in raw data. Adapt feeds knowledge back so established patterns become detection rules. The flywheel figure is referenced but not reproduced.

In the example, an api-gateway incident caused by a timeout is resolved and converted into ontology entries. Over repeated cycles the graph learns patterns, and after N cycles they become what the authors call wisdom, such as "api-gateway deploys cause 40% of SEV-2s" and "30% of deployment issues in api-gateway come from Connection Timeouts." Surfacing these lets the team reduce incidents proactively. The authors say the ontology gradually stops being a schema and starts being a memory.

### Knowledge flywheel
The flywheel is a feedback loop in which each cycle's output becomes the next cycle's input. Its value compounds because a pattern found once is stored and applied to later incidents without being rediscovered. The 40% and 30% figures are the authors' examples of what the loop eventually yields, not general results.

## Putting the graph to work
On top of the graph sits AutoRCA, an internal agentic solution of specialist agents coordinated around one question. Applied to the home-screen regression, the reasoning chain moves from the symptom to candidate causes using the graph. The reasoning-chain figure is referenced but not reproduced.

Specialists can pass findings to each other without agreeing on terms or knowing one another, because the ontology is the interface. One team records trace findings as triples about an ops:Application, another reads logs about the same entity, and neither knows the other exists. A new specialist learns one vocabulary and can read what the other six have written.

The change is narrower than it sounds. The alert still fires at 3:30pm, an engineer still weighs the evidence, and a person who understands the code still writes the fix. What the graph absorbs is the hour or two spent assembling context. The ranked hypotheses are sometimes wrong, so each carries its evidence, but the engineer starts already holding a picture that used to take half an afternoon.

### AutoRCA and specialist agents
AutoRCA is a set of agents that each handle one kind of evidence and coordinate through shared typed facts rather than direct messaging. A new specialist needs the graph's vocabulary only once, which makes the system extensible. The authors are candid that this is an early system.

> 🔎 Added context: Root cause analysis (RCA) means finding the underlying cause of an incident, as distinct from the symptom or the first alert that fires.

> ❌ **Anti-pattern — agents coordinating through private formats (implied by the article):** each agent passes findings to others in its own format. **Why people do it:** a custom format is quick for one team. **Consequence:** every pairing needs its own translation, and specialists cannot read each other's findings. **Fix:** use one shared vocabulary, the ontology's role here.

## If you want to build one of these
The authors say much of what they built was learned by getting it wrong first. These are the principles they would carry into a second attempt.

> 📋 **Checklist — Principles for building an ontology-driven observability graph**
> - [ ] **Model identity before anything else.** Choose one authoritative catalog per entity kind and validate against it before creating an entity.
> - [ ] **Treat the ontology as code.** Version it, review it, test it, and let changes arrive as pull requests. Treating the ontology as code lends itself to agentic development and lets teams scale and contribute to it.
> - [ ] **Separate concepts from instances.** Concepts change on a human timescale and instances change continuously, conflating them makes both harder to evolve.
> - [ ] **Build on open standards.** RDF, OWL, SHACL and SPARQL are specified, implemented many times over, and portable. A bespoke graph model ties a future consumer to one implementation.
> - [ ] **Constrain stochastic tools with a type system.** This is the principle we would defend hardest. Models are useful precisely where determinism is impossible, and a sufficiently narrow output contract converts their output into something a query engine can trust.
> - [ ] **Make enrichment best-effort and ordered.** A slow dependency should utmost degrade the graph, never block it. And ordering enrichers so each builds on the last buys more accuracy and that's worth the tradeoff with parallelism that buys speed.
> - [ ] **Model human reasoning alongside machine telemetry.** The most valuable edges in our graph came from discussion. Telemetry records what the system did, discussion records what people understood and interpreted. The reasoning is more valuable to store and serve as wisdom when we need it.
> - [ ] **Keep humans as the approvers.** Let agents propose fixes, enrichers, and ontology changes, and route every proposal through a review process with humans in the loop.

> ❌ **Anti-pattern — bespoke graph model:** a private graph format instead of standards. **Why people do it:** it feels faster for one system. **Consequence:** future consumers are tied to one implementation. **Fix:** use RDF, OWL, SHACL and SPARQL.

> ❌ **Anti-pattern — agents changing the system without review:** agent output goes straight into fixes, enrichers or ontology changes. **Why people do it:** automation promises speed during an incident. **Consequence:** an unverified change reaches production or the shared vocabulary. **Fix:** route every proposal through review with a human approver.

## What comes next
Three steps are named: automatic root cause analysis with ranked, graph-backed hypotheses; automated remediation such as a targeted rollback, traffic shift or code change when diagnosis is confident; and infrastructure that acts on a predicted failure before members feel it.

The authors also plan to integrate the Observability Ontology with Upper, the domain-modelling language at the heart of Netflix's Unified Data Architecture (UDA). Upper describes business and system domains as machine-readable models and keeps their meaning and constraints when they are projected into concrete schemas. The goal is a shared semantic layer connecting applications, alerts, deployments and incidents to the wider domains modelled across Netflix. The first step is a proof of concept that models incidents in Upper.

## Acknowledgements
The authors thank the teams who shared data and patience with an early system, team members who contributed from the start, the Netflix ontology working group, and the UDA/Knowledge Foundations team for sharing Upper and domain-modelling expertise.

## 🔑 Key takeaways
- Investigation time goes mostly to reconstructing relationships between tools, not to computation; the example took about four hours.
- One authoritative, validated catalog per entity kind prevents names from silently becoming entities.
- A stochastic component can feed a deterministic graph when its output must fit a closed type contract validated at the boundary.
- Enrichers write typed triples in fixed sequence, and best-effort external calls let a slow dependency degrade the graph rather than block it.
- Correlation chains are hypotheses carrying evidence and confidence (the example is 0.87), not conclusions.
- Specialist agents coordinate through one shared vocabulary, so each new agent learns it once.
- Humans stay the approvers of agent-proposed fixes, enrichers and ontology changes.

## 🧠 Mental models
### Constrain the output, not the model
**The model:** A stochastic step is acceptable when its output must fit a closed set of types, and a chain of such steps becomes deterministic as a whole.
**How to apply it:** For each AI step, define the predicates and allowed values first, and reject output that does not fit.

### The ontology as a shared interface
**The model:** Independent specialists cooperate without knowing each other if they read and write one vocabulary about the same entities.
**How to apply it:** Before adding an agent or tool, check whether its findings can be expressed as facts about entities the graph already defines.

### Propose with evidence
**The model:** An automated analysis should return hypotheses with the evidence and confidence that produced them.
**How to apply it:** Store each conclusion beside its source records, and treat low-confidence results as leads.

## 🏛️ For Kenji
This is your interpretation, not the author's. For a Staff architect working in AI governance, the article's lesson is that agents are easier to govern when vocabularies and output contracts are defined before agents act, and when humans approve changes. The same pattern applies wherever several systems describe one entity under different names. The question it raises for your work: where in your current landscape would one validated catalog of entities pay off first, and which team would own its contract?

## 📚 Reading plan
### From the article
- [Netflix's Unified Data Architecture (UDA)](https://netflixtechblog.com/uda-unified-data-architecture-6a6aee261d8d) — the domain-modelling context for Upper and the planned integration.
- [RDF](https://www.w3.org/RDF/) — the data model behind every triple in the graph.
- [OWL](https://www.w3.org/2001/sw/wiki/OWL) — how the ontology's types and relationships are defined.
- [SHACL](https://www.w3.org/TR/shacl/) — the validation layer that gates what enters the graph.
- [SPARQL](https://www.w3.org/TR/sparql11-query/) — the query language behind the one-query investigations.
- [redb](https://www.redb.org/) — the embedded store under QuipuDB.
- [Atlas](https://github.com/Netflix/atlas) — the telemetry platform whose time series the graph draws on.
- [incident.io](http://incident.io) — the source of severity and responder data in the article.
### To go further
- Knowledge graphs and the RDF/SPARQL stack — to understand triple stores before building one.
- SHACL validation of graph data — to see how shape constraints enforce a contract at ingestion.
- Ontology engineering as code — to learn how to version and review a shared vocabulary.
- Observability fundamentals: metrics, logs and distributed traces — to ground the MELT discussion.
- Human-in-the-loop review for agent-proposed changes — to design the approval step the authors recommend.

## 🔗 Concepts
- [Knowledge graph](/concepts/data/knowledge-graph.md)
- [Ontology](/concepts/data/ontology.md)
- [Data model (relational, document, graph)](/concepts/data/data-model.md)
- [Semantic layer](/concepts/data/semantic-layer.md)
- [Observability (logs, metrics, traces)](/concepts/cloud-infra/observability.md)
- [AI agent](/concepts/ai-ml/ai-agent.md)
- [Multi-agent orchestration](/concepts/ai-ml/multi-agent-orchestration.md)
- [Structured decision model](/concepts/ai-ml/structured-decision-model.md)
- [Hallucination](/concepts/ai-ml/hallucination.md)
- [Human-in-the-loop](/concepts/ai-ml/human-in-the-loop.md)
- [Performance regression](/concepts/software-engineering/performance-regression.md)
- [RDF triple](/concepts/data/rdf-triple.md)
- [ETL / ELT and data pipeline](/concepts/data/etl-elt-pipeline.md)
- [Load shedding](/concepts/backend-systems/load-shedding.md)
