---
type: Article Summary
title: "Desconstruindo o Lakebase"
description: "O Lakebase separa o compute do Postgres do armazenamento no lake, permitindo branching instantâneo, redimensionamento online do buffer e leituras in-place no lakehouse."
resource: https://www.databricks.com/blog/deconstructing-lakebase
tags:
- data
- write-ahead-log
- transactions-acid
- replication-partitioning
- caching
- serverless
- object-storage
- virtualization-containers
- data-warehouse-lake-lakehouse
- oltp-olap
- etl-elt-pipeline
- change-data-capture
- time-travel
- storage-engines-lsm-btree
- fault-tolerance
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-31T06:47:00-03:00'
sources:
- resource: https://www.databricks.com/blog/deconstructing-lakebase
  title: Deconstructing Lakebase
  author: David Wein
status: stable
source_url: https://www.databricks.com/blog/deconstructing-lakebase
source: Databricks
source_type: blog
published: '2026-12-28'
domain: data
concepts:
- write-ahead-log
- transactions-acid
- replication-partitioning
- caching
- serverless
- object-storage
- virtualization-containers
- data-warehouse-lake-lakehouse
- oltp-olap
- etl-elt-pipeline
- change-data-capture
- time-travel
- storage-engines-lsm-btree
- fault-tolerance
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/447baf74172d8184aae9f55f24b7fa64
lang: pt-br
translation_of: /notes/data/2026-12-31-deconstructing-lakebase.md
---

## 🎯 Tese central
Separar o compute do Postgres do armazenamento apoiado no lake permite que o Lakebase provisione, faça branching e escale automaticamente com rapidez, e que os motores do lakehouse leiam dados vivos do Postgres no próprio lugar, sem pipelines de ETL.

## 🧭 Por que o autor escreveu isto
O artigo parte do fato de que o Lakebase é um Postgres serverless construído sobre armazenamento desagregado, o que cria novos problemas de sistemas dentro do Postgres e novas opções para mover dados entre o Postgres e o lakehouse. Se a tese estiver certa, um banco operacional pode escalar elasticamente e ser analisado sem copiar dados, em vez de ser um servidor de tamanho fixo alimentado por pipelines.

## Abertura (antes da Parte 1)
O artigo é adaptado de uma palestra do PGConf.EU 2026. A Databricks descreve o Lakebase como um PostgreSQL totalmente gerenciado e serverless, construído sobre armazenamento desagregado que vive no data lake. Segundo a Databricks, essa separação oferece provisionamento de banco em menos de um segundo, branching instantâneo sem cópia (zero-copy) e compute que escala automaticamente conforme a demanda da carga. O post cobre três partes: a arquitetura do Lakebase, shared buffers dinâmicos e LTAP (Lake Transactional/Analytical Processing).

> 🔎 Contexto adicional: o write-ahead log (WAL) do Postgres é o registro ordenado de cada alteração, e é o que uma réplica ou um processo de recuperação reexecuta para reconstruir o estado.

## Parte 1: A arquitetura do Lakebase
Tudo o que vem a seguir se apoia em como o Lakebase desacopla o compute do Postgres do armazenamento distribuído.

### Compute e armazenamento desagregados
Um servidor Postgres tradicional é dono tanto do compute quanto do disco local. O Lakebase substitui isso por compute desagregado e armazenamento distribuído multi-tenant, que cuida da ingestão do WAL, da reexecução do WAL e da materialização de páginas. A Databricks diz que o serviço provisiona uma nova instância de Postgres na nuvem em menos de um segundo, oferece branching e snapshots instantâneos e reduz o custo total de propriedade (TCO) por meio de autoscaling serverless e integração com o lakehouse da Databricks. A afirmação sobre TCO é da própria Databricks, e o artigo não apresenta números para ela.

### O armazenamento fica no lake: Safekeepers e Pageservers
O armazenamento é formado por dois serviços distribuídos apoiados em object storage na nuvem. Os Safekeepers recebem o WAL transmitido pelo compute do Postgres, em vez de um disco local, distribuídos por três zonas de disponibilidade (AZs), de modo que cada transação confirmada tem durabilidade multi-AZ nessa camada. Os Pageservers então transmitem e reexecutam o WAL durável para reconstruir as páginas base do Postgres e atender às leituras de página do compute. Os Pageservers persistem as páginas materializadas no object storage, como o Amazon S3, como arquivos de camada imutáveis.

O resumo do artigo: as transações tornam-se duráveis na camada dos Safekeepers, e as páginas materializadas tornam-se duráveis no object storage. A transcodificação sem perdas, que converteria linhas diretamente para um formato colunar aberto no próprio object storage para que motores analíticos consultassem os dados sem ETL, está no roadmap da Databricks e não é descrita como já entregue.

