---
type: Article Summary
title: Aposente seu loop de consumidor Kafka com Amazon MSK e AWS Lambda
description: Mover um consumidor Kafka construído à mão para o MSK e o Lambda remove a maquinaria de transporte, mas idempotência, ordenação e
  lógica de no-op continuam sob sua responsabilidade.
resource: https://aws.amazon.com/blogs/architecture/retire-your-kafka-consumer-loop-with-amazon-msk-and-aws-lambda
tags:
- backend-systems
- event-driven-architecture
- message-queue
- dead-letter-queue
- idempotency
- serverless
- observability
- batch-stream-processing
- silent-failure
- replication-partitioning
- network-security
- encryption
- least-privilege
- identity-access-management
- infrastructure-as-code
- finops
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-09T06:47:00-03:00'
sources:
- resource: https://aws.amazon.com/blogs/architecture/retire-your-kafka-consumer-loop-with-amazon-msk-and-aws-lambda
  title: Retire your Kafka consumer loop with Amazon MSK and AWS Lambda
  author: AWS Architecture Blog
status: stable
source_url: https://aws.amazon.com/blogs/architecture/retire-your-kafka-consumer-loop-with-amazon-msk-and-aws-lambda
source: AWS Architecture
source_type: blog
published: '2026-12-07'
domain: backend-systems
concepts:
- event-driven-architecture
- message-queue
- dead-letter-queue
- idempotency
- serverless
- observability
- batch-stream-processing
- silent-failure
- replication-partitioning
- network-security
- encryption
- least-privilege
- identity-access-management
- infrastructure-as-code
- finops
selected_by: theme
content: open
complete: 'no'
notion_url: https://app.notion.com/p/431baf74172d8198ae86c336b457f051
lang: pt-br
translation_of: /notes/backend-systems/2026-12-09-retire-your-kafka-consumer-loop-with-amazon-msk-and-aws-lamb.md
---

## 🎯 Tese central
Mover um consumidor Kafka construído à mão para o Amazon MSK e o AWS Lambda transforma polling, claim de trabalho, retentativas, dead-lettering e housekeeping em configuração, enquanto idempotência, ordenação por chave de negócio e a decisão de saber se um evento alterou algo continuam sob sua responsabilidade.

## 🧭 Por que o autor escreveu
Uma equipe que consome o Kafka para alimentar read models geralmente escreve a mesma maquinaria toda vez: um loop de poll, uma tabela de staging, workers de claim, uma coluna de status, um sweeper, um job de limpeza e monitoramento de lag. Nada disso é lógica de negócio, mas tudo precisa ser escrito, implantado, operado e gerar alertas. Se a tese se sustenta, a maior parte desse código pode ser removida, e o esforço restante vai para as preocupações de corretude que nenhum serviço gerenciado resolve.

## Introdução
Os primeiros parágrafos descrevem a maquinaria que um consumidor construído à mão acumula e o motivo do custo: nada disso é lógica de negócio, mas cada peça ainda precisa ser escrita, implantada, operada e monitorada. O autor diz que parte dessa maquinaria desaparece em um consumidor gerenciado e parte não. O artigo cobre quais peças migram para um serviço criado para esse fim, três comportamentos do event source mapping do Lambda que são fáceis de errar (dois dos quais falham sem erro), e uma má configuração de rede que pode travar o consumo silenciosamente. Os comportamentos foram medidos em um cluster real, e um repositório complementar implanta o padrão.

A lista "What you'll learn" promete cinco resultados: como cada peça construída à mão corresponde a um bloco de construção gerenciado; por que os critérios de filtro correspondem ao valor da mensagem e nunca aos headers do Kafka; por que apenas um destino on-failure no Amazon S3 guarda o registro que falhou; como ativar o isolamento de falhas por registro e o que uma retentativa reenvia; e por que o requisito de rede muda conforme o modo de escalonamento. O autor pressupõe familiaridade com consumer groups e offsets do Kafka.

### Consumer lag
Consumer lag é o quanto um consumer group está atrasado em relação às mensagens mais recentes de um tópico. O design construído à mão precisa medir isso por conta própria, porque nada mais o informa. No modelo gerenciado, ele é exposto como métrica (OffsetLag no Amazon CloudWatch), então a equipe mantém os limites dos alarmes, mas não o código de medição. O artigo trata o lag como o sinal que substitui o monitoramento que a equipe costumava construir.

> 🔎 Contexto adicionado: Consumer groups do Kafka são conjuntos de consumidores que compartilham as partições de um tópico, e cada grupo registra até onde leu em cada partição (seu offset). O artigo pressupõe esse conhecimento em vez de explicá-lo.

## O ponto de partida
Antes da migração, o mesmo trabalho roda como código que a equipe possui. O artigo mostra uma versão reforçada desse design: uma tabela de inbox por tópico com claim de linhas, em vez de uma tabela compartilhada que falhou primeiro. Um serviço interno consome dois tópicos, orders e shipments. Um loop de poll com threads workers por partição lê os eventos, e um inbox writer persiste cada um. Um loop de claim seleciona linhas com SELECT ... FOR UPDATE SKIP LOCKED para que as instâncias peguem trabalho disjunto. Jobs agendados de sweeper, limpeza e retentativa resgatam linhas abandonadas, apagam as já processadas e reprocessam falhas. Só os handlers de projeção carregam lógica de negócio.

