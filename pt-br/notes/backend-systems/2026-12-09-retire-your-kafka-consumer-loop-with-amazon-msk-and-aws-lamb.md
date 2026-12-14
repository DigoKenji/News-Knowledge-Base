---
type: Article Summary
title: Aposente seu loop de consumidor Kafka com Amazon MSK e AWS Lambda
description: Os triggers gerenciados do Kafka eliminam a infraestrutura do consumidor, mas idempotência, ordenação e detecção de no-op continuam sendo sua responsabilidade.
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
complete: 'yes'
notion_url: https://app.notion.com/p/431baf74172d8198ae86c336b457f051
lang: pt-br
translation_of: /notes/backend-systems/2026-12-09-retire-your-kafka-consumer-loop-with-amazon-msk-and-aws-lamb.md
---
## 🎯 Tese central
Mover um consumidor Kafka construído à mão para o Amazon MSK e para o event source mapping do AWS Lambda elimina o polling, a reivindicação de trabalho, as retentativas, o dead-lettering e a manutenção que você opera, mas idempotência, ordenação por chave de negócio e detecção de no-op continuam sendo suas responsabilidades.

## 🧭 Por que o autor escreveu isto
Uma equipe que consome Kafka para alimentar read models normalmente escreve sempre a mesma infraestrutura: um loop de polling, uma tabela de staging, workers de reivindicação, rastreamento de tentativas, um varredor, um job de limpeza e monitoramento de lag. Nada disso é lógica de negócio, mas cada peça precisa ser escrita, implantada, operada e acionada em caso de incidente. Se a tese estiver certa, a maior parte dessa infraestrutura vira configuração, e o esforço restante se concentra nas decisões de correção que nenhuma configuração gerenciada toma.

## Introdução
> 🔎 Contexto adicionado: o artigo abre com estes parágrafos antes do primeiro título, então o título acima foi acrescentado para dar estrutura. As seções seguintes mantêm a ordem própria do artigo.

O artigo começa com a lista de infraestrutura que um consumidor tende a acumular: um loop de polling, uma tabela de staging onde os eventos chegam, threads de trabalho que reivindicam linhas, uma coluna de status que rastreia as tentativas, um varredor para linhas abandonadas e um job de limpeza. O monitoramento de lag está incluído porque nada mais o reporta. O ponto do autor é que nada disso é lógica de negócio, mas cada peça ainda custa esforço de implantação e operação.

Em seguida, o artigo diz que parte disso desaparece com um consumidor gerenciado e parte não. Ele promete três comportamentos do event source mapping que são fáceis de errar, dois dos quais falham sem gerar erro. Também afirma que os comportamentos de filtragem, tratamento de falhas e replay foram medidos em um cluster real, e que um repositório que acompanha o artigo implanta o padrão.

### Amazon Managed Streaming for Apache Kafka (Amazon MSK)
O Amazon MSK é o serviço gerenciado de Apache Kafka da AWS, em que a AWS executa os brokers e você traz seus tópicos, produtores e consumidores. Neste padrão, o próprio tópico é o ponto de pouso durável dos eventos, o que substitui a tabela de staging do design construído à mão. A retenção do tópico define até onde você consegue fazer replay. O artigo pressupõe que você já entende consumer groups e offsets.

### Event source mapping
Um event source mapping é o poller gerenciado pelo Lambda que lê um stream ou uma fila e invoca sua função com lotes de registros. No caso do Kafka, ele executa pollers por partição, até o número de partições. Você configura o tamanho do lote, a posição inicial, o modo de escalonamento, os critérios de filtro e o tratamento de falhas, enquanto a AWS controla o loop de polling. Cada mapping é um recurso próprio com um UUID, e esse UUID é a dimensão de várias de suas métricas, o que importa mais adiante no artigo.

### Consumer lag
> 🔎 Contexto adicionado: consumer lag é a distância entre o offset mais recente de uma partição e o offset que o consumer group confirmou (committed). Um lag crescente significa que o consumidor está ficando para trás em relação aos produtores.

O artigo diz que nada mais reporta o lag de um consumidor construído à mão, então você precisa montar o monitoramento. Com um mapping gerenciado, o lag é exposto como uma métrica do CloudWatch, OffsetLag, e o artigo considera que os limiares dos alarmes continuam sendo responsabilidade sua.

## O ponto de partida
Antes da migração, o mesmo trabalho roda como código que você mesmo mantém. A Figura 1 do artigo mostra uma versão reforçada desse design, com uma tabela de inbox por tópico e reivindicação de linhas, em vez da tabela compartilhada que falhou primeiro. A legenda da figura diz: "Um consumidor Kafka construído à mão, em que um único armazenamento relacional guarda o estado de fila, reivindicação, retentativa e ingestão, e o varredor, o job de retentativa e as threads de trabalho disputam as mesmas linhas."

Um serviço interno consome os tópicos de pedidos e de envios. Um loop de polling com threads de trabalho por partição lê os eventos, um inbox writer persiste cada um deles, e um loop de reivindicação seleciona linhas para que as instâncias puxem trabalho disjunto. Jobs agendados de varredura, limpeza e retentativa resgatam linhas abandonadas, apagam as já processadas e reprocessam as falhas. Somente os handlers de projeção contêm lógica de negócio. Todo o resto é código que você escreve, implanta, monitora e pelo qual é acionado em caso de incidente.