### Réplicas de leitura que compartilham o armazenamento
Como o armazenamento é desagregado, uma réplica de leitura se conecta ao armazenamento compartilhado do primário. Adicionar um leitor a um banco de vários terabytes não exige cópia de dados, e um novo leitor adiciona apenas compute. Os Safekeepers atuam como um serviço de distribuição de WAL: transmitem o WAL tanto para os Pageservers quanto diretamente para os nós de leitura conectados. Os nós de leitura não gravam páginas no próprio disco. A reexecução do WAL neles apenas avança o Log Sequence Number (LSN) da réplica e atualiza páginas já presentes no buffer cache; um registro de WAL para uma página que não está em cache é descartado. As réplicas são assíncronas, ficando um pouco atrás do primário, mas mantêm um snapshot consistente em um ponto no tempo.

> 🔎 Contexto adicional: o LSN é a posição do Postgres no fluxo do WAL, então "avançar o LSN" significa que a réplica aplicou as alterações até aquele ponto.

> ❌ **Anti-padrão — reexecução completa do WAL em disco local em cada réplica:** cada réplica mantém uma cópia independente dos dados e reexecuta cada registro de WAL nela. **Por que as pessoas fazem isso:** é o design padrão de réplica do Postgres, e o artigo não discorda dele. **Consequência:** cada leitor multiplica o custo de armazenamento e o trabalho de reexecução em proporção ao tamanho dos dados. **Correção:** conectar os leitores ao armazenamento compartilhado, de modo que um leitor adicione apenas compute, como descreve o artigo.

### Acompanhando o caminho de durabilidade
Um único commit percorre cinco etapas:
1. Um cliente modifica uma linha e emite COMMIT.
2. O Postgres modifica a página na memória e gera os registros de WAL correspondentes.
3. O WAL é preparado e transmitido em paralelo para três Safekeepers em três AZs.
4. Os Safekeepers persistem o WAL usando um protocolo de quórum. Quando pelo menos duas AZs confirmam as gravações duráveis, o Postgres devolve a transação como confirmada, sem esperar pelo object storage.
5. O terceiro Safekeeper se atualiza de forma assíncrona, enquanto a durabilidade por quórum já está garantida.

As legendas das figuras do artigo descrevem isso como o backend esperando até que o WAL, até o registro de commit, esteja durável, e "uma maioria durável completa o commit". O ponto principal é que o commit não espera pelo object storage, apenas por um quórum de 2 de 3 AZs.

### Uma nota sobre armazenamento local e durabilidade
Toda gravação confirmada no Lakebase é durável em múltiplas AZs por padrão, então o caminho de commit sempre atravessa zonas de disponibilidade. O artigo alerta que benchmarks de NVMe local são enganosos isoladamente. Gravar em NVMe local é rápido, mas sua durabilidade fica restrita a um único nó: se o nó for perdido, perdem-se os dados não confirmados ou não replicados. Igualar a resiliência a falhas de AZ exige replicação síncrona por streaming entre AZs, o que devolve a latência de rede entre AZs ao caminho de commit. Uma comparação justa precisa igualar os níveis de durabilidade e disponibilidade.

> ❌ **Anti-padrão — comparar latência com durabilidades desiguais:** fazer benchmark de um Postgres em NVMe de nó único contra um serviço durável em múltiplas AZs como se fossem equivalentes. **Por que as pessoas fazem isso:** o número local é simples de medir e parece mais rápido. **Consequência:** o sistema que parece mais rápido não está protegido contra a perda de uma AZ ou de um nó, então a comparação exagera a vantagem dele. **Correção:** comparar sistemas em níveis equivalentes de durabilidade e disponibilidade.

### O armazenamento continua disponível entre zonas de disponibilidade
O Lakebase aplica o mesmo modelo multi-AZ ao caminho de leitura. Em três AZs, os Pageservers armazenam em cache e aplicam o WAL, enquanto três Safekeepers mantêm os logs de escrita duráveis. Se uma AZ inteira falhar, o Lakebase faz failover para um Pageserver aquecido em uma AZ sobrevivente, e dois Safekeepers mantêm o quórum de escrita. As camadas de páginas materializadas ficam no object storage, que o artigo descreve como inerentemente disponível em múltiplas AZs.

