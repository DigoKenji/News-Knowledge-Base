---
type: Narration
title: 'Apresentação: The Rise of the Streamhouse: Idea, Trade-Offs, and Evolution'
description: 'Episódio de áudio (cerca de 7 minutos) sobre a nota "Apresentação: The Rise of the Streamhouse: Idea, Trade-Offs, and Evolution".'
narrates: /notes/architecture/2027-01-02-the-rise-of-the-streamhouse-idea-trade-offs-and-evolution.md
lang: pt-br
order: 1
est_minutes: 7
style: dialogue
notion_url: https://app.notion.com/p/449baf74172d8177b1b3f5a2d6cd8d39
translation_of: /audio/architecture/2027-01-02-the-rise-of-the-streamhouse-idea-trade-offs-and-evolution.md
---
A: {Upbeat, curious, leaning in} Hoje o tema é "The Rise of the Streamhouse: Idea, Trade-Offs, and Evolution", uma apresentação da InfoQ com Giannis Polyzos e Anton Borisov. <short pause> Por que um arquiteto deveria se importar?

B: {Calm, confident explanation with natural pauses} Porque ela ataca uma stack muito comum. O Kafka carrega os eventos, o Flink processa, e os resultados são copiados pra um key-value store, um motor de analytics em tempo real e um data lake. Cada cópia aumenta custo e latência.

A: {Thoughtful, slightly skeptical} Então a proposta é uma cópia só, e você só muda o quão fresco o dado está. É isso mesmo que eles afirmam?

B: {Steady, friendly} É essa a tese. Os dois palestrantes trabalham no Apache Fluss, ou contribuem com ele, que é justamente o sistema que eles estão propondo. Então trata essas comparações como opinião deles, não como uma revisão independente.

A: {Curious, reassured} Justo. Me dá a tese em palavras simples.

B: {Calm, confident explanation with natural pauses} Guarda cada stream como uma tabela com um changelog, e depois move os dados mais antigos pra open table formats. <short pause> Uma abstração de tabela só substitui o log, o state store, o banco de serving e o lake.

A: {Satisfied, summarizing} Então uma tabela, com níveis diferentes de frescor. Por onde eles começam?

B: {Explaining, patient} Pelos primitivos. Primeiro, o write-ahead log, ou WAL: um registro append-only onde cada mudança é escrita antes de ser aplicada. Se o banco cai, você reexecuta esse log pra reconstruir o estado mais recente.

A: {Leaning in} Um desvio rápido: como isso vira um stream?

B: {Explaining} Isso é change data capture, CDC. Como o WAL registra toda operação, dá pra ler ele como stream e encaminhar cada insert, update e delete confirmado pra jusante. |Isso.|

A: {Skeptical, smiling} Kafka também é um log. Por que não usar ele direto?

B: {Calm} O Kafka é append-only, então não consegue expressar um update. Ele mantém o log, mas não uma tabela com chave primária. Um processador como o Flink precisa adicionar um operador de changelog normalizado. <short pause> Esse operador emite mais I pra insert, menos U e mais U pro valor antigo e o novo num update, e menos D pra delete.

A: {Half laughing} Menos U, mais U. <chuckles> Tá bom, são muitos símbolos. Por que a palestra dá tanta importância a isso?

B: {Explaining} Porque com um changelog, o stream e a tabela são duas visões da mesma coisa. Isso é a stream-table duality. As mudanças são o stream, e o estado que elas produzem é a tabela. A palestra diz que as key-value tables do Fluss fazem isso "exactly in one entity", numa entidade só, e não entre dois sistemas.

A: {Thinking aloud} E o lado do storage? Onde entra o lake?

B: {Explaining} Object storage, tipo S3, guarda objetos nomeados em buckets planos, que você acessa por HTTP. Em cima disso ficam os open table formats, como o Iceberg. Isso é um lakehouse: um data lake com recursos de data warehouse, tipo transações e schemas. O Fluss adiciona uma camada quente, e os dados mais antigos vão pra camadas morna e fria. Isso é tiered storage. |Uhum.|

A: {Surprised} Offload com zero cópia? Parece bom demais.

B: {Cautious} A palestra fala isso, mas eu não forçaria mais. <short pause> Não tem benchmark nenhum. Agora, o problema de estado. Um stream-to-stream join normalmente mantém as duas entradas dentro do processador, e isso pesa.

