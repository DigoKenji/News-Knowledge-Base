---
type: Article Summary
title: What we learned from scaling Git to 40 million repos in 3 months
description: Giving every Git repository its own Durable Object lets Cloudflare scale Artifacts to 40 million repos, not one
  monorepo.
resource: https://blog.cloudflare.com/scaling-artifacts-to-40-million-repos
tags:
- backend-systems
- ai-agent
- sandboxed-execution
- least-privilege
- authentication-authorization
- scalability
- replication-partitioning
- caching
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-16T06:47:00-03:00'
sources:
- resource: https://blog.cloudflare.com/scaling-artifacts-to-40-million-repos
  title: What we learned from scaling Git to 40 million repos in 3 months
  author: Dhruvil Moradiya
status: stable
source_url: https://blog.cloudflare.com/scaling-artifacts-to-40-million-repos
source: Cloudflare
source_type: blog
published: '2026-12-10'
domain: backend-systems
concepts:
- ai-agent
- sandboxed-execution
- least-privilege
- authentication-authorization
- scalability
- replication-partitioning
- caching
- latency-throughput
- gc-pressure
- event-driven-architecture
- version-control-code-review
selected_by: theme
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/438baf74172d8191af0fcf94502f8984
---

## 🎯 Core thesis
Giving every Git repository its own isolated, single-threaded Durable Object lets hosting scale to tens of millions of small, short-lived repositories, which is the workload agentic platforms create, instead of one giant monorepo.

## 🧭 Why the author wrote it
The industry story is that agentic development will push everyone into one huge monorepo that thousands of agents, developers and CI runners hit at once. Cloudflare sees customers doing the opposite: they spin up a repo for every project, agent session and task. If that pattern is right, the priorities change to near-instant repo creation, strict isolation, zero overhead when idle and fast programmatic access without a sandbox, and the article explains how Artifacts was built and rebuilt for those goals.

## Introduction
The opening section has no heading in the original. It sets up the argument: Git is scaling faster than ever, and the author says every major provider is answering with the same approach, rearchitecting Git around one massive monorepo that thousands of agents, developers and CI runners can push to and pull from at once. Cloudflare sees its customers take a different route with Artifacts, its Git hosting product.

The scale figures are given up front. Over the last 90 days Cloudflare Artifacts grew roughly 5x to more than 40 million repositories, with over 500,000 repositories created a day and about 1.5 billion operations per month. Artifacts is now Generally Available to all Cloudflare customers, including those on the free tier. The article promises to explain how the system reached this scale, what was learned, and how the infrastructure was rearchitected for the next wave of growth.

> 🔎 Added context: The title "Introduction" is added here because the original opening has no heading.

### Monorepo scaling
The approach the author contrasts Artifacts with is one very large repository that many clients use simultaneously. Every major provider is following this path, according to the author. Scaling it means making one shared repository survive heavy concurrent push and pull traffic.

> 🔎 Added context: A monorepo is a single version-control repository that holds many projects or services.

### Repository-per-task model
Instead of one shared codebase, platforms and agents create repositories on demand: one per project, per agent session and per task. The author argues this changes what you optimize for. With tens of millions of repos you need near-instant creation, strict isolation between repos, zero overhead while a repo is idle, and fast programmatic access without starting a sandbox. The scale numbers in the opening all come from this model.

## What 40M+ repos actually look like
The article describes four workload patterns. Repository creation peaks at up to 750,000 new repos in a single day, mostly from platforms where users start projects on demand. These repos are much smaller and shorter-lived than traditional codebases, with a median size of about 120 KB.

Many new projects do not start empty. Platforms on Artifacts fork repositories more than 60,000 times a day, often reusing the same starter template as users start projects or agents spin off isolated tasks. Two access paths also carry most of the traffic, described in the sections below.

### Forking starter templates
Forking copies a source repository so a new project starts from its contents. In this workload the same starter template is forked again and again, once per new user or per agent task, which is why the author counts forks per day (over 60,000). Shallow forks, covered at the end of the note, exist for cases where copying the full history is not wanted.

### Git inside the sandbox
Inside a sandbox, coding agents still use standard `git clone` and `git push`. The author's reason is that every model and developer tool already knows Git, so the protocol stays the common interface. Artifacts therefore has to serve the normal Git protocol as well as its own API.

### Direct API and Workers binding reads
Outside the sandbox, the application itself rarely needs a container just to inspect a file, render a directory tree or check a commit. The direct calls readFile, readTree and readCommit, available through the API and Workers bindings, have grown over 200x since early September to more than 30 million operations a day at around 42 ms p50. You can read p50 as the median: half of requests finish faster than this. These reads are now used by more accounts than `git pull`.

