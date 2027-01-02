---
type: Article Summary
title: 'Apresentação: A ascensão do Streamhouse: ideia, trade-offs e evolução'
description: Modelar streams como tabelas consultáveis, com um changelog e organizadas em níveis sobre formatos de tabela abertos, pode substituir uma cadeia de sistemas separados de streaming e batch.
resource: https://www.infoq.com/presentations/apache-fluss-streamhouse-streaming-lakehouse
tags:
- architecture
- data-architecture
- change-data-capture
- write-ahead-log
- tiered-storage
- object-storage
- batch-stream-processing
- data-warehouse-lake-lakehouse
- feature-store
- stream-table-duality
generated:
  by: claude-haiku (Project_News daily run)
  at: '2027-01-02T06:47:00-03:00'
sources:
- resource: https://www.infoq.com/presentations/apache-fluss-streamhouse-streaming-lakehouse
  title: 'Presentation: The Rise of the Streamhouse: Idea, Trade-Offs, and Evolution'
  author: Giannis Polyzos and Anton Borisov
status: stable
source_url: https://www.infoq.com/presentations/apache-fluss-streamhouse-streaming-lakehouse
source: InfoQ
source_type: blog
published: '2026-12-30'
domain: architecture
subdomain: data-architecture
concepts:
- change-data-capture
- write-ahead-log
- tiered-storage
- object-storage
- batch-stream-processing
- data-warehouse-lake-lakehouse
- feature-store
- stream-table-duality
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/449baf74172d8177b1b3f5a2d6cd8d39
lang: pt-br
translation_of: /notes/architecture/2027-01-02-the-rise-of-the-streamhouse-idea-trade-offs-and-evolution.md
---

## 🎯 Tese central
Um lakehouse de streaming deve armazenar cada stream como uma tabela consultável, com um changelog, e mover os dados mais antigos para formatos de tabela abertos. Assim, uma única abstração de tabela substitui a cadeia de sistemas formada por log, state store, banco de serving e lake.

## 🧭 Por que o autor escreveu
A palestra parte de uma pilha comum de Kafka, Flink, um motor OLAP em tempo real e um data lake, na qual cada cópia e cada sistema especializado adiciona custo e latência. Os dois palestrantes trabalham no Apache Fluss ou contribuem para ele: Giannis Polyzos (Ververica, membro do PMC do Fluss) e Anton Borisov (Fresha, contribuidor do Fluss Rust). Se a tese estiver certa, as equipes podem consultar uma só cópia dos dados e variar apenas a frescor deles, em vez de manter cópias em vários sistemas.

## Apresentação dos palestrantes
Giannis Polyzos se apresenta como Principal Streaming Architect na Ververica e membro do PMC do Apache Fluss, e enquadra a palestra como um relato do trabalho dele com processamento de streams. Anton Borisov se apresenta como Principal Data Architect na Fresha, atuando com dados, bancos de dados, streaming e open source, e como contribuidor em formação na parte em Rust do Fluss. Nenhuma outra seção é apresentada desse jeito.

## Capítulo 1: A filosofia
A transcrição não traz identificação de palestrante neste capítulo. Ele vem logo após a abertura de Giannis e é atribuído a ele por inferência.

### Tudo é um stream
A filosofia de trabalho do palestrante é que os eventos acontecem continuamente e os sistemas precisam reagir em tempo real. Para produzir respostas com sentido, um sistema também precisa usar o contexto histórico, então os sistemas de dados devem ser projetados para raciocinar sobre o evento presente e o passado juntos. Ele aplica isso à entrega de "a inteligência em tempo real do dia seguinte", ou seja, decisões que dependem do histórico acumulado.

### Streaming versus batch
O palestrante separa os dois pelo critério de quem decide: streaming trata de decisões de máquina, e batch trata de decisões humanas. Ele diz que são dois lados da mesma moeda e que a questão real é complexidade, custo e esforço de engenharia, já que os engenheiros conseguem construir quase qualquer coisa com as ferramentas atuais. Ele pede que quem já usa Kafka e Flink repense o que sabe, e pede que quem está começando trate a palestra como uma base para avaliar ferramentas.

## Capítulo 2: Primitivas e arquitetura
A linha de raciocínio do palestrante volta às primitivas, então a maior parte deste capítulo é atribuída a Giannis por inferência.

### Tabela de banco de dados e write-ahead log (WAL)
Um banco de dados mantém o estado mais recente por chave em uma tabela de chave primária. Cada insert, update e delete é primeiro registrado em um write-ahead log, um registro append-only de operações. Depois de uma falha, o log pode ser lido desde o início para reconstruir o estado mais recente, e a tabela também pode ser vista como era em momentos anteriores. O palestrante nomeia o WAL e a tabela de chave primária como as duas primitivas principais.

