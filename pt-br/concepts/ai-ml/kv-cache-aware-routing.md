---
type: Concept
title: Roteamento ciente do KV cache
description: Rotear uma requisição para a GPU que já guarda o maior prefixo em cache correspondente aos seus tokens, evitando
  o trabalho de prefill desse prefixo.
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
lang: pt-br
translation_of: /concepts/ai-ml/kv-cache-aware-routing.md
---

# Roteamento ciente do KV cache

**Definição.** Rotear uma requisição para a GPU que já guarda o maior prefixo em cache correspondente aos seus tokens, evitando o trabalho de prefill desse prefixo.

Domínio: [ai-ml](/pt-br/domains/ai-ml.md). Da execução diária de 2026-12-29; rascunho, aguardando Kenji.

## Notas
- [Além do prefill-decode: escalando LLMs multimodais de pesos abertos com desagregação TEPD](/pt-br/notes/ai-ml/2026-12-29-beyond-prefill-decode-scaling-open-weight-multimodal-llms-wi.md)
