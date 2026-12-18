---
type: Article Summary
title: Como a Meltwater aumentou o desempenho do Elasticsearch com o AWS Graviton4
description: A Meltwater migrou a camada warm do seu Elasticsearch das instâncias I3en para as I8ge baseadas em Graviton4, reduzindo o número de nós em 13% sem nenhuma alteração de código.
resource: https://aws.amazon.com/blogs/architecture/how-meltwater-boosted-elasticsearch-performance-with-aws-graviton4/
tags:
- cloud-infra
- scalability
- latency-throughput
- object-storage
- availability-reliability
- cloud-computing
- finops
- tiered-storage
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-18T06:47:00-03:00'
sources:
- resource: https://aws.amazon.com/blogs/architecture/how-meltwater-boosted-elasticsearch-performance-with-aws-graviton4/
  title: How Meltwater boosted Elasticsearch performance with AWS Graviton4
  author: AWS Architecture Blog
status: stable
source_url: https://aws.amazon.com/blogs/architecture/how-meltwater-boosted-elasticsearch-performance-with-aws-graviton4/
source: AWS Architecture
source_type: blog
published: '2026-12-07'
domain: cloud-infra
concepts:
- scalability
- latency-throughput
- object-storage
- availability-reliability
- cloud-computing
- finops
- tiered-storage
selected_by: theme
content: open
complete: 'yes'
lang: pt-br
translation_of: /notes/cloud-infra/2026-12-18-how-meltwater-boosted-elasticsearch-performance-with-aws-gra.md
notion_url: https://app.notion.com/p/43abaf74172d81e68ffac0a4c2a8bd5c
---

## 🎯 Tese central
Mover a maior camada do Elasticsearch da Meltwater das instâncias I3en para as I8ge baseadas em Graviton4 melhorou o desempenho de busca, indexação e análise e reduziu o número de nós em 13%, sem nenhuma alteração de código da aplicação.

## 🧭 Por que o autor escreveu
A camada warm da Meltwater, a maior e a mais intensiva em recursos de um cluster com mais de 300 nós, rodava em instâncias I3en baseadas em Intel já antigas, que estavam sobrecarregadas pelo crescimento dos dados e do volume de buscas. O artigo descreve como a equipe moveu essa camada para o hardware Graviton4 como uma mudança apenas de infraestrutura e o que ganhou com isso. Se a tese se sustentar, um cluster de busca baseado em JVM pode obter um grande ganho de desempenho e eficiência apenas com a troca de geração de hardware.

## Introdução
A Meltwater começou a avaliar as instâncias Amazon EC2 baseadas em AWS Graviton4 no início de 2025, como próximo passo de uma jornada de adoção do Graviton que já dura vários anos. No início de 2026, a migração da camada de armazenamento warm estava concluída. A plataforma é um cluster Elasticsearch autogerenciado com mais de 300 nós, na região AWS Europe (Ireland). Ele ingere bilhões de novos documentos por dia, vindos de mais de 250.000 fontes, e atende milhões de requisições de busca. As instâncias I3en da camada warm davam sinais de sobrecarga, e manter a latência de busca abaixo de um segundo estava cada vez mais difícil com esse hardware. A equipe avaliou as instâncias Amazon EC2 I8ge como substitutas: instâncias otimizadas para armazenamento, com processadores Graviton4 e SSDs AWS Nitro de 3ª geração.

> 🔎 Contexto adicionado: AWS Graviton é a família de processadores baseados em Arm da AWS. A "transição para Arm64" mencionada no artigo se refere à mudança da carga de trabalho da arquitetura x86 para essa arquitetura.

## Sobre a Meltwater
A Meltwater se apresenta como uma empresa de inteligência de mídia. Ela cobre notícias online, redes sociais, rádio, TV e impressos, e atende mais de 27.000 clientes no mundo todo com insights em tempo real. O artigo destaca que a camada de busca é a parte que os usuários finais sentem diretamente, por isso a camada warm foi escolhida como alvo da migração.

