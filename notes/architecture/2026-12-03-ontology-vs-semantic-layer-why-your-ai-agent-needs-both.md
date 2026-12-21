---
type: Article Summary
title: 'Ontology vs. Semantic Layer: Why Your AI Agent Needs Both'
description: Semantic layers fix metric definitions, ontologies supply business meaning and reasoning, and production AI agents
  need both built in order.
resource: https://medium.com/oceanbase-database/ontology-vs-semantic-layer-why-your-ai-agent-needs-both-a2e24c8060a1
tags:
- architecture
- data-architecture
- ontology
- knowledge-graph
- metadata-catalog
- data-governance-quality
- model-context-protocol
- hallucination
- context-engineering
- rag
- semantic-layer
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-03T06:47:00-03:00'
sources:
- resource: https://medium.com/oceanbase-database/ontology-vs-semantic-layer-why-your-ai-agent-needs-both-a2e24c8060a1
  title: 'Ontology vs. Semantic Layer: Why Your AI Agent Needs Both'
  author: Jiannan Ji (OceanBase)
status: stable
source_url: https://medium.com/oceanbase-database/ontology-vs-semantic-layer-why-your-ai-agent-needs-both-a2e24c8060a1
source: Medium save
source_type: medium
published: '2026-08-14'
domain: architecture
subdomain: data-architecture
concepts:
- ontology
- knowledge-graph
- metadata-catalog
- data-governance-quality
- model-context-protocol
- hallucination
- context-engineering
- rag
- semantic-layer
- ai-agent
- blast-radius
selected_by: medium (PC run)
content: member-session
complete: 'yes'
notion_url: https://app.notion.com/p/42bbaf74172d81d79dfdf45a0712a7bf
foundation_candidates:
- semantic layer
- ontology
- context layer
---

## 🎯 Core thesis
An [AI agent](/concepts/ai-ml/ai-agent.md) gives trustworthy answers over enterprise data only when a semantic layer fixes how metrics are calculated and an ontology fixes what business concepts mean, and teams build them in a deliberate order.

## 🧭 Why the author wrote it
The OceanBase team shipped DataPilot and kept seeing one metric return different values depending on who asked, while agents guessed or picked the first definition they found. If the thesis holds, the context layer between raw data and the agent is the main lever for trust, more than the choice of model.

## One Metric, Three Numbers
The article opens with a revenue example: Finance reports 10.2M, Marketing 10.4M, and the Slack AI assistant $9.8M. People used to settle this in a meeting, but an agent does not ask colleagues how a metric is defined. Faced with a cryptic column such as rev_ttm_adj_v2, it either invents an answer or takes the first definition it finds. The author cites a figure of roughly 40% lower hallucination rates when modeled domain knowledge is injected into retrieval, but only when that knowledge is modeled somewhere rather than held in people's heads. That is why the team treats the context layer as a first-class part of its AI database architecture: storage and agent capability do not help if raw tables and SQL sit in between.

### Hallucination
In the article's usage, a hallucination is a confident, plausible answer that is wrong. The model is not failing to reason here; it lacks the business definitions it needs to check a column's meaning, so it fills the gap with a guess. The author's point is that more capability does not fix this, because the missing piece is modeled meaning rather than model quality. The 40% figure is the article's own claim and is not sourced in the text.

> ❌ **Anti-pattern — Raw tables plus SQL as the agent's interface:** the agent receives ungoverned tables and must guess what each column means. **Why people do it:** the article implies it is the fastest route to a working demo, since definitions are never written down. **Consequence:** the business stops trusting the output. **Fix:** model the definitions and serve them through a context layer.

## The Context Layer
The author defines the context layer as the thing that wraps semantic definitions, domain knowledge, lineage, governance policy, quality signals and certification status behind one interface that humans and agents can both query. It is not a product name. Ontologies and semantic layers are its two load-bearing parts, and they solve different problems. The article warns that teams which build them in the wrong order get AI projects that demo well but never reach production.

