---
type: Article Summary
title: Data Contracts
description: Data contracts apply API design discipline to data, making provider promises explicit, verifiable and versioned
  for people and AI agents.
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
---

## 🎯 Core thesis
Data contracts apply API-design discipline to data, turning a provider's promises about a dataset into a machine-readable, verifiable, versioned description that people, tools and AI agents can rely on.

## 🧭 Why the author wrote it
Companies combine data from many teams to build analytics and agentic AI, and trust in that data becomes the bottleneck. Humans stop to ask the owners, while agents act on whatever they find and can produce confidently wrong results. If the thesis is right, an explicit contract published by the data's provider replaces guessing for both humans and agents, and breaking changes can be caught automatically before consumers are affected.

## Why We Need Data Contracts
The article starts from the observation that discoverable, processable business data has become the cornerstone of a data-driven company. Valuable analytics usually means pulling data from several teams' sources and connecting it meaningfully, and in that process trust in the data becomes a major factor.

### Trust When Combining Data
Trust has two sides. The first is whether the source is trustworthy in quality, reliability and legal terms. The second is whether the recipients of the results will look after the data responsibly. Data contracts answer these questions not once, but continuously, so that trustworthy processing is ensured over time.

### The Alex Scenario
Alex, a data engineer at a multinational insurer, wants to build an application that predicts which customers will buy additional insurance products. The dataset in the warehouse holds most of what is needed, but Alex has questions that the article turns into a checklist.

> 📋 **Checklist — Questions a consumer must answer about a dataset**
> - [ ] Does the dataset have all the information I need and in what form?
> - [ ] Does the data contain the information and have the meaning that I think it does?
> - [ ] Is it connected to other datasets? If so, which?
> - [ ] How fresh and complete is the data, and of what quality?
> - [ ] Can I rely on its structure remaining stable so my application won't break in the future?
> - [ ] Am I allowed to process the data for my purpose, for example under the GDPR?
> - [ ] Do I have to apply special precautions, for example for personal data, when processing the data or resharing the results?
> - [ ] With whom may I share the resulting predictions?

## A Simple Example Data Contract
In its simplest form, a data contract is a description of the shape of the data a provider offers, essentially a schema. The article illustrates everything with the Open Data Contract Standard (ODCS), the de facto industry standard governed by the Bitol project at the Linux Foundation, rated *Adopt* in the Thoughtworks Technology Radar.

### Data Contract
A data contract is a structured document that states what a dataset is, what it contains and who stands behind it. The simplest version describes the table, its columns, their types and their sensitivity. In practice such a contract is usually shown to users as a page in a data marketplace rather than as raw YAML. Even this small example already tells Alex whether the data can support the prediction.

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
**What this does:**
- Declares the ODCS version, a stable identifier and a contract version (`1.0.0`) with status `active`, which signal a maintained dataset.
- Describes the `customers` table with a plain-language description, including the scope (policies since 2020-01-01).
- Marks `customer_id` as the primary key, so consumers know the join key.
- Gives `customer_name` a business name, a physical type, an example and a `restricted` classification, so sensitivity is visible before access.

### Quality Rules and Service Levels
Alex still does not know when the data was last updated or whether the fields are reliably filled. ODCS covers this with quality rules, which state checkable promises about the data, and service levels, which describe runtime behaviour over time.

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
**What this does:**
- The `quality` block attaches an SQL check to `customer_name`: the share of empty or blank names must stay below `0.01` (1%).
- The query counts NULL and whitespace-only names as empty, so the rule catches both kinds of missing value.
- `slaProperties` promises freshness of 24 hours, measured against `customers.last_updated_at`.
- The `active` status and `1.0.0` version say the dataset is maintained, while these rules make processing reliable. The article adds that trust only arrives when the guarantees are verified automatically.

## What Does This Mean for AI Agents?
### Agents Treat Every Value as Truth
A human who distrusts data hesitates or asks its owner. An agent does neither. The article quotes Pramod Sadalage and Prem Chandrasekaran: agents treat every value as truth. Where a lack of trust slows humans down, it makes agents produce confidently wrong results, and humans then stop trusting agents to work with data on their own.

### The Trust Loop and Explicit Metadata
Data contracts break this loop by giving agents the metadata they would otherwise have to guess. An agent has Alex's questions on every task and nobody to ask. A contract answers them in four ways: publication to a searchable marketplace makes data discoverable; schema and semantics explain how to query and join it; quality rules and service levels indicate how far to trust results; and terms of use state what is allowed. This is why agentic use cases, from chatting with data to generating pipelines, are becoming a main reason to adopt contracts.

## What's in a Data Contract
Before the individual sections, the article defines what characterises a data contract. It is a six-part concept.