## Contexto: a arquitetura Elasticsearch da Meltwater
O cluster é dividido em quatro camadas, cada uma ajustada para um padrão de acesso diferente.

### Camada hot
A camada hot cuida da indexação em tempo real e das consultas mais sensíveis à latência, em instâncias otimizadas para computação com armazenamento NVMe local. Ela mudou várias vezes: C6gd, depois C7gd, depois M7gd (quando a equipe precisou de mais RAM), depois I8g (enquanto a M8gd ainda não estava disponível de forma geral em Ireland) e, por fim, M8gd, disponível de forma geral em Ireland desde março de 2026. O artigo mostra que o hardware dessa camada passou por várias gerações do Graviton.

### Camada warm
A camada warm armazena a maior parte dos dados pesquisáveis. Ela atende a maior parte do volume diário de buscas e tem o maior número de instâncias. Antes, rodava em 204 instâncias I3en, uma geração lançada pela primeira vez em 2019. A Meltwater começou 2025 com 165 nós I3en.6xlarge e precisou escalar para 204 ao longo do ano, porque a carga de busca não parava de crescer.

### Camada cold
A camada cold guarda dados mais antigos, consultados com menos frequência. Ela sempre rodou em instâncias Is4gen, que são baseadas em Graviton, e nunca em Intel.

### Camada vetorial
A camada vetorial dá suporte a cargas de busca vetorial, incluindo o cluster por trás do agente multi-turno da Meltwater. Ela roda em instâncias I8g.

A camada warm foi o principal alvo da migração para o Graviton4, por causa da sua escala e do seu efeito direto no desempenho da busca para o usuário final.

## Por que o Graviton4
A equipe avaliou instâncias Graviton4 otimizadas para armazenamento como substitutas da camada warm, com base em três fatores.

### Densidade de armazenamento e throughput de E/S
A I8ge oferece uma razão entre vCPUs e armazenamento comparável à I3en, e seu desempenho de NVMe é bem superior graças aos SSDs Nitro de 3ª geração.

### Geração do processador
O Graviton4 melhora a capacidade de computação por vCPU em relação aos processadores Intel das I3en, que o artigo descreve como tendo sete anos.

### Compatibilidade operacional
A implantação do Elasticsearch da Meltwater roda em Linux, sem dependências específicas de x86, então a migração para Arm64 era esperada como simples.

## Abordagem de migração
A migração foi executada em fases ao longo de várias semanas.

> 🔎 Contexto adicionado: as etapas datadas abaixo vão de agosto de 2025 a março de 2026. "Várias semanas" descreve as fases de troca, não o projeto inteiro, que incluiu meses de benchmarking e de espera por capacidade.

### Benchmarking
De agosto a dezembro de 2025, a Meltwater rodou instâncias I8ge em um ambiente de desenvolvimento, com cargas equivalentes às de produção. Os benchmarks cobriram busca, indexação e análise.

### Coordenação de capacidade
A I8ge ainda não estava disponível de forma geral na região Europe (Ireland), então a Meltwater trabalhou com a AWS para garantir reservas de capacidade em várias Zonas de Disponibilidade. As instâncias chegaram em fases: um primeiro lote em janeiro de 2026, e mais em fevereiro e março de 2026.

### Migração de dados em um fim de semana
Em janeiro de 2026, ao longo de um único fim de semana, a Meltwater desativou 136 instâncias I3en e adicionou 120 instâncias I8ge. A camada warm passou de 204 I3en para 68 I3en mais 120 I8ge. O fim de semana foi escolhido porque o tráfego é menor, então a equipe podia verificar a estabilidade do cluster antes de o pico de tráfego dos dias úteis voltar.

### Expansão incremental
De fevereiro a março de 2026, à medida que mais capacidade de I8ge ficava disponível em uma terceira Zona de Disponibilidade, a Meltwater adicionou mais 60 instâncias I8ge e encerrou as últimas instâncias I3en.

