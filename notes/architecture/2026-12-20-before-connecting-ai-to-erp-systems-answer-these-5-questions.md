---
type: Article Summary
title: Before connecting AI to ERP systems, answer these 5 questions
description: Connecting AI to an ERP creates value only with a clear business case, a competitive edge and ready processes
  and data.
resource: https://www.cio.com/article/4261801/before-connecting-ai-to-erp-systems-answer-these-5-questions.html
tags:
- architecture
- application-architecture
- artificial-intelligence
- ai-agent
- data-governance-quality
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-20T06:47:00-03:00'
sources:
- resource: https://www.cio.com/article/4261801/before-connecting-ai-to-erp-systems-answer-these-5-questions.html
  title: Before connecting AI to ERP systems, answer these 5 questions
  author: Eamonn O'Neill
status: stable
source_url: https://www.cio.com/article/4261801/before-connecting-ai-to-erp-systems-answer-these-5-questions.html
source: CIO.com
source_type: blog
published: '2026-12-17'
domain: architecture
subdomain: application-architecture
concepts:
- artificial-intelligence
- ai-agent
- data-governance-quality
- data-model
selected_by: architecture
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/43cbaf74172d817db3efc61756369b43
---

## 🎯 Core thesis
Connecting AI to an ERP system will not create value by itself; value comes only when there is a clear business case and a competitive edge that the AI work is designed to deliver.

## 🧭 Why the author wrote it
The author is an ERP modernization consultant who keeps hearing from CIOs and IT leaders who want AI wired into ERP software, often software deployed many years ago, without a clear problem to solve. If the thesis holds, the right order is to define the business problem first, check whether AI is the right tool, and only then decide how to connect it to ERP data, because cost and complexity rise whether or not value follows.

## Connecting AI to your ERP won't create value by itself. Without a clear business case and a competitive edge, you're just adding cost and complexity.

The author opens by noting that a consultant's typical request is how to make old ERP software compatible with generative and agentic AI. He treats the connection as important, since the typical organization keeps some of its most valuable business data in ERP platforms and that data should be part of virtually every enterprise AI strategy. He then argues that the first question is not technical: what problem is the business trying to solve with AI?

### Enterprise Resource Planning (ERP)
> 🔎 Added context: ERP is a family of business applications that runs core operations such as finance, purchasing and inventory, and records the transactions behind them.

In the article, the ERP is the place where much of the organization's most valuable business data sits. That is why connecting it to AI is treated as central to enterprise AI strategy. The author also points out that many ERP systems were deployed many years, if not decades, ago, so they were not built with generative or agentic AI in mind. Any AI initiative that needs operational data will therefore meet the ERP's age, version and [data model](/concepts/data/data-model.md) early on.

## Don't adopt AI for AI's sake

The author cites a figure that "something like 95% of enterprise AI projects end up failing". He suspects a key reason is that businesses treat AI as a technology in search of a problem, asking "how can we take advantage of AI" rather than "which business challenges can we solve with help from AI". He acknowledges the pressure behind this: executives, boards, shareholders and customers push leaders to lean into AI, and there is a widespread sense that not using AI means being left behind.

### AI for AI's sake
The phrase names the habit of adopting AI because it is fashionable rather than because a defined problem needs it. The article's position is that this habit adds spend and moving parts without a measurable gain. The author's reasoning is that a missing strategy turns AI into a cost centre, which makes the status quo the better option in the short run.

> ❌ **Anti-pattern — AI for AI's sake:** Starting from the technology and looking for a use case afterwards. **Why people do it:** Pressure from executives, boards, shareholders and customers, and a fear of being left behind. **Consequence:** Cost and complexity rise without commensurate value, and the author says this is worse than not using AI at all. **Fix:** Start from a stated business challenge and test whether AI is the right answer to it.

## Questions to ask before deploying AI in ERP environments

To avoid that pitfall, the author says IT leaders should have clear answers to five key questions before they start deploying AI or preparing their ERP environments for AI integrations.

