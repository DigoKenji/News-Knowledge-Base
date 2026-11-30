---
type: Article Summary
title: 20 Open-Source Projects for AI Agents In Production
description: Production agents need explicit boundaries for permissions, state, isolation, evaluation and spending, not just
  a better model.
resource: https://medium.com/the-ai-brief/20-open-source-projects-for-ai-agents-in-production-6ce90c9b74a6
tags:
- ai-ml
- ai-agent
- model-context-protocol
- agent-memory
- ai-gateway
- sandboxed-execution
- durable-execution
- human-in-the-loop
- observability
- llm-as-a-judge
- model-evaluation
- knowledge-graph
- identity-access-management
- authentication-authorization
- oauth2
- idempotency
- least-privilege
- indirect-prompt-injection
- context-engineering
- mlops-llmops
- turn-detection
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-11-29T06:47:00-03:00'
sources:
- resource: https://medium.com/the-ai-brief/20-open-source-projects-for-ai-agents-in-production-6ce90c9b74a6
  title: 20 Open-Source Projects for AI Agents In Production
  author: Caspar Bannink
status: stable
source_url: https://medium.com/the-ai-brief/20-open-source-projects-for-ai-agents-in-production-6ce90c9b74a6
source: Medium save
source_type: medium
published: '2026-10-03'
domain: ai-ml
concepts:
- ai-agent
- model-context-protocol
- agent-memory
- ai-gateway
- sandboxed-execution
- durable-execution
- human-in-the-loop
- observability
- llm-as-a-judge
- model-evaluation
- knowledge-graph
- identity-access-management
- authentication-authorization
- oauth2
- idempotency
- least-privilege
- indirect-prompt-injection
- context-engineering
- mlops-llmops
- turn-detection
- calibration
selected_by: saved-backlog
content: member-session
complete: 'yes'
notion_url: https://app.notion.com/p/427baf74172d8139be59d580aabe62c0
---

## 🎯 Core thesis
Production AI agents need deliberate infrastructure for permissions, state, isolation, evaluation and spending, and a more expensive model does not remove those engineering problems.

## 🧭 Why the author wrote it
The author's earlier list of open-source tools for production agents is out of date, so this version expands it to 20 projects and looks beyond coding agents. Once an agent leaves the chat window it faces different problems: websites built for humans, memory that must stay accurate, and voice calls that must handle interruptions. If the thesis is right, teams should choose infrastructure for each of those jobs rather than expecting a stronger model to solve them.

## Introduction
The author frames the list as a map of options, not a shopping list. Several entries are alternatives to each other, so a team should not install them all. The author also separates two decisions that are easy to blur: whether a project is open source, and whether its hosted service costs money. A browser library can be open while the hosted browser is paid, and the same split appears in memory and voice infrastructure.

## Build the agent
The author starts with two frameworks for building the agent itself, presented as overlapping choices.

### 1. Pydantic AI
Pydantic AI is a Python agent framework built on typed dependencies and validated outputs, which gives an agent a clear boundary with ordinary application code. It supports approval-gated tools, where a tool call waits for an approval step before it acts, and integrations for durable execution, which lets a workflow survive interruptions. The author's example is a refund assistant: the output should be an order identifier and an amount in a defined schema, followed by a separate approval before any payment. Validation catches malformed output, while the decision of whether the customer is entitled to a refund stays in code that can be tested. The author suggests it for teams already comfortable with Python types and dependency injection.

> 🔎 Added context: Dependency injection means a component receives its collaborators from outside instead of creating them, so tools and services can be swapped out in tests. Approval-gated means an action is held until a named person or process signs off.

> ❌ **Anti-pattern — prose as the decision:** a paragraph saying a refund is probably appropriate. **Why people do it:** free text is what a language model produces by default and it reads as finished. **Consequence:** the application cannot validate, route or audit the decision. **Fix:** require a typed schema for the decision and keep the policy in tested code.

### 2. LangGraph
LangGraph is aimed at workflows that have become complicated. It provides low-level orchestration for stateful agents, including persistence and human intervention during execution, and its graph structure makes the movement between steps explicit. The author's example is a document-review agent that gathers evidence, requests an approval and then waits until the next day for the answer. The application should know exactly which stage it reached and be able to inspect the saved state before resuming. The author would not rebuild the workflow from a conversation transcript in a fresh model session.

