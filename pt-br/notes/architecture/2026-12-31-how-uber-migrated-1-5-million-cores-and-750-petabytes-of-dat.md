---
type: Article Summary
title: "Como a Uber migrou 1,5 milhão de cores e 750 petabytes de data lake para a nuvem"
description: "A Uber levou seu data lake de lotes de 750 PB para o GCP executando dois lakes como um único namespace, com replicação por dataset e autoridade de escrita única."
resource: https://www.uber.com/us/en/blog/uber-data-lake/
tags:
- architecture
- technology-architecture
- data-warehouse-lake-lakehouse
- replication-partitioning
- consistency-models
- etl-elt-pipeline
- cloud-deployment-models
- dry-run
- object-storage
- metadata-catalog
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-31T06:47:00-03:00'
sources:
- resource: https://www.uber.com/us/en/blog/uber-data-lake/
  title: How Uber Migrated 1.5 Million cores and 750 Petabytes of Datalake to the Cloud
  author: Kartik Bommepally, Vijay Mann, Abhi Khune
status: stable
source_url: https://www.uber.com/us/en/blog/uber-data-lake
source: Uber Engineering
source_type: blog
published: '2026-12-14'
domain: architecture
subdomain: technology-architecture
concepts:
- data-warehouse-lake-lakehouse
- replication-partitioning
- consistency-models
- etl-elt-pipeline
- cloud-deployment-models
- dry-run
- object-storage
- metadata-catalog
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/447baf74172d81b2bdd7c152c6a2555d
lang: pt-br
translation_of: /notes/architecture/2026-12-31-how-uber-migrated-1-5-million-cores-and-750-petabytes-of-dat.md
---

## 🎯 Tese central
Uber moveu todo o seu data lake de lotes para o GCP executando os lakes on-prem e na nuvem como um único namespace durante a transição, decidindo a replicação por dataset e dando a cada dataset exatamente um ambiente com autoridade de escrita.

## 🧭 Por que o artigo foi escrito
A plataforma de dados em lote da Uber precisou sair das suas zonas Hadoop on-prem uma zona por vez, com um orçamento fixo de nuvem e um link de rede limitado, enquanto a produção continuava rodando. O artigo defende que a migração foi menos uma cópia de dados e mais um exercício de três anos para fazer dois data lakes funcionarem como um só. Se isso estiver certo, um período híbrido pode ser gerenciado com segurança sem reescrever cada carga de trabalho.

## Introdução
O artigo é o primeiro de uma série e apresenta a arquitetura, os mecanismos de consistência e as abstrações de armazenamento que tornaram o data lake híbrido possível. A Uber migrou seu data lake de lotes de Apache Hadoop on-prem para o Google Cloud Platform (GCP): 750 PB de dados e 1.5 million cores de computação, ao longo de três anos. As últimas zonas on-prem foram desativadas em novembro de 2026, o que concluiu a migração. O trabalho foi feito zona por zona, em 7 zonas on-prem, com um orçamento fixo de nuvem e um link de rede restrito, com cargas de produção rodando o tempo todo.

A Figura 1 (rampa de migração) mostra o progresso em etapas: 10% em dezembro de 2023 (zona 1), 30% no final de 2024 (zonas 2 e 3 desativadas em dezembro de 2024), 50% em junho de 2025 (zona 4), 75% em julho de 2026 (zona 5), 90% em outubro de 2026 (zona 6) e 100% em novembro de 2026 (zona 7). Ela mostra três estados. Antes de 2023 era o data lake on-prem (HDFS, Kerberos). De 2023 a 2026 foi o data lake híbrido (HDFS mais GCS, Kerberos mais GCP IAM). A partir de novembro de 2026 é o data lake na nuvem (GCS, GCP IAM). Spark, Presto, YARN e Kubernetes permaneceram em todos os estados.

### Contexto da migração
A pilha de dados em lote da Uber saiu das zonas on-prem para o GCP como um programa de vários anos. O artigo chama o programa de "Cloudlake migration" e a plataforma híbrida que rodou durante ele de "Cloudlake". A computação foi para zonas na nuvem e o armazenamento foi do HDFS para o GCS. O objetivo era tornar essa mudança invisível para os usuários da plataforma, e as metas anuais de migração precisavam ser cumpridas dentro de quatro restrições:

| Restrição | Descrição | Como atendemos |
|---|---|---|
| Alinhamento com a desativação de zonas on-prem | Toda carga de trabalho e todo dataset de uma zona precisavam ser movidos antes da data de desativação daquela zona | Planejamento de migração no nível de zona, com os pools de recursos de computação como unidade de planejamento |
| Orçamento de capacidade da nuvem | On-prem e nuvem só podiam rodar em paralelo dentro de um orçamento aprovado, então superprovisionar não era uma opção | Replicação seletiva e planejamento que minimizou os dados e pools duplicados entre ambientes |
| Capacidade de rede | A largura de banda entre on-prem e nuvem era limitada | Decisões de replicação por dataset, limites de banda no planejamento e mover automaticamente para a nuvem os pipelines com maior carga de I/O |
| Sem impacto na produção, com zero downtime | As cargas de trabalho continuavam disponíveis e corretas, com apenas um atraso limitado dos dados | Um namespace único nos dois ambientes, um único primary de escrita por dataset, o Routability Service, agendamento baseado em frescor, abstrações de armazenamento e transferências de lotes com rollback |

Tabela 1: Restrições da migração da pilha de dados em lote.

### Data lake híbrido: arquitetura
Cada desativação de zona liberava todos os recursos físicos daquela zona. A unidade de migração era um pool de recursos de computação (uma fila YARN ou um cluster Kubernetes), porque capacidade, cota e responsabilidade são atribuídas nesse nível. Os pools são mapeados para times, mas os dados seguem o lineage, o grafo de dependências de quais pipelines produzem e consomem cada dataset. Mover um pool separava produtores e consumidores entre ambientes, e os datasets muito consumidos tinham consumidores em quase todos os pools.

O resultado foram dois data lakes coexistindo, on-prem e na nuvem, cada um com autoridade sobre parte do namespace. Os datasets na nuvem não eram apenas destinos de replicação, pois as cargas de trabalho produziam novos dados nativamente ali. As dependências cruzavam a fronteira nos dois sentidos: jobs on-prem liam datasets da nuvem e jobs da nuvem liam datasets on-prem.

Cada dependência dessas podia ser atendida remotamente, o que consome banda entre provedores em cada leitura, ou a partir de uma réplica local, o que consome banda a cada mudança e custa armazenamento duplicado mais o trabalho de manter as cópias consistentes. "Remoto" aqui significa entre provedores, não entre regiões, porque as zonas on-prem e de nuvem ficavam na mesma região geográfica. O trade-off se resumia a bytes lidos através da fronteira contra bytes alterados. Um dataset lido por centenas de pipelines e raramente alterado justificava uma réplica. Um dataset grande, reescrito a cada hora mas lido apenas algumas vezes por dia, saía mais barato ser lido remotamente.

O Cloudlake fazia essa escolha por dataset e escondia o resultado atrás de um único namespace lógico. Spark e Presto consultavam tabelas pelo nome, e os dados de uma tabela podiam estar on-prem, no GCP ou em ambos sem que a consulta mudasse. Duas propriedades tornaram isso possível: um namespace que abrangia os dois ambientes, de modo que uma tabela escrita em um era resolvível e legível no outro, e uma política que decidia, por dataset, se uma segunda cópia se justificava.

#### Metadados unificados
Dois Hive Metastores (HMS) federados, um on-prem e outro na nuvem, gerenciavam os metadados das tabelas no namespace unificado. Quando uma carga de trabalho precisava de um dataset do outro ambiente, a federação do HMS resolvia a localização de forma transparente, sem expor a posição física ao job. A replicação entre ambientes era gerenciada pelo HiveSync, que sincronizava incrementalmente os datasets através da fronteira on-prem e nuvem. A replicação era assíncrona e convergia eventualmente, e um serviço de reconciliação pegava as mudanças perdidas. A Figura 2 mostra três tabelas de exemplo (T_1 replicada, T_2 somente on-prem, T_3 somente na nuvem).

### Replicação seletiva
Réplicas completas em todo lugar nunca foram uma opção, porque a capacidade on-prem encolhia a cada zona desativada. A escolha entre uma cópia local e uma leitura remota era feita por dataset, com base no padrão de acesso. A decisão também pesava a capacidade de rede disponível contra o custo de armazenamento e o overhead de consistência que a replicação introduz. O artigo aponta para um blog separado sobre observabilidade de I/O, que explica como os padrões de acesso são medidos nessa escala. Nas zonas mais recentes, essas decisões vieram de um modelo de otimização offline baseado nas ideias do artigo Moirai sobre posicionamento de dados e computação em nuvens híbridas.

