---
type: Article Summary
title: Should CIOs wait for agentic AI before replacing their ERP?
description: Waiting for AI maturity before an ERP replacement is a costly choice; fund data, process and people foundations
  now, then modernize in phases.
resource: https://www.cio.com/article/4255835/should-cios-wait-for-agentic-ai-before-replacing-their-erp.html
tags:
- architecture
- application-architecture
- data-governance-quality
- human-in-the-loop
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-05T06:47:00-03:00'
sources:
- resource: https://www.cio.com/article/4255835/should-cios-wait-for-agentic-ai-before-replacing-their-erp.html
  title: Should CIOs wait for agentic AI before replacing their ERP?
  author: Charlotte McCormick
status: stable
source_url: https://www.cio.com/article/4255835/should-cios-wait-for-agentic-ai-before-replacing-their-erp.html
source: CIO.com
source_type: blog
published: '2026-12-03'
domain: architecture
subdomain: application-architecture
concepts:
- data-governance-quality
- human-in-the-loop
- attack-surface
- architecture-governance
selected_by: architecture-lane
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/42dbaf74172d817f9570c0b26869e467
foundation_candidates:
- enterprise-resource-planning-erp
- legacy-system
- forward-deployed-engineer
---

## 🎯 Core thesis
Waiting for agentic AI to mature before replacing an aging ERP is not a neutral choice: it keeps the business exposed to risks it already carries and blocks the data and process foundation that any later AI capability depends on, so CIOs should fund those foundations now and modernize in phases.

## 🧭 Why the author wrote it
The author starts from a manufacturing company that paused its ERP replacement a year earlier to wait for AI to mature, and is still waiting while the market moves on. If the thesis is right, the CIO's question changes from "when will AI be ready?" to "what can we fund now that pays off under any AI scenario, and in what order?"

## Thinking of waiting for AI to settle down before replacing your ERP? You might want to get your data and processes in shape while your rivals aren't looking.

The article opens with a manufacturer that put its search for an ERP replacement on hold, "saying it was waiting for AI to mature before committing millions of dollars to a platform overhaul." The author's comment is short: "It's still waiting." In the meantime the market has not paused. When commodity costs shift and leadership needs to update pricing, or when unexpected supply chain bottlenecks hit, the company cannot act quickly enough. It runs aging on-premises systems with integrations that do not run in real time, and its competitors reach operational data first.

### ERP modernization
> 🔎 Added context: An ERP (enterprise resource planning) suite is the core business system that holds a company's finance, procurement, inventory and operations records. Replacing one is a multi-year program that touches almost every business process.

The author says that in conversations with clients at Argano, a pause "almost always starts with genuine uncertainty." The first question is whether the architecture will be obsolete by go-live: "Nobody knows what AI will be capable of six months from now," and "a foundational ERP modernization takes a year or more." The second is cost: "If AI keeps speeding up technology, won't the project be cheaper next year?" The author calls this "a two-for conversation," and says both halves point toward waiting.

### Waiting is never neutral
The author accepts that pausing "feels cautious and fiscally sound." The argument is that waiting is never neutral. When an organization pauses, it is making an active choice to keep the business exposed to the risks already in its current environment and to the risks "lurking around the corner."

## Every month on the old system has a price

The size of that exposure depends on where the architecture stands today. If the company runs an antiquated on-premises ERP with lapsed vendor support, or a platform whose maintenance deadlines are approaching, then waiting becomes "a bet that nothing breaks before you move." The author says the bet exposes the company on two fronts: security and people.

### Security exposure of a legacy footprint
The author writes that "we are in an agentic world where cybersecurity events are climbing," and that running on a legacy footprint "simply leaves your perimeter vulnerable longer." The longer the old system stays in service, the longer the known weaknesses of that system remain part of the [attack surface](/concepts/security/attack-surface.md).

### Key-person risk in the workforce
Older environments, the author says, "often depend on a few key people who customized the system themselves decades ago and are the only ones who can support it." That workforce is retiring. When those people leave, the institutional knowledge leaves with them, which "turn[s] basic system stability into an ongoing liability."

### Sudden failure and the quiet drain
Sometimes the friction surfaces abruptly, through "a security breach, or a sudden hardware failure that forces IT staff onto secondary markets like eBay just to source vintage replacement parts that vendors stopped manufacturing years ago." More often the cost is "a quiet drain on your balance sheet." Every hour that engineering talent spends on temporary fixes to a platform the company must eventually leave "builds zero equity for the enterprise."