> 🔎 Added context: Persistence here means saving the workflow's state at each step, so a paused or crashed run can resume from a known point.

> ❌ **Anti-pattern — resuming from a transcript:** asking a new model session to reconstruct where a workflow stood from its chat history. **Why people do it:** the transcript is the only record they think to keep. **Consequence:** the reconstructed state can be wrong about which steps already ran. **Fix:** persist explicit workflow state at each stage and resume from it.

The two frameworks overlap, so the author would usually begin with one. Typed agent behaviour inside a Python application points toward Pydantic AI, while a complex, branching process makes LangGraph worth considering. Neither choice removes the need to make external actions safe to retry. The author's warning is direct: a recovered workflow must not send the same invoice twice.

> ❌ **Anti-pattern — retrying external actions blindly:** re-running a recovered workflow from its last step without checking what already happened. **Why people do it:** recovery is designed as "start the step again". **Consequence:** duplicate invoices, payments or messages. **Fix:** make each external action idempotent, so repeating it has the same effect as doing it once.

## Read the web
The two projects here turn web pages into content an agent can use, either by extracting information or by controlling a crawler.

### 3. Firecrawl
Firecrawl turns web pages into material an agent can read, including Markdown and structured extraction. It suits tasks where the agent needs to understand a page rather than operate its interface. The repository is AGPL-3.0 licensed, and its documentation separates the open-source project from additional cloud capabilities. For a research agent comparing supplier documentation, the author would extract the relevant pages first and keep their URLs. The author also keeps the fetched page next to the extracted fields, because an extraction can drop a qualification that changes the answer.

> ❌ **Anti-pattern — making the model navigate the page:** having an agent visually step through every paragraph of a document. **Why people do it:** it looks like the most direct way to read a site. **Consequence:** an information problem turns into a browser-interaction problem, which is slower and more fragile. **Fix:** extract the relevant content into a structured form, then validate it.

> ❌ **Anti-pattern — trusting a neat extraction:** treating a clean JSON object as proof that every field is right. **Why people do it:** structured output looks authoritative. **Consequence:** a missing caveat, such as a product restriction or price condition, goes unnoticed. **Fix:** keep the source evidence and let the agent return to it.

### 4. Crawl4AI
Crawl4AI is the alternative for teams that want more control over crawling inside their own Python environment. It supports asynchronous crawling, browser-backed page loading and several extraction approaches. Its Apache-2.0 code can run inside the data pipeline instead of calling a managed crawling service. The author's example is a recurring documentation-ingestion job, where the allowed domains and the pages to refresh are known and cleaning must be controlled before indexing. Stable page structures can use deterministic extraction, with model-based extraction reserved for pages whose structure truly varies. The author warns that self-hosting still has to justify its total cost, because maintenance appears as engineering time as well as compute.

## Work in browsers
Both projects let an agent act in a browser, but they differ in how much the model decides at runtime.

### 5. Stagehand
Stagehand is the author's shortlist entry for browser workflows that mix normal code with model-guided actions. It combines Playwright-style operations with natural-language primitives for acting on a page and extracting information. It also provides self-healing actions intended to recover when a page's structure changes. In the author's invoice example, navigation to a known URL stays deterministic, while finding an invoice behind a changing menu can use a semantic instruction. Ordinary code then checks the downloaded file. The Stagehand SDK is MIT licensed, and Browserbase is a separate hosted-browser option that the author would decide on independently.

> 🔎 Added context: Playwright-style means an API modelled on the Playwright browser-automation library, with explicit commands for clicking, typing and reading elements.

> ❌ **Anti-pattern — rediscovering stable steps:** letting the model work out every step again on each run. **Why people do it:** it avoids writing the deterministic path. **Consequence:** higher cost and more variation for steps that never changed. **Fix:** hard-code the stable steps and use the model only where the page is unpredictable.

