---
type: Article Summary
title: Netflix Builds Quasar to Measure the Blast Radius of Library API Changes
description: Netflix's Quasar maps library API changes to actual consumer repositories, but missing references never prove
  an API is unused.
resource: https://www.infoq.com/news/2026/11/netflix-quasar-api-impact
tags:
- software-engineering
- api-design
- api-versioning
- model-context-protocol
- ai-agent
- blast-radius
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-11-29T06:47:00-03:00'
sources:
- resource: https://www.infoq.com/news/2026/11/netflix-quasar-api-impact
  title: Netflix Builds Quasar to Measure the Blast Radius of Library API Changes
  author: Leela Kumili
status: stable
source_url: https://www.infoq.com/news/2026/11/netflix-quasar-api-impact
source: InfoQ
source_type: blog
published: '2026-11-27'
domain: software-engineering
concepts:
- api-design
- api-versioning
- model-context-protocol
- ai-agent
- blast-radius
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/427baf74172d81d5809bf7821891586e
---

## 🎯 Core thesis
Netflix's Quasar maps a proposed library API change to the repositories that actually call the changed symbols, because compatibility checks alone cannot show who is affected.

## 🧭 Why the author wrote it
The piece starts from a gap: compatibility tools can flag a removed method or a changed signature, but they do not say which applications call it. If the thesis holds, release decisions can rest on measured usage across many repositories, while the decision itself stays with the library producer.

## What Quasar is
> 🔎 Added context: The source has no subheadings, so the section titles in this note are mine. The article also includes two figures, an architecture diagram of the indexing and query workflow and an example impact report, which are not reproduced here.

Netflix built Quasar as an internal tool that identifies which repositories use specific library API symbols. Engineering teams use it to judge the downstream impact of a change before they release it. It combines semantic code indexing with API comparisons to find affected consumers, their dependency versions and the relevant call sites across repositories.

### Blast radius
The **blast radius** of a change is the set of consumers that break, or must migrate, if the change ships. Quasar's purpose is to measure that set before release instead of after an outage or a surprise migration request. The article frames the question as one of consumers, versions and call sites, not only of whether the API is compatible.

## Why compatibility checks fall short
The article argues that knowing a change is incompatible is only the first step. Three common sources of evidence each leave gaps.

### API compatibility checking
A compatibility tool compares two versions of an API and reports breaking differences, such as a removed method or a changed signature. It does not identify which applications call the broken method, so it answers "what changed" but not "who is hurt."

### Dependency graph versus text search
A dependency graph shows which libraries a project declares. It does not show which symbols the code uses. A text search finds names, but it can miss references that involve inheritance, overloads and generated code. Building every downstream consumer to validate a change is the thorough alternative, and the article notes that it is expensive.

> ❌ **Anti-pattern — Reading the dependency graph as a usage map:** Treating "project A depends on library L" as "project A calls the method being removed from L". **Why people do it:** The declaration is easy to query and looks like the answer. **Consequence:** Consumers that call a symbol through an unrelated path, or that never declare the dependency directly, are missed. **Fix:** Index actual symbol references, as Quasar does, and use declared dependencies only to narrow the search.

## How Quasar indexes and queries usage
### SCIP
**SCIP** (the SCIP Code Intelligence Protocol) is an open format for recording relationships in code, such as where a symbol is defined and where it is referenced. Language-specific indexers generate this data during CI builds, so the index reflects what the code does at each build. Quasar stores the results in Amazon S3 as Parquet files and queries them through Amazon Athena.

> 🔎 Added context: Parquet is a columnar file format that suits large analytical queries, and Athena is a managed SQL query service that reads files directly in S3.

### Pull request impact analysis
During pull request analysis, Quasar compares the API definitions at two commits and sorts symbols into added, removed or modified. It then queries the indexed references to find the affected repositories, the dependency versions that use each symbol, and the source locations. The article's example is the removal of a deprecated method, which affected **137 repositories across three library versions**.

## Where observed usage is blind
The article is explicit that an empty result is not proof. Quasar can only report references it has indexed, so it can miss consumers in several ways.

### Reflection and rarely executed code
Reflection, dynamic loading, stale indexes and incomplete coverage can keep Quasar from seeing every consumer. Antonio J. del Águila, founder of Knaisoma, raised a related point in a LinkedIn discussion: runtime usage data has a blind spot for reflection and for code on rare paths, such as a quarterly batch job whose calls may never appear in the sampled window.

> ❌ **Anti-pattern — Treating "no references found" as "unused":** Deleting an API because the index returns no consumers. **Why people do it:** A clean report looks like a green light. **Consequence:** A consumer on a reflective or rare path breaks after release. **Fix:** Treat the report as evidence, check the blind spots above, and make removal a separate decision.

