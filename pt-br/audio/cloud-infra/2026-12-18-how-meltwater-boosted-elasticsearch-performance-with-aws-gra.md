---
type: Narration
title: Como a Meltwater melhorou a performance do Elasticsearch com o AWS Graviton4
description: Episódio de áudio (cerca de 7 minutos) sobre a nota "Como a Meltwater melhorou a performance do Elasticsearch com o AWS Graviton4".
narrates: /notes/cloud-infra/2026-12-18-how-meltwater-boosted-elasticsearch-performance-with-aws-gra.md
lang: pt-br
order: 3
est_minutes: 7
style: dialogue
translation_of: /audio/cloud-infra/2026-12-18-how-meltwater-boosted-elasticsearch-performance-with-aws-gra.md
---
A: {Upbeat, curious, leaning in} O tema de hoje é "How Meltwater boosted Elasticsearch performance with AWS Graviton4", do AWS Architecture Blog, publicado no início de dezembro. <short pause> Por que um arquiteto deveria se importar?

B: {Calm, confident} Porque é um caso limpo de uma mudança de hardware resolvendo um problema sério de busca. A Meltwater roda um cluster de Elasticsearch self-managed com mais de trezentos nós, e migrou o seu tier mais importante para instâncias novas sem mudar uma linha de código da aplicação.

A: {Surprised, half laughing} Sem mudança de código? Num cluster desse tamanho?

B: {Measured} Essa é a afirmação. <short pause> Uma ressalva: a equipe da AWS coescreveu o texto, então trate os números como o relato do próprio fornecedor. |Uhum.|

A: {Curious, leaning in} Entendi. Então qual é a grande ideia?

B: {Calm, explaining with natural pauses} Mover o maior tier das instâncias I3en, baseadas em Intel, para instâncias I8ge, baseadas em Graviton4, melhorou busca, indexação e analytics, e cortou o número de nós em treze por cento. <short pause> Mesmos dados, menos máquinas, buscas mais rápidas.

A: {Gentle, checking} Então: menos máquinas, mesmos dados, busca mais rápida.

B: {Affirming} Exato.

A: {Curious, a little skeptical} Me explica. Por que esse tier?

B: {Patient, plain-language} Um cluster tem quatro tiers, cada um ajustado para um padrão de acesso diferente. O hot tier cuida da indexação em tempo real. O cold tier guarda dados antigos consultados com menos frequência. O warm tier armazena a maior parte dos dados pesquisáveis, tem a maior quantidade de instâncias e é o que os usuários finais sentem mais diretamente. <short pause> Então foi aí que a migração aconteceu.

A: {Quick, intrigued} Um parêntese rápido: o que é Graviton?

B: {Calm} É a família de processadores da própria AWS, baseada no design Arm e não no design x86 da Intel, que a maioria dos servidores usa. O artigo chama a mudança de transição para Arm64. <short pause> A verdadeira pergunta era se o software rodaria bem nela.

A: {Relaxed} E rodou?

B: {Confident} A implantação da Meltwater roda em Linux, sem dependências específicas de x86. O Elasticsearch roda na Java Virtual Machine, ou JVM, então a migração era esperada como direta. |Pois é.| Por isso o artigo trata aquilo como uma mudança só de infraestrutura.

A: {Thoughtful, leaning in} Antes de migrar, eles simplesmente compraram o hardware novo?

B: {Calm, measured} Não. <short pause> De agosto a dezembro de 2025, rodaram instâncias I8ge num ambiente de dev, com cargas equivalentes às de produção, cobrindo busca, indexação e analytics. Meses de benchmarks antes de se comprometer.

A: {Dry, understated} Meses. Ok, isso é teste sério.

B: {Explaining} O outro obstáculo era oferta. A I8ge ainda não estava disponível de forma geral na região da Irlanda. Então a Meltwater trabalhou com a AWS para reservar capacidade em várias zonas de disponibilidade, que são data centers separados dentro de uma região. <short pause> As instâncias chegaram em fases, a partir de janeiro de 2026.

A: {Surprised, half laughing} E a virada? Tudo de uma vez?