As tabelas de inbox e de read model compartilham um mesmo armazenamento relacional, então esse armazenamento guarda quatro tipos de estado ao mesmo tempo: fila, claim, retentativa e intake (todo evento recebido, inclusive os que nunca foram processados). Cada parte do serviço é código que a equipe escreve, implanta, monitora e pela qual é acionada.

> 🔎 Contexto adicionado: O diagrama descrito aqui é uma imagem e não está no texto extraído; a descrição acima vem das frases ao redor no artigo.

### Claim de linhas (row claiming)
Claim de linhas permite que várias instâncias de um worker puxem trabalho de uma mesma tabela sem entregar a mesma linha a duas delas. SELECT ... FOR UPDATE SKIP LOCKED bloqueia as linhas que uma instância seleciona e pula as linhas que outra instância já detém, então as instâncias recebem trabalho disjunto. O design construído à mão precisa disso porque não tem atribuição no nível do broker. O modelo gerenciado elimina isso por completo, o que a tabela da próxima seção mostra.

> ❌ **Anti-padrão — tabela de intake compartilhada:** um único armazenamento relacional guarda a fila, o claim, a retentativa e o intake de todos os tópicos. **Por que as pessoas fazem isso:** não declarado no artigo. **Consequência:** o armazenamento precisa atender quatro tipos de estado ao mesmo tempo, e o artigo descreve essa tabela compartilhada como o design que falhou primeiro. **Correção:** dê a cada tópico sua própria tabela de inbox, como faz o design reforçado, ou mova o trabalho de fila, claim e retentativa para o broker e para o event source mapping.

## Visão geral da solução
O padrão é um event source mapping do Lambda por tópico Kafka, uma função por tópico, e um read model no Amazon DynamoDB por tópico. Registros que falharam são capturados por inteiro no Amazon S3, e o lag gera alarmes pelo Amazon CloudWatch. O escopo é a projeção stateless: cada evento é processado isoladamente, e o estado durável fica no datastore. A projeção stateful (agregação, janelamento, joins de streams) pertence ao Amazon Managed Service for Apache Flink e está fora do escopo. Um repositório complementar na AWS Samples implanta o padrão para que os resultados possam ser reproduzidos.

Em seguida, o artigo apresenta uma tabela que mapeia cada preocupação construída à mão para o serviço gerenciado que a substitui e para a parte que continua sendo responsabilidade da equipe:

| Preocupação | Serviço criado para o fim | O que continua sendo seu |
|---|---|---|
| Ingestão durável | Tópico e retenção do Amazon MSK | Política de retenção versus arquivamento |
| Claim de trabalho | Atribuição de partição do event source mapping | Alinhar a chave de negócio com a chave de partição |
| Estado de retentativa e isolamento de falhas | ReportBatchItemFailures mais um destino on-failure no Amazon S3 | Classificar o que é retentável versus poison |
| Filtragem de intake | Critérios de filtro do event source mapping | Colocar o discriminador no payload |
| Housekeeping | DynamoDB Time to Live (TTL) e lifecycle do Amazon S3 | Decisões de retenção, não jobs de cron |
| Controle operacional por tópico | Habilitar, desabilitar, tamanho de lote e pollers do event source mapping | Runbook e política de throttling |
| Orphan sweeper | Nada: o estado que ele varria deixa de existir | Nada |
| Monitoramento de consumer lag | OffsetLag do Amazon CloudWatch | Limites dos alarmes |
| Idempotência, ordenação, detecção de no-op | Nada | Você é dono disso |

O sweeper é o exemplo mais claro. Ele existe porque uma linha pode ser reclamada e depois abandonada quando um worker para inesperadamente. No modelo gerenciado não há estado de claim para ser abandonado. Se uma invocação falha, o offset não é confirmado e os registros são reentregues, então o controle de offsets do Kafka faz esse trabalho. As três últimas linhas da tabela são o ponto do artigo: elas não migram para um serviço gerenciado, e as seções seguintes explicam por quê.

### Projeção stateless
Uma projeção stateless trata cada evento isoladamente e grava o resultado em um datastore, sem memória dos eventos anteriores mantida pelo consumidor. Esse é o escopo que o padrão suporta. O estado durável dela fica no DynamoDB, o que permite que o Lambda e o event source mapping também sejam stateless.

### Projeção stateful
Uma projeção stateful combina eventos ao longo do tempo, por meio de agregação, janelas ou joins entre streams. O artigo a coloca no Amazon Managed Service for Apache Flink e a exclui do padrão. A fronteira importa porque o padrão não mantém estado entre eventos além do datastore.

## Pré-requisitos
Este padrão é implantado contra um cluster Amazon MSK existente e tópicos que você traz. O artigo lista estes como requisitos a cumprir antes da implantação:

> 📋 **Checklist — Pré-requisitos**
> - [ ] Um cluster Amazon MSK com autenticação AWS Identity and Access Management (IAM). Testamos no Amazon MSK Provisioned; o Amazon MSK Serverless também é uma event source suportada. O papel de execução do Lambda é a identidade de cliente Kafka, então não há segredo para armazenar ou rotacionar.
> - [ ] Um tópico Kafka por projeção, criado com duas ou mais partições. Os event pollers são limitados pela quantidade de partições, então um tópico com uma única partição não consegue processar de forma concorrente.
> - [ ] Um security group do cluster que permita a porta 9098 a partir dele mesmo. O event source mapping cria interfaces de rede nas sub-redes e no security group do cluster, e não nas da função.
> - [ ] Um gateway endpoint do Amazon S3 na Virtual Private Cloud (VPC) do cluster para a entrega on-failure. Gateway endpoints não têm cobrança por hora nem por dado.
> - [ ] Retenção do tópico que cubra sua janela de recuperação, pelo motivo explicado na seção de replay.

### Amazon MSK
Amazon MSK é o serviço Apache Kafka gerenciado da AWS. Neste padrão, ele mantém o log durável de eventos, e a retenção do tópico define por quanto tempo a equipe consegue fazer replay. O artigo testou a forma Provisioned e observa que o Serverless também é uma event source suportada. O papel de execução do Lambda atua como identidade de cliente Kafka via IAM, o que elimina a necessidade de armazenar ou rotacionar um segredo do Kafka.

### Event source mapping
Um event source mapping é o recurso do Lambda que faz polling de um stream ou tópico e invoca a função com lotes de registros. Neste design ele substitui o loop de poll, o loop de claim e as threads workers. Suas configurações, como habilitar e desabilitar, tamanho de lote e número de pollers, são os controles operacionais que a equipe mantém.

> 🔎 Contexto adicionado: Os únicos comandos do artigo, as etapas de clone e de arquivo de variáveis, não estão no texto extraído, então os passos de implantação abaixo são descritos e não reproduzidos.

A quantidade de partições também limita a concorrência: os pollers são limitados ao número de partições, então um tópico com uma partição não pode processar em paralelo.

## Implantar o exemplo
Os passos de implantação do artigo clonam o repositório complementar da AWS Samples, copiam o arquivo de variáveis de exemplo da raiz do repositório e preenchem seis valores do cluster: o Amazon Resource Name (ARN) do cluster, os bootstrap brokers IAM, o ID da VPC, os IDs das sub-redes privadas, o ID do security group do cluster e os nomes dos tópicos. Depois, implanta-se. A aplicação leva cerca de 12 minutos. Os event source mappings respondem por quase todo esse tempo, cerca de 11 minutos cada, criados em paralelo. Um mapping que fica em Creating por dez minutos está se comportando normalmente.

O producer de teste roda dentro da VPC, então não são necessários bastion host nem VPN. Cada execução de cenário mostra o que esperar e onde olhar. Depois de uma execução, o artigo manda verificar três lugares: a tabela ledger e as tabelas de read model no DynamoDB; a métrica FilteredOutEventCount no Amazon CloudWatch, com dimensão EventSourceMappingUUID; e o bucket de falhas, cujo nome o terraform output failure_bucket imprime.

### Infraestrutura como código
O exemplo é implantado com Terraform, e os mesmos arquivos definem as tabelas, alarmes, funções, papéis, mappings e buckets. Mantê-los em arquivos versionados permite aplicar e destruir a stack de forma repetível. A seção de limpeza do artigo depende disso, já que o terraform destroy remove toda a stack do padrão.

### Observabilidade
O artigo usa o Amazon CloudWatch para duas verificações: o lag, via OffsetLag, e contadores em nível de evento, como FilteredOutEventCount. Ambos são sinais que a equipe lê depois de uma execução e a base de seus alarmes. A tabela do artigo lista o OffsetLag do CloudWatch como o substituto gerenciado para o monitoramento de lag que a equipe construía à mão.

## Filtrar pelo valor da mensagem, não pelos headers do Kafka
Muitos tópicos carregam uma mistura de tipos de evento, e uma projeção trata apenas um subconjunto. A jogada intuitiva é filtrar os tipos indesejados no mapping, para que a função nunca rode para eles. Isso funciona com uma restrição que o artigo diz ser frequentemente esquecida: critérios de filtro correspondem apenas ao valor da mensagem. Não existe equivalente em headers.

Uma equipe que grava o tipo de evento em um header do Kafka e escreve um filtro que espera que ele corresponda recebe silêncio: nenhum erro, nenhum aviso e nenhum lag. No exemplo, um evento com tipo no header não gerou nenhuma invocação, nem sequer uma linha de log START. O read model não mudou, e FilteredOutEventCount era 1. O offset do registro filtrado foi confirmado, então nenhum backlog se acumula para revelar o problema depois. O único rastro é uma métrica que a equipe talvez ainda não esteja observando.

Se o discriminador estiver em um header, o artigo oferece três opções: fazer o producer também gravá-lo no valor, filtrar dentro do handler ou usar um tópico por tipo. A filtragem também se aplica apenas a valores UTF-8 JSON ou string simples. Corpos Avro e Protobuf precisam do caminho com schema registry.

