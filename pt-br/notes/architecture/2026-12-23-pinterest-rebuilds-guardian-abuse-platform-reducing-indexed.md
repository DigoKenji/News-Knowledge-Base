---
type: Article Summary
title: Pinterest reconstrói a plataforma de abuso Guardian, reduzindo a escala de dados indexados de 20K para 1K colunas
description: Pinterest dividiu sua plataforma de abuso Guardian em caminhos independentes de analytics, streaming e replay sobre um único plano de dados compartilhado.
resource: https://www.infoq.com/news/2026/12/pinterest-guardian-v2-abuse
tags:
- architecture
- software-architecture
- batch-stream-processing
- scalability
- latency-throughput
- data-governance-quality
- schema-evolution
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-23T06:47:00-03:00'
sources:
- resource: https://www.infoq.com/news/2026/12/pinterest-guardian-v2-abuse
  title: Pinterest Rebuilds Guardian Abuse Platform, Reducing Indexed Data Scale from 20K to 1K Columns
  author: Leela Kumili
status: stable
source_url: https://www.infoq.com/news/2026/12/pinterest-guardian-v2-abuse
source: InfoQ
source_type: blog
published: '2026-12-21'
domain: architecture
subdomain: software-architecture
concepts:
- batch-stream-processing
- scalability
- latency-throughput
- data-governance-quality
- schema-evolution
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/43fbaf74172d814eb4c7d2f6f8ff6bd7
lang: pt-br
translation_of: /notes/architecture/2026-12-23-pinterest-rebuilds-guardian-abuse-platform-reducing-indexed.md
---

## 🎯 Tese central
A plataforma de abuso Guardian da Pinterest funciona melhor quando o enforcement em tempo real, a análise interativa e o replay histórico rodam como caminhos de execução independentes sobre um único plano de dados compartilhado, em vez de ficarem dentro de um núcleo combinado.

## 🧭 Por que o texto foi escrito
A notícia relata a reconstrução do Guardian pela Pinterest, a plataforma de detecção de abuso em tempo real que as equipes de Trust & Safety usam para identificar spam, fraude, takeover de conta e conteúdo impróprio. O núcleo único antigo tornava cada carga de trabalho difícil de escalar isoladamente, e falhas de consulta ou de indexação interrompiam as investigações. Se o redesenho modular se sustentar, cada carga de trabalho pode escalar e falhar de forma independente, enquanto os analistas mantêm um único fluxo que vai da consulta até a ação.

> 🔎 Contexto adicionado: A fonte não tem subtítulos, então as seções abaixo recebem títulos conforme o que cada parte do texto cobre.

## A abertura: o que mudou
A Pinterest reconstruiu o Guardian substituindo uma arquitetura monolítica por caminhos de execução independentes para analytics, processamento contínuo de eventos e replay histórico. A stack é StarRocks, Apache Flink e Apache Iceberg. A escala efetiva de colunas dos datasets indexados cai de 20K para 1K, e algumas consultas selecionadas de descoberta de features caem para latência de menos de um segundo.

## O que o Guardian faz
O Guardian permite que as equipes de Trust & Safety detectem atividade suspeita em streams de eventos em tempo real e transformem os achados em sinais, políticas e ações posteriores. Ele dá suporte à prevenção de spam e fraude, à detecção de takeover de conta e à aplicação contra conteúdo impróprio.

## Por que o desenho antigo tinha dificuldades
O Guardian combinava antes, em um único núcleo, consultas interativas, processamento contínuo de eventos e backfills históricos. Isso tornava as cargas de trabalho difíceis de escalar de forma independente, e falhas de consulta e de indexação atrapalhavam investigações e avaliações de abuso. Seu banco assíncrono legado também havia crescido para centenas de terabytes fora dos processos padrão de governança de dados.

### Governança de dados e qualidade de dados
> 🔎 Contexto adicionado: Governança de dados é a autoridade e o controle sobre como os dados são gerenciados, incluindo responsabilidade, políticas, padrões e responsabilização. Qualidade de dados mede o quão adequados os dados são ao uso pretendido, usando dimensões como precisão, completude, consistência e atualidade.

O texto cita um banco legado fora desses processos como um dos problemas por trás do redesenho, mas não diz como a governança foi restabelecida.

