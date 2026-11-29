---
type: Article Summary
title: A Netflix Constrói o Quasar para Medir o Raio de Impacto de Mudanças de API em Bibliotecas
description: O Quasar, da Netflix, mapeia mudanças de API de bibliotecas para os repositórios consumidores reais, mas referências ausentes nunca provam que uma API não é usada.
resource: https://www.infoq.com/news/2026/11/netflix-quasar-api-impact
tags:
- software-engineering
- api-design
- api-versioning
- model-context-protocol
- ai-agent
- blast-radius
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-11-29T06:47:00-03:00'
sources:
- resource: https://www.infoq.com/news/2026/11/netflix-quasar-api-impact
  title: Netflix Builds Quasar to Measure the Blast Radius of Library API Changes
  author: Leela Kumili
status: stable
source_url: https://www.infoq.com/news/2026/11/netflix-quasar-api-impact
source: InfoQ
source_type: blog
published: '2026-11-27'
domain: software-engineering
concepts:
- api-design
- api-versioning
- model-context-protocol
- ai-agent
- blast-radius
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/427baf74172d81d5809bf7821891586e
lang: pt-br
translation_of: /notes/software-engineering/2026-11-29-netflix-builds-quasar-to-measure-the-blast-radius-of-library.md
---

## 🎯 Tese central
O Quasar, da Netflix, mapeia uma mudança proposta em uma API de biblioteca para os repositórios que de fato chamam os símbolos alterados, porque verificações de compatibilidade sozinhas não mostram quem é afetado.

## 🧭 Por que o autor escreveu
A peça parte de uma lacuna: ferramentas de compatibilidade conseguem sinalizar um método removido ou uma assinatura alterada, mas não dizem quais aplicações o chamam. Se a tese se sustentar, decisões de release podem se apoiar em uso medido em muitos repositórios, enquanto a decisão em si continua com o produtor da biblioteca.

## O que é o Quasar
> 🔎 Contexto adicionado: a fonte não tem subtítulos, então os títulos de seção desta nota são meus. O artigo também inclui duas figuras, um diagrama de arquitetura fluxo de indexação e consulta e um exemplo de relatório de impacto, que não são reproduzidos aqui.

A Netflix construiu o Quasar como uma ferramenta interna que identifica quais repositórios usam determinados símbolos de API de bibliotecas. Times de engenharia o usam para avaliar o impacto a jusante de uma mudança antes de liberá-la. Ele combina indexação semântica de código com comparações de API para encontrar os consumidores afetados, suas versões de dependência e os call sites relevantes em vários repositórios.

### Raio de impacto (blast radius)
O **raio de impacto** (blast radius) de uma mudança é o conjunto de consumidores que quebram, ou precisam migrar, se a mudança for entregue. O objetivo do Quasar é medir esse conjunto antes do release, em vez de depois de uma queda ou de um pedido surpresa de migração. O artigo enquadra a questão em termos de consumidores, versões e call sites, e não apenas de saber se a API é compatível.

## Por que as verificações de compatibilidade ficam aquém
O artigo argumenta que saber que uma mudança é incompatível é só o primeiro passo. Três fontes comuns de evidência deixam, cada uma, lacunas.

### Verificação de compatibilidade de API
Uma ferramenta de compatibilidade compara duas versões de uma API e relata diferenças que quebram, como um método removido ou uma assinatura alterada. Ela não identifica quais aplicações chamam o método quebrado, então responde "o que mudou", mas não "quem é prejudicado".

### Grafo de dependências versus busca por texto
Um grafo de dependências mostra quais bibliotecas um projeto declara. Ele não mostra quais símbolos o código usa. Uma busca por texto encontra nomes, mas pode deixar passar referências que envolvem herança, sobrecargas e código gerado. Construir cada consumidor a jusante para validar uma mudança é a alternativa completa, e o artigo observa que ela é cara.

> ❌ **Anti-padrão — ler o grafo de dependências como mapa de uso:** tratar "o projeto A depende da biblioteca L" como "o projeto A chama o método que está sendo removido de L". **Por que as pessoas fazem isso:** a declaração é fácil de consultar e parece a resposta. **Consequência:** consumidores que chamam um símbolo por um caminho não relacionado, ou que nunca declaram a dependência diretamente, ficam de fora. **Correção:** indexe as referências reais aos símbolos, como o Quasar faz, e use as dependências declaradas apenas para restringir a busca.

