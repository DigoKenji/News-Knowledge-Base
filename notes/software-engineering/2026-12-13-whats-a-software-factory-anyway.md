---
type: Article Summary
title: What’s a “software factory” anyway?
description: The author argues the 2026 'software factory' wave is mostly better developer tooling, after a long history of
  failed factories.
resource: https://newsletter.pragmaticengineer.com/p/what-is-a-software-factory
tags:
- software-engineering
- ai-agent
- agent-harness
- multi-agent-orchestration
- context-engineering
- human-in-the-loop
- ci-cd
- software-testing
- verification-tax
- automated-reasoning
- version-control-code-review
- software-requirements
- software-engineering
- observability
- sdlc
- software-factory
- ralph-loop
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-13T06:47:00-03:00'
sources:
- resource: https://newsletter.pragmaticengineer.com/p/what-is-a-software-factory
  title: What’s a “software factory” anyway?
  author: Gergely Orosz
status: stable
source_url: https://newsletter.pragmaticengineer.com/p/what-is-a-software-factory
source: Pragmatic Engineer
source_type: blog
published: '2026-12-08'
domain: software-engineering
concepts:
- ai-agent
- agent-harness
- multi-agent-orchestration
- context-engineering
- human-in-the-loop
- ci-cd
- software-testing
- verification-tax
- automated-reasoning
- version-control-code-review
- software-requirements
- software-engineering
- observability
- sdlc
- software-factory
- ralph-loop
- architecture-governance
selected_by: theme
content: open
complete: 'no'
notion_url: https://app.notion.com/p/435baf74172d81a28f63d64c7afc50c1
---

## 🎯 Core thesis
The "software factory" idea has recurred since 1968 and mostly failed when it meant centralised, standardised production, while the 2026 wave of "software factories" is, in the author's view, mostly better developer tooling and automation.

## 🧭 Why the author wrote it
"Software factory" became the phrase of 2026 after the author heard it rarely before this year. The article asks what a pragmatic software factory would look like and whether teams and companies need one at all. If the thesis holds, teams should judge these products by the engineering practices and tooling they add, not by the name.

## Introduction and overview
The original article opens with a promotion for The Pragmatic Summit (10 February 2027, San Francisco) and then a list of seven topics. The list is kept here because it shows the article's structure:

1. **Software factories, 1960s–2020.** The idea of a "reliable machine" for predictable, cost-effective software has been tried many times. The first "Software Factory" was built and abandoned in 1976. By the 2020s, CI/CD and testing systems were close to the factory goals of the 1970s.
2. **Early 2026: Ralph loops and loop engineering.** Agents became competent coders early in 2026, and the focus moved to long-running loops and "loop engineering", a short-lived term.
3. **Everywhere at once: software factories since mid-2026.** Companies such as OpenAI, Ramp, Stripe and Uber have described their own software factories, each adding agentic systems to parts of the development lifecycle.
4. **Vendors start selling software factories.** Vendors such as Factory and Warp sell opinionated, configurable factories that need a lot of customisation. Source control and CI/CD vendors are expected to add "factory" components too.
5. **What if there is no "software factory"?** Lauren Tan, the most prolific contributor to Grok Bot, says her team reached 10,000 PRs per month through engineering rigour, static analysis, verification and formal methods, and that the phrase should be retired.
6. **Should you build a software factory?** Automation for tasks such as generating bugfixes works well through "dark loops", not through building a "dark factory".
7. **Ignore the "factory" and focus on good engineering?** The factory idea fell out of fashion in the 1970s when attention moved to good engineering practice. The author suggests something similar could happen again.

> 🔎 Added context: a PR (pull request) is a proposed code change that another engineer reviews before it is merged.

## 1. Software factories, 1960s–2020
The phrase is older than its current fame. It has existed for decades but was never this prominent.

### First-ever "software factory" mention: 1968
The earliest known use is in the 1968 paper "The economics of software production" by the computer scientist Bob Bemer. He described a software factory as a programming environment on a computer, where programs are built, checked and used entirely with the tools in that environment. He also wrote that a factory "has measures and controls for productivity and quality", and that financial records are kept for costing and scheduling so management can estimate from past data.

Bemer proposed that his employer, General Electric, build one to reduce the variability of human programmers. His proposal was standardised tools and controls, with efficiency data and historical data used to estimate cost and schedule. In short, he wanted better tools for programmers and managers and a more standard way to build software. General Electric left the computer business in 1970, so the vision never happened there.