A abordagem seletiva produziu três padrões de posicionamento de dados:

- **Replicado (T_1 na Figura 2):** o dataset existe nos dois ambientes. Uma cópia é o primary, para onde se escreve ativamente, e a outra é o secondary, replicada incrementalmente. As cargas de trabalho em qualquer ambiente podem ler a cópia local, sujeitas às restrições de frescor.
- **Somente na nuvem (T_3 na Figura 2):** o dataset existe apenas no GCS. Este é o estado final. Conforme a capacidade do HDFS era desativada, essa categoria crescia a cada zona desativada até que a nuvem tivesse todos os datasets. As cargas de trabalho on-prem leem esses datasets através da fronteira, pela resolução da federação do HMS.
- **Somente on-prem (T_2 na Figura 2):** o dataset existe apenas on-prem e ainda não foi migrado. As cargas de trabalho na nuvem leem através da fronteira até que ele seja migrado ou replicado. Essa categoria encolheu até zero conforme as últimas zonas foram desativadas.

A composição mudava a cada trimestre. Os dados replicados cresceram de menos de 10% no 2º trimestre de 2023 para quase metade no 2º trimestre de 2024, chegando a 54% no início de 2025. Os dados somente na nuvem assumiram então, alcançando cerca de 70% no 2º trimestre de 2025 e mais de 85% no 2º trimestre de 2026. No 4º trimestre de 2026, todo o data lake estava na nuvem.

A Figura 4 (distribuição dos dados) confirma isso: a parcela replicada atinge o pico de cerca de 54% no 1º trimestre de 2025.

#### Garantindo a consistência de escrita
Para cada dataset, exatamente um ambiente detém a autoridade de escrita: o primary. Nenhum outro ambiente pode escrever nele, seja qual for o ambiente que tenha um secondary sincronizado incrementalmente ou nenhuma cópia. Isso é um requisito de correção. Escritas feitas em qualquer lugar que não seja o primary criariam atualizações concorrentes que não podem ser reconciliadas de forma limpa em escala, então as escritas são permitidas apenas no lado primary de cada dataset e bloqueadas em todos os outros. Os mecanismos de consistência abaixo são construídos sobre essa regra.

A Figura 5 (escritas) mostra a regra na prática. T_1 (replicado) e T_2 (somente on-prem) têm o primary on-prem, então inserts são permitidos on-prem e bloqueados no GCP. T_3 (somente na nuvem) tem o primary no GCP, então inserts são permitidos ali e bloqueados on-prem.

#### Ordem de migração não linear
O modelo convencional para migrar uma plataforma de dados segue o grafo de dependências, de baixo para cima (primeiro os consumidores finais, depois as tabelas de origem) ou de cima para baixo (primeiro os datasets de origem, deixando as cargas a jusante acompanharem). Ambos são intuitivos porque os dados cruzam a fronteira em apenas um sentido. A migração da Uber não seguiu esse modelo. Ela avançou em uma ordem não linear que cortava o grafo de dependências em vez de percorrê-lo, por causa de como a capacidade de computação é organizada e liberada.

Cada zona on-prem hospedava pools de computação que precisavam ser completamente esvaziados antes que a zona pudesse ser desativada. As cargas de trabalho de um pool se espalham por muitas partes do grafo de dependências, então seguir o grafo não garantiria que as cargas de um pool migrassem juntas. Isso deixaria os pools parcialmente esvaziados indefinidamente, e um pool parcialmente esvaziado não pode ser desativado. Os pools são dimensionados para a carga de pico, e as cargas em lote atingem o pico em horários diferentes do dia, então mover metade das cargas de um pool não libera metade da sua capacidade. Reduzir um pool cedo demais arrisca falhas de capacidade para as cargas que ficaram para trás.

A migração também seguiu as fronteiras de times e unidades de negócio. Os times migravam suas cargas e datasets juntos, qualquer que fosse a posição no grafo. Isso era operacionalmente pragmático e desacoplou ainda mais a ordem da migração do lineage. O resultado foi que, a qualquer momento, uma carga de trabalho podia depender de datasets em ambientes diferentes, alguns on-prem, alguns na nuvem e alguns replicados nos dois. A divisão era esperada e feita de propósito.