### Pageservers: um espaço de chaves bidimensional com histórico de WAL
Os Pageservers do Lakebase implementam get_page_at_lsn, e não um simples get_page sobre blocos de disco estáticos. Cada leitura de página é endereçada em duas dimensões: a chave da página (a página específica do Postgres, como uma busca chave-valor) e o LSN (a versão exata daquela página em um ponto no tempo dentro do histórico do WAL). Internamente, cada Pageserver é uma árvore LSM (log-structured merge tree). O WAL recebido é guardado em delta layers sem reescrever páginas inteiras a cada registro, e a compactação em segundo plano mescla as camadas em novas imagens de página para limitar o custo de reconstruir uma página. Essas camadas imutáveis são o que é persistido no object storage.

### Branching
O design indexado por LSN permite leituras em um ponto no tempo e branching instantâneo, sem cópia. Um banco de produção mantém uma linha do tempo primária de LSNs. Criar um branch de desenvolvimento ou de migração de schema a partir de um LSN específico não copia nenhum dado. O branch compartilha todas as camadas históricas existentes com o pai por meio de armazenamento copy-on-write, e então registra seu próprio histórico divergente de LSNs. Escritas posteriores de produção avançam o pai sem afetar o branch. Os branches são efêmeros.

### Autoscaling e escala a zero
O Lakebase executa o Postgres dentro de microVMs isoladas, com fortes fronteiras de segurança. Os usuários definem limites mínimo e máximo de compute, em vez de um tamanho de instância fixo, e o Lakebase faz autoscaling de CPU e memória para acompanhar a demanda ativa. Quando um banco fica ocioso, o compute escala a zero, o que interrompe a cobrança de compute, e acorda rapidamente na próxima conexão.

## Parte 2: Shared buffers dinâmicos
De fora, o autoscaling é simples: a microVM recebe mais CPU e RAM. Dentro do PostgreSQL, usar essa memória é mais difícil, porque o Postgres precisa de shared buffers que possam crescer e encolher enquanto o banco está ativo.

### Por que escalar o compute não basta
Adicionar RAM à VM não dá mais buffer cache ao PostgreSQL. Sem redimensionamento online, o host foi escalado, mas o Postgres continua com o tamanho de memória com que inicializou. Um autoscaling efetivo exige, portanto, shared buffers dinâmicos.

> ❌ **Anti-padrão — escalar o host sem escalar o cache:** adicionar memória à VM e presumir que o Postgres a usará. **Por que as pessoas fazem isso:** as métricas do host melhoram, então o escalonamento parece completo. **Consequência:** o banco mantém o tamanho de buffer da inicialização e não ganha nada com a RAM extra. **Correção:** tornar os shared buffers redimensionáveis online, como propõe o artigo.

### Uma revisão rápida dos shared buffers do Postgres
O Postgres aloca memória compartilhada para que cada processo backend alcance um cache comum de páginas de dados. Ele tem quatro partes principais: o pool de buffers (quadros do tamanho de uma página onde as linhas são lidas e modificadas), os descritores de buffer (metadados sobre o conteúdo e o estado de cada buffer), uma tabela hash de busca de buffers (que mapeia tags de página para quadros) e estruturas compartilhadas auxiliares. No Postgres padrão, todas essas estruturas são dimensionadas uma vez, na inicialização, por meio do parâmetro shared_buffers, e não podem ser redimensionadas sem reiniciar.

### O que é preciso para tornar os shared buffers dinâmicos
O artigo lista cinco capacidades que um design dinâmico precisa ter:
- Devolução de memória ao sistema operacional: retornar páginas físicas não utilizadas ao sistema operacional.
- Redimensionamento online do pool: crescer e encolher os arrays de buffers e de descritores.
- Coordenação concorrente dos backends: redimensionar com segurança enquanto os backends leem, escrevem e fixam (pin) buffers.
- Uma tabela hash de buffers redimensionável: uma tabela de busca que encolhe junto com o pool, em vez de manter memória morta.
- Zero regressão em regime estacionário: o acesso ao buffer é um dos caminhos mais quentes do Postgres, então o design não pode adicionar overhead quando nenhum redimensionamento está acontecendo.

### Um esforço da comunidade
Shared buffers dinâmicos é uma iniciativa aberta da comunidade do PostgreSQL. O design começou em 2024 com uma proposta inicial de um colaborador externo da comunidade, seguida de várias iterações de design com outro colaborador da comunidade. Em 2026, um desenvolvedor da comunidade PostgreSQL validou e refinou o modelo de memória compartilhada, e primitivas fundamentais de alocação e encolhimento de memória compartilhada foram commitadas para o PostgreSQL 19. Após discussões na PGConf.dev 2026, a equipe da Databricks contribuiu com dois patches complementares sobre a base do PG19: o redimensionamento de shared buffers, que avança a proposta existente da comunidade em vez de competir com ela, e uma tabela hash redimensionável chamada DynaTable. A figura de linha do tempo do artigo indica: 18 de outubro de 2024, proposta inicial; 2025 até janeiro de 2026, retrabalho; fevereiro de 2026 em diante, revisão de design; primavera de 2026, base de memória compartilhada mesclada (PG19); verão de 2026, patches da Databricks enviados, propostos e ainda não mesclados.