> 📋 **Checklist — Questions to ask before deploying AI in ERP environments**
> - [ ] Which challenges do we need to solve?
> - [ ] Is AI the right solution to those challenges?
> - [ ] Are business processes mature and healthy enough for AI?
> - [ ] Which AI capabilities does our ERP platform support?
> - [ ] What will we do with AI that our competitors can't?

### 1. Which challenges do we need to solve?
The author calls this the most critical question. Stakeholders must be able to state, in clear and specific terms, which problems they expect AI to solve for the business. If they cannot, the author reads it as a sign that the initiative is driven by what everyone else is doing, or by a wish to look innovative.

#### Problem statement
A problem statement names a specific business challenge with enough precision that success can be judged. In this article it is the gate for every later decision: the author ties the rest of the questions back to it. Without it, the choice of model, integration and platform has no reference point.

> ❌ **Anti-pattern — Chasing AI to look innovative:** Launching an AI project because competitors are doing it or because it signals innovation. **Why people do it:** Peer pressure and a desire to appear modern. **Consequence:** The author says this is not a winning strategy, and no success measure exists. **Fix:** Write the challenge down in specific terms before choosing a solution.

### 2. Is AI the right solution to those challenges?
The author notes that AI being able to solve a challenge does not make it the best solution. Simpler automation is sometimes better. As an example he points to SAP, a popular ERP platform, which has long offered scripting, low-code development and robotic process automation (RPA), all usable for automating processes without the complexity or cost of AI.

#### Rule-based automation (scripting, low-code, RPA)
These are tools that automate a process by following explicit rules. The article's example is SAP's long-standing scripting, low-code and RPA features. Their appeal, as the author frames it, is that they automate work without AI's complexity or cost.

> 🔎 Added context: RPA uses software robots that repeat the steps a person would perform in an application, typically following fixed rules.

#### When AI is justified
The author gives two conditions. AI makes sense when a problem requires weighing more variables than simpler automation can handle, or when it involves context that cannot be expressed as code, such as a customer's sentiment. Both conditions are about the nature of the problem, not about whether AI is fashionable.

> ❌ **Anti-pattern — Using AI where simple automation is enough:** Applying a model to a rule-based process. **Why people do it:** AI is the default answer in current discussions. **Consequence:** Added cost and complexity without extra value. **Fix:** Use the simpler automation the ERP already offers, and reserve AI for multi-variable or context-heavy problems.

### 3. Are business processes mature and healthy enough for AI?
Some operational problems come from poorly designed processes or low-quality data. Adding AI, the author says, is likely to make such problems worse. He recommends stepping back to assess overall process maturity and stability before deciding that a given use case suits AI.

#### Process maturity
Process maturity describes how well defined, stable and controlled a business process is. The article treats it as a precondition: an unstable or badly designed process gives AI an unstable base to work on. The author's recommendation is to check it before the use case is approved, not after.

#### Data quality
The article ties process health to data quality. When the data driving a process is low quality, the author expects AI to amplify the problem rather than solve it. The practical implication is that data preparation is part of the AI decision, not a separate later task.

> ❌ **Anti-pattern — Adding AI to a broken process:** Putting AI on top of a poorly designed process or low-quality data. **Why people do it:** AI is expected to fix whatever is wrong. **Consequence:** The author says the problem is likely to get worse. **Fix:** Assess process maturity and data quality first, then decide on the use case.

### 4. Which AI capabilities does our ERP platform support?
The author notes that ERP platforms differ widely in how many AI use cases they support out of the box, mainly depending on how current the platform is. He gives the example of businesses that have adopted SAP's RISE initiative, who can use a wide range of SAP-native AI capabilities that do not run on older SAP versions. In an ideal world, enterprises would modernize their ERP first, but he says this is often not feasible for a variety of reasons, so the practical question is which use cases can be achieved on the existing platform.