### Conclusão da migração
Em março de 2026, a migração da camada warm terminou com cerca de 180 instâncias I8ge substituindo as 204 I3en originais. O resumo do artigo é "menos nós atendendo os mesmos dados com desempenho melhor". Não foram necessárias alterações de código da aplicação, e a migração foi puramente em nível de infraestrutura.

## Resultados
A migração produziu ganhos mensuráveis em desempenho, eficiência operacional e custo. As subseções abaixo seguem a ordem do artigo.

## Desempenho

### Latência de busca e agregação
Sob carga de pico, o sistema com I8ge manteve o tempo mediano de busca abaixo de 1 segundo, enquanto o sistema com I3en tinha dificuldade para ficar abaixo de 5 segundos. A diferença aumenta sob estresse, e é maior na mediana quando a carga sobe. As cargas da Meltwater combinam busca com agregações, então esses números refletem o desempenho combinado de busca mais agregação que os usuários finais percebem.

> Figura 1 (conforme a legenda): a soma do tempo de busca em todos os nós da camada warm. Em novembro de 2025, a camada tinha 204 nós I3en.6xlarge. Em abril de 2026, tinha 180 nós I8ge.6xlarge. A carga oscilou durante a implantação e cresceu de forma constante desde janeiro de 2026, então os 180 nós de abril atendem cerca de 30% mais volume de consultas, gastando menos tempo de busca combinado do que os 204 nós gastaram em dezembro e no início de janeiro.

### Latência de busca no percentil 95
Comparando maio de 2026 (I8ge) com dezembro de 2025 (I3en), usando um deslocamento de tempo de 6 meses, a latência no pior caso do percentil 95 é significativamente melhor no Graviton4.

> Figura 2 (conforme a legenda): latência de busca no percentil 95, em segundos. Dezembro de 2025 (era I3en) está em vermelho e maio de 2026 (era I8ge) está em amarelo. O artigo observa que essa visão de produção também inclui a mudança da camada hot de I8g para M8gd, que ajuda consultas de intervalos de tempo curtos.

### Benchmark controlado (julho de 2025)
Com a mesma carga, no mesmo momento, em 2 nós I3en e 2 nós I8ge, a latência mediana das I8ge foi consistentemente menor. Esta é a comparação mais limpa do artigo, porque evita a variável da camada hot.

> Figura 3 (conforme a legenda): latência mediana de busca sob carga idêntica, 2 nós I3en (vermelho) contra 2 nós I8ge (amarelo), em julho de 2025.

### Throughput de consultas
Uma I8ge.6xlarge atende mais de 100% a mais de consultas por segundo do que uma I3en.6xlarge, ainda entregando melhor latência mediana e no percentil 95.

### Throughput de indexação
Os documentos indexados por segundo por núcleo aumentaram 100%.

### Visão geral
O artigo resume a camada warm como tendo mais de 2x o desempenho das I3en em busca, indexação e análise.

### Camada vetorial (M7gd para I8g)
O cluster vetorial foi de 35 instâncias M7gd.16xlarge para 30 instâncias I8g.8xlarge. Isso gerou uma redução de custo de 33%. Os discos das I8g são 4x maiores do que os de uma M7gd de tamanho equivalente, o que tornou possíveis filtros e consultas sobre os campos de corpo e de entrada, que dependem desse armazenamento local extra. Isso ampliou o conjunto de funcionalidades dos agentes de busca com IA da Meltwater. A latência no percentil 95 das consultas semanais é geralmente menor nas I8g, com picos ocasionais em que as I8g são mais lentas, porque a frota menor tem menos núcleos de CPU no total.

### Camada cold para frozen (Is4gen para searchable snapshots no S3)
A Meltwater desativou todas as instâncias Is4gen, cerca de 100 nós, e moveu os dados mais antigos para o recurso searchable snapshots do Elastic, apoiado no Amazon S3. Armazenamento e computação ficam desacoplados: os dados antigos ficam no S3 e continuam totalmente consultáveis. O artigo informa uma economia anual de US$ 500.000 e diz que os dados históricos continuam pesquisáveis com latência aceitável para os padrões de acesso típicos a conteúdos antigos.