> ❌ **Anti-padrão — critérios de filtro baseados em header:** uma expressão de filtro que lê um header do Kafka, esperando que ele corresponda ao tipo de evento. **Por que as pessoas fazem isso:** o artigo descreve equipes que gravam o tipo de evento em um header do Kafka. **Consequência:** o filtro não corresponde a nada; a função nunca é invocada, o read model trava silenciosamente, e o único rastro é o FilteredOutEventCount. **Correção:** colocar o discriminador no valor da mensagem, filtrar no handler ou dar a cada tipo o seu próprio tópico.

### Critérios de filtro
Critérios de filtro são regras no event source mapping que decidem quais registros chegam à função. São o substituto gerenciado de um filtro de intake no handler. A restrição do artigo é que eles leem o valor da mensagem, e apenas para payloads UTF-8 JSON ou string simples. A consequência prática é que o producer precisa colocar o discriminador no payload, motivo pelo qual a tabela de responsabilidades o lista em "O que continua sendo seu".

## Ativar o isolamento de falhas por registro
A retentativa de lote inteiro é o padrão. Se a função lança exceção em um registro, o Lambda retenta o lote inteiro até que ele tenha sucesso ou os registros expirem. O isolamento por registro, em que só o registro que falhou é retentado e o restante é confirmado, exige duas coisas: o mapping precisa estar configurado com ReportBatchItemFailures, e a função precisa retornar os offsets que não conseguiu processar.

O artigo diz que o handler do exemplo coleta as falhas em vez de lançar exceção, para que um registro ruim não derrube seu lote. O handler recebe o lote parseado, usa uma tabela de deduplicação por tópico chamada ledger, e chama uma função de projeção que transforma um registro em uma atualização do read model. O código do handler não está no texto extraído, então seus detalhes não são reproduzidos aqui.

A forma da resposta é onde a configuração mais se perde silenciosamente. Para fontes Kafka, o identificador é um objeto, e não a string simples usada pelo Amazon Kinesis, DynamoDB Streams e Amazon SQS. Um identificador que o Lambda não consegue associar ao evento invocado é tratado como falha, e o lote inteiro é retentado, exatamente o comportamento que a configuração existe para evitar. Um event source mapping do Amazon MSK também limita o timeout da função a 14 minutos, em vez dos 15 habituais.

O exemplo reporta toda exceção como falha, então um registro malformado consome todo o seu orçamento de retentativas antes de chegar ao destino no Amazon S3. No handler da própria equipe, o artigo recomenda separar erros permanentes de transitórios. Um erro permanente é estacionado: um registro estacionado não é retentado e não chega ao destino on-failure. Assim, se o payload for necessário depois, o handler precisa gravá-lo em um poison store separado antes de estacionar o registro.

> ❌ **Anti-padrão — identificador em string simples para Kafka:** retornar o identificador no formato de string simples usado pelo Kinesis, DynamoDB Streams ou SQS. **Por que as pessoas fazem isso:** o formato é familiar de outras fontes de eventos. **Consequência:** o Lambda não consegue associar o identificador, trata-o como falha e retenta o lote inteiro, então o isolamento por registro se perde silenciosamente. **Correção:** retornar o formato de objeto que as fontes Kafka exigem.

> ❌ **Anti-padrão — reportar toda exceção como falha:** capturar todas as exceções e adicionar todo registro que falhou à lista de falhas. **Por que as pessoas fazem isso:** o exemplo faz isso, então é o handler mais simples de escrever. **Consequência:** um registro malformado consome todo o seu orçamento de retentativas antes de chegar ao destino on-failure, o que atrasa o tópico sem nenhum ganho. **Correção:** separar erros permanentes (estacioná-los, depois de salvar o payload) de transitórios (reportá-los como falhas e deixá-los ser retentados).

## Entender o que uma retentativa reenvia
A entrega é at-least-once. Uma retentativa é mais restrita do que a documentação pode sugerir: ela retoma a partir do menor offset que falhou e reenvia até o fim daquele lote, não até o fim da partição. O artigo mediu isso com uma execução de 10 registros e um poison record no meio do lote. A tabela de resultados medidos não está no texto extraído, então os números não são reproduzidos.

O que o artigo afirma é que os offsets 14 e 15 aguardaram até o poison record esgotar suas retentativas. O alcance de um poison record é limitado pelo batch_size. O head-of-line blocking é real, mas é limitado pelo orçamento de retentativas, e não é indefinido. Ativar bisect_batch_on_function_error divide o lote que falhou, para que um registro saudável acabe em um lote de um que tem sucesso por conta própria, em vez de ficar agrupado indefinidamente com um registro que sempre falha. O artigo acrescenta que é por isso que a idempotência é estrutural, e não opcional, o que a seção de responsabilidades retoma.

### Entrega at-least-once
Entrega at-least-once significa que cada registro é entregue uma ou mais vezes, então duplicatas são possíveis após uma retentativa. O consumidor precisa, portanto, tolerar ver o mesmo registro duas vezes. O comportamento de retentativa do artigo é um exemplo: registros que já tiveram sucesso em um lote podem voltar quando um registro posterior desse lote falha.

### Poison record
Um poison record é aquele que sempre falha no processamento, não importa quantas vezes seja retentado. Ele bloqueia os registros seguintes no mesmo lote até que seu orçamento de retentativas se esgote. O tamanho do lote limita quantos registros bons ele pode segurar, e dividir o lote permite que os bons sigam em frente.

