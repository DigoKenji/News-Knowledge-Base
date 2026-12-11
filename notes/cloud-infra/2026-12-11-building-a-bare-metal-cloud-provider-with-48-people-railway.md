---
type: Article Summary
title: 'Building a bare-metal cloud provider with 48 people: Railway'
description: A team of 48 built a bare-metal cloud because, by the founder's math, each server pays back in about 2.5 months.
resource: https://newsletter.pragmaticengineer.com/p/building-a-bare-metal-cloud-provider
tags:
- cloud-infra
- distributed-system
- fault-tolerance
- control-plane
- automated-reasoning
- incident-response
- least-privilege
- penetration-testing
- ai-agent
- bare-metal
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-11T06:47:00-03:00'
sources:
- resource: https://newsletter.pragmaticengineer.com/p/building-a-bare-metal-cloud-provider
  title: 'Building a bare-metal cloud provider with 48 people: Railway'
  author: Gergely Orosz
status: stable
source_url: https://newsletter.pragmaticengineer.com/p/building-a-bare-metal-cloud-provider
source: Pragmatic Engineer
source_type: blog
published: '2026-12-09'
domain: cloud-infra
concepts:
- distributed-system
- fault-tolerance
- control-plane
- automated-reasoning
- incident-response
- least-privilege
- penetration-testing
- ai-agent
- bare-metal
selected_by: theme
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/433baf74172d810db4eff5ca67dc767f
---

## 🎯 Core thesis
A team of fewer than 50 people can run its own bare-metal cloud economically, because by Jake Cooper's numbers each server pays back in about 2.5 months and redundancy is built into the racks; rented cloud capacity covers demand that outpaces what Railway can buy.

## 🧭 Why the author wrote it
Gergely Orosz interviews Railway founder Jake Cooper, who started Railway in 2020 after leaving Uber and now operates its own hardware with fewer than 50 people. The story starts with a series of bad Google Cloud outages that led Jake to propose owning data centers. If the thesis holds, a fast-growing company does not have to rent its core infrastructure, and its reliability work moves into rack design, orchestration and formal verification.

## In this episode
The episode asks how to build a cloud provider from scratch on bare-metal servers in 2026. Railway is described as a startup founded in 2020 with more than 5 million users, ranked 11th fastest-growing startup by revenue on the Ramp 100 list, and still under 50 people. The discussion covers the economics of bare metal, the orchestrator that decides where workloads move, the CPU shortage, AI-driven growth, a six-week onboarding process and the October security incident. Jake also says he would rather have started with Rust.

## Takeaways from the conversation with Jake
The author selects 14 areas from the conversation. They are kept below in the original order.

### 1. Uber layoffs made Railway possible
In March 2020, Uber's ridesharing business collapsed overnight because of the Covid-19 outbreak. Jake was in his early twenties and was relaxed about the expected 20% staff cuts, so he chose to "volunteer as tribute" and put himself on the layoff list. He was let go, and Railway was founded a few months later.

### 2. A dashboard complaint became a product
At Uber, Jake disliked the AWS dashboard every time he needed a Postgres instance. He built a tool that provisioned Postgres over a REST API, then added Redis and MySQL. Other people asked to use it, which showed demand for provisioning that is much smoother than AWS offers.

> ❌ **Anti-pattern — Clicking through a vendor console for routine provisioning (implied by the article):** spinning up each database by hand in the provider's dashboard. **Why people do it:** the console is the default route the vendor offers. **Consequence:** slow, unintuitive setup that other engineers also end up asking to avoid. **Fix:** wrap the provisioning in an API, as Jake did with Postgres, and expose it to others.

### 3. A five-second provisioning promise
Jake's launch goal was to make infrastructure fast. He set the service level target for database provisioning so that it never takes more than five seconds. The article says Railway has kept that principle of working with infrastructure to keep it fast.

### 4. Owning data centers, and the payback math
A series of bad GCP outages gave Jake the idea to build bare-metal data centers. The article says this contradicted the conventional view that owning a data center is uneconomical, and that large neoclouds such as Vercel run on AWS or GCP. The reported figure is four years for a server to pay back its cost. Jake ran the numbers, using hardware prices and what Railway charges, and found about 2.5 months per server. He notes that the payback period grew as hardware became more expensive, but the move still made sense.

> ❌ **Anti-pattern — Deciding build versus rent from conventional wisdom (implied by the article):** assuming owned data centers are uneconomical without running per-unit numbers. **Why people do it:** the article describes this as the conventional view, held even by large neoclouds that rent. **Consequence:** the team keeps paying rented prices and absorbs outages it cannot control. **Fix:** calculate payback per server with your own prices and recalculate when prices move.

