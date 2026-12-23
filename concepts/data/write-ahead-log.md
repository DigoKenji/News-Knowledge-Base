---
type: Concept
title: Write-ahead log
description: An append-only log where every change is written down before it is applied to the data, so the database can be
  recovered or rebuilt from it after a crash.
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
---

# Write-ahead log

**Definition.** An append-only log where every change is written down before it is applied to the data, so the database can be recovered or rebuilt from it after a crash.

Domain: [data](/domains/data.md). From the daily run on 2026-12-23; draft, waiting for Kenji.

## Notes
- [How we swap the Paxos quorum behind every Lakebase Postgres commit](/notes/backend-systems/2026-12-23-how-we-swap-the-paxos-quorum-behind-every-lakebase-postgres.md)