### The Six Properties of a Data Contract
- **Machine-readable.** It is a structured document, typically YAML, that tools, pipelines and agents can parse and act on without translation.
- **Verifiable.** Its promises are concrete enough to be checked. "Less than 1% empty names" is an assertion tooling can pass or fail.
- **Versioned.** It evolves under a clear scheme, so consumers can tell a harmless change from a breaking one.
- **Provider-driven.** The producer publishes it one-sidedly and owns the promises, which places responsibility where the knowledge and the ability to keep promises sit.
- **Consumer-oriented.** Although the provider writes it, it captures what a consumer needs to decide whether the data fits and to rely on it over time.
- **The source of truth for metadata.** Catalogs, marketplaces, documentation and agents draw from it instead of keeping divergent copies.

## Open Data Contract Standard
ODCS defines a standardised YAML format for contracts and is part of the Bitol project, a graduate project of the Linux Foundation within a family of metadata standards. Its specification is public on GitHub, with over 1000 stars, and includes a JSON schema for validating compliance. The article uses ODCS 3.2, the latest version at the time of writing. Figure 1 in the article shows the sections of ODCS v3.2, and an interactive walkthrough is on datacontract.com.

### Fundamentals
Every contract starts with its fundamentals: the standard version, a unique identifier, a name, the contract version and the status. Together these identify the contract and enable versioning and lifecycle management.

```yaml
apiVersion: "v3.2.0"
kind: "DataContract"
id: "customers"
name: "Customers"
version: "1.0.0"
status: "active"
```
**What this does:**
- `apiVersion` pins the version of the standard the file follows, so tools know which rules apply.
- `id` stays stable across versions, which lets the contract be tracked over time.
- `version` is the contract's own version, used for breaking-change detection.
- `status` carries the lifecycle state that consumers read to judge whether the contract is binding.

## Schema and Data Quality
### Schema
The schema defines the structure and semantics of the data. Here it is a table with columns, but the same structure describes Kafka messages, files in an object store or an API payload. Each column carries technical detail, business semantics and governance attributes. Relationships such as foreign keys can also be declared between columns and tables.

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
**What this does:**
- Separates the logical type (`string`, `integer`, `date`) from the physical type (`VARCHAR(100)`, `TIMESTAMP`), so semantics and storage are described separately.
- `tags: pii:true` and `classification` mark personal data, which later drives masking and access policies.
- `annual_premium` records that amounts are stored in cents, a company convention that prevents misreading money values.
- `minimum: 0` expresses a domain constraint directly in the schema.
- `last_updated_at` has a description, which lets the freshness SLA reference it.

### Data Quality Rules
Quality rules make expectations checkable. The article shows three kinds: a row-count threshold, a custom SQL check and a library metric.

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
**What this does:**
- The table-level rule requires more than 100,000 rows, an absolute threshold that catches truncated loads.
- The SQL rule on `customer_name` expresses a relative threshold: at most 1% empty names.
- The library rule counts values outside the list `active`, `lapsed`, `cancelled` and requires zero of them.
- Each rule has a description, so a failing check can be explained to the owner in plain words.

## Ownership and Support Channels
### Team and Support
Ownership is central. The team block names who owns and maintains the contract, with members and roles, and the support block says how consumers reach the owners. The article argues that this reachable responsibility is critical for building trust in data.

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
**What this does:**
- `team` names the group and its members, with `Owner` as the accountable role.
- `support` gives a concrete channel, here a Slack channel, so consumers can ask questions or report broken promises.
- The URL points to the channel itself, which makes the support path one click away for a consumer.

## Terms of Use and SLAs
### Terms of Use
Terms of use tell consumers what they can and cannot do with the data. The standard lets a provider state the purpose, usage guidelines and limitations, and link to external policies such as privacy policies or licence agreements.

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
**What this does:**
- `purpose` and `usage` describe the intended use, which a consumer's processing purpose must match.
- `limitations` states an exclusion in plain words: only customers with an active policy.
- `authoritativeDefinitions` links to the GDPR policy, so the governing rule is one click away rather than restated.

### Service Level Agreements
SLAs state guarantees such as freshness, retention or latency in a form that can be measured. The freshness promise is checked against `last_updated_at` each time the contract is tested, and a breach alerts the owning team.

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
**What this does:**
- The `retention` entry promises deletion after 5 years, a measurable commitment that governance can audit.
- The `freshness` entry promises data no older than 24 hours, anchored to a specific column through `element`.
- Each entry has a plain description, so consumers read the promise as well as the machine-checkable value.

