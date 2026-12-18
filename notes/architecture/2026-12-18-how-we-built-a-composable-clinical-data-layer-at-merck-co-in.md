---
type: Article Summary
title: How we built a composable clinical data layer at Merck & Co., Inc.
description: Composable clinical data layers separate reusable capabilities from specifications, letting Merck automate SDTM
  datasets and database lock.
resource: https://aws.amazon.com/blogs/architecture/how-we-built-a-composable-clinical-data-layer-at-merck-co-inc/
tags:
- architecture
- software-architecture
- software-architecture
- serverless
- coupling-cohesion
- metadata-catalog
- schema-evolution
- data-governance-quality
- least-privilege
- identity-access-management
- durable-execution
- human-in-the-loop
- semantic-search
- observability
- object-storage
- message-queue
- event-driven-architecture
- api-design
- composable-architecture
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-18T06:47:00-03:00'
sources:
- resource: https://aws.amazon.com/blogs/architecture/how-we-built-a-composable-clinical-data-layer-at-merck-co-inc/
  title: How we built a composable clinical data layer at Merck & Co., Inc.
  author: AWS Architecture Blog
status: stable
source_url: https://aws.amazon.com/blogs/architecture/how-we-built-a-composable-clinical-data-layer-at-merck-co-inc/
source: AWS Architecture
source_type: blog
published: '2026-12-17'
domain: architecture
subdomain: software-architecture
concepts:
- software-architecture
- serverless
- coupling-cohesion
- metadata-catalog
- schema-evolution
- data-governance-quality
- least-privilege
- identity-access-management
- durable-execution
- human-in-the-loop
- semantic-search
- observability
- object-storage
- message-queue
- event-driven-architecture
- api-design
- composable-architecture
selected_by: architecture
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/43abaf74172d818fa5c0f19d8e714392
---

## 🎯 Core thesis
Reuse in clinical data processing depends on separating what a capability does from where and how it is used, so that independently managed capabilities can be composed into study-specific workflows through versioned specifications and metadata.

## 🧭 Why the author wrote it
Clinical trial data pipelines run thousands of operations, and when they are built as one application, every new capability is coupled to the release process and every new study combination becomes a code change. Merck and AWS Professional Services built the Clinical Data Layer (CDL) to make each capability an independent unit with its own metadata, composed through specifications. If the thesis holds, new studies are configured rather than engineered, and the post shows this in production through the integration of the SDTM engine with database lock.

## Use case
A clinical trial data transformation pipeline runs thousands of data operations, from narrow ones such as date formatting to domain transformations, medical coding, masking and study-specific logic. Treated as a single application, capability development couples to the software release process, and reuse suffers because developers cannot discover what already exists or trust its contract.

Each study needs a different combination of capabilities. Hard-coding those combinations makes every new workflow an engineering change. The authors therefore designed CDL around one principle: build processing logic as independently managed capabilities, then compose them into workflows through specifications.

> 🔎 Added context: The article refers to Figures 1 to 3 and Table 1, but the extracted text contains only their captions and not the diagram images or the table rows, so this note works from the prose.

### Reuse and release coupling
When every operation lives inside one application, a fix or addition to one operation must travel through the same release train as everything else. The article's point is that the cost is not only deployment friction. Developers who cannot discover existing operations, or who cannot trust their contracts, rebuild them, so the same logic exists in several places.

> ❌ **Anti-pattern — Single-application capability bundle:** all clinical operations are packaged and released as one application. **Why people do it:** the article does not say; a single codebase is the simplest starting point. **Consequence:** capability development is coupled to the release process and reuse suffers. **Fix:** package each reusable operation as an independently deployed capability with a stable contract.

### Electronic data capture (EDC)
EDC systems are where clinical data originates during a study. The article uses them as the upstream source: data flows from EDC into the clinical data platform, where CDL's services take over. Each stage of that flow is an independently deployed CDL service, so the source system is decoupled from the transformations that follow.

### Medical coding
Verbatim terms, such as "Tylenol" or "headache", are coded against dictionaries such as MedDRA and WHODrug. High-confidence matches are coded automatically, and the rest go to human review. This is the first standardisation step in the flow, and it is the use case on which CDL was first built.

> 🔎 Added context: MedDRA and WHODrug are standard medical dictionaries that give every reported term one standard code, so that data from different studies can be compared.

