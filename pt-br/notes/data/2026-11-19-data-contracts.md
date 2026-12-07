---
type: Article Summary
title: Contratos de dados
description: Contratos de dados aplicam a disciplina de design de APIs aos dados, tornando explícitas, verificáveis e versionadas as promessas do provedor, para pessoas e agentes de IA.
resource: https://martinfowler.com/articles/data-contracts.html
tags:
- data
- api-versioning
- model-context-protocol
generated:
  by: claude-haiku (Project_News Monday review, re-expanded from the full text)
  at: '2026-11-30T06:47:00-03:00'
sources:
- resource: https://martinfowler.com/articles/data-contracts.html
  title: Data Contracts
  author: Martin Fowler
status: stable
source_url: https://martinfowler.com/articles/data-contracts.html
source: Martin Fowler
source_type: blog
published: '2026-11-18'
domain: data
concepts:
- ontology
- metadata-catalog
- data-governance-quality
- schema-evolution
- ai-agent
- model-context-protocol
- ci-cd
- spec-driven-development
- api-versioning
- data-warehouse-lake-lakehouse
- identity-access-management
- version-control-code-review
- blast-radius
- semantic-layer
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/41dbaf74172d81969fbae4bba366e65a
lang: pt-br
translation_of: /notes/data/2026-11-19-data-contracts.md
---

## 🎯 Tese central
Contratos de dados aplicam a disciplina de design de APIs aos dados. Eles transformam as promessas do provedor sobre um conjunto de dados em uma descrição legível por máquina, verificável e versionada, em que pessoas, ferramentas e agentes de IA podem confiar.

## 🧭 Por que o autor escreveu
Empresas combinam dados de muitas equipes para construir analytics e IA agêntica, e a confiança nesses dados se torna o gargalo. Pessoas param para perguntar aos donos, enquanto agentes agem sobre o que encontram e podem produzir resultados errados com total confiança. Se a tese estiver certa, um contrato explícito publicado pelo provedor dos dados substitui o achismo, tanto para pessoas quanto para agentes, e mudanças que quebram compatibilidade podem ser detectadas automaticamente antes de afetar os consumidores.

## Por que precisamos de contratos de dados
O artigo parte da observação de que dados de negócio descobríveis e processáveis se tornaram a base de uma empresa orientada por dados. Analytics valioso normalmente significa puxar dados das fontes de várias equipes e conectá-los de forma significativa, e nesse processo a confiança nos dados se torna um fator importante.

### Confiança ao combinar dados
A confiança tem dois lados. O primeiro é se a fonte é confiável em termos de qualidade, confiabilidade e aspectos legais. O segundo é se os destinatários dos resultados vão cuidar dos dados de forma responsável. Contratos de dados respondem a essas perguntas não uma vez, mas continuamente, para que o processamento confiável seja garantido ao longo do tempo.

### O cenário de Alex
Alex, engenheiro de dados de uma seguradora multinacional, quer construir uma aplicação que preveja quais clientes vão comprar produtos de seguro adicionais. O dataset no data warehouse contém a maior parte do que é necessário, mas Alex tem perguntas que o artigo transforma em uma checklist.

> 📋 **Checklist — Perguntas que um consumidor precisa responder sobre um dataset**
> - [ ] O dataset tem todas as informações de que eu preciso, e em que forma?
> - [ ] Os dados contêm a informação e têm o significado que eu imagino?
> - [ ] Ele está conectado a outros datasets? Se sim, a quais?
> - [ ] Quão atualizados e completos são os dados, e qual é a sua qualidade?
> - [ ] Posso confiar que a estrutura vai continuar estável, para que minha aplicação não quebre no futuro?
> - [ ] Tenho permissão para processar os dados para a minha finalidade, por exemplo segundo a LGPD ou o GDPR?
> - [ ] Preciso tomar cuidados especiais, por exemplo com dados pessoais, ao processar os dados ou recompartilhar os resultados?
> - [ ] Com quem posso compartilhar as previsões resultantes?

## Um exemplo simples de contrato de dados
Na sua forma mais simples, um contrato de dados é uma descrição da estrutura dos dados que um provedor oferece, essencialmente um schema. O artigo ilustra tudo com o Open Data Contract Standard (ODCS), o padrão de fato da indústria, mantido pelo projeto Bitol na Linux Foundation e classificado como *Adopt* no Thoughtworks Technology Radar.

### Contrato de dados
Um contrato de dados é um documento estruturado que declara o que é um dataset, o que ele contém e quem responde por ele. A versão mais simples descreve a tabela, suas colunas, seus tipos e a sensibilidade de cada uma. Na prática, esse contrato costuma ser mostrado aos usuários como uma página em um marketplace de dados, e não como YAML bruto. Mesmo esse exemplo pequeno já diz a Alex se os dados podem sustentar a previsão.

```yaml
apiVersion: "v3.2.0"
kind: "DataContract"
id: "customers"
name: "Customers"
version: "1.0.0"
status: "active"
schema:
  - name: "customers"
    physicalType: "TABLE"
    description: "All customers holding a life insurance policy since 2020-01-01"
    properties:
      - name: "customer_id"
        logicalType: "string"
        primaryKey: true
      - name: "customer_name"
        businessName: "Customer Name"
        logicalType: "string"
        physicalType: "VARCHAR(100)"
        examples:
          - "Alex Doe"
        classification: "restricted"
```
**O que isso faz:**
- Declara a versão do ODCS, um identificador estável e uma versão do contrato (`1.0.0`) com status `active`, que sinalizam um dataset mantido.
- Descreve a tabela `customers` com uma descrição em linguagem simples, incluindo o escopo (apólices desde 2020-01-01).
- Marca `customer_id` como chave primária, para que os consumidores saibam a chave de junção.
- Dá a `customer_name` um nome de negócio, um tipo físico, um exemplo e uma classificação `restricted`, para que a sensibilidade fique visível antes do acesso.

### Regras de qualidade e níveis de serviço
Alex ainda não sabe quando os dados foram atualizados pela última vez nem se os campos estão preenchidos de forma confiável. O ODCS cobre isso com regras de qualidade, que declaram promessas verificáveis sobre os dados, e com níveis de serviço, que descrevem o comportamento em execução ao longo do tempo.

```yaml
schema:
  - name: "customers"
    properties:
      - name: "customer_name"
        quality:
          - type: "sql"
            description: "Expect less than 1% empty name fields"
            query: |
              SELECT AVG(
                CASE
                  WHEN customer_name IS NULL
                    OR TRIM(customer_name) = ''
                  THEN 1
                  ELSE 0
                END
              )
              FROM customers
            mustBeLessThan: 0.01
slaProperties:
  - property: "freshness"
    value: 24
    unit: "hours"
    element: "customers.last_updated_at"
    description: "Within 24 hours of the last update"
```
**O que isso faz:**
- O bloco `quality` associa uma verificação SQL a `customer_name`: a proporção de nomes vazios ou compostos apenas por espaços deve ficar abaixo de `0.01` (1%).
- A consulta conta como vazios tanto os valores NULL quanto os que contêm apenas espaços, então a regra pega os dois tipos de valor ausente.
- `slaProperties` promete atualidade de 24 horas, medida em relação a `customers.last_updated_at`.
- O status `active` e a versão `1.0.0` indicam que o dataset é mantido, enquanto essas regras tornam o processamento confiável. O artigo acrescenta que a confiança só chega quando as garantias são verificadas automaticamente.

