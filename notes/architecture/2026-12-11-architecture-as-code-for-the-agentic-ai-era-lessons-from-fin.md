---
type: Article Summary
title: 'Architecture as Code for the Agentic AI Era: Lessons from FINOS CALM'
description: Architecture diagrams rot, so CALM treats architecture as JSON validated in CI, letting coding agents and reviewers
  check changes against controls.
resource: https://www.infoq.com/articles/architecture-as-code-finos-calm/
tags:
- architecture
- architecture-diagrams
- adr
- software-architecture
- design-pattern
- ai-agent
- context-engineering
- agent-harness
- model-context-protocol
- ci-cd
- human-in-the-loop
- infrastructure-as-code
- architecture-as-code
- policy-as-code
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-11T06:47:00-03:00'
sources:
- resource: https://www.infoq.com/articles/architecture-as-code-finos-calm/
  title: 'Architecture as Code for the Agentic AI Era: Lessons from FINOS CALM'
  author: Akshar Prabhu Desai
status: stable
source_url: https://www.infoq.com/articles/architecture-as-code-finos-calm/
source: InfoQ
source_type: blog
published: '2026-12-11'
domain: architecture
subdomain: architecture-governance
concepts:
- architecture-diagrams
- adr
- software-architecture
- design-pattern
- ai-agent
- context-engineering
- agent-harness
- model-context-protocol
- ci-cd
- human-in-the-loop
- infrastructure-as-code
- architecture-as-code
- policy-as-code
- caching
- encryption
- security-controls
selected_by: architecture-lane
content: open
complete: 'yes'
foundation_candidates:
- architecture governance
- architecture as code
- security control
notion_url: https://app.notion.com/p/433baf74172d8171a154d15c31c57c8c
---

## 🎯 Core thesis
Architecture written as versioned, machine-validated code (here FINOS CALM JSON checked by `calm validate`) can enforce organizational patterns and [security controls](/concepts/security/security-controls.md) that hand-drawn diagrams cannot, and it gives both human reviewers and AI coding agents an accurate map of system boundaries.

## 🧭 Why the author wrote it
Regulated enterprises approve new services through diagrams that start to rot right after deployment, and AI coding agents now write services faster than reviewers can audit their architectural impact. If architecture is code that a pipeline can check, the review moves from an after-the-fact meeting to an automated gate that runs before a pull request opens.

## Key Takeaways (as stated by the article)
The article opens with five summary points:
- Hand-drawn architecture diagrams fall out of sync with production almost immediately, leaving human engineers and AI coding agents without a reliable map of system boundaries.
- The FINOS Common Architecture Language Model (CALM) uses JSON Schema and Spectral linting to turn architectures, organizational patterns and security controls into versioned, machine-verifiable code.
- Scaling Architecture as Code across an enterprise needs consistent repository conventions and cross-document reference resolution, so that separate control, platform and service documents validate the same way in local Git workflows and central registries.
- CALM does not replace service catalogs such as Backstage or C4 tools such as Structurizr. It adds JSON Schema pattern inheritance and machine-enforced control validation in CI/CD.
- In agentic workflows, machine-readable architecture models ground AI coding agents using far fewer tokens than scanning raw source code, catch boundary and control violations through the CLI before a pull request opens, and give reviewers a compact, auditable diff.

## Why Diagrams Break Down - Especially When AI Agents Write the Code
The section starts from a regulated-enterprise routine: before a team deploys a payment engine, a customer onboarding workflow or a risk service, architects draw boxes and arrows so that cybersecurity reviewers, data privacy officers and architecture review boards can check that sensitive data is encrypted and that approved platform services are used. The argument then runs through the four ways this breaks down.

### Architecture diagrams as the source of truth
The author says the diagram "starts rotting the day after approval". Once a system runs in production, engineers add [caching](/concepts/backend-systems/caching.md) layers, connect new downstream services or swap authentication flows in source code and infrastructure templates, while the approved drawing stays unchanged in a wiki. Within months, a new team member, an on-call engineer during an outage or a regulatory auditor has to ignore the diagrams and reverse-engineer the system from code, commit history and institutional memory.

> ❌ **Anti-pattern — Diagram as source of truth:** Treating an approved drawing as the description of the running system, and updating it by hand, if at all. **Why people do it:** Diagrams are quick to draw, easy to review in a meeting and familiar to governance boards. **Consequence:** The drawing and production diverge within months, and every later reader must rebuild the real architecture from code. **Fix:** Make the architecture a versioned file that lives next to the code and is validated on every change.