### Estado do consumidor construído à mão
As tabelas de inbox e de read model compartilham um mesmo armazenamento relacional, então esse armazenamento guarda quatro tipos de estado ao mesmo tempo. O primeiro é o estado de fila, os eventos esperando para ser processados. O segundo é o estado de reivindicação, que registra qual instância está trabalhando em qual linha. O terceiro é o estado de retentativa, as tentativas e falhas de cada evento. O quarto é o estado de ingestão, um registro de cada evento recebido, inclusive os que nunca foram processados. Misturar os quatro em um só armazenamento é o que faz o varredor, o job de retentativa e os workers disputarem as mesmas linhas.

### Row claiming com SELECT ... FOR UPDATE SKIP LOCKED
Esta é uma técnica de banco relacional para filas de trabalho (row claiming, ou reivindicação de linhas). Cada instância executa um select com `FOR UPDATE` para travar linhas, e `SKIP LOCKED` faz com que ela pule as linhas que outra instância já travou. O resultado é que várias instâncias puxam trabalho disjunto sem esperar umas pelas outras. O custo é que as linhas reivindicadas precisam de status e de um dono, e esse estado precisa ser limpo quando um worker desaparece. A versão reforçada do artigo mantém essa técnica, mas move cada tópico para sua própria tabela de inbox.

### Varredor de órfãos
Um varredor (sweeper) é um job agendado que encontra linhas reivindicadas por um worker que parou inesperadamente e as libera. Ele só existe porque existe o estado de reivindicação. Se um worker morrer segurando uma reivindicação, a linha fica presa até que o varredor a redefina. O artigo volta a este componente mais adiante, porque é o exemplo mais claro de infraestrutura que desaparece em um consumidor gerenciado.

> ❌ **Anti-padrão — armazenamento compartilhado para fila, reivindicação, retentativa e ingestão:** um único armazenamento relacional guarda os quatro tipos de estado, e o varredor, o job de retentativa e as threads de trabalho disputam as mesmas linhas. **Por que as pessoas fazem isso:** o artigo não diz; um armazenamento único é o ponto de partida mais simples. **Consequência:** o design construído à mão "falhou primeiro" nessa forma compartilhada, e a versão reforçada do artigo migra para uma tabela de inbox por tópico. **Correção:** dê a cada tópico sua própria tabela de inbox com reivindicação de linhas, e mantenha separados os estados de fila, reivindicação, retentativa e ingestão.

## Visão geral da solução
O padrão é um event source mapping do Lambda por tópico Kafka, uma função por tópico e um read model no Amazon DynamoDB por tópico. Os registros que falham são capturados inteiros no Amazon S3, e alarmes do Amazon CloudWatch monitoram o lag do consumidor. O escopo é a projeção stateless, em que cada evento é processado isoladamente e o estado durável fica no armazenamento de dados. A projeção stateful, que envolve agregação, windowing e joins de streams, pertence ao Amazon Managed Service for Apache Flink e está fora do escopo.

A Figura 2 do artigo mostra o padrão aplicado a dois tópicos, orders e shipments. A legenda diz: "Arquitetura de referência com um event source mapping, uma função e um read model por tópico, em que os registros que falham são gravados inteiros no Amazon S3 e alarmes do Amazon CloudWatch monitoram o lag do consumidor."

### Mapeamento de preocupação para serviço
A tabela do artigo associa cada preocupação (concern) construída à mão ao serviço gerenciado que a substitui, e à parte que continua sendo sua.

| Preocupação | Serviço dedicado | O que continua com você |
|---|---|---|
| Pouso durável | Tópico e retenção do Amazon MSK | Política de retenção versus arquivamento |
| Reivindicação de trabalho | Atribuição de partição do event source mapping | Alinhar a chave de negócio com a chave de partição |
| Estado de retentativa e isolamento de falhas | ReportBatchItemFailures mais um destino de falha no Amazon S3 | Classificar o que é reprocessável versus envenenado |
| Filtragem na ingestão | Critérios de filtro do event source mapping | Colocar o discriminador no payload |
| Manutenção | DynamoDB Time to Live (TTL) e ciclo de vida do Amazon S3 | Decisões de retenção, não jobs cron |
| Controle operacional por tópico | Habilitar, desabilitar, tamanho do lote e pollers do event source mapping | Runbook e política de throttling |
| Varredor de órfãos | Nada: o estado que ele varria deixa de existir | Nada |
| Monitoramento de lag do consumidor | Amazon CloudWatch OffsetLag | Limiares dos alarmes |
| Idempotência, ordenação, detecção de no-op | Nada | Você é dono disso |

As três últimas linhas da tabela são o ponto central do artigo: elas não se movem. A linha do varredor é a ilustração mais clara. Uma linha pode ser reivindicada e depois abandonada quando um worker para, mas no modelo gerenciado não existe estado de reivindicação para ser abandonado. Se uma invocação falhar, o offset não é confirmado e os registros são reentregues, então o rastreamento de offsets do Kafka faz esse trabalho.

### Projeção stateless versus processamento stateful
O artigo limita o padrão à projeção stateless porque cada evento é tratado isoladamente. Agregação, windowing e joins entre streams precisam de estado mantido pela camada de processamento, e não apenas pelo armazenamento de dados. Para essas cargas, o artigo aponta para o Amazon Managed Service for Apache Flink, que trata como uma ferramenta diferente.

## Pré-requisitos
Este padrão é implantado sobre um cluster Amazon MSK existente e tópicos que você traz. Os pré-requisitos são:

- Um cluster Amazon MSK com autenticação AWS Identity and Access Management (IAM). O artigo testou no Amazon MSK Provisioned e diz que o Amazon MSK Serverless também é um event source suportado. O papel de execução do Lambda atua como identidade de cliente Kafka, então não há segredo para armazenar ou rotacionar.
- Um tópico Kafka por projeção, cada um com duas ou mais partições. Os event pollers são limitados pelo número de partições, então um tópico com uma única partição não pode processar em paralelo.
- Um security group do cluster que permita a porta 9098 a partir de si mesmo. O event source mapping cria interfaces de rede nas sub-redes e no security group do cluster, não nos da função.
- Um gateway endpoint do Amazon S3 na Virtual Private Cloud (VPC) do cluster para a entrega de falhas. Gateway endpoints não têm cobrança por hora nem por dados.
- Retenção do tópico que cubra sua janela de recuperação, pelo motivo dado na seção de replay.

> ❌ **Anti-padrão — tópico com partição única:** um tópico com uma só partição para uma projeção. **Por que as pessoas fazem isso:** o artigo não diz. **Consequência:** os pollers são limitados pelo número de partições, então o tópico não processa em paralelo. **Correção:** crie cada tópico de projeção com duas ou mais partições.

### Implantar o exemplo
Clone o repositório que acompanha o artigo a partir de AWS Samples e, a partir da raiz dele, copie o arquivo de variáveis de exemplo:

```bash
cp terraform/prereq.auto.tfvars.example terraform/prereq.auto.tfvars
```

**O que isso faz:**
- Copia o arquivo de variáveis de exemplo, para que os valores reais fiquem em um arquivo separado.
- Roda a partir da raiz do repositório, porque o caminho é relativo a ela.
- O arquivo contém os seis valores específicos do cluster que o próximo passo pede para preencher.

Preencha seis valores do seu cluster: o Amazon Resource Name (ARN) do cluster, os brokers de bootstrap IAM, o ID da VPC, os IDs das sub-redes privadas, o ID do security group do cluster e os nomes dos seus tópicos. Depois implante:

```bash
cd terraform
terraform init
terraform apply
```

**O que isso faz:**
- Entra no diretório do Terraform, onde fica a definição de infraestrutura do exemplo.
- Inicializa o diretório de trabalho do Terraform, baixando providers e módulos.
- Aplica a configuração, criando as tabelas, funções, mappings, alarmes e papéis.

> 🔎 Contexto adicionado: Terraform é uma ferramenta de infraestrutura como código que declara recursos de nuvem em arquivos e os aplica. O exemplo a usa para que cada recurso seja reproduzível.

O apply leva cerca de 12 minutos. Os event source mappings respondem por quase todo esse tempo, cerca de 11 minutos cada, e são criados em paralelo. Um mapping que fica em Creating por dez minutos está se comportando normalmente.

O producer de teste roda dentro da VPC, então você não precisa de bastion host nem de VPN. Cada execução de cenário mostra o que esperar e onde olhar:

```bash
./scripts/run_demo.sh matching # one event, one read-model item
./scripts/run_demo.sh header_only # filtered out; the function is never invoked
./scripts/run_demo.sh isolation # 5 processable records and 1 poison record, mid-batch
```

**O que isso faz:**
- Roda o cenário `matching`, que envia um evento que deve produzir um item no read model.
- Roda o cenário `header_only`, em que o evento é filtrado e a função nunca é invocada.
- Roda o cenário `isolation`, que envia cinco registros processáveis e um registro envenenado no meio de um lote.

Depois de uma execução, confira três lugares: as tabelas de ledger e de read model no DynamoDB, a métrica FilteredOutEventCount no Amazon CloudWatch (com dimensão EventSourceMappingUUID), e o bucket de falhas, cujo nome a saída do Terraform `failure_bucket` mostra.

## Filtre pelo valor da mensagem, não pelos headers do Kafka
Muitos tópicos carregam uma mistura de tipos de evento, e uma projeção trata apenas um subconjunto deles. A saída intuitiva é filtrar os tipos indesejados no mapping, para que a função nunca rode para eles. Isso funciona, com uma restrição que costuma passar despercebida: os critérios de filtro casam apenas com o valor da mensagem.

```json
{ "value": { "eventType": ["OrderPlaced"] } }
```

**O que isso faz:**
- O padrão é comparado com o `value` do registro, então o discriminador precisa estar no corpo da mensagem.
- A chave `eventType` é o campo que o filtro testa, aqui comparado com o único valor permitido, `OrderPlaced`.
- Nenhum item do padrão se refere a headers do Kafka, porque não existe equivalente de header.
- O ponto do artigo é que a mesma intenção escrita contra um header não casa com nada.

Não existe equivalente de header. Uma equipe que grava o tipo de evento em um header do Kafka e escreve um filtro esperando que ele case recebe silêncio: nenhum erro, nenhum aviso, nenhum lag. No exemplo, um evento com tipo no header não produziu invocação, nem sequer uma linha de log START, a read model não mudou, e FilteredOutEventCount foi 1. O offset do registro filtrado foi confirmado, então nenhum backlog se acumula para revelar o problema depois. O único rastro é uma métrica que talvez você ainda não esteja observando.

Se o seu discriminador estiver em um header, o artigo oferece três opções: fazer o produtor gravar também no valor, filtrar dentro do handler, ou usar um tópico por tipo. A filtragem também se aplica apenas a JSON UTF-8 ou valores de string simples. Corpos em Avro e Protobuf precisam do caminho com schema registry.

> ❌ **Anti-padrão — critérios de filtro baseados em header:** um filtro que espera que um campo de header do Kafka case. **Por que as pessoas fazem isso:** o tipo de evento já está no header, e o filtro parece o lugar natural para usá-lo. **Consequência:** nenhum erro, nenhum aviso e nenhum lag; o evento é filtrado silenciosamente, e o único rastro é FilteredOutEventCount. **Correção:** grave o discriminador no valor da mensagem, filtre no handler, ou use um tópico por tipo de evento.

