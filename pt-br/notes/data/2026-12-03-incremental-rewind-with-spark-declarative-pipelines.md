---
type: Article Summary
title: Rewind incremental com Spark Declarative Pipelines
description: A Databricks defende que rebobinar um pipeline declarativo inteiro, suas tabelas e seu estado de streaming juntos, é melhor do que restaurar tabelas e executar backfills ad hoc.
resource: https://www.databricks.com/blog/incremental-rewind-spark-declarative-pipelines
tags:
- data
- data-engineering
- batch-stream-processing
- etl-elt-pipeline
- data-warehouse-lake-lakehouse
- idempotency
- time-travel
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-03T06:47:00-03:00'
sources:
- resource: https://www.databricks.com/blog/incremental-rewind-spark-declarative-pipelines
  title: Incremental rewind with Spark Declarative Pipelines
  author: Jose Torres
status: stable
source_url: https://www.databricks.com/blog/incremental-rewind-spark-declarative-pipelines
source: Databricks
source_type: blog
published: '2026-12-02'
domain: data
subdomain: data-engineering
concepts:
- batch-stream-processing
- etl-elt-pipeline
- data-warehouse-lake-lakehouse
- idempotency
- time-travel
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/42bbaf74172d81d98e83f6ac02b776a9
lang: pt-br
translation_of: /notes/data/2026-12-03-incremental-rewind-with-spark-declarative-pipelines.md
---

## 🎯 Tese central
Recuperar um pipeline de dados em streaming é mais confiável quando se rebobina o pipeline inteiro, seus dados de tabela e seu estado operacional juntos, até um snapshot salvo, e se reexecuta com a correção, em vez de restaurar tabelas e executar backfills ad hoc.

## 🧭 Por que o autor escreveu
Dados ruins entram nos pipelines por falhas da fonte, transformações com bugs e mudanças upstream que chegam antes de os agregados serem atualizados, e a solução habitual é uma série de correções manuais e backfills. Essa abordagem fica mais difícil conforme um pipeline cresce para milhares de tabelas. Se a tese se sustentar, um resultado ruim vira um rollback para um ponto anterior ao problema, seguido de um replay com a correção, de modo que o pipeline retoma como se nada tivesse dado errado ("as though nothing was ever wrong").

## Erros e o custo das correções ad hoc
O artigo começa afirmando que erros em engenharia de dados são inevitáveis. Eles vêm de três tipos de causa: um sistema de origem emite dados ruins, uma mudança em uma transformação introduz um bug sutil, ou mudanças upstream chegam antes de o processamento do agregado ter sido atualizado para lidá-las. A consequência é a mesma em todos os casos: o pipeline produziu resultados ruins que precisam de correção. A observação do autor é que a estratégia atual costuma significar correções ad hoc depois do fato.

### Time travel
Formatos de tabela abertos como o Delta Lake suportam time travel, que permite ler uma tabela como ela estava em um ponto anterior. O autor o usa para inspecionar cada tabela isoladamente, descobrindo quando o problema começou e quais dados precisam ser removidos ou corrigidos. Isso funciona bem para uma única tabela, então a dificuldade começa quando o problema abrange muitas. O time travel dá visibilidade ao passado, mas o artigo o trata como uma ferramenta de investigação por tabela, não como uma forma de reparar o pipeline inteiro.

> ❌ **Anti-padrão — Corrigir uma tabela por vez:** corrigir cada tabela afetada com uma correção manual própria assim que um resultado ruim é encontrado. **Por que as pessoas fazem isso:** o problema costuma aparecer em uma só tabela, e ferramentas por tabela como o time travel fazem a correção parecer contida. **Consequência:** o artigo observa que as correções costumam ser necessárias muito além de uma tabela, e dados ruins podem já ter migrado para o estado operacional, de modo que correções por tabela deixam passar parte do dano. **Correção:** reverter o pipeline inteiro para um ponto anterior ao problema e então reexecutar com a correção aplicada.

### Backfill
Um backfill reprocessa entradas históricas para regenerar resultados após uma correção. O artigo diz que o conjunto de dados a ser reprocessado é bastante difícil de calcular, porque exige um raciocínio complexo sobre os offsets originais no sistema de streaming de origem e sobre como esses offsets se propagaram por cada etapa. Uma única linha ruim em uma tabela também pode se espalhar para outras tabelas, de modo que o escopo do backfill pode crescer muito além do sintoma inicial.

