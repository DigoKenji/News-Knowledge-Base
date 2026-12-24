---
type: Article Summary
title: Making Architectural Dependencies Visible to Enterprise Product Leaders
description: Enterprise product leaders should track readiness separately for the shared product and each customer implementation,
  so delivery commitments reflect real dependencies.
resource: https://www.architectureandgovernance.com/applications-technology/making-architectural-dependencies-visible-to-enterprise-product-leaders
tags:
- architecture
- architecture-practice
- blast-radius
- software-testing
- adr
- software-architecture
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-24T06:47:00-03:00'
sources:
- resource: https://www.architectureandgovernance.com/applications-technology/making-architectural-dependencies-visible-to-enterprise-product-leaders
  title: Making Architectural Dependencies Visible to Enterprise Product Leaders
  author: Mano Prabha Subbarayan
status: stable
source_url: https://www.architectureandgovernance.com/applications-technology/making-architectural-dependencies-visible-to-enterprise-product-leaders
source: Architecture & Governance Magazine
source_type: blog
published: '2026-12-21'
domain: architecture
subdomain: architecture-practice
concepts:
- blast-radius
- software-testing
- adr
- software-architecture
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/440baf74172d81cdb61acff6c0323248
---

## 🎯 Core thesis
A shared enterprise product's readiness and each customer's implementation readiness are different conclusions, and delivery commitments should be bound to the second, not only the first.

## 🧭 Why the author wrote it
The author, a product specialist on ISO 20022 payments modernization, found that a common product change reached each bank in a different state, while the roadmap showed one readiness status. If the thesis holds, product leaders can make customer-specific delivery commitments from architectural evidence without replacing their existing architecture or delivery tools.

## Opening (untitled in the original, before the first heading)
### Shared enterprise product
An enterprise banking product serves many institutions through shared capabilities and customer-specific configuration. The author's argument starts from that structure: a single product can be ready for some customers and not others. The opening frames the problem as one of delivery commitments, not of building the product.

### Readiness as a roadmap signal
A roadmap states what a product team intends to deliver. It rarely says whether every system and service needed for that delivery will be ready at the same time. The author adds that this gap matters most when one product supports several customers, each with its own technology environment.

## One Product, Different Readiness Conditions
### Shared capability and customer-specific connection
A common payment service may produce a correct new output, yet each customer's systems determine whether that output works for them. The article's example is a change to the structure of payment messages. The product can produce the new format, but a bank's upstream applications must supply the needed information, downstream applications must interpret it correctly, and external connectivity, screening and reconciliation may need verification. Each of those is a separate dependency that can differ per customer.

### Operational resilience dependency mapping
The author ties this to the Basel Committee's operational resilience principles, which emphasize mapping the dependencies that support critical banking operations. The question for product leaders is how to turn that architectural knowledge into decisions about what can be delivered to whom, and when.

> ❌ **Anti-pattern — single readiness status:** One roadmap status says a feature is ready or not for all customers. **Why people do it:** a single status is simpler to report and read in a roadmap review. **Consequence:** it can conceal very different delivery conditions across customers. **Fix:** separate the common dependencies from the customer-specific ones before stating readiness.

> 🔎 Added context: Operational resilience, in the Basel sense, is the ability of a bank to keep delivering critical operations through disruption. The article uses the principles only as support for mapping dependencies.

## Bringing Architecture into Product Commitments
### Architecture models and frameworks
The author notes that architecture teams often already keep detailed models of systems, interfaces and migration requirements. TOGAF and ArchiMate are named as established approaches that support migration planning and architectural modeling.

> 🔎 Added context: TOGAF is The Open Group's enterprise architecture framework, and ArchiMate is its modeling language. The article names them but does not describe how they should be used here.

### Architectural dependencies and release planning
The article cites research showing that architectural dependencies are relevant to software release planning. The author's point is that this knowledge exists but often does not reach the product discussion in a form that supports a customer-specific decision.

### The translation gap
A delivery backlog may show that integration testing is pending. Without knowing which institutions depend on that integration, the product leader cannot tell whether to revise one commitment or the whole rollout. The gap is between architecture knowledge and the product decision, not between architecture and delivery tooling. The author therefore proposes building on existing tools rather than replacing them.

## Five Steps for Customer-Specific Readiness
The approach builds on existing architectural practice. Its focus is the difference between the readiness of a shared product and the readiness of each customer implementation.

### Separate readiness boundaries
Be precise about what has been validated. The shared product capability may have passed its agreed tests, while a particular customer's implementation may not yet be verified. The author recommends keeping separate readiness conclusions for the product and for each customer, even when both appear on the same roadmap.

> ❌ **Anti-pattern — release on shared test results:** Authorizing a customer release because the shared product passed testing. **Why people do it:** the shared test result is the most visible evidence. **Consequence:** a required control or local interface that was never verified goes live unchecked. **Fix:** require each customer's outstanding conditions to be met before release, as the article's step on bound commitments says.

