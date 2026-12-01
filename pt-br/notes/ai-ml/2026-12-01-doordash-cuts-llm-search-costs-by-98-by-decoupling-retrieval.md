---
type: Article Summary
title: DoorDash reduz em 98% os custos de busca com LLM ao desacoplar a recuperação do raciocínio
description: Desacoplar a recuperação de busca do raciocínio do modelo permite que as equipes troquem de provedor e reduzam os custos de busca em mais de 98%, com acurácia comparável.
resource: https://www.infoq.com/news/2026/11/doordash-decoupled-search/
tags:
- ai-ml
- ai-gateway
- model-context-protocol
- rag
- semantic-search
- embedding
- caching
- latency-throughput
- fault-tolerance
- model-evaluation
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-01T06:47:00-03:00'
sources:
- resource: https://www.infoq.com/news/2026/11/doordash-decoupled-search/
  title: DoorDash Cuts LLM Search Costs by 98% by Decoupling Retrieval from Reasoning
  author: Leela Kumili
status: stable
source_url: https://www.infoq.com/news/2026/11/doordash-decoupled-search/
source: InfoQ
source_type: blog
published: '2026-11-30'
domain: ai-ml
concepts:
- ai-gateway
- model-context-protocol
- rag
- semantic-search
- embedding
- caching
- latency-throughput
- fault-tolerance
- model-evaluation
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/429baf74172d81eebc5aebcced2a6bac
lang: pt-br
translation_of: /notes/ai-ml/2026-12-01-doordash-cuts-llm-search-costs-by-98-by-decoupling-retrieval.md
---

## 🎯 Tese central
Separar a recuperação de busca do raciocínio do modelo permite à DoorDash trocar de provedor de busca de forma independente e reduzir os custos do provedor de busca em mais de 98%, com acurácia comparável.

## 🧭 Por que o autor escreveu
A compreensão de consultas com LLM da DoorDash dependia da busca nativa, que amarra a recuperação à API de um único provedor de modelo. Se a recuperação fica atrás de um gateway separado e compartilhado, a equipe ganha escolha de provedor, reuso de resultados, controle da profundidade de recuperação e visibilidade de custos, e a conta de busca cai de forma acentuada.

## A jogada do desacoplamento
### Decoupled Search Grounding (DSG)
DSG é um gateway compatível com MCP que separa a recuperação de evidências do raciocínio do modelo. As aplicações pedem evidências ao gateway, e o modelo raciocina sobre essas evidências, de modo que o provedor de busca pode mudar sem mudar o modelo. O artigo diz que isso permite às aplicações trocar de provedor de busca de forma independente do modelo subjacente.
> 🔎 Contexto adicionado: *grounding* (ancoragem) significa fornecer a um modelo evidências recuperadas, para que sua resposta se apoie em fontes que ele possa apontar. O artigo usa o termo no nome do gateway.

### Integração com busca nativa
A busca nativa integra a recuperação à API do provedor do modelo. O artigo aponta quatro custos disso: escolha limitada de provedor, reuso de resultados, controles de profundidade de recuperação e visibilidade de custos. O DSG expõe as mesmas capacidades por meio de uma interface compartilhada.

> ❌ **Anti-padrão — integração de busca por agente:** cada agente incorpora sua própria integração de busca no próprio código, como faz a busca nativa. **Por que as pessoas fazem isso:** o artigo não diz. **Consequência:** a escolha de provedor, o reuso de resultados, o controle de profundidade e a visibilidade de custos ficam presos a um único fornecedor. **Correção:** mover a recuperação para trás de uma interface de gateway compartilhada, como faz o DSG.

## Provedores e evidências normalizadas
### Suporte a provedores e normalização
O DSG oferece suporte a Serper, Bright Data, Firecrawl, Exa e Tavily, além da busca nativa da OpenAI e da Anthropic. Ele normaliza a resposta de cada provedor em um único formato, com títulos, URLs e trechos de conteúdo. As evidências recuperadas permanecem, portanto, separadas das respostas geradas pelo modelo.