### Change data capture (CDC)
Como o WAL registra toda operação, um banco de dados pode ser lido como um stream. Um consumidor assina o log e recebe cada registro confirmado assim que ele chega, podendo encaminhá-lo para um sistema como o Kafka. O palestrante apresenta isso como a ponte do banco de dados para o stream e cita o Flink CDC, mais adiante, como uma opção de ingestão.

### Changelog e o operador de changelog normalizado
O Kafka mantém o log imutável, mas não a tabela de chave primária, então, como log append-only, ele não consegue representar atualizações. Um processador de streams como o Flink precisa, portanto, adicionar um operador de changelog normalizado, que raciocina sobre chaves e emite linhas de changelog: +I para um insert, -U para o valor anterior de um update, +U para o novo valor e -D para um delete. O palestrante descreve o changelog como semelhante ao WAL, mas registrando cada atualização. No Flink e em motores parecidos, "tudo é uma tabela", o que o palestrante apresenta como a unificação de stream e batch que o Flink vem fazendo há tempos.

> ❌ **Anti-pattern — taxonomia de múltiplos sistemas:** cada novo requisito é atendido adicionando mais um sistema especializado, então os dados acabam copiados entre um schema registry, o estado do Flink, um key-value store, um motor OLAP em tempo real e um lake. **Por que as pessoas fazem isso:** cada sistema é a melhor ferramenta para o seu trabalho específico, e as pilhas centradas no Kafka são montadas com essas peças. **Consequência:** o palestrante lista cópias repetidas, recomputação repetida, custo de rede por transmitir linhas inteiras e invalidação de cache entre o Kafka e um cache key-value. **Correção:** um único sistema que trate streaming, lookups key-value e consultas sobre uma única cópia dos dados, que é a proposta do artigo.

### Arquitetura centrada em log e a taxonomia de múltiplos sistemas
Na pilha centrada em log do palestrante, os dados entram em tópicos do Kafka, um schema registry externo é mantido porque o Kafka transmite apenas bytes brutos, e um job Flink com estado mantém o próprio estado. Os resultados voltam para o Kafka, os lookups vão para um key-value store externo, e as consultas em tempo real exigem uma sincronização com um motor como ClickHouse, StarRocks ou Pinot. No lado batch, jobs Spark rodam de hora em hora ou diariamente para reconstruir as camadas bronze, silver e gold. O palestrante diz que o Kafka, sozinho, "não tem valor de negócio nenhum", por ser apenas um cano, e argumenta que os sistemas em uso modelam todos os dados como tabelas, enquanto o Kafka usa o tópico como única abstração, então não existe um denominador comum.

### Camadas bronze, silver e gold
No lakehouse, a camada bronze guarda os dados brutos ingeridos, a camada silver guarda os dados limpos e processados, e a camada gold guarda os agregados de negócio. O palestrante usa isso como linha de base do batch e aponta que jobs agendados muitas vezes recalculam os mesmos resultados repetidamente.

### Streams como tabelas: tópicos e partições viram tabelas e buckets
O Fluss modela um stream como uma tabela. O tópico e a partição do Kafka, que são a unidade de paralelismo, viram uma tabela e um bucket. O Fluss também oferece particionamento opcional, que o palestrante descreve como no estilo de banco de dados (por exemplo, por data ou por mês), e não no estilo do Kafka.

### Fundação do lakehouse e as camadas quente, morna e fria
O palestrante trata o lakehouse, isto é, o armazenamento de objetos com formatos de tabela abertos como o Iceberg, como a camada batch ou fria, compartilhada por muitos motores de computação. O Fluss adiciona uma camada quente por cima, de modo que uma mesma tabela pode existir nas camadas quente, morna e fria. O modelo resultante é "uma tabela, uma consulta SQL", em que só muda o frescor dos dados. Os dados quentes ficam no Fluss (a transcrição diz "whole data", o que é um erro de transcrição). Os dados mais antigos são transferidos, com zero copy, para as camadas morna e fria.

### Continuidade dos dados
O palestrante chama de "data continuity" a propagação de mudanças entre as camadas. As atualizações fluem da camada quente para o lake, de modo que um usuário do Iceberg que precise da atualização mais forte recebe as mudanças tratadas pelo Fluss e depois transferidas como tabelas Iceberg. O palestrante observa que formatos de tabela como o Apache Paimon também permitem um padrão parecido.

### Formato de streaming Arrow IPC
> 🔎 Contexto adicionado: Apache Arrow é um formato colunar em memória, e IPC é a codificação dele para dados em streaming entre processos.

O log append-only do Fluss é baseado no formato de streaming Arrow IPC. O palestrante diz que é isso que dá ao Fluss as capacidades de streaming colunar, das quais os capítulos seguintes dependem.