## Capturar registros que falharam onde você possa agir sobre eles
Quando um registro esgota suas retentativas, o destino escolhido decide se a equipe guarda o registro ou apenas um ponteiro para ele. Um destino Amazon SQS ou Amazon Simple Notification Service (Amazon SNS) recebe metadados do lote que falhou: tópico, partição, offsets e timestamps. Só o Amazon S3 recebe o registro inteiro, com o payload.

O artigo mostra a diferença com um exemplo. Apenas metadados diriam que algo entre os offsets 3 e 6 falhou, e você teria de voltar ao Kafka para descobrir o quê, se ainda estiver dentro da retenção. Com o Amazon S3 você também recebe o registro, e o defeito fica visível no payload: o registro que falhou não tinha um campo id, e por isso o handler lançou exceção. Um runbook que manda reprocessar registros da dead-letter queue não funciona com o Amazon SQS, porque os registros não estão lá. O artigo observa que um tópico Kafka também é um destino válido.

> ❌ **Anti-padrão — presumir que a fila guarda os registros:** rotear falhas para um destino Amazon SQS ou SNS e escrever um runbook que reprocessa os registros que falharam a partir dele. **Por que as pessoas fazem isso:** a dead-letter queue é o padrão familiar, e o runbook presume que ela guarda o payload. **Consequência:** os metadados não podem ser reprocessados, e a causa precisa ser encontrada voltando ao Kafka dentro da retenção. **Correção:** usar um destino on-failure no Amazon S3 para o registro inteiro, ou um tópico Kafka.

### Dead-letter queue
Uma dead-letter queue é uma fila separada onde mensagens não entregáveis ou que falham repetidamente são colocadas para deixar de bloquear o fluxo principal. O artigo contrasta duas formas: um destino SQS ou SNS, que guarda apenas metadados, e um destino Amazon S3, que guarda o registro completo. Só a segunda suporta o runbook de reprocessamento de que a equipe precisa.

## Proteger o bucket de registros que falharam
O destino Amazon S3 armazena registros inteiros, então o bucket é tão sensível quanto o próprio tópico, incluindo quaisquer dados pessoais identificáveis (PII). O exemplo bloqueia o acesso público, criptografa com server-side encryption usando chaves gerenciadas pelo Amazon S3 (SSE-S3), nega requisições que não usam TLS e expira os registros após 30 dias. Para dados de produção, o artigo recomenda server-side encryption com chaves do AWS Key Management Service (AWS KMS) (SSE-KMS) e uma chave gerenciada pelo cliente. As tabelas do DynamoDB já usam uma chave AWS KMS gerenciada pelo cliente. Cada tópico tem seu próprio papel de execução, restrito àquele tópico e ao seu consumer group. A porta 9098 transporta TLS com autenticação IAM.

### Criptografia no lado do servidor
Criptografia no lado do servidor significa que o Amazon S3 criptografa os objetos em repouso, então a equipe não precisa criptografá-los na aplicação. O artigo contrasta o SSE-S3 do exemplo, em que o Amazon S3 gerencia as chaves, com o SSE-KMS usando uma chave gerenciada pelo cliente, em que a equipe controla a chave e sua política. Para registros que contêm PII, a recomendação do artigo é a segunda.

### Menor privilégio por tópico
Cada tópico recebe seu próprio papel de execução, restrito àquele tópico e ao seu consumer group. Nesse design, cada papel alcança apenas o seu tópico e consumer group. O artigo declara o escopo, mas não dá mais justificativas.

## Alinhar a rede ao modo de escalonamento
Esta é a seção que pode custar mais tempo, porque nada gera erro: o mapping pode continuar fazendo polling no cluster enquanto a função nunca é invocada. O requisito muda conforme o modo de escalonamento:
- **Modo on-demand:** o mapping invoca a função por um caminho dentro da VPC. Uma implantação em sub-rede privada precisa de um NAT gateway ou de endpoints AWS PrivateLink para o Lambda e para o AWS Security Token Service (AWS STS).
- **Modo provisioned:** o Lambda cuida dessa conexão por conta própria, e nem o NAT gateway nem os endpoints são necessários.

Os dois atalhos intuitivos falham. A função sempre roda em uma VPC gerenciada pelo Lambda, então tirá-la da sua VPC não muda nada. Um gateway endpoint atende ao egress do próprio handler, não ao caminho de invocação. Um design apenas com gateway, no modo on-demand, consegue fazer polling no cluster, mas não tem caminho para invocar a função. O exemplo usa o modo provisioned por esse motivo. Ele custa uma Event Poller Unit (cerca de USD 0,185 por hora) em troca de não ter um NAT gateway para construir, pagar ou desmontar.

> ❌ **Anti-padrão — rede apenas com gateway no modo on-demand:** projetar as sub-redes privadas apenas com o gateway endpoint do S3 e esperar que o mapping invoque a função. **Por que as pessoas fazem isso:** não declarado no artigo. O design já inclui um gateway endpoint para a entrega on-failure, e o artigo observa que gateway endpoints não têm cobrança. **Consequência:** o mapping faz polling no cluster, a função nunca é invocada, e nenhum erro é gerado. **Correção:** usar o modo provisioned, ou adicionar endpoints NAT ou PrivateLink para o Lambda e o AWS STS no modo on-demand.