> 🔎 Contexto adicionado: um searchable snapshot é um recurso do Elasticsearch que armazena os dados de um índice em um repositório de snapshots, aqui o S3, e ainda permite consultá-los sem restaurá-los nos nós locais.

## Eficiência operacional

### Redução de nós
180 instâncias I8ge substituíram 204 instâncias I3en, uma redução de 13% no número de nós, mantendo a mesma capacidade de dados. Isso significa menos nós para monitorar, aplicar patches e substituir.

> 🔎 Contexto adicionado: 180 em 204 representa uma redução de cerca de 11,8% em conta simples. O número de 13% do artigo é reportado aqui como foi escrito.

### Zero downtime
A migração não teve nenhuma interrupção de serviço. Os dados foram rebalanceados entre os novos nós enquanto o cluster continuava atendendo o tráfego de produção.

### Zero alterações de código
O artigo informa que não houve mudanças na configuração do Elasticsearch, no código da aplicação ou nos pipelines de deploy.

## Custo

### Custo da camada warm
A redução de 204 para cerca de 180 instâncias, somada ao melhor custo-desempenho do Graviton4, produziu uma redução de 8% no custo da camada warm.

### Savings Plans
As instâncias I8g e I8ge chegaram à disponibilidade geral na região Europe (Ireland) em fevereiro de 2026. Os AWS Savings Plans agora se aplicam a elas, o que o artigo apresenta como uma oportunidade extra de otimização de custo.

## Adoção mais ampla do Graviton na Meltwater
A migração da camada warm faz parte de uma estratégia mais ampla de adoção do Graviton. O artigo liga a eficiência de infraestrutura à agilidade do negócio: ela permite que a Meltwater escale sua plataforma de inteligência de mídia enquanto controla os custos. A Meltwater também está avaliando as instâncias Graviton de próxima geração à medida que elas se tornam disponíveis.

## Lições aprendidas

### Faça benchmark com cargas representativas primeiro
A Meltwater rodou a I8ge com dados e padrões de consulta equivalentes aos de produção por vários meses antes de se comprometer. Isso eliminou a incerteza da decisão.

> ❌ **Antipadrão — comprometer-se com novo hardware só com base na ficha técnica:** decidir um tipo de instância pelas especificações anunciadas sem testá-la antes com os próprios dados e padrões de consulta. **Por que as pessoas fazem isso:** a ficha técnica parece uma aposta segura. **Consequência:** a equipe não consegue saber se o ganho se sustenta para a sua carga de trabalho. **Correção:** faça benchmark do candidato com cargas equivalentes às de produção antes, como a Meltwater fez.

> 🔎 Contexto adicionado: o artigo não descreve isso como um antipadrão. Trata-se de uma inferência a partir do contraste da lição entre fazer benchmark e se comprometer sem ele.

### Planeje a disponibilidade regional das instâncias
Novos tipos de instância podem não estar disponíveis em todas as regiões ou Zonas de Disponibilidade no lançamento. A Meltwater trabalhou com a AWS para coordenar reservas de capacidade antes da disponibilidade geral, o que exigiu tempo de antecedência e planejamento.

> ❌ **Antipadrão — assumir disponibilidade no dia do lançamento:** tratar um novo tipo de instância como implantável em todo lugar no dia em que é anunciado. **Por que as pessoas fazem isso:** é uma suposição normal para famílias de instâncias maduras. **Consequência:** a migração trava à espera de capacidade. **Correção:** garanta reservas de capacidade cedo e planeje uma entrega em fases, como a Meltwater fez.

> 🔎 Contexto adicionado: este antipadrão é inferido da lição, não apresentado como tal pelo autor.

