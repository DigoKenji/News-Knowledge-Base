---
type: Article Summary
title: 'MCP 2.0: The BIGGEST MCP Upgrade Yet Just Dropped'
description: MCP has gained server-shipped skills, background tasks and user elicitation, making servers more capable and
  safer for agents.
resource: https://medium.com/ux-planet/mcp-2-0-the-biggest-mcp-upgrade-yet-just-dropped-e295e32b687a
tags:
- ai-ml
- model-context-protocol
- ai-agent
- human-in-the-loop
- context-engineering
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-10T06:47:00-03:00'
sources:
- resource: https://medium.com/ux-planet/mcp-2-0-the-biggest-mcp-upgrade-yet-just-dropped-e295e32b687a
  title: 'MCP 2.0: The BIGGEST MCP Upgrade Yet Just Dropped'
  author: Nick Babich
status: stable
source_url: https://medium.com/ux-planet/mcp-2-0-the-biggest-mcp-upgrade-yet-just-dropped-e295e32b687a
source: Medium save
source_type: medium
published: '2026-11-26'
domain: ai-ml
concepts:
- model-context-protocol
- ai-agent
- human-in-the-loop
- context-engineering
selected_by: saved-backlog
content: member-session
complete: 'yes'
notion_url: https://app.notion.com/p/432baf74172d81f2b3c6d297ded0203f
---

# MCP 2.0: The BIGGEST MCP Upgrade Yet Just Dropped

## 🎯 Core thesis
MCP has gained four capabilities (server-shipped skills, background tasks, user elicitation and direct file uploads) that make MCP servers more capable and safer for agent work, with direct file uploads announced but not yet rolled out.

## 🧭 Why the author wrote it
MCP was released more than two years before this article, and the author says the recent changes are so large that they justify calling it "MCP 2.0", available in Claude Code from version 2.1.331. If the thesis holds, an MCP server stops being a bag of functions that the model improvises around and becomes a package that also carries instructions, long-running work and approval points.

> 🔎 Added context: MCP (Model Context Protocol) is an open protocol for connecting AI applications to external tools, data sources and prompts. The "2.0" label is the author's name for these changes, not a formal version number described in the article.

## 1. Skills over MCP
### Skills
A skill is a set of instructions given to Claude to help it complete a certain kind of task. Until this release, skills were add-ons to the regular Claude environment. Now an MCP server can ship its own skills, so the server's author can package guidance together with the connection. The article describes the role of a skill inside a server as the same as outside it: it helps Claude work more effectively and predictably, acting as a playbook for the MCP connection. The author lists two practical benefits. First, the user does not have to teach Claude how to use the skills that come with the server, because the model learns to use them automatically. Second, a server maintainer can update a tool and its skill together, so the playbook stays in step with the tool's behaviour.

> ❌ **Anti-pattern — improvised tool use:** the model reads a server's method names and invents the procedure for each call. **Why people do it:** it is the default when a server offers only tools, and the model is usually good at guessing. **Consequence:** the result is what the model thought was right, which may not be how you wanted the task handled. **Fix:** ship the procedure as a skill with the server, so the playbook is written once by the people who own the tool.

The article lists three layers that an MCP server can now give Claude, which the next section of this note turns into a reusable model. Claude Code also lets you trigger a server's skill by hand. Type `/` and skills appear in the `server:skill` format. The article's example is:

```javascript
/docs:pdf report.pdf
```

**What this does:**
- `/` opens the Claude Code command list, where server skills are shown.
- `docs` is the name of the MCP server that provides the skill.
- `pdf` is the skill inside that server, so the server's playbook runs rather than an improvised procedure.
- `report.pdf` is the argument passed to the skill, here the file to work on.
- The `server:skill` naming keeps skills from different servers apart, so two servers can ship a skill with the same name.

## 2. Tasks
### Background tasks
With MCP 2.0, Claude can hand a large task to an MCP server and keep working in the same session. The server runs the job and reports back when it is complete, so the user does not wait on it. The article presents this as the main way the change unblocks long work: the session stays free while the server does the heavy lifting.