## O que isso significa para agentes de IA?
### Agentes tratam cada valor como verdade
Uma pessoa que desconfia dos dados hesita ou pergunta ao dono. Um agente não faz nem uma coisa nem outra. O artigo cita Pramod Sadalage e Prem Chandrasekaran: agentes tratam cada valor como verdade. Onde a falta de confiança desacelera as pessoas, ela faz os agentes produzirem resultados errados com total confiança, e então as pessoas deixam de confiar nos agentes para trabalhar com dados sozinhos.

### O ciclo de confiança e os metadados explícitos
Contratos de dados quebram esse ciclo ao dar aos agentes os metadados que, de outra forma, teriam de adivinhar. Um agente tem as perguntas de Alex em toda tarefa e ninguém para perguntar. Um contrato responde a elas de quatro formas: a publicação em um marketplace pesquisável torna os dados descobríveis; o schema e a semântica explicam como consultar e juntar os dados; as regras de qualidade e os níveis de serviço indicam o quanto confiar nos resultados; e os termos de uso declaram o que é permitido. É por isso que casos de uso agênticos, desde conversar com os dados até gerar pipelines, estão se tornando o principal motivo para adotar contratos.

## O que há em um contrato de dados
Antes das seções individuais, o artigo define o que caracteriza um contrato de dados. É um conceito de seis partes.

### As seis propriedades de um contrato de dados
- **Legível por máquina.** É um documento estruturado, tipicamente YAML, que ferramentas, pipelines e agentes conseguem interpretar e usar sem tradução.
- **Verificável.** Suas promessas são concretas o bastante para serem checadas. "Menos de 1% de nomes vazios" é uma asserção que as ferramentas podem aprovar ou reprovar.
- **Versionado.** Ele evolui segundo um esquema claro, para que os consumidores consigam distinguir uma mudança inofensiva de uma mudança que quebra compatibilidade.
- **Orientado pelo provedor.** O produtor o publica unilateralmente e é dono das promessas, o que coloca a responsabilidade onde estão o conhecimento e a capacidade de cumprir as promessas.
- **Orientado ao consumidor.** Embora seja escrito pelo provedor, ele captura o que um consumidor precisa para decidir se os dados servem e para confiar neles ao longo do tempo.
- **Fonte da verdade para os metadados.** Catálogos, marketplaces, documentação e agentes se alimentam dele, em vez de manter cópias divergentes.

## Open Data Contract Standard
O ODCS define um formato YAML padronizado para contratos e faz parte do projeto Bitol, um projeto graduado da Linux Foundation dentro de uma família de padrões de metadados. Sua especificação é pública no GitHub, com mais de 1000 estrelas, e inclui um JSON schema para validar a conformidade. O artigo usa o ODCS 3.2, a versão mais recente na data de publicação. A Figura 1 do artigo mostra as seções do ODCS v3.2, e um passo a passo interativo está disponível em datacontract.com.

### Fundamentos
Todo contrato começa pelos seus fundamentos: a versão do padrão, um identificador único, um nome, a versão do contrato e o status. Juntos, eles identificam o contrato e permitem o versionamento e a gestão do ciclo de vida.

```yaml
apiVersion: "v3.2.0"
kind: "DataContract"
id: "customers"
name: "Customers"
version: "1.0.0"
status: "active"
```
**O que isso faz:**
- `apiVersion` fixa a versão do padrão que o arquivo segue, para que as ferramentas saibam quais regras se aplicam.
- `id` permanece estável entre versões, o que permite acompanhar o contrato ao longo do tempo.
- `version` é a versão própria do contrato, usada para detectar mudanças que quebram compatibilidade.
- `status` carrega o estado do ciclo de vida que os consumidores leem para julgar se o contrato é vinculante.

## Schema e qualidade de dados
### Schema
O schema define a estrutura e a semântica dos dados. Aqui ele é uma tabela com colunas, mas a mesma estrutura descreve mensagens Kafka, arquivos em um object store ou o payload de uma API. Cada coluna carrega detalhes técnicos, semântica de negócio e atributos de governança. Relacionamentos, como chaves estrangeiras, também podem ser declarados entre colunas e tabelas.

```yaml
schema:
  - name: "customers"
    physicalType: "TABLE"
    description: "All customers holding a life insurance policy since 2020-01-01"
    properties:
      - name: "customer_id"
        logicalType: "string"
        primaryKey: true
      - name: "customer_name"
        businessName: "Customer Name"
        logicalType: "string"
        physicalType: "VARCHAR(100)"
        required: true
        examples:
          - "Alex Doe"
        classification: "restricted"
        tags:
          - "pii:true"
      - name: "annual_premium"
        logicalType: "integer"
        physicalType: "INTEGER"
        description: "Annual premium in cents"
        required: true
        logicalTypeOptions:
          minimum: 0
      - name: "customer_status"
        logicalType: "string"
        physicalType: "TEXT"
        examples:
          - "active"
      - name: "last_updated_at"
        logicalType: "date"
        physicalType: "TIMESTAMP"
        description: "Timestamp of the last update to the customer record"
```
**O que isso faz:**
- Separa o tipo lógico (`string`, `integer`, `date`) do tipo físico (`VARCHAR(100)`, `TIMESTAMP`), para que semântica e armazenamento sejam descritos separadamente.
- `tags: pii:true` e `classification` marcam dados pessoais, o que depois orienta mascaramento e políticas de acesso.
- `annual_premium` registra que os valores são armazenados em centavos, uma convenção da empresa que evita a leitura errada de valores monetários.
- `minimum: 0` expressa uma restrição de domínio diretamente no schema.
- `last_updated_at` tem uma descrição, o que permite que o SLA de atualidade a referencie.

### Regras de qualidade de dados
Regras de qualidade tornam as expectativas verificáveis. O artigo mostra três tipos: um limite de contagem de linhas, uma verificação SQL personalizada e uma métrica de biblioteca.

```yaml
schema:
  - name: "customers"
    quality:
      - type: "sql"
        description: "Expect more than 100K rows"
        query: "select count(*) from customers"
        mustBeGreaterThan: 100000
    properties:
      - name: "customer_name"
        quality:
          - type: "sql"
            description: "Expect less than 1% empty name fields"
            query: |
              SELECT AVG(
                CASE
                  WHEN customer_name IS NULL
                    OR TRIM(customer_name) = ''
                  THEN 1
                  ELSE 0
                END
              )
              FROM customers
            mustBeLessThan: 0.01
      - name: "customer_status"
        quality:
          - type: "library"
            description: "Only valid customer statuses"
            metric: "invalidValues"
            arguments:
              validValues:
                - "active"
                - "lapsed"
                - "cancelled"
            mustBe: 0
```
**O que isso faz:**
- A regra no nível da tabela exige mais de 100.000 linhas, um limite absoluto que detecta cargas truncadas.
- A regra SQL em `customer_name` expressa um limite relativo: no máximo 1% de nomes vazios.
- A regra de biblioteca conta os valores fora da lista `active`, `lapsed`, `cancelled` e exige que haja zero deles.
- Cada regra tem uma descrição, para que uma verificação que falhe possa ser explicada ao dono em palavras simples.