### Migre em janelas de baixo tráfego
Rodar a grande movimentação de dados em um fim de semana permitiu à equipe verificar a saúde do cluster antes do pico de tráfego dos dias úteis. O artigo apresenta isso como uma forma de reduzir riscos.

### Menos nós, mais capazes, simplificam a operação
A passagem de 204 para cerca de 180 instâncias reduziu a superfície operacional. Há menos nós para monitorar, aplicar patches e substituir, sem perda de capacidade ou desempenho.

### Migrações de Graviton para Elasticsearch são apenas de infraestrutura
O Elasticsearch roda na JVM, e a implantação da Meltwater não tinha dependências específicas de x86, então a migração não precisou de alterações de código. O artigo diz que equipes com cargas de trabalho semelhantes baseadas em JVM podem esperar uma experiência comparável.

## Perspectivas
A Meltwater vai continuar avaliando novos tipos de instância AWS baseados em Graviton à medida que forem disponibilizados. Com a transformação da camada cold concluída, a equipe está explorando a arquitetura stateless do Elastic para futuros designs de cluster. O artigo reforça que a mudança na camada cold economizou US$ 500.000 por ano ao substituir os nós Is4gen por searchable snapshots apoiados no S3.

O artigo encerra esta seção com uma citação de Karl Neyvaldt, Director of Search na Meltwater. Os pontos mais importantes dela são:

### Os benchmarks superaram as expectativas
A Meltwater esperava que a I8ge fosse mais rápida que a I3en, mas ficou "positivamente surpresa" com o quanto ela foi melhor em todos os aspectos que a equipe considera. Terminados os benchmarks, a prioridade passou a ser garantir capacidade de I8ge suficiente na região certa o mais rápido possível.

### Crescimento da demanda durante a espera
A Meltwater lançou funcionalidades populares no fim de 2025, o que aumentou a carga do sistema. A equipe precisou elevar sua estimativa de quantas instâncias I8ge seriam necessárias, em mais de 30%, enquanto esperava pela chegada delas.

### Suporte do fornecedor
A citação atribui à AWS Enterprise Support e ao Technical Account Manager da equipe o mérito de tornar a transição mais rápida e mais fácil de planejar.

## Conclusão
A conclusão do artigo repete o resultado central: migrar a camada warm de um cluster Elasticsearch com mais de 300 nós de I3en para I8ge melhorou o desempenho de busca, indexação e análise e reduziu o número total de nós em 13%. A mudança não exigiu alterações de código e não teve downtime. Os ganhos também ajudaram a Meltwater a redesenhar a camada cold, o que levou a economia anual total a US$ 500.000. Considerando todas as camadas, o número total de nós caiu 23%. A recomendação do artigo é que organizações que rodam Elasticsearch em grande escala, ou cargas semelhantes intensivas em armazenamento, podem usar instâncias baseadas em Graviton4 como um caminho direto para melhor desempenho e eficiência. O artigo indica a documentação dos tipos de instância AWS Graviton e das instâncias Amazon EC2 otimizadas para armazenamento.

## Sobre os autores

### Zubin Thomas
Zubin é Senior Technical Account Manager na AWS. Ele ajuda clientes de mídia e entretenimento a otimizar o desempenho, o custo e a resiliência de suas cargas de trabalho.

### Karl Neyvaldt
Karl é Director of Search na Meltwater. Ele lidera a arquitetura e a visão de uma plataforma baseada em Elasticsearch na escala de petabytes e trabalha com uma equipe de cerca de 20 engenheiros.

### Helior Colorado
Helior é Senior Solutions Architect na AWS. Ele ajuda clientes a projetar e construir arquiteturas escaláveis e com bom custo-benefício.

## 🧠 Modelos mentais

### Faça benchmark com carga no formato de produção
**O modelo:** um novo tipo de instância é uma hipótese sobre a sua carga de trabalho, e só um teste com dados e padrões de consulta representativos pode confirmá-la. Os benchmarks do artigo rodaram por meses com dados equivalentes aos de produção.
**Como aplicar:** antes de se comprometer com uma mudança de hardware, reproduza a sua mistura real de consultas e indexação no candidato e meça a latência mediana e a de cauda sob carga.