#### Modelo de consistência
A replicação era assíncrona e incremental, então o sistema não oferecia semântica de leitura-após-escrita entre ambientes. Uma carga de trabalho que lesse uma cópia secondary podia ver um estado atrás do primary. O modelo, portanto, era diferenciado por carga de trabalho. Consultas ad hoc e interativas toleravam uma defasagem limitada e podiam ser atendidas pelo ambiente que tivesse uma cópia dentro de limites aceitáveis de frescor. Os pipelines de ETL agendados não podiam, porque a saída de um pipeline é a entrada dos pipelines a jusante, então rodar sobre uma réplica atrasada espalha o erro pelo grafo.

Três mecanismos implementavam isso. Os dois primeiros governavam as leituras, diferindo pela existência ou não de uma cópia local. O terceiro governava quando os pipelines agendados podiam começar.

- **Routability Service (datasets replicados nos dois ambientes):** o serviço acompanhava a saúde de cada dataset em cada ambiente, com base no atraso de replicação em relação ao primary. O agendador de computação usava essa informação para colocar uma consulta onde todos os datasets de origem que ela lê estivessem saudáveis. Se nenhum ambiente se qualificasse, a consulta ainda rodava em uma cópia disponível e o usuário via um aviso de frescor dos dados. Entre os ambientes elegíveis, a alocação ainda podia seguir a disponibilidade de computação, então o frescor atuava como um limite, e não como uma obrigação de enviar toda consulta para a cópia mais atual. Isso pesava mais nos datasets mais populares, já que a computação era dividida entre os ambientes por design. Enviar todas as consultas sobre eles para o lado que tinha o primary sobrecarregaria esse lado enquanto a capacidade do outro ficaria ociosa.
- **Leituras remotas federadas (datasets sem cópia local):** os Hive Metastores dos dois ambientes formavam um namespace federado. Uma tabela sem cópia local continuava resolvível, e a leitura atravessava a fronteira de rede sem nenhuma mudança no job. À medida que as zonas on-prem eram desativadas, mais datasets passavam a existir apenas na nuvem, então as leituras remotas deixaram de ser ocasionais e se tornaram estruturais. O link de rede precisava, portanto, ser gerenciado continuamente. O time monitorava de perto a utilização do link e, de forma reativa, movia automaticamente para a nuvem os pipelines com maior carga de I/O, de modo que a maior parte das leituras pesadas continuasse local.
- **Agendamento baseado em frescor (pipelines de ETL agendados):** antes de um pipeline começar, o agendador verificava a saúde de seus datasets upstream. Se ainda estivessem se atualizando, a execução era retida e verificada de novo, e liberada assim que os upstreams estivessem saudáveis ou após um atraso limitado, de modo que nenhum pipeline esperasse indefinidamente. A elegibilidade era configurável, e pipelines de frequência muito alta eram isentos. O custo era um atraso curto e limitado em troca de uma saída atualizada.

Juntos, esses mecanismos permitiram que a produção continuasse rodando. Nenhuma consulta foi reescrita, nenhum pipeline leu dados atrás do seu upstream sem antes ser retido, e o único custo visível foi um pequeno atraso em algumas execuções. A tarefa restante era tornar a camada de armazenamento invisível para as cargas de trabalho, agora que os dados estavam no GCS e não mais no HDFS.

> ❌ **Anti-pattern: migrar seguindo o grafo de dependências.** Parece mover as cargas de baixo para cima ou de cima para baixo ao longo do lineage. **Por que as pessoas fazem isso:** é o modelo intuitivo, já que os dados cruzam a fronteira em um único sentido. **Consequência:** os pools ficam parcialmente esvaziados, então as zonas não podem ser desativadas. **Correção:** migrar por pool de computação e time, e aceitar um grafo de dependências dividido entre ambientes.

> ❌ **Anti-pattern: réplicas completas em todo lugar.** Parece copiar todo dataset para os dois ambientes. **Por que as pessoas fazem isso:** torna cada leitura local e simples. **Consequência:** o artigo diz que isso nunca foi uma opção, porque a capacidade on-prem encolhia a cada zona e a capacidade da nuvem era orçada. **Correção:** decidir por dataset, usando padrão de acesso, capacidade de rede, custo de armazenamento e overhead de consistência.