## Location of the Data
### Servers
Servers specify where the data physically lives and how to connect to it, without credentials. The standard covers data platforms such as Snowflake, Databricks, BigQuery, Oracle and Postgres, event streams such as Kafka, Kinesis or Pub/Sub, object-store files such as S3, and even CSV files on an SFTP server. A custom server type is the fallback for anything unsupported.

```yaml
servers:
  - server: "production"
    type: "snowflake"
    environment: "prod"
    account: "insurance-corp"
    database: "prod_lifeinsurance"
    schema: "dp_customers_v1"
```
**What this does:**
- `server` and `environment` name the deployment, so test, staging and production can each have their own entry.
- `account`, `database` and `schema` locate the data without any secret, keeping credentials out of the contract.
- The `schema` value here is the physical schema, which is versioned in its name (`dp_customers_v1`).

### Servers for Event Streams
For an event stream the server entry names the cluster and message format, and the schema describes the topic instead of a table.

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
**What this does:**
- `type: "kafka"` and `format: "avro"` tell consumers which broker and serialisation to expect.
- `physicalType: "topic"` shows that the same schema concept covers messages, not only tables.

## Roles & Security
### Roles
Roles describe how consumers get access. Each role names an IAM role on the data platform, such as a Snowflake role, and the access it grants. Providers often define several roles, for example one that includes personal data and one that does not. The contract does not list who holds a role; that is decided per consumer when an access request is approved.

```yaml
roles:
  - role: "customers_reader"
    access: "read"
    description: "Read access to all customer data"
```
**What this does:**
- `role` names the platform role that the data platform will actually grant.
- `access: "read"` states the permission class, so a reader cannot be mistaken for a writer.
- The description explains the scope in human terms for the marketplace page.

## AI Context
### AI Context Block
The AI context is guidance written specifically for AI agents, introduced in ODCS 3.2. It has three parts: `instructions` act like a system prompt for the dataset, `constraints` state what an agent must not do, and `verifiedStatements` pair common business questions with a query the provider has checked, so an agent reuses a correct answer instead of guessing.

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
**What this does:**
- `instructions` tells the agent the unit convention (premiums in cents, divide by 100), a fact a model would otherwise get wrong.
- `constraints` forbids individual-level decisions such as pricing or claims, a boundary the agent must respect.
- `verifiedStatements` supplies a reviewed SQL answer for a common business question, so the agent reuses it.
- The `>` and `|` YAML scalars keep multi-line guidance readable for both people and agents.

## Pricing the Use of Data
### Price
The price can express an internal charge that reflects the value of the data. In practice it is usually left empty or passes on what accessing the data costs on the platform. The article's example is 10 USD per terabyte scanned.

```yaml
price:
  priceAmount: 10
  priceCurrency: "USD"
  priceUnit: "per TB scanned"
```
**What this does:**
- `priceAmount` and `priceCurrency` give the number and unit of the charge (10 USD).
- `priceUnit` gives the billing basis, here per terabyte scanned, which matches how cloud query engines bill.

## Built-in Extensibility
### Custom Properties and Authoritative Definitions
Companies differ, so ODCS has two extension mechanisms. Custom properties, available at every level, carry metadata the standard does not know, such as the legal entity that provides the data or a reference to a platform manifest. Authoritative definitions link the contract, or any element of it, to something defined elsewhere, including other open standards. The article's advice remains: prefer official standard properties and keep custom ones to a minimum.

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
**What this does:**
- `customProperties` holds company-specific metadata (the legal entity), which the standard itself does not define.
- `authoritativeDefinitions` points to the OpenAPI specification of the REST API serving the same data, linking the contract to an existing open standard.
- Vendors use the same custom-property mechanism for extra functionality, which is why the article warns against piling up custom fields.

## Data Contracts in Context
Data contracts rarely stand alone. Three connections matter most: linking columns to a domain model instead of restating their meaning, putting contracts on the ports of data products, and letting the contract serve as the product page that consumers request access from.

## Linking Data Contracts to Ontologies
### Ontology
An [ontology](/concepts/data/ontology.md) is a formal model of the kinds of things in a domain and the relationships between them. The article notes that documenting the semantics of individual datasets is not enough when agents combine sources, so semantics need an overarching [semantic layer](/concepts/data/semantic-layer.md). Ontologies can be described with RDF or OWL, or with the ontology standard in the Apache Ossie project, currently incubating at the Apache Software Foundation.

### Metadata De-duplication
A concept such as Customer ID can be defined once, with its examples, confidentiality and privacy classification. Data contracts then link to that definition and inherit its characteristics instead of restating them. This reduces duplication for the producer.

> ❌ **Anti-pattern — restating meaning per contract:** every contract copies its own description, classification and examples of a shared concept such as Customer ID. **Why people do it:** each team owns its dataset and writes what it knows locally. **Consequence:** the copies drift apart and the same column gets different meanings. **Fix:** define the concept once in the ontology and link each column to it.