> ❌ **Anti-pattern — Booting a sandbox to read one file:** starting a container or sandbox just to inspect a file, render a directory tree or check a commit. **Why people do it:** the sandbox is the one place where every Git tool already works, so it becomes the default path. **Consequence:** the article's point is that the application rarely needs that environment, so the reads pay for capacity they do not use. **Fix:** serve these reads through direct calls, such as readFile, readTree and readCommit, that query the stored tables.

### Repo-scoped tokens
Most developers keep one SSH key or personal access token on their laptop that unlocks every repository they can reach, and it sits there for months. With autonomous agents this is risky. If a sandbox is compromised or an agent goes off the rails, it must not wander into another user's project or keep access after its session ends. So every sandbox needs its own short-lived token locked to one repository and nothing else.

Artifacts built repo-scoped tokens in from the start. The company now mints hundreds of millions of them every month, which makes authentication the second busiest operation behind reads.

> ❌ **Anti-pattern — One long-lived credential for every repo:** a single SSH key or personal access token that unlocks every repository and stays valid for months. **Why people do it:** it is set up once on the laptop and keeps working everywhere, so nothing prompts a change. **Consequence:** a compromised sandbox or runaway agent can reach other users' projects and keeps access after its session ends. **Fix:** mint a short-lived token scoped to a single repository for each sandbox.

## Every Artifacts repo is a Durable Object
The team designed Artifacts for Cloudflare scale from day one. Giving each repository a dedicated container, or keeping warm replicas on shared fileservers for every repo, is too slow and too expensive when you are heading toward tens of millions, and eventually billions, of repos. So every repository is backed by its own Durable Object.

> ❌ **Anti-pattern — A container or warm replica per repository:** dedicating a container, or keeping warm replicas on shared fileservers, for every single repository. **Why people do it:** warm capacity keeps every repo responsive from its first request. **Consequence:** the article says this is too slow and too expensive at tens of millions of repos. **Fix:** back each repository with its own Durable Object.

### Durable Objects
Durable Objects are lightweight, single-threaded servers that each have a private embedded SQLite database. Any of them can be addressed by name from anywhere on Cloudflare's global network. When inactive they cost nothing except storage, they run close to users instead of in one data center, and they scale without limit. The author says this combination makes them a natural fit for managing millions, up to billions, of Git repositories.

> 🔎 Added context: "Single-threaded" means each object handles one request at a time, so it does not need locks around its own state.

### Per-repo isolation and ordering
Because every repository has its own compute and SQLite database, a heavy push to one repo never slows down or competes with another. Because each object handles writes one at a time, every push finishes in order before the next one starts. When two agents try to update the same branch at once, one succeeds and the other is cleanly rejected. Reads and writes never fall out of sync, and no separate lock service is needed.

> 🔎 Added context: This is effectively partitioning by repository, with each repo as a shard. The article does not use that term.

### Data residency by namespace
If you pin a namespace to the EU or the U.S., every repository created in it becomes a Durable Object that lives and processes data in that jurisdiction. Residency therefore follows the namespace without a separate system. The article presents this as built in, not as an extra feature.

### Putting Git in Durable Objects
Every Durable Object has SQLite attached directly to its compute. Artifacts uses it as the storage layer for Git, which gives fast local reads, backed by an in-memory cache, and durable writes as soon as they finish. Reading a file means walking a chain of lookups: from a commit to a directory tree to the file. With SQLite in the same process, each lookup is an instant local read instead of a network round trip.

Inside SQLite the team stores the raw compressed Git objects next to structured SQL tables for commits, directory trees and commit history. Standard Git clients clone and push against the raw objects like any normal remote. Direct calls such as readFile and readTree query the SQL tables and return in around 42 ms at p50, without unpacking raw Git blobs on every request.

> 🔎 Added context: A blob is Git's stored content for one version of a file, and a tree is the directory listing that points to blobs and subtrees.

### Packfiles and streamed pushes
When you run `git push`, Git bundles all your new commits and files into one compressed stream called a packfile. Artifacts does not hold that stream in memory. As pieces arrive, it parses and verifies each object on the fly and saves it to SQLite in small batches. The incoming rows are marked hidden while the push is still in progress, so no reader sees incomplete data. Once everything has arrived and checks show nothing is corrupted or missing, the rows are marked visible in batches, without copying the file data again.

> 🔎 Added context: A packfile is Git's single compressed transfer format for a set of objects, used for both push and fetch.

## Rewriting our Git engine from Zig to TypeScript
When Artifacts launched in April, the Git engine, called gitty, was written in Zig and compiled to a WebAssembly binary of about 100 KB. The reason was the Durable Object memory limit of 128 MB. The team wanted a low-level language with manual memory management to parse packfiles and resolve deltas within that budget. The engine ran well and carried Artifacts through its first tens of millions of repositories.