> ❌ **Anti-pattern: deixar toda consulta atingir o lado primary.** Parece rotear todas as leituras de datasets populares para o ambiente que tem o primary. **Por que as pessoas fazem isso:** o primary é a cópia mais atual. **Consequência:** esse lado fica sobrecarregado enquanto a capacidade do outro fica ociosa. **Correção:** tratar o frescor como um limite e deixar a alocação seguir a disponibilidade de computação entre as cópias saudáveis.

### Tornando o GCS transparente para as cargas de trabalho existentes
Os mecanismos de consistência pressupunham que, uma vez que uma carga de trabalho fosse roteada para os dados certos, ela podia lê-los ou escrevê-los sem problemas. Essa premissa exigiu uma engenharia significativa. HDFS e GCS têm modelos de objeto, semântica de escrita e convenções de caminho bastante diferentes. Milhares de pipelines e ferramentas existentes foram construídos sobre premissas do HDFS e caminhos fixos acumulados ao longo dos anos. Simplesmente apontá-los para o GCS teria quebrado muitos deles de formas sutis. Em vez de atualizar cada pipeline, o time construiu abstrações de armazenamento que fecharam a lacuna semântica no nível da plataforma.

#### Semântica de escrita do Spark: committers otimizados
O caminho de escrita padrão do Spark no HDFS depende de renomeações atômicas de diretório para confirmar a saída do job. Para o GCS, o Spark passou a usar um committer de arquivos otimizado, que coordena as confirmações de saída por meio de um manifesto em vez de uma renomeação da árvore de diretórios, preservando a semântica de commit da qual os pipelines dependem. O time agora está adotando a API nativa de move de objetos do Google para eliminar o overhead de cópia que ainda resta.

#### Melhorias no conector do GCS
O conector entre os frameworks de computação e o GCS foi estendido com melhorias de rede, principalmente em torno dos endpoints do Private Service Connect (PSC). Eles roteiam o tráfego do GCS pela rede privada do Google, em vez da internet pública.

#### Tradução de caminhos fixos no código
Muitos scripts e configurações de pipeline referenciavam caminhos HDFS diretamente, na forma hdfs://namenode/caminho/para/dados, embutidos em configs de job, definições do agendador e ferramentas. O time registrou um proxy FileSystem que intercepta toda referência a caminho HDFS em tempo de execução, resolve a localização correspondente no GCS a partir do Path Translation Service (PTS), um serviço de mapeamento dedicado, e reescreve o caminho de forma transparente. O modelo de segurança que faz a ponte entre a autenticação Kerberos do HDFS e o GCP IAM, incluindo a troca de tokens, é tratado em um post separado da Uber sobre como proteger data lakes Hadoop no GCS.

### Movendo cargas de trabalho: planejamento e migração em lotes
Cada zona tinha metas para quanto armazenamento e computação precisavam ser liberados até sua data de desativação. Decidir quais pools, pipelines e datasets mover era um problema de planejamento, resolvido com uma formulação de programação linear inteira mista (MILP) da migração de cada zona, construída sobre as ideias do Moirai. Cada carga de trabalho, pool e dataset podia ser posicionado on-prem, na nuvem ou, quando suportado, nos dois. As regras do data lake híbrido viraram restrições rígidas: as cargas de trabalho precisavam rodar onde seus pools estivessem disponíveis, e os datasets precisavam ser graváveis onde seus escritores rodavam. As leituras entre ambientes consumiam banda finita, então o modelo limitava o tráfego nas duas direções ao longo do dia, atendendo às metas de redução de cada zona, e minimizava os dados e pools duplicados entre os ambientes. O solver produziu um plano de migração para a zona inteira.

O plano dizia onde tudo deveria acabar, mas mover as cargas exigia outra abordagem. Como cada dataset tinha um único ambiente escritor autoritativo, pipelines que compartilhavam datasets de saída precisavam migrar juntos, mesmo quando pertenciam a pools diferentes. O pool continuava sendo a unidade de planejamento, mas a unidade de cada movimento passou a ser um lote de pipelines. Partindo de um pipeline, o time identificava seus datasets de saída (incluindo os referenciados por symlinks) e então encontrava recursivamente os outros pipelines que escreviam nesses datasets, até não restar nenhum. O resultado era um lote autocontido que podia migrar com segurança como uma unidade.