> ❌ **Anti-pattern — patching the platform you must leave:** Spending engineering time on temporary fixes for a legacy system that the company already plans to replace. **Why people do it:** the old system still has to run while the replacement is on hold (implied by the article). **Consequence:** the effort builds no lasting value and drains the balance sheet quietly. **Fix:** stop deferring the foundation work and put the replacement on a funded, phased plan.

## Going second only works if you can still jump

The article takes on the second-mover argument that many executives use to justify waiting: "let the early adopters absorb the initial hits, test the bleeding edge and stumble through the rough spots." Once the market settles, the late mover steps in, learns from their missteps and leapfrogs the field. The author accepts the theory but adds the condition: "leapfrogging requires a stable surface to jump from."

### Second-mover advantage
Second-mover advantage is the idea that entering a market after early adopters have paid the cost of experimentation can be cheaper and better informed. In the article, it works only if the late mover already has a sound base to act from. Without that base, the advantage turns into a longer wait with no way to move quickly once the market is ready.

> ❌ **Anti-pattern — assuming you can jump later:** Treating a pause as a strategy to leapfrog later while the core stays fragmented. **Why people do it:** second-mover advantage is "an attractive strategic premise" that spares the organization early risk. **Consequence:** with "nowhere to land," the company cannot innovate fast enough once the market moves. **Fix:** build a modernized foundation and structured data you can trust before expecting to leapfrog.

### Fragmented applications and trapped data
The author writes that "if your core applications are fragmented and your data is trapped in disconnected silos, there is nowhere to land." Without a modernized foundation and trusted structured data, the company cannot move at the pace it needs.

### Talent
The effects show up first in hiring. Skilled professionals want to build competencies that "will matter for the next decade." Bringing them into "an antiquated technology stack" makes high-caliber hiring "substantially harder." Teams on old systems spend their days on "manual administrative overhead" rather than on complex enterprise challenges.

### Customer expectations
The author notes that customers do not judge the business against its internal roadmap. Their daily experience with AI is "responsive, fluid and intuitive," and buyers bring those expectations into every transaction. If core operations cannot keep up, the friction appears as "slipping lead times and missed delivery commitments." When a competitor modernizes first and unifies its data, "buyers will naturally migrate where doing business is easier."

> ❌ **Anti-pattern — deciding on internal readiness alone:** Judging modernization only by this quarter's budget, how stretched the teams are, or how ready the organization feels internally. **Why people do it:** the article says the discussion is "almost always inward-looking," so these objections come up first. **Consequence:** the company misses the customer-facing cost of delay, which shows up as slower lead times and missed deliveries. **Fix:** weigh customer-facing impact in the decision, as the article's prioritisation does.

## What to build while the technology settles

The author stresses that modernization "is not an all-or-nothing proposition." A CIO does not have to replace every legacy system at once. The article's suggested method is to prioritise work by "evaluating impact, complexity and operational risk."

### Deferring what does not touch customers or supply
The author argues that "a back-end financial system is safe to put off if it sits insulated from dynamic customer touchpoints and fast-moving supply networks." The logic is that "if an application does not directly govern the speed of customer fulfillment or market adaptability, placing it lower on the roadmap is entirely reasonable." The author frames this as an argument that "you could make", so it is a conditional deferral, not a blanket rule.

### Fund the foundations that pay off under any platform
The author holds that "waiting on technology that has not arrived yet is a distraction." The practical approach is to fund foundational capabilities that deliver value "regardless of which AI platforms eventually dominate." The article names three.

### Data foundation
> 🔎 Added context: Data governance means setting ownership, policies and standards for how data is managed and used, so that the data can be trusted.

The first foundation is the data foundation. The company must "organize, standardize and govern" operational data until the business can use it reliably. The author writes that "every autonomous capability, every predictive forecast and every workflow automation depends on structured data you can trust." If that foundation is unstable, "autonomous tools cannot help you."

### Honest inventory of business processes
The second priority is "an honest inventory of your business processes." Even a simple assessment, held against industry best practices, shows where workflows are bottlenecked and where operations need to change. From that, the company can design a realistic future state, including "the specific operational domains where humans may eventually no longer need to be involved in routine mechanical steps."

### People and cybersecurity
Because "process changes ultimately land on people," the third priority is preparing the organization. Executive leadership must align on the strategic vision, and HR must plan for "workforce upskilling, cross-training and realignment." Together with a stronger cybersecurity posture, the author says these are "foundational investments that pay dividends under any technology scenario."

