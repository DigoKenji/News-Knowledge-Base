---
type: Concept
title: Fencing token
description: Um número que só cresce e é anexado a cada requisição, para que um sistema de armazenamento possa recusar requisições de um detentor mais antigo de uma trava (lock) ou papel que já foi substituído.
tags:
- backend-systems
- distributed-systems
domain: backend-systems
subdomain: distributed-systems
also_in: []
relations: []
status: draft
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-23T06:47:00-03:00'
sources:
- title: How we swap the Paxos quorum behind every Lakebase Postgres commit
  resource: https://www.databricks.com/blog/how-we-swap-paxos-quorum-behind-every-lakebase-postgres-commit
  kind: article
lang: pt-br
translation_of: /concepts/backend-systems/fencing-token.md
---

# Fencing token

**Definição.** Um número que só cresce e é anexado a cada requisição, para que um sistema de armazenamento possa recusar requisições de um detentor mais antigo de uma trava (lock) ou papel que já foi substituído.

Domínio: [backend-systems](/pt-br/domains/backend-systems.md). Da execução diária de 2026-12-23; rascunho, aguardando Kenji.

## Notas
- [Como trocamos o quórum Paxos por trás de cada commit do Lakebase Postgres](/pt-br/notes/backend-systems/2026-12-23-how-we-swap-the-paxos-quorum-behind-every-lakebase-postgres.md)