Um orquestrador de migração dedicado cuidava de cada lote. Primeiro ele validava o lote com um dry run que não alterava estado. Depois os datasets eram replicados para a nuvem, os pipelines eram pausados no on-prem entre execuções agendadas e deixados para drenar, a autoridade de escrita passava para a nuvem e os pipelines retomavam ali. Após a primeira execução bem-sucedida na nuvem, as cópias da nuvem tornavam-se autoritativas e a replicação era invertida, de nuvem para on-prem, mantendo os consumidores on-prem restantes atualizados. Se a transferência falhasse no meio, o lote era revertido, de modo que nunca ficava meio migrado. Os consumidores não mudavam nada. Continuavam lendo os mesmos nomes de tabela, atendidos por uma réplica local ou por uma leitura remota, e a próxima execução agendada de cada pipeline migrado simplesmente começava na nuvem. Para o dono de um pipeline, uma mudança significava uma pausa entre duas execuções agendadas, e não uma indisponibilidade.

## Conclusão
Mover 750 PB e 1.5 million cores foi menos uma cópia de dados e mais um exercício de três anos de fazer dois data lakes funcionarem como um só. As zonas foram desativadas no seu próprio cronograma, então a plataforma precisou tolerar um grafo de dependências dividido de forma arbitrária entre on-prem e nuvem. Um namespace federado, replicação seletiva e um único primary de escrita por dataset tornaram essa divisão segura. O Routability Service, as leituras remotas federadas e o agendamento baseado em frescor tornaram a consistência eventual viável. As abstrações de armazenamento (committers otimizados do Spark, o conector do GCS e o Path Translation Service) permitiram que as cargas existentes migrassem em grande parte sem modificações. O planejamento por zona decidiu quais pools, pipelines e datasets moveriam dentro dos limites de rede, e a migração em lotes garantiu que nenhum dataset fosse escrito a partir de dois ambientes ao mesmo tempo.

Operacionalmente, a abordagem se sustentou. As atualizações individuais foram replicadas entre on-prem e nuvem com lag P90 abaixo de dois minutos nas duas direções. Pipelines que esperavam entrada completa começaram dentro de uma hora em quatro de cada cinco casos. Cerca de 99% dos pipelines migrados foram movidos sem nenhuma mudança por parte de seus donos. Com a desativação das últimas zonas on-prem, o data lake híbrido cumpriu seu papel. O artigo faz parte de uma série sobre a infraestrutura em larga escala da Uber, e aponta para posts relacionados sobre a modernização da infraestrutura de dados com GCP e sobre data mesh.

### Agradecimentos
O artigo agradece às muitas equipes da Uber e aos parceiros do Google Cloud envolvidos.

## 🧠 Modelos mentais
### Um namespace, duas casas físicas
**O modelo:** uma tabela mantém um nome lógico único que as consultas usam, enquanto seus dados podem estar on-prem, no GCP ou nos dois. A localização pode mudar sem que a consulta mude.
**Como aplicar:** durante qualquer migração, separe o nome e o contrato dos quais os consumidores dependem da localização física, que pode mudar depois.

### Mova a unidade à qual a capacidade está atrelada
**O modelo:** a unidade de migração é a unidade que libera capacidade quando termina. Aqui foi o pool de computação, e não o grafo de dependências, porque um pool metade esvaziado não libera nada.
**Como aplicar:** antes de escolher uma ordem de migração, pergunte o que um movimento concluído libera. Planeje em torno dessa unidade e mova o trabalho em lotes que mantenham juntos os escritores de cada dataset.

### Replique por bytes, não por hábito
**O modelo:** copiar um dataset ou lê-lo remotamente depende de bytes lidos através da fronteira contra bytes alterados. Dados muito lidos e raramente alterados justificam uma réplica. Dados grandes e reescritos com frequência, lidos algumas vezes por dia, saem mais baratos se lidos remotamente.
**Como aplicar:** meça os padrões de acesso por dataset e decida por dataset, não por plataforma.