## Responsabilidade e canais de suporte
### Equipe e suporte
A responsabilidade é central. O bloco de equipe nomeia quem é dono e mantém o contrato, com membros e papéis, e o bloco de suporte diz como os consumidores chegam aos donos. O artigo argumenta que essa responsabilidade acessível é essencial para construir confiança nos dados.

```yaml
team:
  name: "customer-data"
  members:
    - username: "carola@example.com"
      name: "Carola Doe"
      role: "Owner"
support:
  - channel: "#customer-data-support"
    tool: "slack"
    url: "https://example.slack.com/archives/C123456789"
```
**O que isso faz:**
- `team` nomeia o grupo e seus membros, com `Owner` como o papel responsável.
- `support` fornece um canal concreto, aqui um canal do Slack, para que os consumidores façam perguntas ou reportem promessas quebradas.
- A URL aponta para o próprio canal, o que deixa o caminho de suporte a um clique de distância para o consumidor.

## Termos de uso e SLAs
### Termos de uso
Os termos de uso dizem aos consumidores o que eles podem e não podem fazer com os dados. O padrão permite que o provedor declare a finalidade, as diretrizes de uso e as limitações, e que faça links para políticas externas, como políticas de privacidade ou contratos de licença.

```yaml
description:
  purpose: "Provides customer master data for analytics and reporting"
  usage: "Used by analytics team for customer insights and cross-sell prediction"
  limitations: "Contains only customers with an active policy"
  authoritativeDefinitions:
    - url: "https://example.com/policies/gdpr-compliance"
      type: "businessDefinition"
      description: "GDPR compliance policy for handling customer data"
```
**O que isso faz:**
- `purpose` e `usage` descrevem o uso pretendido, que precisa coincidir com a finalidade de processamento do consumidor.
- `limitations` declara uma exclusão em palavras simples: apenas clientes com apólice ativa.
- `authoritativeDefinitions` faz link para a política de GDPR, para que a regra que governa fique a um clique de distância, em vez de ser reescrita.

### Acordos de nível de serviço
SLAs declaram garantias como atualidade, retenção ou latência em uma forma que pode ser medida. A promessa de atualidade é verificada em `last_updated_at` a cada teste do contrato, e uma violação alerta a equipe responsável.

```yaml
slaProperties:
  - property: "retention"
    value: 5
    unit: "year"
    description: "Data will be deleted after 5 years"
  - property: "freshness"
    value: 24
    unit: "hours"
    element: "customers.last_updated_at"
    description: "Within 24 hours of the last update"
```
**O que isso faz:**
- A entrada `retention` promete a exclusão após 5 anos, um compromisso mensurável que a governança pode auditar.
- A entrada `freshness` promete dados com no máximo 24 horas, ancorados em uma coluna específica por meio de `element`.
- Cada entrada tem uma descrição simples, para que o consumidor leia a promessa além do valor verificável por máquina.

## Localização dos dados
### Servidores
Os servidores especificam onde os dados fisicamente residem e como se conectar a eles, sem credenciais. O padrão cobre plataformas de dados como Snowflake, Databricks, BigQuery, Oracle e Postgres, streams de eventos como Kafka, Kinesis ou Pub/Sub, arquivos em object stores como S3, e até arquivos CSV em um servidor SFTP. Um tipo de servidor personalizado serve como alternativa para qualquer coisa não suportada.

```yaml
servers:
  - server: "production"
    type: "snowflake"
    environment: "prod"
    account: "insurance-corp"
    database: "prod_lifeinsurance"
    schema: "dp_customers_v1"
```
**O que isso faz:**
- `server` e `environment` nomeiam a implantação, para que teste, staging e produção possam ter cada um a sua entrada.
- `account`, `database` e `schema` localizam os dados sem nenhum segredo, mantendo as credenciais fora do contrato.
- O valor `schema` aqui é o schema físico, que é versionado no próprio nome (`dp_customers_v1`).

### Servidores para streams de eventos
Em um stream de eventos, a entrada do servidor nomeia o cluster e o formato da mensagem, e o schema descreve o tópico em vez de uma tabela.

```yaml
servers:
  - server: "production"
    type: "kafka"
    environment: "prod"
    host: "kafka.example.com:9092"
    format: "avro"
schema:
  - name: "customer_events"
    physicalType: "topic"
```
**O que isso faz:**
- `type: "kafka"` e `format: "avro"` informam aos consumidores qual broker e qual serialização esperar.
- `physicalType: "topic"` mostra que o mesmo conceito de schema cobre mensagens, não apenas tabelas.

## Papéis e segurança
### Papéis
Papéis descrevem como os consumidores obtêm acesso. Cada papel nomeia uma role IAM na plataforma de dados, como uma role do Snowflake, e o acesso que ela concede. Provedores costumam definir vários papéis, por exemplo um que inclui dados pessoais e outro que não inclui. O contrato não lista quem detém um papel; isso é decidido por consumidor quando uma solicitação de acesso é aprovada.

```yaml
roles:
  - role: "customers_reader"
    access: "read"
    description: "Read access to all customer data"
```
**O que isso faz:**
- `role` nomeia o papel da plataforma que a plataforma de dados de fato concederá.
- `access: "read"` declara a classe de permissão, para que um leitor não seja confundido com um escritor.
- A descrição explica o escopo em termos humanos para a página do marketplace.

## Contexto de IA
### Bloco de contexto de IA
O contexto de IA é uma orientação escrita especificamente para agentes de IA, introduzida no ODCS 3.2. Ele tem três partes: `instructions` funcionam como um system prompt para o dataset, `constraints` declaram o que um agente não deve fazer, e `verifiedStatements` associam perguntas de negócio comuns a uma consulta que o provedor verificou, para que um agente reutilize uma resposta correta em vez de adivinhar.

```yaml
context:
  instructions: >
    Use this data for analytics on life insurance customers.
    Annual premiums are stored in cents; divide by 100 before
    reporting amounts.
  constraints:
    - constraint: >
        Do not use this data to make decisions about individual
        customers, such as pricing a policy or assessing a claim.
  verifiedStatements:
    - question: "How many active customers do we have?"
      answer: |
        SELECT COUNT(*)
        FROM customers
        WHERE customer_status = 'active'
```
**O que isso faz:**
- `instructions` informa ao agente a convenção de unidade (prêmios em centavos, dividir por 100), um fato que um modelo erraria de outra forma.
- `constraints` proíbe decisões no nível individual, como precificar uma apólice ou avaliar um sinistro, um limite que o agente precisa respeitar.
- `verifiedStatements` fornece uma resposta em SQL revisada para uma pergunta de negócio comum, para que o agente a reutilize.
- Os escalares YAML `>` e `|` mantêm orientações de várias linhas legíveis tanto para pessoas quanto para agentes.

## Precificação do uso de dados
### Preço
O preço pode expressar uma cobrança interna que reflita o valor dos dados. Na prática, ele costuma ficar vazio ou repassa o custo de acesso aos dados na plataforma. O exemplo do artigo é 10 USD por terabyte escaneado.

