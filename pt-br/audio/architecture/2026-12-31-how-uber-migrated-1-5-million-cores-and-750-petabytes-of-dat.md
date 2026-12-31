---
type: Narration
title: "Como a Uber Migrou 1,5 Milhão de Cores e 750 Petabytes de Data Lake para a Cloud"
description: "Episódio em áudio (cerca de 7 minutos) sobre a nota 'How Uber Migrated 1.5 Million cores and 750 Petabytes of Datalake to the Cloud'."
narrates: /notes/architecture/2026-12-31-how-uber-migrated-1-5-million-cores-and-750-petabytes-of-dat.md
lang: pt-br
order: 1
est_minutes: 7
style: dialogue
notion_url: https://app.notion.com/p/447baf74172d81b2bdd7c152c6a2555d
translation_of: /audio/architecture/2026-12-31-how-uber-migrated-1-5-million-cores-and-750-petabytes-of-dat.md
---
A: {Upbeat, curious, leaning in} Então, o papo de hoje é como a Uber mudou o data lake inteiro dela pro Google Cloud. A fonte é o Uber Engineering, escrito por Kartik Bommepally, Vijay Mann e Abhi Khune, publicado em meados de dezembro. <short pause> Por que um arquiteto deveria se importar?

B: {Calm, confident explanation with natural pauses} Porque é um período híbrido numa escala que a maioria de nós nunca vai encostar. Setecentos e cinquenta petabytes e um milhão e meio de cores, movidos ao longo de três anos, com a produção rodando o tempo todo.

A: {Half laughing} Três anos rodando dois data lakes ao mesmo tempo. <short pause> Isso é pesadelo ou aula de mestre, né?

B: {Amused, relaxed} |Uhum.| Provavelmente os dois. A maioria de nós já viveu alguma versão desse meio-termo.

A: {Curious, settling in} Ok. Então, qual é a grande ideia?

B: {Calm, confident explanation with natural pauses} A Uber não simplesmente copiou os dados de um lado pro outro. Durante a transição, eles trataram o data lake on-prem e o data lake na cloud como um único namespace, decidiram a replicação dataset por dataset e deram a cada dataset exatamente um ambiente com autoridade de escrita. <short pause> É essa a tese.

A: {Thoughtful} Então, menos uma cópia de dados, mais rodar dois lakes como se fossem um só. Certo?

B: {Warm, matter-of-fact} Exato.

A: {Curious, leaning in} Um desvio rápido: o que é um data lake, comparado com um data warehouse?

B: {Calm, explaining} Um data lake guarda dado bruto, de qualquer formato, de forma barata, em object storage. Object storage guarda os dados como objetos nomeados em buckets planos, e não como arquivos dentro de pastas. Já um warehouse guarda dado limpo e estruturado, feito pra análise. O lake da Uber rodava no Hadoop Distributed File System, o HDFS.

A: {Upbeat} Bora seguir a ordem das ideias na nota. Primeiro: o que eles mudaram de fato?

B: {Calm, explaining} Pools de recursos de computação, que são as filas do YARN ou os clusters do Kubernetes. Capacidade, cota e dono são atribuídos nesse nível, então o pool é a unidade que libera hardware. Cada zona on-prem precisava ser totalmente esvaziada antes de poder ser desligada. <short pause> Um pool só meio movido não libera nada.

A: {Puzzled} Por que não seguir o grafo de dependências, começando pelos consumidores ou pelas fontes?

B: {Patient, explaining} Esse é o modelo intuitivo, e a maioria das pessoas pensa nele primeiro. Mas as cargas de trabalho de um pool estão espalhadas pelo grafo inteiro. Além disso, os jobs batch têm picos em horários diferentes do dia, então mover metade dos jobs de um pool não libera metade da capacidade dele.

A: {Curious} Lineage sendo o mapa de quais pipelines produzem e consomem cada dataset, né?

B: {Calm} |Isso.| Exato. As equipes moveram as próprias cargas de trabalho e datasets juntos, então o grafo acabou dividido entre os dois ambientes. O artigo diz que isso era esperado, e foi by design.

A: {Surprised, half laughing} Dividido by design. Ok.

A: {Upbeat} Segunda ideia: os dados em si. Tudo foi copiado?

B: {Calm, explaining} Não. Réplicas completas em todo lugar nunca foram uma opção, porque a capacidade on-prem encolhia a cada zona desligada. Cada dataset teve a própria decisão. Pega um dataset lido por centenas de pipelines e raramente alterado: isso justifica uma réplica local. Já datasets enormes, reescritos de hora em hora mas lidos só algumas vezes por dia, saem mais baratos se forem lidos atravessando a fronteira. <short pause> A regra é: bytes lidos através da fronteira versus bytes alterados.