## 🔑 Principais aprendizados
- A migração levou 750 PB e 1.5 million cores ao longo de três anos, zona por zona, com a produção rodando o tempo todo e a última zona on-prem desativada em novembro de 2026.
- Cada dataset tinha exatamente um ambiente primary autorizado a escrever nele, o que o artigo chama de requisito de correção, porque atualizações concorrentes não podem ser reconciliadas de forma limpa nessa escala.
- A replicação era por dataset: uma réplica quando os bytes lidos através da fronteira superam os bytes alterados, e leituras remotas no caso contrário.
- A consistência era diferenciada por carga de trabalho: leituras ad hoc toleravam defasagem limitada, enquanto o ETL agendado era retido até que seus datasets upstream estivessem saudáveis ou um atraso limitado expirasse.
- A migração seguiu uma ordem não linear por pool de computação e time, porque um pool só libera capacidade quando é completamente esvaziado.
- Os pipelines migraram em lotes autocontidos, com dry run, transferência pausada, rollback em caso de falha e caminho de replicação invertido depois.
- Abstrações de armazenamento, e não reescritas por pipeline, levaram a maior parte das cargas: cerca de 99% dos pipelines migrados foram movidos sem mudanças por seus donos.

## 🏗️ Lente de arquitetura
| Aspecto | Neste artigo |
|---|---|
| Domínios do TOGAF | Tecnologia (HDFS e GCS, pools de computação, o link de rede entre ambientes, endpoints PSC) e Dados (datasets, metadados, lineage, replicação e autoridade de escrita) são centrais. Aplicação cobre Spark, Presto, o agendador, o Routability Service e o orquestrador de migração. Negócio é tocado apenas indiretamente, por meio das fronteiras de times e unidades de negócio que moldam a ordem da migração. |
| Escopo | Segmento ou capacidade: a plataforma de dados em lote. É maior que um projeto e abrange muitos times, mas não é a empresa inteira. |
| Stakeholders e preocupações | Donos de pipelines (uma pausa entre execuções, idealmente nenhuma mudança), consumidores a jusante (os mesmos nomes de tabela), o time da plataforma (correção e reprodutibilidade), donos de capacidade e orçamento (um orçamento fixo de nuvem e as datas de desativação das zonas) e operações de rede (um link limitado e compartilhado). Essas preocupações são declaradas ou claramente implícitas. |
| Frameworks e notações | Nenhum citado. O artigo menciona o artigo Moirai sobre posicionamento de dados e computação, que é um método de otimização e não um framework de arquitetura. TOGAF não é mencionado. |

### Decisões e trade-offs
- **Leitura remota ou réplica local, por dataset:** as opções são leituras entre provedores a cada leitura ou réplicas que custam armazenamento e trabalho de consistência. O artigo escolheu por dataset, decidido por bytes lidos contra bytes alterados, ao custo de uma política e do monitoramento contínuo do link.
- **Um único primary de escrita por dataset:** a opção seria escritas concorrentes nos dois ambientes, com reconciliação depois. O artigo escolheu um único escritor e bloqueou as escritas nos demais, ao custo de as escritas ficarem indisponíveis no lado não primary.
- **Ordem de migração não linear por pool e time:** a opção era a ordem do grafo de dependências, de baixo para cima ou de cima para baixo. O artigo escolheu a ordem por pool e time porque os pools só liberam capacidade quando completamente esvaziados, ao custo de um grafo de dependências dividido entre ambientes.
- **Consistência eventual com três mecanismos:** as opções eram consistência forte entre ambientes ou aceitar defasagem. O artigo escolheu defasagem limitada por meio do Routability Service, das leituras remotas federadas e do agendamento baseado em frescor, ao custo de defasagem em leituras ad hoc e atrasos em algumas execuções agendadas.
- **Tradução de caminhos por proxy em vez de reescrever pipelines:** a opção era atualizar cada pipeline com caminhos HDFS fixos. O artigo escolheu um sistema de arquivos proxy em tempo de execução apoiado por um serviço de mapeamento, ao custo de uma nova dependência em tempo de execução do PTS para cada referência de caminho.
- **Transferência em lote com dry run e rollback:** a opção era mover os pipelines um a um, sem uma etapa de validação. O artigo escolheu lotes, validados primeiro e revertidos em caso de falha, ao custo de uma pausa entre execuções agendadas para todos os pipelines do lote.
- **Committer otimizado agora, move nativo de objetos depois:** o artigo diz que o time está adotando a API nativa de move de objetos do Google para eliminar o overhead de cópia restante, o que indica que o committer atual ainda carrega algum custo de cópia.