### Gerenciando memória compartilhada: mmap, madvise e mprotect
O novo design adiciona um GUC estático, max_shared_buffers, que define o teto dos shared buffers, e não a alocação ativa. Três chamadas de sistema do Linux gerenciam a memória física por trás desse teto. Na inicialização, o Postgres usa mmap para reservar todo o espaço de endereçamento virtual de max_shared_buffers sem lastrear o espaço com páginas. No boot, ele lastreia apenas as estruturas estáticas (como as dimensionadas por max_connections) mais o shared_buffers inicial. Para crescer, chama madvise com MADV_POPULATE_WRITE para lastrear mais do intervalo. Para encolher, chama madvise com MADV_REMOVE para liberar páginas ao sistema operacional. Como o espaço de endereçamento virtual nunca se move, as estruturas centrais do Postgres permanecem em grande parte inalteradas; o design conecta e desconecta a memória física por trás delas. Cada backend usa mprotect para definir as permissões das páginas (PROT_NONE, somente leitura ou leitura e escrita) em sincronia com a população e a remoção, de modo que nenhum backend toque memória sem lastro durante um redimensionamento. Propostas anteriores usavam espaços de endereçamento por backend com indireção de ponteiros, o que, segundo o artigo, acrescentava complexidade substancial.

### Como as estruturas de dados dos shared buffers são organizadas
Os shared buffers são rápidos porque são arrays planos indexados de 0 a N (agora max_shared_buffers). Um buffer é endereçado diretamente pelo seu slot: o descritor 7 sempre mapeia para o quadro 7. O descritor registra a identidade da página e o estado em tempo de execução (sujo ou limpo, estado de I/O, locks, contagem de pins), e o quadro guarda a página de 8 KB. Outras propostas alocavam grupos segmentados de arrays a cada redimensionamento; o design adotado mantém o layout plano e acompanha quanto de cada array está populado versus reservado.

### Crescimento
Crescer é direto. Para expandir de 100 para 1.000 buffers, o Postgres chama madvise(MADV_POPULATE_WRITE) para lastrear os slots 100 a 1.000, atualiza as permissões com mprotect e publica o novo limite superior para que os backends possam alocar imediatamente no novo intervalo.

### Encolhimento
Encolher é mais difícil, porque backends ativos podem manter referências a páginas do intervalo que está sendo desativado. Encolher de 1.000 para 100 buffers ocorre em quatro etapas coordenadas:
1. Interromper novas alocações: os backends param de colocar páginas recém-lidas nos slots 100 a 1.000.
2. Drenar buffers não fixados: assim que todos os backends reconhecem o novo teto mais baixo, o Postgres despeja os buffers não fixados no intervalo.
3. Aguardar buffers fixados: um backend mantém um pin no buffer enquanto usa um ponteiro direto para as tuplas de uma página, o que impede que vacuum ou despejo movam aquela memória. O Postgres não aborta consultas ativas; continua despejando páginas não fixadas e aguarda a liberação dos pins.
4. Proteger e desconectar: quando todos os pins são liberados, cada backend aplica mprotect para bloquear o acesso ao intervalo, e o Postgres chama madvise(MADV_REMOVE) para devolver a memória ao sistema operacional.

O artigo afirma que, uma vez estabelecido o protocolo, encolher os arrays de buffers e de descritores é a parte mais limpa do projeto. O gargalo mais difícil é a tabela hash de busca de buffers.

### A tabela de buffers: do DynaHash ao DynaTable
O Postgres usa o DynaHash, uma tabela hash de propósito geral com divisão de buckets, para sua tabela de busca de buffers. O artigo considera o DynaHash mal adequado a esse caminho quente e muito difícil de encolher. Mantê-lo com tamanho estático em max_shared_buffers, como faziam os conjuntos de patches anteriores, desperdiça memória quando o banco escala para baixo. A Databricks informa a seguinte pegada de memória do DynaHash quando shared_buffers encolhe para 1 GiB de buffers ativos:

| max_shared_buffers | Pegada de memória do DynaHash | Overhead com 1 GiB de shared_buffers ativos |
| --- | --- | --- |
| 1 GiB | ~8 MiB (figura), menos de 10 MB (texto) | ~0,78% (figura), menos de 1% (texto) |
| 2 GiB | ~16 MiB | ~1,56% |
| 4 GiB | ~32 MiB | ~3,13% |
| 8 GiB | 64 MB | ~6% (figura: ~6,25%) |
| 16 GiB | ~128 MiB | ~12,5% |
| 32 GiB | ~256 MiB | ~25% |
| 64 GiB | 512 MB | ~50% |