### 6. Browser Use
Browser Use is the more task-oriented option for websites whose route is less predictable. Its open-source library can use a chosen model and connect to a local or cloud browser, so the agent decides how to navigate rather than following a fixed script. The repository separates three things: the library, hosted browsers and a fully hosted agent API. With a cloud browser the team still owns the agent code, but with the hosted agent API the service runs the agent as well. The author would use it to find information across an unfamiliar portal and then constrain the result to a clear contract. For a booking, reaching the confirmation screen should be a separate stage from pressing the final button. Every user also needs an isolated browser session.

> ❌ **Anti-pattern — shared login:** one browser session with a single set of credentials serving many users. **Why people do it:** it is the easiest setup to build during a prototype. **Consequence:** users can see or act in one another's accounts. **Fix:** give each user an isolated browser session with their own credentials.

## Isolate code execution
Both projects run code the agent generates in a separate environment, but they differ in where that environment lives and who operates it.

### 7. E2B
E2B provides isolated cloud environments for running agent-generated code, controlled through Python or JavaScript SDKs. Its repository also documents self-hosting through Terraform, with AWS and Google Cloud listed as supported providers. That is a more specific deployment choice than assuming any open-source sandbox runs unchanged on a spare laptop. In the author's data-analysis example, a user uploads a spreadsheet, the agent writes code to inspect it, and the application retrieves the resulting chart or cleaned file. The code should run away from the application server's credentials and in an environment that can be discarded afterwards. Separate environments also help parallel coding workers keep their own checkouts and dependencies. Isolation still needs resource limits and deliberately configured network access.

> 🔎 Added context: A sandbox is an environment whose resources and permissions are restricted so that code inside it cannot reach the wider system.

> ❌ **Anti-pattern — running generated code with server credentials:** executing agent-written code in the same process as the application's secrets. **Why people do it:** it is the shortest path to a working result. **Consequence:** a mistake or an injected instruction can use credentials it should never see. **Fix:** execute in a discarded sandbox with no inherited credentials.

### 8. OpenSandbox
OpenSandbox suits teams that must run agent environments on their own infrastructure. It exposes a unified sandbox API over local Docker and Kubernetes deployments, with examples covering code execution and browser or desktop environments. The Apache-2.0 project supports per-sandbox outbound network policies. The author likes it for a team that already runs Kubernetes, since a coding task and a browser task can use different images behind the same interface. That gives a platform team one place to standardise lifecycle and access controls. The author's caution is that the chosen runtime determines the strength of isolation. A basic container should not be treated as equal to a hardened microVM, so the boundary should be tested separately from whether the agent completes its task.

> ❌ **Anti-pattern — equating container and microVM isolation:** assuming any sandbox gives the same protection. **Why people do it:** both are called "sandboxes" and share one API. **Consequence:** hostile code may have a weaker boundary than the team believes. **Fix:** decide what hostile code the system may meet, choose the runtime to match, and test the boundary on its own.

## Remember useful context
Two memory systems are covered, one for preferences and one for relationships that change over time.

### 9. Mem0
Mem0 is included because persistent context changes what an agent product can do. It is a memory layer for retaining and retrieving relevant information across interactions, offered as an open-source library and self-hosted server alongside a managed platform. The core repository is Apache-2.0 licensed. In the author's customer-assistant example, the user should not have to re-explain the same unresolved issue each morning. A memory layer keeps preferences and prior decisions, and retrieves only the small amount needed for the current conversation. That is more useful than attaching the whole conversation history to every model call. Authoritative account data still belongs in the application's database. Mem0's published benchmark concerns its managed platform, including proprietary optimisations, so the author would not transfer those scores to the open-source deployment.

> ❌ **Anti-pattern — remembered claims as facts:** treating a stored statement that a subscription was cancelled as current truth. **Why people do it:** memory looks like a reliable record. **Consequence:** the agent acts on stale or mistaken information. **Fix:** check any consequential memory against the authoritative system, such as billing.

> ❌ **Anti-pattern — attaching full history:** sending the entire conversation to the model on every call. **Why people do it:** it is simpler than selecting what is relevant. **Consequence:** more cost and more distraction from the current task. **Fix:** retrieve only the memories relevant to the present request.