### Study Data Tabulation Model (SDTM)
SDTM is the tabulation format that regulators require for submitted clinical data. Coded data is transformed into SDTM domains, which are the standard tables a submission contains. In CDL, this transformation is the SDTM engine, which resolves a specification against the capability registry and runs it.

### Database lock
At each analysis milestone, database lock freezes a verified snapshot of the data for analysis. Once locked, the data is the basis for the analysis, so the process that produces the lock must be controlled, sequenced and auditable.

> 🔎 Added context: Database lock is the point where a study's data is declared final for analysis; after it, changes go through formal control rather than routine editing.

### Masking policies
Masking policies govern which roles may see sensitive data, such as treatment assignments. In a blinded study, showing the wrong role the treatment assignment would expose the blind, so masking is a control that must hold at every stage where data is visible.

## Solution overview
CDL separates capability implementation, discovery, workflow composition and runtime across four services, each described in Table 1. Each service lives in its own AWS account and sits on shared foundations: an identity plane on Amazon Cognito, common audit-trail and data-access libraries, and one web portal. The separation of concerns is the architecture; each concern can change without the others.

Clinical workloads are spiky and study-driven, so the team chose a serverless orchestration layer. Managed services let the team focus on clinical logic rather than infrastructure. The article lays out the service roles in the sentences below.

### Serverless orchestration
Serverless means the provider runs the servers and scales them, and the team only deploys code and configures services. The article uses it because study workloads arrive in bursts tied to milestones, not as a steady load.

### AWS Lambda as the capability boundary
Lambda runs each capability. When data volume exceeds Lambda's limits, the same packaged code runs on AWS Fargate, so the capability's code does not change when its runtime does.

> 🔎 Added context: AWS Fargate runs containers without the team managing the underlying servers. It is an alternative runtime for the same code when Lambda's limits are too tight.

### AWS Step Functions for orchestration
Step Functions is a managed workflow service that runs state machines. The article says composition is its native model: state machines are composed from specifications and can be nested for parallelism. The task-token callback pattern lets a workflow pause until an external actor responds.

> 🔎 Added context: With a task token, a Step Functions workflow hands a token to an external system and suspends. The external system later sends the token back to resume the workflow, which is how the article's human checkpoints work.

### Data services: DynamoDB, S3, EventBridge, SQS and OpenSearch
Amazon DynamoDB holds the metadata that drives solution behaviour: specification drafts, workflow templates, task state and audit records. Amazon S3 is the contract surface for versioned specifications and capability metadata, replicated across accounts for promotion. Amazon EventBridge turns object events into actions, Amazon SQS buffers the traceability streams, and Amazon OpenSearch Service serves discovery and traceability queries.

> 🔎 Added context: DynamoDB is a managed NoSQL database, S3 is object storage, EventBridge is an event bus, SQS is a managed message queue, and OpenSearch is a search and analytics engine.

### API contract: AWS AppSync and IAM
AWS AppSync provides a typed GraphQL contract at every boundary. Users are authorised through Amazon Cognito, and cross-account service callers are authorised through AWS Identity and Access Management (IAM). The result is that each boundary has an explicit, typed contract that both sides can rely on.

Figure 2 shows the solution as one numbered flow. Users author and publish specifications (steps 1 and 2). Promotion triggers the engine, which runs capabilities and records traceability (steps 3 and 4). Database lock integrates cross-account, registers stages for masking and releases them to the clinical data platform (steps 5 to 7).

## Design principles
Five design principles shaped CDL, each addressing one of the concerns in Table 1.

## 1. Package clinical transformations as independent capabilities
Each capability is implemented as an AWS Lambda function. In the article, a capability is a reusable clinical operation, and a function is the Lambda function that implements it. Each capability owns a defined processing responsibility rather than a whole workflow, so teams develop, test and release independently.

### Backward-compatible versions
Two packaging details proved important. New versions are designed not to invalidate their predecessors: a workflow configured against version 1 of a function should keep producing the same results after version 2 ships. The capability contract, meaning its metadata, stays stable across workflow runs and infrastructure instances.

## 2. Make capabilities discoverable through metadata
A reusable function is valuable only if study teams can discover and understand it. Each capability therefore carries metadata describing its contract and deployment.

### Static and dynamic metadata
Static metadata describes what the capability does: its inputs and outputs, valid source and target domains, reference data and study-specific permission boundaries. Dynamic metadata identifies the deployed AWS resource, such as the Lambda function ARN for each environment. Uploading a capability's metadata to S3 indexes it into OpenSearch automatically.