> ❌ **Anti-padrão — tirar a função da VPC para corrigir a invocação:** manter a função fora da sua VPC como solução para o caminho de invocação. **Por que as pessoas fazem isso:** não declarado no artigo. **Consequência:** nada muda, porque a função já roda em uma VPC gerenciada pelo Lambda. **Correção:** mudar o modo de escalonamento ou os endpoints, como acima.

### Event Poller Unit
Uma Event Poller Unit é a unidade de capacidade, no modo provisioned, que o event source mapping usa para fazer polling no cluster e invocar a função. O artigo precifica uma unidade em cerca de USD 0,185 por hora, e a seção de Custo a trata como a única cobrança fixa do padrão além dos serviços cobrados por uso.

> 🔎 Contexto adicionado: O papel interno exato da unidade não é descrito no artigo; esta seção se baseia apenas na precificação do artigo e no seu uso no exemplo.

### Modo de escalonamento
O modo de escalonamento do event source mapping decide como o Lambda alcança o cluster e invoca a função. O modo on-demand invoca pela VPC da equipe e, por isso, precisa de caminhos de rede; o modo provisioned cuida da conexão por conta própria. A escolha muda a rede que a equipe precisa construir, por isso o artigo as trata em conjunto.

## O que continua sendo sua responsabilidade
O padrão substitui polling, claim, retentativas, dead-lettering, housekeeping e monitoramento de lag. Ele não substitui o que segue, e nenhuma configuração gerenciada decide isso por você.

### Idempotência
Como uma retentativa reenvia registros que já tiveram sucesso, o handler pode ver o mesmo registro mais de uma vez. O exemplo mantém um ledger de deduplicação e de tentativas por tópico, indexado por tópico, partição e offset. O artigo pede que você defina essa chave com precisão: ela suprime o reenvio do mesmo registro para o mesmo consumer group. A garantia vale dentro de uma encarnação de um tópico, e não como identidade universal. Os offsets são reiniciados quando um tópico é reconstruído, a compactação descarta offsets intermediários, e uma mudança na quantidade de partições move uma entidade para outra partição. Para correção através de uma reconstrução, deduplique por uma chave de negócio no payload, usando o offset como desempate.

> ❌ **Anti-padrão — deduplicar apenas pelo offset:** usar tópico, partição e offset como única identidade de um evento. **Por que as pessoas fazem isso:** não declarado no artigo. **Consequência:** após uma reconstrução do tópico, compactação ou mudança na quantidade de partições, o mesmo evento de negócio pode chegar sob um novo offset e ser processado duas vezes, ou um evento diferente pode reutilizar um offset antigo e ser ignorado. **Correção:** deduplicar por uma chave de negócio no payload, usando o offset como desempate.

### Ordenação por chave de negócio
Um poller por partição preserva a ordem dentro de uma partição. Duas invocações só podem tocar a mesma entidade se os eventos dessa entidade caírem em partições diferentes. Alinhar a chave de partição com a chave de negócio, portanto, decide se escritas concorrentes sobre uma entidade são possíveis. Nenhum serviço faz essa escolha pela equipe.

> ❌ **Anti-padrão — chave de partição sem relação com a chave de negócio:** particionar eventos por uma chave que não corresponde à entidade pela qual o read model é indexado. **Por que as pessoas fazem isso:** não declarado no artigo. **Consequência:** duas invocações podem escrever a mesma entidade concorrentemente, e o mapping gerenciado não consegue impedir isso. **Correção:** alinhar a chave de partição com a chave de negócio, como exige a linha "Claim de trabalho" da tabela.

### Detecção de no-op e proteção contra fora de ordem
A precedência baseada em um timestamp de origem é lógica de aplicação. O exemplo a implementa como uma escrita condicional no DynamoDB que só é aplicada quando o timestamp armazenado é mais antigo que o recebido. Isso substitui o SELECT ... FOR UPDATE sem lock. O código dessa escrita não está no texto extraído.

Um registro rejeitado por essa condição é um no-op e não deve ser reportado como falha de item do lote. Se fosse, o mapping retentaria um registro que está corretamente sendo ignorado.

> ❌ **Anti-padrão — reportar uma escrita rejeitada como falha:** retornar o offset do registro como falha de item do lote quando a escrita condicional o rejeita por estar desatualizado. **Por que as pessoas fazem isso:** uma escrita rejeitada parece um erro dentro do handler. **Consequência:** o mapping retenta um registro que está sendo corretamente ignorado, o que adiciona carga e pode atrasar o lote. **Correção:** tratar a rejeição da condição como um no-op bem-sucedido e não reportá-la.

### Replay dentro da janela de retenção
A retenção do Kafka é a janela de replay, e isso muda o que significa recuperabilidade. Com uma tabela de staging, a recuperabilidade era independente do Kafka, porque os eventos já estavam no banco da equipe. Sem ela, a recuperabilidade é igual à janela de retenção. Um processamento quebrado por 15 dias com retenção de 14 dias é uma lacuna irrecuperável. O artigo lista as respostas em ordem de preferência: manter um arquivo bruto no Amazon S3, espelhar o tópico em um que a equipe controle, ou aceitar a janela como um orçamento de tempo de recuperação aplicado pelo alarme de lag.