### Build pipelines cannot validate a picture
The author's second point is that "a build pipeline cannot validate a picture". A drawing tool cannot tell whether an arrow between a gateway and a database is an unencrypted connection that carries customer data or a TLS 1.3 connection with mutual authentication that meets the bank's policy. The arrow carries no machine-checkable meaning, so the policy check depends on a person reading it correctly.

### AI coding agents and their bounded view
Coding agents can scaffold a microservice, wire up a database or add cross-service calls in minutes. Their view of the enterprise, however, is limited to their context window and the repository open in front of them. The author says they "optimize locally", duplicating existing services or introducing unapproved connections, and they produce multi-thousand-line pull requests that human reviewers struggle to audit for architectural impact.

> ❌ **Anti-pattern — Local optimization by agents:** An agent adds a service or connection that is correct for its repository but breaks an enterprise boundary or duplicates an existing service. **Why people do it:** The agent sees only the code and context it was given, and the task asks for a working result. **Consequence:** Duplicated services, unapproved connections and very large pull requests that are hard to review. **Fix:** Give the agent the architecture model as context and make validation part of its loop.

### CALM and its governance setting
The section closes by placing CALM in context. It is hosted under the Fintech Open Source Foundation (FINOS), the financial-services umbrella of the Linux Foundation, whose standards are co-developed by banks, regulators and technology firms under neutral IP governance. CALM addresses the gap by "treating software architecture as machine-verifiable code".

## How CALM Models and Validates Architecture
The article's central move is to replace the drawing with a structured document. CALM defines an architecture as JSON checked against JSON Schema (Draft 2020-12) and against semantic lint rules written for Spectral.

### Architecture as Code
Architecture as Code means the architecture description is a text file kept in Git beside the application code, reviewed in pull requests and validated by tools. The article's phrase is "instead of treating a drawing as the source of truth". The model is therefore not a picture of the system; it is an input that tests and gates can read. Changes to the architecture show up as ordinary diffs, with history and an owner.

### CALM (FINOS Common Architecture Language Model)
CALM is the open-source specification and tool set that implements this idea. A CALM architecture document models five core elements: nodes, relationships, flows, controls and metadata/ADRs. Nodes are services, databases, actors and networks together with their exposed interfaces. Relationships are explicit connections such as `connects`, `interacts`, `deployed-in` and `composed-of`. Flows are ordered sequences of business transitions across relationships. Controls are security and compliance requirements attached to the architecture or to individual nodes.

### Nodes, relationships, flows, controls and ADRs
The five elements give a machine-readable shape to what a diagram only shows. Nodes and their interfaces describe what exists and where it listens. Relationships describe how components talk, and the relationship type, such as `connects`, says whether a link is a network call, a deployment or a composition. Flows add the business order of those links, and controls attach the compliance requirement to the place it applies. Metadata and ADRs record why the structure is what it is, which the article lists as the fifth element.

### Meta-schema, Pattern, Architecture and the CLI
To scale governance, CALM separates three levels. The article's table is reproduced here.

| Concept in CALM | What it is | Analogy |
|---|---|---|
| CALM Meta-Schema | The core JSON Schema rules defining what a node, relationship, flow, interface, and control look like | The grammar of a programming language |
| Pattern ( .pattern.json) | A stricter JSON Schema written by a central architecture team constraining required nodes, relationships, and controls | A TypeScript interface or blueprint |
| Architecture ( .architecture.json) | The concrete system description for a specific team's application, listing its actual nodes, connections, ports, and control configurations | A class implementing that interface |
| calm validate (CLI) | Validates that an Architecture obeys both the core CALM schema and the organization's Pattern and Spectral linting rules in CI/CD | The compiler and linter ( tsc + eslint) |
| CALM Hub | Central REST API and web registry ( calm-hub / calm-hub-ui) that stores versioned Patterns, Architectures, Controls, and Standards, backed by MongoDB, NitriteDB, or a GitHub repository | npm or Maven Central for architectures |

The meta-schema is the grammar, the pattern is a central rule set that a team's architecture must satisfy, the architecture is the team's concrete description, and `calm validate` is the compiler and linter that checks the architecture against both. CALM Hub stores the versioned versions of these files for sharing across teams.