```yaml
price:
  priceAmount: 10
  priceCurrency: "USD"
  priceUnit: "per TB scanned"
```
**O que isso faz:**
- `priceAmount` e `priceCurrency` dão o número e a unidade da cobrança (10 USD).
- `priceUnit` dá a base de cobrança, aqui por terabyte escaneado, o que corresponde à forma como os motores de consulta em nuvem cobram.

## Extensibilidade nativa
### Propriedades customizadas e definições autoritativas
Empresas são diferentes, então o ODCS tem dois mecanismos de extensão. Propriedades customizadas, disponíveis em todos os níveis, carregam metadados que o padrão não conhece, como a entidade jurídica que fornece os dados ou uma referência a um manifesto da plataforma. Definições autoritativas vinculam o contrato, ou qualquer um de seus elementos, a algo definido em outro lugar, inclusive em outros padrões abertos. A recomendação do artigo continua valendo: prefira as propriedades oficiais do padrão e mantenha as customizadas no mínimo.

```yaml
customProperties:
  - property: "legalEntity"
    value: "Insurance Corp AG"
    description: "Legal entity that owns and provides this data"
authoritativeDefinitions:
  - url: "https://example.com/apis/customers/openapi.yaml"
    type: "openapi"
    description: "OpenAPI specification of the REST API serving this data"
```
**O que isso faz:**
- `customProperties` guarda metadados específicos da empresa (a entidade jurídica), que o próprio padrão não define.
- `authoritativeDefinitions` aponta para a especificação OpenAPI da API REST que serve os mesmos dados, vinculando o contrato a um padrão aberto já existente.
- Fornecedores usam o mesmo mecanismo de propriedades customizadas para funcionalidades extras, e é por isso que o artigo alerta contra o acúmulo de campos customizados.

## Contratos de dados no contexto
Contratos de dados raramente existem sozinhos. Três conexões são as mais importantes: vincular colunas a um modelo de domínio, em vez de reescrever seu significado; colocar contratos nas portas de produtos de dados; e fazer do contrato a página do produto em que os consumidores solicitam acesso.

## Vinculando contratos de dados a ontologias
### Ontologia
Uma [ontologia](/pt-br/concepts/data/ontology.md) é um modelo formal dos tipos de coisas de um domínio e das relações entre elas. O artigo observa que documentar a semântica de datasets individuais não basta quando agentes combinam fontes, então a semântica precisa de uma camada semântica abrangente. Ontologias podem ser descritas com RDF ou OWL, ou com o padrão de ontologia do projeto Apache Ossie, atualmente em incubação na Apache Software Foundation.

### Desduplicação de metadados
Um conceito como Customer ID pode ser definido uma vez, com seus exemplos, confidencialidade e classificação de privacidade. Os contratos de dados então fazem link para essa definição e herdam suas características, em vez de reescrevê-las. Isso reduz a duplicação para o produtor.

> ❌ **Antipadrão — repetir o significado em cada contrato:** cada contrato copia a sua própria descrição, classificação e exemplos de um conceito compartilhado, como Customer ID. **Por que as pessoas fazem isso:** cada equipe é dona do seu dataset e escreve o que sabe localmente. **Consequência:** as cópias se afastam umas das outras e a mesma coluna passa a ter significados diferentes. **Correção:** defina o conceito uma vez na ontologia e vincule cada coluna a ele.

### Consistência semântica e interoperabilidade
Vincular colunas a uma definição conceitual compartilhada permite que o consumidor perceba se duas colunas com nomes parecidos significam a mesma coisa, e se duas colunas com nomes diferentes significam a mesma coisa. Essa é a consistência no nível conceitual, que torna uma chave de junção confiável, além de casar chaves primárias e estrangeiras.

```yaml
schema:
  - name: "customer_360"
    properties:
      - name: "cid"
        authoritativeDefinitions:
          - type: "semantics"
            url: "https://example.com/ns/Customer.id"
```
**O que isso faz:**
- `cid` é um nome de coluna que não significa nada por si só, então o link é que faz a explicação.
- `authoritativeDefinitions` com `type: "semantics"` aponta a coluna para um IRI ou URL dentro da ontologia, mapeando o contrato nela.
- Dois contratos que apontam para a mesma URL tornam-se unificáveis nesse conceito, como ilustra a Figura 2 do artigo.

## Produtos de dados se apoiam em contratos de dados
### Produtos de dados e portas
Contratos de dados combinam bem com produtos de dados, que trazem pensamento de produto para os dados e são centrais em arquiteturas descentralizadas como o data mesh. Contratos são a linguagem de descrição de interface que torna explícitas e verificáveis as portas de um produto de dados. A Figura 3 do artigo mostra uma porta de entrada e três portas de saída, cada uma descrita por um contrato, sendo que duas portas de saída oferecem versões do mesmo contrato.

### Quantum arquitetural
> 🔎 Contexto adicional: um quantum arquitetural é uma unidade autocontida de implantação, com suas próprias entradas e saídas. O artigo usa o termo para descrever um produto de dados como uma unidade que carrega, junto, seu código, seus dados e seus metadados.

O produto de dados é a unidade inteira: o código e o pipeline que produzem os dados, os próprios dados e os metadados que os descrevem. Suas portas de entrada e saída são interfaces especificadas em ODCS, então o produto é uma unidade autocontida que pode ser verificada de fora.

### Open Data Product Standard
Desde 2025, a família Bitol inclui o Open Data Product Standard (ODPS), que se apoia no ODCS para descrever produtos de dados. No exemplo, as portas do produto referenciam contratos por `contractId`, e juntos os arquivos ODPS e ODCS formam os metadados do produto de dados.

```yaml
  apiVersion: "v1.1.0"
  kind: "DataProduct"
  id: "customers"
  name: "Customers"
  status: "active"

  description:
    purpose: >
      Master data for all customers holding a life insurance
      policy. All customers since 2020-01-01.
    usage: "Used by analytics teams for customer insights and cross-sell prediction"
    limitations: "Contains only customers with an active policy"

  inputPorts:
    - name: "customer_events"
      version: "1.0.0"
      contractId: "kafka_customer_events"

  outputPorts:
    - name: "customers_pii_snowflake_v1"
      description: "All customer records, with PII."
      version: "1.0.0"
      contractId: "customers_pii_snowflake"
    - name: "customers_pii_snowflake_v2"
      description: "All customer records, with PII."
      version: "2.0.0"
      contractId: "customers_pii_snowflake"
    - name: "customers_npii_snowflake_v1"
      description: "All customer records, without PII data."
      version: "1.0.0"
      contractId: "customers_npii_snowflake"
```
**O que isso faz:**
- `inputPorts` consome o contrato `kafka_customer_events`, então os dados upstream também são vinculados a um contrato.
- `outputPorts` oferece três portas; as duas versões com PII (v1 e v2) rodam em paralelo, mostrando como uma versão major é implantada ao lado da antiga.
- A porta NPII oferece os mesmos clientes sem dados pessoais, para que o produto atenda consumidores com permissões diferentes.
- A `description` no nível do produto guarda, uma única vez, informações compartilhadas sobre responsabilidade, reduzindo a duplicação entre contratos.

Os contratos das portas de saída continuam sendo o elemento central. Eles carregam as promessas do provedor, e muitas partes trabalham com eles. A Figura 4 mostra o contrato no centro de quatro partes: provedor, consumidor, governança de dados e plataforma de produtos de dados. O provedor o publica, os consumidores confiam nele, a plataforma registra, provisiona e monitora a partir dele, e a governança verifica as políticas de responsabilidade, classificação e termos de uso contra ele.