Uma posição inicial de AT_TIMESTAMP permite que um novo mapping faça replay a partir de um ponto no tempo dentro da retenção. Isso exige um consumer group que nunca tenha consumido, porque o Lambda ignora a posição inicial quando o grupo já tem offsets confirmados. Um replay blue-green também precisa de seu próprio ledger de deduplicação. Compartilhar o ledger ativo faz com que todo registro já processado pelo caminho ativo pareça uma duplicata, e a reconstrução quase não produz nada.

O artigo aponta um detalhe de alarme que custa tempo. O OffsetLag é indexado por FunctionName. Todas as métricas de event source mapping opt-in, incluindo FilteredOutEventCount e OnFailureDestinationDeliveredEventCount, são indexadas por EventSourceMappingUUID. Um alarme escrito por analogia ao alarme de lag não corresponde a nenhum dado e fica em INSUFFICIENT_DATA permanentemente, o que parece exatamente um sistema que nunca falha.

> ❌ **Anti-padrão — replay compartilhando o ledger de deduplicação ativo:** executar uma reconstrução blue-green contra o ledger que o consumidor ativo usa. **Por que as pessoas fazem isso:** não declarado no artigo. **Consequência:** registros já processados pelo caminho ativo são tratados como duplicatas, e a reconstrução quase não produz nada. **Correção:** dar ao replay seu próprio ledger de deduplicação.

> ❌ **Anti-padrão — alarme indexado pela chave errada:** escrever um alarme para uma métrica de mapping opt-in com a dimensão FunctionName, copiado do alarme de lag. **Por que as pessoas fazem isso:** o alarme de lag é o primeiro a ser escrito, e a dimensão parece a mesma. **Consequência:** o alarme não corresponde a nenhum dado e permanece em INSUFFICIENT_DATA, o que parece um sistema saudável. **Correção:** indexar as métricas de mapping opt-in por EventSourceMappingUUID.

## Custo
Os recursos próprios do padrão custam quase nada quando ociosos. Lambda e DynamoDB são cobrados por uso, o Amazon S3 guarda apenas registros que falharam, e o modo provisioned adiciona uma Event Poller Unit a cerca de USD 0,185 por hora (USD 4,44 por dia). O cluster é a parte cara, e o padrão não o cria: dois brokers kafka.t3.small custam cerca de USD 2 por dia. As taxas são para a região US East (N. Virginia). O artigo pede que o leitor confira as páginas de preços do AWS Lambda e do Amazon MSK antes de confiar nesses valores.

## Limpeza
Destrua a stack do padrão antes do cluster, porque as interfaces de rede dela bloqueiam a exclusão das sub-redes e permanecem por alguns minutos. O terraform destroy remove as tabelas, alarmes, funções e papéis, e agenda a exclusão da chave AWS KMS (7 dias). Ele também apaga o bucket de falhas, e os registros que falharam nele são perdidos permanentemente, então o leitor deve copiar antes o que precisa.

> ❌ **Anti-padrão — destruir o cluster primeiro:** excluir o cluster Amazon MSK antes da stack do padrão. **Por que as pessoas fazem isso:** não declarado no artigo. **Consequência:** as interfaces de rede que o mapping criou permanecem nas sub-redes, bloqueiam a exclusão delas e permanecem por alguns minutos. **Correção:** destruir a stack do padrão primeiro, depois o cluster.

> 📋 **Checklist — antes de executar terraform destroy**
> - [ ] Copie os registros que falharam de que você precisa do bucket de falhas, porque o destroy os apaga permanentemente.
> - [ ] Destrua a stack do padrão antes do cluster.

## Conclusão
A metade de transporte de um consumidor construído à mão, que é o loop de poll, o protocolo de claim, o sweeper e o job de limpeza, vira configuração. A metade de correção, que é idempotência, ordenação por chave de negócio e a decisão de saber se um evento alterou algo, continua com a equipe, exatamente tão difícil quanto era. O artigo também trata de três comportamentos do event source mapping que são fáceis de errar: a filtragem lê o valor e nunca um header; apenas o Amazon S3 preserva o registro que falhou; e o isolamento por registro fica desligado até ser ativado e até que o formato certo do identificador seja retornado. O próximo passo sugerido pelo artigo é implantar o repositório contra um tópico de não produção, executar os cenários do producer de teste e ler a tabela ledger para observar cada comportamento acontecendo.

## 🧠 Modelos mentais
### A divisão entre transporte e correção
**O modelo:** um pipeline de consumo tem duas metades. A metade de transporte (polling, claim, retentativas, dead-lettering, housekeeping e monitoramento de lag) pode migrar para configuração. A metade de correção (idempotência, ordenação e a decisão de saber se um evento alterou algo) não pode.
**Como aplicar:** para cada peça de código do consumidor, pergunte se uma configuração gerenciada faz o trabalho. Se nenhuma faz, ela é sua para possuir, testar e documentar.

### Recuperabilidade é igual à retenção
**O modelo:** quando a tabela de staging não existe mais, a janela de retenção do tópico é a única janela de replay que a equipe tem. Uma interrupção maior que a retenção não pode ser recuperada a partir do Kafka.
**Como aplicar:** defina a retenção em função da maior interrupção da qual você precisa se recuperar, ou arquive os eventos brutos no Amazon S3 ou em um tópico espelhado. Trate o alarme de lag como a aplicação desse orçamento de tempo de recuperação.