### Separação entre computação e armazenamento e estado externalizado
Jobs de stream com estado acumulam estado de agregações, joins e janelas enquanto rodam, e, com o tempo, gastam mais esforço gerenciando esse estado do que processando. O Fluss externaliza esse estado, de modo que ele fica como estado compartilhado, que outros jobs podem acessar. O processador pode se concentrar no processamento, e a recuperação ou o redimensionamento ficam mais rápidos porque o estado não precisa ser reconstruído dentro de cada job. O palestrante chama isso de separação entre computação e armazenamento e diz que muitos usuários do Flink acham a ideia atraente.

### Poda: partição, coluna e predicado
Poda significa que o leitor recebe apenas o que precisa. A partition pruning pula partições, a column pruning seleciona só algumas colunas, e o predicate pushdown filtra linhas antes da transferência. O palestrante argumenta que a transferência pela rede está entre os custos mais pesados do processamento de dados, e que os bytes opacos do Kafka impedem esse tipo de filtragem no servidor.

### Abertura do ecossistema
O palestrante quer um armazenamento de streaming único e compartilhado, parecido com o Iceberg, acessível a partir de muitos motores. Ele relata suporte ao Flink e ao Spark, um trabalho com o Trino já em andamento, um trabalho com o StarRocks que começou e um plugin para o DuckDB, e diz que o ecossistema ainda precisa de trabalho.

## Capítulo 3: Alguém falou em IA?
A transcrição não traz identificação de palestrante aqui. O capítulo segue a seção de Giannis, então é atribuído a ele por inferência.

### Feature store e training/serving skew
O Fluss foi open-sourced antes de seus autores conhecerem todos os casos de uso, e a demanda por uma feature store surgiu. Uma feature store dá ao treinamento e ao serving um conjunto consistente de definições de features. O palestrante diz que as equipes costumam usar Redis para features em tempo real e BigQuery ou DynamoDB para as históricas, e essa divisão causa training/serving skew. O Fluss oferece stores de linhas, colunas e vetores, com um vector store que se integra ao LanceDB, além de evolução automática de schema. O palestrante cita o Lunar Bank como uma empresa que está tentando isso, mas a palestra não dá nenhum resultado.

> ❌ **Anti-pattern — duas stores para um mesmo conjunto de features:** features em tempo real servidas por um key-value store e features históricas vindas de um data warehouse, de modo que as duas divergem. **Por que as pessoas fazem isso:** cada store é escolhida pela latência ou pela escala. **Consequência:** training/serving skew, que o palestrante aponta como um problema central. **Correção:** um único dataset unificado, que, segundo o palestrante, as stores de linhas e colunas do Fluss podem oferecer.

### Ingestão multimodal
Como o Fluss suporta vetores e o formato Lance, dados multimodais podem ser ingeridos e processados no próprio local. A palestra não apresenta volumes, latências ou benchmarks para isso.

### Tabelas de changelog para auditoria de decisões
As tabelas de changelog permitem que uma equipe rastreie como um modelo chegou a um estado: quais mudanças foram aplicadas e quais ações vieram depois. O palestrante apresenta isso como uma forma de auditar e depurar decisões de modelos. A afirmação é de que o changelog registra informação suficiente para explicar cada decisão, mas a palestra não mostra nenhum exemplo.

## Capítulo 4: Log acima do estado
Anton Borisov é o palestrante identificado neste capítulo.

### Tabela de log e tabela KV
O Fluss tem dois tipos de tabela. Uma tabela de log é um log append-only, como o Kafka, mas consultável. Uma tabela KV também é sustentada por um changelog append-only, que pode ser materializado em um índice durável (RocksDB) que serve o estado mais recente. Os dois tipos permitem que um stream e uma tabela coexistam em uma mesma entidade.

### Dualidade stream/tabela
O changelog é o stream, e a materialização opcional que agrega esse changelog é a tabela. Anton diz que isso dá a dualidade stream/tabela "exatamente em uma entidade", e não espalhada por dois sistemas, e essa é a base do restante do capítulo.

### O RocksDB é uma materialização, não a fonte da verdade
Anton diz que, apesar do sufixo "DB", o RocksDB não é a fonte da verdade; a fonte é o log. Isso tem uma consequência. Se a última mudança de um registro ainda não foi descarregada (flush) para o RocksDB, o RocksDB não consegue fornecer o último estado necessário para gerar as linhas de changelog de update-before e update-after.

> ❌ **Anti-pattern — tratar o índice key-value como fonte da verdade:** gerar um changelog a partir do último valor encontrado no RocksDB. **Por que as pessoas fazem isso:** o nome sugere que o RocksDB é o banco de dados. **Consequência:** um registro que foi replicado mas ainda não foi descarregado não tem um último estado confiável, então o changelog dele pode estar errado. **Correção:** manter o log replicado como fonte da verdade e guardar o estado ainda não descarregado no prewrite buffer.