> 🔎 Added context: JSON Schema is a standard for describing and checking the shape of JSON documents, such as required keys and value types. Spectral is a linter that applies custom rules to JSON and YAML files.

### Visual diagrams become generated views
The article stresses that diagrams do not disappear. Tools in the `finos/architecture-as-code` monorepo, including the VS Code extension, the `calm docify` documentation generator and CalmStudio (an experimental SvelteKit visual editor targeting CALM 1.2), render interactive diagrams from the JSON model. The diagram becomes a generated view of the code rather than a hand-maintained drawing.

## Walking Through a Concrete Agentic Workflow with calm validate
The author walks through one example to show CALM acting as both context and guardrail for an AI coding agent. The example uses CALM 1.2 schema. The author notes that CALM 1.3 is the latest schema release in the CLI, but 1.2 is used "for compatibility across the visual tooling in the monorepo".

The scenario: a bank's platform architecture team publishes a pattern requiring every payment service architecture to declare its nodes, its relationships and a mandatory `tls-encryption` control. The article says the pattern "is deliberately simplified for readability". Production patterns typically use `prefixItems`, `contains` and `const` rules to pin specific node types and interface schemas, as seen in the repository's `conference-signup.pattern.json` fixture.

### Pattern (.pattern.json)
The pattern is a stricter JSON Schema owned by the central team. It requires at least two nodes, at least one relationship and a `controls` object that contains a `tls-encryption` key. Any architecture file that fails these rules fails validation, whoever wrote it.

```json
{
  "$schema": "https://calm.finos.org/release/1.2/meta/calm.json",
  "$id": "https://calm.bank.example/patterns/payment-service.pattern.json",
  "type": "object",
  "properties": {
    "nodes": { "type": "array", "minItems": 2 },
    "relationships": { "type": "array", "minItems": 1 },
    "controls": {
      "type": "object",
      "required": ["tls-encryption"]
    }
  },
  "required": ["nodes", "relationships", "controls"]
}
```

**What this does:**
- `$schema` names the CALM 1.2 meta-schema that this pattern extends, so the pattern inherits the core CALM rules.
- `$id` gives the pattern a stable, absolute identity that other documents can reference.
- `minItems` on `nodes` (2) and `relationships` (1) sets the smallest shape a payment service may have.
- `controls.required` demands a `tls-encryption` key, which is how the organizational rule reaches each service.
- The top-level `required` list makes all three sections mandatory, so a missing section is caught at the root.

### Control requirement (tls-requirement.json)
The cybersecurity team writes the control requirement, which is itself a JSON Schema. It names the control and states exact rules for any configuration attached to it.

```json
{
  "$schema": "https://calm.finos.org/release/1.2/meta/control-requirement.json",
  "$id": "https://calm.bank.example/controls/tls-requirement.json",
  "control-id": "tls-encryption",
  "name": "Transport Layer Security Policy",
  "description": "Requires TLS 1.3 with mutual authentication for database connections",
  "type": "object",
  "properties": {
    "min-tls-version": { "const": "1.3" },
    "mutual-tls": { "const": true }
  },
  "required": ["min-tls-version", "mutual-tls"]
}
```

**What this does:**
- `$schema` points to the CALM control-requirement meta-schema, so this file is recognised as a control, not a generic schema.
- `control-id`, `name` and `description` give the control its identity and a human-readable reason.
- `min-tls-version` and `mutual-tls` use `const`, which means only the exact values `"1.3"` and `true` are allowed.
- `required` forces both settings to be present, so a configuration cannot omit them.

### The agent's proposed architecture
An engineer asks an AI coding agent to add a PostgreSQL ledger database behind the payment API gateway. The agent uses the repository's CALM configuration, initialised with `calm init-ai` or exposed through the CALM Hub MCP server. It reads the architecture model using "a small fraction of the tokens required to scan raw source files". It then updates the service code and proposes the following architecture. The article notes that the agent wires the gateway to the new database over JDBC but omits the required `controls` block.