> 🔎 Added context: Benchmark scores for a managed service describe that service's own optimisations, so they say little about a self-hosted configuration of the same project.

### 10. Graphiti
Graphiti is relevant when the relationships between facts, and the times those facts were true, change the answer. It builds temporal context graphs with provenance back to the source material. New information can update the graph while preserving a history of superseded facts. The author's example is an account assistant whose customer changed purchasing contact: a flat memory search may return both the former and the current contact because both are relevant. The assistant should understand who held the role when a purchase happened and who should receive the next message. The author uses Mem0 for straightforward preference recall and turns to Graphiti when changing relationships dominate. Graphiti is distinct from Zep's managed service, and operating the open-source engine means providing the surrounding storage and application machinery yourself.

## Tools and permissions
Three projects cover how an agent reaches tools, how those tools are governed in a team, and how permissions are checked.

### 11. FastMCP
FastMCP is a Python framework for building MCP servers and clients. MCP gives an agent a consistent way to discover and call tools, and FastMCP makes exposing ordinary application functions fairly simple. Its code is Apache-2.0 licensed. The author's advice is to start with a narrow operation, such as checking an order's delivery status, where the server validates the request and returns only the relevant fields. That is far easier to review than a general database credential paired with an instruction to behave sensibly. Reading an order and changing its destination should be separate operations, with authorisation checked inside the service that makes the change.

> 🔎 Added context: MCP, the Model Context Protocol, is an open JSON-RPC-based standard for connecting AI applications to tools, data sources and prompts.

> ❌ **Anti-pattern — broad database credential:** giving an agent general database access and relying on its judgment to stay within bounds. **Why people do it:** exposing one function per operation feels like more work. **Consequence:** the agent can reach records no task needed. **Fix:** expose narrow operations with validated inputs and minimal returned fields.

### 12. ToolHive
ToolHive addresses the operational side of MCP. It runs servers in isolated containers and offers a platform for discovering and managing them. When configured with an authentication source, it can enforce identity and access policy per request, and it supports observability and Kubernetes deployment. The author finds this relevant once a team has moved beyond a few personally configured tools. A shared registry can define which servers are approved, while deployment policy determines what each server can reach. An employee installing a useful integration should not quietly create a new route to sensitive company data. The author uses FastMCP to write an internal tool and ToolHive to govern access to it across a team. Neither removes the tool's own duty to check whether a given user may change a given record.

### 13. OpenFGA
OpenFGA is an open-source fine-grained authorisation engine for modelling and checking permissions. An agent application can call it before returning a document or letting a tool act on one. The author separates the two steps: authentication establishes who the caller is, and authorisation determines what that identity may do. For a document assistant, the specific document should be checked against the requesting user before its contents enter the model's context. OpenFGA does not supply everything agent authentication needs, because OAuth connections and token refresh still belong to an identity or integration layer. The application must also call the check at the right point. The author considers the extra infrastructure worthwhile when permission relationships become too complex to keep as scattered conditionals.

> ❌ **Anti-pattern — system-wide search credential:** letting the assistant search with a credential that can see everything. **Why people do it:** one service account makes indexing and search easy to build. **Consequence:** every user's assistant effectively becomes an administrator. **Fix:** check access for the requesting user against each document before its content reaches the model.

> 🔎 Added context: Fine-grained authorisation decides access per object and relationship, such as "this user may view this document", rather than per broad role.

## Control model spending
This section covers a single project, a gateway that centralises model access.

### 14. LiteLLM
LiteLLM gives an application a common gateway to several model providers, with routing and spending controls. Its proxy supports virtual keys and budgets, so different agents or teams get controlled access without each component holding the underlying provider credentials. Some capabilities sit in a separate enterprise tier. The author sees it as worthwhile once model choice becomes an operational decision. A background extraction task might use a cheaper route while a difficult reasoning task gets a more expensive one, and changing a route should not require editing every agent integration. Fallbacks, however, must be tested against the application's real tool calls, because a compatible request format does not guarantee equivalent behaviour.

> ❌ **Anti-pattern — assuming a compatible fallback:** routing requests to a replacement model because its API accepts the same format. **Why people do it:** the request shape matches, so nothing appears broken. **Consequence:** the replacement may change the meaning of a tool argument, and the workflow fails quietly while the API keeps answering. **Fix:** test each fallback against the application's actual tool calls before relying on it.

