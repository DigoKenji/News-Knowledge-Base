---
type: Concept
title: KV-cache-aware routing
description: Routing a request to the GPU that already holds the longest matching cached prefix of its tokens, so the prefill
  work for that prefix is skipped.
tags:
- ai-ml
- llm-engineering
domain: ai-ml
subdomain: llm-engineering
status: draft
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-29T06:47:00-03:00'
relations:
- type: uses
  target: kv-cache
sources:
- title: 'Beyond prefill-decode: scaling open-weight multimodal LLMs with TEPD disaggregation'
  resource: https://blog.cloudflare.com/tepd-disaggregation
  kind: article
---

# KV-cache-aware routing

**Definition.** Routing a request to the GPU that already holds the longest matching cached prefix of its tokens, so the prefill work for that prefix is skipped.

Domain: [ai-ml](/domains/ai-ml.md). From the daily run on 2026-12-29; draft, waiting for Kenji.

## Notes
- [Beyond prefill-decode: scaling open-weight multimodal LLMs with TEPD disaggregation](/notes/ai-ml/2026-12-29-beyond-prefill-decode-scaling-open-weight-multimodal-llms-wi.md)