#### Native ERP AI capabilities
These are AI features the ERP vendor ships inside the product. The article says they are easy to deploy, but their availability depends on the platform version. The author's point is that native features are not a complete plan for an ERP estate that is out of date.

#### RISE with SAP
RISE with SAP is the initiative the article cites as the route to SAP-native AI. The article does not describe its internals; it uses RISE only as the example of a modernized platform that unlocks native AI features that older SAP versions cannot run.

#### Custom AI integrations and agents on legacy ERP
The author says it is often possible to build complex AI capabilities on top of legacy ERP environments, and that his team does this regularly for SAP customers. The cost is that this may require custom AI integrations or agents, because the vendor offers limited native AI features. He presents this as a workable path, not a compromise.

> ❌ **Anti-pattern — Assuming the ERP can do it natively:** Designing an AI use case around features the current ERP version does not have. **Why people do it:** Vendor roadmaps and product demonstrations make native features look universal. **Consequence:** The plan stalls or slips when the feature is unavailable on the installed version. **Fix:** Check which capabilities the installed platform supports, and plan custom integrations where it does not.

### 5. What will we do with AI that our competitors can't?
The author observes that native ERP AI features are easy to deploy, but that this is also their weakness: competitors can adopt the same features just as easily. Maximizing value, in his view, requires doing things no one else is doing. He argues that custom AI capabilities matter most when they run on top of ERP systems, which hold large amounts of valuable data that is often untapped or under-tapped.

#### Competitive differentiation
Differentiation here means doing something rivals cannot easily copy. The article's argument is that a feature every competitor can buy offers no edge, while custom capabilities built on proprietary ERP data can.

#### Custom AI capabilities
These are AI capabilities the organization builds itself, connected to its own data and processes. The author presents them as the source of advantage, and the ERP's data as the material that makes them distinctive.

> ❌ **Anti-pattern — Relying only on vendor-native AI:** Treating the features every competitor can buy as the whole AI strategy. **Why people do it:** Native features are the easiest to deploy. **Consequence:** No advantage over competitors, since they can deploy the same features. **Fix:** Pair native features with custom capabilities built on the organization's own ERP data.

## Getting the most from ERP-connected AI

The author summarizes that connecting AI models and agents to ERP environments can unlock tremendous value, but that this does not happen automatically. Deploying AI on ERP systems without a clear plan and ROI analysis is, in his words, a recipe for failure. Real value needs a concrete vision of which problems AI can solve with help from ERP data, and of how solving them will benefit the business.

### Business case and ROI analysis
A business case sets out the problem, the expected benefit and the cost, and an ROI analysis compares the return with the investment. The article makes the business case the condition for any ERP-connected AI work, and it treats a missing plan or ROI analysis as the main reason such work fails.

## 🧠 Mental models
### Problem before technology
**The model:** AI is a means to a business end, so the business challenge must be defined before any tool, platform or integration is chosen.
**How to apply it:** Before a project starts, write the challenge in specific terms and check that AI is the cheapest adequate answer, including scripting, low-code and RPA.

### Native features are a shared floor, custom capability is the edge
**The model:** Vendor-native AI features are available to every competitor, so they set a baseline rather than a differentiator.
**How to apply it:** Use native features where they meet the need, and direct custom effort toward capabilities built on the organization's own ERP data.

### Fix the process before adding AI
**The model:** AI amplifies whatever process and data it is given, so poor process design or low-quality data gets worse with AI on top.
**How to apply it:** Assess process maturity and data quality as a gate, and treat both as part of the AI decision.

## 🔑 Key takeaways
- Connecting AI to an ERP system creates value only with a clear business case and a competitive edge; without them it adds cost and complexity.
- The author says using AI without a clear strategy is worse than not using AI at all.
- Simpler automation, such as SAP's scripting, low-code and RPA features, can be better than AI when a problem does not need many variables or context.
- Poorly designed processes or low-quality data are likely to be made worse by adding AI.
- Native ERP AI capabilities depend on platform currency: the author says RISE-based SAP customers get SAP-native AI that older SAP versions cannot run.
- Custom AI integrations and agents on legacy ERP environments are feasible, though the vendor offers limited native AI features.
- Native features are easy for competitors to copy, so the author places the competitive edge in custom capabilities built on untapped ERP data.