### Agentic workflows inside a server
The article says this makes it possible for an MCP server to run whole agentic workflows, not only single operations. Its example is detailed market research. The server might need 20 minutes to collect and process the information, and during that time the user can keep working on other parts of the project in the same session. The 20-minute figure is the article's illustration, not a measured benchmark.

## 3. Elicitation (aka Built-in guardrails)
### Elicitation
Elicitation is the mechanism that lets an MCP server request input from the user while a task is running. The article's headline claim is that Claude asks for your input before a dangerous operation performed through MCP. Its example is an agent that sends a dangerous command such as "Delete this GitHub repository". Before this change, prevention relied on Claude's permission system and on safeguards built into the server. With elicitation, the server itself can pause the operation and explicitly ask for confirmation before it continues.

Elicitation is not limited to dangerous operations. A server can also use it to request information it needs to finish the task. The article's example is a server that asks you to confirm the cost of creating a paid cloud service when it expects the operation to be expensive. Once you answer, the server continues the original task.

## 4. Direct file uploads to MCP servers
### Direct file upload
The article describes this as a major feature that Anthropic has announced but that has not rolled out yet, unlike the three features above. Claude would send files that belong to an MCP connection, such as PDFs, spreadsheets and images, directly to the server, without loading their contents into the model's context window. The author expects this to matter when Claude does not need to analyse the data itself but must pass it to an external service for processing. The stated benefit is less unnecessary context-window use and better token efficiency.

> 🔎 Added context: the context window is the amount of text a model can consider in one call. Content that is loaded into it costs tokens and competes with the instructions and history the model also needs.

The article includes a figure for each of the four sections. They are not reproduced in this note.

## Want to master Claude Code?
The article ends with a promotion for the author's paid guide to Claude Code, which he says is updated weekly and covers integrating Claude Code into a design process. It is the author's offer, not part of the argument, and this note does not assess it.

## 🧠 Mental models
### Three layers of an MCP server
**The model:** an MCP server can provide three layers to Claude. Tools say what Claude can do, resources say what information Claude can access, and skills say how Claude should complete a particular task.
**How to apply it:** when you design or review an MCP server, ask whether each of the three layers is present. A server that has only tools leaves the procedure to the model's improvisation.

### Pause before the dangerous step
**The model:** a server can stop a running operation and ask the user before it continues. The same mechanism serves two purposes, approval of risky actions and collection of missing information.
**How to apply it:** for any tool that deletes, spends money or changes shared state, decide where in the operation the confirmation should happen, and make it the server's responsibility rather than relying only on the client's permissions.

## 🔑 Key takeaways
- MCP servers can now ship skills, so the procedure for a tool is packaged with the tool instead of being improvised by the model.
- Skills and tools can be updated together by the server's maintainer, which keeps the playbook aligned with the tool's behaviour.
- A server can run a long agentic job in the background while the user keeps working in the same Claude session.
- Elicitation lets a server pause a task and request confirmation before a dangerous action, or input it needs to continue.
- Elicitation can also ask for missing information, such as confirming the cost of an expensive operation.
- Direct file uploads to MCP servers are announced but not yet rolled out, so the article's claim about context savings is not yet testable.

## 🏛️ For Kenji
Your interpretation, not the author's: for an architect, these changes move part of the agent's behaviour from the prompt and the client into the server contract. That affects who owns a procedure, where approval gates sit and how a tool's versions are managed. The question it raises is which operations in your own systems should require a server-side pause for approval, and which should stay with the client's permission model.

## 📚 Reading plan
### From the article
- [babich.gumroad.com](http://babich.gumroad.com) — the author's paid, weekly-updated guide to Claude Code for product designers; a practical follow-on, not needed to understand the article.
### To go further
- The official Model Context Protocol specification — to check which of the four features (skills, tasks, elicitation, file uploads) are in the spec and which are specific to a client.
- Human approval gates in agent workflows — to compare elicitation with other ways of keeping a person in the loop before an action.

## 🔗 Concepts
- [Model Context Protocol (MCP)](/concepts/ai-ml/model-context-protocol.md)
- [AI agent](/concepts/ai-ml/ai-agent.md)
- [Human-in-the-loop](/concepts/ai-ml/human-in-the-loop.md)
- [Context engineering](/concepts/ai-ml/context-engineering.md)
