---
type: Article Summary
title: 'Beyond the Architecture Diagram: Understanding How Legacy IT Complexity Takes Root'
description: Legacy IT complexity grows from past choices made under their own pressures, so mapping must explain how the
  estate took shape.
resource: https://www.architectureandgovernance.com/uncategorized/beyond-the-architecture-diagram-understanding-how-legacy-it-complexity-takes-root
tags:
- architecture
- enterprise-architecture
- architecture-diagrams
- technical-debt
- application-portfolio
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-13T06:47:00-03:00'
sources:
- resource: https://www.architectureandgovernance.com/uncategorized/beyond-the-architecture-diagram-understanding-how-legacy-it-complexity-takes-root
  title: 'Beyond the Architecture Diagram: Understanding How Legacy IT Complexity Takes Root'
  author: Lisa Woodall
status: stable
source_url: https://www.architectureandgovernance.com/uncategorized/beyond-the-architecture-diagram-understanding-how-legacy-it-complexity-takes-root
source: Architecture & Governance Magazine
source_type: blog
published: '2026-12-09'
domain: architecture
subdomain: enterprise-architecture
concepts:
- architecture-diagrams
- technical-debt
- application-portfolio
selected_by: architecture
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/435baf74172d81fcb17ad14da8655d91
---

## 🎯 Core thesis
Mapping a legacy IT estate is necessary, but the map only helps once you understand how each system came to exist, because today's trade-offs become tomorrow's legacy.

## 🧭 Why the author wrote it
The author starts from a CEO who asked for a forensic review of the IT estate, which led to a three-month mapping exercise and an A0 poster of 600 boxes. She argues that the finished picture is where the more useful conversation begins, and that AI roadmaps are about to add many new boxes. If she is right, a simplification roadmap should be judged by whether it reduces the causes of complexity, not by how tidy the diagram looks.

## Opening (untitled in the original)
The author asks what the biggest diagram ever put on a wall was (hers had 600 boxes). Architects have their own version: a senior person asks "what have we actually got?", and the architect chases owners and costs until the estate fits on one page. She says architects are good at this part, but the more interesting conversation starts after the picture is finished, and that conversation is often skipped. With AI "going onto so many roadmaps", she writes, "we're about to draw a lot of new boxes."

The passage is an extract from her book, *Whatever Next?*. It comes from Rewire, "one of The Five Human Lenses of Transformation™", and it begins with a CEO.

### The Five Human Lenses of Transformation
The book organises its ideas through five lenses, and this extract comes from Rewire. The article names the other four as Reflect, Reimagine, Reframe and Reconnect, and says they "get into what surrounds the diagram: the conversations we avoid, and the people who live with what we design." The article does not define the lenses further, so treat them as the author's own framework and as signposts to the book, not as a standard method. She describes Rewire as the lens architects will feel most at home in.

## Extract from Whatever Next?
The CEO had returned from a Group role and believed that legacy systems were strategic risk, not just technical debt. He said: "We need a forensic review of our IT estate. Replatform. Simplify. Sort it out once and for all." He also said that "Every system holds some form of data, linked to some form of business process," and that "the legacy will hold us back if we're serious about innovation."

### Legacy as strategic risk
The CEO's conviction is the premise for the whole exercise. Technical debt is the future cost of earlier shortcuts; here the CEO treats the estate as a business risk that limits innovation, which is why the review covers the whole estate and not one codebase.

> 🔎 Added context: Technical debt is the extra future cost created by choosing a quick solution now instead of a better one. The article uses the term only in passing, in its "not just technical debt" phrasing.

### Capability mapping of the estate
The mandate became a three-month deep dive in which "hundreds of systems were codified into capabilities, mapped to business functions, and evaluated for ownership, risk, and cost." The mapping starts from what the business does and then asks which systems support each capability, who owns them, and what they cost. This is the step that makes orphaned and under-supported systems visible.

### The A0 estate picture
The estate was colour-coded on an A0 printout. It "ended up hanging in every CEO's office" and became the visual anchor for a simplification roadmap across every business unit, which "exposed every under-supported application and orphaned service." The author treats the picture as a decision tool, but also as a starting point, not an endpoint.

> 🔎 Added context: A0 is the largest standard ISO sheet size, 841 × 1189 mm, so the printout is a wall-sized poster.

> ❌ **Anti-pattern — Skipping the history:** stopping at the finished picture and asking only "what have we got?". **Why people do it (implied):** the diagram is the visible deliverable. **Consequence:** the question "how did we get here?" never gets asked. **Fix:** after the map, ask how each system came to exist and who championed it.

### Baselining a legacy estate
The author lists the pain points of a baseline:

- the blurred lines between business-owned and IT-owned systems
- the "what counts as an application?" rabbit holes.
- the buried costs in fixed-vs-variable supplier contracts
- the ghosts of systems past, running on expired assumptions.

She calls this understanding "non-negotiable": "you can't simplify what you haven't made visible, you can't replatform what you don't understand." She also warns that "you can't credibly launch into a new digital future without acknowledging the complexity you're still carrying."

> 🔎 Added context: A fixed-price supplier contract charges a set amount regardless of use, while a variable one charges by usage. Costs can therefore sit inside contract terms rather than in an obvious line item.

> ❌ **Anti-pattern — Migrating before mapping:** starting to replatform or simplify before the estate is understood. **Why people do it:** not stated in the article. **Consequence:** "you can't replatform what you don't understand", so the migration rests on guesses. **Fix:** invest in mapping before migrating.

### Tacit knowledge and the limits of tooling
Behind every system is "a contract, a workaround, or a piece of tacit knowledge that no one had written down." The author accepts that tooling has improved, "including survey-based discovery and auto-generated visualisations", but says "none of it replaces the need for deep, human-led understanding." The work is "exhausting, yet necessary."

> ❌ **Anti-pattern — Tooling as a substitute for understanding:** relying on survey-based discovery or auto-generated visualisations as if they produce understanding. **Why people do it (implied):** the tools are fast and the output looks complete. **Consequence:** undocumented contracts, workarounds and tacit knowledge stay hidden. **Fix:** pair the tools with deep, human-led investigation.

### Mapping before migrating as posture
The author says the lesson was "about posture", not about tools or processes: "The clarity to say: legacy will not be ignored. The courage to invest in mapping before migrating. And the humility to realise that even now, few people know the whole shape of the estate." The article presents these three qualities as the posture needed, but does not describe how to build them.

> 📋 **Checklist — Posture before a legacy programme**
> - [ ] Clarity: legacy will not be ignored.
> - [ ] Courage: invest in mapping before migrating.
> - [ ] Humility: even now, few people know the whole shape of the estate.

*From Whatever Next? by Lisa Woodall, pages 140 to 142. © 2025 Lisa Woodall.*

### A Clear Tech Baseline
#### The recurring picture
The author has seen this picture before: "The spaghetti diagram. The sprawling landscape. Too many boxes. Too many lines." She describes a tech estate with "too much overlap, too little support, and no single source of truth," and calls it "a corporate rite of passage." Her point is that the picture is common, so it is worth asking how it arose.

#### How complexity takes root
Every box on the diagram "once had a champion. A sponsor. A business case." The article lists the routes to complexity: fixes for burning problems; tactical systems that lingered; promises from sales teams; "strategic platforms" that failed to scale; remnants of mergers where integration was "postponed. Indefinitely."; tools that suited one business unit but not the enterprise; and ageing systems kept alive because "someone, year after year, made the case not to upgrade." Most of these were created by people "facing pressures similar to the ones we face today."

> ❌ **Anti-pattern — Hindsight judgement:** condemning past legacy decisions from today's vantage point. **Why people do it:** the article says it is "easy" to do. **Consequence:** blame replaces learning, and the constraints that shaped the choice are lost. **Fix:** hold the history in mind and judge decisions against the information and constraints of their time.

#### Today's trade-offs become tomorrow's legacy
The author's warning is that a roadmap can repeat the problem: "we'll rewire and redraw the same picture in a different tool, with slightly shinier boxes and slightly more tangled lines."

> ❌ **Anti-pattern — Pruning the branches:** removing visible symptoms without addressing the root cause. **Why people do it:** not stated in the article; it is implied that the visible branches are easier to see and to cut. **Consequence:** the complexity regrows in new form. **Fix:** address the root, not just the branches.

> 📋 **Checklist — Pause before approving a simplification roadmap**
> - [ ] Am I creating coherence or just changing complexity?
> - [ ] Am I addressing the root, or just pruning the branches?
> - [ ] Will this help the next person in my role or leave them more to untangle?

The author closes this section with: "Don't just clean up and rewire the past. Create a path that the future doesn't have to clean up after."

## Pick one box
The article suggests picking the box everybody complains about, finding out who championed it, and asking what they hoped for and what was going on when they said yes. The author predicts that conversation will tell you more than the diagram. It then asks you to consider the last thing your architecture board approved: "Who will be standing in front of that box in ten years' time, and what would you want them to know?" It ends by pointing to the book, which covers the other four lenses and the conversations and people around the diagram.

## 🧠 Mental models
### Today's trade-offs become tomorrow's legacy
**The model:** Each design choice is made under the pressures of its time and becomes a constraint for the people who come later.
**How to apply it:** When approving a change, ask what it will leave the next person in the role to untangle.