### Configurações silenciosas precisam de um sinal próprio
**O modelo:** várias das falhas do artigo não geram erro. Um filtro de header, um identificador em string simples e uma lacuna de rede deixam cada um o mapping rodando sem nada invocado, e a única evidência é uma métrica ou um read model parado.
**Como aplicar:** para cada configuração que pode falhar silenciosamente, decida qual métrica ou alarme a mostrará, e indexe esse alarme pela chave que a métrica realmente usa.

## 🔑 Principais conclusões
- Event source mappings substituem o loop de poll, o protocolo de claim, as retentativas, o dead-lettering e o sweeper, mas idempotência, ordenação e detecção de no-op continuam com a equipe.
- Critérios de filtro leem apenas o valor da mensagem. Um filtro que lê um header do Kafka não corresponde a nada e falha silenciosamente, e o FilteredOutEventCount foi o único rastro no teste do artigo.
- Apenas um destino on-failure no Amazon S3 guarda o registro que falhou inteiro. Um destino SQS ou SNS guarda metadados, então um runbook de reprocessamento precisa de S3 ou de um tópico Kafka.
- O isolamento de falhas por registro exige tanto ReportBatchItemFailures quanto o identificador em formato de objeto que as fontes Kafka exigem. Um formato errado faz o lote inteiro ser retentado.
- No modo on-demand, o mapping precisa de um caminho pela VPC para invocar a função, e um gateway endpoint não o fornece. O modo provisioned evita esse requisito por cerca de USD 0,185 por hora.
- Deduplicar apenas pelo offset quebra com reconstruções de tópico, compactação e mudanças na quantidade de partições. Deduplique por uma chave de negócio do payload, usando o offset como desempate.
- A retenção é a janela de replay. Sem tabela de staging, uma interrupção maior que a retenção é irrecuperável, a menos que os eventos brutos sejam arquivados ou espelhados.

## 🏛️ Para Kenji
Esta é a sua interpretação, não a do autor. No trabalho de um arquiteto, a divisão útil está entre a metade de transporte, que um serviço gerenciado pode assumir, e a metade de correção, que a arquitetura precisa atribuir a uma equipe e a um teste. Ao revisar um design de Kafka para read model, verifique quem é dono da idempotência, do alinhamento da chave de partição com a chave de negócio e da decisão de arquivamento, já que o artigo mostra que nenhum deles se move automaticamente. A pergunta que ele levanta: se a retenção do seu tópico é de 14 dias, qual orçamento de tempo de recuperação você acordou, e quem é dono do arquivo bruto de eventos que a estenderia?

## 📚 Plano de leitura
### Do artigo
- Nenhum link sobreviveu no texto extraído. O artigo menciona "Using Lambda with Amazon MSK" e o repositório AWS Samples, listados abaixo sem URLs.

### Para aprofundar
- Using Lambda with Amazon MSK (documentação da AWS) — os comportamentos do serviço dos quais o padrão depende, que o artigo aponta no final.
- Repositório AWS Samples deste padrão — implanta o padrão para que cada resultado possa ser reproduzido contra um tópico de não produção.
- Páginas de preços do AWS Lambda e do Amazon MSK — as taxas da seção de Custo, que o artigo pede para conferir antes de confiar nelas.
- Amazon Managed Service for Apache Flink — o serviço que o artigo atribui à projeção stateful, que está fora do escopo deste padrão.
- Consumer groups e offsets do Kafka — o pré-requisito que o artigo pressupõe, necessário para acompanhar as seções de replay e deduplicação.

## 🔗 Conceitos
- [Arquitetura orientada a eventos](/pt-br/concepts/architecture/event-driven-architecture.md)
- [Fila de mensagens e mensageria assíncrona](/pt-br/concepts/backend-systems/message-queue.md)
- [Dead-letter queue](/pt-br/concepts/backend-systems/dead-letter-queue.md)
- [Idempotência](/pt-br/concepts/backend-systems/idempotency.md)
- [Serverless](/pt-br/concepts/cloud-infra/serverless.md)
- [Observabilidade (logs, métricas, traces)](/pt-br/concepts/cloud-infra/observability.md)
- [Processamento em lote versus stream](/pt-br/concepts/data/batch-stream-processing.md)
- [Falha silenciosa](/pt-br/concepts/backend-systems/silent-failure.md)
- [Replicação e particionamento (sharding)](/pt-br/concepts/backend-systems/replication-partitioning.md)
- [Controles de segurança de rede (firewalls, segmentação, IDS/IPS)](/pt-br/concepts/security/network-security.md)
- [Criptografia](/pt-br/concepts/security/encryption.md)
- [Menor privilégio e defesa em profundidade](/pt-br/concepts/security/least-privilege.md)
- [Gestão de identidade e acesso (IAM)](/pt-br/concepts/security/identity-access-management.md)
- [Infraestrutura como código](/pt-br/concepts/cloud-infra/infrastructure-as-code.md)
- [FinOps e custo de nuvem](/pt-br/concepts/cloud-infra/finops.md)