As Artifacts grew, the team learned two things. First, what mattered most for staying inside 128 MB was not the language but designing the whole push and fetch path around true end-to-end streaming. Once a push flows straight into SQLite, the memory a repo needs depends on the size of a single object, not the size of the push or the repository. Second, the faster the team moved, the more it wanted all of Artifacts in one language, so the same people and tools could work on the API, the Git protocol and storage. The question they had set aside at launch was then whether gitty could be rewritten in TypeScript, designed around streaming from day one, and still fit in 128 MB. It could.

### Zig and WebAssembly (gitty)
The original engine was gitty, written in Zig and compiled to a WebAssembly binary of about 100 KB. Zig was chosen for manual memory control, which the team judged necessary to fit parsing and delta resolution inside the Durable Object memory limit of 128 MB.

> 🔎 Added context: Git stores many object versions as deltas against a base object, so reading one object can mean rebuilding it from a chain of deltas. WebAssembly is a compact binary format that can run inside the Workers runtime.

### Streaming-first design
The key lesson was that memory use should be bounded by the size of one object, not by the whole push. A push that flows straight into storage needs only a small working set at any moment, whatever its total size. This is what made the rewrite possible inside the same memory budget.

### gitty-js
gitty-js is the new engine. It is written in TypeScript and built on the same Workers primitives as the rest of Artifacts. Pushes arrive over standard Web Streams and are decompressed one chunk at a time to find object boundaries, verify hashes and index commits and trees. Base objects are saved using the exact compressed bytes the client sent, which avoids the cost of recompressing them. Clones stream the other way. The list of objects to send is written to SQLite instead of held in memory, stored objects are sent byte for byte, and data is produced only as fast as the client can read it.

> 🔎 Added context: Web Streams are the standard API for passing data in chunks between a producer and a consumer. gitty-js uses them so a large push never needs to sit in memory all at once.

### Garbage collection and async context
The engine lets V8's garbage collector reclaim temporary buffers automatically as each chunk finishes. `AsyncLocalStorage` tracks each push's temporary staging ID, the one that keeps its incoming rows hidden until the push completes, across asynchronous steps without passing it by hand. Yielding back to the event loop between chunks lets read requests interleave cleanly while a large push is running.

> 🔎 Added context: AsyncLocalStorage is an API that carries a value through asynchronous calls, and V8 is the JavaScript engine that runs the code and manages its memory.

### Shared schema and side-by-side rollout
gitty-js shares the same core object and ref tables as the Zig engine, with only additive schema changes. The team shipped both engines side by side behind a feature flag checked on every Git operation, and rolled gitty-js out across tens of millions of repositories without a data migration. Today all of Artifacts runs in one language.

> 🔎 Added context: A feature flag is a runtime switch that turns a code path on or off without a redeploy, which is what allowed the two engines to run side by side.

## What's new with Artifacts
### Local development
You can now develop and test Artifacts locally. You can create repos, import Git repositories over HTTPS, issue repo tokens, and clone or push with Git on your own machine before deploying to Cloudflare's global network. Local repos are separate from deployed repos, so you can test changes without touching production data.

### Artifacts events
Local repos emit the same Artifacts events as production across the full lifecycle. These cover a repo being created, imported, forked or deleted; code being pushed, cloned or fetched; and a repo token being created or revoked. This lets you test event-driven Workflows locally, such as running a build or review agent on every `git push`, using the same trigger configuration you deploy to production.

### Shallow fork
A standard fork copies the whole Git history, branches and tags. The author notes that sometimes you do not want that. A platform may want each new user to start from a starter template without its full commit history. An agent session that is forked to try another direction may only need its starting point. The new shallow fork API copies just one commit's tree from a source repository into an empty target repository as a single commit, with no history or branches. By default it keeps the original author, committer and commit message. You can pass your own message instead.

```bash
curl -X POST "https://api.cloudflare.com/client/v4/accounts/$ACCOUNT_ID/artifacts/namespaces/$NAMESPACE/repos/my-project/shallow-fork" \
  -H "Authorization: Bearer $API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "source": { "namespace": "'$NAMESPACE'", "name": "starter-template" },
    "commit": "9f2c1e7a4b8d3f6e0a1c5b9d2e7f4a8c3b6d1e0f",
    "message": "Initial commit from starter-template"
  }'
```

**What this does:**
- The URL names the target repository, `my-project`, inside the namespace in `$NAMESPACE`. The article describes the target as an empty repository.
- The `Authorization` header carries a bearer API token, and the JSON body is sent as `application/json`.
- The `source` object names the starter-template repository in the same namespace, and `commit` is the full 40-character hash of the single commit whose tree will be copied.
- The `message` field sets the new commit's message. The article says the original author, committer and message are kept by default, so this field is the override.