### Prewrite buffer
O prewrite buffer é uma estrutura simples, formada por duas partes. Um HashMap dá o último estado exato de uma chave, como a A. Uma lista encadeada guarda os registros preparados que serão descarregados para construir um novo snapshot do RocksDB; seguir os ponteiros next os descarrega, e seguir os ponteiros prev os trunca se algo deu errado. Anton o descreve como a fonte da verdade para os registros que ainda não são duráveis, o que permite que as escritas prossigam antes de a replicação terminar.

### High watermark
O high watermark é a posição até a qual o log está replicado e, portanto, é consistente entre as réplicas. Só quando um registro está abaixo do high watermark ele é tratado como durável, e só então é descarregado para o RocksDB.

### Caminho de escrita
Anton percorre a chave A, que hoje guarda 42. Uma escrita primeiro procura o último estado no prewrite buffer e recorre ao RocksDB se a chave não estiver ali. O sistema gera o changelog a partir desse último estado, torna o prewrite buffer a fonte da verdade para a próxima escrita, insere a mudança no log e espera a replicação. Depois de replicado, ele avança o high watermark e materializa o registro no RocksDB.

### Três visões dos dados
Anton descreve três visões. A visão especulativa é o prewrite buffer, que pode sofrer rollback, mas mantém a vazão alta porque as escritas não precisam esperar a replicação. A visão durável é o segmento de log confirmado, limitado pelo high watermark. A visão materializada é a tabela do RocksDB consultável por chave, que os motores de consulta podem usar como índice.

### Recuperação após mudança de líder
Quando um novo líder é eleito, o líder antigo descarta o estado key-value e trunca o log até o high watermark, o ponto que ele sabe estar replicado. O novo líder se recupera a partir de um snapshot do RocksDB até esse ponto e depois reproduz os registros em trânsito no prewrite buffer, que passa a ser a fonte da verdade para eles.

### Delta Join
Um join stream-a-stream precisa reagir às mudanças e encontrar rapidamente o registro correspondente do outro lado, e por isso o estado do join costuma ser pesado. O Fluss já oferece o changelog e um lookup por chave, então um join pode usar o changelog de um lado e consultar a chave correspondente do outro, em vez de manter os dois lados no processador. O exemplo de Anton é pedidos unidos a pagamentos. Ele diz que isso está "mais relacionado ao Flink" e que já é possível com o Fluss.

> ❌ **Anti-pattern — manter o estado do join dentro do processador de streams:** manter as duas entradas de um join stream-a-stream no próprio estado do processador. **Por que as pessoas fazem isso:** o palestrante enquadra isso como a forma convencional de escrever esse tipo de join. **Consequência:** o palestrante diz que esse estado é muito difícil de gerenciar, e, no caso da Fresha, a maior tabela foi duplicada nos estados do Flink. **Correção:** o Delta Join, em que o lookup lê o outro lado a partir do Fluss.

## Capítulo 5: Analytics colunar em streaming
O palestrante não é identificado aqui. A atribuição a Anton é inferida a partir do conteúdo do capítulo e do papel dele no SDK Rust do Fluss.

### Arrow como layout de memória
O Arrow não é apenas um formato de serialização; ele também define um layout de memória, e esse layout é colunar, enquanto o streaming costuma ser associado a layouts por linha. O palestrante diz que essa escolha viabiliza a column pruning e a partition pruning no servidor, e que o predicate pushdown no Fluss funciona de forma diferente de outros sistemas. Ele escolhe a column pruning como o exemplo mais claro.

### Estrutura do record batch
Um record batch do Fluss começa com um wrapper e um cabeçalho de batch. O Fluss, como coordenador, lê o cabeçalho para decidir como gravar e filtrar o batch, se ele é necessário, quantos registros ele tem e qual é a sequência dele. Depois do cabeçalho vem o vetor lateral de CDC e, em seguida, o payload Arrow IPC, que contém os metadados FlatBuffers e os buffers de colunas com validade e dados.

### Vetor lateral de CDC
Sistemas como o Debezium guardam uma marca de changelog ao lado de cada linha. O Fluss guarda um vetor lateral de CDC separado, de 1 byte por linha. O palestrante diz que isso dá um schema mais limpo, e que registros append-only não pagam custo de armazenamento ou de complexidade, porque não carregam dados de CDC. Para filtrar registros apagados, o servidor lê apenas esse vetor, e não os dados das linhas.

### Column pruning no servidor
Para uma projeção das colunas 0 e 3, o servidor encontra os buffers exatos dessas colunas, monta novos metadados FlatBuffers que apontam apenas para eles, reescreve o cabeçalho do wrapper e envia a resposta. O palestrante contrasta isso com o Kafka, em que o payload são bytes opacos, então um cliente que precisa de parte de um registro precisa receber e filtrar o registro inteiro.

