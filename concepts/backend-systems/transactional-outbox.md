---
type: Concept
title: Transactional outbox
description: Saving a data change and a record of its pending message in the same database transaction, then having a separate
  worker deliver that message, so the change and its message cannot diverge.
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
---

# Transactional outbox

**Definition.** Saving a data change and a record of its pending message in the same database transaction, then having a separate worker deliver that message, so the change and its message cannot diverge.

Domain: [backend-systems](/domains/backend-systems.md). From the daily run on 2026-12-31; draft, waiting for Kenji.

## Relations
- **uses** [transactions-acid](/concepts/data/transactions-acid.md)

## Notes
- [The Different Database Shapes and Why They Exist](/notes/data/2026-12-31-the-different-database-shapes-and-why-they-exist.md)
