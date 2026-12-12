---
type: Article Summary
title: Why your AI agent permission model might fail, and how we rebuilt ours twice
description: Agents acting for a person should inherit that person's access, with guardrails enforced in harness code, while
  scheduled jobs need their own identities.
resource: https://www.cio.com/article/4258618/why-your-ai-agent-permission-model-might-fail-and-how-we-rebuilt-ours-twice.html
tags:
- security
- iam
- ai-agent
- agent-harness
- identity-access-management
- authentication-authorization
- least-privilege
- human-in-the-loop
- ai-security
- agent-identity
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-12T06:47:00-03:00'
sources:
- resource: https://www.cio.com/article/4258618/why-your-ai-agent-permission-model-might-fail-and-how-we-rebuilt-ours-twice.html
  title: Why your AI agent permission model might fail, and how we rebuilt ours twice
  author: Andrew Filev
status: stable
source_url: https://www.cio.com/article/4258618/why-your-ai-agent-permission-model-might-fail-and-how-we-rebuilt-ours-twice.html
source: CIO.com
source_type: blog
published: '2026-12-10'
domain: security
subdomain: iam
concepts:
- ai-agent
- agent-harness
- identity-access-management
- authentication-authorization
- least-privilege
- human-in-the-loop
- ai-security
- agent-identity
selected_by: theme
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/434baf74172d81c8b0bdeb8d42d5be0d
---

## 🎯 Core thesis
Agents that act for a person should inherit that person's access and run their guardrails in deterministic harness code, while scheduled jobs need identities of their own.

## 🧭 Why the author wrote it
The author's team built three permission models for its own agent in under a year, and most teams know only one of them. The article starts from Microsoft's push to give every agent its own identity, which resembles the second of those designs. If the thesis holds, companies should stop managing agents as colleagues with separate permission sets and let each request carry the access of the person making it.

## As Microsoft makes the case for giving every AI agent its own identity, here is what we learned from building that design, the one before it and the one after.
The opening deck sets up the story. Microsoft showed at Ignite how it wants companies to manage agents: each agent has a distinct identity, and some hold user accounts with access to email and Teams. The author says he knows this design well because his team built it, as the second of three models. He adds that most teams know only one of the three, so the article compares where each works and where it falls short.

### Agent identity
An agent identity is an account that belongs to the agent itself, separate from any human user, with its own grants. Under this model an agent can hold a user account with access to email and Teams, so IT can manage it with the same tools it uses for people. The appeal is that the operational machinery already exists. The cost is that the agent's reach becomes a fixed set of grants that someone must keep aligned with what the agent should know and do. The rest of the article tests that cost.

> 🔎 Added context: Identity and access management covers creating, granting and revoking identities and their permissions. Least privilege means each identity gets only the access its task needs.

## Version 1: An agent for each space
### Space-scoped agent
The first design ties an agent to a space such as a project, channel or room, so it sees everything inside that space and nothing outside it. Permissions follow room membership, which the author calls easy to understand, and that matters because simple rules are easier to trust when permissions are reviewed. You talk to the agent in the room, and it answers from the room's material. The model breaks once people ask real questions, because work does not stay in one space. A product management question may need the latest engineering decision, and the agent cannot see it. The author's verdict is that these agents solve a point problem but fall short in complex, open-world work.

## Version 2: An agent that looks like an employee
### Role-based agent
The second design builds agents around roles, such as a product manager agent with a name, a role and access to the spaces that role would normally use. Permissions are assigned to match a job rather than a room. The author says this fits how organizations already think about people, which is why the design has real appeal. The weakness the article finds is freshness: the agent knows only what someone remembered to grant or pass along.

### Social skeuomorphic design
This is the author's label for software made to look like a colleague, by analogy with early app icons drawn as leather notebooks and trash cans. Microsoft's new agent user accounts broadly follow this model. Its appeal is that everyone already knows how to work with a colleague, and IT already knows how to manage an identity. The article credits the model with that appeal and then tests its weaknesses in the sections that follow.