## Como o Quasar indexa e consulta o uso
### SCIP
**SCIP** (SCIP Code Intelligence Protocol) é um formato aberto para registrar relacionamentos no código, como onde um símbolo é definido e onde ele é referenciado. Indexadores específicos de cada linguagem geram esses dados durante os builds de CI, então o índice reflete o que o código faz em cada build. O Quasar armazena os resultados no Amazon S3 como arquivos Parquet e os consulta via Amazon Athena.

> 🔎 Contexto adicionado: Parquet é um formato de arquivo colunar adequado a consultas analíticas grandes, e Athena é um serviço gerenciado de consultas SQL que lê os arquivos diretamente no S3.

### Análise de impacto de pull requests
Durante a análise de pull requests, o Quasar compara as definições de API em dois commits e classifica os símbolos como adicionados, removidos ou modificados. Em seguida, consulta as referências indexadas para encontrar os repositórios afetados, as versões de dependência que usam cada símbolo e as localizações no código-fonte. O exemplo do artigo é a remoção de um método depreciado, que afetou **137 repositórios em três versões da biblioteca**.

## Onde o uso observado é cego
O artigo é explícito ao dizer que um resultado vazio não é prova. O Quasar só consegue relatar referências que foram indexadas, então pode deixar de ver consumidores de várias formas.

### Reflexão e código raramente executado
Reflexão, carregamento dinâmico, índices desatualizados e cobertura incompleta podem impedir o Quasar de ver todos os consumidores. Antonio J. del Águila, fundador da Knaisoma, levantou um ponto relacionado em uma discussão no LinkedIn: dados de uso em tempo de execução têm um ponto cego para reflexão e para código em caminhos raros, como um job de lote trimestral cujas chamadas podem nunca aparecer na janela amostrada.

> ❌ **Anti-padrão — tratar "nenhuma referência encontrada" como "não usado":** excluir uma API porque o índice não retorna consumidores. **Por que as pessoas fazem isso:** um relatório limpo parece um sinal verde. **Consequência:** um consumidor em um caminho reflexivo ou raro quebra após o release. **Correção:** trate o relatório como evidência, verifique os pontos cegos acima e torne a remoção uma decisão separada.

> "Observed usage has a blind spot for reflection and for code on rare paths, like a quarterly batch job, since those calls may never show up in the window that was sampled." (Antonio J. del Águila)
>
> *Tradução livre:* "O uso observado tem um ponto cego para reflexão e para código em caminhos raros, como um job de lote trimestral, já que essas chamadas podem nunca aparecer na janela amostrada."

### Análise em runtime como complemento
Roberto Pérez Alcolea, membro da Java Platform Team da Netflix e autor do post original da Netflix, reconheceu esses pontos cegos. Ele descreveu um trabalho em andamento sobre análise em runtime para complementar a evidência estática.

> "Reflection and incomplete indexing remain blind spots, and we're also investing in runtime analysis to complement the static evidence. Together, those signals help inform removal decisions, without guaranteeing that an API is safe to delete."
>
> *Tradução livre:* "Reflexão e indexação incompleta continuam sendo pontos cegos, e também estamos investindo em análise em runtime para complementar a evidência estática. Juntos, esses sinais ajudam a embasar decisões de remoção, sem garantir que uma API seja segura para excluir."

## Integração com outras ferramentas e próximos passos
O Quasar não substitui ferramentas existentes. Ele complementa o Revapi, para análise de compatibilidade de API, e o Kythe, para navegação de código, conectando mudanças de API ao uso real em vários repositórios. As consultas de uso baseadas em SCIP cobrem Java, Go, Python, JavaScript/TypeScript e Rust. A análise de compatibilidade cobre APIs JVM e mudanças em Protobuf, rastreadas pelo código Java gerado.

A Netflix expõe os resultados por REST, GraphQL e um servidor Model Context Protocol para desenvolvedores e agentes de programação.

### Model Context Protocol (MCP)
**MCP** é um protocolo aberto que permite que aplicações de IA se conectem a ferramentas e dados externos por uma interface comum. No caso do Quasar, o servidor MCP expõe os achados de impacto a agentes de programação da mesma forma que as interfaces REST e GraphQL os expõem a pessoas e serviços.

