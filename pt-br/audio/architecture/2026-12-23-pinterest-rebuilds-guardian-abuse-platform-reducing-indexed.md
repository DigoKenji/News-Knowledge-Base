---
type: Narration
title: Pinterest reconstrói a plataforma de abuso Guardian, reduzindo a escala de dados indexados de 20 mil para 1 mil colunas
description: 'Episódio de áudio (cerca de 8 minutos) sobre a nota "Pinterest reconstrói a plataforma de abuso Guardian, reduzindo a escala de dados indexados de 20 mil para 1 mil colunas".'
narrates: /notes/architecture/2026-12-23-pinterest-rebuilds-guardian-abuse-platform-reducing-indexed.md
lang: pt-br
order: 1
est_minutes: 8
style: dialogue
notion_url: https://app.notion.com/p/43fbaf74172d814eb4c7d2f6f8ff6bd7
translation_of: /audio/architecture/2026-12-23-pinterest-rebuilds-guardian-abuse-platform-reducing-indexed.md
---
A: {Upbeat, curious, leaning in} Hoje o papo é sobre a Pinterest reconstruindo o Guardian, a plataforma de detecção de abuso em tempo real da empresa. <short pause> Por que um arquiteto deveria se importar?

B: {Calm, confident explanation with natural pauses} Porque é um exemplo limpo de um erro muito comum. O Guardian é o que as equipes de Trust and Safety usam pra pegar spam, fraude, invasão de conta e conteúdo impróprio. Por muito tempo, ele rodava consultas interativas, processamento contínuo de eventos e backfills históricos, tudo dentro de um único core. |Uhum.|

A: {Curious, a little skeptical} E a fonte é o InfoQ, escrito pela Leela Kumili. <short pause> O texto saiu completo?

B: {Reassuring, matter of fact} Saiu, e a nota marca como completo. É uma reportagem sobre a reconstrução. O post de engenharia da própria Pinterest tem mais detalhes, incluindo o diagrama de arquitetura que o artigo menciona mas não inclui.

A: {Eager, ready to dig in} Beleza. Então, qual é a ideia central?

B: {Calm, confident explanation with natural pauses} A execução das regras em tempo real, a análise interativa e o replay histórico agora rodam como caminhos de execução independentes. <short pause> Eles ficam numa data plane compartilhada, em vez de serem empacotados num único core combinado.

A: {Thoughtful, restating} Então são três cargas de trabalho, caminhos separados, uma fundação só. |Isso.| Entendi.

B: {Warm, nodding along} Exato. O resto é sobre como essa divisão funciona na prática.

A: {Curious, leaning forward} Começa pelo que realmente mudou.

B: {Calm, explaining} O monólito foi substituído por caminhos independentes para análise, processamento contínuo de eventos e replay histórico. A stack é StarRocks, Apache Flink e Apache Iceberg. A escala efetiva de colunas dos datasets indexados cai de vinte mil para mil, e algumas consultas de descoberta de features agora terminam em menos de um segundo.

A: {Surprised, but measured} Vinte mil pra mil? Que corte grande.

B: {Calm, confident} É mesmo. |Ah.| O artigo reporta o número, mas não explica cada passo que levou até ele, então trate como o resultado relatado.

A: {Curious} Por que o design antigo estava com dificuldade?

B: {Explaining, a bit more pace} Um core só atendia consultas interativas, processamento contínuo e backfills. Quando uma dessas cargas crescia, as outras sofriam. Falhas de consulta e de indexação também quebravam investigações e avaliações de abuso. E o banco assíncrono legado tinha crescido para centenas de terabytes, fora dos processos padrão de governança de dados.

A: {Interrupting, curious} Desvio rápido: o que é governança de dados? <short pause>

B: {Calm, clear} É a autoridade e o controle sobre como os dados são gerenciados. Isso significa definir quem é dono de cada dado, além de políticas, padrões e responsabilidades. Qualidade de dados é a ideia relacionada. Ela mede o quanto os dados são adequados para o seu propósito, por meio de coisas como precisão, completude, consistência e atualidade.

A: {Thoughtful} Então um banco desse tamanho, fora desses processos, é um problema de verdade. O artigo não diz como eles resolveram, né?

B: {Matter of fact} Isso. Ele nomeia o problema, não a solução.

A: {Curious} Caminhos separados deixam cada carga escalar sozinha, né? <short pause> O que escalabilidade significa aqui?

B: {Calm, explaining} É a capacidade de um sistema lidar com mais carga adicionando recursos. Dá pra escalar verticalmente, com uma máquina maior, ou horizontalmente, com mais máquinas. O benefício é que um pico de investigações não concorre mais com o processamento contínuo de eventos. O artigo coloca isso como meta, mas sem números de capacidade para a divisão.

A: {Upbeat, interested} Agora a parte que eu gosto: uma linguagem de consulta só pros analistas.

B: {Calm, explaining} O GSQL V2 deixa os analistas investigarem padrões e transformarem a lógica de detecção em regras, sem trocar de ferramenta. Por trás disso, um serviço de tradução em Java, construído com ANTLR4, converte cada consulta em SQL específico para cada backend. A análise vai pro StarRocks, e o processamento contínuo vai pro FlinkSQL.

A: {Skeptical, half smiling} Então o tradutor tá fazendo muito trabalho. |Hum.|

B: {Measured} Tá mesmo. É um custo de manutenção real, mas mantém um fluxo só.