## 🏗️ Architecture lens
| Aspect | In this article |
|---|---|
| TOGAF domains | Application (ERP platforms, AI integrations and agents); Data (business data held in ERP platforms); Business (business challenges, process maturity, competitive advantage); Technology (ERP version and platform currency, the RISE route). |
| Scope | Segment or capability: the article's subject is ERP-connected AI use cases. It sits within an enterprise AI strategy, which it mentions but does not design. |
| Stakeholders and concerns | CIOs and IT leaders, who receive the requests and face pressure; other executives, boards, shareholders and customers, who push for AI; business stakeholders, who must state the problems. Concerns: cost, complexity, value, competitive edge and feasibility on legacy platforms. |
| Frameworks and notations | None named. |

### Decisions and trade-offs
- **Native ERP AI vs custom AI integrations or agents:** Native features are easy to deploy but available to competitors, and depend on platform version. Custom integrations are harder to build but can differentiate and can run on legacy ERP. The author's recommendation is to pair native features with custom capability where competitive value is at stake, and to accept the custom cost where native features are missing.
- **AI vs simpler automation (scripting, low-code, RPA):** AI handles many variables and context that code cannot represent, at higher cost and complexity. The author recommends simpler automation unless those conditions hold.
- **Modernize the ERP vs build AI on legacy platforms:** The author says modernization is the ideal but is often not feasible, so building on the existing platform is a practical option, with the cost of custom integrations.
- **Automate with AI now vs fix processes and data first:** Adding AI to immature processes or low-quality data is likely to worsen them. The author's implied choice is to assess and repair process maturity and data quality before approving the use case.

### Foundations it rests on
- [Application Architecture](/foundations/application-architecture.md) — The article applies this to ERP platforms and AI integrations, but never uses the term; its focus is the ERP as an application estate.
- [Data Architecture](/foundations/data-architecture.md) — The article treats ERP-held business data as the main asset for AI, which fits this definition's data assets; it does not discuss data structures in detail.
- [Business Architecture](/foundations/business-architecture.md) — The article discusses business challenges and process maturity, which touch this definition, but it does not use capabilities as the unit of analysis, so the fit is loose.
- [Technology Architecture](/foundations/technology-architecture.md) — The article uses platform currency (for example RISE) as the determinant of available AI features, a technology-service concern, but it does not describe the technology stack.

## 🏛️ For Kenji
Your architecture work often sits where an AI request meets an existing system of record, and this article is a useful checklist for that moment: problem first, then the simplest adequate tool, then process and data readiness, then platform capability. It also touches governance and the business case, which fit the MBA disciplines of value and strategy. This is your interpretation, not the author's: how would you set an architecture gate that forces these five questions to be answered before any AI integration design starts, and who should own the answers?

## 📚 Reading plan
### From the article
- [MIT report on generative AI pilots, cited as the source of the 95% figure](https://fortune.com/2025/08/18/mit-report-95-percent-generative-ai-pilots-at-companies-failing-cfo/) — Read for the evidence behind the failure rate the author cites.
- [What is RISE with SAP](https://www.sap.com/products/erp/rise/what-is-rise-with-sap.html) — Read to see the platform route the author links to native SAP AI features.
### To go further
- Architecture as options — Useful for deciding when to defer an AI integration until the platform or process is ready.
- Strangler fig migration — A way to move a legacy ERP-adjacent system gradually, relevant to the author's legacy-platform question.

## 🔗 Concepts
- [Artificial intelligence](/concepts/ai-ml/artificial-intelligence.md)
- [AI agent](/concepts/ai-ml/ai-agent.md)
- [Data governance and data quality](/concepts/data/data-governance-quality.md)
- [Data model (relational, document, graph)](/concepts/data/data-model.md)
