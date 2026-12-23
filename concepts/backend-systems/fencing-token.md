---
type: Concept
title: Fencing token
description: A number that only ever increases and is attached to each request, so a storage system can refuse requests from
  an older holder of a lock or role that has since been replaced.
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
---

# Fencing token

**Definition.** A number that only ever increases and is attached to each request, so a storage system can refuse requests from an older holder of a lock or role that has since been replaced.

Domain: [backend-systems](/domains/backend-systems.md). From the daily run on 2026-12-23; draft, waiting for Kenji.

## Notes
- [How we swap the Paxos quorum behind every Lakebase Postgres commit](/notes/backend-systems/2026-12-23-how-we-swap-the-paxos-quorum-behind-every-lakebase-postgres.md)