### Semantic Consistency and Interoperability
Linking columns to a shared conceptual definition lets a consumer tell whether two similarly named columns mean the same thing, and whether two differently named ones do. This is consistency at the conceptual level, which is what makes a reliable join key, beyond matching primary and foreign keys.

```yaml
schema:
  - name: "customer_360"
    properties:
      - name: "cid"
        authoritativeDefinitions:
          - type: "semantics"
            url: "https://example.com/ns/Customer.id"
```
**What this does:**
- `cid` is a column name that means nothing by itself, so the link does the explaining.
- `authoritativeDefinitions` with `type: "semantics"` points the column at an IRI or URL inside the ontology, mapping the contract into it.
- Two contracts that link to the same URL become joinable on that concept, as Figure 2 in the article illustrates.

## Data Products Build Upon Data Contracts
### Data Products and Ports
Data contracts pair well with data products, which bring product thinking to data and are central to decentralised architectures such as data mesh. Contracts are the interface description language that makes a data product's ports explicit and verifiable. Figure 3 in the article shows one input port and three output ports, each described by a contract, with two output ports offering versions of the same contract.

### Architectural Quantum
> 🔎 Added context: an architectural quantum is a self-contained unit of deployment with its own inputs and outputs. The article uses the term to describe a data product as a unit that carries its code, data and metadata together.

The data product is the whole unit: the code and pipeline that produce the data, the data itself and the metadata describing it. Its input and output ports are ODCS-specified interfaces, so the product is a self-contained unit that can be checked from outside.

### Open Data Product Standard
Since 2025 the Bitol family includes the Open Data Product Standard (ODPS), which builds on ODCS to describe data products. In the example, the ports of the product refer to contracts by `contractId`, and together the ODPS and ODCS files form the data product's metadata.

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
**What this does:**
- `inputPorts` consumes the `kafka_customer_events` contract, so upstream data is also contract-bound.
- `outputPorts` offers three ports; the two PII versions (v1 and v2) run in parallel, showing how a major version is phased in beside the old one.
- The NPII port offers the same customers without personal data, so the product can serve consumers with different permissions.
- The product-level `description` holds shared ownership-related information once, reducing duplication across contracts.

The output-port contracts remain the central element. They hold the provider's promises, and many parties work with them. Figure 4 shows the contract at the centre of four parties: provider, consumer, data governance and the data product platform. The provider publishes it, consumers rely on it, the platform registers, provisions and monitors from it, and governance checks policies on ownership, classification and terms of use against it.

## Data Contracts are the "Product Details Page" in a Data Marketplace
### Access Agreement
Most enterprises have a data marketplace where data becomes shoppable. A data contract gives consumers what they need to decide whether the data fits their purpose. When convinced, a consumer requests access with a processing purpose that matches the contract's terms of use. This request is the counterpart of clicking "buy". It creates an access agreement with three parts: the data contract, the stated processing purpose and the requesting consumer. The agreement becomes effective only when the provider approves it, and only then does the data product platform grant access. Figure 5 shows an agent requesting access, the provider approving, and the agent receiving short-lived access.

### Data Contract Versus Access Agreement
The article warns against confusing the two. A contract is one-sided, published by the provider, and refers to no specific consumer. An access agreement is bilateral and becomes binding only when the provider approves it.

| Aspect | Data contract | Access agreement |
|---|---|---|
| Who creates it | Provider, one-sidedly | Consumer requests, provider approves |
| Consumer named | No | Yes |
| Notion of time | None | Always a start date, optionally an expiry |
| Typical duration | Not applicable | For AI agents, as short as a few minutes |
| Standard status | ODCS, mature | No standard yet; Bitol RFC for an Open Access Agreement Standard (OAAS) proposes recording who may access which output port, for what purpose and for how long |

### Track Record as Trust Signal
A product page shows reviews as well as the maker's description. The equivalent for data is the contract's track record. With test results published to the marketplace, each promise can show how well it was kept, for example freshness met on 29 of the last 30 days, or how long the team typically takes to fix a broken promise. Such trust signals tell a consumer more than the promise alone.

## Working with Data Contracts
Writing a contract is the easy part. Living with it is where teams succeed or fail. The article's advice is to treat a data contract with the same rigour as an API: create it deliberately, keep it next to the code, evolve it without breaking consumers and check it automatically.

## Data-first vs. Contract-first
### Data-first: Putting Existing Data Under Contract
If data is already shared, for example as warehouse tables, the contract makes the provider's promises explicit, ideally as an output port of a data product. The existing structure is represented first, then implicit promises are added iteratively. The open-source Data Contract CLI can convert existing SQL DDL, JSON Schema or Avro Schema into a first draft, which is then enriched.