> ❌ **Anti-padrão — um núcleo combinado:** um único sistema atende consultas interativas, processamento contínuo e backfills ao mesmo tempo. **Por que as pessoas fazem isso:** o artigo não diz. 🔎 Contexto adicionado: um sistema compartilhado costuma ser a construção inicial mais rápida. **Consequência:** as cargas de trabalho são difíceis de escalar de forma independente, e falhas de consulta e de indexação atrapalham investigações e avaliações de abuso. **Correção:** separar os caminhos de execução e manter um fluxo de trabalho compartilhado por cima, como faz o Guardian V2.

## Separando cargas de trabalho atrás de um fluxo único, da consulta até a ação
O Guardian V2 separa essas cargas de trabalho e, ao mesmo tempo, mantém um fluxo unificado, da consulta até a ação, por meio do GSQL V2. Um serviço de tradução em Java, construído com ANTLR4, converte consultas GSQL em SQL específico de cada backend, direcionando analytics para o StarRocks e o processamento contínuo para o FlinkSQL. Os analistas conseguem investigar padrões e transformar a lógica de detecção em regras sem trocar de ferramenta nem escrever consultas separadas para cada engine. O texto se refere a uma figura intitulada "Guardian V2 Modular platform architecture", mas a figura em si não está no texto.

### Escalando cargas de trabalho de forma independente
> 🔎 Contexto adicionado: Escalabilidade é a capacidade de um sistema lidar com mais carga ao adicionar recursos, seja com máquinas maiores (vertical) ou com mais máquinas (horizontal).

Caminhos separados permitem que cada carga de trabalho escale com seus próprios recursos, de modo que um pico de investigações não concorre com o processamento contínuo de eventos. O texto não dá números de capacidade para a separação em si, então o benefício é apresentado como objetivo, não como resultado medido aqui.

## Divisão de streams e pruning
O redesenho adiciona divisão de streams e pruning para reduzir a esparsidade de dados e o overhead de processamento a jusante. Os eventos enriquecidos entram em um único stream unificado, depois se dividem em streams mais estreitos por família de eventos e em substreams especializados para domínios de alto volume. Os jobs de processamento consomem apenas os eventos de que precisam.

> "Em vez de empurrar essa complexidade para cada consulta analítica e cada job de processamento a jusante, o Guardian V2 a trata uma única vez no plano de dados compartilhado."

### Processamento em lote versus processamento em stream
> 🔎 Contexto adicionado: Processamento em lote roda sobre um conjunto limitado de dados coletados ao longo do tempo, como os logs da noite anterior. Processamento em stream trata um fluxo ilimitado de eventos conforme eles chegam e produz resultados em segundos após cada evento.

A avaliação contínua de ações do Guardian é trabalho de stream, então os streams divididos a alimentam diretamente, em vez de esperar por uma execução em lote.

> ❌ **Anti-padrão — complexidade em cada consumidor:** cada consulta analítica e cada job de processamento faz sua própria filtragem e divisão. **Por que as pessoas fazem isso:** o artigo não diz. **Consequência:** a complexidade é empurrada para cada consulta analítica e cada job a jusante. **Correção:** tratá-la uma única vez no plano de dados compartilhado, como descreve o artigo.

## Analytics interativo no StarRocks
O StarRocks é um engine SQL distribuído. A implementação do Guardian V2 combina tabelas de chave duplicada, sort keys otimizadas, particionamento e bucketing, com índices Bloom filter em colunas selecionadas. A Pinterest informa que consultas de descoberta de features que levavam vários segundos agora rodam em menos de um segundo em alguns casos.

### Latência e throughput
> 🔎 Contexto adicionado: Latência é o tempo que uma requisição leva, e throughput é quantas requisições um sistema completa por unidade de tempo.

O resultado da Pinterest é sobre latência: vários segundos viram menos de um segundo em alguns casos. O texto não informa percentis nem números de throughput, então o ganho vale apenas para os tipos de consulta que ele cita.

> 🔎 Contexto adicionado: Um Bloom filter é uma estrutura compacta que consegue dizer rapidamente que um valor está definitivamente ausente de um bloco de dados, para que o engine possa pular esse bloco.

## Avaliação contínua de ações no FlinkSQL
A avaliação contínua de ações roda em FlinkSQL por meio do Flink Unified Driver da Pinterest, que oferece às aplicações SQL uma base de execução comum. As ações usam templates SQL para selecionar eventos qualificados e gravá-los em sinks a jusante. Isso reduz a lógica de processamento duplicada entre as ações.

> 🔎 Contexto adicionado: Apache Flink é um engine de processamento de streams, e o FlinkSQL permite escrever jobs de streaming em SQL.