### Manually maintained context
Employees pick up information as they go: they ask for access, get pulled into a thread, or hear about a decision at lunch. A role agent receives only what someone remembered to give it. The author therefore could never be sure, when asking a complex and consequential question a month later, that the agent had all the context or was missing a critical new piece. Knowledge in this design depends on a person's memory of what to hand over.

### Permission trade-offs in an HR agent
The article's example is an HR agent. With access to employees' private data, Joe might accidentally learn Mary's salary. Without that access, the agent is useless for many HR tasks, so you must design two HR agents and remember which to use. Repeat that across roles and the catalog grows until an employee finds it easier to solve the problem alone than to work out which agent is fully enabled. The author adds a dilemma no catalog solves: an HR agent that helps me with my private question and you with yours.

> ❌ **Anti-pattern — agent catalog split by permission set:** one narrowly scoped agent per permission level, such as an HR agent with employee data and an HR agent without it. **Why people do it:** the article does not say, but each split answers one access question on its own. **Consequence:** employees must pick the right agent, some questions fall between agents, and the permission sets must be kept in step by hand. **Fix:** one agent that inherits the requesting user's access, as in version 3.

### Agent harness
The author says version 2 agents are not yet the "AI employees" vendors promise, because they cannot yet be trusted to share the right data and withhold the wrong data. Even the top models are vulnerable to prompt injection and sometimes misjudge, so guardrails belong in the harness, which is the software around the model. The article's wording is that they should be deterministic code, not part of the agent's own instructions.

> 🔎 Added context: Prompt injection is an attack in which text the model reads, such as a document or message, contains instructions that the model follows in place of its own.

> ❌ **Anti-pattern — guardrails in the agent's instructions:** a rule such as "never share private data" written only into the agent's prompt. **Why people do it:** the article does not say, but a prompt is the most direct place to state a rule. **Consequence:** prompt injection or an occasional misjudgment can override the rule, because the model is the component that decides. **Fix:** enforce the rule in deterministic harness code that the model's output cannot talk its way past.

## Version 3: The omni-agent
### Inherited permissions
The third design uses a single agent for the whole company that inherits the permissions of whoever is using it. An employee's request runs with that employee's access, and when their access changes, the agent's changes with it. The governing assumption is that the agent you direct should not reach data you cannot reach. This removes the second permission set to maintain and the puzzle of which agent to use. The author calls it a "polymorphic" design, or an omni-agent when it is available in every space.

### Dual identity
Because the agent acts on the user's behalf, the article introduces "dual identity": actions taken under a user's command are clearly marked as such. Each action therefore carries both the person who asked and the agent that performed it. The article presents this marking as part of the design, not an afterthought.

### Read access is not share access
Permission to read a document does not mean permission to share its contents. The example is the head of HR asking, in a channel with forty managers, "What was our average raise this year?" The agent can open everything the head of HR can open. A helpful reply would give the percentage and add the three largest raises, with names. The first part fulfills the question, while the second creates the problem, and the author says this required a new set of guardrails.

> ❌ **Anti-pattern — answering with everything you can read:** returning the most helpful complete answer from every source the user may open, regardless of who is in the room. **Why people do it:** the article does not say, but a complete answer is what a user asks for. **Consequence:** sensitive details reach an audience that could not open the sources. **Fix:** compare the sources used with the audience before posting, and check the reply when they differ.

### Audience check
Before the omni-agent posts into a shared space, the harness compares the sources it used with the people who will see the reply. If all of them could have opened those sources, the agent answers. If some could not, a separate AI check reads the reply for intent and for the sensitivity of what it discloses, and asks the user for approval when needed.

> 🔎 Added context: Human-in-the-loop means a designated person approves an output before it takes effect. Here, approval is requested only when the audience check flags a reply.

## Where each version fits
### Identity follows the work
The third design fits person-driven work, where the person asks and the agent acts for them, which the article says is most of what a general agent does all day. The first design still fits a point problem where everything the agent needs lives in one space. The second design is the one the article connects with scheduled, automated work.

### Scheduled jobs need their own identity
A job that loads data into the warehouse every night, or a report that goes out every Monday, runs on behalf of the company. It should not run under one employee's identity, because that employee may change roles or leave, and the job has no reason to inherit everything they can see. Such work should have an identity of its own with [exactly the access the job needs](https://csrc.nist.gov/glossary/term/least_privilege).

