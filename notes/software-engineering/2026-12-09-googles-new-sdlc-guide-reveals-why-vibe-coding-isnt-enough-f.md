---
type: Article Summary
title: Google’s New SDLC Guide Reveals Why Vibe Coding Isn’t Enough for Real AI Engineering
description: Vibe coding and agentic engineering use the same AI; verification and structure decide whether generated software
  is reliable.
resource: https://medium.com/code-like-a-girl/googles-new-sdlc-guide-reveals-why-vibe-coding-isn-t-enough-for-real-ai-engineering-be2a59f07347
tags:
- software-engineering
- agent-harness
- ai-agent
- context-engineering
- hallucination
- human-in-the-loop
- multi-agent-orchestration
- prompt-engineering
- software-architecture
- secure-software-development
- supply-chain-attack
- sdlc
- spec-driven-development
- software-testing
- version-control-code-review
- vibe-coding
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-09T06:47:00-03:00'
sources:
- resource: https://medium.com/code-like-a-girl/googles-new-sdlc-guide-reveals-why-vibe-coding-isn-t-enough-for-real-ai-engineering-be2a59f07347
  title: Google’s New SDLC Guide Reveals Why Vibe Coding Isn’t Enough for Real AI Engineering
  author: Code&future
status: stable
source_url: https://medium.com/code-like-a-girl/googles-new-sdlc-guide-reveals-why-vibe-coding-isn-t-enough-for-real-ai-engineering-be2a59f07347
source: Medium save
source_type: medium
published: '2026-11-18'
domain: software-engineering
concepts:
- agent-harness
- ai-agent
- context-engineering
- hallucination
- human-in-the-loop
- multi-agent-orchestration
- prompt-engineering
- software-architecture
- secure-software-development
- supply-chain-attack
- sdlc
- spec-driven-development
- software-testing
- version-control-code-review
- vibe-coding
- model-context-protocol
- data-model
selected_by: saved-backlog
content: member-session
complete: 'yes'
notion_url: https://app.notion.com/p/431baf74172d8192bcb5f0c76ebe05cc
---

## 🎯 Core thesis
Vibe coding and agentic engineering run the same kind of AI agent; what separates reliable software from a demo is the structure and verification wrapped around it, and that gap is where production failures live.

## 🧭 Why the author wrote it
The author starts from a familiar moment: an AI tool produces a working-looking app in under an hour, and the feeling of being finished is strong. Google's May 2026 SDLC whitepaper makes a sharper question out of that feeling: is it ready for real users? If the thesis is right, teams that treat generated code as finished will keep shipping fragile systems, and engineers who can specify, test and verify AI output become the scarce skill.

## Opening: the one-prompt app

You type one prompt and forty minutes later you have a login page, a dashboard, a payment button and a database. The author's point is that it looks and feels finished, which is exactly why the next question matters. The article frames the central question as whether the thing you built is actually ready for real users.

Its short answer, drawn from Google's whitepaper, is that vibe coding and agentic engineering are not different technologies. They are the same AI agent wrapped in very different amounts of structure, and the gap between them is verification.

## 1. The Vibe Coding Trap

### The weekend expense tracker
The article uses a concrete story: a developer builds an expense tracker over a weekend with an AI tool. Login works, charts work, and the smooth demo is shared with fifty friends. Then real use exposes four problems. Two people sign up with the same email and the app crashes. A payment webhook fires twice and a user is charged twice. An API key sits in frontend code where anyone with developer tools can read it. And nobody wrote a test, so nobody knows what else is broken.

The author is clear that the developer did nothing lazy. The AI did what it was asked. The request "build me an app" is different from "build me a reliable system", and only the first was made. Generating code is cheap now; trusting it is not.

### The vibe coding trap
The trap is letting a prototype become a product without changing how you work. Vibe coding remains a good fit for prototypes, weekend experiments and throwaway tools. The risk appears at the moment the prototype starts serving other people.

