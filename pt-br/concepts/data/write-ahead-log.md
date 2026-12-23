---
type: Concept
title: Log de escrita antecipada (write-ahead log)
description: Um log somente de acréscimo onde cada alteração é registrada antes de ser aplicada aos dados, para que o banco possa ser recuperado ou reconstruído a partir dele após uma falha.
tags:
- data
- databases
domain: data
subdomain: databases
also_in:
- backend-systems/distributed-systems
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
translation_of: /concepts/data/write-ahead-log.md
---

# Log de escrita antecipada (write-ahead log)

**Definição.** Um log somente de acréscimo onde cada alteração é registrada antes de ser aplicada aos dados, para que o banco possa ser recuperado ou reconstruído a partir dele após uma falha.

Domínio: [data](/pt-br/domains/data.md). Da execução diária de 2026-12-23; rascunho, aguardando Kenji.

## Notas
- [Como trocamos o quórum Paxos por trás de cada commit do Lakebase Postgres](/pt-br/notes/backend-systems/2026-12-23-how-we-swap-the-paxos-quorum-behind-every-lakebase-postgres.md)