### Troca em fim de semana para clusters com estado
**O modelo:** ao mover dados entre nós, agende a movimentação em massa na janela de menor tráfego, para que a equipe possa verificar a estabilidade antes que a demanda de pico volte.
**Como aplicar:** escolha a janela mais tranquila, ensaie o rebalanceamento e defina verificações de saúde explícitas para confirmar a estabilidade antes do próximo pico.

### Desacople armazenamento de computação para dados antigos
**O modelo:** a mudança da camada cold do artigo move dados antigos para armazenamento de objetos, mantendo-os consultáveis, então você deixa de pagar por armazenamento local denso para guardar dados raramente consultados.
**Como aplicar:** classifique os dados pela frequência de acesso e mova a parcela fria para um armazenamento mais barato que a camada de consulta ainda consiga alcançar.

## 🔑 Principais aprendizados
- Mover a camada warm de I3en para I8ge reduziu a latência mediana de busca sob carga de pico de mais de 5 segundos para menos de 1 segundo, segundo o artigo.
- A migração da camada warm dobrou o throughput de indexação por núcleo e mais que dobrou o throughput de consultas por nó, sem alterações de código da aplicação.
- O número de nós caiu 13% (de 204 para cerca de 180) na camada warm, com zero downtime, e o custo da camada warm caiu 8%.
- O planejamento de capacidade foi a parte difícil: a disponibilidade de instâncias por região e Zona de Disponibilidade, e um crescimento de demanda de mais de 30% durante a espera, moldaram o cronograma.
- Mover a camada cold dos nós Is4gen para searchable snapshots apoiados no S3 economizou US$ 500.000 por ano, mantendo os dados antigos consultáveis.
- Faça benchmark com cargas equivalentes às de produção, migre em uma janela de baixo tráfego e garanta capacidade antes da disponibilidade geral.

## 🏛️ Para o Kenji
Esta é a sua interpretação, não a do autor. No trabalho de um arquiteto, a parte transferível é a sequência: fazer benchmark com a sua própria carga, reservar capacidade cedo e migrar em uma janela de baixo tráfego. Tudo isso pode ser registrado em um registro de decisão de capacidade e migração. A pergunta que surge é como você saberia cedo se uma mudança de geração de hardware vai se sustentar para a sua carga de trabalho, e não apenas para um benchmark controlado, algo que os próprios resultados de produção do artigo só respondem em parte.

## 📚 Plano de leitura
### No artigo
- O artigo não contém hiperlinks. Ele cita o AWS Graviton e os tipos de instância Amazon EC2 otimizados para armazenamento na conclusão, sem URLs, então use esses nomes para encontrar as páginas oficiais.
### Para aprofundar
- Processadores AWS Graviton, para entender a família baseada em Arm em que esta migração se apoia.
- Tipos de instância Amazon EC2 otimizados para armazenamento, incluindo I8ge e I3en, para comparar as opções de armazenamento e de E/S que o artigo avaliou.
- Searchable snapshots do Elastic apoiados no Amazon S3, para ver como a camada cold mantém os dados consultáveis fora dos discos locais.

## 🔗 Conceitos
- [Escalabilidade (vertical e horizontal)](/pt-br/concepts/backend-systems/scalability.md)
- [Latência, throughput e latência de cauda](/pt-br/concepts/backend-systems/latency-throughput.md)
- [Armazenamento de objetos](/pt-br/concepts/cloud-infra/object-storage.md)
- [Disponibilidade e confiabilidade](/pt-br/concepts/backend-systems/availability-reliability.md)
- [Computação em nuvem](/pt-br/concepts/cloud-infra/cloud-computing.md)
- [FinOps e custo de nuvem](/pt-br/concepts/cloud-infra/finops.md)
- [Armazenamento em camadas](/pt-br/concepts/cloud-infra/tiered-storage.md)