### Transferência zero-copy
Se os buffers das colunas estiverem no page cache, o processo pode usar uma chamada de sistema de arquivos para enviá-los diretamente à interface de rede por DMA, de modo que os dados não são copiados do espaço do kernel para o espaço do usuário. Os únicos bytes que cruzam para a JVM são os poucos necessários para montar novos cabeçalhos. O palestrante chama isso de "custo zero". A palestra não diz qual é a chamada de sistema.

> ❌ **Anti-pattern — transmitir a linha inteira e filtrar no cliente:** no Kafka o payload é opaco, então precisar de um pedaço de um registro ainda significa enviar o registro inteiro. **Por que as pessoas fazem isso:** o broker não consegue enxergar dentro do payload, então o cliente filtra. **Consequência:** a transferência pela rede, que o palestrante chama de o custo mais pesado do processamento de dados. **Correção:** column e predicate pruning no servidor, sobre um layout colunar.

## Capítulo 6: Streaming unificado e lakehouse
O palestrante não é identificado. A atribuição a Anton é inferida a partir do detalhe operacional e da descrição em primeira pessoa do protocolo.

### Tiering externo versus embutido
O palestrante descreve duas formas de mover dados para o lake em camadas. Um serviço de tiering embutido roda dentro do sistema, e ele dá o Kafka como exemplo disso. Um serviço de tiering externo roda como um job Flink separado, que é o que o Fluss usa. Ele diz que a abordagem externa dá melhor isolamento de recursos ao custo de orquestração extra, então o tiering pesado não deve afetar o cluster principal do Fluss.

### Protocolo de tiering
Um job de tiering Flink gera splits por bucket. Cada split lê os dados até determinados offsets e envia os offsets e os dados para um committer de tiering com paralelismo um, de modo que o commit é atômico. O committer mescla os offsets recebidos em um commit candidato, grava esse commit no armazenamento de objetos como JSON, cria um snapshot do lakehouse cuja propriedade de offset aponta para esse arquivo e, em seguida, notifica o coordenador, que atualiza os metadados dele. A "fase PPS" mencionada na transcrição não está clara e não é explicada.

### Falha entre o snapshot e a notificação
Se o processo falhar depois de o snapshot do lake ser confirmado, mas antes de o coordenador ser avisado, os dados ficam consistentemente no lake, mas o coordenador não sabe disso. A rodada seguinte de tiering detecta a inconsistência no primeiro passo e roda um loop vazio até que o coordenador seja notificado sobre o snapshot.

### Union read
As camadas diferentes têm offsets diferentes. Um leitor pode ler o lakehouse até determinado offset e depois trocar para leituras de streaming das tabelas em tempo real do Fluss, e não do lakehouse. O palestrante chama isso de union read e o apresenta como a base de outra funcionalidade.

## Capítulo 7: Ecossistema
O palestrante não é identificado aqui. A atribuição a Anton segue a afirmação dele de que contribui bastante para o Fluss Rust.

### SDK Rust do Fluss e outros clientes
O palestrante diz que o SDK Rust do Fluss tem, para o Fluss, o papel que o ecossistema de clientes Kafka tem para o Kafka, e que o ecossistema é o que tornou o Kafka popular. O Rust foi escolhido para que os clientes possam trabalhar nativamente com o Arrow sem cópias extras, já que o Arrow é uma escolha de layout de memória e o Rust dá controle forte sobre a memória. A palestra menciona um cliente nativo em Rust, um cliente em C++ e um cliente em Python para cientistas de dados. A transcrição diz "Liberty-Kafka", provavelmente um erro de transcrição de librdkafka, a biblioteca cliente em C sobre a qual muitos clientes Kafka são construídos.

## Capítulo 8: Evolução para o Streamhouse
O palestrante não é identificado aqui. A atribuição a Anton é inferida da afirmação dele de que trabalha na Fresha.

### A carga de trabalho da Fresha
A Fresha é uma plataforma de reservas em beleza, bem-estar e saúde, que atende parceiros cujos clientes marcam horários. Os dashboards e widgets dela lidam com 600 mil reservas (a palestra não informa a janela de tempo) e 3.000 requisições por segundo. Os modelos são complexos: 20 a 30 joins e muitas subconsultas são comuns.

### Pipeline orientado a BI e seu intervalo de materialização
O design anterior transmitia dados com CDC do Debezium para o Snowflake e rodava uma materialização a cada 20 minutos, junto com o Postgres. O palestrante diz que isso não consegue atender aos dashboards em tempo real que os clientes esperam.

> ❌ **Anti-pattern — materialização em lote com intervalo fixo para dashboards interativos:** atualizar os dados servidos em um ciclo de 20 minutos. **Por que as pessoas fazem isso:** é a rota simples para um data warehouse de BI. **Consequência:** o palestrante diz que não é em tempo real e não consegue atender os dashboards dos clientes. **Correção:** o design de streaming em camadas descrito mais adiante.

