---
type: Article Summary
title: DoorDash Cuts LLM Search Costs by 98% by Decoupling Retrieval from Reasoning
description: Decoupling search retrieval from model reasoning lets teams swap providers and cut search costs over 98% with
  comparable accuracy.
resource: https://www.infoq.com/news/2026/11/doordash-decoupled-search/
tags:
- ai-ml
- ai-gateway
- model-context-protocol
- rag
- semantic-search
- embedding
- caching
- latency-throughput
- fault-tolerance
- model-evaluation
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-01T06:47:00-03:00'
sources:
- resource: https://www.infoq.com/news/2026/11/doordash-decoupled-search/
  title: DoorDash Cuts LLM Search Costs by 98% by Decoupling Retrieval from Reasoning
  author: Leela Kumili
status: stable
source_url: https://www.infoq.com/news/2026/11/doordash-decoupled-search/
source: InfoQ
source_type: blog
published: '2026-11-30'
domain: ai-ml
concepts:
- ai-gateway
- model-context-protocol
- rag
- semantic-search
- embedding
- caching
- latency-throughput
- fault-tolerance
- model-evaluation
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/429baf74172d81eebc5aebcced2a6bac
---

## 🎯 Core thesis
Separating search retrieval from model reasoning lets DoorDash swap search providers independently and cut search-provider costs by more than 98% at comparable accuracy.

## 🧭 Why the author wrote it
DoorDash's LLM-powered query understanding relied on native search, which ties retrieval to one model provider's API. If retrieval sits behind a separate, shared gateway, the team gets provider choice, result reuse, retrieval-depth control and cost visibility, and the search bill falls sharply.

## The decoupling move
### Decoupled Search Grounding (DSG)
DSG is an MCP-compatible gateway that separates evidence retrieval from model reasoning. Applications ask the gateway for evidence, and the model reasons over that evidence, so the search provider can change without changing the model. The article says this lets applications switch search providers independently of the underlying model.
> 🔎 Added context: Grounding means supplying a model with retrieved evidence so its answer rests on sources it can point to. The article uses the term in the gateway's name.

### Native search integration
Native search bundles retrieval into the model provider's API. The article names four costs of that: limited provider choice, result reuse, retrieval-depth controls and cost visibility. DSG exposes the same capabilities through a shared interface instead.

> ❌ **Anti-pattern — per-agent search integration:** each agent embeds its own search integration in its own code, as native search does. **Why people do it:** the article does not say. **Consequence:** provider choice, result reuse, depth control and cost visibility are locked to one vendor. **Fix:** move retrieval behind one shared gateway interface, as DSG does.

## Providers and normalized evidence
### Provider support and normalization
DSG supports Serper, Bright Data, Firecrawl, Exa and Tavily, plus native search from OpenAI and Anthropic. It normalizes each provider's response into one format of titles, URLs and content snippets. Retrieved evidence therefore stays separate from model-generated responses.

Pratik Dhanave, an AI Architect at ClearRoute, argues that reasoning models and retrieval infrastructure evolve at different speeds. Decoupling them turns grounding into a reusable, observable platform capability rather than a vendor-controlled feature. Jean-Pierre Palomba-Marin, a Consultant Analyst, credits interchangeable providers, semantic [caching](/concepts/backend-systems/caching.md) and configurable retrieval with better cost, latency and reliability.

The article includes a figure comparing native search with DSG's decoupled design; the figure is not reproduced here.

## Request lifecycle and caching
### Exact and semantic caching
Each request passes through query normalization, an exact cache lookup and a semantic cache lookup, then provider routing. Exact caching reuses identical queries. Semantic caching finds similar queries, and external searches happen only on cache misses. Provider-specific caches use configurable time-to-live settings.
> 🔎 Added context: An [embedding](/concepts/ai-ml/embedding.md) is a vector of numbers that represents a query's meaning, so similar queries sit close together. Semantic caching compares these vectors instead of the raw text.

### Failover and provider adapters
If a provider fails or times out, the gateway tries another configured provider. YAML-based adapters let teams onboard HTTP search providers without changing application code. Telemetry tracks provider selection, cache outcomes, retrieval depth, latency and cost. Evidence returns through structured tool responses, which reduce search-induced verbosity and preserve strict output formats such as JSON or Boolean values.