### Trace customer-specific differences
Work with architects to find where a customer's implementation differs from the common product configuration. Look beyond software versions to local interfaces, data flows, external services and operational controls. Concentrate on differences that could change the delivery decision, because a complete inventory is not always necessary.

### Qualify shared readiness evidence
A successful test can inform another implementation if its scope and assumptions still apply. Architects and control owners should establish which evidence can be reused, where further testing is needed and what remains unknown.

> ❌ **Anti-pattern — equating identical versions with readiness:** Assuming that identical product versions establish equivalent end-to-end readiness. **Why people do it:** the version number is an easy, visible point of comparison. **Consequence:** differences in interfaces, data flows or controls remain untested. **Fix:** check the scope and assumptions of the evidence, and test where they do not apply.

### Bind commitments to readiness
Record the conditions that must be met for each customer's delivery. Where evidence is outstanding, a date may remain a planning target rather than an unconditional commitment. If a required control is not ready, release should not be authorized simply because the shared product has passed testing.

### Reopen affected commitments
A change in a shared service or customer interface can invalidate earlier assumptions. Identify the affected customers, review the relevant evidence and reconsider their commitments. Customers whose readiness is unaffected need not be delayed automatically.

> ❌ **Anti-pattern — blanket delay:** Pausing every customer's rollout after any shared change. **Why people do it:** it is the safest-looking response and avoids deciding which customers are affected. **Consequence:** customers whose readiness is unchanged lose time without a reason. **Fix:** trace the change to the customers whose dependencies it touches, as the step above describes.

### Dependency decision record
A short dependency decision record can bring the information together. It holds the customer and capability, the material architectural difference, the applicable evidence, the outstanding verification, the accountable owner and the impact on the delivery commitment. The record should link to existing architecture and test artifacts rather than duplicate them.

### Decision roles
Product leaders own the roadmap and customer commitments within their authority. Architects evaluate the technical implications. Engineering, operations and control owners establish readiness in their own areas. The final release decision stays subject to the organization's established approval process.

## Applying the Approach to ISO 20022
### Payment journey as the unit of release decision
The author's ISO 20022 work reinforced the need to look at the entire payment journey before a release decision. A messaging enhancement is only part of the picture. The article's figure (captioned as a hypothetical example) shows shared product readiness alongside customer-specific delivery decisions, and the text describes it in the scenario below.

### Illustrative three-bank scenario
The common messaging capability has been validated within its agreed test scope. Bank A has also verified its local interfaces and required controls, so it can move toward formal release approval, assuming all remaining criteria are met. Bank B still needs to test a customer-specific interface, so it can plan with a stated testing condition but cannot release before that condition is met. Bank C has an unverified required screening control, so its release stays blocked until that control is verified.

Now assume a later shared messaging change affects the interface used by Banks A and B. Their relevant evidence and commitments must be reviewed. Bank C's existing blocker remains open, and its exposure to the change must also be assessed. The author's point is that a common product status alone would not capture these decisions.

## Making It Part of Everyday Product Governance
### Readiness checkpoints in existing reviews
The approach can be added to existing roadmap and release reviews rather than a new forum. During discovery, agree on the product boundary and identify customer variations. Before commitments are made, examine whether readiness evidence applies and resolve uncertainties with the responsible teams. Before release, review outstanding conditions with the teams responsible for approval.

### Keeping the decision record current
The decision record must be updated when an architectural assumption changes. In a multi-customer rollout, it gives a basis for deciding whether to adjust individual delivery dates, change sequencing or revisit the shared product plan. The article says the process should be proportionate to the risk and complexity of the change.

## Conclusion
### Product leaders and enterprise architects
The author argues that product leaders do not need to become enterprise architects. They do need to understand what must be in place before committing to delivery. Separating product readiness from customer readiness is presented as the starting point, giving architects a clearer way to communicate constraints and product teams a more defensible basis for delivery decisions.

## References
### Sources cited
The article cites three sources: the Basel Committee on Banking Supervision's *Principles for Operational Resilience* (March 2021, Principle 4); The Open Group's note on how the ArchiMate language and the TOGAF standard complement each other; and Nord, Ozkaya, Brown and Sangwan's 2011 paper *Modeling Architectural Dependencies to Support Software Release Planning*. The author's own research is linked by DOI in the article's footer.

## 🔑 Key takeaways
- A single roadmap readiness status can hide different delivery conditions for different customers of the same shared product.
- Product readiness and each customer's readiness should be recorded as separate conclusions, even on the same roadmap.
- Customer-specific differences to trace include local interfaces, data flows, external services and operational controls, not only software versions.
- Shared test evidence can be reused only where its scope and assumptions still apply; identical product versions do not establish end-to-end readiness.
- A customer's delivery commitment should carry the conditions that must be met, and a date without evidence may remain a planning target.
- When a shared service changes, the affected customers should be identified and their commitments reviewed, while unaffected customers are not delayed by default.
- The author proposes a dependency decision record that links to existing architecture and test artifacts instead of duplicating them.

