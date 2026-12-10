---
type: Article Summary
title: Who knew Git would one day be replaced
description: Git's distributed design assumed human pace; AI agents at scale need heavy state moved to servers, with clients
  fetching on demand.
resource: https://medium.com/@hackernews/who-knew-git-would-one-day-be-replaced-6989857cf34d
tags:
- software-engineering
- distributed-system
- version-control-code-review
- ai-agent
- ci-cd
- caching
- database-dbms
- data-model
- multi-agent-orchestration
- structured-decision-model
- model-evaluation
- latency-throughput
- economies-of-speed
- context-engineering
- content-addressed-storage
- optimistic-concurrency
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-10T06:47:00-03:00'
sources:
- resource: https://medium.com/@hackernews/who-knew-git-would-one-day-be-replaced-6989857cf34d
  title: Who knew Git would one day be replaced
  author: Cissy
status: stable
source_url: https://medium.com/@hackernews/who-knew-git-would-one-day-be-replaced-6989857cf34d
source: Medium save
source_type: medium
published: '2026-11-08'
domain: software-engineering
concepts:
- distributed-system
- version-control-code-review
- ai-agent
- ci-cd
- caching
- database-dbms
- data-model
- multi-agent-orchestration
- structured-decision-model
- model-evaluation
- latency-throughput
- economies-of-speed
- context-engineering
- content-addressed-storage
- optimistic-concurrency
selected_by: saved-backlog
content: member-session
complete: 'yes'
notion_url: https://app.notion.com/p/432baf74172d81a5a9bbd1b7c9b1a2ab
---

# Who knew Git would one day be replaced

## 🎯 Core thesis
Git's distributed design assumed human developers working at human pace, and once AI agents write and test code around the clock, the heavy state (history, file contents, merge logic) has to move to central servers while each worker fetches only the files it needs.

## 🧭 Why the author wrote it
The article starts from Anthropic's reported decision to replace Git in its core code repository, and asks why a tool that has served programmers for over twenty years is struggling now. If the thesis is right, every tool built around human-paced work (source control, CI, secret scanning, debugging of simulation data) has to be redesigned for a workload of many always-on AI workers. The author adds that for most teams Git is still a perfectly suitable choice.

## Part 1: Git was built for humans who go offline
### Distributed version control
Git is a distributed version control system: each clone holds a full copy of the repository, including its complete history. The article says Linus Torvalds created Git in 2005, and that it was designed with Linux kernel developers in mind. A developer can copy the repository to a laptop and keep editing, committing and reviewing with no network at all, then push the changes to everyone else once back online. For humans this model is convenient, which is why it has lasted.

### Ephemeral AI agents
Many of Anthropic's tasks are now handed to AI agents that stay connected around the clock in server rooms. These agents often run in temporary workspaces, finish a job in a few minutes, and then the workspace is torn down. The next job has to set up the code again from scratch. The article's analogy: wanting to look at one problem in a textbook but having to haul the entire set of textbooks first. One person doing this occasionally is fine. Tens of millions of such round trips are not.

> ❌ **Anti-pattern — full copy per job:** every short-lived workspace starts by copying the whole repository and its history. **Why people do it:** it is the default Git workflow, and it is correct for a human with one laptop. **Consequence:** the same bytes are transferred again and again, and setup time dominates a job that itself takes minutes. **Fix:** keep history on a server and fetch only the files a job needs, backed by caches near the workers.

## Part 2: The scale numbers
The article cites figures released by Anthropic. In May 2026 an average of about 2,500 code changes were merged per day. By September that number had already exceeded 30,000. Each change is checked by the automated testing system, which pulls the code out of the repository, and this happened about 25 million times a day. The article calls this continuous integration (CI), which it describes as "automated homework grading".

The main branch history of the repository is close to 100 GB, and even a compressed working copy exceeds 25 GB. If a full copy were fetched every single time, the theoretical traffic would exceed 600 PB per day, which is over six hundred million GB. The article is explicit that this is a hypothetical "full download every time" figure. Anthropic had already reduced the load by downloading less, fetching partial files, taking snapshots and adding mirror servers. The repeated syncing and maintenance kept getting harder anyway.