### Self-service extension
The same model supports custom functions. A study team writes a derivation against the same contract, packages it as a Lambda layer and registers it in the catalogue, scoped to its own studies. The study team owns the logic, and the solution owns deployment, runtime and traceability.

## 3. Separate workflow definition from capability implementation
A capability describes how an operation is implemented. A workflow specification describes the sequence and inputs on which the operations run. The specification is a declarative, versioned record of intent: it captures what should happen, not how. The specifications are stored as versioned JSON in S3 for long-term auditability, and one capability can serve many workflows without carrying any orchestration logic.

### Specifications as data
Because specifications are data, the system can compare, score and reuse them programmatically. A scheduled process compares a study's source variables with production specifications from other studies, scores similarity and surfaces the closest matches in the authoring interface. Users import proven mappings and adjust the differences.

## 4. Compose specification into a runnable workflow
The composer turns a specification into a runnable workflow. It validates the specification, resolves the referenced capabilities against the capability registry and compiles the workflow intent into Step Functions state machines. The article frames this as three layers: the authoring tool and specification form the intent layer, the composer and registry form the composition layer, and the Lambda capabilities form the processing layer (Figure 3).

### Intent, composition and processing layers
Separating these layers means a change to what a study needs is a change to intent, a change to how an operation works is a change to processing, and neither requires editing the other. The composer is the only place that joins them.

### Task-token callbacks for human judgement
The team uses the task-token callback pattern to compose steps that need human judgement into the same state machines, such as confirming prerequisite data or reviewing data-quality results. The workflow suspends until the responsible role acts in the web interface, then resumes.

> 🔎 Added context: The task-token pattern is described in the Step Functions section above. It is what makes a human review look like any other step in the workflow definition.

## 5. Connect execution to clinical context
Each Step Functions execution ARN anchors a processing record carrying the study ID, specification ID, timestamps and status. A traceability decorator records every capability invocation: the function, its version and its version-stamped inputs and outputs. These records flow through SQS into OpenSearch, where one run ID correlates every invocation with its workflow run. Human decisions write to the same audit trail, so an auditor's question of "what produced this value, from what inputs, approved by whom?" becomes a programmatic query.

## Composition in practice
Here is how these principles played out at scale.

## Standardized datasets inside database lock
The clearest illustration is the integration of the SDTM engine with the database lock service. Before CDL, SDTM datasets were produced through double programming, and database lock was coordinated through manual handoffs.

> 🔎 Added context: Double programming means two programmers independently write the same output and the results are compared, which is a common way to verify submission datasets.

> ❌ **Anti-pattern — Coordination by manual handoff:** lock steps are passed between people by hand, outside any system. **Why people do it:** the article does not say; it is how such processes are often first run. **Consequence:** the lock process is slow, hard to repeat and has no single audit trail. **Fix:** model human steps as first-class workflow steps that are suspended, assigned to roles and audited like any function invocation.

### Specification authoring and promotion
An SDTM programmer authors a mapping specification in the web-based authoring tool, selecting registry capabilities such as direct moves, controlled-terminology lookups or study-day derivations. The similarity-scoring service suggests proven mappings to start from. The finished specification is promoted to production as a versioned, immutable JSON artifact.

### Lock workflows defined by metadata
At a lock milestone, the trial data manager starts a database lock workflow. The workflow is defined by metadata records, so a new lock variant is configuration rather than code. It sequences automated and human steps: importing reference files, snapshotting coded study data, confirming protocol deviation data and running data-quality checks.

### Cross-service integration under scoped roles
At the SDTM step, the lock service calls the SDTM transformation service. The two services run independently and integrate through AWS AppSync GraphQL operations, under least-privilege, scoped, cross-account IAM roles. The lock workflow retrieves the study's promoted specifications and lets the programmer select one. It then invokes the engine with a Step Functions task token. The engine resolves the specification against the registry, runs the transformations with full traceability and writes the datasets back. It then calls back with the token, resuming the suspended workflow.

> 🔎 Added context: Least privilege means each identity has only the access its task needs. A scoped cross-account role grants that access across AWS accounts, limited to the specific operations.

### Masking before access, and the unblinding check
The datasets are registered with the data governance layer so masking policies apply before anyone can access them. An unblinding verification then checks for any exposure of blinded data, and the trial data manager releases the stage. Transformations and decisions are recorded in a single audit trail.