## Ative o isolamento de falhas por registro
A retentativa do lote inteiro é o padrão. Se sua função lançar exceção em um registro, o Lambda repete o lote inteiro até que ele tenha sucesso ou os registros expirem. O isolamento por registro, em que apenas o registro que falhou é repetido e o restante é confirmado, exige duas coisas: o mapping precisa estar configurado com ReportBatchItemFailures, e a função precisa devolver os offsets que não conseguiu processar.

### Coletar falhas em vez de lançar exceção
O handler do exemplo em `src/projection/handler.py` coleta as falhas em vez de lançar exceção, para que um registro ruim não derrube o lote. No código abaixo, `records` é o lote já parseado, `ledger` é a tabela de deduplicação por tópico, e `project` transforma um registro em uma atualização do read model.

```python
def process_records(records, ledger, read_model):
    failures = []
    for record in records:
        try:
            attempts, already_processed = ledger.begin_attempt(record.dedup_key)
            if already_processed:
                continue # at-least-once delivery made this a duplicate, not an error
            decision = project(record, record.payload())
            read_model.upsert(**decision)
            ledger.mark_processed(record.dedup_key)
        except Exception:
            failures.append({"itemIdentifier": record.failure_identifier})
    return {"batchItemFailures": failures}
```

**O que isso faz:**
- Mantém uma lista dos identificadores que falharam e a devolve, para que o lote possa confirmar todo o resto.
- Consulta o ledger antes de projetar, e trata um registro já processado como duplicata, não como erro.
- Marca o registro como processado somente depois que o upsert no read model tem sucesso, então uma queda entre as duas etapas o deixa reprocessável.
- Captura exceções por registro, então uma falha não interrompe o loop nem derruba o lote.

### O identificador é um objeto para Kafka
A forma da resposta é onde essa configuração mais facilmente se perde. Para fontes Kafka, o identificador é um objeto, não a string simples usada por Amazon Kinesis, Amazon DynamoDB Streams e Amazon SQS.

```python
@property
def failure_identifier(self) -> dict:
    # Kinesis/DynamoDB/SQS use a plain string here. Kafka wants an object.
    return {"partition": f"{self.topic}-{self.partition}", "offset": self.offset}
```

**O que isso faz:**
- Devolve um dicionário com a partição e o offset, o formato que fontes Kafka exigem.
- Monta a string da partição a partir do tópico e do número da partição, para que o identificador corresponda ao evento invocado.
- O comentário registra a diferença em relação às outras fontes, que é o detalhe que as pessoas copiam errado.

Um identificador que o Lambda não consegue casar com o evento invocado é tratado como falha, e o lote inteiro é repetido, exatamente o comportamento que a configuração existe para evitar. Além disso, um event source mapping do Amazon MSK limita o timeout da função a 14 minutos, em vez dos 15 minutos usuais.

> ❌ **Anti-padrão — copiar o formato de identificador do Kinesis ou do SQS:** devolver uma string simples como `itemIdentifier` em um mapping Kafka. **Por que as pessoas fazem isso:** o formato de string é o comum entre outras fontes de eventos. **Consequência:** o identificador não casa, e o lote inteiro é repetido. **Correção:** devolva o objeto com partição e offset para Kafka.

### Separe erros permanentes e transitórios
O exemplo reporta toda exceção como falha, então um registro malformado consome todo o orçamento de retentativas antes de chegar ao destino no Amazon S3. No seu próprio handler, o artigo sugere separar erros permanentes de erros transitórios.

```python
except (ValueError, KeyError):
    # Malformed payload: no retry can fix it. Record it and let the batch commit.
    ledger.park(record.dedup_key, "malformed payload")
except Exception:
    # Transient (throttling, timeout): report it so the mapping retries this record.
    failures.append({"itemIdentifier": record.failure_identifier})
```

**O que isso faz:**
- Captura separadamente os erros de payload malformado, já que nenhuma retentativa muda o resultado deles.
- Estaciona os registros malformados no ledger, para que o lote seja confirmado e o registro não seja repetido.
- Reporta todas as outras exceções como falhas, para que problemas transitórios como throttling ou timeouts sejam repetidos.
- Os dois ramos codificam a classificação que o artigo lista como sua: reprocessável versus envenenado.

Um registro estacionado não é repetido e não chega ao destino de falha. Se você precisar do payload depois, grave-o em um armazenamento de envenenados próprio antes de estacionar o registro.

> ❌ **Anti-padrão — relatório de falhas indiscriminado:** reportar toda exceção como falha de item do lote, inclusive payloads malformados. **Por que as pessoas fazem isso:** é o handler mais simples, e o exemplo o usa. **Consequência:** um registro malformado consome todo o seu orçamento de retentativas antes de chegar ao destino de falha, e bloqueia o lote enquanto isso. **Correção:** capture erros permanentes separadamente, estacione-os e reporte como falha apenas os erros transitórios.

## Entenda o que a retentativa reentrega
A entrega é at-least-once, e a retentativa é mais restrita do que a documentação leva a supor. O artigo diz que uma retentativa retoma a partir do menor offset com falha reportado e reentrega até o fim desse lote, não até o fim da partição. O artigo mediu isso com uma execução de 10 registros e um registro envenenado no meio do lote.

```text
offsets 9, 10, 11 attempts=1 before the failure
offset 12 attempts=4 the poison record
offset 13 attempts=4 after the failure, same batch -> redelivered
offsets 14, 15 attempts=1 after the failure, later batch -> NOT redelivered
```

**O que isso faz:**
- Mostra os offsets 9 a 11 sendo bem-sucedidos na primeira tentativa, antes da falha.
- Mostra o offset 12 como o registro envenenado, que usou quatro tentativas antes de o lote seguir adiante.
- Mostra o offset 13 reentregue dentro do mesmo lote, porque estava depois da falha naquele lote.
- Mostra os offsets 14 e 15 processados uma vez, em um lote posterior, então não foram reentregues.