### A "software factory" producing modules
A few months later, Douglas McIlroy, a programmer and Unix pioneer, gave the talk "Mass-Produced Software Components" at the NATO Software Engineering Conference in October 1968. Borrowing from the construction industry, he proposed splitting software into modules and having a factory produce them as building blocks. Companies could sell modules, and customers would pick the ones they wanted.

The reception was mixed, with two main objections:
- Reusability: modules that could be reused across different mainframes without constraining programmers looked hard to build. In 1968, microprocessors did not yet exist.
- Missing abstraction layers: most software was then written in machine-specific Assembly and depended on the details of its machine.

By the middle of the 1970s, the first software factories had been built in Japan and the US.

### Attempts in Japan & the US
Hitachi built what the article calls the first software factory, and it worked surprisingly well once the focus was on development practice rather than automation. Hitachi had three reasons: a shortage of programmers in Japan, customer complaints about bugs, and corporate managers who wanted more control over software costs. It standardised how programs were designed and trained programmers and managers.

Training programmers to follow standard practice paid off. By 1974, only seven percent of projects were behind schedule, against 74% in 1970, roughly a tenfold improvement, and this came without much automation. In the late 1970s Hitachi invested in tools for design, documentation and production control. Delivery did not improve. Between 1976 and 1985 the late-project rate stayed at about 13–19%. That is still much better than 74% in 1970, but worse than the 7% of 1974. The author's comment: Hitachi seems to have come close to beating the truism that software projects are always late, mostly by training its workforce.

**The first US software factory was built at SDC.** System Development Corporation, a government contractor that went public in 1970, created and copyrighted "The Software Factory". Michael A. Cusumano's paper *Factory Concepts and Practices in Software Development* describes its three elements: an integrated set of tools; standardised procedures and management policies for design and implementation; and a matrix organisation that separated high-level system design, done at customer sites, from program development, done at the factory.

The first site to use it was a facility of about 200 programmers in Santa Monica, California. The factory was built from 1976 to 1978 and was at first successful: 10 projects went through it and nine finished on time. The tenth, a Los Angeles Police Department (LAPD) system, broke it. Engineers had little police-domain knowledge, scope crept, and the requirements analysis alone took two years. By the time the specification was done, the factory's hardware was outdated.

> ❌ **Anti-pattern — one central factory for work the factory's engineers do not understand:** routing every project through a standard factory whose staff lack the domain knowledge. **Why people do it:** the article's account of Hitachi and SDC points to a wish for control, predictability and lower cost. **Consequence:** the LAPD project ran two years over on requirements and the factory's hardware was obsolete before the work started. **Fix:** as SDC did, move systems engineers closer to customers and go back to dedicated project teams. SDC "reverted to its former job-shop structure and created a dedicated project team of the best people available", and future jobs did not use the factory structure.

**Until the 1990s, "software factory" systems struggled to deliver, and sensible engineering practice worked best.** Cusumano summarised what went wrong for each firm:
- IBM found it hard to coordinate and standardise programming centres spread around the world, and to manage large facilities with thousands of software staff in one place.
- SDC disbanded its factories when systems engineers struggled to specify requirements for unfamiliar applications.
- Hitachi, in the early 1970s, failed to reuse components or to adopt one standard methodology for all kinds of software.
- Other Japanese firms had similar problems. Fujitsu let factory staff do more design work, and Toshiba had to tolerate differences in practice between departments, even though it put software process R&D next to its factory and focused on a narrow product range.

> ❌ **Anti-pattern — one methodology for all software:** forcing a single standard process on every kind of software. **Why people do it:** standardisation is the factory's core promise, as Hitachi's programme shows. **Consequence:** Hitachi failed to reuse components and did not reach one methodology for all software types. **Fix:** the article's examples point to leaving room for variation. Fujitsu moved design work back to factory staff, and Toshiba accepted differences between departments.

**Fast forward a few decades, and software production had finally "grown up."** By 2020, automated testing, continuous integration (CI) and continuous deployment (CD) were common across Big Tech and startups. A 2018 report by the US Department of Defense on the state of software factories said that "modern commercial software development best practices use software factories". It defined them as tools that help programmers write code, check it against style and other requirements, collaborate, and automatically build, test and document their progress. The report also named automation at scale, continuous development, cheaper computing, static, dynamic and fuzz testing, and open source as the drivers.

> 🔎 Added context: CI means every change is merged to the main branch often and checked by an automated build and tests. CD means a verified change can be released automatically.