> 🔎 Added context: 25 GB multiplied by 25 million fetches is about 625 PB, which is consistent with the article's "over 600 PB" estimate. The point is that traffic scales with the number of changes multiplied by the size of the repository, so the two growth curves compound.

### Continuous integration (CI)
CI runs an automated build and test pass on every change that is merged, so the number of changes sets the number of checkouts. In the article's example, faster code writing turns CI from a background process into a traffic and capacity problem. The checkout step is the one that multiplies.

### Layered caches and mirrors
Caches and mirrors were added layer by layer, and the original distribution scheme still needed repeated syncing. Each extra layer adds maintenance work but does not remove the basic issue, which is that every worker holds and refreshes its own copy of the whole repository.

## Part 3: Scion, moving the heavy lifting to the server
Anthropic assembled a team of 7 people who, with Claude's help, spent 5 months building a new tool called Scion, and completed the migration of the core code repository. The core idea is simple: because AI is always online, it should not have to carry the entire repository. History records and merging move to a central server. On the AI side only the needed files plus a small cache are kept. To learn the difference between two versions, a worker asks the server rather than downloading the whole repository first.

### Server-side history and on-demand files
In this design the client is thin. The server owns the history and the merge work, and the client fetches individual files when a job needs them. A diff between two versions is a question to the server, not a reason to clone everything. This is the reverse of Git's model, where every clone carries the full history.

### Change records and separate content storage
Scion's record of changes says which files changed relative to the previous version. The file contents themselves are stored separately and located through an identifier. The change log therefore stays small, and the bulky content lives in a store that can be read on demand.

### Optimistic concurrency on the shared main version
Many AI workers can submit changes at the same time. When it is time to update the shared main version, the system checks whether the version being updated is still the one the submitter last saw. If someone else has already changed it, the system does not simply overwrite their work. Because the check happens at commit time, not all writers have to queue in one long line from start to finish.

> ❌ **Anti-pattern — blind overwrite of shared state:** a writer updates the shared main version without checking the base it started from. **Why people do it:** it is the simplest code path, and conflicts look rare when there are few writers. **Consequence:** with many concurrent writers, one update silently erases another. **Fix:** record the base version with each change, and reject or rebase the update when the base is no longer current.

### Query data for history and blame
Questions such as "who changed this line" or "what did this file look like before" are answered by separate query data. Some of it is computed ahead of time and some on demand. The system avoids scanning the whole ledger from scratch for every question.

### Three-tier cache and immutable content
The cache is checked in three steps: first the same machine, then the same region, and only if the content is truly absent does the request go to the backend. Stored content is never modified again, so later tasks can reuse it safely. The official statement reported a cache hit rate above 99%, meaning most reads are served from nearby, ready-made data.

The results, according to the article: compared with the original Git mirroring scheme, the CPU and memory requirements of the related infrastructure dropped to roughly 1/200. Fetching code went from minutes to seconds. The change freed about a quarter of CI's CPU capacity.

The article adds a caveat. The central service must stay stable and online at all times. Scion was custom-built for the combination of AI writing code at high frequency and a massive repository, and for most teams Git is still the right choice.

> 🔎 Added context: content-addressed storage means data is stored and looked up by an identifier derived from its contents, which is why content that never changes can be cached without invalidation.

## Part 4: BTTF, making chip waveforms queryable
Before a chip goes into production, engineers simulate it and record which signals are 0 or 1 at each moment. Plotted, this becomes a set of waveforms. The article calls it the chip's "running ledger", and for complex designs it can reach tens of GB, or even a TB. A human can scan a chart and flip back and forth. An AI cannot read the whole ledger like an article, because the amount it can hold at once is limited and fills up fast.

Researchers at institutions including Columbia University and Google DeepMind proposed BTTF. The approach is to organize the ledger into a SQLite database first, then have the AI query it with specific questions in SQL. The article's example question is "between seconds 100 and 105, which signal had a problem?" The AI turns the question into a query, the database returns only the handful of relevant records, and the AI decides what to check next. The analogy is looking up one student's grade instead of reading every exam paper in the school.

> ❌ **Anti-pattern — load the whole ledger into the model's context:** paste the raw waveform log into the prompt and ask the model to find the anomaly. **Why people do it:** it needs no extra infrastructure and looks like the simplest route. **Consequence:** the context fills quickly and the model cannot reliably reason over the whole trace. **Fix:** index the data in a database and let the model ask narrow questions that return only the relevant rows.