## Contratos de dados são a "página de detalhes do produto" em um marketplace de dados
### Acordo de acesso
A maioria das empresas tem um marketplace de dados, onde os dados se tornam compráveis. Um contrato de dados dá aos consumidores o que eles precisam para decidir se os dados servem à sua finalidade. Quando convencido, o consumidor solicita acesso com uma finalidade de processamento que corresponda aos termos de uso do contrato. Essa solicitação é o equivalente a clicar em "comprar". Ela cria um acordo de acesso com três partes: o contrato de dados, a finalidade de processamento declarada e o consumidor solicitante. O acordo só entra em vigor quando o provedor o aprova, e só então a plataforma de produtos de dados concede o acesso. A Figura 5 mostra um agente solicitando acesso, o provedor aprovando e o agente recebendo acesso de curta duração.

### Contrato de dados versus acordo de acesso
O artigo alerta contra confundir os dois. Um contrato é unilateral, publicado pelo provedor, e não se refere a nenhum consumidor específico. Um acordo de acesso é bilateral e só se torna vinculante quando o provedor o aprova.

| Aspecto | Contrato de dados | Acordo de acesso |
|---|---|---|
| Quem cria | Provedor, unilateralmente | Consumidor solicita, provedor aprova |
| Consumidor identificado | Não | Sim |
| Noção de tempo | Nenhuma | Sempre tem data de início, opcionalmente data de expiração |
| Duração típica | Não se aplica | Para agentes de IA, de apenas alguns minutos |
| Status de padrão | ODCS, maduro | Ainda não há padrão; a RFC do Bitol para um Open Access Agreement Standard (OAAS) propõe registrar quem pode acessar qual porta de saída, para qual finalidade e por quanto tempo |

### Histórico como sinal de confiança
Uma página de produto mostra avaliações, além da descrição do fabricante. O equivalente para dados é o histórico do contrato. Com os resultados dos testes publicados no marketplace, cada promessa pode mostrar o quanto foi cumprida, por exemplo atualidade atendida em 29 dos últimos 30 dias, ou quanto tempo a equipe costuma levar para corrigir uma promessa quebrada. Esses sinais de confiança dizem mais ao consumidor do que a promessa sozinha.

## Trabalhando com contratos de dados
Escrever um contrato é a parte fácil. Conviver com ele é onde as equipes têm sucesso ou fracassam. A recomendação do artigo é tratar um contrato de dados com o mesmo rigor de uma API: criá-lo deliberadamente, mantê-lo junto do código, evoluí-lo sem quebrar consumidores e verificá-lo automaticamente.

## Data-first versus contract-first
### Data-first: colocando dados existentes sob contrato
Se os dados já são compartilhados, por exemplo como tabelas de um data warehouse, o contrato torna explícitas as promessas do provedor, idealmente como uma porta de saída de um produto de dados. A estrutura existente é representada primeiro, e então as promessas implícitas são adicionadas de forma iterativa. A Data Contract CLI, de código aberto, consegue converter DDL SQL existente, JSON Schema ou Avro Schema em um primeiro rascunho, que depois é enriquecido.

> ❌ **Antipadrão — regenerar o contrato após uma mudança:** o rascunho gerado é tratado como um artefato vivo e reconstruído sempre que a tabela muda. **Por que as pessoas fazem isso:** a regeneração é rápida e mantém o arquivo sincronizado com o banco. **Consequência:** uma coluna renomeada muda silenciosamente a promessa de que os consumidores dependem. **Correção:** depois de publicado, o contrato é a fonte da verdade; os dados devem seguir o contrato, e um teste de contrato que falha expõe a renomeação como uma mudança que quebra compatibilidade.

### Contract-first: alinhar antes de construir
Alternativamente, comece com uma conversa sobre o que deve ser construído e defina o contrato antes de qualquer código. O artigo relata bons resultados com um workshop em que o potencial provedor e os consumidores redigem o contrato juntos, sob a condução de um facilitador. O rascunho pode viver em um quadro branco, em um editor de YAML, no Data Product Canvas, em um template Excel compatível com o ODCS que usuários de negócio utilizam, ou no Data Contract Editor, de código aberto. O contrato é refinado até que todas as partes concordem, e só então o pipeline é implementado para entregá-lo.

## Seu habitat natural é um repositório Git
### Estrutura do repositório
Um contrato pertence ao Git, junto dos metadados do produto de dados, do código que produz os dados e da configuração de CI/CD. Os contratos ficam em uma subpasta dedicada, com o YAML do produto de dados na raiz do repositório.

```text
  customers.odps.yaml
  |- datacontracts
     |- customers_pii_snowflake_v1.odcs.yaml
     |- customers_pii_snowflake_v2.odcs.yaml
     |- customers_npii_snowflake_v1.odcs.yaml
  |- code
     |- pipeline.sql
  .gitlab-ci.yml
```
**O que isso faz:**
- Coloca os contratos ao lado do código do pipeline, porque os dois normalmente mudam juntos.
- Mantém o arquivo do produto de dados na raiz, como o ponto de entrada que referencia os contratos.
- Coloca o pipeline `.gitlab-ci.yml` no mesmo repositório, para que as verificações rodem a cada mudança.

> ❌ **Antipadrão — contratos longe do pipeline:** os contratos são guardados em uma wiki ou em um repositório de governança separado, longe do código que produz os dados. **Por que as pessoas fazem isso:** as equipes de governança querem um catálogo central. **Consequência:** o contrato e o pipeline se afastam, e mudanças em um não são revisadas em relação ao outro. **Correção:** mantenha o contrato junto do código; a regra do artigo é que coisas que mudam juntas pertencem juntas.

### Nomenclatura e ambientes
O nome do arquivo começa com o ID legível do contrato, que nomeia o dataset (`customers_pii` ou `customers_npii`) e a tecnologia (`snowflake`), seguido da versão major (`v1` ou `v2`). A versão major está no nome do arquivo, mas não no ID, então o mesmo ID pode existir lado a lado entre versões major. Ambientes como teste, staging e produção são codificados como entradas de servidor separadas dentro do contrato.

## A história do versionamento e das mudanças que quebram compatibilidade
### Versionamento semântico para contratos
Um dos principais objetivos dos contratos é encontrar mudanças que quebram compatibilidade antes que os consumidores sejam afetados. Os contratos seguem o SemVer, que o artigo mapeia em três tipos de mudança:
- Mudança de versão major: uma mudança que quebra compatibilidade, como remover ou renomear uma coluna.
- Mudança de versão minor: uma mudança que não quebra compatibilidade, como adicionar uma coluna.
- Mudança de versão patch: uma pequena mudança, como corrigir um erro de digitação ou atualizar canais de suporte.

> 🔎 Contexto adicional: o SemVer numera as versões como MAJOR.MINOR.PATCH; um número mais alto em uma posição significa que a mudança naquele nível é incompatível ou aditiva, e as posições inferiores voltam a zero.

Uma mudança major, que quebra compatibilidade, é publicada como uma nova versão major ao lado de um novo dataset. Isso permite implantar a nova versão ao lado da antiga e descontinuar a antiga depois de um período de carência.