```json
{
  "$schema": "https://calm.bank.example/patterns/payment-service.pattern.json",
  "nodes": [
    {
      "unique-id": "api-gateway",
      "node-type": "service",
      "name": "API Gateway",
      "description": "Ingress gateway for payment requests",
      "interfaces": [
        { "unique-id": "gateway-https", "host": "api.bank.internal", "port": 443 }
      ]
    },
    {
      "unique-id": "ledger-db",
      "node-type": "database",
      "name": "Ledger Database",
      "description": "Stores payment settlement records",
      "interfaces": [
        { "unique-id": "ledger-jdbc", "host": "db.bank.internal", "port": 5432 }
      ]
    }
  ],
  "relationships": [
    {
      "unique-id": "gateway-to-ledger",
      "description": "Gateway writes settlement records to Ledger DB",
      "protocol": "JDBC",
      "relationship-type": {
        "connects": {
          "source": { "node": "api-gateway" },
          "destination": { "node": "ledger-db", "interfaces": ["ledger-jdbc"] }
        }
      }
    }
  ]
}
```

**What this does:**
- Two nodes, an API gateway (service) and a ledger database (database), each with a named interface and host and port.
- The `ledger-jdbc` interface on port 5432 is the database endpoint, and the gateway's HTTPS interface listens on port 443.
- The `connects` relationship names the source node and the destination node and interface, which makes the new topology explicit.
- No `controls` key appears, so this file breaks the pattern's rule even though the wiring looks reasonable.

### Running calm validate before the pull request
The agent runs `calm validate -p patterns/payment-service.pattern.json -a architectures/payment-service.architecture.json -f pretty`. The article says the missing [encryption](/concepts/security/encryption.md) rule is caught immediately, without a human reviewer finding it in the code. The output is trimmed of absolute paths and code frames.

```text
Summary
- Errors: yes (1)
- Warnings: no (0)
- Info/Hints: 0
ERROR issues:
- In payment-service.architecture.json:
  ERROR json-schema: must have required property 'controls'
    path: /
    schema: #/required
```

**What this does:**
- `-p` gives the pattern and `-a` gives the architecture, so the command checks one against the other.
- The single error is a JSON Schema failure at the root path, pointing at the `required` keyword.
- `-f pretty` produces a readable summary, which is what the agent or the CI log shows.
- Because the check runs locally before the PR opens, the reviewer never sees the defect.

### A weaker control configuration is also rejected
The article then changes the scenario. The agent adds the `tls-encryption` block, pointing to `../controls/tls-requirement.json`, but sets `"min-tls-version": "1.2"` and `"mutual-tls": false`. CALM "compiles each control's requirement-url schema with AJV and validates the inline config (or external config-url) against it". The article shows the result as two errors, one for each setting. The output below is the article's second CLI result, trimmed in the same way.

```text
Summary
- Errors: yes (2)
- Warnings: no (0)
- Info/Hints: 0
ERROR issues:
- In payment-service.architecture.json:
  ERROR control-requirement-validation: must be equal to constant
    path: /controls/tls-encryption/requirements/0/min-tls-version
    schema: #/properties/min-tls-version/const
  ERROR control-requirement-validation: must be equal to constant
    path: /controls/tls-encryption/requirements/0/mutual-tls
    schema: #/properties/mutual-tls/const
```

**What this does:**
- The count changes from one error to two, because the control configuration now fails two separate `const` rules.
- Each error names the exact JSON path inside the `requirements` array, which makes the fix mechanical.
- The schema pointer shows which control rule was violated, so the author can trace the requirement.
- The check runs against the requirement file the security team owns, not against a copy inside the service repository.

The article then shows the compliant form. `calm validate` passes only when the agent links the requirement and supplies `"min-tls-version": "1.3"` and `"mutual-tls": true`.

```json
"controls": {
    "tls-encryption": {
      "description": "Enforce TLS 1.3 with mutual authentication for payment database connections",
      "requirements": [
        {
          "requirement-url": "../controls/tls-requirement.json",
          "config": { "min-tls-version": "1.3", "mutual-tls": true }
        }
      ]
    }
  }
```

**What this does:**
- `controls` is keyed by the control id, so this block answers the `required` rule in the pattern.
- `requirement-url` links to the security team's requirement file, which carries the policy.
- `config` holds the values the service actually uses, and these must match the requirement's `const` values.
- The `description` tells a reader what the control means for this particular service.

> 🔎 Added context: JSON Schema's `const` keyword accepts only one exact value, so a `const` rule works as a fixed policy setting. AJV is a common JavaScript validator that implements JSON Schema.