## Solution growth
CDL began as a proof of concept on one bounded problem, medical coding. The article explains that this use case was well defined and measurable, and that it exercised every ingredient the solution would later need, including a human workflow for cases that automation cannot resolve. The proof of concept used machine learning capabilities in Amazon Bedrock to match verbatim terms to dictionary entries by semantic similarity.

On a dictionary of 274,215 MedDRA terms, the proof of concept improved encoding accuracy from 76.7 percent to 99.5 percent during internal test runs in a non-production environment.

Adoption at scale then taught the team its own lessons. Four adjustments stood out.

### Access controls through directory groups
Directory groups were created per study, stage and audience (masked and unmasked). They multiplied with every lock stage and approached directory design limits at a scale of hundreds of studies. The team re-architected the entitlement process so that it no longer grows linearly.

> ❌ **Anti-pattern — Linear access-group growth:** one directory group for every study, stage and audience combination. **Why people do it:** the article does not say; it is the natural extension of the existing model. **Consequence:** the group count approaches directory limits at hundreds of studies. **Fix:** re-architect entitlement so that access does not grow linearly with each combination.

### Policy-based masking on dynamically generated schemas
Masking policies work well over durable schemas. Lock workflows, however, continuously generate user-initiated snapshots whose policies and schemas keep changing mid-lifecycle. The team now reconciles desired policy state against applied policy state and treats "policy applied" as a state to verify continuously before a workflow proceeds.

### Keep workflows purpose-built, even when they share a template
Decoupled lock variants let the team add tasks, such as data conformity checks, or run parallel workflows for the same study without regression-testing the rest. The article acknowledges that generalising into one configurable workflow is tempting at scale, but says purpose-built workflows proved more resilient.

> ❌ **Anti-pattern — One configurable workflow for every variant:** all lock variants are folded into a single parameterised workflow. **Why people do it:** it looks like less duplication at scale. **Consequence:** a change for one variant risks regression across the others. **Fix:** keep variants as separate, purpose-built workflows that share components but are tested independently.

### Data pipeline observability at scale
Data-type inconsistencies, numeric precision loss across conversions and testing gaps across the EDC-to-lock flow appeared only at volume. They surfaced during data validation, when study milestones put pressure on remediation. The team extended pipeline-level data validation, monitoring and testing as shared solution capabilities.

## Design lessons
The lessons that mattered most were about discipline at component boundaries. Capabilities became reusable only when the team treated them as products with contracts, metadata, versioning and lifecycle. This is why the registry is architecture rather than documentation.

> ❌ **Anti-pattern — Registry as documentation:** the capability catalogue is kept as a reference list that describes operations after the fact. **Why people do it:** the catalogue is easy to start as a wiki or list. **Consequence:** capabilities are not reliably reusable, because nothing enforces their contracts. **Fix:** make the registry drive resolution and validation, with contracts, versioning and lifecycle built in.

### Boundary granularity
The boundaries that held up were granular clinical operations with well-understood meaning, such as direct move or get first or last dose. The article warns in both directions: cut the scope too large and you recreate coupling inside the registry; cut it too small and you push complexity into orchestration.

### Metadata as the control plane
Metadata became the control plane rather than an afterthought. Discovery, capability resolution and the database lock workflow definitions all run on it, so a new lock variant is a data change, not a deployment. Because traceability was part of the capability contract from day one, linking AWS execution telemetry to study, specification version and execution ID never had to be retrofitted. The metadata contract also grew more expressive, because validating specifications works better when metadata carries context about what a capability does.

### Human judgement as first-class workflow steps
Modelling human judgement as first-class workflow steps, suspended on task tokens, assigned to roles and audited like any function invocation, avoided a parallel manual process.

### Explicit contracts at every boundary
GraphQL operations, event schemas and scoped cross-account IAM roles are explicit contracts. They let teams deploy independently while still integrating tightly at runtime.

## Results
CDL is in production. Coding and masking went live in December 2024. The SDTM engine, architected for hundreds of concurrent studies, followed in April 2025. Database lock completed the family a few months later.

### Predictable milestones
The first SDTM data package now arrives consistently 7 days after the first patient is infused, which turns a milestone that often slipped into a predictable one. Specification work completes as soon as the first clinical site is ready to enrol patients. SDTM production, previously not possible on a recurring basis, now runs automatically every day upon any source data change.

### Proof-of-concept engine run
In a technical proof of concept on a representative study sample, the engine executed roughly 2,300 transformations. It converted 49 source datasets (about 392,000 data points) into 48 SDTM datasets (about 859,000 data points), with every transformation traceable end to end.