### Fundamentos em que se apoia
- [Architecture domain](/pt-br/foundations/architecture-domain.md) — O artigo usa implicitamente a divisão em quatro domínios: seu material de Dados e Tecnologia é muito mais detalhado do que o de Negócio.
- [Data Architecture](/pt-br/foundations/data-architecture.md) — O artigo aplica o conceito a um data lake híbrido, em que os datasets têm localizações, lineage, réplicas e uma única autoridade de escrita; a definição de trabalho descreve os ativos de dados de uma única empresa, então isso é uma extensão para uma plataforma de múltiplos ambientes.
- [Technology Architecture](/pt-br/foundations/technology-architecture.md) — Usado para a pilha de armazenamento HDFS para GCS, os pools de computação, o link de rede e os endpoints PSC, que são os serviços e componentes de tecnologia que a migração precisou manter consistentes.
- [Solution Architecture](/pt-br/foundations/solution-architecture.md) — O programa do artigo é de vários anos e abrange times, o que é mais amplo que o escopo de projeto ou release único da definição de trabalho, então isso é uma extensão de escopo.
- [Architecture](/pt-br/foundations/architecture.md) — O data lake híbrido é uma arquitetura no sentido de trabalho: seus elementos, relações e princípios de design (um namespace, um primary de escrita) governam como ele evolui.

## 🏛️ Para o Kenji
_Esta é uma interpretação, não do autor do artigo._ O artigo é um estudo de caso aprofundado de uma plataforma híbrida em que o plano de migração é moldado pela liberação de capacidade e não pelo lineage, o que é uma lição útil para qualquer arquiteto planejando uma mudança de vários anos. Ele se conecta a disciplinas do MBA como operações e gestão de programas: um orçamento fixo, um cronograma de desativação e uma restrição de zero downtime, tudo tratado com lotes e rollback. A pergunta que ele levanta é: onde mais no seu trabalho de arquitetura a unidade que libera capacidade é diferente da unidade que carrega as dependências, e quem decide qual das duas governa a ordem das mudanças?

## 📚 Plano de leitura
### A partir do artigo
- [HiveSync: building Uber's data lake batch data replication](https://www.uber.com/in/en/blog/building-ubers-data-lake-batch-data-replication-using-hivesync/) — A mecânica da replicação incremental entre ambientes da qual o artigo depende.
- [Moirai: Optimizing Placement of Data and Compute in Hybrid Clouds](https://dl.acm.org/doi/10.1145/3731569.3764802) — O artigo por trás do modelo offline de posicionamento que decidiu quais datasets replicar.
- [Enabling Security for Hadoop Data Lake on Google Cloud Storage](https://www.uber.com/in/en/blog/securing-hadoop-on-gcp/) — Como as credenciais Kerberos são conectadas ao GCP IAM durante o período híbrido.
- [Modernizing Uber's Data Infrastructure with GCP](https://www.uber.com/in/en/blog/modernizing-ubers-data-infrastructure-with-gcp/) — O contexto mais amplo de por que a plataforma foi movida.
- [Data Mesh at Uber](https://www.uber.com/in/en/blog/datamesh/) — O modelo organizacional em que a plataforma de dados se encaixa.
### Para aprofundar
- Observabilidade de I/O para o data lake da Uber em escala de petabytes — o blog citado pelo artigo sobre como os padrões de acesso são medidos, o que direciona as decisões de replicação por dataset. O link no artigo extraído está malformado, então pesquise pelo título.
- Posicionamento de dados em nuvens híbridas como problema de otimização — o enquadramento MILP usado para planejar as migrações de zona, útil para julgar quando um solver vale o custo.
- Migração strangler fig — o padrão gradual de substituição rota a rota, que a transferência em lote se assemelha.

## 🔗 Conceitos
- [Data warehouse, data lake and lakehouse](/pt-br/concepts/data/data-warehouse-lake-lakehouse.md)
- [Replication and partitioning (sharding)](/pt-br/concepts/backend-systems/replication-partitioning.md)
- [Consistency models](/pt-br/concepts/backend-systems/consistency-models.md)
- [ETL / ELT and data pipeline](/pt-br/concepts/data/etl-elt-pipeline.md)
- [Deployment models (public, private, hybrid)](/pt-br/concepts/cloud-infra/cloud-deployment-models.md)
- [Dry run](/pt-br/concepts/software-engineering/dry-run.md)
- [Object storage](/pt-br/concepts/cloud-infra/object-storage.md)
- [Metadata and data catalog](/pt-br/concepts/data/metadata-catalog.md)