A: {Curious} Então como o Fluss ajuda?

B: {Explaining} Com o Delta Join. Pega orders juntado com payments. Você lê o changelog de um lado, e depois procura a chave correspondente do outro lado no Fluss, em vez de segurar os dois lados no Flink. O Anton diz que isso tem mais a ver com o Flink, e que já é possível hoje.

A: {Skeptical} Mas o RocksDB parece o banco de verdade.

B: {Firm, calm} Pelo relato da palestra, não é. O RocksDB é uma materialização, e o log replicado é a fonte da verdade. Uma escrita busca o último estado, gera o changelog e espera a replicação. Até lá, os registros ficam num prewrite buffer. |Hum.|

A: {Quick, curious} O que define quando um registro conta como seguro?

B: {Explaining} O high watermark. É a posição até onde o log está replicado. Só os registros abaixo dele contam como duráveis e são descarregados no RocksDB. Depois de uma troca de líder, o novo líder se recupera de um snapshot e reexecuta os registros em voo.

A: {Gasping slightly} Espera, então as escritas andam antes da replicação terminar?

B: {Calm} Andam, pra manter o throughput alto. Essa é a visão especulativa, e ela pode dar rollback. <short pause> Esse é o trade-off.

A: {Upbeat} Agora a parte colunar. Por que o layout importa?

B: {Explaining} O Arrow é um layout de memória colunar, e o log do Fluss usa o formato de streaming Arrow IPC. Como os dados são colunares, o servidor consegue podar colunas e partições, e mandar só o que foi pedido. Payloads do Kafka são bytes opacos, então o cliente precisa receber o registro inteiro e filtrar.

A: {Eager} Onde isso aparece num design real?

B: {Confident, explaining} O caso da Fresha. A Fresha é um provedor de agendamentos em beleza, bem-estar e saúde. Os dashboards dela lidam com 600 mil agendamentos, e a palestra não informa a janela de tempo, com 3.000 requisições por segundo. Alguns modelos têm de 20 a 30 joins.

A: {Dismayed} E o design antigo?

B: {Calm} CDC pro Snowflake, com uma materialização a cada 20 minutos, junto com o Postgres. Timeouts de quinze segundos faziam os clientes recarregarem páginas quando o dado não estava em cache. O novo design usa o StarRocks sobre tabelas nativas quentes e dados frios do lakehouse, com uma view do DBT separando os dois numa fronteira de três meses. A palestra diz que economizaram muito dinheiro, mas não dá números.

A: {Curious, leaning in} E o lado de IA? Feature stores aparecem?

B: {Explaining} Uma feature store serve um único conjunto de definições de features tanto pro treino quanto pra inferência online. A palestra diz que times costumam dividir entre Redis pra features em tempo real e BigQuery ou DynamoDB pro histórico, e essa divisão causa training/serving skew. O Fluss oferece stores de linha, colunar e vetorial. A palestra não dá resultado nenhum pra empresa que cita.

A: {Serious, leaning in} O que devia me deixar nervoso?

B: {Calm} Três coisas. Empilhar sistemas especializados copia dados, e invalidação de cache fica mais difícil. Depois, a unificação com DBT passa o peso pros engenheiros que modelam as queries e pros analistas que desenham os modelos. <short pause> E os palestrantes admitem que o Fluss ainda é jovem, e que ele "sometimes doesn't work". Fica de olho no tiering externo.

A: {Wry} Honesto, pelo menos. E geo-replicação?

B: {Explaining} Nada pronto. Dá pra espelhar clusters com um job do Flink, usar caminhos de object storage, ou testar um setup multi-cloud.

A: {Warm, summarizing} Resumo rápido. A palestra diz que uma streamhouse deve guardar cada stream como uma tabela consultável com changelog. Ela move os dados mais antigos pra open table formats. E substitui uma cadeia de sistemas de streaming e batch por uma abstração só. <long pause>

B: {Playful, inviting} Duas coisas pra pensar, Kenji. Qual a diferença entre o log replicado e o RocksDB, e qual deles é a fonte da verdade? E num stack com Kafka, por que o cliente acaba recebendo registros inteiros?
