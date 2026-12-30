---
type: Concept
title: Bulkhead
description: Padrão de isolamento que dá a cada carga de trabalho o seu próprio pool de recursos, para que uma falha ou sobrecarga em uma delas não esgote as demais.
tags:
- backend-systems
- reliability
domain: backend-systems
subdomain: reliability
status: draft
relations:
- type: mitigates
  target: /concepts/backend-systems/cascading-failure.md
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-30T06:47:00-03:00'
sources:
- title: How a shared merchant data service can degrade gracefully
  resource: https://engineering.grab.com/shared-merchant-data-service
  kind: article
lang: pt-br
translation_of: /concepts/backend-systems/bulkhead.md
---

# Bulkhead

**Definição.** Padrão de isolamento que dá a cada carga de trabalho o seu próprio pool de recursos, para que uma falha ou sobrecarga em uma delas não esgote as demais.

Domínio: [backend-systems](/pt-br/domains/backend-systems.md). Do ciclo diário de 2026-12-30; rascunho, aguardando o Kenji.

## Relações
- **mitiga** [cascading-failure](/pt-br/concepts/backend-systems/cascading-failure.md)

## Notas
- [How a shared merchant data service can degrade gracefully](/pt-br/notes/backend-systems/2026-12-30-how-a-shared-merchant-data-service-can-degrade-gracefully.md)