> ❌ **Anti-pattern — running jobs as a person:** scheduled tasks that run under one employee's account. **Why people do it:** the article does not say, but the person's account is already there to use. **Consequence:** the job breaks or changes scope when that person changes roles or leaves, and it can see everything they can see. **Fix:** give the job its own identity with only the access it needs.

### Least privilege
Least privilege means giving every user, service and program only the access it needs for its task. The article applies this to scheduled jobs, and by extension to any agent identity. For an agent, it asks for the smallest grant that still lets the agent do its job.

## 🧠 Mental models
### Inherit, do not duplicate
**The model:** An agent acting for a person should carry exactly that person's access, so there is no second permission set to keep in step. When the person's access changes, the agent's changes with it.
**How to apply it:** Before creating a new agent, ask whether it could run under the requesting user's access, and create a separate identity only for work that runs without a person.

### Harness over instructions
**The model:** Rules that matter should live in deterministic code around the model, because the model can be injected or can misjudge.
**How to apply it:** List every rule the agent must never break, and implement each one as a check the harness runs rather than a sentence in the prompt.

### Read access is not share access
**The model:** Being allowed to see a source does not make its contents shareable with everyone who can see the reply.
**How to apply it:** Compare the audience of each reply with the audience of its sources before posting, and escalate for approval when they differ.

### Identity follows the work
**The model:** Who asks and who acts decides which identity should run a task. A person's request uses the person's access, and a scheduled job uses an identity of its own.
**How to apply it:** Classify each agent task as person-driven or automated, then assign it an identity and a grant set that match.

## 🔑 Key takeaways
- No single permission design fits all work: the author maps space-scoped agents to point problems, role agents to colleague-style use, and the omni-agent to person-driven requests.
- Space-scoped agents are simple to reason about, but they break when a question needs knowledge from another space.
- Role-based agents depend on people remembering what to grant and pass along, so their context can be incomplete.
- Guardrails belong in deterministic harness code, because even top models are open to prompt injection and sometimes misjudge.
- Inheriting the requesting user's access removes a second permission set, but the reply still needs a check against the audience it reaches.
- Scheduled jobs should run under their own identity with only the access they need, not under an employee's account.

## 🏛️ For Kenji
This is my interpretation, not the author's. In AI governance work, the question is less whether an agent may see data and more what it may say, and to whom, in each shared context. The audience check is a concrete pattern you could propose in a governance review, and it is the kind of control a watsonx-style governance program would need to evidence. A question it raises: when an omni-agent is correctly scoped to a user but the thread's audience changes mid-conversation, which identity and which approval should govern the next reply?

## 📚 Reading plan
### From the article
- [showed us last month at Ignite](https://devblogs.microsoft.com/foundry/whats-new-in-microsoft-foundry-ignite-2026/) — the vendor design the author describes as close to his second model, which is the context for the whole piece.
- [vulnerable to prompt injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) — the OWASP entry on prompt injection, the risk behind the argument for harness-level guardrails.
- [exactly the access the job needs](https://csrc.nist.gov/glossary/term/least_privilege) — NIST's glossary definition of least privilege, the principle behind the scheduled-job identity argument.
### To go further
- Identity and access management — how identities, grants and their lifecycle are designed and reviewed.
- Prompt injection defenses for agents — how to enforce rules in code outside the model.
- Information flow control — labeling data and tracking where it may go, the idea behind the audience check.
- Managed identities and service accounts in cloud platforms — how non-human identities are provisioned for automated jobs.

## 🔗 Concepts
- [AI agent](/concepts/ai-ml/ai-agent.md)
- [Agent harness](/concepts/ai-ml/agent-harness.md)
- [Identity and access management (IAM)](/concepts/security/identity-access-management.md)
- [Authentication vs authorization](/concepts/security/authentication-authorization.md)
- [Least privilege and defense in depth](/concepts/security/least-privilege.md)
- [Human-in-the-loop](/concepts/ai-ml/human-in-the-loop.md)
- [AI security and adversarial machine learning](/concepts/security/ai-security.md)
- [Agent identity](/concepts/security/agent-identity.md)
