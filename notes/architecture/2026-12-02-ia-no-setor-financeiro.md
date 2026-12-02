---
type: Article Summary
title: IA no setor financeiro
description: AI in finance scales only when cost, return and data, security and infrastructure are tracked together, not after
  the fact.
resource: https://mitsloanreview.com.br/ia-no-setor-financeiro/
tags:
- architecture
- finops
- cloud-computing
- artificial-intelligence
- quality-attributes
- security-controls
- data-governance-quality
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-02T06:47:00-03:00'
sources:
- resource: https://mitsloanreview.com.br/ia-no-setor-financeiro/
  title: IA no setor financeiro
  author: MIT Sloan Management Review Brasil
status: stable
source_url: https://mitsloanreview.com.br/ia-no-setor-financeiro/
source: MIT SMR Brasil
source_type: blog
published: '2026-11-27'
domain: architecture
subdomain: enterprise-architecture
concepts:
- finops
- cloud-computing
- artificial-intelligence
- quality-attributes
- security-controls
- data-governance-quality
selected_by: architecture-lane (PC run)
content: member-session
complete: 'yes'
notion_url: https://app.notion.com/p/42abaf74172d8133aaecd5d71a703edc
foundation_candidates:
- return on investment
- cost allocation
- guardrail
---

## 🎯 Core thesis
Scaling AI in a financial institution depends less on building models than on knowing what each AI workload costs, what return it produces, and whether data, infrastructure and security can grow with it.

## 🧭 Why the author wrote it
The article starts from the fact that AI creates new innovation options, but turning projects into lasting results requires knowing what they cost and how resources are consumed. If the thesis is right, banks should treat cost visibility and value measurement as part of AI delivery, not as a finance step that comes later.

## Innovation needs partners, and cost visibility needs to come with it
The article opens by saying AI expands what companies can innovate, but that building solutions is only half the job. Execution also requires knowing the price of implementation, how resources are used, and what they return.

Partnerships are presented as an accelerator. The article cites a Pagani and Davenport piece in MIT Sloan Management Review (How AI Changes Partner Collaboration) whose analysis of more than 1,000 AI systems in real use suggests organizations reach better ideas faster when they work with external partners, and that AI changes what those alliances deliver.

### Networked partnerships and deployment rates
The author draws on the MIT NANDA report The GenAI Divide: State of AI in Business 2025. In its sample, solutions built with external partners reached deployment in about 67% of cases, against 33% for solutions built internally. The point is that partnership is a delivery pattern, not only a sourcing choice. The article does not explain why the gap exists, and the sample's composition is not described here.

## AI in finance: useful, and expensive to run
The article describes AI already supporting credit operations, customer service, risk management and fraud detection in financial services. It then names the other side of adoption: the institution must control investment and understand what it costs to maintain and expand these solutions.

### Operating cost as a design concern
Running AI at scale means paying for compute, storage and data movement continuously, not once. The article treats this recurring spend as a management problem that sits between engineering and finance, which is the gap the FinOps discipline is meant to close.

## The Ouribank case: from unexplained spend to attributable cost
In 2023, rapid growth raised Ouribank's infrastructure costs by 147%. Without standardized resources or tagging, the bank could not tell what each product cost, calculate ROI, or price services. With e-Core's support, it launched a FinOps project.

The first step was diagnosis: finding what drove the spend and how that consumption related to products. e-Core assessed the bank's FinOps maturity and cloud operating costs, found idle or oversized resources, and identified where storage could match data access frequency. From that, a plan was structured to extend control and support investment planning.

### Cost attribution through tagging
A tag associates a cloud resource with a product and an owner. Tag coverage went from zero to 94% of resources. The article says this gave the bank traceability, showed which products had the heaviest use, and identified who was responsible for optimization. With that, investment planning, pricing and return evaluation had a basis.

> 🔎 Added context: "Tagging" here means metadata labels on cloud resources, which cloud platforms use to group and report spend.

### Results reported
The article reports 60% savings on cloud costs, an 18% increase in availability and processing capacity, and an estimated avoided extra cost of up to US$1 million by the end of 2024. These figures are the bank's own results as reported in the article, not independently verified here.

### Engagement scope
The partnership covered diagnosis, a plan of evolution and spreading good practices across teams. Classifying spend was a central step.