O comentário do artigo: gastar 512 MB em uma tabela hash para indexar 1 GB de buffers ativos é insustentável para autoscaling serverless. Um estagiário da Databricks implementou o DynaTable, uma tabela hash encolhível construída em torno do padrão de array linear dos shared buffers. A maior parte da memória do DynaHash vai para elementos dispersos de cerca de 48 bytes cada, ligados por ponteiros C e gerenciados por listas livres. O DynaTable remove tanto as listas livres quanto a navegação por ponteiros, alinhando os elementos de hash um a um com o array de buffers: o quadro de buffer 7, o descritor de buffer 7 e o elemento de hash 7 compartilham um mesmo índice. As cabeças de bucket e os links de encadeamento armazenam índices inteiros em vez de ponteiros, com -1 marcando o fim de uma cadeia. Encolher de 9 buffers para 5 significa baixar o índice máximo de entradas e desconectar os slots 6 a 9 com o mesmo mecanismo de madvise e mprotect.

Os microbenchmarks da Databricks mostram estes resultados (a figura dá ns por operação e ciclos de CPU):
- Busca: 20,0 ns (58 ciclos) para 16,2 ns (47 ciclos), 1,23x mais rápido. O texto coloca isso em 23% mais rápido, cerca de 11 ciclos economizados por busca.
- Inserção: 29,2 ns (85 ciclos) para 11,1 ns (32 ciclos), 2,63x mais rápido.
- Remoção: 77,2 ns (224 ciclos) para 12,5 ns (36 ciclos), 6,18x mais rápido.

A Databricks diz que o impacto de ponta a ponta nas consultas varia conforme a carga de trabalho. Afirma que o DynaTable é totalmente encolhível ao mesmo tempo que torna mais rápido um dos caminhos mais quentes do Postgres. O patch está na lista pgsql-hackers, e a equipe trabalha com desenvolvedores da comunidade para mirar o PostgreSQL 20.

### Impacto de desempenho do redimensionamento
Para testar o requisito de zero regressão, a Databricks executou cargas contínuas de pgbench durante um crescimento de 4 GB para 64 GB e um encolhimento de 64 GB para 4 GB. A vazão ficou dentro da variação normal da linha de base. Durante o crescimento, ela caiu para um mínimo de 0,94 da média anterior ao redimensionamento, e o encolhimento não mostrou degradação perceptível. Segundo a Databricks, crescer e encolher o pool de buffers e o DynaTable não causa interrupção mensurável em consultas ativas.

## Parte 3: LTAP
Shared buffers dinâmicos tornam a camada de compute elástica. A Parte 3 volta ao armazenamento. Como o Lakebase persiste páginas do Postgres em object storage na nuvem, o Postgres operacional e o compute do lakehouse podem compartilhar dados diretamente, sem movê-los por pipelines tradicionais de ingestão. Isso sustenta o LTAP, a arquitetura do Lakebase para unificar dados do lakehouse e cargas vivas do Postgres sobre object storage compartilhado.

### Carregando dados do lake no Postgres
Um padrão comum é o feature serving. Equipes mantêm grandes conjuntos de dados em formatos abertos de lakehouse, como Delta Lake ou Apache Iceberg, e carregam um subconjunto da camada gold no Postgres para lookups pontuais em milissegundos por aplicações online. Tradicionalmente, isso significa que o Apache Spark executa leituras paralelas e operações COPY paralelas no primário em produção. O primário precisa interpretar linhas, montar páginas de heap, atualizar índices, gerar e descarregar WAL e enviar as gravações ao armazenamento, enquanto ainda atende consultas de produção. Esse custo de ingestão concorre com o tráfego ativo, então as equipes geralmente agendam cargas em massa em janelas de manutenção fora do horário de pico.

> ❌ **Anti-padrão — carregar em massa pelo primário ativo:** executar COPY paralelo a partir do Spark no mesmo escritor do Postgres que atende a aplicação. **Por que as pessoas fazem isso:** é a forma padrão de colocar dados no Postgres, e o artigo não argumenta que seja incomum. **Consequência:** a carga concorre com o tráfego ativo e força o agendamento fora do horário de pico. **Correção:** montar as páginas do Postgres offline e anexá-las, como na próxima seção.