### Registros envenenados e bloqueio de cabeça de fila
O alcance de um registro envenenado é limitado por `batch_size`. O bloqueio de cabeça de fila (head-of-line blocking) é real, pois os offsets 14 e 15 esperaram até o registro envenenado esgotar as retentativas. O artigo diz que essa espera é limitada pelo orçamento de retentativas e não é indefinida. Ativar `bisect_batch_on_function_error` divide o lote que falhou, então um registro saudável acaba em um lote de um, que tem sucesso por mérito próprio, em vez de ficar agrupado para sempre com um registro que sempre falha. O artigo acrescenta que é por isso que a idempotência é estrutural, e não apenas recomendável.

## Capture os registros com falha onde você possa agir sobre eles
Quando um registro esgota as retentativas, o destino que você escolhe decide se você guarda o registro ou apenas um ponteiro para ele. Um destino Amazon SQS ou Amazon Simple Notification Service (Amazon SNS) recebe metadados do lote com falha: tópico, partição, offsets e timestamps. Somente o Amazon S3 recebe o registro inteiro, com o payload.

### Destinos somente com metadados
Somente metadados ficam assim:

```json
{ "batchSize": 4, "recordsInfo": { "orders-1": {
  "topic": "orders", "partition": 1,
  "firstRecordOffset": 3, "lastRecordOffset": 6 } } }
```

**O que isso faz:**
- Informa o tamanho do lote, que aqui era de quatro registros.
- Agrupa a falha por uma chave que nomeia o tópico e a partição, `orders-1`.
- Dá apenas os offsets inicial e final do intervalo com falha, offsets 3 a 6.
- Não traz payload, então não mostra o que estava errado em nenhum registro desse intervalo.

### Registros completos no Amazon S3
Com o Amazon S3 você também recebe o registro, e o defeito fica visível no payload: o registro com falha não tinha campo id, que é a razão de o handler ter lançado exceção. Só com os metadados você saberia apenas que algo entre os offsets 3 e 6 falhou. Você então teria que voltar ao Kafka para descobrir o quê, se o registro ainda estiver dentro da retenção. Um runbook que diz "reprocesse os registros da dead-letter queue" portanto não funciona com o Amazon SQS, porque os registros não estão lá. Um tópico Kafka também é um destino válido.

> ❌ **Anti-padrão — runbook de redrive de dead-letter do SQS:** um passo de runbook que reprocessa registros de um destino de falha SQS. **Por que as pessoas fazem isso:** filas dead-letter do SQS são o padrão familiar, e o runbook presume que elas guardam os registros. **Consequência:** os registros não estão lá, apenas metadados sobre eles, então o redrive não funciona. **Correção:** use um destino de falha no Amazon S3, que guarda o registro inteiro, ou use um tópico Kafka como destino.

## Proteja o bucket de registros com falha
O destino no Amazon S3 guarda registros inteiros, então o bucket é tão sensível quanto o próprio tópico, incluindo qualquer informação de identificação pessoal (PII) nos payloads. O exemplo bloqueia o acesso público, criptografa com server-side encryption usando chaves gerenciadas pelo Amazon S3 (SSE-S3), nega requisições que não usam TLS, e expira os registros após 30 dias. Para dados de produção, o artigo recomenda server-side encryption com chaves do AWS Key Management Service (AWS KMS) (SSE-KMS) e uma chave gerenciada pelo cliente. As tabelas do Amazon DynamoDB já usam uma chave AWS KMS gerenciada pelo cliente.

### Escolhas de criptografia do lado do servidor
> 🔎 Contexto adicionado: criptografia do lado do servidor significa que o serviço de armazenamento criptografa os dados em repouso por você. O SSE-S3 usa chaves que o Amazon S3 gerencia, enquanto o SSE-KMS usa chaves mantidas no AWS KMS que você controla por meio de políticas de chave.

O exemplo usa SSE-S3, e o artigo diz que dados de produção devem usar SSE-KMS com uma chave gerenciada pelo cliente. A escolha importa porque o bucket de registros com falha guarda payloads completos, não resumos.

### Papéis de execução por tópico
Cada tópico tem seu próprio papel de execução, restrito a esse tópico e ao seu consumer group. A porta 9098 usa TLS com autenticação IAM, então não há segredo para gerenciar. Juntas, essas medidas impedem que o consumidor de um tópico leia ou grave nos recursos de outro tópico.

> ❌ **Anti-padrão — tratar o bucket de falhas como área de trabalho descartável:** armazenar registros com falha com controles mais fracos do que o tópico de origem. **Por que as pessoas fazem isso:** o bucket parece temporário, e o artigo não diz que não é. **Consequência:** payloads com PII ficam expostos em um lugar com proteção mais fraca do que o tópico. **Correção:** aplique controles no mínimo iguais aos do tópico, use SSE-KMS com chave gerenciada pelo cliente, e mantenha a expiração curta.

## Alinhe a rede ao modo de escalonamento
Esta é a parte que mais pode custar tempo, porque nada gera erro. O mapping pode continuar consultando o cluster enquanto sua função nunca é invocada. O requisito de rede depende do modo de escalonamento:

- Modo on-demand: o mapping invoca sua função por um caminho através da sua VPC. Uma implantação em sub-rede privada precisa de um NAT gateway ou de endpoints AWS PrivateLink para Lambda e AWS Security Token Service (AWS STS).
- Modo provisioned: o próprio Lambda cuida dessa conexão, e não são necessários nem NAT gateway nem endpoints PrivateLink.