B: {Calm} Em um único fim de semana, em janeiro. Desativaram 136 instâncias I3en e adicionaram 120 I8ge. <short pause> Fins de semana têm menos tráfego, então a equipe pôde checar a estabilidade antes que a carga de pico dos dias úteis voltasse. |Uhum.| O resto da troca rodou por fevereiro e março.

A: {Impressed, leaning in} Agora os números. Quanto é o ganho de velocidade?

B: {Confident} Sob carga de pico, o tempo mediano de busca ficou abaixo de um segundo, enquanto o sistema antigo mal conseguia ficar abaixo de cinco. <short pause> A vazão de consultas por instância subiu mais de cem por cento, e a indexação por núcleo dobrou. O resumo do artigo é mais que o dobro de performance em busca, indexação e analytics.

A: {Curious} Mediana é a requisição típica, né? Tem alguma pegadinha nas lentas?

B: {Explaining} Boa pergunta. Latência é quanto tempo leva uma requisição. Throughput é quantas terminam por unidade de tempo. Latência de cauda é a ponta lenta da distribuição. <short pause> Sistemas grandes batem nessa ponta lenta com muito mais frequência do que as médias sugerem. O artigo também relata a latência no 95º percentil, que é a cauda, como significativamente melhor no Graviton4.

A: {Intrigued} E o que aconteceu com os dados antigos do cold tier?

B: {Calm} A Meltwater desativou todas as instâncias Is4gen, cerca de cem nós, e moveu os dados antigos para os searchable snapshots da Elastic, apoiados no Amazon S3. <short pause> S3 é armazenamento de objetos, que guarda os dados como objetos nomeados acessados via HTTP, e não como arquivos numa árvore de diretórios. Armazenamento e computação ficam desacoplados, então os dados antigos continuam consultáveis sem nós locais.

A: {Surprised, half laughing} E a economia?

B: {Matter-of-fact} O artigo relata quinhentos mil dólares por ano, só com a mudança do cold tier.

A: {Practical, thinking aloud} Onde isso apareceria num sistema que eu projeto?

B: {Calm, relaxed} Em qualquer lugar onde você roda um cluster JVM grande e pesado em armazenamento. <short pause> A parte transferível é a sequência: fazer benchmark com a sua própria carga, reservar capacidade cedo e migrar numa janela de pouco tráfego. O cold tier traz uma segunda lição: fazer tiering por padrão de acesso economiza dinheiro.

A: {Serious, leaning in} Certo, o que devemos observar?

B: {Cautious} Duas armadilhas. <short pause> Primeiro, se comprometer com hardware novo só pelas fichas técnicas. O ganho pode não se sustentar na sua carga. Segundo, presumir disponibilidade no dia do lançamento. Tipos de instância novos podem não estar em todas as regiões no lançamento, e uma migração pode travar esperando capacidade.

A: {Thoughtful} E do lado da demanda?

B: {Explaining} Ela continuou subindo. A Meltwater lançou funcionalidades populares no fim de 2025, e a equipe precisou elevar a estimativa de instâncias I8ge necessárias em mais de trinta por cento enquanto esperava.

A: {Wry, half laughing} Então o alvo continuava se mexendo.

B: {Measured} Isso. <short pause> Mais uma coisa: cento e oitenta de duzentos e quatro é mais perto de doze por cento do que de treze. O artigo relata treze, então leia o número do destaque com um pouco de cuidado.

A: {Calm, summarizing} Recapitulando. A Meltwater migrou seu tier warm do Elasticsearch para instâncias Graviton4 sem mudanças de código e com zero downtime. Benchmarks com cargas reais, reserva de capacidade com antecedência e migração numa janela tranquila fizeram isso funcionar. Mover os dados antigos para searchable snapshots apoiados no S3 economizou cerca de meio milhão de dólares por ano.

<long pause>

A: {Reflective, slow} Duas perguntas para pensar. <short pause> Primeiro, como você saberia cedo que uma mudança de hardware se sustenta na sua carga, e não só num benchmark controlado? <short pause> Segundo, o que você precisaria para manter os seus próprios dados frios consultáveis e baratos?