### Watermark e estado operacional
Um pipeline mantém estado operacional além dos dados das tabelas. O artigo dá dois exemplos de dados ruins vazando para esse estado: uma linha ruim pode avançar indevidamente uma watermark, ou fluir para um buffer de agregação intermediário. Corrigir as tabelas de saída não repara automaticamente nenhum dos dois.

> 🔎 Contexto adicionado: Em streaming, uma watermark é um limite sobre o event time que informa ao motor quanto tempo esperar por registros atrasados antes de finalizar os resultados. Quando uma watermark passa de um intervalo de tempo, o motor normalmente deixa de aceitar dados para esse intervalo.

## A ideia do rewind e os pontos de rewind
O autor pergunta o que aconteceria se fosse possível rebobinar o pipeline de dados inteiro, dados de tabela e estado operacional igualmente, em todo o grafo de fluxo de dados, até um ponto no passado. Seria então possível aplicar a correção simples e retomar o processamento como se nada tivesse dado errado. A equipe construiu esse recurso sobre o Spark Declarative Pipelines (SDP). Ele permite voltar no tempo, inspecionar como os dados eram antes e reexecutar um pipeline de streaming a partir de um ponto escolhido, com as correções necessárias.

### Rewind
Rewind é a operação em nível de pipeline: ela devolve todas as tabelas e todos os fluxos a um estado anterior de uma só vez. Como os processos reexecutados também voltam, o pipeline não trata os dados reprocessados como já processados. O artigo descreve o resultado como um pipeline "pronto para execução novamente, sem necessidade de backfills ou coordenação ad hoc". Depois que as correções são aplicadas aos dados de entrada ou à lógica de transformação, o pipeline retoma a partir do estado rebobinado.

### Pontos de rewind
Durante a execução, o sistema gera periodicamente pontos de rewind. Cada um é um snapshot consistente de metadados que contém informações de todo fluxo e de todo dataset do pipeline. Quando algo dá errado, você escolhe um desses snapshots e executa o rewind para trazer o estado do pipeline de volta àquele momento.

> 🔎 Contexto adicionado: O post original inclui diagramas nas etapas de ponto de rewind e de seleção de snapshot. O texto extraído não os contém, então esta nota se baseia na prosa ao redor deles.

## Camadas de armazenamento do Delta Lake e por que o RESTORE não basta
O autor diz que a questão mais difícil é como isso funciona por baixo, e o restante do post cobre as tecnologias, os passos necessários para fazê-lo funcionar e os objetivos futuros. A primeira parte é a estrutura de armazenamento do Delta Lake.

O Delta Lake tem um sistema de armazenamento em múltiplos níveis. O núcleo de uma tabela é o log Delta, uma sequência de entradas de transação que segue o protocolo do Delta Lake. Cada entrada registra uma mudança na tabela, como os arquivos 101, 102 e 103 sendo adicionados, os arquivos 4, 5 e 6 sendo substituídos pelos arquivos 104 e 105, ou o arquivo 7 sendo removido sem substituição. Cada entrada de arquivo aponta para um caminho em blob storage, e esse caminho é onde os dados da tabela de fato vivem.

### O log de transações Delta
A camada extra de indireção adiciona complexidade, mas permite recursos como deletion vectors e liquid clustering, que, segundo o autor, entregam grandes ganhos de desempenho e manutenibilidade ao usar a estrutura do log de transações. O ponto-chave do artigo para este tema é que o log também pode servir como uma visão histórica. Como o histórico da tabela é apenas outro dataset no blob storage, qualquer usuário pode consultá-lo para ver quais operações aconteceram, quando e quem as executou.

### Histórico da tabela e RESTORE
Time travel e RESTORE dependem desse histórico. O time travel mostra qual era o conteúdo de uma tabela em um ponto passado específico. O RESTORE vai além e traz o conteúdo de volta a esse estado anterior.

### RESTORE reverte apenas os resultados
O alerta do autor é que o RESTORE reverte os resultados de uma escrita, mas os processos que fizeram a escrita não são afetados. Do ponto de vista deles, os dados já foram processados. Recuperar-se de um RESTORE, portanto, geralmente significa backfills ad hoc para corrigir o estado da tabela, e, dependendo do tamanho do pipeline, isso pode ir de incômodo a inviável.