### Timeouts do Postgres
Os gráficos do Datadog mostram latências altas no p99 e no p99.9, e a palestra aponta timeouts em 15 segundos. Se os dados estiverem no buffer cache do Postgres, a consulta é rápida; se não estiverem, a consulta pode estourar o timeout e o cliente precisa recarregar a página. A palestra não apresenta valores de p99.

### Nova arquitetura com StarRocks
O novo design tem um plano de computação (Flink e Spark), um plano de lakehouse para dados históricos e canônicos, e o StarRocks como motor analítico que oferece uma única interface para os dados. O palestrante diz que a arquitetura mostra vários pontos em que o StarRocks aparece, e que ele modela os dados quentes em tabelas nativas, o histórico profundo como dados de lakehouse em grande parte imutáveis e os dados mornos no meio do caminho.

### Camadas quente, morna e fria com uma fronteira de três meses
O StarRocks federa fontes: uma fonte MySQL (a palavra da transcrição; antes a palestra menciona o Postgres) e os dados frios do lakehouse são referenciados, enquanto os dados quentes ficam em tabelas nativas do StarRocks. Uma view do DBT aplica uma fronteira de três meses e apresenta os dados quentes e frios como uma união. Os dados mornos precisam de tabelas de staging para mudanças que ainda não chegaram à camada fria, como no Iceberg. O palestrante diz que a equipe economizou muito dinheiro porque os dados não são duplicados e mais deles ficam no data lake.

## Capítulo 9: O lado sombrio da Lua
O palestrante não é identificado. A atribuição a Anton é inferida do contexto da Fresha.

### DBT como camada de unificação
O palestrante diz que o DBT unifica as camadas, mas impõe um fardo aos engenheiros, que precisam enviar consultas que retornem dados em um formato adequado para cada consumidor, e aos analistas, que modelam as tabelas no DBT.

### Reuso do estado do Flink
Os jobs Flink da Fresha precisam de estado, que o palestrante descreve como muito difícil de gerenciar. A maior tabela estava presente no estado de todos os jobs Flink, o que é um problema. O palestrante pergunta se esse estado pode ser reutilizado, e apresenta isso como o motivo pelo qual a equipe começou a olhar para o Fluss. A transcrição menciona "DeltaDroid" neste ponto; provavelmente é um erro de transcrição para Delta Join.

> ❌ **Anti-pattern — duplicar a maior tabela no estado de cada job:** cada job com estado mantém a própria cópia da maior tabela. **Por que as pessoas fazem isso:** cada job é construído para ser autossuficiente. **Consequência:** o palestrante chama isso de problema no caso da Fresha, com armazenamento duplicado e gestão pesada de estado. **Correção:** estado compartilhado e externalizado no Fluss, como no Capítulo 2.

### Fluss como solução mais genérica
A equipe descobriu que o Fluss podia resolver mais do que o problema original, por exemplo outros motores de consulta e consultas pontuais. O palestrante diz que o padrão analítico do Streamhouse pode dar suporte a ambos, e que a equipe está testando o Fluss e ele está "funcionando bem até agora". A palestra não apresenta medições para isso.

## Principais conclusões (seção do artigo)
O artigo termina com três afirmações. O Streamhouse é um padrão arquitetural em torno da unificação de stream e batch. O Fluss é uma ferramenta projetada para o nicho das arquiteturas de streaming lakehouse. O Streamhouse surge quando uma equipe tenta remover o ETL, oferece uma interface única e externaliza os dados para outros motores de consulta. O artigo não dá mais detalhes sobre esses pontos.

## Perguntas e respostas
Os participantes são identificados como Participante 1, 2 e 3 na transcrição.

### Convertendo um stream do Kafka em changelog
O Participante 1 pergunta como um stream do Kafka vira um changelog e como a chave é configurada. Giannis duvida que o Kafka Streams gere um changelog e diz que a correção em escala é o problema real. Anton diz que o Fluss pode gerar changelogs: lê-se o stream do Kafka com o Flink e depois se insere os dados nas tabelas key-value com o mecanismo que ele descreveu, o que, segundo ele, deve funcionar.

> 🔎 Contexto adicionado: O Kafka Streams mantém tópicos de changelog, que usa para restaurar seus state stores. Giannis respondeu de memória, então confira a documentação do Kafka Streams antes de confiar nessa parte da resposta.

### Geo-replicação e amostragem
O Participante 2 pergunta sobre geo-replicação e sobre a amostragem de um ponto a cada cinco minutos de um stream por segundo. Giannis diz que não há geo-replicação pronta para uso. As opções são clusters separados com um job Flink que espelha os dados, caminhos em armazenamento de objetos, ou uma configuração multicloud que a equipe está propondo. Ele diz que o Fluss mantém apenas os dados quentes no disco local. A pergunta sobre amostragem não é respondida diretamente.