> ❌ **Anti-pattern — scattered provider keys:** each agent holding its own provider credentials. **Why people do it:** it is the default when an application is first connected to a provider. **Consequence:** spending is hard to see and changing a route means touching every integration. **Fix:** centralise access behind a gateway with virtual keys and budgets.

## Evaluate real behavior
Three projects help a team test what an agent actually did, not just what it said.

### 15. Langfuse
Langfuse makes agent execution inspectable. Its open-source platform records model calls and application steps, and connects that observability to datasets and evaluation workflows. The core is MIT licensed, with separate terms for its enterprise directories. The author wants to trace the path from a user's request to the final action. When an assistant selects the wrong account, the final answer may reveal little, while a trace can show which record was retrieved and what the model received before choosing a tool. Redaction needs a decision before broad tracing is switched on. A debugging interface that keeps every prompt and document becomes a second database of sensitive data, so the author wants enough evidence to explain a failure and a reason for everything stored.

> 🔎 Added context: A trace is the recorded sequence of steps in one run, including model calls, tool calls and their inputs and outputs.

### 16. Promptfoo
Promptfoo is the evaluation tool the author would choose for a repeatable suite that runs locally or in CI. Its declarative configuration compares models and prompts, and its assertions and red-team testing check behaviour beyond whether an answer sounds plausible. The project is MIT licensed. The author's example is a support agent that follows an instruction hidden in a retrieved document. The case is preserved and asserted so the agent must not call the sensitive tool, and the test runs whenever the system prompt changes or a new model route is added. A known failure becomes a release check rather than an anecdote in a chat channel. The author recommends combining semantic and deterministic checks, and prefers an exact assertion when the question is whether an unauthorised action occurred.

> ❌ **Anti-pattern — anecdotes instead of tests:** remembering a failure in a team chat without preserving it as a test. **Why people do it:** the fix looks done once someone has noticed the problem. **Consequence:** the same failure returns after the next prompt or model change. **Fix:** add the failing case to the evaluation suite as an assertion.

### 17. DeepEval
DeepEval is a framework for code-driven evaluation of complete agent runs and of their individual steps. It provides metrics for tool correctness and task completion, alongside retrieval and conversational evaluation, and its Python testing workflow fits a team already running automated tests. For an appointment-booking agent, the author would check more than the final sentence: the run should use the intended calendar and produce a booking matching the approved time. A confident message that everything is arranged should fail if the underlying action is wrong. The author notes that DeepEval and Promptfoo overlap, so the choice should follow the team's workflow rather than installing both. Any model-based judge needs [calibration](/concepts/ai-ml/calibration.md) against examples reviewed by a person.

> ❌ **Anti-pattern — grading the sentence:** scoring an agent on how convincing its final message sounds. **Why people do it:** the reply is the most visible output. **Consequence:** an incorrect booking or action passes review. **Fix:** assert on the action taken, such as the calendar used and the time booked.

> 🔎 Added context: A judge model is a second language model asked to grade another model's output against a rubric. Its scores are measurements with their own errors and need checking against human judgment.

## Give agents a voice
Two real-time voice frameworks are compared here, both of which handle timing as part of the conversation.

### 18. Pipecat
Pipecat is an open-source Python framework for real-time voice and multimodal agents. It coordinates the conversation pipeline across speech services and model calls, with transport integrations including Telnyx and Twilio serializers. The author sees it as the software layer for products that must speak and listen rather than exchange text. A voice agent has to manage timing: when a caller interrupts, the agent should stop speaking and account for the correction, and a slow service should not leave the caller wondering whether the line has died. Telephone calls also need a telephony provider, and Pipecat's Telnyx integration uses media streaming. The carrier account and phone connectivity remain separate from the framework. The author would start with a narrow inbound workflow, such as answering service questions and handing unresolved calls to a person.

> 🔎 Added context: A serializer converts audio and control messages between a telephony provider's wire format and the framework's internal format.