> ❌ **Anti-pattern — Prototype promoted to product:** Shipping a weekend demo as the production system, with the same unreviewed, untested workflow. **Why people do it:** the demo works and feels complete, and the cost of rigour is invisible until something breaks. **Consequence:** duplicate charges, crashes on edge inputs, leaked secrets, and no way to tell what else is broken. **Fix:** keep vibe coding for exploration, and move anything other people rely on to a structured process with specs, tests and review.

## 2. What Google Actually Says

### The whitepaper
The article describes a free Google whitepaper of roughly 50 pages, "The New SDLC With Vibe Coding", published in May 2026. It was written by Addy Osmani, Shubham Saboo and Sokratis Kartakis as part of Google's AI Agents course on Kaggle. The author's summary of its opening numbers: about 85% of professional developers regularly use AI coding agents, around half use them daily, and an estimated 41% of new code is now AI generated. The article reports these as summaries of the paper, so treat them as the article's figures rather than verified data.

### The shift from writing to expressing intent
The paper's core argument is that writing code is no longer the hard part. The authors describe the shift as moving from writing code to expressing intent, and they say the new craft is verifying, judging and directing.

### The spectrum, not a yes or no
Google places AI-assisted development on a spectrum with three points:

- **Vibe coding:** fast and intuitive, with minimal oversight. You prompt, accept, ship.
- **Structured AI-assisted coding:** the AI generates code, but inside rules, patterns and deliberate review.
- **Agentic engineering:** the AI works inside a system of specs, tests, context and governance that a human designed.

> 🔎 Added context: SDLC means software development life cycle, the sequence of activities from requirements to maintenance.

**Quick definition (from the article):** vibe coding means prompting an AI, accepting its output, and judging success by whether it seems to work. Agentic engineering means the AI implements code inside human-designed specifications, automated tests and feedback loops, while engineers keep ownership of architecture, correctness and quality.

The paper's test is practical: a CTO hearing "we are vibe coding the payment system" should be alarmed, while "we use agentic engineering, with AI building under human-designed constraints" is a different conversation.

## 3. Vibe Coding vs Agentic Engineering

### Same AI, different discipline
The article's comparison is that the tool is the same and the discipline around it differs. The article includes a comparison figure at this point, which the source text marks only as a figure without its content.

### The cost curve
The cost side is where the article gets most interesting. Google frames vibe coding as low upfront cost and high ongoing cost. The bill arrives later, through fix-it loops on unverified output, through the pain of untangling messy AI-written code months afterward, and through security fixes that get more expensive once flaws reach production.

Agentic engineering reverses the curve. You invest more at the start in specs, tests and structured context, and in return each new feature becomes cheaper to ship and maintain.

The paper sums it up in four words: **structure scales, vibes don't.**

> ❌ **Anti-pattern — Paying the cost later:** Skipping specs and tests because they feel slow, then paying in rework. **Why people do it:** upfront work produces no visible output, while the prompt produces code immediately. **Consequence:** each new feature costs more than the last and security flaws surface in production. **Fix:** front-load specs, tests and structured context so each later feature gets cheaper.

## 4. The Model Is Not the Whole System

### Blaming the model
When an agent does something wrong, the first instinct is to blame the model. The article's paper pushes back on that. A raw model is not an agent. It becomes one when wrapped in a harness: the tools, rules, memory and checks that turn a text predictor into something that can do real work safely.

The formula is **Agent = Model + Harness.**

### Harness engineering
The article lists five parts of the harness:

- **Instructions:** rule files such as [AGENTS.md](http://AGENTS.md) or [CLAUDE.md](http://CLAUDE.md) that define the agent's role, goals and boundaries.
- **Tools:** the exact things the agent may call, including MCP servers, sandboxes and execution environments.
- **Context:** the right knowledge at the right time, such as docs, architecture notes, examples and project memory. The paper argues that context quality matters more than clever prompt wording.
- **Guardrails:** hard constraints and deterministic checks at key points, such as blocking unsafe actions or failing a build.
- **Feedback loops:** test results, logs and evals that route failures back to the agent so it can correct itself.

> 🔎 Added context: MCP ([Model Context Protocol](/concepts/ai-ml/model-context-protocol.md)) is an open protocol that standardises how AI applications connect to external tools and data sources.

### Why the harness matters
The harness is the part you control. The article reports, via summaries of the paper, that one team moved a coding agent from outside the top 30 to the top 5 on Terminal Bench 2.0 by changing only the harness, with no model change. Another study reported a gain of 13.7 points just from tuning the system prompt, tools and middleware around a fixed model.

> 🔎 Added context: Terminal Bench 2.0 is a benchmark that scores agents on terminal-based tasks; the article gives only the rank change, not the task list.

The practical lesson is uncomfortable and useful. Many agent failures come from missing tools, unclear instructions, poor context and weak guardrails, not from the model alone. Debugging the harness should be part of debugging the agent.

> ❌ **Anti-pattern — Model-only blame:** Concluding that an agent is "not smart enough" without inspecting its tools, instructions, context and guardrails. **Why people do it:** the model is the visible, named part of the system, and it is easy to swap. **Consequence:** the same failures recur on a new model, and the real fix is never applied. **Fix:** audit the harness first (what the agent can call, what rules it reads, what context it sees, what checks run) before changing models.

## 5. Why AI Generated Code Still Breaks

### The errors changed shape
If models are so good, why does AI code still break in production? The article's answer is that the errors changed shape. Old bugs were syntax mistakes that refused to compile. New bugs are **conceptual failures**: the code looks right, runs, may pass a basic test, but rests on a wrong assumption about the business logic.

### Failure patterns to watch for
- **Bugs that hide in plain sight.** The happy path works. The strange path, such as an empty cart, a timeout or a duplicate request, does not.
- **Security issues.** Hardcoded secrets, missing input validation, weak authentication and unsafe defaults show up often when nobody reviews the output.
- **Hallucinated APIs and packages.** AI can confidently call a function that does not exist or suggest a package that is not real. Attackers can register fake package names that models tend to invent, a trick the article calls slopsquatting.
- **Poor architecture.** Each feature works alone, but together they form a tangled codebase that is painful to change six months later.
- **Missing edge-case testing.** Without tests, nobody knows what the AI quietly broke while adding something new.

> ❌ **Anti-pattern — Trusting the happy path:** Accepting generated code because the main flow runs. **Why people do it:** the demo succeeds and the strange path is not tested. **Consequence:** duplicate charges, crashes on empty or repeated input. **Fix:** write tests for failure and edge cases before accepting the code.

> ❌ **Anti-pattern — Trusting imports:** Accepting a package or API name the model suggested without checking it exists. **Why people do it:** the suggestion looks plausible and the build may still pass. **Consequence:** a missing dependency at best, and at worst a malicious package registered under a name the model invented. **Fix:** confirm every import is a real, trusted package and every API call exists in the documentation.

> 🔎 Added context: Slopsquatting is the article's term for attackers registering package names that AI models tend to hallucinate, so a developer who installs the suggested name pulls in attacker code.

### The 80% problem
Google calls this the **80% problem**. Agents can produce roughly 80% of a feature very quickly. The last 20% covers edge cases, error handling, integration points and subtle correctness, and that part needs deep context that models often lack.

### The speed reality check
The paper cites a METR study in which experienced developers using AI assistants took 19% longer on certain tasks, largely because of time spent verifying and correcting output. The article notes this came from a specific 2025 study of experienced developers in familiar repositories. It does not prove AI makes every developer slower, but it shows how review and correction can offset the expected speed gains.

The conclusion: AI does not remove the work. It moves the work from writing to reviewing.

## 6. The New AI Engineering Workflow

### The factory manager
Google's answer is to stop thinking of yourself as the person who writes code and start thinking of yourself as the person who designs the system that produces code. The article's analogy is a factory manager, who does not assemble every part by hand but designs the assembly line and owns quality control.

The article gives a six-step workflow built on that idea.

### Step 1: Define requirements
Write down what the software must do, who it is for, and what "done" means. Include the unhappy cases: failed payments, bad input, slow networks.

### Step 2: Create specifications
Turn requirements into clear specs covering [data models](/concepts/data/data-model.md), API contracts, constraints and success criteria. Give the agent success criteria rather than step-by-step micromanagement. Start a rule file such as [AGENTS.md](http://AGENTS.md) with about ten lines covering your stack, conventions and hard rules, and add a new rule each time the agent makes a mistake you never want repeated.

### Step 3: Let agents implement
Delegate the build against the spec. This is where AI shines, and where you stay out of the way for well-defined tasks such as bug fixes, migrations and test generation.

### Step 4: Run automated tests
Write tests and evals before or alongside generation. The paper treats them as the contract with the AI. A demo proves the agent can succeed once; an eval suite proves it succeeds reliably.

### Step 5: Review and verify
Read what ships. Check that every import is a real package. Confirm error handling covers realistic failures. Review architecture, not just whether the screen loads.

> 📋 **Checklist — Step 5 review items (as the article describes them)**
> - [ ] Every import is a real package
> - [ ] Error handling covers realistic failures
> - [ ] Architecture is reviewed, not just whether the screen loads

### Step 6: Deploy with human approval
Keep a human in the loop for the final release, especially for anything touching money, user data or security. Automation gets the work to the finish line; a person decides whether it crosses.

The article's point is that vibe coding skips steps 1, 2, 4 and 5, while agentic engineering keeps all six.

> ❌ **Anti-pattern — Skipping the spec:** Prompting for a feature without defining what done means or what the unhappy cases are. **Why people do it:** writing the prompt feels like the work itself. **Consequence:** the agent optimises for the happy path and the edge cases arrive in production. **Fix:** write a one-page spec with success criteria and failure cases before the first prompt.

> ❌ **Anti-pattern — Micromanaging the agent:** Dictating each implementation step instead of stating the success criteria. **Why people do it:** it feels safer and more controlled. **Consequence:** the spec becomes a brittle script that breaks on the first unexpected state. **Fix:** describe the outcome and the checks it must pass, and let the agent choose the steps.

## 7. 7 Skills Developers Should Learn Next

The article's claim is that none of these skills go out of date when the next model launches, which is why they are worth the time.

### 1. System design
When the AI writes the code, you decide the shape of the system: how services, databases, queues and APIs fit together and how designs fail at scale. Sketch the architecture before opening the AI tool.

### 2. Specification writing
Clear specs are now the main bottleneck of the lifecycle. The better you describe behaviour, constraints and edge cases, the better every agent performs. Practise writing a one-page spec before every feature.

### 3. Debugging
AI can generate a mess faster than you can read it. You need to trace a failure through logs, state and assumptions without guessing. Debugging is how you prove AI output wrong.

### 4. Automated testing
Unit tests, integration tests and evals form the verification layer that separates engineering from vibes. Learn to write tests first and to design evals that catch the conceptual mistakes AI tends to make.

### 5. Code review
Reviewing is now a core production skill. Practise reading AI-generated pull requests for logic errors, unsafe patterns, fake packages and needless complexity.

### 6. Agent orchestration
Break a goal into tasks, assign them to agents, route failures back and combine results. This includes choosing when to work hands-on and when to delegate in the background, and routing large models to hard problems and cheaper models to routine ones.

### 7. Security
Secrets handling, authentication, input validation, dependency safety and permission boundaries. An agent that can run commands needs guardrails, and someone has to design them.

## 8. The Real Takeaway

The article's view is that code generation will keep getting cheaper and is no longer the competitive edge. The advantage goes to engineers who can **build reliable software with AI and prove that it works.**

The paper's three principles:

1. **Structure scales, vibes don't.** The gap between "it seems to work" and "it works under all conditions" is where outages live.
2. **AI amplifies your engineering culture.** Strong testing habits get stronger; weak habits produce faster chaos.
3. **The human role evolves, it does not shrink.** Specification, evaluation and architectural judgment become more valuable.

The closing rule: use vibe coding for exploration, use agentic engineering for anything other people will rely on, and be honest about which one you are doing. The article ends with a call to follow for more practical breakdowns and a suggestion for the next project: write the tests before letting the agent write the code.

## Frequently Asked Questions (from the article)

### What is the difference between vibe coding and agentic engineering?
Vibe coding is prompting an AI and accepting its output based on whether it seems to work. Agentic engineering uses the same AI inside formal specs, automated tests, guardrails and human review. The real difference is how the output is verified, not whether AI is used.

### What is Google's "The New SDLC With Vibe Coding" whitepaper?
A free whitepaper of about 50 pages, published by Google in May 2026 and written by Addy Osmani, Shubham Saboo and Sokratis Kartakis. It explains how AI changes the software development lifecycle and how teams can move from ad hoc prompting to agentic engineering.

### Is vibe coding bad?
No. It fits prototypes, experiments and personal projects where speed matters and stakes are low. It becomes risky when the same approach is used for production systems without tests, review or security checks.

### What is a harness in AI agent engineering?
Everything around the model that makes it a working agent: instructions, tools, context, guardrails and feedback loops. The paper argues the harness, not just the model, decides how reliable an agent is.

### What skills do I need to become an AI engineer?
System design, specification writing, debugging, automated testing, code review, agent orchestration and security. These let you direct AI and verify what it produces.

## 📚 Reading plan

### From the article
- [AGENTS.md](http://AGENTS.md) — the rule-file convention the article recommends for agent instructions; start with about ten lines of stack, conventions and hard rules.
- [CLAUDE.md](http://CLAUDE.md) — the same instruction-file idea, named by the article as an example of agent rules.

### To go further
- "The New SDLC With Vibe Coding" (Google whitepaper, May 2026, Addy Osmani, Shubham Saboo, Sokratis Kartakis) — the primary source for the spectrum, harness and workflow; read it to check the article's summaries.
- Google's AI Agents course on Kaggle — the course the whitepaper was published under.
- METR study on experienced developers using AI assistants (2025) — the source of the 19% slowdown figure; read it to judge how far the result generalises.
- Terminal Bench 2.0 — the benchmark behind the harness-only ranking jump; read it to understand what the agent is scored on.
- Specification-driven development and eval design — the two practices the article leans on most for turning vibes into engineering.

## 🔗 Concepts
- [Agent harness](/concepts/ai-ml/agent-harness.md)
- [AI agent](/concepts/ai-ml/ai-agent.md)
- [Context engineering](/concepts/ai-ml/context-engineering.md)
- [Hallucination](/concepts/ai-ml/hallucination.md)
- [Human-in-the-loop](/concepts/ai-ml/human-in-the-loop.md)
- [Multi-agent orchestration](/concepts/ai-ml/multi-agent-orchestration.md)
- [Prompt engineering](/concepts/ai-ml/prompt-engineering.md)
- [Software architecture](/concepts/architecture/software-architecture.md)
- [Secure software development (SSDLC)](/concepts/security/secure-software-development.md)
- [Supply-chain attack](/concepts/security/supply-chain-attack.md)
- [Software development life cycle (SDLC)](/concepts/software-engineering/sdlc.md)
- [Spec-driven development](/concepts/software-engineering/spec-driven-development.md)
- [Software testing](/concepts/software-engineering/software-testing.md)
- [Version control and code review](/concepts/software-engineering/version-control-code-review.md)
- [Vibe coding](/concepts/software-engineering/vibe-coding.md)
- [Model Context Protocol (MCP)](/concepts/ai-ml/model-context-protocol.md)
- [Data model (relational, document, graph)](/concepts/data/data-model.md)