## 🏗️ Architecture lens
| Aspect | In this article |
|---|---|
| TOGAF domains | Business (roadmap, customer commitments, governance and approval); Application (shared product services, customer interfaces, integration); Data (structure of payment messages and reconciliation, mentioned but not analysed). Technology is not covered as a domain. |
| Scope | Segment or capability: a shared payment messaging capability across several customer implementations, with per-customer views. It is not an enterprise-wide scope, and each customer's implementation is a solution-level concern. |
| Stakeholders and concerns | Product leaders (roadmap and commitments); architects (technical implications); engineering and operations (integration and reliability); control owners (screening and other required controls, verified before release); customers or banks (their own release timing); approvers (release decisions). |
| Frameworks and notations | TOGAF and ArchiMate (named, as complementary approaches for migration planning and modeling). Basel Committee operational resilience principles are named but are a regulatory reference, not an architecture framework. BIZBOK, BPMN and C4 are not named; ISO 20022 is named as the messaging standard. |

### Decisions and trade-offs
- **Single readiness status versus separate product and customer readiness:** The author recommends separate conclusions for the shared product and each customer. The cost is more bookkeeping and a more complex roadmap, which the author accepts to avoid hidden blockers.
- **Replace existing tools versus build on them:** The author explicitly does not replace existing architecture or delivery tools and proposes five steps on top of them. The cost is that the links between artifacts must be maintained.
- **Complete inventory versus decision-relevant differences:** The author recommends concentrating on differences that could alter the delivery decision. The cost is the risk of missing a difference that was not judged relevant.
- **Reuse test evidence versus retest:** Evidence is reused where scope and assumptions still apply, with additional testing where they do not. The cost is a judgement call that the article leaves to architects and control owners.
- **Firm date versus planning target:** Where evidence is outstanding, the author allows a date to remain a planning target rather than an unconditional commitment. The cost is less certainty for the customer.
- **Reopen all commitments versus only affected ones:** After a shared change, only affected customers are reviewed. The cost is that this depends on traceability from the change to the customers it touches.

### Foundations it rests on
- [Architecture domain](/foundations/architecture-domain.md) — The readiness split cuts across business, application and data concerns, which match these domains; the article does not use the domains itself.
- [Solution Architecture](/foundations/solution-architecture.md) — The article applies the per-customer implementation view, which is a solution-level scope; here the solution is a customer's implementation of a shared product, a slight stretch of "one discrete business operation".
- [Business Architecture](/foundations/business-architecture.md) — The article's roadmap, commitments and approval processes are business-side concerns, consistent with the working definition.
- [Application Architecture](/foundations/application-architecture.md) — The shared product and customer interfaces are groups of applications and their interactions, as the working definition describes.

## 🏛️ For Kenji
This applies directly to architects who must give product or program leaders a readiness view for multi-customer releases, and to any Staff-level role that sets how architectural dependencies reach roadmaps. For the MBA, it touches governance and the business case for delivery commitments. This is your interpretation, not the author's: how would you decide, in your own organisation, which customer-specific dependencies are decision-relevant enough to trace before a commitment?

## 📚 Reading plan
### From the article
- [Principles for Operational Resilience (Basel Committee, 2021)](https://www.bis.org/publications/202103-guidelines-principles-operational-resilience) — The regulatory basis for mapping the dependencies behind critical banking operations.
- [How the ArchiMate Language and the TOGAF Standard Complement Each Other (The Open Group)](https://help.opengroup.org/hc/en-us/articles/32115987894930-How-the-ArchiMate-Language-and-the-TOGAF-Standard-Complement-Each-Other) — The framework and notation pairing the article relies on for architecture modeling.
- [Modeling Architectural Dependencies to Support Software Release Planning (Nord et al., 2011)](https://www.designsociety.org/publication/30831/modeling_architectural_dependencies_to_support_software_release_planning) — The research the article cites on dependencies and release planning.
- [Published research (DOI 10.1109/EMR.2026.3737599)](https://doi.org/10.1109/EMR.2026.3737599) — The author's own published work on operational governance for AI product leaders.
### To go further
- TOGAF 9.2 architecture development and migration planning — to see how the article's roadmap and readiness concerns fit the standard's phases.
- Architectural dependency analysis in release planning — to find more recent work than the 2011 paper.
- Operational resilience mapping in banking — to compare the Basel principles with how individual banks document their critical dependencies.

## 🔗 Concepts
- [Blast radius](/concepts/software-engineering/blast-radius.md)
- [Software testing](/concepts/software-engineering/software-testing.md)
- [Architecture decision record](/concepts/architecture/adr.md)
- [Software architecture](/concepts/architecture/software-architecture.md)