### Status do ciclo de vida
O campo de status sinaliza o ciclo de vida durante esse período de carência. Um contrato normalmente começa como `draft`, sendo implantado gradualmente durante o desenvolvimento, e se torna `active` quando suas promessas passam a ser vinculantes. Para descontinuar, ele é marcado como `deprecated` e depois como `retired`. Quando os contratos pertencem a um produto de dados, esse ciclo de vida frequentemente acompanha o processo de release do produto, com cada versão major oferecida como uma porta de saída própria rodando em paralelo.

### Compatibilidade no schema registry
Para streams de eventos, isso se mapeia nos modos de compatibilidade de um schema registry. Uma versão minor precisa ser forward compatible, para que consumidores existentes continuem lendo novos eventos com o schema atual, e idealmente totalmente compatível, para que novos consumidores possam reprocessar eventos antigos. Tudo o que o registry rejeitaria é uma versão major, publicada como um novo tópico.

> ❌ **Antipadrão — confiar no padrão do registry:** o registry fica com a compatibilidade backward. **Por que as pessoas fazem isso:** é o padrão. **Consequência:** a compatibilidade backward permite apagar um campo, exatamente a mudança que quebra os consumidores existentes. **Correção:** escolha um modo de compatibilidade que proteja os consumidores e trate tudo o que o registry rejeitar como uma nova versão major.

## Automatize tudo
### A automação como fonte de valor
Um contrato que ninguém verifica é um tigre de papel. Suas promessas não valem mais do que uma página de wiki, e a primeira promessa quebrada que um consumidor encontra destrói a confiança dele. O valor real vem da automação. O artigo lista o que ela possibilita:
- Gerar documentação HTML e torná-la disponível centralmente na intranet.
- Publicar em repositórios de metadados, como marketplaces de produtos de dados ou catálogos de dados.
- Testar os dados no ambiente de teste contra o contrato no pipeline de CI/CD de cada pull request, e impedir o merge em caso de falha.
- Testar os dados de produção contra o contrato todos os dias, e informar o dono e os consumidores downstream quando as promessas forem quebradas.
- Gerar o DDL SQL das tabelas, tornando-as conformes ao contrato por design.
- Derivar políticas de mascaramento e de acesso a partir do contrato, por exemplo mascarando toda coluna marcada com `pii:true` para papéis sem acesso a dados pessoais.
- Gerar a consulta SQL para um consumidor tolerante, que seleciona colunas nomeadas em vez de usar select-star.
- Comparar uma nova versão do contrato com a antiga em um pull request, e falhar se aparecer uma mudança que quebra compatibilidade em uma atualização minor ou patch.
- Validar os dados novos antes que cheguem aos consumidores, e reter dados que violam o contrato, como no padrão de quarentena.

> ❌ **Antipadrão — o contrato não verificado:** o contrato é escrito, publicado e nunca testado contra os dados. **Por que as pessoas fazem isso:** escrever é trabalho visível, testar não é. **Consequência:** as promessas ficam desatualizadas, e o primeiro consumidor que encontrar uma promessa quebrada perde a confiança. **Correção:** conecte o contrato ao CI/CD e a testes noturnos de produção desde o início.

### Data Contract CLI
A Data Contract CLI, de código aberto, com mais de 1 milhão de downloads por mês, entende o ODCS nativamente e cobre as tarefas de automação acima. Ela está classificada como *Trial* no Thoughtworks Technology Radar (novembro de 2025) e é especialmente útil para validar dados contra um contrato, detectar mudanças que quebram compatibilidade e operar a governança por meio de CI/CD.

## Contratos de dados pertencem ao seu pipeline de CI/CD
### Etapas do pipeline
Todo commit é verificado antes de ser entregue. A Data Contract CLI oferece um comando para cada etapa: `datacontract lint` valida o contrato, `datacontract breaking` detecta mudanças que quebram compatibilidade em relação à versão anterior, e `datacontract ci` testa os dados contra o contrato em cada ambiente. Somente quando todas as etapas passam o pipeline implanta em produção e publica o contrato no marketplace com `datacontract publish`. A Figura 6 do artigo mostra esse fluxo.

### Verificação contínua em produção
Um segundo pipeline, agendado, vigia depois da implantação. Ele executa `datacontract test --server prod` em um agendamento cron e publica os resultados, informando os provedores de dados e os consumidores afetados no momento em que uma promessa é quebrada.

## Custos e benefícios dos contratos de dados
Contratos de dados se pagam em confiança e automação, mas não são gratuitos, e não vale a pena escrevê-los para todo dataset. Agentes amplificam os dois lados desse trade-off.

## Os benefícios
### Monitoramento contínuo de qualidade
Quando uma parte grande dos dados analíticos de uma empresa é descrita por contratos, os dados podem ser testados automaticamente contra suas promessas e monitorados continuamente. Quando a qualidade cai abaixo de um limite prometido, ações corretivas podem ser disparadas automaticamente.

### Detecção de mudanças que quebram compatibilidade
Como as expectativas dos consumidores estão escritas, as mudanças que as quebrariam podem ser detectadas automaticamente, por exemplo para interromper uma implantação no CI/CD. Mudanças que quebram compatibilidade deixam de se propagar pelos pipelines até os serviços downstream, o que torna o sistema inteiro mais robusto. No conjunto, os contratos deslocam a responsabilidade para os provedores, o que constrói confiança entre provedores e consumidores, entre negócio e TI, e cada vez mais entre humanos e os agentes que trabalham para eles.

### Por que agentes amplificam os benefícios
Um agente lê o contrato literalmente e age sobre ele em velocidade de máquina. Um contrato diz ao agente o schema para consultar os dados corretamente, a semântica para combiná-los com outros datasets, as garantias de qualidade para confiar neles e os termos de uso que dizem o que ele pode fazer. Duas capacidades se tornam práticas dessa forma: gerar um pipeline de dados e conversar com os seus dados.

## Gere seu pipeline de dados
### Desenvolvimento orientado a especificações
Contratos de dados viabilizam o [desenvolvimento orientado a especificações](/pt-br/concepts/software-engineering/spec-driven-development.md), em que uma especificação escrita direciona como agentes constroem software. O contrato é o núcleo da especificação. Alimentado a um agente de programação, junto de um plugin de skills que descrevem como os pipelines são construídos na empresa, o agente consegue gerar quase o pipeline inteiro. O contrato pode então testar os dados gerados, oferecendo um ciclo de feedback que direciona o agente na direção certa. A Figura 7 mostra um agente de programação gerando um pipeline a partir do contrato, das skills e do marketplace de dados.

## Converse com seus dados
### A parte difícil do chat com dados
Usuários de negócio querem respostas rápidas para perguntas como por que a receita subiu neste trimestre. A parte difícil não é gerar SQL, e sim gerar o SQL correto. Um agente diante de centenas de tabelas e milhares de colunas precisa adivinhar a semântica das colunas e a lógica de junção, e também precisa saber se tem permissão para responder com esses dados.

### Descoberta e contexto por meio de contratos
> 🔎 Contexto adicional: o Model Context Protocol é um protocolo aberto que permite que aplicações de IA se conectem a ferramentas e fontes de dados externas por meio de servidores padronizados.

