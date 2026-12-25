---
type: Concept
title: Fail-open validation
description: Accepting input whose validation result is unknown (for example, routes without a usable signed record), so that
  a failure of the validator does not become an outage.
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
---

# Fail-open validation

**Definition.** Accepting input whose validation result is unknown (for example, routes without a usable signed record), so that a failure of the validator does not become an outage.

Domain: [backend-systems](/domains/backend-systems.md). From the daily run on 2026-12-25; draft, waiting for Kenji.

## Relations
- mitigates [Correlated failure](/concepts/backend-systems/correlated-failure.md)

## Notes
- [Observing BGP during an RPKI outage](/notes/cloud-infra/2026-12-25-observing-bgp-during-an-rpki-outage.md)