## Market context: AI spend is now part of FinOps
The article cites the FinOps Foundation's State of FinOps 2026, a survey of 1,192 practitioners who manage more than US$83 billion in annual cloud spend. The share who also manage AI spending rose from 31% in 2024 to 63% in 2025 and reached 98% in 2026.

Brazilian banking data is cited next. Febraban's 2026 technology survey projects R$50.4 billion in technology investment this year, of which about R$3 billion is planned for AI, analytics and big data. It reports that 84% of institutions already use AI and generative AI, and that 48% of banks see gains in fraud prevention. The article's quote on this is that the cost of technology is real, but ROI in the sector is strong because of fraud.

## Decision sequencing and the risk of cost-only thinking
Pereira's central warning is about order of operations. Companies enable AI projects first and assess ROI afterward. He also observes that budget tracking still looks at expense lines rather than initiatives, so no one can see what each initiative returns.

> ❌ **Anti-pattern — Enable first, measure ROI later:** Approving and launching AI projects before there is a cost baseline or a return target. **Why people do it:** Pressure to show adoption and speed. **Consequence:** Spend grows without a way to tell which initiatives pay back, and cuts later are made blindly. **Fix:** Attach cost tags and an expected return to each initiative before approval, and track against them.

> ❌ **Anti-pattern — Budgeting by line item, not initiative:** Tracking spend by category (cloud, licenses, staff) rather than by the initiative or product it serves. **Why people do it:** Budget structures and accounting follow categories. **Consequence:** Investment decisions cannot be tied to the outcomes they buy. **Fix:** Map spend to initiatives and products, as the Ouribank tagging did.

Pereira also warns against cutting costs in isolation. Looking at cost without the solution and its return can lead to decisions that harm the business. He argues for end-to-end treatment: technology should be judged on whether it makes financial sense, because every choice carries a trade-off.

> ❌ **Anti-pattern — Cost-only optimization:** Judging AI spend by its size alone. **Why people do it:** Cost is the easiest number to see and cut. **Consequence:** Valuable capabilities get cut, and the institution loses the return it was paying for. **Fix:** Evaluate each workload's cost against the solution it supports and the return it produces.

## Why most organizations struggle to scale
The article cites a Gartner finding that only 22% of organizations have scaled AI across several business units or adopted an AI-first approach, even as investment keeps rising. The author reads this as evidence that moving beyond isolated projects is the hard part.

For Pereira, the starting point for scaling is the data and assets a bank already has. The first step is using that data intelligently, combined with FinOps, looking at cost from end to end, and tying cybersecurity to that view. He describes the combination as a scale formula: cloud infrastructure is elastic and scalable, so teams can test ideas and change direction if one fails.

### Experiments need guardrails
In financial services, experimentation has to run alongside [security controls](/concepts/security/security-controls.md) and data protection. Pereira says end-to-end security investment is needed as guardrails for this.

## Conclusion: scaling is the combination of capability and accountability
The article concludes that expanding AI depends on the ability to build and deploy solutions while knowing the cost of operating them, tracking the return, and ensuring that data, infrastructure and security grow with the solutions. Together, these turn isolated initiatives into sustainable investments.

## 🧠 Mental models
### Tag before you scale
**The model:** Every cloud resource should carry a label tying it to a product and an owner, so spend can be read as the cost of a specific initiative.
**How to apply it:** Before approving a new AI workload, define its tags, owner and expected return, and report spend against them from the first month.

### Enable, measure, then pivot
**The model:** Elastic infrastructure lets teams test an AI initiative cheaply and change course if it fails, but only if each test has a cost baseline and a return target.
**How to apply it:** Run time-boxed experiments with agreed cost and return thresholds, and stop or redirect when the thresholds are missed.

### Data, FinOps and security as one system
**The model:** Scaling AI requires three things moving together: intelligent use of existing data, end-to-end cost control, and security guardrails.
**How to apply it:** Review these three dimensions together at each stage gate rather than as separate workstreams.

## 🔑 Key takeaways
- In the cited NANDA sample, solutions built with external partners reached deployment in about 67% of cases, against 33% for internal builds.
- Ouribank's cloud infrastructure costs rose 147% in 2023 because spend could not be tied to products, which is why it started a FinOps project.
- Raising tag coverage from zero to 94% of resources gave the bank traceability, enabling ROI calculation and service pricing.
- The article reports a 60% cut in cloud costs, an 18% gain in availability and processing capacity, and up to US$1 million in avoided cost by end 2024.
- Pereira argues that companies enable AI projects before evaluating ROI, and that budgets track expense lines rather than initiatives.
- Cutting costs without looking at the solution and its return can damage the business, so cost and value must be assessed together.
- Only 22% of organizations have scaled AI across business units or adopted an AI-first approach, according to Gartner as cited in the article.