### Presenting the roadmap to the board
> ❌ **Anti-pattern — overselling the future:** Presenting autonomous AI as an imminent replacement for the current enterprise software, or dismissing the board's caution. **Why people do it:** boards "keep hearing headlines about autonomous tech changing enterprise software overnight," and the pressure to respond is strong. **Consequence:** the roadmap loses credibility with the people who must fund it. **Fix:** present "a phased transformation that meets the business where it stands today," grounded in "business reality rather than technology hype."

The article gives two starting points. For a company on an end-of-life legacy core, stage one is to "modernize that foundation so the business can operate reliably." For a company that has already moved its core workloads to the cloud and put productivity tools into employee workflows, the conversation becomes "so what's next?" From there, the company examines the business "workflow by workflow, starting with the highest-impact processes," and introduces autonomous capabilities systematically. The author says this framing lets leadership see both "the operational liabilities of standing still" and the value delivered at each milestone.

## The early mover and the enterprise still waiting

Boards often push back on modernization schedules by pointing to market volatility. They have seen enterprises that rushed into early generative experiments "a year ago" watch those initiatives stall, and some are now "quietly shelving large portions of that work." The author calls this skepticism "fair," and agrees that "moving forward without architectural discipline can be an expensive mistake."

### The early-mover client
The author describes an enterprise client that moved to modernize on the leading edge. It moved quickly, hit rough edges, and scrapped experiments that "will never see the light of day." Asked whether it should have waited, the author answers: "No. Definitely not." Its operational maturity now puts it "miles ahead" of competitors that stayed on the sidelines.

> ❌ **Anti-pattern — treating transformation as a technical deployment:** Seeing modernization as a software rollout to be completed by IT. **Why people do it:** the article does not say this directly; it is the framing the author argues against. **Consequence:** the change does not reach how the work is done. **Fix:** treat transformation "as an operational evolution," as the early-mover client did.

### Operational evolution with forward-deployed engineers
> 🔎 Added context: A forward-deployed engineer is an engineer who works embedded with a business team, on site, to build solutions for the workflows that team owns.

The client ran department-by-department skill assessments inside its human capital management platform. It looked for employees who "intuitively understood new ways of working." It paired each of them with a forward-deployed engineer. Together the pairs "evaluate specific business workflows, build automated solutions around trusted data and maintain human oversight right where it matters most."

### Human oversight
The article's phrase "maintain human oversight right where it matters most" is the only governance point the author makes about automation. It means that autonomy is added to specific workflows, with people still reviewing the parts of the process where the stakes are highest. The article does not describe how that oversight is implemented.

### Productivity tools as step one
The author compares the client with an organization that is "still trying to decide how to distribute basic productivity assistants to its workforce." Giving staff initial tools is "a positive first step, but it is only step one." Step two is to measure how the tools affect execution, identify the internal champions who are pioneering new operating habits, and turn them into "the talent that guides your next stage of growth."

> ❌ **Anti-pattern — stopping at productivity tools:** Treating the distribution of AI assistants as the transformation itself. **Why people do it:** it is a visible, low-risk first move. **Consequence:** no one measures impact, and no champions emerge to redesign the work. **Fix:** measure execution impact and build on the internal champions the tools create.

### The manufacturer, still waiting
The article returns to the manufacturer. Its ERP search is on hold, and it remains "tethered to an aging, disconnected environment, hoping that by standing still, the future will somehow become easier to navigate." The author closes with: "We'll see how things unfold for them."

## 🧠 Mental models
### Waiting as an active choice
**The model:** Pausing a modernization is a decision with its own exposure, not a default with no cost. The organization keeps the risks of its current environment, plus the risks of the environment it is moving toward.
**How to apply it:** When someone proposes to wait, list which risks are carried forward during the wait (security, staffing, customer lead times) and which opportunities are lost.

### Stable surface before the leap
**The model:** A second mover can only jump from a stable base. Fragmented applications and silos leave nowhere to land.
**How to apply it:** Before counting on a later jump, check whether the core applications and data are stable enough to support it.

### Phased by impact, complexity and risk
**The model:** Modernization is sequenced, not all-or-nothing. Work is ranked by its impact on customer fulfillment and market adaptability, its complexity and its operational risk.
**How to apply it:** Defer systems that are insulated from customer touchpoints and supply networks, and fund the foundations first.

## 🔑 Key takeaways
- Waiting is an active choice that keeps the business exposed to its current security and workforce risks.
- Legacy systems that depend on a few retiring experts turn basic stability into an ongoing liability.
- The second-mover advantage requires a modernized, structured-data base to leapfrog from.
- Customers judge the business on their AI-shaped expectations, so delay shows up as slower lead times and missed deliveries.
- The first funding priorities are the data foundation, an honest process inventory, and preparing people and security, all of which pay off under any AI platform.
- A back-end financial system can be deferred if it is insulated from customer touchpoints and fast-moving supply networks.
- The early-mover client treated transformation as an operational evolution, pairing employees with forward-deployed engineers and keeping human oversight where it matters most.