> "Observed usage has a blind spot for reflection and for code on rare paths, like a quarterly batch job, since those calls may never show up in the window that was sampled." (Antonio J. del Águila)

### Runtime analysis as a complement
Roberto Pérez Alcolea, a member of Netflix's Java Platform Team and author of the original Netflix post, acknowledged these blind spots. He described ongoing work on runtime analysis to complement the static evidence.

> "Reflection and incomplete indexing remain blind spots, and we're also investing in runtime analysis to complement the static evidence. Together, those signals help inform removal decisions, without guaranteeing that an API is safe to delete."

## Fit with other tools and what comes next
Quasar does not replace existing tools. It complements Revapi for API compatibility analysis and Kythe for code navigation by connecting API changes with actual usage across repositories. SCIP-based usage queries cover Java, Go, Python, JavaScript/TypeScript and Rust. Compatibility analysis covers JVM APIs and Protobuf changes, traced through the generated Java code.

Netflix exposes the findings through REST, GraphQL and a Model Context Protocol server for developers and coding agents.

### Model Context Protocol (MCP)
**MCP** is an open protocol that lets AI applications connect to external tools and data through a common interface. In Quasar's case, the MCP server exposes impact findings to coding agents in the same way the REST and GraphQL interfaces expose them to people and services.

> 🔎 Added context: A protocol standardises the connection, so any compatible client can call the server without custom integration code.

### Agent-assisted consumer migration
Netflix plans to move impact analysis earlier, into the coding workflow. Agents would identify public API changes and retrieve consumer information before a pull request opens, which helps prepare migration changes. The article stresses that API and release decisions remain with the library producers.

## 🧠 Mental models
### Index the usage, not the declarations
**The model:** A dependency manifest records intent. Symbol references in the code record what actually happens.
**How to apply it:** Before a breaking change, query the indexed references for the exact symbols affected, and use manifests only to scope the search.

### Evidence, not verdict
**The model:** Impact analysis produces evidence that informs a decision. It does not certify that a change is safe.
**How to apply it:** Pair static usage data with the known blind spots, such as reflection and rare paths, and record who decided to remove the API and on what evidence.

## 🔑 Key takeaways
- A compatibility report says what changed. Quasar's purpose is to say which consumers that change affects.
- Quasar indexes symbol definitions and references in CI with SCIP, stores them as Parquet in S3 and queries them with Athena.
- During pull request analysis, the tool compares API definitions and returns affected repositories, dependency versions and source locations.
- The example of a deprecated method removal affected 137 repositories across three library versions.
- An absence of indexed references does not prove an API is unused, because reflection, dynamic loading, stale indexes and incomplete coverage hide consumers.
- Netflix pairs static evidence with planned runtime analysis, and the author stresses that removal decisions do not guarantee safety.
- The next step is to expose impact analysis to coding agents before pull requests open, while release decisions stay with library producers.

## 🏛️ For Kenji
Shared libraries are where an architect's API-change decisions get expensive, and Quasar shows the evidence base a release policy can require. Your interpretation, not the author's: a policy could require a static impact report for every breaking change, and a separate runtime check before any removal. The question it raises is which evidence threshold you would accept for deleting a public API when the blind spots cannot be closed.

## 📚 Reading plan
### From the article
- [Beyond API compatibility: building a tool to measure the blast radius of library changes](https://netflixtechblog.com/beyond-api-compatibility-building-a-tool-to-measure-the-blast-radius-of-library-changes-9474f2fd4f90) — the original Netflix post on Quasar, with the architecture and impact-report details.
- [SCIP Code Intelligence Protocol](https://scip-code.org/) — the index format Quasar relies on, to see what it records.
- [Revapi](https://revapi.org/) — the API compatibility analysis that Quasar complements.
- [Kythe](https://kythe.io/) — the code navigation system that Quasar complements.
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) — the protocol behind the agent interface.
### To go further
- Consumer-driven contract testing — a complementary way to learn which consumers depend on which behaviour.
- Semantic versioning and its limits for library producers — how version numbers communicate breaking changes.
- Static versus runtime analysis for dead-code detection — the trade-offs behind the blind spots the article describes.

## Concepts
- [API and API design](/concepts/architecture/api-design.md)
- [API versioning](/concepts/backend-systems/api-versioning.md)
- [Model Context Protocol (MCP)](/concepts/ai-ml/model-context-protocol.md)
- [AI agent](/concepts/ai-ml/ai-agent.md)
- [Blast radius](/concepts/software-engineering/blast-radius.md)