### Shared library and self-service
The shared function library covers most of the transformation steps a typical study needs. For the rest, study teams add custom derivations through a self-service path, without waiting for a solution release.

### Medical coding accuracy
The tiered matching strategy for medical coding (exact match, then synonyms, then similarity search) achieves 99.43 percent encoding accuracy against MedDRA and 86.5 percent against WHODrug. These are internal benchmarks measured on live study data at the production auto-coding threshold. Roughly 70 percent of verbatim terms are auto-coded, and the rest go to human review.

## Conclusion
The deeper architectural lesson of CDL is that reuse depends on separating what a capability does from where and how it is used. AWS Lambda gives capabilities an independent deployment boundary. OpenSearch makes them discoverable. S3 holds the workflow specification. Step Functions composes and orchestrates execution, including the human review steps in Merck's process. Clinical metadata ties every run back to its study and specification version. Together these building blocks let Merck move from individually assembled pipelines toward a composable clinical processing environment.

## About the authors
The post is written by five AWS Professional Services architects and engineers and one Merck technical lead. The bios describe their work in generative AI, serverless and containerised architectures, and composable systems. They add no technical claims to the argument, so this note does not expand them.

## 🧠 Mental models
### Specifications as data
**The model:** A workflow specification is a versioned, declarative record of what should happen, stored as data rather than code.
**How to apply it:** Store workflow intent as versioned records, so that it can be compared, scored and reused across studies without changing the capabilities.

### Intent, composition and processing layers
**The model:** Intent (what a study needs), composition (resolving intent against the registry) and processing (the capabilities that do the work) are three separate layers.
**How to apply it:** When a change is needed, decide which layer it belongs to. A new study should change intent; a faster implementation should change processing; neither should force a change in the other.

### Granularity between too large and too small
**The model:** A capability boundary that is too large recreates coupling inside the registry; one that is too small pushes complexity into orchestration.
**How to apply it:** Choose capability boundaries at well-understood clinical operations, such as a direct move or a first or last dose calculation.

### Metadata as control plane
**The model:** When discovery, resolution and workflow definitions all run on metadata, behaviour changes are data changes rather than deployments.
**How to apply it:** Put the contract and the traceability fields into metadata from the start, so that later questions about versions, inputs and approvals can be answered by query.

## 🔑 Key takeaways
- Packaging each clinical operation as an independent Lambda capability lets teams release without coordinating across the whole pipeline.
- Capabilities become reusable only when they have contracts, metadata, versioning and lifecycle; the article calls the registry architecture, not documentation.
- Separating workflow specifications from capability implementation means one capability serves many workflows, and a new study is a specification, not an engineering change.
- Database lock and SDTM production now run on the platform, with a first SDTM package arriving 7 days after the first patient is infused.
- Human judgement is modelled as suspended, role-assigned, audited workflow steps, which avoided a parallel manual process.
- At scale, access control, masking and observability each needed a re-architecture, not only tuning.
- Purpose-built workflows that share components were more resilient than one configurable workflow for every lock variant.

## 🏗️ Architecture lens
| Aspect | In this article |
|---|---|
| TOGAF domains | Application (capabilities, the composer, the registry, workflows); Data (specifications, metadata, traceability records, SDTM datasets, masking policies); Technology (serverless AWS services, identity, cross-account IAM); Business (the database lock process and its human review roles, described at process level) |
| Scope | Solution: one clinical data platform for a single data domain, deployed on shared foundations and used across hundreds of studies. It is not described as enterprise-wide. |
| Stakeholders and concerns | SDTM programmers (authoring and reuse), trial data managers (lock milestones and release), study teams (self-service derivations), auditors (traceability: what produced a value, from what inputs, approved by whom), data governance (masking and access), and regulators (the SDTM submission format). Concerns include reuse, release independence, scale, timing and auditability. |
| Frameworks and notations | None named. The article names clinical dictionaries (MedDRA, WHODrug) and the SDTM data standard, but no architecture framework or modelling notation. |