A: {Curious} E o split de streams e o pruning?

B: {Explaining} Os eventos enriquecidos entram numa stream unificada. Ela se divide em streams mais estreitas por família de eventos, mais substreams especializadas para domínios de alto volume. Os jobs de processamento consomem só os eventos de que precisam. A ideia é fazer essa filtragem uma vez, na camada compartilhada, em vez de em cada consulta e em cada job.

A: {Curious} A nota também contrasta batch e stream processing. <short pause> Me lembra a diferença?

B: {Calm, clear} Batch roda sobre um conjunto limitado de dados coletados ao longo do tempo, tipo os logs da noite passada. Stream processing lida com um fluxo ilimitado de eventos conforme eles chegam, com resultados em segundos. A avaliação contínua de ações do Guardian é trabalho de stream, então as streams divididas alimentam ela diretamente.

A: {Curious} Agora o StarRocks. O que deixa as consultas mais rápidas?

B: {Explaining, measured} O StarRocks é um engine SQL distribuído. Essa configuração combina tabelas de chave duplicada, sort keys otimizadas, particionamento e bucketing, além de índices Bloom filter em colunas selecionadas. <short pause> Bloom filters são estruturas compactas que conseguem dizer rapidamente que um valor está definitivamente ausente de um bloco de dados, então o engine pula esse bloco.

A: {Surprised} De vários segundos pra menos de um segundo, em alguns casos. |Ah.|

B: {Careful} Em alguns casos, sim. O artigo não reporta percentis nem números de throughput, então o ganho vale só para os tipos de consulta que ele cita.

A: {Curious} Desvio rápido: latência versus throughput? <short pause>

B: {Calm, explaining} Latência é quanto tempo leva uma requisição. Throughput é quantas requisições o sistema completa por unidade de tempo. Tail latency é a ponta lenta dessa distribuição, os números de p99 e p99.9. Sistemas grandes batem nessas requisições lentas muito mais vezes do que as médias sugerem.

A: {Upbeat} Beleza, aplicação em tempo real. Como isso roda?

B: {Explaining} A avaliação contínua de ações roda em FlinkSQL, pelo Flink Unified Driver da Pinterest. Apache Flink é um engine de processamento de streams, e o FlinkSQL deixa escrever jobs de streaming em SQL. As ações usam templates SQL pra escolher os eventos qualificados e gravá-los em sinks downstream. Isso reduz a lógica de processamento duplicada entre as ações.

A: {Curious} E o replay, olhando pro histórico?

B: {Calm} Ele usa datasets baseados em Apache Iceberg, alimentados pelo pipeline Voracity V2 da Pinterest, que ingere eventos do Kafka quase em tempo real. O mesmo modelo FlinkSQL roda o processamento ao vivo e o replay sobre até trinta dias de histórico. <short pause> Jobs de rewind também podem ser deployados automaticamente contra esses datasets.

A: {Thoughtful} Iceberg de novo. O que é, em uma linha?

B: {Explaining} É um formato de tabela aberto que acompanha os arquivos de dados e seus metadados, então quem lê vê um estado de tabela consistente. E o ponto do artigo é que o replay virou parte de primeira classe da plataforma, não uma extensão de caso especial. |É.|

A: {Curious} E o trabalho futuro? Schema evolution parece a parte difícil.

B: {Explaining} É mudar a estrutura dos dados ao longo do tempo sem quebrar quem lê ou quem escreve. Compatibilidade retroativa significa que o código novo lê dados antigos. Compatibilidade para frente significa que o código antigo lê dados novos. Encodings baseados em schema, como Protocol Buffers, Thrift ou Avro, ajudam nos dois casos. O artigo só diz que o time planeja uma evolução de schema mais segura, sem dizer como.

A: {Serious, leaning in} Beleza, os trade-offs. Me fala os grandes.

B: {Calm, explaining} Primeiro, um core combinado. Costuma ser o primeiro build mais rápido, mas as cargas não conseguem escalar de forma independente, e as falhas se espalham. A correção é separar os caminhos de execução e manter um fluxo de trabalho compartilhado por cima.

A: {Thoughtful} E segundo, complexidade em cada consumidor?

B: {Explaining} Isso. Cada consulta e cada job faz a própria filtragem. A correção é fazer isso uma vez só na data plane compartilhada. Mas aí a camada compartilhada vira uma dependência comum da qual todo consumidor depende.

A: {Surprised, but not laughing} Então uma camada compartilhada remove duplicação, mas também vira um lugar que você precisa governar. |Uhum.|

B: {Calm} E terceiro, replay acoplado como caso especial. Isso normalmente quer dizer que a lógica de detecção é mantida duas vezes, e as duas cópias podem divergir.

A: {Warm, summarizing} <long pause> Aqui vai o resumo. A Pinterest dividiu o Guardian em análise, processamento contínuo e replay, então cada carga escala sozinha. Uma consulta GSQL V2 vira SQL do StarRocks ou FlinkSQL, então os analistas mantêm um fluxo só. E a data plane compartilhada faz o split de streams uma vez, em vez de em cada job.

A: {Calm, closing} Duas perguntas pra levar com vocês. <short pause> Primeira: se um time é dono das streams compartilhadas e da camada de tradução, quem decide quais famílias de eventos ganham substreams próprias, e como isso é revisado? <short pause> Segunda: em que partes dos seus próprios sistemas um caminho de replay separado poderia, discretamente, divergir do caminho ao vivo?