### Database as an index over a ledger
A database is an electronic ledger built for fast lookups, and SQL is the language used to ask it questions. The approach works because the AI does not have to hold the data. It holds the question and the few answers that come back.

> 🔎 Added context: SQLite is a small embedded database that keeps a whole database in a single file, which makes it easy to ship alongside a waveform dataset.

### A change-based data model
One table records what each signal is called and where it belongs. Another records when it changed to what value. The two tables are linked by an ID. If a record says the signal became 1 at 10 seconds and 0 at 20 seconds, then at 15 seconds it is still 1. No new record between two entries means no change. It must not be read as missing data. The article also warns that queries must match signal IDs, time units and the chip design version correctly, so that they do not pull from the wrong ledger.

### Distinguishing "no change" from "unknown"
This is the subtle part for a model or an engineer. Absence of a record is a statement ("the value held"), and absence of data is a different statement ("we do not know"). Mixing them produces confidently wrong answers, which is why the article stresses this distinction.

### Specialised agent roles
BTTF divides the work among several AIs. One breaks down the question. One queries the ledger. One cross-checks against the chip design. One double-checks for errors such as querying the wrong time or missing results. When a signal's state is unclear, the system traces backward in time to find where the problem started.

### Measured results
The article reports these experimental numbers. The database shrank from 1420 MB to 395 MB. Query time dropped from about 410.5 milliseconds to 94.8 milliseconds. The evaluation used 4.2 GB of waveform data, 18,450 signals and 150 expert-annotated questions, and reached a query execution accuracy of 95.33%.

> 🔎 Added context: "query execution accuracy" usually means the share of generated queries that return the correct result. The article does not define it further, so treat the exact metric as the authors' definition.

## Part 5: GitHub, a narrow model for secret detection
Programs often use secret keys, which act as a pass to a service. If one leaks, someone else may be able to impersonate its owner. GitHub has to help developers find these keys that were accidentally committed to code. The difficulty is that a random-looking string could be a real secret, a test sample, or just a checksum.

The earlier pipeline first scanned for suspicious strings by format, then asked a general-purpose large language model to judge from context. It worked, but across a day the wait times and costs added up to something significant. GitHub kept the format-based screening and handed the judgment step to a specially trained model called ModernBERT. The model looks at the string, the variable names, the file location and the surrounding code, and decides whether it looks like a real secret key. It does not need to write an explanation word by word, as a chat model would.

> 🔎 Added context: ModernBERT is an encoder-style language model that produces a classification or a score rather than free-form text, which is why it fits a yes-or-no decision.

> ❌ **Anti-pattern — general chat model as the judge for every candidate:** send each suspicious string to a general LLM for a free-text verdict. **Why people do it:** it is flexible and needs no training. **Consequence:** the wait times and the serving cost grow with volume, and the output is more than the decision needs. **Fix:** keep the cheap format filter in front, and use a narrow model that returns a structured decision.

### Wide net, close look, then a decision
The scanning workflow has three stages: cast a wide net for clues, examine them closely, then decide whether to alert or ignore. Each stage is cheaper than the one that follows, so the expensive model only sees the few candidates that survive the filter.

### Results
In offline testing, the measure of how accurate the reports are improved by 13%, and the measure of how many real secret keys are found improved by 19%. In live experiments, the median scan time after code upload dropped by 86%, and model serving costs dropped by over 98%.

> 🔎 Added context: the article does not name the two offline metrics. They correspond roughly to precision (are the alerts real) and recall (how many real keys are found).

## Part 6: The common thread
The article ties the three stories together. The faster AI writes code, the more easily downstream steps become bottlenecks: fetching code, checking for issues, running tests. Tools that were designed for the pace of human work now have to cope with a swarm of AI workers that never clocks off and works in parallel. Whether the time programmers save becomes good software delivered to users still depends on whether the rest of the pipeline can keep up. A whole set of familiar, human-centred tools now has to become more efficient in the age of AI.

## 🧠 Mental models
### Fetch the question, not the library
**The model:** an agent should receive the few records that answer its question, not the whole corpus it might need.
**How to apply it:** when you design a tool that an agent will call, ask what the smallest useful answer is, and whether the data can be indexed so that the answer is cheap to fetch.