### Invertendo a lógica: montando páginas do Postgres no Spark
Com o LTAP, as tabelas sincronizadas têm suas páginas do Postgres montadas offline no Spark e anexadas ao Postgres por meio do object storage, contornando o escritor primário. Os executores do Spark rodam um motor Postgres em sandbox para ler o dataset do lakehouse e construir páginas de heap nativas do Postgres e índices de chave primária, e então gravam os arquivos de página diretamente no object storage. O Lakebase coordena os metadados em três etapas:
1. Antes de o Spark montar as páginas, o Lakebase cria uma tabela oculta no Postgres e obtém seu Object Identifier (OID), que o Spark incorpora nas estruturas de página.
2. Quando o Spark deposita os arquivos de página no object storage, o Lakebase instrui os Pageservers a registrá-los e colocá-los em cache.
3. Dentro do Postgres, o Lakebase troca atomicamente os dados da tabela ativa com ATTACH PARTITION e DETACH PARTITION.

As aplicações veem o novo snapshot imediatamente, sem downtime e sem carga de compute ou de WAL no primário ativo. A frase do artigo: com o LTAP, o primário se torna um cliente do armazenamento. O Spark constrói o estado do Postgres, e o primário apenas o publica.

### Sem impacto no Postgres, e muito mais rápido
Comparando CPU, memória e largura de banda de WAL durante uma importação tradicional por COPY com uma carga de tabela sincronizada via LTAP, o COPY causa uso intenso de recursos no primário, enquanto o LTAP não registra carga mensurável no Postgres. A Databricks informa estes tempos de carga:

| Carga de trabalho | Método tradicional | Tabelas sincronizadas via LTAP |
| --- | --- | --- |
| Benchmark interno (1 TB) | 8 horas (COPY) | 4 minutos |
| Cliente de produção (cerca de 1 bilhão de linhas) | mais de 8 horas (pipeline JDBC) | 10 minutos (zero impacto no Postgres ativo) |

### O armazenamento compartilhado funciona nas duas direções
Como as páginas do Postgres ficam em object storage compartilhado, os dados fluem nos dois sentidos. O Spark pode escrever páginas do Postgres no lake, e motores analíticos podem ler páginas vivas do Postgres diretamente dele. O Lakehouse//RT, o motor de data warehouse em tempo real da Databricks, lê páginas do Postgres a partir do object storage e dos Pageservers, enquanto coordena com o primário para devolver resultados analíticos atualizados e transacionalmente consistentes. O artigo contrapõe isso à maioria das integrações, como o pg_duckdb, que puxam dados do lakehouse para dentro do Postgres para executar análises localmente. O LTAP inverte o sentido: dados vivos do Postgres vão para o motor de warehouse sem cópia nem duplicação de armazenamento.

### Lendo dados do Postgres no próprio lugar
Em uma configuração tradicional, consultar dados operacionais a partir de um warehouse exige pipelines de Change Data Capture (CDC) ou de espelhamento, que adicionam overhead operacional e atraso de replicação. Com o LTAP, o compute do Lakebase trata as escritas OLTP no armazenamento compartilhado, e o Lakehouse//RT lê essas páginas no próprio lugar. O motor interpreta os layouts nativos de página do Postgres e aplica as regras de visibilidade do Postgres Multi-Version Concurrency Control (MVCC) para filtrar linhas, o que, segundo o artigo, oferece leituras analíticas frescas e consistentes sem pipelines de sincronização.

> ❌ **Anti-padrão — espelhar dados operacionais no warehouse:** copiar tabelas vivas do Postgres para o armazenamento analítico por meio de jobs de CDC ou de espelhamento. **Por que as pessoas fazem isso:** o warehouse não consegue ler o armazenamento operacional diretamente. **Consequência:** overhead operacional e atraso de replicação entre as duas cópias. **Correção:** ler as páginas compartilhadas no próprio lugar, como faz o LTAP. O artigo apresenta isso como alternativa aos pipelines de CDC, e não como regra geral.

### Snapshots MVCC para leituras corretas e consistentes
Ler páginas vivas com segurança exige mais do que ler o armazenamento em um LSN. Páginas em um dado LSN podem conter tuplas não confirmadas ou abortadas, então a visibilidade depende do estado de transações do Postgres, incluindo o commit log (CLOG). Antes de varrer o armazenamento, o Lakehouse//RT faz um handshake leve, somente de metadados, com o Postgres:
1. O driver solicita metadados do catálogo de tabelas, estatísticas, um LSN de leitura e um snapshot MVCC.
2. O snapshot MVCC é uma estrutura pequena com IDs de transações ativas (XIDs) e limites de visibilidade, então nenhum dado é copiado.
3. O motor lê as páginas dos Pageservers e do object storage e aplica a filtragem MVCC completa do Postgres para devolver um conjunto de resultados consistente.