> 🔎 Contexto adicionado: um protocolo padroniza a conexão, então qualquer cliente compatível pode chamar o servidor sem código de integração específico.

### Migração de consumidores assistida por agentes
A Netflix planeja trazer a análise de impacto mais cedo, para dentro do fluxo de programação. Agentes identificariam mudanças em APIs públicas e recuperariam informações de consumidores antes de um pull request ser aberto, o que ajuda a preparar as mudanças de migração. O artigo destaca que as decisões de API e de release continuam com os produtores das bibliotecas.

## 🧠 Modelos mentais
### Indexe o uso, não as declarações
**O modelo:** um manifesto de dependências registra a intenção. As referências a símbolos no código registram o que de fato acontece.
**Como aplicar:** antes de uma mudança que quebra compatibilidade, consulte as referências indexadas para os símbolos exatos afetados, e use os manifestos apenas para delimitar a busca.

### Evidência, não veredito
**O modelo:** a análise de impacto produz evidência que informa uma decisão. Ela não certifica que uma mudança é segura.
**Como aplicar:** combine dados de uso estáticos com os pontos cegos conhecidos, como reflexão e caminhos raros, e registre quem decidiu remover a API e com base em qual evidência.

## 🔑 Principais conclusões
- Um relatório de compatibilidade diz o que mudou. O objetivo do Quasar é dizer quais consumidores essa mudança afeta.
- O Quasar indexa definições e referências de símbolos no CI com SCIP, armazena-as como Parquet no S3 e as consulta com Athena.
- Durante a análise de pull requests, a ferramenta compara definições de API e retorna repositórios afetados, versões de dependência e localizações no código-fonte.
- O exemplo da remoção de um método depreciado afetou 137 repositórios em três versões da biblioteca.
- A ausência de referências indexadas não prova que uma API não é usada, porque reflexão, carregamento dinâmico, índices desatualizados e cobertura incompleta escondem consumidores.
- A Netflix combina evidência estática com análise em runtime planejada, e o autor destaca que decisões de remoção não garantem segurança.
- O próximo passo é expor a análise de impacto a agentes de programação antes da abertura de pull requests, enquanto as decisões de release continuam com os produtores das bibliotecas.

## 🏛️ Para o Kenji
Bibliotecas compartilhadas são onde as decisões de mudança de API de um arquiteto ficam caras, e o Quasar mostra a base de evidência que uma política de release pode exigir. Sua interpretação, não a do autor: uma política poderia exigir um relatório de impacto estático para toda mudança que quebra compatibilidade, e uma verificação separada em runtime antes de qualquer remoção. A pergunta que ela levanta é qual limiar de evidência você aceitaria para excluir uma API pública quando os pontos cegos não podem ser fechados.

## 📚 Plano de leitura
### Do artigo
- [Beyond API compatibility: building a tool to measure the blast radius of library changes](https://netflixtechblog.com/beyond-api-compatibility-building-a-tool-to-measure-the-blast-radius-of-library-changes-9474f2fd4f90) — o post original da Netflix sobre o Quasar, com os detalhes de arquitetura e do relatório de impacto.
- [SCIP Code Intelligence Protocol](https://scip-code.org/) — o formato de índice em que o Quasar se apoia, para ver o que ele registra.
- [Revapi](https://revapi.org/) — a ferramenta de análise de compatibilidade de API que o Quasar complementa.
- [Kythe](https://kythe.io/) — o sistema de navegação de código que o Quasar complementa.
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) — o protocolo por trás da interface para agentes.
### Para aprofundar
- Testes de contrato orientados ao consumidor — uma forma complementar de descobrir quais consumidores dependem de qual comportamento.
- Versionamento semântico e seus limites para produtores de bibliotecas — como números de versão comunicam mudanças que quebram compatibilidade.
- Análise estática versus em runtime para detecção de código morto — os trade-offs por trás dos pontos cegos descritos no artigo.

## Conceitos
- [API e design de API](/pt-br/concepts/architecture/api-design.md)
- [Versionamento de API](/pt-br/concepts/backend-systems/api-versioning.md)
- [Model Context Protocol (MCP)](/pt-br/concepts/ai-ml/model-context-protocol.md)
- [Agente de IA](/pt-br/concepts/ai-ml/ai-agent.md)
- [Raio de impacto (blast radius)](/pt-br/concepts/software-engineering/blast-radius.md)