### Decisions and trade-offs
- **Independent capabilities on Lambda, with Fargate for large volumes:** the option was one application, or independent capability units. The authors chose independent units, which gives independent release and reuse. The cost is more services, more contracts and more metadata to maintain. Fargate keeps the same code running when Lambda's limits are exceeded.
- **Specification-driven composition on Step Functions:** the option was hard-coded combinations per study, or composed workflows from specifications. The authors chose specifications. The cost is a composer, a registry and a validation layer that must exist before a study can be configured.
- **Granularity of capabilities:** the option was coarse or fine-grained capabilities. The authors chose granular clinical operations. The cost is that the boundary must be judged carefully, since both too coarse and too fine a boundary create problems the article describes.
- **Human steps as first-class workflow steps:** the option was a parallel manual process, or human steps inside the workflow engine. The authors chose the latter, with task tokens and role-based assignment. The cost is that the workflow must be able to suspend and resume reliably.
- **Purpose-built lock workflows over one configurable workflow:** the option was a single generalised workflow, or separate workflows that share components. The authors chose separate workflows, which avoids regression across variants. The cost is some duplication of workflow definitions.
- **Entitlement design:** the option was one directory group per study, stage and audience, or a re-architected model. The authors re-architected it to avoid linear growth. The article does not give the cost of the new model.
- **Proof of concept scope:** the option was a broad platform first, or one bounded problem first. The authors started with medical coding because it was measurable and exercised all the required ingredients. The cost is that the platform grew in stages.

### Foundations it rests on
- [Architecture Domain](/foundations/architecture-domain.md) — the article covers application, data and technology domains, and touches business processes, which fits the four-domain split.
- [Application Architecture](/foundations/application-architecture.md) — the capabilities, composer, registry and workflow services are the article's application structure.
- [Data Architecture](/foundations/data-architecture.md) — the specifications, metadata, traceability records and governance layer are the article's data assets and their management.
- [Technology Architecture](/foundations/technology-architecture.md) — the AWS service choices, identity plane and cross-account roles are the article's technology services.
- [Business Capability](/foundations/business-capability.md) — the article uses "capability" for a reusable clinical operation, which is narrower than the foundation's broader sense of what a business can do.
- [Solution Architecture](/foundations/solution-architecture.md) — the article's platform spans many studies, so it stretches the foundation's single-project scope.

## 🏛️ For Kenji
> 🔎 Added context: This is my interpretation, not the author's. In an architect's work, the pattern applies wherever one shared platform must serve many variants of a regulated process, such as a data platform for a product line or a reusable workflow for compliance reviews. For your MBA, it is a clear case of how governance, traceability and capability ownership become architecture decisions. Question it raises: which parts of your own organisation's processes are coupled to a release cycle that they do not need to be?

## 📚 Reading plan
### From the article
- Specification-driven composition for flexible data workflows (AWS Architecture Blog) — the article's own companion post on the composition pattern. The extracted text carries no link target, so find it from the original post.
- PharmaSUG 2026 paper on deploying the SDTM engine in production — the production detail behind the SDTM section. The extracted text carries no link target.
- PHUSE US Connect 2026 paper on AI-assisted, business-governed function development — how the authors extend the function library. The extracted text carries no link target.
- AWS for Healthcare & Life Sciences — the AWS overview for this sector. The extracted text carries no link target.
### To go further
- AWS Step Functions task-token callback pattern — how a workflow suspends for an external response and resumes.
- MedDRA and WHODrug — how these coding dictionaries are structured and why automated matching is hard.
- Capability registries and service catalogues in platform engineering — how discovery and contracts are kept accurate over time.

## 🔗 Concepts
- [Software architecture](/concepts/architecture/software-architecture.md)
- [Serverless](/concepts/cloud-infra/serverless.md)
- [Coupling and cohesion](/concepts/architecture/coupling-cohesion.md)
- [Metadata and data catalog](/concepts/data/metadata-catalog.md)
- [Schema evolution and data compatibility](/concepts/data/schema-evolution.md)
- [Data governance and data quality](/concepts/data/data-governance-quality.md)
- [Least privilege and defense in depth](/concepts/security/least-privilege.md)
- [Identity and access management (IAM)](/concepts/security/identity-access-management.md)
- [Durable Execution](/concepts/backend-systems/durable-execution.md)
- [Human-in-the-loop](/concepts/ai-ml/human-in-the-loop.md)
- [Semantic search](/concepts/ai-ml/semantic-search.md)
- [Observability (logs, metrics, traces)](/concepts/cloud-infra/observability.md)
- [Object storage](/concepts/cloud-infra/object-storage.md)
- [Message queue and asynchronous messaging](/concepts/backend-systems/message-queue.md)
- [Event-driven architecture](/concepts/architecture/event-driven-architecture.md)
- [API and API design](/concepts/architecture/api-design.md)
- [Composable architecture](/concepts/architecture/composable-architecture.md)