> 🔎 Contexto adicional: um transaction ID (XID) identifica uma transação do banco de dados; a visibilidade MVCC usa XIDs para decidir quais versões de linha um determinado leitor pode ver.

### Desempenho: TPC-H
A Databricks fez benchmark do TPC-H com scale factor 10 (SF10) em três configurações, normalizado para o Lakehouse//RT sobre tabelas Delta Lake nativas:

| Motor de execução e formato de armazenamento | Tempo total relativo de consulta (menor é melhor) |
| --- | --- |
| Lakehouse//RT sobre Delta Lake (colunar nativo) | 1x |
| Lakehouse//RT sobre páginas vivas do Postgres (LTAP) | 3,3x |
| PostgreSQL (execução orientada a linhas) | 33x |

Segundo a Databricks, ler páginas do Postgres orientadas a linhas é mais lento do que a execução colunar nativa do Delta, mas o Lakehouse//RT sobre o armazenamento vivo do Postgres roda cerca de 10x mais rápido do que executar as mesmas consultas no próprio Postgres. A alegação é que as equipes podem unir tabelas do lakehouse com dados operacionais vivos em um único motor, sem ETL. Estes são resultados de benchmark da própria Databricks, em uma única carga de trabalho.

## Conclusão
Separar compute e armazenamento dá ao Lakebase sua experiência serverless: provisionamento em menos de um segundo, branches instantâneos sem cópia e compute que escala até zero. Isso também impulsiona mudanças centrais dentro do PostgreSQL e possibilita integração no nível de armazenamento com o lakehouse.

- Shared buffers dinâmicos tratam o lado do compute. Uma instância em execução pode crescer e encolher o shared_buffers conforme o compute escala, sem reinício e, segundo a Databricks, sem interrupção mensurável da carga de trabalho. Os patches de redimensionamento de shared buffers e de DynaTable da Databricks estão sendo desenvolvidos abertamente na lista pgsql-hackers.
- O LTAP trata o lado da movimentação de dados. Postgres e lakehouse compartilham object storage, então os dados se movem nos dois sentidos sem pipelines. O Spark grava páginas do Postgres diretamente para carregar terabytes em minutos por meio de tabelas sincronizadas, e o Lakehouse//RT lê páginas vivas no próprio lugar com visibilidade MVCC completa, eliminando cópias duplicadas e o atraso de CDC.

## 🧠 Modelos mentais
### Separe velocidade bruta de durabilidade
**O modelo:** um disco local rápido não é o mesmo que um commit durável. A durabilidade depende de quantos domínios de falha guardam os dados.
**Como aplicar:** compare sistemas no mesmo nível de durabilidade e disponibilidade, como NVMe de nó único contra um quórum multi-AZ.

### Arrays planos onde o índice é a identidade
**O modelo:** o descritor de buffer 7, o quadro de buffer 7 e o elemento de hash 7 compartilham um mesmo índice de array, então nada precisa de ponteiros ou listas livres para encontrá-los.
**Como aplicar:** quando uma estrutura precisa encolher, prefira arrays indexados por posição a nós ligados por ponteiros, de modo que encolher signifique baixar um limite e desmapear a cauda.

### Reserve o teto, popule sob demanda
**O modelo:** reserve todo o intervalo de endereços na inicialização sem lastreá-lo, e então lastreie ou delastreie páginas conforme a carga muda, com permissões de acesso impondo o que é válido.
**Como aplicar:** separe um máximo estático da alocação ativa, e faça cada mudança na parte ativa passar por um único protocolo coordenado.

### Ramifique numa linha do tempo, não numa cópia
**O modelo:** um branch compartilha o histórico com seu pai até um ponto no tempo, e então registra seu próprio histórico divergente.
**Como aplicar:** crie ambientes de desenvolvimento ou de migração a partir de um ponto escolhido da linha do tempo, e aceite que eles costumam ser efêmeros.

### O primário como cliente do armazenamento
**O modelo:** construa o estado caro em outro lugar e deixe o primário apenas publicá-lo ao anexá-lo.
**Como aplicar:** tire as cargas em massa do caminho de escrita, para que o escritor ativo atenda o tráfego e não absorva também o custo da ingestão.