A: {Curious} E quem faz as consultas vê só um nome de tabela?

B: {Calm, explaining} Vê. Os query engines, Spark e Presto, pedem as tabelas pelo nome. Dois Hive Metastores federados, um de cada lado, guardam os metadados das tabelas e resolvem onde os dados estão de fato. Um desvio rápido: metadado é dado sobre dado, tipo o que um dataset contém e onde ele fica.

A: {Serious, leaning in} Essa é a parte que eu desenharia num quadro branco. Um write primary por dataset.

B: {Firm, calm} Exatamente um ambiente pode escrever em cada dataset. As cópias secundárias são sincronizadas de forma incremental, e ninguém mais pode escrever. <short pause> O artigo chama isso de requisito de correção, porque escritas concorrentes nessa escala não podem ser reconciliadas direito.

A: {Thoughtful} Então a primary de uma tabela pode estar on-prem, enquanto a de outra está na cloud.

B: {Calm} |Uhum.| Isso. Escrita é permitida no lado primary e bloqueada em todo o resto.

A: {Curious} Mas a replicação é assíncrona, né? E as leituras?

B: {Calm, explaining} Pois é, então não existe garantia de read-after-write entre os ambientes. Quem lê uma secundária pode ver um estado atrás da primary. A resposta foi diferenciar por carga de trabalho. Um desvio rápido: eventual consistency significa que as cópias convergem quando as escritas param, mas até lá elas podem discordar.

A: {Thoughtful} Então as consultas ad hoc aceitam um pouco de defasagem.

B: {Calm} Aceitam. O ETL agendado não pode. ETL, extract, transform e load, é um pipeline que move e reformata dados num agendamento. A saída dele alimenta pipelines downstream, então rodar em cima de uma cópia atrasada espalha o erro pelo grafo. <short pause> Três mecanismos resolveram isso.

A: {Upbeat} Manda os nomes.

B: {Calm, explaining} O Routability Service acompanha a saúde de cada dataset em cada ambiente, com base no atraso em relação à primary, e posiciona as consultas onde as fontes estão saudáveis. As leituras remotas federadas permitem que uma tabela sem cópia local ainda seja resolvida através da fronteira. E o agendamento baseado em freshness segura um pipeline até que os datasets upstream alcancem, com um atraso limitado para que ninguém espere para sempre.

A: {Surprised} Segura o pipeline?

B: {Calm} |Ah.| Segura. O custo é um atraso curto e limitado em troca de uma saída fresca. Pipelines de altíssima frequência ficaram isentos.

A: {Upbeat, curious} Onde isso aparece num sistema que um arquiteto desenha?

B: {Calm, explaining} Em qualquer lugar onde você atravessa uma transição com dois ambientes rodando, ou espalha dados entre provedores. O link de rede era limitado, então a equipe acompanhou a utilização de perto e moveu para a cloud os pipelines mais pesados em input-output. Isso manteve a maior parte das leituras pesadas local.

A: {Serious} Ok, os pontos de atenção.

B: {Firm, calm} Três se destacam. Migrar seguindo o grafo de dependências, que deixa zonas presas. Réplicas completas em todo lugar, que estouram o orçamento. E mandar toda consulta de um dataset popular pra primary, o que sobrecarrega um lado enquanto o outro fica ocioso.

A: {Thoughtful} E as correções?

B: {Calm} Migrar por pool e por equipe. Decidir a replicação por dataset. Tratar o freshness como um limite, para que as consultas sigam o compute disponível entre as cópias saudáveis.

A: {Curious} E a mudança em si?

B: {Calm, explaining} Em lotes. O orquestrador de migração primeiro roda um dry run, que não altera estado nenhum e só valida o lote. Depois replica os datasets, pausa os pipelines entre as execuções agendadas, move a autoridade de escrita e retoma tudo na cloud. Se a passagem falhar no meio do caminho, o lote faz rollback. <short pause> Pra dono de pipeline, isso é uma pausa entre duas execuções, e não uma interrupção.

A: {Surprised, half laughing} Dry run quer dizer só planejamento, sem escrita nenhuma?

B: {Calm} Isso. Estima antes de se comprometer.

A: {Warm, reflective} <long pause> Rapidinho, o resumo. A Uber moveu 750 petabytes e 1.5 milhão de cores rodando dois lakes como se fossem um. Um write primary por dataset manteve as escritas corretas, enquanto a defasagem limitada manteve a produção funcionando. Lotes com dry runs e rollback tornaram cada mudança segura. <short pause> Duas perguntas pra você pensar, Kenji. Do que a regra do write primary protege? E qual dos três mecanismos de consistência você escolheria primeiro numa plataforma que você mesmo desenhasse?
