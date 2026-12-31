---
type: Concept
title: "Outbox transacional"
description: "Salvar uma mudança de dados e o registro da sua mensagem pendente na mesma transação do banco, e depois fazer um worker separado entregar essa mensagem, para que a mudança e a mensagem não possam divergir."
tags:
- backend-systems
- messaging-and-workflows
domain: backend-systems
subdomain: messaging-and-workflows
status: draft
relations:
- type: uses
  target: /concepts/data/transactions-acid.md
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-31T06:47:00-03:00'
sources:
- title: The Different Database Shapes and Why They Exist
  resource: https://blog.bytebytego.com/p/the-different-database-shapes-and
  kind: article
lang: pt-br
translation_of: /concepts/backend-systems/transactional-outbox.md
---

# Outbox transacional

**Definição.** Salvar uma mudança de dados e o registro da sua mensagem pendente na mesma transação do banco, e depois fazer um worker separado entregar essa mensagem, para que a mudança e a mensagem não possam divergir.

Domínio: [backend-systems](/pt-br/domains/backend-systems.md). Da execução diária de 2026-12-31; rascunho, aguardando o Kenji.

## Relações
- **uses** [transactions-acid](/pt-br/concepts/data/transactions-acid.md)

## Notas
- [The Different Database Shapes and Why They Exist](/pt-br/notes/data/2026-12-31-the-different-database-shapes-and-why-they-exist.md)