## Replay histórico no Apache Iceberg
O replay histórico usa datasets apoiados no Apache Iceberg, preenchidos pelo pipeline de ingestão Voracity V2 da Pinterest, que ingere eventos do Kafka quase em tempo real. O mesmo modelo FlinkSQL roda tanto o processamento ao vivo quanto o replay sobre até 30 dias de histórico. Jobs de rewind também podem ser implantados automaticamente sobre esses datasets.

> 🔎 Contexto adicionado: Apache Iceberg é um formato de tabela aberto que rastreia arquivos de dados e seus metadados, para que os leitores vejam um estado consistente da tabela.

> "O replay deixou de ser tratado como uma extensão de caso especial do sistema ao vivo e passou a ser uma parte de primeira classe da plataforma."

> ❌ **Anti-padrão — replay como caso especial:** o replay é acoplado ao sistema ao vivo como uma extensão, com lógica própria. **Por que as pessoas fazem isso:** o artigo não diz. **Consequência:** o artigo não detalha. 🔎 Contexto adicionado: um caminho de replay separado costuma significar lógica de detecção mantida duas vezes, o que pode divergir. **Correção:** rodar o ao vivo e o replay sobre o mesmo modelo de execução, como faz o Guardian V2.

## Para onde a plataforma vai daqui
O Guardian V2 estabelece uma base de execução comum para o enforcement em tempo real e o reprocessamento histórico, e alinha a plataforma com a infraestrutura de dados mais ampla da Pinterest. A equipe planeja focar em evolução de schema mais segura, monitoramento mais rico e capacidades de avaliação mais avançadas.

### Evolução de schema
> 🔎 Contexto adicionado: Evolução de schema muda a estrutura dos dados ao longo do tempo sem quebrar leitores ou escritores. Compatibilidade retroativa significa que código novo consegue ler dados antigos, e compatibilidade progressiva significa que código antigo consegue ler dados novos. Codificações compartilhadas baseadas em schema ajudam nos dois casos.

O artigo apenas cita a evolução de schema mais segura como trabalho futuro; não diz como a equipe vai fazê-la.

## 🧠 Modelos mentais
### Trate a complexidade uma vez na camada compartilhada
**O modelo:** coloque a lógica transversal, como a divisão e a poda de eventos, na camada de dados compartilhada em vez de em cada consulta ou job.
**Como aplicar:** antes de adicionar lógica a um consumidor, pergunte se todos os consumidores precisam dela. Se sim, mova-a para a camada compartilhada.

### O replay faz parte da plataforma
**O modelo:** o reprocessamento histórico é uma capacidade de primeira classe que usa o mesmo modelo de execução do processamento ao vivo, e não um complemento.
**Como aplicar:** projete os caminhos ao vivo e de replay juntos, para que uma única definição de regra de detecção produza os mesmos resultados nos dois.

## 🔑 Principais conclusões
- O Guardian V2 separa analytics, processamento contínuo e replay histórico para que cada carga de trabalho possa escalar de forma independente.
- Uma consulta GSQL V2 é traduzida em SQL do StarRocks para analytics e em FlinkSQL para o processamento contínuo, de modo que os analistas mantêm um único fluxo de trabalho.
- A divisão de streams e a poda tratam a separação por família de eventos uma única vez no plano de dados compartilhado, e não em cada consulta ou job.
- O StarRocks reduz algumas consultas de descoberta de features de vários segundos para menos de um segundo, segundo a Pinterest.
- O replay roda sobre o mesmo modelo FlinkSQL do processamento ao vivo, contra até 30 dias de histórico apoiado no Iceberg.
- A escala efetiva de colunas dos datasets indexados cai de 20K para 1K.
- O banco legado havia crescido para centenas de terabytes fora da governança de dados padrão, e o artigo não diz como isso foi resolvido.

## 🏗️ Lente de arquitetura
| Aspecto | Neste artigo |
|---|---|
| Domínios de arquitetura (TOGAF) | Aplicação (a plataforma dividida, o serviço de tradução GSQL V2, o Flink Unified Driver); Dados (datasets Iceberg, tabelas StarRocks, divisão de streams, o banco legado); Tecnologia (StarRocks, FlinkSQL, Iceberg, Kafka). Negócio aparece apenas como o caso de uso de Trust & Safety. |
| Escopo | Segmento ou capacidade: uma capacidade de detecção de abuso na infraestrutura de dados compartilhada da Pinterest, não a empresa inteira. |
| Stakeholders e preocupações (concerns) | Equipes de Trust & Safety (detecção e investigação); analistas (um fluxo, sem troca de ferramentas); a equipe de engenharia (escala independente, isolamento de falhas); governança de dados (o banco legado fora dos processos padrão). |
| Frameworks e notações | nenhum citado |