## Evaluation: accuracy and cost
### Benchmark design
DoorDash tested DSG across five models, three public question-answering benchmarks and its production query intent understanding (QIU) workload. On 7,988 general retail queries, DSG with Gemini Flash and Serper reached 93.90% accuracy, against 93.40% for native Google search grounding. On 2,335 synthetic long-tail queries, accuracy was 87.79%, against 87.62% for native search.

### Search-provider cost
Search-provider costs fell from $7.90 to $0.11 per 1,000 retail queries. Long-tail queries fell from $10.37 to $0.146. These figures exclude model inference costs, so the total saving is smaller than the search-only figure.

## Warm cache and retrieval depth
### Warm-cache performance
In a warm-cache evaluation, the hit rate rose from 6.2% to 99.4%. Average latency fell from 4,570 to 1,465 milliseconds, and search costs dropped to $0.0045 per 1,000 queries.

### Retrieval depth
Increasing retrieval from two to six results improved SimpleQA accuracy from 78.7% to 84.9%. The article reports diminishing gains beyond six results.

## Limits and next steps
### FreshQA and native search
Native search performed better on FreshQA, a benchmark of freshness-sensitive questions. The team also names multi-hop reasoning and third-party provider reliability as open challenges. Planned work includes adaptive provider routing, contract-aware output validation and iterative retrieval for workloads that need evidence from several sources.

## 🧠 Mental models
### Separate what changes at different speeds
**The model:** Reasoning models and retrieval infrastructure change on different cycles, so coupling them forces both to move together. Dhanave's point is that retrieval then becomes a platform capability.
**How to apply it:** Put retrieval behind a stable interface so the model and the search provider can each be replaced on their own schedule.

### Evidence kept apart from generation
**The model:** Retrieved evidence is a normalized artifact, separate from the model's own text. The article uses that separation for caching, telemetry and output formatting.
**How to apply it:** Normalize every provider to one schema (title, URL, snippet) and return it as a structured tool response.

## 🔑 Key takeaways
- Decoupling retrieval from reasoning let DoorDash change search providers without changing the model.
- Search-provider cost fell from $7.90 to $0.11 per 1,000 retail queries, excluding model inference.
- Accuracy stayed comparable: 93.90% against 93.40% on retail queries, and 87.79% against 87.62% on long-tail queries.
- Exact and semantic caching, with search only on misses, raised the warm-cache hit rate from 6.2% to 99.4%.
- Retrieval depth helped up to six results (SimpleQA 78.7% to 84.9%), with diminishing gains after that.
- Native search still wins on freshness-sensitive questions (FreshQA).
- Multi-hop reasoning and third-party provider reliability remain open problems.

## 🏛️ For Kenji
> 🔎 This is your interpretation, not the author's. A grounding layer like DSG is a platform decision: it puts provider choice, caching, telemetry and cost in one place instead of inside each agent. The question it raises for you is which freshness and accuracy checks you would require before a shared semantic cache serves answers across providers with different update rates.

## 📚 Reading plan
### From the article
- [DoorDash blog post](https://careersatdoordash.com/blog/how-doordash-reduced-llm-search-costs-by-98-without-losing-accuracy/) — the primary source, with the full evaluation and the architecture figures.
- [FreshQA](https://aclanthology.org/2024.findings-acl.813/) — the benchmark where native search won; read it before trusting freshness claims.
- [Anthropic web search tool](https://docs.anthropic.com/en/docs/agents-and-tools/tool-use/web-search-tool) — the native option DSG wraps as one provider among several.
### To go further
- [Model Context Protocol (MCP)](/concepts/ai-ml/model-context-protocol.md) — the interface standard DSG is compatible with.
- Semantic caching with embeddings — how similar queries are matched without exact text.
- [Retrieval-augmented generation](/concepts/ai-ml/rag.md) (RAG) — the broader pattern of answering from retrieved documents.

## 🔗 Concepts
- [AI gateway](/concepts/ai-ml/ai-gateway.md)
- [Model Context Protocol (MCP)](/concepts/ai-ml/model-context-protocol.md)
- [Retrieval-augmented generation](/concepts/ai-ml/rag.md)
- [Semantic search](/concepts/ai-ml/semantic-search.md)
- [Embedding](/concepts/ai-ml/embedding.md)
- [Caching](/concepts/backend-systems/caching.md)
- [Latency, throughput and tail latency](/concepts/backend-systems/latency-throughput.md)
- [Fault tolerance and redundancy](/concepts/backend-systems/fault-tolerance.md)
- [Model evaluation and metrics](/concepts/ai-ml/model-evaluation.md)