## 🏗️ Architecture lens
| Aspect | In this article |
|---|---|
| TOGAF domains | Business (investment, initiatives, ROI, product pricing); Technology (cloud resources, availability, capacity, storage tiering); Data (intelligent use of existing data as the scaling base, cost mapped to products). Application: AI use cases are named but their architecture is not discussed. |
| Scope | Enterprise-wide for cloud spend and product mapping at one bank; the article does not describe a single solution in detail. |
| Stakeholders and concerns | Finance and investment planners (ROI, budget lines); product owners (pricing, accountability); cloud and engineering teams (idle or oversized resources, optimization); security and data protection leads (guardrails); executives (scaling beyond pilots). |
| Frameworks and notations | FinOps is named (through the FinOps Foundation survey and practice). No TOGAF, ArchiMate, BPMN or other modeling notation is named. |

### Decisions and trade-offs
- **Partner versus build:** The article presents external partners as faster to deployment (67% versus 33% in the NANDA sample) and cites Ouribank's use of e-Core. It does not discuss the costs of dependence on a partner.
- **Enable projects first versus assess ROI first:** The article criticizes enabling first, and recommends tying investment to measurable return. The cost of delaying projects to build a baseline is not discussed.
- **Cut cost versus invest for value:** Pereira warns against cost-only cuts and favors judging each choice by the return it produces. He acknowledges the trade-off but does not quantify it.
- **Experimentation speed versus security controls:** Elastic cloud allows test-and-pivot, while financial services require guardrails alongside experiments. The article gives no detail on how the balance is set.
- **Tag coverage target:** Coverage reached 94%, not 100%. The article does not explain how the remaining 6% is handled or what it costs to close the gap.

### Foundations it rests on
- [Enterprise Architecture](/foundations/enterprise-architecture.md) — The article uses this scope to connect investment decisions, cost and return across a whole bank, rather than a single system.
- [Business Architecture](/foundations/business-architecture.md) — Tagging maps cloud spend to products and owners, a business-side view of technology cost, which the article treats as central.
- [Technology Architecture](/foundations/technology-architecture.md) — The Ouribank case works on cloud services and components (idle resources, storage tiers, availability), which this definition covers.
- [Architecture Domain](/foundations/architecture-domain.md) — The article spans business, technology and data concerns, which matches the four-domain split.
- [Business Capability](/foundations/business-capability.md) — The article maps spend to products and initiatives rather than to capabilities, so it stretches this definition only loosely.

## 🏛️ For Kenji
Where this applies: in a Staff Architect role, the tagging and cost-to-product mapping described here is a concrete way to make architecture investment decisions traceable, which fits the business-architecture and governance parts of your MBA. The article's conclusion also suggests a question for your own portfolio: before approving the next AI workload, which product owns it, what does it cost to run each month, and what return is expected? This is my interpretation, not the author's.

## 📚 Reading plan
### From the article
- No links are cited in the article text. Its two external sources are cited by title only; see below.

### To go further
- How AI Changes Partner Collaboration (Margherita Pagani and Thomas H. Davenport, MIT Sloan Management Review) — the source of the partnership argument and the analysis of more than 1,000 AI systems.
- The GenAI Divide: State of AI in Business 2025 (MIT NANDA project) — the source of the 67% versus 33% deployment comparison.
- State of FinOps 2026 (FinOps Foundation) — the survey behind the AI-spend share figures.
- Pesquisa Febraban de Tecnologia Bancária 2026 — the Brazilian banking investment and AI adoption data.
- FinOps practice and tagging for cloud cost allocation — background for the Ouribank case.

## 🔗 Concepts
- [FinOps and cloud cost](/concepts/cloud-infra/finops.md)
- [Cloud computing](/concepts/cloud-infra/cloud-computing.md)
- [Artificial intelligence](/concepts/ai-ml/artificial-intelligence.md)
- [Quality attributes and trade-offs](/concepts/architecture/quality-attributes.md)
- [Security controls](/concepts/security/security-controls.md)
- [Data governance and data quality](/concepts/data/data-governance-quality.md)