> ❌ **Anti-pattern — regenerating the contract after a change:** the generated draft is treated as a living artefact and rebuilt whenever the table changes. **Why people do it:** regeneration is quick and keeps the file in sync with the database. **Consequence:** a renamed column silently changes the promise that consumers rely on. **Fix:** once published, the contract is the source of truth; the data must follow it, and a failing contract test exposes the rename as a breaking change.

### Contract-first: Agreeing Before Building
Alternatively, start with a conversation about what should be built and define the contract before any code. The article reports good results with a workshop where the potential provider and the consumers draft the contract together under a facilitator. The draft can live in a whiteboard, a YAML editor, the Data Product Canvas, an ODCS-compliant Excel template that business users work with, or the open-source Data Contract Editor. The contract is refined until all parties agree, and only then is the pipeline implemented to deliver it.

## Its Natural Habitat is a Git Repository
### Repository Layout
A contract belongs in Git next to the data product metadata, the code that produces the data and the CI/CD configuration. The contracts sit in a dedicated subfolder, with the data product YAML at the repository root.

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
**What this does:**
- Places the contracts beside the pipeline code, because the two usually change together.
- Keeps the data product file at the root, as the entry point that references the contracts.
- Puts the `.gitlab-ci.yml` pipeline in the same repository, so checks run on every change.

> ❌ **Anti-pattern — contracts far from the pipeline:** contracts are stored in a separate wiki or governance repository away from the code that produces the data. **Why people do it:** governance teams want one central catalogue. **Consequence:** the contract and the pipeline drift apart, and changes to one are not reviewed against the other. **Fix:** keep the contract with the code; the article's rule is that things that change together belong together.

### Naming and Environments
The filename starts with the human-readable contract ID, which names the dataset (`customers_pii` or `customers_npii`) and the technology (`snowflake`), followed by the major version (`v1` or `v2`). The major version is in the filename but not the ID, so the same ID can live side by side across major versions. Environments such as test, staging and production are encoded as separate server entries within the contract.

## The Story of Versioning and Breaking Changes
### Semantic Versioning for Contracts
One of the main goals of contracts is to find breaking changes before consumers are affected. Contracts follow SemVer, which the article maps onto three change types:
- Major version change: a breaking change, such as removing or renaming a column.
- Minor version change: a non-breaking change, such as adding a column.
- Patch version change: a small change, such as fixing a typo or updating support channels.

> 🔎 Added context: SemVer numbers versions as MAJOR.MINOR.PATCH; a higher number in a position means the change at that level is incompatible or additive, and lower positions reset to zero.

A major, breaking change is published as a new major version alongside a new dataset. This allows phasing the new version in next to the old one, and phasing the old one out after a grace period.

### Lifecycle Status
The status field signals the lifecycle during that grace period. A contract typically begins as `draft`, phasing in while in development, and becomes `active` once its promises are binding. Phasing out means marking it `deprecated` and then `retired`. When contracts belong to a data product, this lifecycle often follows the product's release process, with each major version offered as its own output port running in parallel.

### Schema Registry Compatibility
For event streams this maps onto the compatibility modes of a schema registry. A minor version must be forward compatible, so existing consumers keep reading new events with their current schema, and ideally fully compatible, so new consumers can replay old events. Anything the registry would reject is a major version, published as a new topic.

> ❌ **Anti-pattern — trusting the registry default:** the registry is left on backward compatibility. **Why people do it:** it is the default. **Consequence:** backward compatibility permits deleting a field, which is exactly the change that breaks existing consumers. **Fix:** choose a compatibility mode that protects consumers, and treat anything the registry rejects as a new major version.

## Automate All The Things
### Automation as the Source of Value
A contract that nobody checks is a paper tiger. Its promises are worth no more than a wiki page, and the first broken promise a consumer finds destroys their trust. The real value comes from automation. The article lists what it enables:
- Generate HTML documentation and make it centrally available in the intranet.
- Publish to metadata repositories such as data product marketplaces or data catalogs.
- Test the data in the test environment against the contract in the CI/CD pipeline of each pull request, and prevent a merge on failure.
- Test production data against the contract every day, and inform the owner and downstream consumers when promises break.
- Generate the SQL DDL for the tables, making them contract-compliant by design.
- Derive masking and access policies from the contract, for example masking every column tagged `pii:true` for roles without access to personal data.
- Generate the SQL query for a tolerant consumer, which selects named columns instead of using select-star.
- Compare a new contract version with its old one in a pull request, and fail if a breaking change appears in a minor or patch update.
- Validate new data before it reaches consumers, and hold back data that violates the contract, as in the quarantine pattern.

