---
type: Concept
title: Drenagem de tráfego
description: Direcionamento temporário de requisições para longe de instâncias escolhidas, geralmente as não saudáveis, para
  que as instâncias restantes absorvam a carga.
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
lang: pt-br
translation_of: /concepts/backend-systems/traffic-drain.md
---

# Drenagem de tráfego

**Definição.** Direcionamento temporário de requisições para longe de instâncias escolhidas, geralmente as não saudáveis, para que as instâncias restantes absorvam a carga.

Domínio: [backend-systems](/pt-br/domains/backend-systems.md). Da execução diária de 2027-01-01; rascunho, aguardando o Kenji.

## Relações
- **uses** [service-mesh](/pt-br/concepts/cloud-infra/service-mesh.md)

## Notas
- [How Uber Validates Failover Resilience In Production](/pt-br/notes/cloud-infra/2027-01-01-how-uber-validates-failover-resilience-in-production.md)
