---
type: Concept
title: Bulkhead
description: An isolation pattern that gives each workload its own resource pool, so a failure or overload in one cannot drain
  the others.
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
---

# Bulkhead

**Definition.** An isolation pattern that gives each workload its own resource pool, so a failure or overload in one cannot drain the others.

Domain: [backend-systems](/domains/backend-systems.md). From the daily run on 2026-12-30; draft, waiting for Kenji.

## Relations
- **mitigates** [cascading-failure](/concepts/backend-systems/cascading-failure.md)

## Notes
- [How a shared merchant data service can degrade gracefully](/notes/backend-systems/2026-12-30-how-a-shared-merchant-data-service-can-degrade-gracefully.md)