> ❌ **Anti-pattern — the unchecked contract:** the contract is written, published and never tested against data. **Why people do it:** writing is visible work and testing is not. **Consequence:** the promises go stale, and the first consumer to find a broken promise loses trust. **Fix:** wire the contract into CI/CD and nightly production tests from the start.

### Data Contract CLI
The open-source Data Contract CLI, with over 1 million downloads per month, understands ODCS natively and covers the automation tasks above. It is rated *Trial* in the Thoughtworks Technology Radar (November 2025) and is especially useful for validating data against a contract, detecting breaking changes and operating governance through CI/CD.

## Data Contracts Belong in Your CI/CD Pipeline
### Pipeline Stages
Every commit is checked before it ships. The Data Contract CLI provides a command for each stage: `datacontract lint` validates the contract, `datacontract breaking` catches breaking changes against the previous version, and `datacontract ci` tests the data against the contract in each environment. Only when all stages pass does the pipeline deploy to production and publish the contract to the marketplace with `datacontract publish`. Figure 6 in the article shows this flow.

### Continuous Verification in Production
A second, scheduled pipeline keeps watch after deployment. It runs `datacontract test --server prod` on a cron schedule and publishes the results, informing data providers and affected consumers the moment a promise breaks.

## The Costs and Benefits of Data Contracts
Data contracts pay back in trust and automation, but they are not free, and they are not worth writing for every dataset. Agents amplify both sides of this trade-off.

## The Benefits
### Continuous Quality Monitoring
When much of an enterprise's analytical data is described by contracts, data can be tested automatically against its promises and monitored continuously. When quality falls below a promised threshold, counter-actions can be triggered automatically.

### Detecting Breaking Changes
Because consumers' expectations are written down, changes that break them can be detected automatically, for instance to stop a deployment in CI/CD. Breaking changes stop propagating through pipelines into downstream services, which makes the whole system more robust. Overall, contracts shift ownership towards providers, which builds trust between providers and consumers, between business and IT, and increasingly between humans and the agents working for them.

### Why Agents Amplify the Benefits
An agent reads the contract literally and acts on it at machine speed. A contract tells an agent the schema to query the data correctly, the semantics to combine it with other datasets, the quality guarantees to trust it and the terms of use that say what it may do. Two capabilities become practical this way: generating a data pipeline and chatting with your data.

## Generate Your Data Pipeline
### Spec-Driven Development
Data contracts enable [spec-driven development](/concepts/software-engineering/spec-driven-development.md), in which a written specification drives how agents build software. The contract is the core of the specification. Fed into a coding agent, alongside a plugin of skills that describe how pipelines are built in the company, the agent can generate almost the entire pipeline. The contract can then test the generated data, providing a feedback loop that steers the agent in the right direction. Figure 7 shows a coding agent generating a pipeline from the contract, skills and the data marketplace.

## Chat With Your Data
### The Hard Part of Chat With Data
Business users want quick answers to questions such as why revenue rose this quarter. The hard part is not generating SQL but generating the correct SQL. An agent facing hundreds of tables and thousands of columns must guess column semantics and join logic, and it must also know whether it is allowed to answer with this data at all.

### Discovery and Context Through Contracts
> 🔎 Added context: the Model Context Protocol is an open protocol that lets AI applications connect to external tools and data sources through standard servers.

Before an agent can query data correctly, it has to find it. Published to a marketplace that agents can search, for example through MCP, contracts make data discoverable. Once found, the contract stops the guessing: it explains column meaning, supplies the semantic links that let datasets join correctly, and states the terms of use. With that, chat with your data becomes something you can rely on.

## The Cost
### The Cost of Writing and Owning Contracts
Contracts take time to write and maintain, and their owners must keep the promises. Agents raise the stakes: an agent acts on an outdated contract just as confidently as on a correct one.

> ❌ **Anti-pattern — contracts for all data:** every dataset in the company receives a contract. **Why people do it:** it looks thorough. **Consequence:** the effort is spread thin and most contracts describe data nobody shares. **Fix:** focus on the interfaces where one team shares data with another, ideally through data products.

### Start Where It Hurts
The article advises against rolling out contracts all at once, which feels like bureaucracy when a contract does not solve a real problem. Start where it hurts: data quality issues, broken pipelines or heavy miscommunication. When a new use case is built, specify its interfaces with contracts from the start.

### Cultural Change and Ownership
Introducing contracts changes culture towards owning data with explicit, verifiable promises. The standard and tooling help, but teams must learn that ownership means being responsible when something breaks. Making things explicit can reveal missing ownership, which the organisation must fix first. Providers are usually measured on shipping features, so a contract can feel like friction with little payoff. The article suggests platform templates that make contracts and tests cheap, workshops with consumers to agree on the service levels they need, showing each product's reliability in the marketplace so good ownership is noticed, and a clear owner for the alert when a promise breaks. The article's conclusion is that the cost is real but the payoff in trust, automation and agent empowerment comes sooner when introduced with care.