### Context layer
Think of the context layer as the governed middle tier between data and agent. It gives the agent what the business means and how it is defined, plus signals about whether the data can be trusted and who may see it. The article treats it as infrastructure, not as documentation. Its value shows up when agents query it instead of the raw tables.

## The Division of Labor, in One Sentence
The article sums up the split in two questions: a semantic layer answers "what is our revenue?", and an ontology answers "what is a customer?"

### Semantic layer
The semantic layer owns metrics. It defines how revenue, MAU and LTV are calculated, which tables to join and which filters apply, so that every team and tool computes them the same way.

### Ontology
The ontology owns meaning. It says what a customer is, how a customer relates to an order, which rules make a customer Platinum, and whether a machine can derive new conclusions from facts it already holds.

## Ontology: Concepts, Relationships, and Reasoning
The article gives the textbook definition, an explicit formal specification of a shared conceptualization, and breaks it into three parts: classes (the kinds of things, such as Customer or Order), properties and relationships (how they connect), and axioms and rules (the constraints, such as every order containing at least one product).

### Ontology reasoning
Because ontologies are written in W3C standards such as RDF and OWL, a machine can reason over them. The article's example: if a Platinum customer is defined as one with annual revenue above 1M, and a fact says Acme's revenue is 2M, the engine concludes that Acme is Platinum without any if-else written by a person. Semantic layers and BI tools execute pre-defined calculations but never derive a fact nobody defined.

### Cross-system vocabulary
An ontology also reconciles names across systems. CRM says Customer, ERP says Client and Finance says Account, and the ontology points all three at the same business object. An agent grounded this way walks a connected graph rather than guessing across unrelated tables. The article names SNOMED CT in healthcare and FIBO in financial services as canonical examples, and says that in regulated domains a formal ontology is effectively table stakes.

> ❌ **Anti-pattern — Assuming a full enterprise ontology is the entry point:** the article's own description of the Palantir model shows a heavy build. **Why people do it:** the ontology category is well known and the result is impressive. **Consequence:** the article reports six to eighteen months for a full build, with forward-deployed engineers, hand modeling and scarce formal-logic skills. **Fix:** start with a smaller model and grow it, as the article recommends later.

## Semantic Layer: Metrics, Logic, and Numbers That Agree
The author traces the semantic layer to Business Objects' "Universe" in the 1990s, which hid complex schemas behind business language. The problem is unchanged: teams compute revenue differently and trust erodes. What has changed is the [blast radius](/concepts/software-engineering/blast-radius.md), since inconsistent definitions now feed AI-generated numbers into decision reports.

### Semantic layer components
The article describes four parts. A metadata repository maps cryptic names such as mrr_calc_v3 to business terms such as monthly recurring revenue. A business logic engine holds each formula once and reuses it. Query translation generates the joins and filters. Access control applies row- and column-level permissions consistently.

### Metric definitions as code
dbt Semantic Layer with MetricFlow keeps metrics in version-controlled YAML and compiles them to several SQL dialects. The article also notes that Snowflake, Salesforce, dbt Labs and BlackRock launched OSI (Open Semantic Interchange) in September 2025, and that v1.0 of this vendor-neutral standard for exchanging semantic metadata shipped in January 2026. Other products named as converging on the same idea are LookML, DAX, Cube, AtScale, Snowflake Semantic Views and Databricks Metric Views.

### The semantic layer's ceiling
The semantic layer can say exactly how revenue is calculated. It cannot say how a customer relates to a market or a regulation, or whether an account should be flagged under domain rules. The author paraphrases Jessica Talisman: the semantic layer is for lookup, and the ontology is for context and reasoning.

## What Breaks When You Only Build One
The article gives two failure modes.

### Semantic layer only
The result is accurate but shallow. It can name the best channel by GMV last month, but it cannot explain why that channel declined or whether to add spend, because it has no model of how channels, spend strategy and customer profiles relate.