### Recuperar menos dados do que os armazenados
O Participante 2 pergunta o que acontece quando os dados são maiores do que o necessário, como uma linha em cada dez. Giannis responde com predicate pushdown, consultando como se faria em um banco de dados. Anton acrescenta que o servidor pode podar por coluna e pular lotes cujas estatísticas mostram que não há valores correspondentes, e que o cliente pode filtrar ainda mais.

### A carga de orquestração
O Participante 3 pergunta quanta orquestração é necessária e se o Fluss a esconde. Giannis diz que ela acontece por trás do Fluss e que os usuários não precisam gerenciá-la. Anton diz que o objetivo é esconder a complexidade e o ETL extra, que o Fluss ainda é jovem e "às vezes não funciona", e que o tiering externo deve ser monitorado. Ele também descreve o remote segment steering: um nó guarda localmente o mínimo de dados e envia cada segmento fechado para o S3, com muitos trade-offs.

### Reutilizando o estado do Flink
O Participante 3 pergunta se isso elimina a dor do estado do Flink. Giannis diz que essa é a ideia, que o Fluss começou reunindo casos de uso do Flink e que a equipe encontrou mais casos de uso do que o esperado. Ele diz que, para o Flink, não conhece hoje um armazenamento de streaming melhor, ao mesmo tempo em que reconhece que o Kafka está em todo lugar. Como os dois palestrantes trabalham no Fluss, essas afirmações comparativas são a visão deles, e não uma avaliação independente.

## 🔑 Principais conclusões
- O streamhouse da palestra é uma arquitetura nativa de lakehouse que combina armazenamento de streaming e formatos de tabela abertos em um único sistema.
- O Kafka é append-only e não consegue expressar atualizações, então o Flink precisa de um operador de changelog normalizado para raciocinar sobre chaves.
- O log replicado é a fonte da verdade; o RocksDB é um índice materializado, e o prewrite buffer guarda o estado que ainda não foi replicado.
- Um vetor lateral de CDC custa 1 byte por linha e está ausente em registros append-only, o que permite que os leitores filtrem por tipo de mudança sem ler os dados das linhas.
- O tiering externo com Flink adiciona orquestração, mas isola recursos; as union reads juntam o histórico do lakehouse com os dados em tempo real.
- Na Fresha, segundo os palestrantes, a passagem de um pipeline de materialização de 20 minutos para o StarRocks sobre dados em camadas, com uma fronteira de três meses, reduziu custos e evitou cópias duplicadas, embora a palestra não traga números.

## 🏗️ Lente de arquitetura
| Aspecto | Neste artigo |
|---|---|
| Domínios do TOGAF | Dados (principal: uma cópia, tabelas de changelog, camadas quente/morna/fria, tiering no lakehouse); Aplicação (Flink, Spark, StarRocks, Fluss como estado compartilhado, Kafka como contraste); Tecnologia (armazenamento de objetos, page cache, interface de rede, fronteira da JVM, layout de memória do Arrow). Negócio apenas indiretamente: dashboards voltados ao cliente e auditoria de decisões de modelos. |
| Escopo | Solução, com uma afirmação mais ampla. O design do Fluss e o caso da Fresha estão em nível de solução; a afirmação de "um único sistema para tudo" é uma afirmação de padrão empresarial, sustentada pelo caso de uma única empresa. |
| Stakeholders e preocupações | Engenheiros de dados (orquestração, estado, correção em escala); analistas (carga de modelagem no DBT); equipes de ML e de features (training/serving skew, auditoria); operadores de plataforma (isolamento de recursos, recuperação, monitoramento); usuários do Flink (gestão de estado); usuários finais dos dashboards de reservas (latência e timeouts). |
| Frameworks e notações | Nenhum citado como framework de arquitetura (nenhuma menção a TOGAF, ArchiMate, BPMN ou C4). O artigo menciona a convenção de camadas bronze/silver/gold e o padrão Streamhouse. |