### Immutable content can be cached freely
**The model:** content that is never modified can be shared and reused without invalidation, so caches stay correct and hit rates stay high.
**How to apply it:** store content under an identifier derived from it, and keep mutable state (such as the pointer to the current main version) in a separate, small place.

### Check the base before you write
**The model:** many concurrent writers can share one state if each write states the version it was built on and is rejected when that version is stale.
**How to apply it:** attach the base version to every update, and fail or rebase the update on conflict instead of queuing all writers behind a lock.

### Narrow model for a narrow decision
**The model:** a small model trained for one decision is cheaper and faster than a general model asked to reason about the same decision each time.
**How to apply it:** put cheap deterministic filters first, then a specialised classifier, and reserve the general model for cases the narrow one cannot handle.

## 🔑 Key takeaways
- Git's distributed model assumes humans with occasional connectivity. Full-copy-per-job workflows break when AI agents start tasks constantly in short-lived workspaces.
- According to Anthropic's figures in the article, merged changes rose from about 2,500 per day in May 2026 to over 30,000 by September, with roughly 25 million CI code pulls per day.
- Scion moves history and merging to a central server, keeps the client to the needed files plus a small cache, and reports a cache hit rate above 99%.
- Immutable stored content and a base-version check let many writers update shared state without one global queue.
- Indexing a chip simulation log in SQLite lets an AI retrieve a few relevant records instead of reading the whole ledger. In one experiment, query time fell from about 410.5 ms to 94.8 ms.
- GitHub kept the cheap format filter and replaced the general LLM judge with a narrow model. The article reports a median scan-time drop of 86% and a serving-cost drop of over 98%.

## 🏛️ For Kenji
This is your interpretation, not the author's. The pattern to take from this is that the unit of cost moves when the producer of work is an agent. Source control, CI, search and log storage were sized for human pace, so each becomes a candidate for server-side state, caching and narrow models. A question this raises: in the systems you govern, which tools were sized for human-paced access, and who owns the capacity decision when agent traffic arrives many times faster?

## 📚 Reading plan
### From the article
- [Redesigning source control at Anthropic](https://www.anthropic.com/research/redesigning-source-control) — the primary account of Scion's design and migration, which the article summarises.
- [GitHub: Detecting leaked secrets with a dedicated model](https://github.blog/ai-and-ml/githubs-model-for-secret-detection-finding-more-secrets-with-less-noise/) — the source for the ModernBERT screening workflow and its metrics.
- [BTTF: A research paper on having AI query chip simulation waveforms](https://arxiv.org/abs/2610.06790) — the paper behind the SQLite, multi-agent and accuracy results.
### To go further
- Git's internal object model — how content is stored and identified, which explains why Scion's separation of change records and content is a deliberate departure.
- Optimistic concurrency control — how databases detect conflicting writes at commit time instead of locking.
- Evaluation of text-to-SQL systems — how query execution accuracy is measured against expert-annotated questions.

## 🔗 Concepts
- [Distributed system](/concepts/backend-systems/distributed-system.md)
- [Version control and code review](/concepts/software-engineering/version-control-code-review.md)
- [AI agent](/concepts/ai-ml/ai-agent.md)
- [Continuous integration and continuous delivery (CI/CD)](/concepts/software-engineering/ci-cd.md)
- [Caching](/concepts/backend-systems/caching.md)
- [Database and DBMS](/concepts/data/database-dbms.md)
- [Data model (relational, document, graph)](/concepts/data/data-model.md)
- [Multi-agent orchestration](/concepts/ai-ml/multi-agent-orchestration.md)
- [Structured decision model](/concepts/ai-ml/structured-decision-model.md)
- [Model evaluation and metrics](/concepts/ai-ml/model-evaluation.md)
- [Latency, throughput and tail latency](/concepts/backend-systems/latency-throughput.md)
- [Economies of speed](/concepts/software-engineering/economies-of-speed.md)
- [Context engineering](/concepts/ai-ml/context-engineering.md)
- [Content-addressed storage](/concepts/data/content-addressed-storage.md)
- [Optimistic concurrency](/concepts/data/optimistic-concurrency.md)