> ❌ **Anti-pattern — Building only the semantic layer:** precise metrics with no model of the relationships behind them. **Why people do it:** metrics are the first thing BI teams need, so it is the obvious first build. **Consequence:** answers stop at the numbers. **Fix:** add an ontology for the relationships once agents must explain or act.

### Ontology only
The result is fluent about concepts but unreliable on numbers. The system can confirm that Acme is Platinum, yet asked for Acme's revenue last month it returns three answers, because nothing says which fact table to query or how to aggregate.

The article cites Gartner's expectation that more than 40% of agentic AI projects will be cancelled by the end of 2027, citing cost, unclear value and inadequate controls. It also cites a survey of 248 data management leaders in which 63% lacked the practices needed to support AI. The author argues most of these failures are about missing semantic grounding, not the wrong model. Forecasts run the other way too: Gartner's 2026 summit projected that universal semantic layers will be critical infrastructure by 2030, and Futurum expects adoption to rise from 16% in 2026 to 30% by 2031. Microsoft Fabric IQ is previewing native ontology support, and [Timbr.ai](http://Timbr.ai) markets "semantic layers with reasoning". The author sees the two approaches merging.

## Where Knowledge Graphs and Taxonomies Fit
A knowledge graph holds the instances, such as actual customers and orders as nodes. The ontology is the schema and the graph is the data. When an agent walks relationships at runtime, it is walking the graph.

### Knowledge graph
The article's distinction is between schema and data. The ontology says what kinds of things may relate and how; the knowledge graph holds the particular things and links.

### Taxonomy
A taxonomy is an ontology with the hard parts removed: parent-child hierarchies, no reasoning and no lateral relationships. Product catalogs, data-domain classification and PII tagging are good starting points. The article says you move to a full ontology once an agent must reason across categories, for example whether downgrading category A affects category B's inventory.

## Putting It Together
The author splits the context layer in two. Data context (ontology, semantic layer, knowledge graph, lineage, quality scores, access policy) tells the AI what kind of business it is operating in. Application context (user preferences, conversation history, domain documents and retrieved facts, which the author calls memory plus RAG) tells the AI who it is talking to.

### Model Context Protocol
The article traces one question through four stages: the ontology defines revenue recognition and its rules; the semantic layer computes it; the knowledge graph links it to metrics, lineage and consumers; and MCP delivers that context to the agent at inference time. The author's conclusion is that MCP solves delivery but not content. Hand an agent ungoverned tables and SQL, and the protocol carries a hallucination faithfully.

### Retrieval-augmented generation (memory plus RAG)
In the article's split, retrieved facts and memory belong to application context, not data context. They tell the agent about the user and the conversation, while the data layers tell it about the business.

## What We Built: OceanBase OSI
The team unified metrics, definitions, raw data, the context graph and the ontology into one open semantic stack, OceanBase OSI (Open Semantic Interchange). It has three layers.

### Semantic layer (bottom)
This layer holds metric definitions, calculation rules and mappings from dimensions to data. It is built on the Ant-OSI standard, compatible with industry OSI, and the article says it runs in production at Ant Group.

### Context graph (middle)
Metrics, objects, events, lineage and consumers are linked as a network. The article claims an LLM reasoning over this graph does measurably better than one reading table schemas or YAML alone. No figure is given for that claim.

### Ontology layer (top)
Business semantics are aligned with database semantics. Workspace-local terms and enterprise-wide concepts stay linked while each evolves on its own schedule.

### Semantic as code
The guiding principle is to define semantics once and let BI render dashboards, agents generate SQL and governance tools trace lineage against that single definition, with no separate semantics for BI, AI and governance.

### NL-to-SQL accuracy
The article says DataPilot's natural-language-to-data accuracy came out well ahead of the alternatives across customer POCs in several industries. It argues the differentiator is the quality of semantic context, since all systems use the same frontier LLMs. The article gives no benchmark figures for the comparison.

🔎 Added context: the comparison is the vendor's own account from its customer POCs, so it has not been independently verified.

## Where to Start
The article gives conditions for each starting point. Begin with the semantic layer if teams disagree on terms such as revenue or active user, if you are building chat-with-data analytics, or if your data stack is already centralized and you want returns in two to six months. Begin with the ontology if you work in finance, healthcare or government under strict compliance, if your AI must reason across domains such as customer, product and regulation, if one concept has different names in half a dozen systems, or if you need automated classification or rule-based anomaly detection.

### Pragmatic sequence
For most enterprises the article recommends four steps: build the semantic layer first so BI and AI read the same definitions; keep the ontology light as a business glossary rather than a full OWL effort; add governance signals such as lineage, quality scores, ownership and certification; and expose everything to agents over MCP.

### Glossary as the starting ontology
The article's advice is to grow from a glossary into a formal ontology, which it calls far more realistic than landing the whole thing in one jump. It also states that dbt will not give you an ontology, and that a Palantir-style ontology does not fit every team.

> ❌ **Anti-pattern — Landing the full ontology in one jump:** trying to build a formal ontology for the whole enterprise at once. **Why people do it:** the full model looks like the complete answer. **Consequence:** the article's view is that this path is unrealistic compared with growing from a glossary. **Fix:** start with a business glossary and grow it domain by domain.

## What's Next
In the short term, the OSI semantic layer rolls out to every DataPilot workspace, with metrics managed centrally in Ant-OSI format and terms, metrics and dimensions made discoverable and searchable.

In the medium term, the OSI ontology layer hardens. Glossaries, category hierarchies and entity relationships ship first as a productized taxonomy, then gain cross-system alignment and basic reasoning, domain by domain rather than top-down.

### Local and global definitions
The long-term question is what happens when domains that modeled their semantics independently need to merge. The article says the OSI context graph exists to reconcile those conflicts and to keep the link between local and global definitions evolvable.

## 🧠 Mental models
### Division of labor
**The model:** the semantic layer answers "what is the number?" and the ontology answers "what is this thing?". They are different questions and need different tools.
**How to apply it:** when a question is about calculation, look to the semantic layer. When it is about meaning or derivation, look to the ontology.

### Lookup versus reasoning
**The model:** a semantic layer serves lookup, while an ontology serves context and reasoning, as the author paraphrases Jessica Talisman.
**How to apply it:** before adding reasoning features, check whether the agent's failure is a missing calculation (a lookup problem) or a missing relationship (a reasoning problem).

### Taxonomy as a truncated ontology
**The model:** a taxonomy is an ontology with reasoning, lateral relationships and rules removed.
**How to apply it:** start classification work with a taxonomy and promote it to an ontology only when an agent must reason across categories.

### Data context and application context
**The model:** data context tells the AI what business it operates in, and application context tells it who it is talking to.
**How to apply it:** when designing the context layer, keep the two halves separate, so business definitions are not mixed with per-user memory.

## 🔑 Key takeaways
- The same metric gave three answers in the article's example (10.2M, 10.4M and $9.8M), and an agent has no meeting to settle the disagreement.
- Modeled domain knowledge in retrieval is the article's stated remedy for hallucination, with a cited reduction of around 40%.
- The semantic layer computes metrics and the ontology derives facts; a semantic layer alone cannot conclude that a customer is Platinum.
- A full Palantir-style ontology takes six to eighteen months to build, which is why the article recommends a glossary first.
- For most enterprises the article's order is semantic layer, light ontology, governance signals, then MCP exposure.
- MCP delivers context but does not create it; ungoverned tables passed through MCP still carry hallucinations.

## 🏗️ Architecture lens
| Aspect | In this article |
|---|---|
| TOGAF domains | Data (strongest: semantic layer, ontology, knowledge graph, lineage, access policy); Application (DataPilot, the OSI product, BI tools, agents, MCP delivery); Business (definitions of revenue, customer and Platinum). Technology only lightly, through MCP delivery. |
| Scope | Enterprise for metric consistency across teams and tools; the ontology grows domain by domain. Enterprise is the best fit for the metric layer, since the article's aim is one definition for every consumer. |
| Stakeholders and concerns | Finance, Marketing and AI assistant users who need matching numbers; data platform owners who maintain definitions; compliance teams in finance, healthcare and government; agent builders who need grounded context. |
| Frameworks and notations | None from TOGAF, ArchiMate, BPMN, BIZBOK or C4 named. The article names OSI, dbt MetricFlow, LookML, RDF, OWL, SNOMED CT, FIBO and MCP. |

### Decisions and trade-offs
- **Semantic layer first or ontology first:** the article recommends the semantic layer first for most enterprises, to get returns in two to six months. The cost is that relationship-based reasoning waits. Ontology first is justified in regulated domains, at the cost of a six to eighteen month build.
- **Full ontology or glossary to start:** the article recommends a glossary, which costs some reasoning capability in the short term.
- **Domain-by-domain or top-down ontology growth:** the article chooses domain by domain. The cost, which it addresses in the long-term section, is conflict when independently modeled domains later merge.
- **Open standard compatibility (OSI, Ant-OSI):** the team builds on an open, vendor-neutral standard. The article does not discuss the cost.
- **MCP for delivery at inference time:** the team delivers context through MCP. The article does not discuss the cost.

### Foundations it rests on
- [Data Architecture](/foundations/data-architecture.md) — the article's data context (ontology, semantic layer, lineage, access policy) is a data-architecture concern, which matches the working definition closely.
- [Enterprise Architecture](/foundations/enterprise-architecture.md) — the article's aim of one metric definition across every team and tool is enterprise-scope alignment, though the article does not use the term.
- [Architecture Domain](/foundations/architecture-domain.md) — the article covers the data and application domains in the TOGAF sense, and touches the business domain through definitions.
- [Business Architecture](/foundations/business-architecture.md) — the article uses business definitions (what a customer is, what Platinum means), which stretches this foundation beyond capabilities toward business meaning, a point the article does not frame in TOGAF terms.

## 🏛️ For Kenji
Your AI governance background and your architecture work both meet here: metric definitions, lineage and certification are governance artifacts that the semantic layer makes operational, and the choice of which layer to build first is a data-architecture decision. The article's sequencing advice (metrics first, glossary before ontology) could be a useful argument for staged roadmaps in your MBA architecture work. This is your interpretation, not the author's. Question: when Finance and Marketing disagree on revenue, who should own the resolution, and is that a governance decision or an architecture one?

## 📚 Reading plan
### From the article
- [Timbr.ai](http://Timbr.ai) — the vendor's claim that semantic layers now include reasoning, useful as a contrast with the article's argument that reasoning needs an ontology.
### To go further
- dbt Semantic Layer and MetricFlow — the most concrete example of metric definitions kept as version-controlled code.
- OSI (Open Semantic Interchange) standard — the vendor-neutral format for exchanging semantic metadata, and the basis of the article's Ant-OSI approach.
- W3C RDF and OWL — the standards that let machines reason over an ontology, to see what the article's inference example depends on.
- SNOMED CT and FIBO — the healthcare and financial ontologies the article cites as canonical examples.
- Jessica Talisman's writing in Metadata Weekly — the source of the lookup-versus-reasoning distinction the article paraphrases.

## Concepts
- [ontology](/concepts/data/ontology.md)
- [knowledge-graph](/concepts/data/knowledge-graph.md)
- [metadata-catalog](/concepts/data/metadata-catalog.md)
- [data-governance-quality](/concepts/data/data-governance-quality.md)
- [model-context-protocol](/concepts/ai-ml/model-context-protocol.md)
- [hallucination](/concepts/ai-ml/hallucination.md)
- [context-engineering](/concepts/ai-ml/context-engineering.md)
- [rag](/concepts/ai-ml/rag.md)
- [semantic-layer](/concepts/data/semantic-layer.md)
- [AI agent](/concepts/ai-ml/ai-agent.md)

## 🔗 Concepts
- [Blast radius](/concepts/software-engineering/blast-radius.md)