The author recalls that engineers in tech did not call CI/CD and testing "software factories" at the time. The Department of Defense may have viewed the engineering rigour as equivalent to one. From about 2022, when AI emerged, the term spread quickly as AI-powered ways of building software appeared.

## 2. Early 2026: Ralph loops and loop engineering
The author began to notice "software factory" more when AI models became good at writing code and developers ran several agents in parallel. As an engineer with several agents, you feel like a manager, and it gets hard to keep up with each session. The next step is to ask whether agents can verify one another's work and produce software autonomously while the engineer is away or asleep.

### Ralph loops: the idea that agents can build software alone
**The idea of "AI agents building software by themselves" started with Ralph loops.** In mid-2025, the software engineer Geoffrey Huntley published "Ralph Wiggum as a software engineer". "Ralph" is named after the naive son of the police chief in The Simpsons, who is always eager to help. In engineering, Ralph is meant to keep nudging the agent in the right direction. Huntley described it as "a technique", and in its purest form "a Bash loop":

`while :; do cat PROMPT.md | claude-code ; done`

He said Ralph "can replace the majority of outsourcing at most companies for greenfield projects", that it "has defects, but these are identifiable and resolvable through various styles of prompts", and that "the technique is deterministically bad in a nondeterministic world."

The article expands the technique into steps: start the agent with a prompt that captures the task and a goal; make a plan of work where each item has success criteria; then loop. Take one item per loop, check whether the goal is met when the agent finishes, and if not, start the agent again with a clean context window. Spawn subagents when needed.

> 🔎 Added context: a "context window" is the amount of text a model can see in one call. Restarting with a clean one means each loop starts without the clutter of the last.

### The Ralph method in early 2026
The Ralph method took off at the start of 2026, when much more capable coding models arrived, including Opus 4.5 and GPT-5.2. They made it easy to give an agent an ambitious task, have a main agent make a plan, and let subagents implement the parts.

### Loop engineering: a short-lived buzzword
**"Loop engineering" was a buzzword for a few months earlier this year.** The author covered the trend, which may have started with a tweet from Peter Steinberger, creator of OpenClaw. It disappeared as quickly as it appeared. The author later reported the reason:

> "The reason 'loop engineering' no longer matters for most devs is because AI harnesses are very quick in 'one-shotting' more complex workflows. A year ago, it took a 30-minute read by Geoffrey Huntley to understand the theory of Ralph loops, and devs spent hours putting together their own looping environments. Then, Codex, Claude Code, and other AI harnesses built this functionality and abstracted it behind a simple command."

Most developers no longer need to know about looping or context windows, unless they build a harness or need a similar piece of infrastructure from scratch.

> ❌ **Anti-pattern — building your own looping environment:** hand-building the loop machinery that a coding harness now provides. **Why people do it:** before the harnesses added it, nothing else existed, and a developer had to build it. **Consequence:** the article says devs "spent hours" on their own environments before the harnesses abstracted the work. **Fix:** use the loop functionality the harness now exposes behind a simple command.

> 🔎 Added context: a coding harness is the software around a model that runs the agent loop, passes it tools and keeps its state.

## 3. Everywhere at once: software factories since mid-2026
**On the first day of 2026, Steve Yegge's "Gas Town" experiment in running AI agents at scale launched and gained momentum.** Yegge described it as a "new take on the IDE for 2026", an early attempt at an AI software factory.

### Dark factories and dark loops
**From the middle of 2026, the "dark factory" concept gained traction.** In July, Dex Horthy, who coined "context engineering", joined the author's podcast. He said he had spent much of the previous year trying to build a dark factory. It worked for a few months, until the codebase became so complex that it could no longer be understood and bugs could not be fixed, so he threw it away. The dark-factory idea comes from factories run by robots with no lights, because no humans are present. A fully automated software factory would have no human input.

Horthy's key distinction is that **"in the micro, you can have many loops that are 'dark.'"** If a code review agent flags a problem, you send it back to the builder agent to fix. That is a dark loop, and it needs no human. The full dark factory, where no one reads any code, is different. Horthy said that engineers feel threatened by the idea of zero engineers. The "token smarter" approach keeps humans in the loop, adds value where it can, and works out which parts matter less. One developer can then do more than before, and the lights stay on.

> ❌ **Anti-pattern — the fully dark factory:** running the whole software lifecycle with no human reading the code. **Why people do it:** it promises zero human input and the most automation. **Consequence:** in Horthy's experience, the codebase became too complex to understand and bugs could not be fixed, and he discarded the work. **Fix:** keep dark loops for narrow, automatable steps, such as review feedback that returns to the builder, and keep humans in the loop for the rest. Horthy's rule is "slop in, slop out": "If you outsource your thinking, you're going to get garbage."

