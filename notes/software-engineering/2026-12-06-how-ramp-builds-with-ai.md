---
type: Article Summary
title: How Ramp builds with AI
description: Ramp runs AI as an economic engineering system, routing models and capacity for cost while agents and humans
  share code review and accountability.
resource: https://newsletter.pragmaticengineer.com/p/how-ramp-builds-with-ai
tags:
- software-engineering
- agent-harness
- ai-agent
- ai-gateway
- model-context-protocol
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-06T06:47:00-03:00'
sources:
- resource: https://newsletter.pragmaticengineer.com/p/how-ramp-builds-with-ai
  title: How Ramp builds with AI
  author: Gergely Orosz
status: stable
source_url: https://newsletter.pragmaticengineer.com/p/how-ramp-builds-with-ai
source: Pragmatic Engineer
source_type: blog
published: '2026-12-02'
domain: software-engineering
concepts:
- agent-harness
- ai-agent
- ai-gateway
- model-context-protocol
- prompt-engineering
- inference-tradeoffs
- local-inference
- embedding
- fine-tuning
- multi-agent-orchestration
- adversarial-review
- human-in-the-loop
- version-control-code-review
- ci-cd
- quantization
- caching
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/42ebaf74172d81c08a88c047cc3bec85
---

## 🎯 Core thesis
Ramp treats AI as an engineering system that has to be run economically: it routes work across models and capacity to control cost, uses agents to write and review code under human accountability, and measures engineers by business impact rather than pull request counts.

## 🧭 Why the author wrote it
Gergely Orosz's written deep dive covered how Ramp built its own AI infrastructure and products. This episode, with CTO Rahul Sengottuvelu and Head of Applied AI Veeral Patel, adds the day-to-day detail: how the company spends, chooses models, reviews code and hires. If the thesis is right, the hard parts of AI engineering are operational and economic as much as they are about model quality.

## Opening sponsor notes
The page opens with three sponsor messages. turbopuffer says companies such as Anthropic, Cognition and Notion use it for search infrastructure. WorkOS Atlas lets teams build internal apps with AI and deploy them behind company sign-in, with SSO, role-based access and audit logs. Linear is a product development tool, and the sponsor cites Zalando migrating over 3,000 engineers and 19,000 GitHub repos to it. These are the sponsors' own claims and are not part of Ramp's story.

The page also says the episode transcript sits at the top and timestamps at the bottom. The transcript is not in the text supplied, so this note does not cover it.

## In this episode
The episode is a companion to the written article "Inside Ramp's AI transformation". It covers Ramp's three named systems: Inspect, a coding harness; Laminar, a managed agents platform; and Ramp Router, for smart model routing.

> 🔎 Added context: The source writes "Ramo Router" once and "Ramp Router" elsewhere; this note uses "Ramp Router" for the model router.

