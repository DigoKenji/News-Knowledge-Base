---
type: Concept
title: Credential-injecting egress proxy
description: A proxy that adds credentials to outbound requests to allowlisted hosts so the calling code never holds them.
tags:
- security
- iam
domain: security
subdomain: iam
status: draft
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-19T06:47:00-03:00'
sources:
- title: 'You can''t leak an OIDC token your Worker never sees: OIDC bindings for Workers'
  resource: https://blog.cloudflare.com/oidc-workers-bindings/
  kind: article
---

# Credential-injecting egress proxy

**Definition.** A proxy that adds credentials to outbound requests to allowlisted hosts so the calling code never holds them.

Domain: [security](/domains/security.md). From the daily run on 2026-12-19; draft, waiting for Kenji.

## Notes
- [You can't leak an OIDC token your Worker never sees: OIDC bindings for Workers](/notes/security/2026-12-19-you-cant-leak-an-oidc-token-your-worker-never-sees-oidc-bind.md)