### Several companies build their own software factories
**From the middle of 2026, several startups and AI labs built their own software factories.** These are agentic development tools that plug into the development process next to, or inside, the coding harness, CI/CD and observability monitoring. The article shows OpenAI's version and Ramp's version as diagrams, which are not in the extracted text. It names Uber, Stripe and Monzo, which have similar systems: cloud coding harnesses, custom AI code review tools, agentic production monitoring, and "AI SRE" tools. Horthy's summary of many of these factories is also shown as an image.

### Is it a new factory, or better tooling?
**Is this a real new version of the "software factory" concept, or better developer tooling?** The author looked closely and found "superior tooling and more automation options":
- Cloud coding harnesses let developers and agents change code without local environments.
- AI code review tools add "safety nets" through thorough reviews, although the author notes that code review cannot catch every bug.
- Testing improvements, such as Ramp's review agent called Inspect and narrated videos of UI fixes.
- Agentic automation for deploying code and rolling out feature flags.
- Agentic monitoring of production logs.
- AI helpers for on-call management.

The author's verdict: "What I saw was improved developer tooling, which is impressive in itself." It produces much more AI-written code, much faster. That creates much more code for developers to review, which makes human code review look "doomed". The author also sees a renewed appetite for formal verification to check the output of AI agents.

> 🔎 Added context: formal verification means proving properties of code with mathematical logic and a solver, rather than only testing sampled cases.

## 4. Vendors start selling software factories
The article's text ends at this heading. It has one sentence: "The question of how real or otherwise 'software factories' are is complicated by the fact that vendors have started selling products with the name."