The author's conclusion from this walk-through: when the pull request reaches human review, the architect does not have to guess whether the database code changed the topology. The diff in `payment-service.architecture.json` makes the new node, the JDBC connection and the TLS 1.3 control explicit and auditable.

## Keeping Models and Code Synchronized: Top-Down and Bottom-Up
The article describes two ways teams keep models and implementation aligned.

### Top-down generation
Teams start from the pattern or the architecture and generate downstream artifacts. `calm generate -p pattern.json -o arch.json` scaffolds a compliant architecture skeleton. From there, `calm template` (using Handlebars template bundles in `template-bundles/`) and `calm docify generate` produce infrastructure configuration and documentation sites. CALMGuard, an experimental Next.js continuous-compliance platform in the monorepo, reads CALM definitions to generate DevSecOps pipeline configurations and compliance reports. The article notes it was built for the Feb 2026 DTCC/FINOS Innovate.DTCC AI Hackathon.

### Bottom-up GitOps and pull-request gates
Here the `.architecture.json` files sit in Git next to the service code, managed with `calm workspace` or backed by CALM Hub's GitHub storage mode, and `calm validate` runs on every pull request. The article calls the minimal GitHub Actions gate "less than fifteen lines of YAML".

```yaml
name: CALM Architecture Gate
on: [pull_request]
jobs:
  validate-architecture:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: '24'
      - run: npx --yes @finos/calm-cli validate \
          -p patterns/payment-service.pattern.json \
          -a architectures/payment-service.architecture.json \
          -f pretty
```

**What this does:**
- The workflow runs on every `pull_request`, so the architecture check happens before merge.
- `actions/checkout@v4` makes the pattern and architecture files available to the job.
- `setup-node` pins Node.js 24, which the CLI runs on.
- `npx --yes @finos/calm-cli validate` runs the CLI without a separate install step, and the `-p` and `-a` paths point at the pattern and architecture files.

> 🔎 Added context: a GitHub Actions job fails when any step exits with an error, so a failing `calm validate` blocks the merge when the check is required by branch protection. The article does not describe branch protection settings.

## Where the Abstractions Leak: Multi-Repository Validation Lessons
The author says single-file validation is straightforward, but scaling across an enterprise surfaces "real design tensions". Cybersecurity, platform and application teams keep artifacts in separate Git repositories and central registries. The author's contributions to workspace checks and cross-document reference resolution in `finos/architecture-as-code` surfaced two lessons that apply to any multi-repository governance pipeline.

### Local CLI Validation vs. Registry Directory Conventions
CALM Hub's GitHub storage backend reads CALM resources directly from a Git repository and does not need a separate MongoDB or NitriteDB database. To classify files, the backend recognises nine canonical directory segments: `architectures/`, `patterns/`, `standards/` (plus the alias `standard-nodes/`), `flows/`, `interfaces/`, `controls/`, `adrs/`, `timelines/` and `decorators/`. For `architectures/`, `patterns/` and `standards/`, the backend relies directly on the parent directory name. For `flows`, `interfaces`, `controls` and `decorators`, it mainly uses the `$schema` URI.

