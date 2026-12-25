---
type: Concept
title: Validação fail-open
description: Aceitar entradas cujo resultado de validação é desconhecido (por exemplo, rotas sem um registro assinado utilizável), para que uma falha do validador não se torne uma indisponibilidade.
tags:
- backend-systems
- reliability
domain: backend-systems
subdomain: reliability
also_in: []
relations:
- type: mitigates
  target: /concepts/backend-systems/correlated-failure.md
status: draft
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-25T06:47:00-03:00'
sources:
- title: Observing BGP during an RPKI outage
  resource: https://blog.cloudflare.com/bgp-during-rpki-outage
  kind: article
lang: pt-br
translation_of: /concepts/backend-systems/fail-open-validation.md
---

# Validação fail-open

**Definição.** Aceitar entradas cujo resultado de validação é desconhecido (por exemplo, rotas sem um registro assinado utilizável), para que uma falha do validador não se torne uma indisponibilidade.

Domínio: [backend-systems](/pt-br/domains/backend-systems.md). Da execução diária de 2026-12-25; rascunho, aguardando o Kenji.

## Relações
- mitiga [Falha correlacionada](/pt-br/concepts/backend-systems/correlated-failure.md)

## Notas
- [Observando BGP durante uma interrupção do RPKI](/pt-br/notes/cloud-infra/2026-12-25-observing-bgp-during-an-rpki-outage.md)