Os dois atalhos intuitivos falham. A função sempre roda em uma VPC gerenciada pelo Lambda, então tirá-la da sua VPC não muda nada. Um gateway endpoint atende o egress do próprio handler, não o caminho de invocação. Um design apenas com gateway no modo on-demand pode consultar o cluster, mas não tem caminho para invocar sua função. O exemplo usa o modo provisioned por esse motivo, ao custo de uma Event Poller Unit (cerca de USD 0,185 por hora) em troca de não ter NAT gateway para construir, pagar ou desmontar.

> ❌ **Anti-padrão — rede apenas com gateway no modo on-demand:** um design privado com apenas um gateway endpoint do S3, esperando que a função seja invocada. **Por que as pessoas fazem isso:** o gateway endpoint é gratuito, e é o endpoint que a implantação já precisa para a entrega de falhas. **Consequência:** o mapping consulta o cluster, mas não tem caminho para invocar a função, e nada gera erro. **Correção:** use o modo provisioned, ou adicione NAT gateway ou endpoints PrivateLink para Lambda e AWS STS no modo on-demand.

## O que continua sendo sua responsabilidade
O padrão substitui o polling, a reivindicação, as retentativas, o dead-lettering, a manutenção e o monitoramento de lag. Ele não substitui o que segue, e nenhuma configuração gerenciada decide isso por você.

### Idempotência
Como a retentativa reentrega registros que já tiveram sucesso, seu handler pode ver o mesmo registro mais de uma vez. O exemplo mantém um ledger de deduplicação e de tentativas por tópico, indexado por tópico, partição e offset. Essa chave precisa ter escopo preciso: ela suprime a reentrega do mesmo registro pelo mesmo consumer group. A garantia vale dentro de uma encarnação de um tópico, não como identidade universal. Os offsets são reiniciados quando um tópico é reconstruído, a compactação descarta offsets intermediários, e uma mudança no número de partições move uma entidade para outra partição. Para ter correção através de uma reconstrução, deduplique por uma chave de negócio no payload, usando o offset apenas como desempate.

> ❌ **Anti-padrão — deduplicação indexada somente por tópico, partição e offset:** usar as coordenadas do Kafka como única identidade de um evento. **Por que as pessoas fazem isso:** as coordenadas estão disponíveis em todo registro sem trabalho extra. **Consequência:** após uma reconstrução do tópico, compactação ou mudança no número de partições, o mesmo evento lógico pode ser processado de novo, ou um evento diferente pode parecer duplicata. **Correção:** deduplique por uma chave de negócio do payload, usando o offset apenas como desempate.

### Ordenação por chave de negócio
Um poller por partição preserva a ordem dentro de uma partição. Duas invocações só podem tocar a mesma entidade se os eventos dela caírem em partições diferentes. Alinhar a chave de partição com a chave de negócio, portanto, decide se escritas concorrentes numa mesma entidade são possíveis. Nenhum serviço faz essa escolha por você.

### Detecção de no-op e proteção contra fora de ordem
O controle de precedência com base em um timestamp de origem é lógica de aplicação. O exemplo o implementa como uma escrita condicional no DynamoDB que só é aplicada quando o timestamp armazenado é mais antigo que o recebido. Isso substitui `SELECT ... FOR UPDATE` sem precisar de lock.

```python
self._table.update_item(
    Key={"pk": business_key},
    UpdateExpression="SET #source_ts = :ts, #attrs = :attrs",
    ConditionExpression="attribute_not_exists(#source_ts) OR #source_ts < :ts",
    ExpressionAttributeNames={"#source_ts": "source_ts", "#attrs": "attrs"},
    ExpressionAttributeValues={":ts": source_timestamp, ":attrs": attributes},
)
```

**O que isso faz:**
- Indexa o update pela chave de negócio, então a escrita tem como alvo uma única entidade.
- Define o timestamp de origem e os atributos juntos, então o timestamp armazenado sempre corresponde aos atributos armazenados.
- A condição permite a escrita quando ainda não existe timestamp, ou quando o timestamp armazenado é mais antigo que o recebido.
- Um evento antigo ou repetido falha na condição em vez de sobrescrever dados mais novos, que é a proteção contra fora de ordem.

Um registro rejeitado por essa condição é um no-op e não deve ser reportado como falha de item do lote. Caso contrário, o mapping repete um registro que está sendo corretamente ignorado.

> ❌ **Anti-padrão — reportar um no-op rejeitado como falha:** devolver uma rejeição de condição em `batchItemFailures`. **Por que as pessoas fazem isso:** uma escrita falha parece um erro. **Consequência:** o mapping repete um registro que foi corretamente ignorado, e as retentativas e qualquer bloqueio de cabeça de fila decorrente. **Correção:** trate a condição rejeitada como um no-op bem-sucedido e confirme o offset.

## Replay dentro da janela de retenção
A retenção do Kafka é sua janela de replay, e isso muda a forma de pensar a recuperabilidade. Com uma tabela de staging, a recuperabilidade era independente do Kafka, porque os eventos estavam no seu próprio banco. Sem ela, a recuperabilidade é igual à janela de retenção. Um processamento que continua quebrado por 15 dias com retenção de 14 dias é uma lacuna irrecuperável. O artigo lista as respostas em ordem de preferência: manter um arquivo bruto no Amazon S3, espelhar o tópico em um que você controle, ou aceitar a janela como um orçamento de tempo de recuperação imposto pelo alarme de lag.