Antes que um agente consiga consultar os dados corretamente, ele precisa encontrá-los. Publicados em um marketplace que agentes conseguem pesquisar, por exemplo por meio do MCP, os contratos tornam os dados descobríveis. Uma vez encontrados, o contrato interrompe o achismo: explica o significado das colunas, fornece os links semânticos que permitem juntar datasets corretamente e declara os termos de uso. Com isso, conversar com os seus dados se torna algo em que você pode confiar.

## O custo
### O custo de escrever e manter contratos
Contratos levam tempo para serem escritos e mantidos, e seus donos precisam cumprir as promessas. Agentes elevam as apostas: um agente age sobre um contrato desatualizado com a mesma confiança com que age sobre um contrato correto.

> ❌ **Antipadrão — contratos para todos os dados:** cada dataset da empresa recebe um contrato. **Por que as pessoas fazem isso:** parece minucioso. **Consequência:** o esforço fica diluído, e a maioria dos contratos descreve dados que ninguém compartilha. **Correção:** concentre-se nas interfaces em que uma equipe compartilha dados com outra, idealmente por meio de produtos de dados.

### Comece onde dói
O artigo desaconselha implantar contratos de uma vez só, o que parece burocracia quando um contrato não resolve um problema real. Comece onde dói: problemas de qualidade de dados, pipelines quebrados ou comunicação muito ruim. Quando um novo caso de uso for construído, especifique as suas interfaces com contratos desde o início.

### Mudança cultural e responsabilidade
Introduzir contratos muda a cultura para uma postura de ser dono dos dados com promessas explícitas e verificáveis. O padrão e as ferramentas ajudam, mas as equipes precisam aprender que responsabilidade significa responder quando algo quebra. Tornar as coisas explícitas pode revelar responsabilidades que faltam, e a organização precisa corrigir isso primeiro. Provedores costumam ser medidos pela entrega de funcionalidades, então um contrato pode parecer um atrito com pouco retorno. O artigo sugere templates de plataforma que tornem contratos e testes baratos, workshops com consumidores para acordar os níveis de serviço de que precisam, a exibição da confiabilidade de cada produto no marketplace para que uma boa responsabilidade seja percebida, e um dono claro para o alerta quando uma promessa é quebrada. A conclusão do artigo é que o custo é real, mas o retorno em confiança, automação e capacitação dos agentes chega mais cedo quando o contrato é introduzido com cuidado.

## Por que contratos de dados estarão em toda parte
O artigo prevê que contratos de dados se tornem, para dados, o que o OpenAPI é hoje para APIs REST, por três motivos: agentes tornam compensador escrevê-los bem, consumidores passarão a escrever os seus próprios e um padrão aberto os mantém portáveis. O ODCS já tem status de padrão de fato da indústria, ferramentas de código aberto e governança da Linux Foundation.

## Na era dos agentes, o incentivo aponta na direção certa
### Campos de texto negligenciados
Schema e regras de qualidade são preenchidos com cuidado, mas campos de texto como nomes de negócio, descrições e termos de uso não são, porque só pessoas os leem. Agentes mudam isso, porque levam o texto ao pé da letra e agem sobre ele. Uma descrição vaga leva ao pipeline errado, uma cláusula de termos de uso ausente leva a um uso indevido, e uma finalidade ambígua leva a uma resposta confiantemente errada. O ODCS 3.2 respondeu adicionando o bloco de contexto de IA.

> ❌ **Antipadrão — a metade negligenciada do contrato:** campos de texto ficam vagos ou vazios porque só pessoas os leem. **Por que as pessoas fazem isso:** o esforço vai para as partes verificáveis por máquina. **Consequência:** agentes agem sobre o texto vago com consequências reais. **Correção:** escreva os campos de texto com o mesmo rigor do schema, e trate a resposta errada de um agente como um sinal para corrigir os metadados.

### A função de forçamento
Metadados costumavam ser uma tarefa feita para os outros, então ficavam no fim do backlog. Agora eles se pagam: faça uma pergunta, veja uma resposta errada, corrija a descrição ou os termos de uso e pergunte de novo. O artigo chama isso de função de forçamento que torna compensador escrever o contrato inteiro bem na era dos agentes.

## Contratos de dados orientados pelo consumidor trazem a perspectiva que faltava
### Contratos orientados pelo consumidor
Até aqui o contrato foi orientado pelo provedor, para que os consumidores possam confiar nos dados. A confiança também precisa correr no sentido contrário, por exemplo ao compartilhar dados sensíveis, que é para isso que servem os termos de uso. Ao aplicar contratos orientados pelo consumidor aos dados, um consumidor publica o seu próprio contrato declarando suas promessas e expectativas na mesma estrutura ODCS. Só a direção muda: a definição de schema de um provedor declara uma promessa, enquanto o equivalente de um consumidor declara uma expectativa.

> 🔎 Contexto adicional: nos testes de contrato orientados pelo consumidor, como usados em APIs, cada consumidor registra as expectativas que tem sobre um provedor, e o provedor executa essas expectativas como testes no próprio build, de modo que quebrar um consumidor seja detectado antes do release.

### Contract-first pelo lado do consumidor
Um consumidor pode especificar os dados de que precisa sem saber quem os fornece, e a especificação encontra os dados correspondentes. Isso se torna poderoso quando um [agente de IA](/pt-br/concepts/ai-ml/ai-agent.md) executa a busca. Contratos de consumidores também mostram quais dados são realmente usados em comparação com o acesso concedido, o que ajuda os provedores a otimizar o serviço e automatizar a governança.

## Padrões abertos viabilizam a soberania dos metadados
### Metadados como mapa estratégico
Metadados são pequenos em volume, mas estrategicamente centrais. São o mapa de todos os dados valiosos e a base sobre a qual se apoiam todos os catálogos, verificações de qualidade, ferramentas de linhagem e agentes de IA. Grandes fornecedores dão ferramentas de metadados de graça porque, quando os metadados vivem em um formato proprietário, tudo o que os lê fica preso a eles. Como metadados são minúsculos, não há motivo de armazenamento ou custo para mantê-los proprietários; fazê-lo é puramente uma disputa por controle.

### Padrões abertos como defesa
Um padrão aberto mantém os metadados portáveis, permite que as equipes combinem as melhores ferramentas de fornecedores diferentes e coloca o formato sob uma governança neutra em relação a fornecedores. O ODCS fica na Linux Foundation, então nenhuma empresa sozinha pode mudar as regras. Os pioneiros criaram formatos próprios do zero, enquanto os adotantes recentes se apoiam no ODCS com uma fração do esforço. O artigo observa que, à medida que agentes se tornam os principais consumidores de metadados, quem controla o formato controla o acesso aos dados da empresa. O OpenAPI já mostra a alternativa para sistemas operacionais, e o ODCS traz o mesmo para os dados.

> 📋 **Checklist — Teste de lock-in**
> - [ ] Você consegue exportar todos os seus contratos como arquivos simples para o git e reconstruir seu catálogo em outro lugar apenas a partir deles?

## Agradecimentos
Os autores agradecem a vinte revisores nominados por suas contribuições. Eles declaram que ferramentas de IA auxiliaram na geração de ideias, na criação de esboços e na revisão de rascunhos para polir a linguagem e melhorar a clareza.

## Revisões significativas
Publicado em 18 de novembro de 2026.