The episode's topics, in order, are: how the CTO merges hundreds of pull requests, AI in forms, dropdowns and merchant names, how teams choose models, fine-tuning and spare GPU capacity, Laminar, Router and AI spend, where costs can be cut, onboarding onto Inspect, agents reviewing each other's code, on-call help and rollbacks, AI-narrated before-and-after bug fix videos, Glass (Ramp's company-wide AI workspace), non-engineers contributing code, engineering leads who still code, hiring people who can work with AI, building internal tools to sell to market, how the engineering job is changing, and trust in AI.

### Agent harness (Inspect)
An agent harness is the software around a language model that turns it into an agent. It builds the context, exposes tools, runs the loop, enforces rules and keeps state. The article calls Inspect Ramp's coding harness, and it is also the cloud development environment that new joiners use. Much of the episode's agent work runs through it: merged PRs from automations, reviewer agents, and bug-fix videos. The Pragmatic Engineer has a separate deep dive on why Ramp built Inspect in-house, and the linked post "Why We Built Our Own Background Agent" is Ramp's own account of the background agent work.

### AI gateway and model routing (Ramp Router)
An AI gateway is a shared proxy between applications and LLM providers. It centralizes routing, authentication, cost tracking, rate limits, [caching](/concepts/backend-systems/caching.md), logging and policy in one place. Ramp Router is described in the article as smart model routing, and the episode shows one routing decision in action: work moves to a cheaper flex tier automatically when it qualifies (takeaway 3). The episode also covers tracking AI spend, which is the cost-tracking role of a gateway. The linked "Introducing Router.com" post is Ramp's launch announcement.

### Managed agent platform (Laminar)
An AI agent is a system in which a language model decides, step by step, which actions to take with tools, observes the results and adapts, within set limits. A managed agent platform runs that loop as a service, so teams do not build the scheduling, tool access and state handling themselves. The article names Laminar as Ramp's managed agents platform and links "Building Laminar: Ramp's Managed Agents Platform", which is the place to check its design. The article also links Claude Managed Agents, a separate product that the article does not connect to Laminar.

## Takeaways from the conversation with Rahul and Veeral
The article lists twelve takeaways that are not in the written deep dive. They are expanded below in their original order.

**Takeaway 1. The CTO merges 100 to 300 PRs per month.** Rahul says a good chunk of his merges come from Inspect automations. The rest are tasks he would once have delegated to engineers before AI. He can now do them himself with the coding agent.

### Version control and code review
Version control records every change to code, including who made it, what changed, when and why, so teams can work in parallel and roll back. Code review adds a second engineer's check before a change merges. In this episode the unit of work is the pull request, and both the CTO's merge volume and the agent review process in takeaways 7 and 8 sit on top of it. Measuring a team by PR volume is what takeaway 12 rejects.

**Takeaway 2. Ramp mixes its own inference with AI providers.** Ramp buys tokens from the large labs and several open-source providers. For smaller models, it runs its own inference, for example for embedding models, re-rankers and a few smaller LLMs served on SGLang or vLLM. That inference runs on managed GPU providers as well as GPU capacity bought from the larger cloud players.

### Local inference
Local inference means running a model on hardware you control instead of calling a provider's API, so the data stays on that machine. The article's version of "own inference" is looser: it runs on managed GPU providers and on cloud GPU capacity, not only on hardware Ramp owns. The main reason to split work this way is cost and control for models that are small enough to serve cheaply.

### Embedding
An embedding is a learned list of numbers, a vector, that represents an item so that items with similar meaning sit close together. Embedding models are one of the small models Ramp serves itself, according to the article. They usually feed retrieval and search, where the system compares vectors instead of matching exact words.

> 🔎 Added context: A re-ranker is a model that reorders a set of retrieved results by relevance. The article lists re-rankers next to embedding models but gives no more detail.

**Takeaway 3. Flex tiers make AI tokens about half price at night and on weekends.** OpenAI and Anthropic both offer a flex tier without a guaranteed time to first token. Veeral says that outside peak load, this tier matches the standard tier in performance about half of the time, so Ramp switches to it automatically.

### Inference throughput, latency and cost
Serving a model trades latency, throughput and cost against each other. Batch size, hardware, [quantization](/concepts/ai-ml/quantization.md) and caching each move one at the expense of another. Ramp's case is a tier that gives up a service guarantee in exchange for a lower price. The lower price is available outside peak hours, when the tier is usually as fast as standard.

> 🔎 Added context: Time to first token is the delay before the first output token arrives. A tier with no guarantee on it can be slower at times, and the article says that outside peak load it is as fast as standard about half the time.

**Takeaway 4. New API abstractions help about as much as smarter models.** Rahul gives four examples. Chat completions made people think of agents as an assistant rather than as text completion. MCP gave components a new way to communicate. Agent skills made prompts more reusable and composable. Jev's decision API is a low-latency, very cheap building block that is surprisingly reliable.

### Model Context Protocol (MCP)
MCP is an open, JSON-RPC based protocol that standardizes how AI applications connect to external tools, data sources and prompts. Any compatible client can use a server that speaks it, so a team builds the connection once. The article's point is that this kind of connector mattered for productivity as much as a new model did. Its linked specification is at modelcontextprotocol.io.

### Prompt engineering and agent skills
Prompt engineering is designing the instructions, examples and context given to a model so it produces the wanted output without changing its weights. Agent skills, which the article links to agentskills.io, package prompts so they can be reused and combined. The article's claim is that this made prompts more reusable and composable across work, which is the productivity gain Rahul describes.

**Takeaway 5. AI spend has a long tail.** Rahul says a small percentage of people, features or models contribute most of the spend, so a small set of interventions cuts costs a lot. The example is OpenAI's Luna model, about 50 times cheaper per task than OpenAI's Astra. Hundreds of Luna users can therefore spend less than a handful of Astra users.

**Takeaway 6. New joiners no longer set up local development environments.** New joiners use Inspect, Ramp's cloud-based dev environment. Engineers work through the web interface, the CLI or Slack, so there is no local setup.

**Takeaway 7. Review thoroughness is a trade-off against cost.** The article says it is possible to spend tens of thousands of dollars on a thorough review of one PR by having agents debate each other. It calls this an extreme example that shows review thoroughness is usually traded against tokens spent.

### Adversarial review
Adversarial review uses a separate agent or reviewer whose job is to try to disprove a proposed change before it is accepted. The article's reviewer agent debates a change with the agent that wrote it. Its strength is that the author and reviewer do not share the same blind spots. Its cost is that every extra round of challenge spends tokens, which is why takeaway 7 treats thoroughness as a budget decision.

**Takeaway 8. Review Buddy and Stamp Buddy are the same agent with different setups.** Review Buddy does AI code review. Stamp Buddy decides whether a human reviewer is needed. Both are Inspect sessions, configured differently and run in independent sessions.

### Multi-agent orchestration
Multi-agent orchestration coordinates several agents with different roles, deciding who acts when and how they hand over work and share state. Review Buddy and Stamp Buddy are a small example: two roles in the review flow, one checking the code and one deciding on human involvement. The article does not describe the coordination mechanism in detail, so the pattern is shown here only at the level the article gives.

**Takeaway 9. Ramp is experimenting with PRs that go to production without human involvement.** These are not live yet. The idea is that once Review Buddy and Stamp Buddy are reliable, certain changes that are guaranteed low risk could reach production with no human in the loop.

### Human-in-the-loop
Human-in-the-loop is a governance practice in which a designated person reviews or approves AI output before action is taken. Ramp's plan in takeaway 9 reduces that human role for changes classed as low risk. The article ties this to accountability: the on-call and rollback discussion in the episode is about who is accountable when an agent-driven change fails.

### Continuous integration and delivery (CI/CD)
Continuous integration verifies every change with automated builds and tests. Continuous delivery keeps the code releasable so it can reach production through an automated pipeline. Ramp's experiment is about a PR moving from merge to production with no human step, so it depends on the verification in the pipeline being trusted for that class of change.

**Takeaway 10. Ramp has largely stopped fine-tuning models.** Ramp's view is that fine-tuning is a bet against model scaling improvements. Three reasons are given. First, the work is repeated with each new model version, which may be much improved and can make the fine-tune pointless. Second, with hundreds of features and a lot of fine-tuning, it is hard to tell what data went into the model. Third, a fine-tuned model can act oddly. Ramp still fine-tunes rarely, in high-volume use cases where the team is certain a durable edge is achievable.

### Fine-tuning
Fine-tuning means further training a pre-trained model on a smaller, task-specific dataset. It changes the model's weights, so the result has to be rebuilt when the base model changes, which is the repeat-work problem the article describes. The cost is a model whose behavior is harder to trace back to its data. It makes sense when the task is narrow, the volume is high and the gain is expected to last.

> ❌ **Anti-pattern — fine-tuning to suppress one class of errors:** training a model to avoid a specific mistake. **Why people do it:** the usual first fix for an error is an instruction telling the model which mistake not to make, and the article does not say more about the motive. **Consequence:** the article warns that the model may go out of distribution and start acting on the "fix" prompt in unexpected ways. **Fix:** fine-tune only where the team expects a durable edge at high volume, and check for side effects before relying on it.

**Takeaway 11. Ramp has no engineering manager role, and never has.** Veeral says Ramp has never hired engineering managers who could not code or did not code, and the company has always believed in the "player/coach" model. The article calls this a surprise.

### Player/coach model
In a player/coach model, the leader still does the technical work they expect from others while also coaching. The article presents Ramp's version as the reason it has no management layer that stops coding. It is a hiring rule as much as an org chart choice.

**Takeaway 12. For performance reviews, business impact matters more than PR count.** Ramp focuses on business and customer impact, not the number of pull requests. PRs are not ignored; they are just not a primary metric. The article links this to an earlier podcast discussion about promotions and performance reviews at Anthropic with Katelyn Lesse.

## The Pragmatic Engineer deepdives relevant for this episode
The article lists these as related deep dives and gives no summaries, so this note does not expand them:
- Why Ramp built its own in-house coding agent, Inspect
- Inside OpenAI's agentic software factory
- How building software is changing at Anthropic
- What's the ROI of software engineers' spending on AI?
- Inference engineering for software engineers
- AI SRE: what is it, how could it change on-call and does it work?
- How Uber uses AI for development: inside look
- AI Engineering in the real world
- Software factories and code reviews with Harjot Gill
- Uber's AI infra, from the inside

## Timestamps
The times below are positions in the episode, not in the article.

| Time | Segment |
|---|---|
| 00:00 | Intro |
| 02:50 | How Veeral and Rahul joined Ramp |
| 04:51 | How Ramp's CTO merges hundreds of PRs in a month |
| 10:13 | Putting AI into forms, dropdowns, and merchant names |
| 13:42 | Ramp Labs and how teams choose models |
| 20:15 | Fine-tuning, inference, and spare GPU capacity |
| 27:22 | Laminar, Ramp's managed agent platform |
| 34:38 | Ramp Router and tracking AI spend |
| 40:20 | Where Ramp looks to cut AI costs |
| 43:32 | Onboarding and working with Inspect |
| 47:59 | How agents review each other's code |
| 51:21 | On-call assistance, rollbacks, and human accountability |
| 56:03 | AI-narrated before-and-after videos for bug fixes |
| 1:00:20 | Glass, Ramp's company-wide AI workspace |
| 1:04:42 | How non-engineers contribute code and share agent sessions |
| 1:08:50 | Engineering leads who still code |
| 1:10:27 | Hiring and evaluating engineers who work with AI |
| 1:18:43 | Building internal tools and bringing them to market |
| 1:25:46 | How agents are changing the engineering job |
| 1:27:06 | Building trust in AI and what comes next |
| 1:32:05 | Book recommendation |
| 1:33:16 | Closing takeaways |

## References
- Veeral Patel: website https://veeralpatel.com/, X https://x.com/vral, LinkedIn https://www.linkedin.com/in/patelveeral/. The article gives no links for Rahul Sengottuvelu.
- Book: Roll the Calls by Ari Emanuel, recommended by Veeral Patel: https://www.penguinrandomhouse.com/books/835662/roll-the-calls-by-ari-emanuel/. The article gives no reason beyond the recommendation.

## Links
- Ramp's acquisition of Cohere.io: https://ramp.com/blog/welcome-cohere. The article names the acquisition and links to Ramp's announcement.
- Why We Built Our Own Background Agent: https://engineering.ramp.com/post/why-we-built-our-background-agent. Ramp's engineering post on its background agent.
- Building Laminar: Ramp's Managed Agents Platform: https://builders.ramp.com/post/building-laminar. Ramp's post on the Laminar platform.
- How we built OCA, our AI on-call assistant: https://builders.ramp.com/post/how-we-built-oca-our-ai-on-call-assistant. Ramp's post on its on-call assistant.
- Introducing Router.com: https://ramp.com/blog/router-launch/. Ramp's launch post for Router.
- Introducing Glass: Learn things once: https://ramp.com/blog/introducing-glass. Ramp's launch post for Glass.
- Ramp AI Index: https://ramp.com/data/ai-index#adoption#overall. Ramp's AI index, pointing to its adoption data.

## Technologies, tools, and vendors
- Ramp Inspect: https://inspect.com. Ramp's coding harness and cloud dev environment, covered above.
- Ramp Router: https://router.com/. Ramp's model router, covered above.
- Ramp Glass: https://ramp.com/glass. Ramp's company-wide AI workspace.
- Ramp Labs: https://labs.ramp.com/. Named in the article's timestamps as where teams choose models.
- Jev AI: https://jevai.net/. Source of the decision API praised in takeaway 4.
- Gong: https://www.gong.io/. Named without further context.
- CodeRabbit: https://www.coderabbit.ai/. Named without further context.
- NVIDIA NeMo Switchyard: https://github.com/NVIDIA-NeMo/Switchyard. Named without further context.
- Modal Labs: https://modal.com/. Named without further context.
- OpenCode: https://opencode.ai/. Named without further context.
- Modal Sandboxes: https://modal.com/docs/guide/sandbox. Named without further context.
- Cloudflare Workers: https://developers.cloudflare.com/workers/. Named without further context.
- Claude Managed Agents: https://platform.claude.com/docs/en/managed-agents/overview. Named without further context.
- SGLang: https://github.com/sgl-project/sglang. An inference server; the article runs smaller LLMs on it.
- vLLM: https://vllm.ai/. An inference server; the article runs smaller LLMs on it.
- Model Context Protocol (MCP): https://modelcontextprotocol.io/. The protocol covered in takeaway 4.
- OpenAI Structured Outputs: https://platform.openai.com/docs/guides/structured-outputs. Named without further context.
- Agent Skills: https://agentskills.io/. The reusable prompt packaging covered in takeaway 4.

## For Kenji
Interpretation, not the author's: In an architect's work, Ramp's pattern puts model routing, spend tracking and review agents behind shared platforms, which maps onto gateway and governance design. The question it raises is this: in your own portfolio, which small set of workloads drives most AI spend, and who decides when those workloads move to a cheaper tier?

## 📚 Reading plan
### From the article
- [Why We Built Our Own Background Agent](https://engineering.ramp.com/post/why-we-built-our-background-agent) — the reasoning behind Inspect's background agent.
- [Building Laminar: Ramp's Managed Agents Platform](https://builders.ramp.com/post/building-laminar) — the design of the managed agent platform.
- [How we built OCA, our AI on-call assistant](https://builders.ramp.com/post/how-we-built-oca-our-ai-on-call-assistant) — how an AI system supports on-call work.
- [Introducing Router.com](https://ramp.com/blog/router-launch/) — the launch of the model router.
- [Introducing Glass: Learn things once](https://ramp.com/blog/introducing-glass) — how Ramp runs its company-wide AI workspace.
- [Ramp's acquisition of Cohere.io](https://ramp.com/blog/welcome-cohere) — the acquisition the article names.
- [Ramp AI Index](https://ramp.com/data/ai-index#adoption#overall) — Ramp's data on AI adoption.
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) — the protocol behind takeaway 4.
- [Agent Skills](https://agentskills.io/) — reusable prompt packaging from takeaway 4.
- [Modal Sandboxes](https://modal.com/docs/guide/sandbox) — one of the sandbox tools the article names.
- [Roll the Calls](https://www.penguinrandomhouse.com/books/835662/roll-the-calls-by-ari-emanuel/) — the book Veeral recommends.

### To go further
- Flex or batch-style pricing tiers from the major AI labs — to check the latency guarantee you give up for a lower price.
- Multi-agent review and adversarial review — to design a review budget that matches the risk of each change.
- Fine-tuning versus prompting and retrieval — to decide when a custom model is worth its repeat cost.
- Player/coach engineering leadership — to compare Ramp's no-manager model with the structures you work in.

## Concepts
- [Agent harness](/concepts/ai-ml/agent-harness.md)
- [AI agent](/concepts/ai-ml/ai-agent.md)
- [AI gateway](/concepts/ai-ml/ai-gateway.md)
- [Model Context Protocol (MCP)](/concepts/ai-ml/model-context-protocol.md)
- [Prompt engineering](/concepts/ai-ml/prompt-engineering.md)
- [Inference throughput/latency/cost](/concepts/ai-ml/inference-tradeoffs.md)
- [Local inference](/concepts/ai-ml/local-inference.md)
- [Embedding](/concepts/ai-ml/embedding.md)
- [Fine-tuning](/concepts/ai-ml/fine-tuning.md)
- [Multi-agent orchestration](/concepts/ai-ml/multi-agent-orchestration.md)
- [Adversarial review](/concepts/ai-ml/adversarial-review.md)
- [Human-in-the-loop](/concepts/ai-ml/human-in-the-loop.md)
- [Version control and code review](/concepts/software-engineering/version-control-code-review.md)
- [Continuous integration and continuous delivery (CI/CD)](/concepts/software-engineering/ci-cd.md)
- [Quantization](/concepts/ai-ml/quantization.md)
- [Caching](/concepts/backend-systems/caching.md)