Pratik Dhanave, arquiteto de IA na ClearRoute, argumenta que modelos de raciocínio e infraestrutura de recuperação evoluem em velocidades diferentes. Desacoplá-los transforma o grounding em uma capacidade de plataforma reutilizável e observável, em vez de um recurso controlado por fornecedor. Jean-Pierre Palomba-Marin, analista consultor, credita a provedores intercambiáveis, a [caching](/pt-br/concepts/backend-systems/caching.md) semântico e a recuperação configurável melhorias em custo, latência e confiabilidade.

O artigo inclui uma figura que compara a busca nativa com o design desacoplado do DSG; a figura não é reproduzida aqui.

## Ciclo de vida da requisição e cache
### Cache exato e semântico
Cada requisição passa por normalização da consulta, uma busca no cache exato e uma busca no cache semântico, e só então pelo roteamento de provedores. O cache exato reutiliza consultas idênticas. O cache semântico encontra consultas semelhantes, e buscas externas acontecem apenas em falhas de cache (cache misses). Caches específicos de cada provedor usam configurações de time-to-live ajustáveis.
> 🔎 Contexto adicionado: um [embedding](/pt-br/concepts/ai-ml/embedding.md) é um vetor de números que representa o significado de uma consulta, de modo que consultas semelhantes ficam próximas umas das outras. O cache semântico compara esses vetores em vez do texto bruto.

### Failover e adaptadores de provedor
Se um provedor falha ou excede o tempo limite, o gateway tenta outro provedor configurado. Adaptadores baseados em YAML permitem às equipes integrar provedores de busca HTTP sem alterar o código da aplicação. A telemetria acompanha a seleção de provedor, os resultados do cache, a profundidade de recuperação, a latência e o custo. As evidências retornam por respostas de ferramenta estruturadas, que reduzem a verbosidade induzida pela busca e preservam formatos de saída rígidos, como JSON ou valores booleanos.

## Avaliação: acurácia e custo
### Desenho do benchmark
A DoorDash testou o DSG com cinco modelos, três benchmarks públicos de perguntas e respostas e sua carga de trabalho de produção de compreensão de intenção de consulta (QIU). Em 7,988 consultas gerais de varejo, o DSG com Gemini Flash e Serper atingiu 93.90% de acurácia, contra 93.40% do grounding nativo do Google Search. Em 2,335 consultas sintéticas de cauda longa, a acurácia foi de 87.79%, contra 87.62% da busca nativa.

### Custo do provedor de busca
O custo do provedor de busca caiu de $7.90 para $0.11 por 1,000 consultas de varejo. As consultas de cauda longa caíram de $10.37 para $0.146. Esses números excluem os custos de inferência do modelo, então a economia total é menor do que a economia apenas na busca.

## Cache aquecido e profundidade de recuperação
### Desempenho com cache aquecido
Em uma avaliação com cache aquecido (warm cache), a taxa de acerto subiu de 6.2% para 99.4%. A latência média caiu de 4,570 para 1,465 milissegundos, e os custos de busca caíram para $0.0045 por 1,000 consultas.

### Profundidade de recuperação
Aumentar a recuperação de dois para seis resultados melhorou a acurácia no SimpleQA de 78.7% para 84.9%. O artigo relata ganhos decrescentes além de seis resultados.

## Limites e próximos passos
### FreshQA e busca nativa
A busca nativa teve desempenho melhor no FreshQA, um benchmark de perguntas sensíveis à atualidade. A equipe também aponta o raciocínio multi-hop e a confiabilidade de provedores de terceiros como desafios em aberto. O trabalho planejado inclui roteamento adaptativo de provedores, validação de saída sensível a contrato e recuperação iterativa para cargas de trabalho que exigem evidências de várias fontes.