### 5. Redundant machines and no onsite engineers
Railway designed its own racks and made every critical part double or triple redundant, including the networking card, CPU, power supply and storage. An engineer dared Jake to pull a cable from a machine running production workloads. He did, and nothing happened, which the article treats as proof that the redundancy works. This is what lets the company run its data centers remotely.

### 6. A support forum that AI agents learn from
Central Station is Railway's public support forum. It was designed to work more like Stack Overflow than like Intercom or Zendesk. Railway engineers answer questions from users and their agents, which has built a knowledge base of hundreds of thousands of documents. The article says AI agents have been trained on it.

### 7. Agents are most of the users
Jake says 70% of Railway users are now AI agents, up from 5% in January. He says that managing Railway through Claude or Cursor is now far more common than using the web dashboards. The author notes that Railway bet early on agents shaping infrastructure purchases and operations.

### 8. The CPU crunch
Railway feels the CPU shortage. It is common for prices to rise 20–30% between a recent quote and the moment an order is confirmed, so the company buys when it can. Jake is confident the business will grow with AI, and says:

> "Inference makes tokens. Tokens make code. And code has to be hosted somewhere!"

### 9. Rust, and the agent validation loop
If Jake started Railway today, he would choose Rust. Railway was built with TypeScript and Go, and Jake expects to remove all Go from the stack next year. He gives two reasons for Rust: its best-in-class performance, and how well it fits the "agent validation loop", since the compiler flags far more kinds of error at compile time than other languages.

> 🔎 Added context: The agent validation loop is the article's term for an agent writing code, checking it and correcting it. The article does not spell out the loop itself.

### 10. Formal verification and a Rust distributed filesystem
Railway uses Stateright, a model checker for distributed systems, along with TLA+ and Antithesis for verification and validation. It also built a custom distributed filesystem in Rust. A write goes to NVMe, gets a quorum from peer nodes, and is then copied to NAS. The team says it built this with AI agents and formal verification.

> 🔎 Added context: A quorum is the minimum number of replicas that must confirm a write before it counts as stored, so the data survives some node failures. TLA+ is a specification language used to model-check the design of concurrent and distributed systems.

### 11. Fight fire with fire after the October incident
Railway was breached in October and has published a detailed postmortem. Jake's main lesson is to attack your own systems on a continuous basis. That includes running "abliterated" models against the codebase before attackers do. The other lessons are hardening services, removing all unnecessary and risky access, and having a clear communications policy for when it is needed. Jake believes broad, public security disclosure is the right approach, and says Railway has been doing that.

> 🔎 Added context: An abliterated model is a language model whose refusal behaviour has been removed, so it will work on offensive probing tasks. The article does not explain the technique.

### 12. A six-week onboarding path, and no weekends
Onboarding is six weeks in three phases:
- Weeks 1–2: five onboarding tasks, each trivial enough to check when finished.
- Weeks 3–4: two more complex projects to plan, and an on-call shift to learn how the systems work.
- Weeks 5–6: the engineer should be able to say what the company needs next, then go and build it.

Engineers rarely work weekends. Jake rejects the "996" model (9am to 9pm, six days a week) as a brutal schedule that leaves no energy for creativity. He still works five and a half days, since as a founder he has a large vested stake in the company.

> ❌ **Anti-pattern — The 996 schedule (named in the article as a model to reject):** 9am to 9pm, six days a week. **Why people do it:** the article does not give a reason. **Consequence:** according to Jake, it leaves no energy for creativity. **Fix:** a sustainable pace, with weekend work rare; Railway's engineers hardly ever work weekends.

### 13. Shorter system lifespans at hypergrowth
Jake expects systems at AI hypergrowth companies to have shorter lives. In the past, solid systems were designed for an 18-month period and for one to two orders of magnitude of growth. He now argues that 6–9 months is the best that can be planned for, while growth is still one to two orders of magnitude. So the burden of excellence rises for engineering. He also says engineers should write an almost infinite number of tests, because tests are "basically free now."

### 14. Taste, structure and agency
Jake names taste, structure and agency as what separates standout engineers. Taste is the ability to create solid, well-thought-out designs. Structure gives clear patterns for agents to follow and helps avoid sloppy code. Agency means everyone at Railway is expected to find work that matters and then execute it. The author's own view is that this agency is how Railway grew to more than 5 million customers with fewer than 50 people.