> ❌ **Anti-padrão — tratar a retenção como algo secundário:** presumir que o tópico sempre pode ser reprocessado. **Por que as pessoas fazem isso:** a tabela de staging costumava guardar os eventos, então a questão não surgia. **Consequência:** uma interrupção mais longa que a retenção é permanentemente irrecuperável. **Correção:** arquive os eventos brutos, espelhe o tópico, ou defina um orçamento de tempo de recuperação que o alarme de lag faça cumprir.

### Reprocessar a partir de um timestamp
Uma posição inicial `AT_TIMESTAMP` permite que um novo mapping reprocesse a partir de um ponto no tempo dentro da retenção. Isso exige um consumer group que nunca consumiu, porque o Lambda ignora a posição inicial quando o grupo já tem offsets confirmados. Um replay blue-green também precisa de seu próprio ledger de deduplicação.

> ❌ **Anti-padrão — compartilhar o ledger de deduplicação ativo em um replay blue-green:** apontar a reconstrução para o ledger ativo. **Por que as pessoas fazem isso:** o ledger já existe e tem o estado correto por tópico. **Consequência:** todo registro que o caminho ativo já processou parece duplicata, então a reconstrução produz quase nada. **Correção:** dê ao replay seu próprio ledger.

### Dimensões dos alarmes
Um detalhe dos alarmes vai custar uma tarde se você não souber: OffsetLag tem dimensão FunctionName. Todas as métricas opcionais de event source mapping, incluindo FilteredOutEventCount e OnFailureDestinationDeliveredEventCount, têm dimensão EventSourceMappingUUID. Um alarme escrito por analogia ao alarme de lag não casa com nada e fica em INSUFFICIENT_DATA para sempre. Isso se parece exatamente com um sistema que nunca falha.

> ❌ **Anti-padrão — copiar a dimensão do alarme de lag:** usar FunctionName como dimensão de FilteredOutEventCount ou OnFailureDestinationDeliveredEventCount. **Por que as pessoas fazem isso:** o alarme de lag é o que já foi escrito, e ele usa FunctionName. **Consequência:** o alarme não casa com nenhum dado e fica em INSUFFICIENT_DATA, o que parece saúde. **Correção:** use EventSourceMappingUUID como dimensão das métricas no nível do mapping.

## Custo
Os recursos do próprio padrão custam quase nada quando ociosos. Lambda e DynamoDB são cobrados por uso, e o Amazon S3 guarda apenas os registros com falha. O modo provisioned adiciona uma Event Poller Unit a cerca de USD 0,185 por hora, o que dá USD 4,44 por dia. O cluster é a parte cara, e este padrão não o cria. O artigo estima que dois brokers kafka.t3.small custam cerca de USD 2 por dia. Os valores são para a região US East (N. Virginia), e o artigo manda conferir as páginas de preços do AWS Lambda e do Amazon MSK antes de confiar neles.

### Event Poller Unit
Uma Event Poller Unit é a unidade de capacidade do modo provisioned que o Lambda usa para fazer polling e invocar. No exemplo do artigo, ela é o custo de remover o NAT gateway do design. O custo é fixo por hora, então se aplica enquanto o mapping existir, haja registros chegando ou não.

## Limpeza
Destrua a pilha do padrão antes do cluster. Suas interfaces de rede bloqueiam a exclusão das sub-redes e demoram alguns minutos para desaparecer. O `terraform destroy` remove as tabelas, alarmes, funções e papéis, e agenda a chave AWS KMS para exclusão após 7 dias. Ele também exclui o bucket de falhas, e os registros com falha nele são perdidos permanentemente, então copie antes o que você precisa.

> ❌ **Anti-padrão — destruir a pilha antes de copiar os registros com falha:** executar o teardown enquanto os registros de falha ainda importam. **Por que as pessoas fazem isso:** o teardown é o último passo de uma demo, e o bucket parece descartável. **Consequência:** os registros com falha são excluídos permanentemente. **Correção:** copie do bucket de falhas os registros de que você precisa antes de executar `terraform destroy`.

## Conclusão
O artigo mapeia um consumidor Kafka construído à mão para o Amazon MSK e o AWS Lambda, e separa as responsabilidades que viram configuração das que continuam sendo suas. A metade do transporte, ou seja, o loop de polling, o protocolo de reivindicação, o varredor e o job de limpeza, vira configuração. A metade da correção, ou seja, idempotência, ordenação por chave de negócio e a decisão de saber se um evento alterou alguma coisa, continua com você e é tão difícil quanto antes. O artigo também cobre os três comportamentos de event source mapping que são fáceis de errar. A filtragem lê o valor e nunca um header. Somente o Amazon S3 preserva o registro com falha. O isolamento por registro fica desligado até você ativá-lo e devolver o formato de identificador correto.

O artigo recomenda implantar o repositório que o acompanha em um tópico que não seja de produção, executar os cenários do producer de teste e ler a tabela de ledger para acompanhar cada comportamento acontecendo.

## Sobre os autores
Shashwat Priyadarshy é Associate Delivery Consultant na AWS ProServe, com base em Hyderabad, Índia, com foco em desenvolvimento de aplicações e soluções cloud-native. Naman Tyagi é Application Developer na AWS ProServe, com base em Hyderabad, Índia, com foco em modernização de aplicações e desenvolvimento de backend cloud-native, com ênfase em IA generativa e desenvolvimento de software agêntico.

## 🧠 Modelos mentais
### Transporte versus correção
**O modelo:** Serviços gerenciados assumem como os eventos se movem, ou seja, polling, reivindicação, retentativa e dead-lettering. Eles não assumem o que os eventos significam para os seus dados, ou seja, idempotência, ordenação e se um evento alterou alguma coisa.
**Como aplicar:** Para cada parte de um consumidor, pergunte se ela move bytes ou decide um resultado de negócio. Elimine o primeiro tipo e reserve orçamento para o segundo, como o trabalho que sobra.