### Decisões e trade-offs
- **Tiering externo versus embutido:** o Fluss usa um job de tiering Flink externo, em oposição a uma opção embutida, que o palestrante dá ao Kafka como exemplo. Custo: um job extra, um committer com paralelismo um e mais orquestração. Benefício: o tiering pesado não afeta o cluster principal.
- **Prewrite buffer para escritas especulativas:** as escritas prosseguem antes da replicação para manter a vazão alta. Custo: uma visão especulativa que pode sofrer rollback, além da lógica de recuperação para registros em trânsito.
- **Vetor lateral de CDC versus marca de CDC por linha:** o Fluss guarda um vetor separado de 1 byte por linha. Custo: uma estrutura extra para manter. Benefício: nenhum custo para dados append-only e filtragem no servidor sem ler as linhas.
- **Estado do Flink externalizado:** o estado passa para o Fluss para reuso compartilhado e recuperação mais rápida. Custo: os jobs passam a depender de outro sistema para o estado deles.
- **Remote segment steering:** um nó mantém localmente o mínimo de dados e envia cada segmento fechado para o S3. Custo: a recuperação depende do armazenamento remoto; o palestrante diz que há muitos trade-offs.
- **Geo-replicação:** nada pronto para uso. As opções são clusters espelhados com um job Flink, caminhos em armazenamento de objetos ou uma proposta multicloud. Custo: clusters extras e jobs de espelhamento.
- **SDK Rust para clientes:** manipulação nativa do Arrow sem cópias. Custo: manter vários clientes (Rust, C++, Python).
- **View unificada do DBT versus duplicar dados na Fresha:** a view unificada, com fronteira de três meses, evita cópias duplicadas e custo. Custo: complexidade de modelagem para engenheiros e analistas, além de tabelas de staging para os dados mornos.

### Fundamentos em que se apoia
- [Arquitetura de Dados](/pt-br/foundations/data-architecture.md) — a preocupação central da palestra é como os dados são estruturados e mantidos em uma única cópia entre as camadas quente, morna e fria, o que corresponde à definição; ela se aplica a um design de streaming específico, e não a um inventário empresarial de ativos de dados.
- [domínio de arquitetura](/pt-br/foundations/architecture-domain.md) — a palestra cobre os domínios de dados e de aplicação com mais profundidade e toca em tecnologia por meio do layout de memória e da transferência pela rede.
- [Arquitetura de Tecnologia](/pt-br/foundations/technology-architecture.md) — a palestra discute componentes tecnológicos em detalhe (page cache, DMA, armazenamento de objetos), o que vai além da descrição de alto nível do fundamento.
- [Arquitetura de Aplicações](/pt-br/foundations/application-architecture.md) — Flink, Spark, StarRocks e Fluss são descritos como aplicações que compartilham tabelas e estado, o que se encaixa na definição.
- [Arquitetura de Solução](/pt-br/foundations/solution-architecture.md) — o caso da Fresha é uma solução única e discreta, que é o escopo descrito pela definição.
- [Arquitetura Empresarial (EA)](/pt-br/foundations/enterprise-architecture.md) — a palestra afirma que um único padrão poderia cobrir um conjunto inteiro de dados, o que o escopo empresarial da definição abrange, embora a evidência seja de uma única empresa; o artigo usa "empresarial" apenas para essa afirmação mais ampla.
- [Arquitetura](/pt-br/foundations/architecture.md) — a palestra usa "arquitetura" para o design de um sistema e seus trade-offs, um sentido mais restrito do que a definição geral do fundamento.

## 🏛️ Para o Kenji
> _Esta é uma interpretação, não do autor._ Para um arquiteto, a pergunta útil é onde devem ficar os dados operacionais e analíticos, e se uma única cópia reduz o risco ou o concentra. Isso se conecta a feature stores de IA e governança, em que a trilha de auditoria do changelog apoia a explicação de decisões de modelos. Para o MBA, toca nos custos e nas responsabilidades de consolidar sistemas. A pergunta que ela levanta: se um único sistema guarda dados quentes, mornos e frios, quais controles de governança (responsabilidade, retenção, linhagem) acompanham os dados entre as camadas?

## 📚 Plano de leitura
### Do artigo
- [Apresentação: A ascensão do Streamhouse: ideia, trade-offs e evolução](https://www.infoq.com/presentations/apache-fluss-streamhouse-streaming-lakehouse) — a transcrição original, para conferir a redação exata de qualquer afirmação desta nota.
### Para aprofundar
- Dualidade stream/tabela e changelogs — o modelo por trás das tabelas de log e KV do Fluss.
- Write-ahead logs e change data capture — as primitivas em que a palestra se apoia.
- Formato colunar Apache Arrow — por que as afirmações de column pruning e zero-copy dependem dele.
- Serving federado sobre camadas quente, morna e fria — comparar o design da Fresha com outros padrões de serving em camadas.

## 🔗 Conceitos
- [Change data capture (CDC)](/pt-br/concepts/data/change-data-capture.md)
- [Write-ahead log (WAL)](/pt-br/concepts/data/write-ahead-log.md)
- [Armazenamento em níveis (tiered storage)](/pt-br/concepts/cloud-infra/tiered-storage.md)
- [Armazenamento de objetos](/pt-br/concepts/cloud-infra/object-storage.md)
- [Processamento batch vs streaming](/pt-br/concepts/data/batch-stream-processing.md)
- [Data warehouse, data lake e lakehouse](/pt-br/concepts/data/data-warehouse-lake-lakehouse.md)
- [Feature store](/pt-br/concepts/ai-ml/feature-store.md)
- [Dualidade stream-tabela](/pt-br/concepts/data/stream-table-duality.md)