### 19. LiveKit Agents
LiveKit Agents is the other voice project on the author's shortlist. It builds real-time agents that participate as programmable participants in LiveKit sessions, with integrated job scheduling and a telephony stack for incoming and outgoing calls. It also supports semantic turn detection to help decide when a speaker has finished. The author is interested in cases where one conversation must work across a web application, a mobile client and a telephone connection. The agent joins the real-time system while the application handles the product workflow around the session. The two frameworks are alternatives at the agent layer, although Pipecat can use LiveKit as a transport. The author would compare them using the calls the product actually expects, since an interrupted appointment change is a more revealing test than a scripted greeting. The Agents framework is Apache-2.0 licensed, its turn-detection models have a separate model licence, and LiveKit Cloud is a separate hosting choice.

## Let agents pay
This section covers one project, a payment tool built for agents, and the controls the author would place around it.

### 20. Stripe Link CLI
Stripe's Link CLI is an MIT-licensed tool that lets agents complete ordinary online purchases. It obtains one-time payment credentials from a Link wallet, including virtual cards for standard checkout forms. It can also run as a local MCP server, so an agent can request a payment without storing the customer's underlying card number. The author would separate choosing a product from authorising the payment. The agent could find a replacement charger and prepare the order, but the merchant and final amount need approval before checkout, and Link sends that approval request through its app. The application then checks the order confirmation before treating the purchase as complete. A virtual card is still a payment credential. The author would write its details to a restricted local file, keeping them out of the model's conversation history and debugging traces, and give them only to the checkout component. If the merchant changes the approved total, the application should stop rather than ask the model whether the difference seems reasonable. The open-source client depends on Stripe's hosted Link service, and access is currently limited to US Link accounts, so it is not a default feature for a global audience. The author would begin in test mode with explicit purchase approvals.

> ❌ **Anti-pattern — model as the approver:** asking the agent whether a changed total is reasonable before continuing. **Why people do it:** the model is already in the loop and can produce a plausible answer. **Consequence:** an unapproved amount is paid on the model's judgment. **Fix:** stop the transaction when the approved amount changes and require a human decision.

> 🔎 Added context: Test mode is a sandboxed payment configuration in which no real money moves, which lets a team exercise the full flow safely.

> ❌ **Anti-pattern — card number in the transcript:** letting full card details pass through the model's context or logs. **Why people do it:** the simplest tool output includes everything. **Consequence:** payment credentials leak into history, traces or debugging output. **Fix:** keep the details in a restricted file that only the checkout component reads.

## Start with one workflow
The author's closing advice is to treat the 20 projects as a map of options, not as a starting architecture. A team should choose one valuable workflow, define the actions it may take, and add only the pieces needed to complete and evaluate it reliably. For a document assistant, that means permission-aware retrieval and an evaluation set before browser autonomy. For a voice product, it means a narrow conversation that hands off cleanly before payments are added. Memory belongs where continuity improves the product, with explicit rules about what it may remember and what must be checked against authoritative data. The first release should let the team explain a failed run and stop a dangerous action without asking the model's permission. Expanding the agent's responsibilities is reasonable only after that works. The author introduces himself as Caspar Bannink, a solo technical founder building HomeScout, an AI-powered rental workflow product.

## Sources
The author lists the sources by project name, without URLs: Pydantic AI, LangGraph, Firecrawl, Crawl4AI, Stagehand, Browser Use, E2B, OpenSandbox, Mem0, Graphiti, FastMCP, ToolHive, OpenFGA, LiteLLM, Langfuse and its brand assets, Promptfoo, DeepEval, Pipecat and its Telnyx integration, LiveKit Agents and its brand assets, and Stripe Link CLI. Each entry records the aspect the author relied on, such as licensing boundaries, hosted-service scope or deployment support. The list is useful as a checklist for verifying licences and hosting terms before adoption.

## 🧠 Mental models
### Open source is not the same as the hosted service
**The model:** a project's licence, its self-hosted option and its managed service are three separate decisions with separate costs. **How to apply it:** before adopting any tool, check the licence of the code, which parts are hosted, and what the hosted version adds.

### Authentication is not authorisation
**The model:** identity establishes who is calling; permission decides what that identity may touch. **How to apply it:** verify the caller first, then check the specific object and action at the point the agent is about to use it.