### Decisões e trade-offs
- **Caminhos de execução separados em vez de um núcleo único:** a escolha foi por caminhos independentes para analytics, processamento contínuo e replay. O artigo não dá um custo explícito, mas o custo implícito é operar vários engines.
- **Uma linguagem de consulta sobre vários engines:** o GSQL V2 é traduzido para SQL do StarRocks e FlinkSQL. Isso mantém o fluxo do analista, ao custo de manter um serviço de tradução construído com ANTLR4.
- **Tratar a divisão de streams no plano de dados compartilhado:** isso centraliza a complexidade uma única vez. O trade-off é que a camada compartilhada se torna uma dependência comum da qual todos os consumidores dependem.
- **Replay sobre o modelo de execução ao vivo:** isso mantém os resultados ao vivo e históricos consistentes. O artigo limita o replay a até 30 dias de histórico.

### Fundamentos em que se apoia
- [Arquitetura de Aplicações](/pt-br/foundations/application-architecture.md) — o artigo descreve as aplicações da plataforma e como elas interagem como grupos de capacidades, próximo desta definição.
- [Arquitetura de Dados](/pt-br/foundations/data-architecture.md) — o artigo cobre os ativos de dados (banco legado, datasets Iceberg, streams de eventos) e sua gestão.
- [Arquitetura de Tecnologia](/pt-br/foundations/technology-architecture.md) — StarRocks, FlinkSQL e Iceberg são os serviços e componentes de tecnologia de que o desenho depende.
- [Arquitetura](/pt-br/foundations/architecture.md) — o princípio de tratar a complexidade uma vez na camada de dados compartilhada é um princípio de design neste sentido.

## 🏛️ Para Kenji
Esta é uma interpretação, não a posição do artigo. A mesma tensão aparece em qualquer plataforma de dados compartilhada: uma camada compartilhada elimina lógica duplicada, mas também se torna um domínio comum de falhas, que um arquiteto precisa governar. A sobreposição com seu trabalho de governança de IA é direta, já que a detecção de Trust & Safety é um sistema de decisão governado. Pergunta que ela levanta: quando uma equipe é dona dos streams compartilhados e da camada de tradução, quem decide quais famílias de eventos ganham substreams próprios, e como essa decisão é revisada?

## 📚 Plano de leitura
### Do artigo
- [Post de engenharia da Pinterest sobre a reconstrução do Guardian](https://medium.com/pinterest-engineering/rebuilding-guardian-how-pinterest-upgraded-its-real-time-abuse-platform-to-modern-infrastructure-56e45ee8f471) — o relato original, com a figura da arquitetura e mais detalhes.
- [StarRocks](https://www.starrocks.io/) — o engine SQL distribuído por trás do analytics interativo.
- [Apache Iceberg](https://iceberg.apache.org/) — o formato de tabela por trás dos datasets de replay histórico.
- [ANTLR4](https://en.wikipedia.org/wiki/ANTLR#ANTLR_4) — o gerador de parsers usado pelo serviço de tradução GSQL.
- [Apache Flink](https://en.wikipedia.org/wiki/Apache_Flink) — o engine que roda o processamento contínuo do FlinkSQL.
### Para ir além
- Evolução de schema com codificações compatíveis — por que schemas estáveis importam tanto para dados ao vivo quanto para replay.
- Índices Bloom filter e sort keys em engines de analytics colunar — como a poda decide quais dados são lidos.
- Processamento em stream versus backfills em lote — quando um único modelo de streaming pode substituir jobs de backfill separados.

## 🔗 Conceitos
- [Processamento em lote vs. stream](/pt-br/concepts/data/batch-stream-processing.md)
- [Escalabilidade (vertical e horizontal)](/pt-br/concepts/backend-systems/scalability.md)
- [Latência, throughput e latência de cauda](/pt-br/concepts/backend-systems/latency-throughput.md)
- [Governança de dados e qualidade de dados](/pt-br/concepts/data/data-governance-quality.md)
- [Evolução de schema e compatibilidade de dados](/pt-br/concepts/data/schema-evolution.md)