## 🧠 Modelos mentais
### Contrato como fonte única da verdade
**O modelo:** um contrato publicado é a descrição autoritativa de um dataset, e catálogos, marketplaces, documentação e agentes se alimentam dele, em vez de manter cópias próprias.
**Como aplicar:** guarde o contrato no git, gere documentação e entradas de catálogo a partir dele, e faça com que todas as ferramentas o leiam, em vez de manter uma descrição paralela.

### Promessas do provedor, adequação do consumidor
**O modelo:** o provedor publica promessas unilateralmente, e o consumidor decide se essas promessas servem à sua finalidade.
**Como aplicar:** escreva o contrato para um consumidor que precisa responder às oito perguntas da checklist, e torne os termos de uso e a finalidade específicos o bastante para que se possa decidir com base neles.

### Contrato versus acordo de acesso
**O modelo:** um contrato é uma promessa unilateral, sem consumidor nomeado e sem prazo; um acordo de acesso é bilateral e só vincula depois que o provedor aprova.
**Como aplicar:** mantenha os dois separados no design, para que o marketplace liste promessas enquanto o acesso é concedido por consumidor, por finalidade e por um período limitado.

### Mudança que quebra versus mudança que não quebra
**O modelo:** remover ou renomear uma coluna é uma mudança major; adicionar uma coluna é uma mudança minor; corrigir um erro de digitação é um patch.
**Como aplicar:** deixe a etapa de comparação de contratos nos pull requests reprovar qualquer mudança que quebre compatibilidade mas esteja rotulada como minor ou patch.

### Coisas que mudam juntas pertencem juntas
**O modelo:** um contrato normalmente precisa mudar junto com o pipeline que produz os seus dados.
**Como aplicar:** guarde o contrato, o pipeline e a configuração de CI/CD em um único repositório.

### Verifique, ou é papel
**O modelo:** uma promessa que não é testada não vale mais do que uma página de wiki.
**Como aplicar:** execute o contrato contra dados de teste no CI e contra dados de produção em um agendamento, e nomeie o dono de cada alerta.

## 🔑 Principais conclusões
- Um contrato de dados é uma descrição legível por máquina, verificável e versionada de um dataset, escrita em YAML ODCS, que o provedor publica e do qual é dono.
- Agentes tratam cada valor como verdade, então metadados ausentes se transformam em resultados confiantemente errados; os contratos fornecem o schema, a semântica, as garantias de qualidade e os termos de uso que os agentes teriam de adivinhar.
- Os contratos são verificados por automação: lint, detecção de mudanças que quebram compatibilidade e testes de dados rodam no CI/CD a cada commit, e a produção é testada em agendamento.
- Mudanças que quebram compatibilidade são versões major publicadas como novos datasets ao lado dos antigos, com o status do ciclo de vida mostrando a implantação gradual e a descontinuação.
- Contratos se tornam úteis com responsabilidade explícita, canais de suporte e históricos de desempenho, e não apenas com schemas.
- Contratos devem cobrir as interfaces entre equipes, ser introduzidos onde resolvem um problema real e ser guardados no git junto do pipeline.
- Padrões abertos mantêm os metadados soberanos, porque metadados são pequenos e trancá-los em formatos proprietários só garante controle aos fornecedores.

## 🏛️ Para o Kenji
*Esta é a sua interpretação, não a do autor.* No trabalho de um arquiteto, contratos de dados são as definições de interface dos produtos de dados, então devem estar na mesma disciplina de revisão e versionamento das APIs, e se conectam diretamente ao seu histórico em governança de IA por meio dos termos de uso, do contexto de IA e dos acordos de acesso. A pergunta que isso levanta: quais das interfaces de dados entre equipes da sua organização você colocaria sob contrato primeiro, e quem seria o dono do alerta quando uma promessa for quebrada?

## 📚 Plano de leitura
### Do artigo
- [Open Data Contract Standard](https://bitol-io.github.io/open-data-contract-standard) — a especificação e suas seções, a referência central para todos os exemplos aqui.
- [Making Your Data Ready for Agentic AI](https://martinfowler.com/articles/making-data-ready-for-agentic-ai.html#AgentsTreatEveryValueAsTruth) — o argumento complementar sobre por que agentes tratam cada valor como verdade e do que precisam dos dados.
- [Designing Data Products](https://martinfowler.com/articles/designing-data-products.html) — o pensamento de produto por trás das portas e dos produtos de dados.
- [Data Mesh Principles](https://martinfowler.com/articles/data-mesh-principles.html) — a arquitetura descentralizada em que os contratos ficam entre domínios.
- [Data Contract CLI](https://cli.datacontract.com/) — a ferramenta que transforma contratos em testes, verificações de mudanças que quebram compatibilidade e etapas de CI/CD.
- [Open Data Product Standard](https://github.com/bitol-io/open-data-product-standard) — o formato de nível de produto que complementa o ODCS.
- [Open Access Agreement Standard RFC](https://github.com/bitol-io/tsc/blob/main/rfcs/0056-oaas.md) — a proposta para registrar quem pode acessar qual porta, para qual finalidade e por quanto tempo.
- [Consumer-Driven Contracts](https://martinfowler.com/articles/consumerDrivenContracts.html) — a origem, no mundo das APIs, da ideia de contrato orientado pelo consumidor.
### Para ir além
- Versionamento semântico (SemVer) — o esquema de versionamento que define o que conta como mudança que quebra compatibilidade.
- Modos de compatibilidade do schema registry (backward, forward, full) — por que o padrão do registry pode quebrar consumidores.
- Desenvolvimento orientado a especificações — como uma especificação escrita direciona pipelines construídos por agentes.
- Plataformas de produtos de dados — como acordos de acesso aprovados se transformam em acesso a dados provisionado.
- Padrão de quarentena para validação de dados — como reter dados que violam um contrato antes que os consumidores os vejam.

## 🔗 Conceitos
- [Ontologia](/pt-br/concepts/data/ontology.md)
- [Metadados e catálogo de dados](/pt-br/concepts/data/metadata-catalog.md)
- [Governança de dados e qualidade de dados](/pt-br/concepts/data/data-governance-quality.md)
- [Evolução de schema e compatibilidade de dados](/pt-br/concepts/data/schema-evolution.md)
- [Agente de IA](/pt-br/concepts/ai-ml/ai-agent.md)
- [Model Context Protocol (MCP)](/pt-br/concepts/ai-ml/model-context-protocol.md)
- [Integração contínua e entrega contínua (CI/CD)](/pt-br/concepts/software-engineering/ci-cd.md)
- [Desenvolvimento orientado a especificações](/pt-br/concepts/software-engineering/spec-driven-development.md)
- [Versionamento de APIs](/pt-br/concepts/backend-systems/api-versioning.md)
- [Data warehouse, data lake e lakehouse](/pt-br/concepts/data/data-warehouse-lake-lakehouse.md)
- [Gestão de identidade e acesso (IAM)](/pt-br/concepts/security/identity-access-management.md)
- [Controle de versão e revisão de código](/pt-br/concepts/software-engineering/version-control-code-review.md)
- [Raio de impacto](/pt-br/concepts/software-engineering/blast-radius.md)
- [Camada semântica](/pt-br/concepts/data/semantic-layer.md)