This creates a local-versus-remote gap. A developer can put an architecture in an unrecognised folder such as `arch/payment.json`, or a standard in `rules/base.json`, and every local `calm validate` run will pass, because the CLI validates the content directly. Once the repository is connected to CALM Hub in GitHub mode, those files are silently ignored. An architecture placed inside `patterns/` is misclassified (Issue #3208). The author's fix is to share the canonical directory definitions in `@finos/calm-shared`, so that `calm workspace check` warns developers locally before code is pushed.

> ❌ **Anti-pattern — Free-form artifact layout:** Storing CALM files in folders that CALM Hub does not recognise, or storing an architecture inside `patterns/`. **Why people do it:** The local CLI works on any path, so nothing looks wrong. **Consequence:** Files disappear silently or are misclassified when the repository is connected to CALM Hub. **Fix:** Use the nine recognised directory names from the start and run `calm workspace check` in CI.

> 📋 **Checklist — Adopter takeaway on layout**
> - [ ] Place CALM artifacts inside the nine recognised directory names, especially `architectures/`, `patterns/` and `standards/`, from day one.
> - [ ] Run `calm workspace check` in CI, so files never disappear when CALM Hub's GitHub storage backend is connected later.

### Designing Cross-Document References Across Local Workspaces and Central Registries
Architectures often link to other documents: external schemas through `$ref`, patterns through `$schema`, control requirements through `requirement-url`, control configurations through `config-url`, interfaces and sub-architectures. Hard-coding HTTP hostnames into every JSON file is brittle, so CALM supports compact, versioned identifiers (CURIEs) such as `acme:controls:pci-dss@1.0.0`, with local asset resolution through `--assets-path` (Issue #3396). Mapping these identifiers between local workspaces and CALM Hub's REST API raises three design challenges.

### Flat identifiers vs. nested registry resources
A three-part identifier of the form `{namespace}:{type}:{slug}@{version}` maps cleanly to flat namespace endpoints and to a domain-scoped control requirement, `/calm/domains/{domain}/controls/{control}/requirement/versions/{version}`. Control configurations, however, live under a four-variable hierarchy: `/calm/domains/{domain}/controls/{control}/configurations/{config}/versions/{version}`. A three-part identifier cannot address a nested four-part configuration without losing either the parent control id or the configuration id.

### Local cache path collisions
Under `--assets-path`, local CURIE resolution maps an identifier to `{assets-path}/{namespace}/{type}/{slug}/{version}.json`. Control requirements and control configurations both use the `controls` type segment. A requirement and a configuration with the same slug and version therefore resolve to the same file on disk.

### Scheme boundaries with standard URNs
Matching any three-segment, colon-separated string as a CURIE makes standard three-part URNs, such as `urn:acme:pci`, look like CURIEs. Unless the `urn:` prefix is reserved explicitly, they are misclassified.

These edge cases motivated an open proposal (Issue #3624) for a unified Cross-Document Reference and Resolution specification across `@finos/calm-shared`, the CLI, the VS Code extension, CalmStudio and CALM Hub.

> ❌ **Anti-pattern — Shared slug for requirement and configuration:** Giving a control requirement and its control configuration the same slug and version. **Why people do it:** The two files describe the same control, so the same name feels natural. **Consequence:** Under `--assets-path`, both map to one cache file, so one overwrites the other. **Fix:** Use distinct slugs, or map full URLs explicitly with `--url-to-local-file-mapping` in CI.

> ❌ **Anti-pattern — Bare three-part URN in a CURIE field:** Writing `urn:...` identifiers in fields where CURIE resolution is active. **Why people do it:** URNs are a standard identifier form. **Consequence:** They are read as CURIEs and resolve wrongly. **Fix:** Avoid three-part `urn:` identifiers in those fields until the reference standard (#3624) lands.

## Trade-Offs, Limitations, and How CALM Fits Alongside Existing Tools
The author states that adopting CALM "carries real engineering costs" and that it rarely replaces an existing architecture or developer portal outright. The article compares it with three tools.

| Tool / Standard | Primary Strength | How CALM Compares & Complements |
|---|---|---|
| Structurizr / C4 DSL | Lightweight text-to-diagram DSL; fast for human architects to author and render C4 views | C4 excels at human communication and visual hierarchy; CALM adds JSON Schema pattern inheritance and machine-enforced control configuration validation in CI. Teams can generate C4 views from CALM models. |
| ArchiMate | Comprehensive enterprise architecture notation with an Open Group XML exchange format and scriptable tools like Archi (jArchi) | ArchiMate covers a broad business-to-technology taxonomy; CALM narrows the focus to developer-native JSON Schema (Draft 2020-12) and Spectral rules that run directly in standard Git/npm/Maven pipelines. |
| Backstage Software Catalog | Catalogs service ownership, lifecycle metadata, operational scorecards, and coarse entity relationships ( dependsOn, providesApi) | Backstage is the developer portal and inventory; CALM models the deeper structural contract inside each system, including protocol-level interfaces, step-by-step transition flows, pattern constraints, and verifiable security controls. |

### Limitations the author names
- **Upfront schema authoring cost:** Writing production `.pattern.json` files needs comfort with advanced JSON Schema Draft 2020-12 keywords such as `prefixItems`, `contains` and `$ref`. Without visual tooling like CalmStudio or AI-assisted scaffolding, the learning curve is steep.
- **Code-to-model drift detection is immature:** `calm validate` checks deterministically that an `.architecture.json` obeys its `.pattern.json`. Confirming that application code has not opened an undeclared database connection still depends on CI scripts, infrastructure templates or AI-assisted diff checks, not on native compiler hooks.
- **Ecosystem maturity:** CalmStudio and CALMGuard are marked experimental in the monorepo, and conventions between the TypeScript CLI and IDE packages and the Java CALM Hub backend are still being tightened.

### When it is not worth it
For a small startup or an early prototype with three services in one repository, formal JSON Schema patterns and control configurations add "unnecessary ceremony" compared with a lightweight C4 diagram or a README. The author says CALM pays off when several teams, strict regulatory controls or fast-moving AI coding agents work across shared boundaries.

> ❌ **Anti-pattern — Formal governance for a small system:** Writing patterns, control requirements and gates for a prototype with three services in one repository. **Why people do it:** The tooling is available and the discipline looks good. **Consequence:** Ceremony that slows a small team without adding protection. **Fix:** Use a C4 diagram or README until multiple teams or strict controls make the boundary real.

## Practical Next Steps for Architects
The article offers a path that avoids "boiling the ocean". The three steps are written as a checklist.

> 📋 **Checklist — Evaluate on one system**
> - [ ] Model one critical service boundary first: Install `@finos/calm-cli`, place your files in CALM Hub's recognized directories (`architectures/`, `patterns/`, `controls/`), and model a single high-risk boundary (such as a payment or onboarding service and its data stores).
> - [ ] Extract one organizational rule into a Pattern and Control Requirement: Turn a recurring review-board check, such as requiring TLS 1.3 with mutual authentication on database connections, into a `.pattern.json` and a schema-backed `control-requirement.json`, then enforce `calm validate` in a GitHub Actions pull request gate.
> - [ ] Wire the model into your coding agent's loop: Run `calm init-ai` to generate assistant instructions for your IDE or agent harness, and require the agent to run `calm validate` and `calm workspace check` whenever it adds a dependency, data store or service endpoint.

## Conclusion
The author's closing argument is that AI coding agents speed up service scaffolding, data store wiring and pull requests, so static diagrams "can no longer keep pace" with production. Treating architecture as versioned, machine-verifiable code gives agents a structured map of boundaries before they write code, and turns organizational security policies into deterministic checks that fail in CI instead of slipping past review. CALM is presented as complementary to Structurizr, ArchiMate and Backstage. The author admits that multi-repository scaling still needs care with directory conventions, reference resolution and schema authoring. The closing advice is to start with one high-risk boundary, codify one review-board check, and wire `calm validate` into both CI and the agent workflow.

The article ends with this disclaimer: "This article is written in a personal capacity and does not reflect the opinions of his employer."

## 🏗️ Architecture lens
| Aspect | In this article |
|---|---|
| TOGAF domains | Application (strong: nodes, relationships, interfaces and service structure). Technology (medium: databases, ports, JDBC, TLS settings). Data (light: a payment ledger database and encryption of sensitive data). Business (not modelled beyond review-board policy checks). |
| Scope | Solution: one payment service boundary is the worked example. Enterprise-scale governance across repositories and registries is discussed as the next step. |
| Stakeholders and concerns | Cybersecurity reviewers and data privacy officers (encryption, approved services). Architecture review boards (policy). Platform and application teams (patterns and architectures). On-call engineers and auditors (an accurate system map). AI coding agents (context and guardrails). Human reviewers (audit of large pull requests). |
| Frameworks and notations | None named as the method. ArchiMate, C4 (Structurizr) and Backstage are named as tools CALM is compared with. |

### Decisions and trade-offs
- **Architecture as versioned JSON instead of diagrams:** The article's choice is machine-verifiable code. It gains automated checks and agent context, and it costs the upfront effort of schema authoring and a learning curve, as the author notes.
- **Central pattern and control requirement, separate from the team's architecture:** Policy is owned by the central team and enforced on each team's file. This gives reuse and consistent controls, and it adds a dependency on the central team's schemas.
- **Validation in the pull request gate instead of human review:** The article moves the check earlier, so the reviewer sees a compact diff. The cost is a CI step and the need to keep the rules current.
- **Inline configuration or external config-url:** The article shows both options. External files let the security team own the rule, and inline values keep the configuration in one file. The article does not state a preference.
- **Top-down generation or bottom-up GitOps:** Teams can start from the pattern and generate downstream artifacts, or keep files beside the code and gate every change. The article presents both as ways to stay in sync and does not rank them.
- **Recognised directory layout versus free layout:** The nine CALM Hub directory names make GitHub storage work. The article recommends using them even for local-only use, which means accepting a fixed layout.
- **Full URLs versus CURIE identifiers:** CURIEs avoid brittle hostnames but add resolution rules, and the author notes unresolved edge cases (Issue #3624).
- **Complement or replace existing tools:** The article recommends complementing Structurizr, ArchiMate and Backstage rather than replacing them.
- **Formal ceremony versus lightweight diagrams:** The article says small systems do not need CALM, so adoption depends on scale and regulatory pressure.

### Foundations it rests on
- [Architecture](/foundations/architecture.md) — CALM's "elements, relationships and principles of design" idea matches this definition, applied as machine-checked JSON.
- [Architecture domain](/foundations/architecture-domain.md) — the article's lens uses the four TOGAF domains, but it does not name TOGAF itself.
- [Enterprise Architecture](/foundations/enterprise-architecture.md) — the multi-repository governance discussion uses the enterprise scope to align controls and structure across teams.
- [Application Architecture](/foundations/application-architecture.md) — nodes, relationships and interfaces describe the structure of services; the article stretches the definition into protocol-level, machine-validated detail.
- [Technology Architecture](/foundations/technology-architecture.md) — database ports, JDBC and TLS settings are technology-service details that the control enforces.
- [Solution Architecture](/foundations/solution-architecture.md) — the payment service worked example is a single project-scoped solution, which matches this definition.

## 🏛️ For Kenji
Where a regulated bank approves services through review boards, this approach turns the review's rules into schemas and CI gates, which is a direct governance decision for a Staff Architect. It also connects to his AI governance background, since the controls and the agent guardrails are the same policy mechanisms in a different form, and to MBA topics on architecture governance and risk. This is your interpretation, not the author's. The question it raises: which review-board check in your organization could become a pattern and a control requirement, and who should own the schema when it changes?

## 📚 Reading plan
### From the article
- [Architecture as Code for the Agentic AI Era: Lessons from FINOS CALM](https://www.infoq.com/articles/architecture-as-code-finos-calm/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=global) — the article itself. The body cites no other hyperlinks; the tools it names (CALM Hub, Structurizr, ArchiMate, Backstage) appear without links.
### To go further
- FINOS architecture-as-code monorepo (CALM CLI, CALM Hub, CalmStudio) — the source of the tools the article uses, to see the schemas in practice.
- JSON Schema Draft 2020-12 (keywords `prefixItems`, `contains`, `const`, `$ref`) — needed to write patterns and control requirements.
- Architecture Decision Records — CALM stores ADRs as an element, so the record of decisions can live with the model.
- Structurizr and the C4 model — the diagram-as-code approach that CALM complements.
- ArchiMate and Backstage Software Catalog — the enterprise notation and developer-portal inventory the article compares with.
- TOGAF 9.2 domains and ISO/IEC/IEEE 42010 — the definitions behind the architecture lens and the foundation entry for architecture.

## 🔗 Concepts
- [Architecture diagrams and diagram-driven design](/concepts/architecture/architecture-diagrams.md)
- [Architecture decision record](/concepts/architecture/adr.md)
- [Software architecture](/concepts/architecture/software-architecture.md)
- [Design pattern](/concepts/software-engineering/design-pattern.md)
- [AI agent](/concepts/ai-ml/ai-agent.md)
- [Context engineering](/concepts/ai-ml/context-engineering.md)
- [Agent harness](/concepts/ai-ml/agent-harness.md)
- [Model Context Protocol (MCP)](/concepts/ai-ml/model-context-protocol.md)
- [Continuous integration and continuous delivery (CI/CD)](/concepts/software-engineering/ci-cd.md)
- [Human-in-the-loop](/concepts/ai-ml/human-in-the-loop.md)
- [Infrastructure as code](/concepts/cloud-infra/infrastructure-as-code.md)
- [Architecture as code](/concepts/architecture/architecture-as-code.md)
- [Policy as code](/concepts/cloud-infra/policy-as-code.md)
- [Caching](/concepts/backend-systems/caching.md)
- [Encryption](/concepts/security/encryption.md)
- [Security controls](/concepts/security/security-controls.md)