### You can't simplify what you haven't made visible
**The model:** Visibility is a precondition for change: unmapped systems cannot be simplified, and undocumented ones cannot be replatformed.
**How to apply it:** Before any migration, establish the baseline, including owners, costs, contracts and the tacit knowledge behind each system.

### Coherence, not churn
**The model:** A roadmap should create coherence rather than move complexity around, and should address the root rather than the branches.
**How to apply it:** Run the three questions in the checklist before approving the roadmap.

## 🔑 Key takeaways
- Mapping the estate answers "what have we got?", but the author argues the more useful question is "how did we get here?"
- Every legacy system once had a champion, a sponsor and a business case, so past decisions should be judged against the pressures of their time.
- The CEO framed legacy as strategic risk that would hold back innovation, not only as technical debt.
- Contracts, workarounds and tacit knowledge sit behind systems and are often undocumented, so tooling does not replace human-led understanding.
- Map before migrating: "you can't replatform what you don't understand."
- Test a roadmap with three questions: coherence or churn, root or branch, and whether it helps or burdens the next person.
- The author expects AI roadmaps to add many new boxes; redrawing the same sprawl in a new tool does not reduce it.

## 🏗️ Architecture lens
| Aspect | In this article |
|---|---|
| TOGAF domains | Business: capabilities, business-owned versus IT-owned systems, business units. Application: the systems inventory, "what counts as an application?", replatforming and simplifying. Technology: the "Clear Tech Baseline" heading and replatforming, touched lightly. Data: only in passing ("every system holds some form of data"). |
| Scope | Enterprise-wide: the whole estate, a roadmap across every business unit, and a poster hung in every CEO's office. |
| Stakeholders and concerns | CEO: legacy as strategic risk and a barrier to innovation. Architects: making the estate visible and steering the roadmap. Champions and sponsors of past systems (implied): why they funded them. Roadmap approvers and the next person in the role: coherence, root causes and inherited complexity. Owners of supplier contracts (implied): costs hidden in contract structure. |
| Frameworks and notations | None named. The author refers to her own framework, The Five Human Lenses of Transformation™. The A0 printout is a format, not a notation. |

### Decisions and trade-offs
- **Invest in mapping before migrating:** The options are to start replatforming and simplifying at once, or to map the estate first. The author recommends mapping first, which was a three-month, "exhausting" exercise, and argues that migration without understanding is blind. The cost is time and sustained human effort.
- **Human-led understanding over tooling:** The options are to rely on survey-based discovery and auto-generated visualisations, or to add deep, human-led understanding. The author says tooling helps but "none of it replaces" human understanding. The cost is slower, people-intensive work.
- **Legacy as strategic risk, not only technical debt:** This is the CEO's framing, which the article presents without contest. The article does not weigh what this broader, business-wide review costs compared with an engineering-only fix.
- **Keep, kill or invest:** The article sets out this choice but gives no decision rule, only three questions to pause and ask. The cost is that the judgement stays with the approver.

### Foundations it rests on
- [Business Capability](/foundations/business-capability.md) — The article's "codified into capabilities, mapped to business functions" uses the capability as the unit of the estate map, which matches the working definition.
- [Enterprise Architecture](/foundations/enterprise-architecture.md) — The whole-estate picture and the roadmap spanning every business unit are enterprise scope, consistent with the definition.
- [Application Architecture](/foundations/application-architecture.md) — The article uses "application" in the everyday sense of any system and asks "what counts as an application?", which is looser than the foundation's focus on how applications are structured and interact.

## 🏛️ For Kenji
*This is your interpretation, not the author's.* The mapping and roadmap-approval questions apply directly to the portfolio work a Staff Architect leads, and the AI point suggests that AI governance decisions will add boxes to estates that are already tangled. The MBA angle is governance and strategy: which past decisions now act as constraints. The question it raises for you is: when your board approves the next AI platform, what would a future architect need to know to see how it was chosen?

## 📚 Reading plan
### From the article
- [Whatever Next? is available on Amazon](https://www.amazon.co.uk/dp/B0FT793B7L) — The full book, where the author develops the extract and the other lenses.
### To go further
- Application portfolio rationalisation — How teams decide what to keep, replatform, consolidate or retire, which is the roadmap question the article raises.
- The other four lenses (Reflect, Reimagine, Reframe, Reconnect) — The article says they cover the conversations and people around the diagram.

## 🔗 Concepts
- [Architecture diagrams and diagram-driven design](/concepts/architecture/architecture-diagrams.md)
- [Technical debt](/concepts/software-engineering/technical-debt.md)
- [Application portfolio](/concepts/architecture/application-portfolio.md)