## 🏗️ Architecture lens
| Aspect | In this article |
|---|---|
| TOGAF domains | Business (capabilities, processes, workforce and HR); Data (silos, governance, a trusted data foundation); Application (the ERP, fragmented core applications, integrations that do not run in real time); Technology (on-premises systems, end-of-life platforms, cloud transition, perimeter security) |
| Scope | Enterprise. The roadmap goes to the board and spans HR, security, operations and customers, while the prioritisation is done workflow by workflow inside it. |
| Stakeholders and concerns | CIO and executive leadership (uncertainty and cost of the ERP decision); the board (volatility and the risk of early experiments); HR (workforce upskilling and retirement of key staff); security (perimeter exposure); engineering staff (manual overhead and temporary fixes); customers and buyers (lead times and delivery commitments); prospective hires (modern tooling) |
| Frameworks and notations | None named |

### Decisions and trade-offs
- **Wait for AI maturity vs. modernize now:** The author recommends modernizing now. The cost is budget and disruption in the short term, weighed against the risks of staying on the current environment.
- **Big-bang replacement vs. phased transformation:** The author recommends phasing, prioritised by impact, complexity and operational risk. The cost is that less critical systems stay in service longer, such as the back-end financial system if it is insulated.
- **Fund foundations now vs. fund visible AI features now:** The author recommends funding the data foundation, process inventory, and people and security first, because they pay off under any platform. The cost is that the visible AI value arrives later.
- **Workflow-by-workflow autonomy after the cloud move:** The author recommends introducing autonomous capabilities one workflow at a time, starting with the highest-impact processes, once the core is stable. The cost is a slower path to broad automation.
- **Leading-edge modernization with forward-deployed engineers:** The early-mover client moved quickly and paired employees with engineers. The cost was scrapped experiments and rough edges, which the author judges worth paying.

### Foundations it rests on
- [Enterprise Architecture](/foundations/enterprise-architecture.md) — The article treats the whole company as one scope, aligning processes, data, people and technology to a board-level strategy and steering phased change.
- [Enterprise](/foundations/enterprise.md) — The article speaks of the company as one organization whose boards, HR, security and operations must move together.
- [Business Architecture](/foundations/business-architecture.md) — The "honest inventory of your business processes" maps to this definition, although the article speaks of processes and workflows rather than capabilities.
- [Application Architecture](/foundations/application-architecture.md) — The ERP, fragmented core applications and non-real-time integrations are the application estate the article describes.
- [Data Architecture](/foundations/data-architecture.md) — The article's "data foundation" is narrower than the definition: it covers organizing, standardizing and governing operational data, not the full set of data assets.
- [Technology Architecture](/foundations/technology-architecture.md) — The on-premises, end-of-life and cloud-transition discussion is the technology estate the article reasons about.
- [Architecture](/foundations/architecture.md) — The article uses "architecture" loosely for the current systems landscape and its future obsolescence, not for the formal definition of the fundamental concepts of a system.

## 🏛️ For Kenji
Your interpretation, not the author's: in your work on staff-level architecture, this article is a strong case for framing the ERP decision as a portfolio of funded foundations rather than a single go or no-go choice, which fits the [architecture-governance](/concepts/architecture/architecture-governance.md) and transformation disciplines of your MBA. The open question it raises is how you would show a board the cost of waiting in numbers, since the article makes the case qualitatively and gives no figures for the cost of delay.

## 📚 Reading plan
### From the article
- The article cites no links.
### To go further
- Strangler fig pattern for incremental migration of legacy systems — a concrete technique for the phased replacement the article recommends.
- Architecture Tradeoff Analysis Method (ATAM) — a structured way to weigh the wait-versus-modernize and phasing decisions against quality attributes.
- Data governance and metadata management — the practices behind the "govern your operational data" priority.
- TOGAF architecture domains (Business, Data, Application, Technology) — the frame used in the architecture lens, to place the ERP decision within a full architecture view.

## Concepts
- [Data governance and data quality](/concepts/data/data-governance-quality.md)
- [Human-in-the-loop](/concepts/ai-ml/human-in-the-loop.md)
- [Attack surface](/concepts/security/attack-surface.md)
- [Architecture governance](/concepts/architecture/architecture-governance.md)
