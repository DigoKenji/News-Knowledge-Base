---
type: Narration
title: Why your AI agent permission model might fail, and how we rebuilt ours twice
description: Audio episode (about 8 minutes) on the note "Why your AI agent permission model might fail, and how we rebuilt ours twice".
narrates: /notes/security/2026-12-12-why-your-ai-agent-permission-model-might-fail-and-how-we-reb.md
lang: en
order: 2
est_minutes: 8
style: dialogue
notion_url: https://app.notion.com/p/434baf74172d81c8b0bdeb8d42d5be0d
---
A: Today: artificial intelligence agents, AI agents, and what they may see. The article is "Why your AI agent permission model might fail, and how we rebuilt ours twice," by Andrew Filev, on CIO.com.

B: And "twice" matters. The author's team built three permission models for their agent in under a year; most teams know only one.

A: Why should an architect care right now?

B: Microsoft showed at Ignite how it wants companies to manage agents: each agent gets its own identity, some with email and Teams accounts. That's close to the author's second design, the one that team moved past.

A: Quick detour. What counts as an AI agent here?

B: It's a language model that decides, step by step, which tool actions to take toward a goal, then adapts to the results. Once it can act, its reach matters.

A: So what's the big idea?

B: An agent working for a person should carry that person's access, nothing more. The rules that keep it safe belong in plain code around the model, not in its instructions. And scheduled jobs, with no person behind them, get an identity of their own.

A: So: borrow the user's access, enforce rules in code, and give the jobs on a timer their own badge.

A: Start with Microsoft's design. What's an agent identity?

B: It's an account that belongs to the agent itself, separate from any human user, with its own permissions. Information technology, IT, can manage it with the tools it already uses for people.

A: Those tools being identity and access management?

B: Right. Identity and access management, IAM, manages identities through their lifecycle and controls what each can access. Authentication checks who you are; authorization decides what you may do. This story is about authorization.

A: And the catch?

B: Its reach becomes a fixed set of grants someone must keep aligned with what it should know and do.

A: Walk me through version one.

B: One agent per space, like a project, channel or room. It sees everything inside and nothing outside. Permissions follow room membership, which the author calls easy to understand.

A: Where does it break?

B: When people ask real questions. Say a product question needs the latest engineering decision; the agent can't see it, because work doesn't stay in one room. Fine for a point problem, short in open-world work.

A: Version two is the agent that looks like an employee?

B: Yes, role-based agents, like a product manager agent with a name and that role's usual spaces. The author calls it "social skeuomorphic" design.

A: Wait, skeuomorphic? Like the old app icons?

B: Early icons were drawn as leather notebooks and trash cans; by the same logic, this is software drawn as a colleague. Everyone knows how to work with one, and IT knows how to manage an identity.

A: So what goes wrong?

B: Freshness. People pick up information as they go, like a decision heard at lunch. The role agent only gets what someone remembered to hand it, so a month later the author couldn't be sure it wasn't missing a critical piece.

A: There's also a human resources example, an HR agent.

B: Give it employees' private data, and Joe might learn Mary's salary. Without it, it's useless for many HR tasks. So you build two HR agents and remember which to use.

A: And that multiplies across roles.

B: Until it's easier to solve the problem alone than to work out which agent is fully enabled. And no catalog solves an HR agent that helps me with my private question and you with yours.

A: The author says these aren't yet the "AI employees" vendors promise. Why?

B: They can't be trusted to share the right data and withhold the wrong data. Even top models are vulnerable to prompt injection and sometimes misjudge.

A: Define prompt injection.

B: Text the model reads, like a document or message, carries instructions the model follows instead of its own. It's one risk in AI security, which protects AI systems against attacks on their data, models and behavior.

A: So where do the guardrails go?

B: In the harness. An agent harness is everything that isn't the model: the code that builds context, offers tools, runs the loop, enforces rules and keeps state. Guardrails go there, as deterministic code.

A: Because a sentence in the prompt can be talked out of it.

B: Exactly. If the model decides, an injection or a bad call can override the rule. It's a lock on the door versus a sign asking people not to come in.

A: Let's get to version three, the omni-agent.

B: One agent for the whole company that inherits the permissions of whoever's using it. When your access changes, the agent's changes too. The agent you direct shouldn't reach data you can't reach.

A: So no second permission set and no guessing which agent to use.

B: Right. The author calls it "polymorphic." There's also "dual identity": actions taken on a user's command are clearly marked, carrying both the person who asked and the agent that acted.

A: Is that the finish line?

B: Not quite. Permission to read isn't permission to share. The head of HR asks, in a channel with forty managers, "What was our average raise this year?" The agent can open everything the head of HR can.

A: And a helpful agent overshares.

B: It gives the percentage, then adds the three largest raises, with names. The first part answers the question; the second is the problem.

A: How did they fix it?

B: With an audience check. Before posting in a shared space, the harness compares the sources it used with the people who'll see the reply. If everyone could have opened them, it answers; if not, a separate AI check reads the reply for intent and sensitivity and asks the user for approval when needed.

A: That's human-in-the-loop.

B: Yes, a designated person approves an output before it takes effect, here only when the check flags a reply.

A: Where does each version fit in a system I'd design?

B: The omni-agent fits person-driven work, most of what a general agent does all day. The space agent fits a one-space point problem. The author ties the second design to scheduled, automated work.

A: Give me the scheduled case.

B: Think of a nightly warehouse load, or a Monday report. It runs for the company. Run it as one employee and it breaks or changes scope when they change roles or leave, and it sees everything they see.

A: So it gets its own identity.

B: With exactly the access the job needs. That's least privilege: every user, service and program gets only the access its task needs.

A: Quick traps. First?

B: Splitting the catalog by permission set. Questions fall between agents, and someone keeps the sets in step by hand.

A: Second?

B: Guardrails living only in the prompt. Enforce them in harness code.

A: And answering with everything you can read?

B: Compare the sources with the audience before posting. And never run a scheduled job under someone's account.

A: To recap: Filev's team went from room-scoped agents to colleague-style agents to one omni-agent that inherits the user's access. Rules live in deterministic harness code, and an audience check guards what gets said to whom. Jobs without a person get their own identity, under least privilege.

A: Two questions to think about. Why does a role agent's context go stale even when its grants look right? And why isn't read access enough to decide what an omni-agent may post in a shared channel?