> ❌ **Anti-padrão — Restaurar a tabela sem rebobinar seus escritores:** reverter uma tabela com RESTORE enquanto os processos que a escreveram mantêm seu progresso. **Por que as pessoas fazem isso:** o RESTORE é o rollback nativo de uma tabela, e é o primeiro passo óbvio. **Consequência:** os escritores ainda consideram os dados processados, então as linhas corretas nunca são reingeridas, e a recuperação vira um projeto de backfill. **Correção:** rebobinar os escritores e o estado deles junto com as tabelas, como faz o rewind em nível de pipeline.

## Pipelines declarativos, fluxos e a lacuna do RESTORE
O artigo observa que, em pipelines declarativos, o gerenciamento imperativo da execução é exatamente o que o framework busca evitar. Os [fluxos](https://docs.databricks.com/aws/en/ldp/concepts/#flows) do framework representam os processos de ingestão, e os [datasets](https://docs.databricks.com/aws/en/ldp/concepts/#datasets) são onde eles escrevem. Um RESTORE aplicado a fluxos e também a datasets resolveria o problema. Em vez de encontrar os dados de origem que foram apagados de um dataset e reingeri-los por um processo separado, você desfaria a ingestão inteira e a refaria como se estivesse acontecendo pela primeira vez.

### Pipelines declarativos
O framework de [pipelines declarativos](https://docs.databricks.com/aws/en/ldp/) permite descrever o que o pipeline deve produzir, e o motor o executa. O ponto do autor é que os operadores não deveriam ter de gerenciar os passos de execução manualmente. Por isso a falta de um rollback em nível de fluxo é especialmente dolorosa nesse modelo.

### Fluxos e datasets
Um fluxo é a parte que lê uma origem e escreve em um dataset. Um dataset é o alvo semelhante a uma tabela. Rebobinar um pipeline significa rebobinar os dois lados de cada par fluxo-dataset juntos. O artigo afirma que isso cria dois requisitos adicionais, que as próximas seções abordam.

## Escolhendo pontos de rewind para execuções acionadas e contínuas
Para rebobinar o pipeline, o sistema precisa identificar para qual versão voltar em cada dataset e em cada fluxo. Para execuções acionadas (triggered), isso é relativamente simples, porque snapshots podem ser feitos entre as atualizações. Para execuções contínuas, fluxos e datasets que dependem uns dos outros podem rodar em paralelo e fora de sincronia, então um ponto de corte único é mais difícil de encontrar.

A abordagem do autor tem duas partes. Quando um ponto de rewind é calculado, o sistema mantém um conjunto de invariantes do grafo. Elas garantem que um reprocessamento ingênuo produza um superconjunto dos dados rebobinados do destino do fluxo. Para evitar duplicar dados, uma lógica extra de streaming no replay instrui cada fluxo a pular o intervalo que já consumiu de sua origem.

### Invariantes do grafo
As invariantes são o conjunto de regras que mantém os pontos de rewind consistentes em todo o grafo de fluxo de dados. O artigo diz que o objetivo é que o replay sempre cubra os dados revertidos, e é por isso que o replay pode produzir um superconjunto em vez de uma lacuna. O autor não descreve as invariantes em detalhe, então esta nota não acrescenta mais do que isso.

### Replay com lógica de skip
Pular intervalos já consumidos no replay é o que impede duplicatas. Sem isso, as origens rebobinadas alimentariam o mesmo registro em um fluxo duas vezes. A lógica de skip é o mecanismo que permite ao replay ser generoso com o que cobre, sem que essa generosidade cause contagens duplicadas.

> 🔎 Contexto adicionado: Um superconjunto aqui significa que o replay pode reler um pouco mais do que os dados revertidos, e a lógica de skip impede que o excedente seja gravado duas vezes.

## Rebobinando checkpoints do Structured Streaming
O autor explica que o Structured Streaming do Spark já tem uma estrutura de log. Ele foi criado para recuperação de falhas: ao armazenar offsets, dados de operações com estado e informações semelhantes em um log de metadados com versões incrementais, o Spark consegue manter-se idempotente e produzir microbatches repetíveis quando um microbatch falha antes do commit. O log de metadados é estruturalmente semelhante ao log Delta, e trabalhos recentes adicionaram uma consulta [read_state_metadata](https://docs.databricks.com/aws/en/sql/language-manual/functions/read_state_metadata), análoga ao DESCRIBE HISTORY no Delta Lake.

A equipe estendeu a camada de checkpoint do Structured Streaming com duas capacidades para cargas de rewind.

- O protocolo de streaming pode avançar a partir de qualquer batch anterior que ainda esteja retido. Isso exigiu duas mudanças: metadados de origem e de destino foram adicionados aos logs de offset e de commit, e foi criado um novo tipo de batch.
- No Databricks Lakeflow, um conceito chamado pinning marca uma versão de streaming para ser mantida por até 7 dias, mesmo quando a retenção normal de 100 batches foi excedida. Um batch fixado mantém tudo o que é necessário para rebobinar até ele, incluindo os logs de metadados, o estado da origem, o estado do state store e os metadados de estado.

### Control batches
Um batch normal de streaming é um batch de dados. O novo control batch é diferente: ele registra uma operação que altera as propriedades do stream, como um rewind, um repartition ou uma atualização de protocolo. Control batches também executam o skip descrito na seção anterior, que é como o rewind se propaga em cascata sem duplicar dados.

### Pinning
Pinning é uma decisão de retenção. Ele mantém um batch escolhido rebobinável por um tempo limitado, aqui de até 7 dias, além da janela normal de 100 batches. O artigo não fornece uma estimativa de custo de armazenamento para o pinning, então qualquer planejamento de capacidade precisa vir da documentação beta.

> ❌ **Anti-padrão — Presumir que checkpoints são sempre rebobináveis:** depender de um checkpoint de streaming para voltar a um ponto arbitrário do passado, quando apenas batches retidos podem ser usados. **Por que as pessoas fazem isso:** o checkpoint parece um histórico completo do stream. **Consequência:** quando um batch sai da janela normal de retenção e não está fixado, não há para onde rebobinar. **Correção:** fixe (pin) os batches para os quais você possa precisar voltar e escolha pontos de rewind dentro da janela de retenção.

## Auto Loader e o log de rewind
O artigo usa o [Auto Loader](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/) como seu principal exemplo do problema. Na configuração padrão, o Auto Loader consome notificações transitórias de arquivos do provedor de nuvem e processa os arquivos conforme chegam no bucket de origem. Um rewind não consegue restaurar o estado original da origem, porque as notificações já foram consumidas e não podem ser recuperadas.

Para lidar com isso sem elevar muito o custo de armazenamento, a equipe adicionou incrementalidade à origem do Auto Loader. Um novo componente, o log de rewind, guarda metadados sobre os arquivos de checkpoint arquivados, de modo que o sistema consegue encontrar rapidamente os arquivos de checkpoint que contêm a informação de replay. O mesmo log dá suporte ao carregamento sob demanda do checkpoint do Auto Loader durante a execução normal, o que limita o custo de uso de disco de uma retenção mais longa. Juntos, esses mecanismos fazem com que o rewind do Auto Loader se integre ao pinning sem desacelerar a execução normal.

### Notificações de arquivo e o log de rewind
Notificações de arquivo são transitórias, então são o estado que não pode ser reconstruído diretamente. O log de rewind é o índice que as substitui para o replay. Ele aponta para os arquivos de checkpoint arquivados que contêm o que foi ingerido em cada ponto de rewind, o que torna o replay rápido.

## Rebobinando a definição do pipeline, o próximo passo
O artigo diz que a equipe também pretende oferecer suporte ao rewind da definição do pipeline, e não apenas do seu estado de execução. Isso daria uma correção em um único passo para problemas como uma mudança de código que produziu dados inválidos. O autor divide a definição em vários componentes, que ainda estão sendo investigados quanto à forma de representá-los em um rewind:

- O código que define o pipeline.
- Os resultados da metaprogramação dentro desse código.
- Os parâmetros do pipeline que controlam o código ou a metaprogramação.
- As configurações de SQL que podem alterar o comportamento do motor.
- Controles de tabela e políticas administrativas aplicadas ao pipeline ou a seus datasets fora de banda.

> 🔎 Contexto adicionado: Metaprogramação aqui significa código que gera definições de pipeline quando é executado, de modo que a definição que roda pode diferir dos arquivos-fonte que um revisor lê.

## Consumidores a jusante
Os resultados de um pipeline são, por sua vez, consumidos por outros processos automatizados. Hoje esses consumidores não conseguem distinguir facilmente um rewind de outros tipos de atualização. O autor espera estabelecer um protocolo que permita aos consumidores de toda a plataforma reconhecer que um rewind aconteceu e reagir de acordo.

## Rewind comparado com time travel e RESTORE
O artigo contrasta os dois. O time travel e o RESTORE do Delta funcionam em uma única tabela. O rewind do SDP reverte todas as tabelas e fluxos de um pipeline juntos. O RESTORE reverte o conteúdo de uma tabela, mas os processos que escreveram os dados ainda os tratam como processados, então a recuperação normalmente exige backfills ad hoc. O rewind redefine esses processos também, de modo que o pipeline reprocessa os dados afetados como se fosse a primeira vez.

> 🔎 Contexto adicionado: O texto extraído omite as perguntas que as próximas quatro seções respondem, então cada uma delas é intitulada pelo seu tópico, e não pela sua pergunta.

## Se um backfill ainda é necessário
A resposta é não, na maioria dos casos. Na próxima atualização depois que um rewind é concluído, o pipeline reexecuta os dados rebobinados. Problemas que vêm da lógica de transformação podem ser tratados corrigindo a lógica antes do replay. Se algum dado precisar de uma correção fora de banda, a transformação pode ser ajustada para filtrar os dados ruins e ingerir o restante, enquanto os dados ruins aguardam o seu backfill.

## Pipelines acionados e contínuos
A resposta é sim, o rewind funciona com ambos. Em pipelines acionados, os pontos de rewind são tomados entre as atualizações. Em pipelines contínuos, fluxos dependentes podem rodar em paralelo e fora de sincronia, então o SDP escolhe pontos de rewind que garantem que o replay cubra todos os dados revertidos. No replay, um control batch pula os dados que cada fluxo já consumiu, de modo que nada é duplicado.

## Suporte ao Auto Loader
A resposta é sim, o rewind funciona com o Auto Loader. As notificações de arquivo que detectam novos arquivos desaparecem depois de consumidas e não podem ser restauradas diretamente. Em vez disso, o Auto Loader mantém um log de rewind com metadados sobre o que foi ingerido em cada ponto de rewind, para que consiga encontrar rapidamente o que precisa reexecutar.

## Escolhendo um ponto de rewind
Escolha um ponto de rewind anterior ao início do problema. Você pode explorar o estado histórico de cada dataset do pipeline com a prévia de dados na interface de rewind, ou com o time travel do Delta. Isso conecta a etapa de inspeção anterior à etapa de recuperação: primeiro você olha o passado, depois rebobina até o ponto em que os dados ainda estavam corretos.

## Beta e links
O autor convida os leitores a testar o beta. A [introdução do recurso](https://community.databricks.com/t5/technical-blog/meet-sdp-rewind-an-undo-button-for-your-etl-pipelines/ba-p/166459) é a visão geral, e a [documentação beta](https://docs.databricks.com/aws/en/ldp/rewind) cobre os detalhes.

_A página termina com uma solicitação de assinatura da newsletter do blog, omitida aqui._

## 🧠 Modelos mentais
### Restaure os atores, não apenas os dados
**O modelo:** reverter um dataset não reverte os processos que o escreveram. Uma recuperação só funciona quando os escritores e o progresso deles são redefinidos junto com os dados.
**Como aplicar:** antes de uma recuperação, liste os fluxos e o estado deles que tocaram nos dados ruins, e verifique se o seu rollback também os redefine.

### Reverta até um corte consistente
**O modelo:** o alvo de um rollback precisa ser um ponto em que o estado de todos os fluxos e datasets é capturado junto. Caso contrário, as partes não se alinham quando o pipeline é reexecutado.
**Como aplicar:** prefira snapshots tirados em todo o grafo, ou entre atualizações em execuções acionadas. Verifique se a janela de retenção cobre os pontos de que você possa precisar.

### Pule o que já foi consumido
**O modelo:** reexecutar origens rebobinadas é seguro quando o motor sabe quais intervalos já foram consumidos e os pula. Duplicatas são evitadas pela lógica de replay, e não limpas depois.
**Como aplicar:** ao projetar um caminho de replay, garanta que os offsets consumidos sejam registrados para que o replay possa pulá-los, e teste explicitamente se há duplicatas.

## 🔑 Principais conclusões
- Restaurar uma tabela reverte apenas os seus resultados. Os processos que escreveram os dados ainda os tratam como processados, o que força backfills ad hoc.
- O rewind do SDP reverte todas as tabelas e fluxos de um pipeline juntos, de modo que os dados afetados são reprocessados como se fosse a primeira vez.
- Pontos de rewind são snapshots consistentes de metadados de cada fluxo e dataset. Pipelines acionados os tomam entre atualizações, e pipelines contínuos os escolhem usando invariantes de grafo.
- Control batches pulam, no replay, os dados que cada fluxo já consumiu, o que evita duplicatas.
- O pinning mantém um batch de streaming rebobinável por até 7 dias, além da retenção normal de 100 batches.
- O Auto Loader pode ser rebobinado porque seu log de rewind indexa os arquivos de checkpoint arquivados, já que as notificações de arquivo que ele consumiu não podem ser restauradas.
- O próximo passo é rebobinar a definição do pipeline, que inclui código, resultados de metaprogramação, parâmetros, configurações de SQL e controles fora de banda.

## 🏛️ Para o Kenji
> Esta é a sua interpretação, não a do autor. Na prática de arquitetura, isso fica onde a recuperação de dados encontra o design operacional: qualquer pipeline com estado cujos offsets, watermarks e agregados precisam permanecer consistentes após uma correção. O artigo também aponta uma lacuna de governança, já que os consumidores a jusante ainda não conseguem distinguir um rewind de uma atualização comum. Quais dos seus pipelines você conseguiria reverter como uma unidade única, e que retenção isso exigiria?

## 📚 Plano de leitura
### A partir do artigo
- [Documentação beta do rewind do Spark Declarative Pipelines](https://docs.databricks.com/aws/en/ldp/rewind) — a referência oficial do recurso que você de fato executaria.
- [Introdução do recurso rewind do SDP](https://community.databricks.com/t5/technical-blog/meet-sdp-rewind-an-undo-button-for-your-etl-pipelines/ba-p/166459) — a visão geral que o autor indica para uma primeira olhada rápida.
- [Pipelines declarativos](https://docs.databricks.com/aws/en/ldp/) — o framework ao qual pertencem os fluxos e datasets, necessário antes do restante fazer sentido.
- [Auto Loader](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/) — a origem que o artigo usa para mostrar por que rebobinar um stream é difícil.
- [Protocolo Delta Lake](https://github.com/delta-io/delta/blob/master/PROTOCOL.md) — a especificação do log de transações sobre a qual todo o desenho se apoia.
- [Histórico de tabela](https://docs.databricks.com/aws/en/tables/history) — a visão de histórico e o comportamento de RESTORE e time travel com os quais o artigo compara.
- [read_state_metadata](https://docs.databricks.com/aws/en/sql/language-manual/functions/read_state_metadata) — a consulta que permite inspecionar os metadados do checkpoint de streaming, análoga ao DESCRIBE HISTORY.
### Para aprofundar
- Event sourcing e replay de log — a mesma ideia de reconstruir estado a partir de um log append-only, útil para ver onde a recuperação baseada em replay é comum.
- Snapshots globais consistentes (algoritmo de Chandy-Lamport) — o problema clássico de capturar um corte consistente em muitos processos que se comunicam, que é o que os pontos de rewind exigem.
- Processamento exatamente-uma-vez em sistemas de streaming — as garantias que a lógica de skip e os batches idempotentes devem proteger durante o replay.

## Conceitos
- [batch-stream-processing](/pt-br/concepts/data/batch-stream-processing.md)
- [etl-elt-pipeline](/pt-br/concepts/data/etl-elt-pipeline.md)
- [data-warehouse-lake-lakehouse](/pt-br/concepts/data/data-warehouse-lake-lakehouse.md)
- [idempotency](/pt-br/concepts/backend-systems/idempotency.md)
- [time-travel](/pt-br/concepts/data/time-travel.md)