## 🔑 Principais conclusões
- O Lakebase separa o compute do Postgres do armazenamento multi-AZ: os commits são duráveis em um quórum 2 de 3 de Safekeepers em AZs, e as páginas persistem no object storage.
- Réplicas de leitura se conectam ao armazenamento compartilhado, então um novo leitor adiciona compute, não uma cópia dos dados.
- O Postgres precisa aprender a redimensionar shared buffers online, porque adicionar RAM ao host sozinho deixa o cache no tamanho da inicialização.
- Uma tabela hash de propósito geral mantém boa parte da memória após um encolhimento; o design alinhado por índice do DynaTable remove esse custo e acelera buscas, inserções e remoções nos microbenchmarks da Databricks.
- Tabelas sincronizadas montam páginas do Postgres no Spark e as anexam ao banco ativo, o que, segundo a Databricks, reduz cargas de 1 TB de 8 horas para 4 minutos, sem carga mensurável no primário.
- O Lakehouse//RT pode ler páginas vivas do Postgres no próprio lugar, aplicando regras MVCC por meio de um handshake somente de metadados, então a análise não precisa de pipeline de CDC. A Databricks informa 3,3x o tempo do Delta no TPC-H SF10 em seu próprio benchmark.

## 🏛️ Para o Kenji
_Esta é uma interpretação, não do autor._ Para um arquiteto, o padrão útil é a separação entre uma camada de armazenamento compartilhado durável e um compute substituível, que muda onde as decisões de escala, backup e análise podem ser tomadas. Onde dados do lakehouse e dados operacionais hoje se encontram por meio de CDC ou de jobs noturnos, vale comparar o modelo do LTAP com esses pipelines em termos de atraso, custo e raio de impacto. A questão em aberto que ele levanta é quanto do design depende da camada de armazenamento de um único fornecedor, e quão portável seria a abordagem de páginas compartilhadas se os dados tivessem de sair da plataforma.

## 📚 Plano de leitura
### A partir do artigo
- [Visão geral do LTAP](https://docs.databricks.com/aws/en/oltp/projects/ltap-overview) — a arquitetura para a qual este post caminha, a partir da documentação do produto.
- [Arquitetura do Lakebase](https://docs.databricks.com/aws/en/oltp/projects/architecture) — a referência para as camadas de Safekeeper e Pageserver.
- [Visão geral da arquitetura do Neon](https://neon.com/docs/introduction/architecture-overview) — o design upstream sobre o qual o Lakebase se apoia.
- [Patch de shared buffers dinâmicos](https://commitfest.postgresql.org/patch/6652/) — o patch aberto em que o design da Parte 2 é acompanhado.
- [Repensando réplicas de leitura na arquitetura do Lakebase](https://www.databricks.com/blog/rethinking-read-replicas-lakebase-architecture) — como os Safekeepers distribuem o WAL para os nós de leitura.
- [Desmentindo mitos sobre o LTAP](https://www.databricks.com/blog/dispelling-ltap-myths) — a refutação do fornecedor a objeções comuns ao LTAP.
- [Tabelas sincronizadas](https://docs.databricks.com/aws/en/oltp/projects/sync-tables) — o mecanismo de carga em massa por trás dos números de 10 minutos e de 4 minutos.
- [pg_duckdb](https://github.com/duckdb/pg_duckdb) — a abordagem contrastante, que puxa dados do lakehouse para dentro do Postgres.
### Para ir além
- Internals de memória compartilhada e do buffer manager do Postgres — necessários para julgar o design de buffers dinâmicos por seus méritos.
- Armazenamento copy-on-write e reconstrução de páginas indexada por LSN — as ideias centrais por trás do branching instantâneo e das leituras em um ponto no tempo.
- Multi-Version Concurrency Control (MVCC) e o commit log — necessários para entender como um motor externo lê páginas vivas corretamente.

## 🔗 Conceitos
- [Write-ahead log](/pt-br/concepts/data/write-ahead-log.md)
- [Transação e ACID](/pt-br/concepts/data/transactions-acid.md)
- [Replicação e particionamento (sharding)](/pt-br/concepts/backend-systems/replication-partitioning.md)
- [Cache](/pt-br/concepts/backend-systems/caching.md)
- [Serverless](/pt-br/concepts/cloud-infra/serverless.md)
- [Object storage](/pt-br/concepts/cloud-infra/object-storage.md)
- [Virtualização e containers](/pt-br/concepts/cloud-infra/virtualization-containers.md)
- [Data warehouse, data lake e lakehouse](/pt-br/concepts/data/data-warehouse-lake-lakehouse.md)
- [OLTP vs OLAP](/pt-br/concepts/data/oltp-olap.md)
- [ETL / ELT e pipeline de dados](/pt-br/concepts/data/etl-elt-pipeline.md)
- [Change data capture](/pt-br/concepts/data/change-data-capture.md)
- [Time travel](/pt-br/concepts/data/time-travel.md)
- [Storage engines: árvores LSM e B-trees](/pt-br/concepts/data/storage-engines-lsm-btree.md)
- [Tolerância a falhas e redundância](/pt-br/concepts/backend-systems/fault-tolerance.md)