> ⚠️ This note is incomplete. The text ends here, so the vendor section, and overview points 4–7 (vendor components, Lauren Tan's argument, dark loops over a dark factory, and the closing question about ignoring the factory), are not covered. The note does not fill them from memory.

## 🧠 Mental models
### The three-part factory plan
**The model:** SDC's factory had three parts: an integrated tool set, standard procedures and management policies, and a matrix organisation that split system design at customer sites from program development in the factory. The LAPD project failed on domain knowledge, which none of the three parts supplied.
**How to apply it:** when a proposal is called a "factory", check each of the three parts. Ask whether the people who understand the domain are close enough to the people who build.

### Dark loops inside a lit factory
**The model:** automate the small, repeatable loops that need no human judgment (a review comment sent back to a builder agent). Keep humans responsible for what the system ships and what it means.
**How to apply it:** list each automated loop and ask what decision it makes. If no human reviews the loop's output, the loop is a candidate for a dark loop only if its failures are cheap and visible.

### Ralph loop: bad by design, fixable in practice
**The model:** a naive loop that keeps prompting an agent from a clean context. Defects are expected, but the article says they are identifiable and fixable through better prompts.
**How to apply it:** before you trust a loop, write success criteria for each step and check the goal after each run. The loop is only as good as its checks.

### Slop in, slop out
**The model:** Horthy's rule. AI can write specs and PRDs as well as code, so the quality of the output depends on the quality of the thinking that went in.
**How to apply it:** keep the specification and the design decisions with a human, and use the agent for execution.

## 🔑 Key takeaways
- The phrase "software factory" dates from 1968, and its early versions were judged by productivity and quality controls. Those controls did not by themselves deliver reliable software.
- Hitachi's standard practice and training cut late projects to 7% in 1974, from 74% in 1970, but later tool investment did not reduce the 13–19% late rate of 1976–1985.
- SDC's factory succeeded on nine of ten projects, then failed on the LAPD system because domain knowledge and a two-year requirements analysis were missing.
- The Ralph loop, first described by Huntley in mid-2025, was a short-lived buzzword because harnesses built looping into a single command.
- Dex Horthy's "dark loops" are automated sub-loops inside a factory that keeps humans in the loop. The fully dark factory is the version that failed for him.
- The 2026 wave of company software factories, as the author saw it, is mostly improved developer tooling. It also means far more code for humans to review.

## 🏛️ For Kenji
> 🔎 Interpretation, not the author's: for an architect, the article's history suggests that a "factory" is an architecture decision about where standards, domain knowledge and review capacity sit. Where a team has review capacity, dark loops can extend it. Where it lacks domain knowledge, a central factory tends to fail, as at SDC. Question it raises: which parts of your [architecture governance](/concepts/architecture/architecture-governance.md) can safely run as dark loops, and which must keep a human who can read the code?

## 📚 Reading plan
### From the article
- [Inside OpenAI's agentic software factory](https://newsletter.pragmaticengineer.com/p/openai-software-factory) — the author's own account of one company's software factory
- [Context engineering with Dex Horthy](https://newsletter.pragmaticengineer.com/p/context-engineering-with-dex-horthy) — the podcast where dark factories and dark loops are discussed
- [From Chrome DevTools to AI engineering](https://newsletter.pragmaticengineer.com/p/from-chrome-devtools-to-ai-engineering) — a podcast episode with Addy Osmani on the same topic
- [Software factories and code reviews](https://newsletter.pragmaticengineer.com/p/software-factories-and-code-reviews) — the podcast with Harjot Gill on code review and software factories
- [The economics of software production (Bob Bemer, 1968, archived)](https://web.archive.org/web/20010406041743/http://www.bobbemer.com/FACTORY.HTM) — the first known use of "software factory"
- [Factory Concepts and Practices in Software Development](https://dspace.mit.edu/entities/publication/4a1f31a9-e744-4dbe-b251-dbc86fcb0ce6) — Cusumano's paper on SDC, Hitachi and the other factory failures
- [2018 Department of Defense software report](https://www.cto.mil/wp-content/uploads/2023/07/DSB-SWA-Report-2018.pdf) — the DoD view of software factories as modern best practice
- [Ralph Wiggum as a software engineer](https://ghuntley.com/ralph/) — Huntley's original description of the Ralph technique
- [What is loop engineering](https://newsletter.pragmaticengineer.com/p/what-is-loop-engineering) — the author's loop engineering deep dive
- [Steve Yegge's Gas Town post](https://steve-yegge.medium.com/welcome-to-gas-town-4f25ee16dd04) — Yegge's account of the AI agent orchestration experiment
- [How Uber uses AI for development](https://newsletter.pragmaticengineer.com/p/how-uber-uses-ai-for-development) — Uber's internal AI development tooling
- [Stripe](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents) — Stripe's one-shot end-to-end coding agents
- [Monzo](https://monzo.com/blog/building-agent-chip) — Monzo's agent tooling
- [AI SRE](https://newsletter.pragmaticengineer.com/p/ai-sre) — the author's piece on AI tools for site reliability
- [Most AI coding sessions that engineers validate are automations](https://newsletter.pragmaticengineer.com/i/227377180/most-ai-coding-sessions-that-engineers-validate-are-automations) — the article's section on validating AI coding sessions
- [What is happening with code reviews?](https://newsletter.pragmaticengineer.com/p/what-is-happening-with-code-reviews?) — the author on why human code review may be doomed

### To go further
- Bob Bemer, "The economics of software production" (1968) — the origin of the term, with his productivity and quality controls
- Douglas McIlroy, "Mass-Produced Software Components" (NATO Software Engineering Conference, 1968) — the module-based idea and its early objections
- Michael A. Cusumano, *Factory Concepts and Practices in Software Development* — the full account of the SDC and Hitachi cases, with the outcomes

## 🔗 Concepts
- [AI agent](/concepts/ai-ml/ai-agent.md)
- [Agent harness](/concepts/ai-ml/agent-harness.md)
- [Multi-agent orchestration](/concepts/ai-ml/multi-agent-orchestration.md)
- [Context engineering](/concepts/ai-ml/context-engineering.md)
- [Human-in-the-loop](/concepts/ai-ml/human-in-the-loop.md)
- [Continuous integration and continuous delivery (CI/CD)](/concepts/software-engineering/ci-cd.md)
- [Software testing](/concepts/software-engineering/software-testing.md)
- [Verification tax](/concepts/software-engineering/verification-tax.md)
- [Automated reasoning](/concepts/software-engineering/automated-reasoning.md)
- [Version control and code review](/concepts/software-engineering/version-control-code-review.md)
- [Requirements and quality attributes](/concepts/software-engineering/software-requirements.md)
- [Software engineering](/concepts/software-engineering/software-engineering.md)
- [Observability (logs, metrics, traces)](/concepts/cloud-infra/observability.md)
- [Software development life cycle (SDLC)](/concepts/software-engineering/sdlc.md)
- [Software factory](/concepts/software-engineering/software-factory.md)
- [Ralph loop](/concepts/ai-ml/ralph-loop.md)
- [Architecture governance](/concepts/architecture/architecture-governance.md)