> ❌ **Anti-pattern — Letting agents generate code without clear patterns (implied by the article):** asking agents to produce code in a codebase with no consistent structure. **Why people do it:** the article does not say; generation is fast. **Consequence:** sloppy code, which the article says structure is meant to prevent. **Fix:** write down clear, repeatable patterns that agents can follow.

## The Pragmatic Engineer deepdives relevant for this episode
- The Pulse: What can we learn from the Railway hack? — background on the October incident.
- Pushing software engineering limits with "napkin math" — the same kind of back-of-envelope reasoning as the payback calculation in takeaway 4.
- Inside Uber's move to the Cloud — Uber's own infrastructure path, from the period in takeaway 1.
- Scaling Uber with Thuan Pham (Uber's first CTO) — leadership context for the Uber years.
- The history of servers, the cloud, and what's next — the rent-versus-own question in the long run.
- Startups on hard mode: Oxide. Part 1: Hardware — another company that built on owned hardware.
- How to debug large, distributed systems: Antithesis — the testing tool in takeaway 10.
- How Uber Built its Observability Platform — observability, which the article does not cover in depth.
- Software correctness & supply chain security, with Sean Allen — correctness and supply chain, linked to takeaways 10 and 11.

## Timestamps
- 00:00 Intro
- 02:56 Railway's scale today
- 04:14 Uber
- 08:27 How Railway started
- 15:08 Railway's original pitch
- 19:45 The tech stack
- 26:04 Railway's orchestrator
- 31:16 The CPU shortage
- 35:08 AI-driven growth
- 40:39 Google Cloud outages that pushed Railway to bare metal
- 45:19 The economics of bare metal
- 50:33 Running data centers "remotely"
- 53:20 Returning to Google Cloud
- 56:13 How Railway builds software
- 59:05 Coding agents, sandboxes, and a custom filesystem
- 1:01:14 How a team of 48 runs a cloud
- 1:04:57 Why engineers rarely work weekends
- 1:09:41 AI spending without a cap
- 1:12:45 Railway's six-week onboarding
- 1:18:27 Railway's October security incident
- 1:30:14 What great engineers do in the AI era
- 1:33:57 Book recommendation
- 1:36:54 Takeaways

## References
### Where to find Jake Cooper
- Website: [justjake.me](https://justjake.me/)
- LinkedIn: [linkedin.com/in/thejakecooper](https://www.linkedin.com/in/thejakecooper/)
- GitHub: [github.com/JakeCooper](https://github.com/JakeCooper)

### Book recommendations
- Getting to Yes: Negotiating Agreement Without Giving In, by William L. Ury and Roger Fisher — [link](https://www.amazon.com/dp/0395631246/)
- Designing Data-Intensive Applications, by Martin Kleppmann — [link](https://www.oreilly.com/library/view/designing-data-intensive-applications/9781491903063/)
- Clean Code, by Robert C. Martin — [link](https://www.oreilly.com/library/view/clean-code-a/9780136083238/)
- Code Complete, by Steve McConnell — [link](https://www.oreilly.com/library/view/code-complete-2nd/0735619670)

## Links
- [Railway](https://railway.com/)
- [Railway's Metal migration announcement](https://railway.com/changelog/2025-06-27-metal-migration-complete)
- [Railway Metal Gen 2](https://blog.railway.com/p/railway-metal-gen-2)
- [Railway's October 21 security incident report](https://blog.railway.com/p/incident-report-october-security-incident)
- [Railway Central Station, the public support forum](https://station.railway.com/)
- [Uber Engineering on testing with isolated traffic](https://www.uber.com/us/en/blog/simplifying-developer-testing-through-slate/)
- [Railway live stats](https://railway.com/stats)

The article lists these without URLs: the Code Complete podcast episode, Railway's move off Google Cloud, and Jake's take on working weekends.

## Technologies, tools, and vendors
- [PostgreSQL](https://www.postgresql.org/), [Redis](https://redis.io/), [Cadence](https://cadenceworkflow.io/), [Temporal](https://temporal.io/)
- [Go](https://go.dev/), [TypeScript](https://www.typescriptlang.org/), [Rust](https://www.rust-lang.org/)
- [TLA+](https://lamport.azurewebsites.net/tla/tla.html), [Stateright](http://github.com/stateright/stateright)
- [Envoy](https://www.envoyproxy.io), [Railway for Agents, including the Railway MCP](https://docs.railway.com/agents)
- [Google Cloud](https://cloud.google.com/), [Amazon Web Services](https://aws.amazon.com/)
- [OpenCode](https://opencode.ai), [Fireworks AI](https://fireworks.ai), [M3 / Chronosphere](https://m3db.io)

## 🧠 Mental models
### Payback period as the build-or-rent test
**The model:** Owning hardware is justified when each unit recovers its cost quickly compared with how long it is useful. Jake's figure of about 2.5 months per server, against a reported four years, shows how far the answer can move.
**How to apply it:** Compute payback per unit with your own purchase price and your own revenue per unit, and recalculate when quotes change. The article notes payback got longer as hardware prices rose, but the decision still held.

### Redundancy you can prove by breaking it
**The model:** Duplicate every component on each failure path, so that one failure does not interrupt service, and then test that claim against live hardware.
**How to apply it:** Pick a component in production and remove it under controlled conditions. The article's cable-pull test is its example of this.

### Fight fire with fire
**The model:** Attack your own system continuously with the tools an attacker would use, and fix what you find before they do.
**How to apply it:** Schedule automated adversarial runs against your own code, and remove any access that is not needed. The article gives running abliterated models against the codebase as Railway's example.

### Taste, structure and agency
**The model:** Strong engineers provide sound design (taste), clear patterns that people and agents can follow (structure), and ownership of work that matters (agency).
**How to apply it:** Write patterns down as examples or specifications so agent output stays consistent, and expect each engineer to propose their own work.

## 🔑 Key takeaways
- By Jake's math, a server pays back in about 2.5 months, against a reported four years under conventional assumptions.
- Railway's racks make every critical component double or triple redundant, and pulling a cable from a production machine caused no outage.
- Railway verifies its distributed-system code with Stateright, TLA+ and Antithesis, and built a Rust distributed filesystem that waits for a peer quorum.
- AI agents are 70% of Railway users, up from 5% in January, so agent-facing interfaces now matter more than dashboards.
- After the October breach, Railway's response was continuous self-attack, removing unnecessary access and broad public disclosure.
- Jake now plans for 6–9 months of system life at AI hypergrowth, with growth still one to two orders of magnitude, so tests are the cheap investment.
- Railway's six-week onboarding and rejection of the 996 schedule are deliberate choices, and Jake attributes standout engineering to taste, structure and agency.

## 🏛️ For Kenji
This is your interpretation, not the author's. The build-or-rent arithmetic in takeaway 4 is a concrete template for architecture reviews of AI capacity, where the article says prices can move 20–30% between quote and order. The redundancy-by-breaking test is a way to check resilience claims in your own platform proposals. One question it raises: at what utilisation and price drift does owned capacity stop paying back faster than renting in your organisation?

## 📚 Reading plan
### From the article
- [Railway's October 21 security incident report](https://blog.railway.com/p/incident-report-october-security-incident) — the primary postmortem behind takeaway 11.
- [Railway Metal Gen 2](https://blog.railway.com/p/railway-metal-gen-2) — the hardware generation behind the bare-metal design.
- [Railway's Metal migration announcement](https://railway.com/changelog/2025-06-27-metal-migration-complete) — the dated record of the migration.
- [Uber Engineering on testing with isolated traffic](https://www.uber.com/us/en/blog/simplifying-developer-testing-through-slate/) — the testing approach the article links; read it for the testing side.
- [Designing Data-Intensive Applications](https://www.oreilly.com/library/view/designing-data-intensive-applications/9781491903063/) — the book Jake recommends, for the distributed-systems foundations behind quorum writes.
- [Railway live stats](https://railway.com/stats) — current scale figures to check the article's numbers against.

### To go further
- Stateright and TLA+ — model checking for distributed systems, the verification stack in takeaway 10.
- How to debug large, distributed systems: Antithesis (The Pragmatic Engineer) — the testing tool Railway uses.
- Startups on hard mode: Oxide. Part 1: Hardware (The Pragmatic Engineer) — another company that built on owned hardware.
- The history of servers, the cloud, and what's next (The Pragmatic Engineer) — background for the rent-versus-own question.

## 🔗 Concepts
- [Distributed system](/concepts/backend-systems/distributed-system.md)
- [Fault tolerance and redundancy](/concepts/backend-systems/fault-tolerance.md)
- [Control plane](/concepts/cloud-infra/control-plane.md)
- [Automated reasoning](/concepts/software-engineering/automated-reasoning.md)
- [Incident response](/concepts/security/incident-response.md)
- [Least privilege and defense in depth](/concepts/security/least-privilege.md)
- [Penetration testing and vulnerability assessment](/concepts/security/penetration-testing.md)
- [AI agent](/concepts/ai-ml/ai-agent.md)
- [Bare metal](/concepts/cloud-infra/bare-metal.md)