## 🧠 Modelos mentais
### Separe o que muda em velocidades diferentes
**O modelo:** modelos de raciocínio e infraestrutura de recuperação mudam em ciclos diferentes, então acoplá-los força os dois a se mover juntos. O argumento de Dhanave é que a recuperação passa a ser uma capacidade de plataforma.
**Como aplicar:** coloque a recuperação atrás de uma interface estável, para que o modelo e o provedor de busca possam ser substituídos cada um no seu próprio ritmo.

### Evidências separadas da geração
**O modelo:** a evidência recuperada é um artefato normalizado, separado do próprio texto do modelo. O artigo usa essa separação para cache, telemetria e formatação de saída.
**Como aplicar:** normalize cada provedor para um único esquema (título, URL, trecho) e devolva-o como uma resposta de ferramenta estruturada.

## 🔑 Principais conclusões
- Desacoplar a recuperação do raciocínio permitiu à DoorDash trocar de provedor de busca sem alterar o modelo.
- O custo do provedor de busca caiu de $7.90 para $0.11 por 1,000 consultas de varejo, excluindo a inferência do modelo.
- A acurácia se manteve comparável: 93.90% contra 93.40% nas consultas de varejo, e 87.79% contra 87.62% nas consultas de cauda longa.
- Cache exato e semântico, com busca apenas em falhas de cache, elevou a taxa de acerto com cache aquecido de 6.2% para 99.4%.
- A profundidade de recuperação ajudou até seis resultados (SimpleQA de 78.7% para 84.9%), com ganhos decrescentes depois disso.
- A busca nativa ainda vence em perguntas sensíveis à atualidade (FreshQA).
- Raciocínio multi-hop e confiabilidade de provedores de terceiros continuam como problemas em aberto.

## 🏛️ Para o Kenji
> 🔎 Esta é a sua interpretação, não a do autor. Uma camada de grounding como o DSG é uma decisão de plataforma: ela reúne escolha de provedor, cache, telemetria e custo em um só lugar, em vez de dentro de cada agente. A questão que ela levanta para você é quais verificações de atualidade e acurácia você exigiria antes de um cache semântico compartilhado servir respostas entre provedores com taxas de atualização diferentes.

## 📚 Plano de leitura
### Do artigo
- [Post no blog da DoorDash](https://careersatdoordash.com/blog/how-doordash-reduced-llm-search-costs-by-98-without-losing-accuracy/) — a fonte primária, com a avaliação completa e as figuras de arquitetura.
- [FreshQA](https://aclanthology.org/2024.findings-acl.813/) — o benchmark em que a busca nativa venceu; leia antes de confiar em alegações sobre atualidade.
- [Ferramenta de busca na web da Anthropic](https://docs.anthropic.com/en/docs/agents-and-tools/tool-use/web-search-tool) — a opção nativa que o DSG envolve como um provedor entre vários.
### Para aprofundar
- [Model Context Protocol (MCP)](/pt-br/concepts/ai-ml/model-context-protocol.md) — o padrão de interface com o qual o DSG é compatível.
- Cache semântico com embeddings — como consultas semelhantes são associadas sem depender do texto exato.
- [Geração aumentada por recuperação](/pt-br/concepts/ai-ml/rag.md) (RAG) — o padrão mais amplo de responder a partir de documentos recuperados.

## 🔗 Conceitos
- [Gateway de IA](/pt-br/concepts/ai-ml/ai-gateway.md)
- [Model Context Protocol (MCP)](/pt-br/concepts/ai-ml/model-context-protocol.md)
- [Geração aumentada por recuperação](/pt-br/concepts/ai-ml/rag.md)
- [Busca semântica](/pt-br/concepts/ai-ml/semantic-search.md)
- [Embedding](/pt-br/concepts/ai-ml/embedding.md)
- [Caching](/pt-br/concepts/backend-systems/caching.md)
- [Latência, vazão e latência de cauda](/pt-br/concepts/backend-systems/latency-throughput.md)
- [Tolerância a falhas e redundância](/pt-br/concepts/backend-systems/fault-tolerance.md)
- [Avaliação de modelos e métricas](/pt-br/concepts/ai-ml/model-evaluation.md)