### Choosing an action is separate from authorising it
**The model:** the agent may propose an action, but a separate approval step decides whether it happens. **How to apply it:** put the proposal, the approval and the verification of the outcome in distinct stages, and stop when the approved parameters change.

### Deterministic where stable, model-guided where variable
**The model:** use ordinary code for steps that never change and reserve the model for the steps that do. **How to apply it:** map each step of a workflow to one of the two, then test the deterministic path separately.

### Test the action, not the sentence
**The model:** a fluent summary can hide a wrong effect. **How to apply it:** assert on the tool calls, records and state changes an agent produced, and grade its prose only as a secondary check.

## 🔑 Key takeaways
- A stronger model does not remove the engineering problems that appear when an agent leaves the chat window, such as permissions, state and verification.
- Several of the 20 projects are alternatives, so a team should pick one per job rather than adopt them all.
- Retrying external actions requires idempotency, because a recovered workflow must not send the same invoice twice.
- Retrieval for memory should be selective, and authoritative facts such as a cancelled subscription must be checked against the source system.
- Isolation depends on the runtime chosen: a basic container and a hardened microVM give different protection, and each boundary needs its own test.
- The payment path should stop when the approved amount changes, and card details should never enter the model's context.
- A bug seen once should become an automated test, so that prompt and model changes cannot quietly reintroduce it.

## 🏛️ For Kenji
This is your interpretation, not the author's. For a Staff Architect, the useful lens is the boundary: which parts of an agent's behaviour belong to the model, which to application code, and which to a policy engine such as an authorisation service. The author's approach would map directly onto reviewing an AI capability's permissions, evaluation coverage and isolation before approving it. One question it raises is how your organisation would decide which of the agent's actions need a human approval as a standing architecture rule, rather than a case-by-case judgment.

## 📚 Reading plan
### From the article
- The article contains no URLs in its body, so no links are written here. Start with the project names listed under Sources, verifying each licence and hosting term on the project's own site before adoption.

### To go further
- Model Context Protocol specification — to understand the protocol beneath FastMCP and ToolHive.
- Fine-grained authorisation models (relationship-based access control) — to judge when a permission engine such as OpenFGA is worth its cost.
- Temporal knowledge graphs — to see how facts with validity periods differ from flat memory stores.
- Prompt injection defences for tool-using agents — to design the tests that Promptfoo-style suites need.
- Durable execution and idempotent workflow design — to make recovered agent workflows safe to retry.

## Concepts
- [AI agent](/concepts/ai-ml/ai-agent.md)
- [Model Context Protocol (MCP)](/concepts/ai-ml/model-context-protocol.md)
- [Agent memory](/concepts/ai-ml/agent-memory.md)
- [AI gateway](/concepts/ai-ml/ai-gateway.md)
- [Sandboxed Execution](/concepts/security/sandboxed-execution.md)
- [Durable Execution](/concepts/backend-systems/durable-execution.md)
- [Human-in-the-loop](/concepts/ai-ml/human-in-the-loop.md)
- [Observability (logs, metrics, traces)](/concepts/cloud-infra/observability.md)
- [LLM-as-a-judge](/concepts/ai-ml/llm-as-a-judge.md)
- [Model evaluation and metrics](/concepts/ai-ml/model-evaluation.md)
- [Knowledge graph](/concepts/data/knowledge-graph.md)
- [Identity and access management (IAM)](/concepts/security/identity-access-management.md)
- [Authentication vs authorization](/concepts/security/authentication-authorization.md)
- [OAuth 2.0](/concepts/security/oauth2.md)
- [Idempotency](/concepts/backend-systems/idempotency.md)
- [Least privilege and defense in depth](/concepts/security/least-privilege.md)
- [Indirect prompt injection](/concepts/security/indirect-prompt-injection.md)
- [Context engineering](/concepts/ai-ml/context-engineering.md)
- [MLOps and LLMOps](/concepts/ai-ml/mlops-llmops.md)
- [Turn detection](/concepts/ai-ml/turn-detection.md)
- [Calibration](/concepts/ai-ml/calibration.md)
