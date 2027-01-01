---
type: Concept
title: Traffic drain
description: Temporarily routing requests away from chosen instances, usually unhealthy ones, so the remaining instances take
  the load.
tags:
- backend-systems
- reliability
domain: backend-systems
subdomain: reliability
status: draft
relations:
- type: uses
  target: /concepts/cloud-infra/service-mesh.md
generated:
  by: claude-haiku (Project_News daily run)
  at: '2027-01-01T06:47:00-03:00'
sources:
- title: How Uber Validates Failover Resilience In Production
  resource: https://www.uber.com/us/en/blog/validating-production-failovers
  kind: article
---

# Traffic drain

**Definition.** Temporarily routing requests away from chosen instances, usually unhealthy ones, so the remaining instances take the load.

Domain: [backend-systems](/domains/backend-systems.md). From the daily run on 2027-01-01; draft, waiting for Kenji.

## Relations
- **uses** [service-mesh](/concepts/cloud-infra/service-mesh.md)

## Notes
- [How Uber Validates Failover Resilience In Production](/notes/cloud-infra/2027-01-01-how-uber-validates-failover-resilience-in-production.md)