### Silêncio não é sucesso
**O modelo:** Vários dos comportamentos do artigo falham sem gerar erro. Um filtro de header não casa com nada, um identificador incompatível faz repetir um lote inteiro, e um alarme com dimensão errada fica em INSUFFICIENT_DATA. Cada um parece um sistema saudável visto de fora.
**Como aplicar:** Para cada configuração gerenciada, verifique com um evento de teste conhecido se o efeito esperado acontece, e confira a métrica que comprova isso. Não deduza saúde pela ausência de erros.

### A retenção é a janela de recuperação
**O modelo:** Com o Kafka como única cópia dos eventos, a interrupção mais longa da qual você consegue se recuperar é igual à retenção do tópico. Qualquer coisa além disso é uma lacuna permanente.
**Como aplicar:** Defina a retenção a partir do orçamento de tempo de recuperação, e acrescente um arquivo ou espelho quando o orçamento for maior que a retenção.

### A chave de deduplicação vive enquanto dura a identidade que ela nomeia
**O modelo:** Uma coordenada Kafka de tópico, partição e offset identifica um registro apenas dentro de uma encarnação de um tópico. Reconstruções, compactação e mudanças de partição quebram essa identidade, então a chave de deduplicação precisa durar tanto quanto a coisa que ela protege.
**Como aplicar:** Deduplique por uma chave de negócio do payload, e use o offset apenas como desempate dentro de um tópico.

## 🔑 Principais conclusões
- O event source mapping substitui o loop de polling, o protocolo de reivindicação, o varredor e o job de limpeza, mas idempotência, ordenação por chave de negócio e detecção de no-op continuam sendo suas responsabilidades.
- Os critérios de filtro casam apenas com o valor da mensagem, e um filtro baseado em header falha silenciosamente, sem erro, aviso ou lag.
- O isolamento de falhas por registro exige ReportBatchItemFailures e um identificador em formato de objeto Kafka. Devolver o formato de string do Kinesis ou do SQS faz o lote inteiro ser repetido.
- Uma retentativa retoma a partir do menor offset com falha e reentrega até o fim desse lote. Registros envenenados são limitados pelo tamanho do lote e pelo orçamento de retentativas, e `bisect_batch_on_function_error` divide lotes que falham.
- Somente um destino de falha no Amazon S3 guarda o registro com falha inteiro. Um destino SQS guarda apenas metadados, então um runbook de redrive falha com ele.
- O modo provisioned evita o requisito de NAT gateway ou PrivateLink que o modo on-demand tem. Um design apenas com gateway no modo on-demand consulta o cluster, mas nunca invoca a função.
- A retenção é a janela de replay, e um alarme para métricas no nível do mapping precisa usar EventSourceMappingUUID como dimensão, não FunctionName.

## 🏛️ Para o Kenji
Qualquer consumidor de eventos que você mantenha é candidato a essa divisão. Pela divisão do artigo, a infraestrutura vai para a configuração e o trabalho de correção fica com a equipe, então o esforço de revisão deve ir para as chaves de deduplicação, a escolha da chave de partição e as regras de no-op, e não para o loop de polling. Esta é a sua interpretação, não a do autor. Quais dos seus consumidores atuais ainda estariam errados depois que a camada de transporte fosse gerenciada, e qual teste provaria isso?

## 📚 Plano de leitura
### Do artigo
- Repositório AWS Samples deste padrão (citado no artigo, sem URL) — implante-o em um tópico que não seja de produção e leia a tabela de ledger para observar cada comportamento.
- "Using Lambda with Amazon MSK" (citado no artigo, sem URL) — os comportamentos do serviço dos quais o padrão depende.
### Para ir além
- Consumer groups e offsets do Kafka — o artigo pressupõe esse conhecimento, e o comportamento de replay e de reentrega depende dele.
- Consumidores idempotentes e deduplicação em sistemas orientados a eventos — o trabalho de correção que o artigo deixa com a equipe.
- Amazon Managed Service for Apache Flink — onde o artigo diz que o processamento com estado pertence, fora deste padrão.

## 🔗 Conceitos
- [Arquitetura orientada a eventos](/pt-br/concepts/architecture/event-driven-architecture.md)
- [Fila de mensagens e mensageria assíncrona](/pt-br/concepts/backend-systems/message-queue.md)
- [Dead-letter queue](/pt-br/concepts/backend-systems/dead-letter-queue.md)
- [Idempotência](/pt-br/concepts/backend-systems/idempotency.md)
- [Serverless](/pt-br/concepts/cloud-infra/serverless.md)
- [Observabilidade (logs, métricas, traces)](/pt-br/concepts/cloud-infra/observability.md)
- [Processamento batch vs. streaming](/pt-br/concepts/data/batch-stream-processing.md)
- [Falha silenciosa](/pt-br/concepts/backend-systems/silent-failure.md)
- [Replicação e particionamento (sharding)](/pt-br/concepts/backend-systems/replication-partitioning.md)
- [Controles de segurança de rede (firewalls, segmentação, IDS/IPS)](/pt-br/concepts/security/network-security.md)
- [Criptografia](/pt-br/concepts/security/encryption.md)
- [Menor privilégio e defesa em profundidade](/pt-br/concepts/security/least-privilege.md)
- [Gerenciamento de identidade e acesso (IAM)](/pt-br/concepts/security/identity-access-management.md)
- [Infraestrutura como código](/pt-br/concepts/cloud-infra/infrastructure-as-code.md)
- [FinOps e custo de nuvem](/pt-br/concepts/cloud-infra/finops.md)