## Why Data Contracts Will Be Everywhere
The article expects data contracts to become for data what OpenAPI is for REST APIs today, for three reasons: agents make it worthwhile to write them well, consumers will start writing their own, and an open standard keeps them portable. ODCS already has a de facto industry standard status, open-source tooling and Linux Foundation governance.

## In the Age of Agents, the Incentive Points the Right Way
### Neglected Prose Fields
Schema and quality rules get filled in carefully, but prose fields such as business names, descriptions and terms of use do not, because only humans read them. Agents change this, because they take prose at its word and act on it. A vague description leads to the wrong pipeline, a missing terms-of-use clause leads to misuse, and an ambiguous purpose leads to a confidently wrong answer. ODCS 3.2 responded by adding the AI context block.

> ❌ **Anti-pattern — the neglected half of the contract:** prose fields are left vague or empty because only people read them. **Why people do it:** the effort goes into the machine-checkable parts. **Consequence:** agents act on the vague text with real consequences. **Fix:** write prose fields with the same rigour as the schema, and treat an agent's wrong answer as a signal to fix the metadata.

### The Forcing Function
Metadata used to be a chore done for others, so it languished at the bottom of the backlog. Now it pays back: ask a question, see a wrong answer, fix the description or terms of use, ask again. The article calls this the forcing function that makes writing the whole contract well worthwhile in the age of agents.

## Consumer-Driven Data Contracts Add the Missing Perspective
### Consumer-Driven Contracts
So far the contract has been provider-driven, so consumers can trust the data. Trust must also run the other way, for example when sharing sensitive data, which is what terms of use are for. Applying consumer-driven contracts to data, a consumer publishes its own contract stating its promises and expectations in the same ODCS structure. Only the direction changes: a provider's schema definition states a promise, while a consumer's equivalent states an expectation.

> 🔎 Added context: in consumer-driven contract testing, as used for APIs, each consumer records the expectations it has of a provider, and the provider runs those expectations as tests in its own build, so breaking a consumer is caught before release.

### Contract-First From the Consumer Side
A consumer can specify the data it needs without knowing who provides it, and the specification finds matching data. This becomes powerful when an [AI agent](/concepts/ai-ml/ai-agent.md) performs the search. Consumer contracts also show which data is actually used compared with what access was granted, which helps providers optimise their service and automate governance.

## Open Standards Enable Metadata Sovereignty
### Metadata as the Strategic Map
Metadata is small in volume but strategically central. It is the map to all valuable data and the foundation that every catalogue, quality check, lineage tool and AI agent builds on. Large vendors give metadata tools away for free because once metadata lives in their proprietary format, everything that reads it is locked in. Since metadata is tiny, there is no storage or cost reason to keep it proprietary; doing so is purely a play for control.

### Open Standards as the Defence
An open standard keeps metadata portable, lets teams combine best-of-breed tools from different vendors and places the format under vendor-neutral governance. ODCS lives at the Linux Foundation, so no single company can change the rules. Pioneers built custom formats from scratch, while recent adopters build on ODCS at a fraction of the effort. The article notes that as agents become the main consumers of metadata, whoever controls its format controls access to enterprise data. OpenAPI already shows the alternative for operational systems, and ODCS brings the same to data.

> 📋 **Checklist — Lock-in test**
> - [ ] Can you export all your contracts as plain files into git and rebuild your catalog elsewhere from them alone?

## Acknowledgments
The authors thank twenty named reviewers for their contributions. They disclose that AI tools assisted with brainstorming ideas, creating outlines and reviewing drafts to polish language and improve clarity.

## Significant Revisions
Published on 18 November 2026.

## 🧠 Mental models
### Contract as Single Source of Truth
**The model:** one published contract is the authoritative description of a dataset, and catalogues, marketplaces, documentation and agents all draw from it instead of keeping their own copies.
**How to apply it:** store the contract in git, generate documentation and catalogue entries from it, and make every tool read it rather than maintaining a parallel description.

### Provider Promises, Consumer Fit
**The model:** the provider publishes promises one-sidedly, and the consumer decides whether those promises fit their purpose.
**How to apply it:** write the contract for a consumer who must answer the eight checklist questions, and make the terms of use and purpose specific enough to decide with.

### Contract Versus Access Agreement
**The model:** a contract is a one-sided promise with no named consumer and no time; an access agreement is bilateral and binds only after the provider approves it.
**How to apply it:** keep the two separate in design, so the marketplace lists promises while access is granted per consumer, per purpose, for a bounded period.