### Artifacts, now on the Workers free tier
Artifacts is now Generally Available on the free tier, so you can try it today. The article gives this comparison of what is included. The pricing page has the full details.

| | Workers Free | Workers Paid |
|---|---|---|
| Operations | 1,000 per day | First 10,000 per month + $0.15 per additional 1,000 operations |
| Storage | 100 MB total (up to 32 MB per repo) | First 1 GB per month + $0.50 per additional GB-mo |
| Repositories (coming soon) | Up to 1,000 repositories | First 100,000 per month + $0.01 per additional repository |

The closing lines invite readers to build with Artifacts and mention that the team is hiring. They make no technical claims.

## 🧠 Mental models
### One owner per repository
**The model:** Each piece of state has one single-threaded owner that handles its writes in order. Concurrent writers to the same thing are serialized by that owner, not by a shared lock service.
**How to apply it:** When several writers can contend for the same resource, put that resource behind a single owner. The losing writer gets a clean rejection instead of corrupted state.

### Bound memory by the largest unit, not the total
**The model:** When input is streamed, the memory needed depends on the size of one object, not on the whole push or repository.
**How to apply it:** Process inputs as a sequence of chunks and check the memory budget against the largest single item you handle, not the total input size.

### Stage hidden, then publish
**The model:** Write incoming data in a hidden state, verify it, then make it visible in batches. The data is never copied again for publication.
**How to apply it:** For any ingest that must not expose partial results, write to a staging state that readers cannot see, and flip visibility only after verification passes.

### A credential's reach is its blast radius
**The model:** If a credential leaks or is misused, the damage is bounded by what it can reach and how long it lives.
**How to apply it:** Give each agent session a token that covers one resource and expires when the session ends, instead of one long-lived key for everything.

## 🔑 Key takeaways
- Hosting for agents means millions of small, short-lived repos rather than one monorepo. Artifacts reached more than 40 million repos and creates over 500,000 a day.
- Giving each repo its own Durable Object provides isolated compute and SQLite and one write at a time. A same-branch race is resolved by rejecting one writer, with no lock service.
- Pushes are streamed into storage as hidden rows and made visible only after verification. Memory then depends on the size of one object, not the size of the push.
- The engine was rewritten from Zig to TypeScript (gitty-js) and still fits the 128 MB limit, because the design is built around streaming. The rollout needed no data migration.
- Every sandbox gets a short-lived token scoped to one repository. Authentication is the second busiest operation after reads, at hundreds of millions of tokens a month.
- Application reads such as readFile, readTree and readCommit are served from SQL tables at around 42 ms p50, so most apps do not need a container just to read a file.

## 🏛️ For Kenji
This is your interpretation, not the author's. The per-repo isolation pattern maps onto bounded contexts and onto per-agent identity, where the reach of a compromised agent is set by design rather than by policy. Many AI governance questions reduce to how far one agent's credentials and data can reach. The question it raises for your own platforms: what is the smallest unit that can be isolated and revoked on its own, and does your governance model track that unit?

## 📚 Reading plan
### From the article
The extracted article text contains no URLs for its links. They appear only as underlined link text for the local development guide, the Artifacts events, the shallow fork API, the free-tier trial, the pricing page and the hiring page. No links are written here, so none are invented.

### To go further
- Cloudflare Durable Objects: the single-threaded, SQLite-backed object model the storage design depends on.
- Git packfile format: how Git bundles objects into one compressed stream for push and fetch.
- WHATWG Web Streams: the chunked stream API that gitty-js uses for pushes and clones.
- Node.js AsyncLocalStorage: carrying per-request context across asynchronous steps without passing it by hand.

## 🔗 Concepts
- [AI agent](/concepts/ai-ml/ai-agent.md)
- [Sandboxed Execution](/concepts/security/sandboxed-execution.md)
- [Least privilege and defense in depth](/concepts/security/least-privilege.md)
- [Authentication vs authorization](/concepts/security/authentication-authorization.md)
- [Scalability (vertical and horizontal)](/concepts/backend-systems/scalability.md)
- [Replication and partitioning (sharding)](/concepts/backend-systems/replication-partitioning.md)
- [Caching](/concepts/backend-systems/caching.md)
- [Latency, throughput and tail latency](/concepts/backend-systems/latency-throughput.md)
- [GC pressure](/concepts/backend-systems/gc-pressure.md)
- [Event-driven architecture](/concepts/architecture/event-driven-architecture.md)
- [Version control and code review](/concepts/software-engineering/version-control-code-review.md)