### Breaking Versus Non-Breaking Change
**The model:** removing or renaming a column is a major change; adding a column is a minor change; fixing a typo is a patch.
**How to apply it:** let the contract-compare step in pull requests fail any change that is breaking but labelled as minor or patch.

### Things That Change Together Belong Together
**The model:** a contract typically has to change together with the pipeline that produces its data.
**How to apply it:** store the contract, the pipeline and the CI/CD configuration in one repository.

### Verify or It Is Paper
**The model:** a promise that is not tested is worth no more than a wiki page.
**How to apply it:** run the contract against test data in CI and against production data on a schedule, and name the owner of each alert.

## 🔑 Key takeaways
- A data contract is a machine-readable, verifiable, versioned description of a dataset, written in ODCS YAML, that the provider publishes and owns.
- Agents treat every value as truth, so missing metadata turns into confidently wrong results; contracts supply the schema, semantics, quality guarantees and terms of use that agents would otherwise guess.
- Contracts are verified by automation: lint, breaking-change detection and data tests run in CI/CD on every commit, and production is tested on a schedule.
- Breaking changes are major versions published as new datasets alongside the old ones, with lifecycle status showing the phase-in and phase-out.
- Contracts become useful with explicit ownership, support channels and track records, not only with schemas.
- Contracts should cover interfaces between teams, be introduced where they solve a real problem, and be stored in git next to the pipeline.
- Open standards keep metadata sovereign, because metadata is small and locking it into proprietary formats only buys control for vendors.

## 🏛️ For Kenji
*This is your interpretation, not the author's.* In an architect's work, data contracts are the interface definitions for data products, so they belong in the same review and versioning discipline as APIs, and they connect directly to your AI governance background through terms of use, AI context and access agreements. The question it raises: which of your organisation's cross-team data interfaces would you put under contract first, and who would own the alert when a promise breaks?

## 📚 Reading plan
### From the article
- [Open Data Contract Standard](https://bitol-io.github.io/open-data-contract-standard) — the specification and its sections, the core reference for every example here.
- [Making Your Data Ready for Agentic AI](https://martinfowler.com/articles/making-data-ready-for-agentic-ai.html#AgentsTreatEveryValueAsTruth) — the companion argument on why agents treat every value as truth and what they need from data.
- [Designing Data Products](https://martinfowler.com/articles/designing-data-products.html) — the product thinking behind ports and data products.
- [Data Mesh Principles](https://martinfowler.com/articles/data-mesh-principles.html) — the decentralised architecture in which contracts sit between domains.
- [Data Contract CLI](https://cli.datacontract.com/) — the tool that turns contracts into tests, breaking-change checks and CI/CD stages.
- [Open Data Product Standard](https://github.com/bitol-io/open-data-product-standard) — the product-level companion format to ODCS.
- [Open Access Agreement Standard RFC](https://github.com/bitol-io/tsc/blob/main/rfcs/0056-oaas.md) — the proposal for recording who may access which port, for what purpose and for how long.
- [Consumer-Driven Contracts](https://martinfowler.com/articles/consumerDrivenContracts.html) — the API-world origin of the consumer-side idea.
### To go further
- Semantic versioning (SemVer) — the versioning scheme that defines what counts as a breaking change.
- Schema registry compatibility modes (backward, forward, full) — why the registry default can break consumers.
- Spec-driven development — how a written specification drives agent-built pipelines.
- Data product platforms — how approved access agreements are turned into provisioned data access.
- Quarantine pattern for data validation — how to hold back data that violates a contract before consumers see it.

## 🔗 Concepts
- [Ontology](/concepts/data/ontology.md)
- [Metadata and data catalog](/concepts/data/metadata-catalog.md)
- [Data governance and data quality](/concepts/data/data-governance-quality.md)
- [Schema evolution and data compatibility](/concepts/data/schema-evolution.md)
- [AI agent](/concepts/ai-ml/ai-agent.md)
- [Model Context Protocol (MCP)](/concepts/ai-ml/model-context-protocol.md)
- [Continuous integration and continuous delivery (CI/CD)](/concepts/software-engineering/ci-cd.md)
- [Spec-driven development](/concepts/software-engineering/spec-driven-development.md)
- [API versioning](/concepts/backend-systems/api-versioning.md)
- [Data warehouse, data lake and lakehouse](/concepts/data/data-warehouse-lake-lakehouse.md)
- [Identity and access management (IAM)](/concepts/security/identity-access-management.md)
- [Version control and code review](/concepts/software-engineering/version-control-code-review.md)
- [Blast radius](/concepts/software-engineering/blast-radius.md)
- [Semantic layer](/concepts/data/semantic-layer.md)
