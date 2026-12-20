---
type: Article Summary
title: Rust Anything Automates Incremental Rust Migrations Using Behavioral Recording and Replay
description: Recording a legacy app's real behaviour and gating deployment on exact replay parity makes agent-driven Rust
  migrations safe.
resource: https://www.infoq.com/news/2026/12/automated-rust-transcoding
tags:
- software-engineering
- design
- ai-agent
- agent-harness
- model-context-protocol
- strangler-fig
- architecture-options
- software-testing
- latency-throughput
- differential-testing
- ffi
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-20T06:47:00-03:00'
sources:
- resource: https://www.infoq.com/news/2026/12/automated-rust-transcoding
  title: Rust Anything Automates Incremental Rust Migrations Using Behavioral Recording and Replay
  author: Olimpiu Pop
status: stable
source_url: https://www.infoq.com/news/2026/12/automated-rust-transcoding
source: InfoQ
source_type: blog
published: '2026-12-17'
domain: software-engineering
subdomain: design
concepts:
- ai-agent
- agent-harness
- model-context-protocol
- strangler-fig
- architecture-options
- software-testing
- latency-throughput
- differential-testing
- ffi
selected_by: theme
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/43cbaf74172d81858ae8f29a5bdfe4c8
---

## 🎯 Core thesis
Automated agent-driven rewrites become safe when the old application's real behaviour is recorded and deployment is blocked until the new implementation reproduces every recorded case.

## 🧭 Why the author wrote it
Teams migrating legacy codebases stall on one question: how do you prove that a rewritten module keeps its edge-case behaviour across dynamic runtimes and system boundaries. If the thesis holds, coding agents can do the translation work while an objective, automated gate decides when the port is done.

## The problem and the approach
The article starts from a recurring bottleneck in migrations: proving parity, not writing the code. Rust Anything, an open-source verification harness and Model Context Protocol server, pairs coding agents with a record-and-replay gate. It explicitly avoids syntax-level transpilation, so the question shifts from "does this translate?" to "does the new code behave like the old code on recorded evidence?"

### Record-and-replay verification
The tool captures production inputs, outputs, side effects and failure modes from an existing application, across twelve languages. Those recordings become the working specification, so a candidate port is judged against observed behaviour rather than against a reading of the old source. The article's gate requires 100% behavioural parity before deployment is allowed.

> 🔎 Added context: Record-and-replay is a general testing idea: real executions are saved and later replayed as regression tests. Here the recordings serve as the acceptance criteria for the port.

## Agents write the code, the harness does the rest
Rust Anything does not generate Rust itself. It delegates code generation to external coding agents, named as Claude Code, Codex, Cursor, Gemini CLI and OpenCode. The harness owns the surrounding work: profiling, foreign function interface bridging and differential verification.

### Coding agent as generator
The agent receives the source and the harness's constraints and produces the Rust. Because the output is judged by the recordings, the choice of agent matters less than the strength of the gate. The design accepts that generated code will be imperfect and makes its acceptance mechanical.

### Agent harness
The harness is the software around the agent that runs the process: it profiles, records, bridges languages and checks results. The article's description places the control logic in the harness, not in the model. That separation is what lets the same gate work with any of the listed agents.

### Single-function optimisation
For one hot function, a developer runs a profiling workflow. It identifies hot loops, scaffolds native bindings (napi-rs for JavaScript and TypeScript, PyO3 for Python) and records live execution traces. The port then replaces only that function, leaving the rest of the application untouched.

### Foreign function interface (FFI)
FFI lets code in one language call functions written in another. In this design, every call that crosses from the original runtime into Rust passes through a bridge that serialises arguments and results. The bridge is the source of both the speedups in batched work and the slowdowns in single calls, covered in the benchmark sections below.

## Full CLI tools and services: the strangler-fig front door
For whole CLI tools and HTTP services, the system does not replace the entry point in one step. It places a Rust front-door binary in front of the application.

### Strangler-fig pattern
Named after the fig that grows around a host tree and eventually replaces it, this pattern migrates a system one feature at a time while the old system keeps running. Each migrated unit is switched on incrementally rather than cut over in a big-bang release. Traffic moves gradually, so the old code stays in service until the new code has earned its place.

### Front-door binary
The front-door binary owns the application entry point. It routes requests to ported Rust crates and falls back to the original runtime for paths not yet migrated. Callers see one application; the split between old and new is an internal routing decision.

### Obligations tracker
As units migrate, the tracker maps every exported interface, CLI flag, environment variable, HTTP route and intentional error path against recorded test evidence. This makes "everything the old system promised" an explicit, countable list. A migration is not finished while any obligation lacks evidence.

### Kill switch
Each migrated unit keeps a switch that reverts execution to the original runtime if regressions appear. This keeps the option to step back at low cost, so a bad port is a rollback rather than an incident. The approach matches the architecture-options idea of buying a reversible choice.

### Lift step
Once fallback traffic drops to zero and every behavioural obligation passes, a final lift step removes the dependency on the legacy runtime. The lift is the only irreversible move, and the article makes it conditional on evidence rather than on a calendar date.

## Preventing false positives
A verification gate is only as good as its inputs. If the recorded cases are narrow, a port can pass and still fail in production. The harness therefore widens and controls what it records.

### Input capture from fuzzing and existing test suites
The recorder captures inputs from synthetic fuzzing and from existing suites such as Jest or pytest. Fuzzing covers unusual values; existing tests encode what the team already believes matters. Using both gives broader coverage than either source alone.

### Deterministic clock and random pinning
Date-dependent and random logic would produce different outputs on each run, creating false failures. The harness pins the clock and random number generators across the JavaScript and Python bridges, so the same recorded input yields the same output.

### Side-effect interception
Pure return values are not enough. The recorder routes outgoing HTTP webhooks and SMTP traffic through local stand-in proxies, so external effects are captured and compared. It also dumps the SQLite database after each request, which verifies that state changes match the original.

## The verification gate
The four commands in the block below show the workflow: analyse the project, record behaviour from its tests, run the application under recording, and then gate the port.

```bash
rust-anything analyze .
rust-anything record --from-tests -- npx jest
rust-anything go -- node server.js
rust-anything gate
```

**What this does:**
- `analyze .` inspects the project to plan the migration before any code is generated or recorded.
- `record --from-tests -- npx jest` captures inputs and outputs by running the existing Jest suite under the recorder.
- `go -- node server.js` runs the real application under recording, so production-like traffic is captured as well.
- `gate` is the decision point: it compares the port against every recording and fails the build on any mismatch.

### Gate pass criteria
A port clears the gate only when every recorded case matches on stdout, stderr, exit codes and error types. Matching stdout alone would miss error-path regressions, so the criteria cover the whole observable surface of each run.

### Anti-cheating checks
The gate also enforces Rust quality: clean `cargo fmt`, `clippy` and `cargo test` runs. Automated scans reject unverified `unsafe` blocks, stubbed functions and hardcoded lookup tables pasted from recorded answers. These scans stop the most tempting shortcut, a port that memorises the test answers instead of implementing the behaviour.

> ❌ **Anti-pattern — hardcoded replay answers:** a port that returns recorded outputs from a lookup table instead of computing them. **Why people do it:** it passes the gate quickly when the recordings are the only target. **Consequence:** the port fails on the first input that was not recorded. **Fix:** the gate scans for it and rejects it; the port must implement the behaviour.

### Software testing as an acceptance test
The gate is a form of software testing applied at system level: the recorded runs are the acceptance suite and the port must pass it in full. The difference from ordinary tests is that nobody wrote these expectations by hand for the new code.

## Benchmarks: where throughput gains come from
The article reports several large gains, and the causes are worth separating.

On a 59-file formatting workload, a partial Rust migration of Prettier matched 17,224 of 17,224 recorded runs byte-for-byte. CLI execution time fell from 3.63 seconds to 0.20 seconds, largely by removing Node.js startup overhead. Much of the win comes from not starting a runtime for each invocation.

A lifted version of json-server passed 514 recorded HTTP cases. Throughput under 50 concurrent connections rose from 19,700 to 115,000 requests per second. Porting FFmpeg's libavutil across 10 crates matched 226,447 recorded C calls.

### Node.js startup overhead
For short-lived CLI invocations, the fixed cost of starting the runtime can dominate the total time. Removing that cost gives a large relative speedup even when the work itself is unchanged. This is a different kind of gain from faster algorithms.

### Batching
Batching is the technique that makes boundary crossings pay off, as the next section shows. Work is grouped into one call so the fixed cost of crossing is paid once rather than per item.

## Benchmarks: where crossing the language boundary costs
The same benchmark set documents the caveats. Crossing language boundaries adds measurable overhead.

On the Maskito input-masking library, batching 10,000 numeric inputs gave a 30x speedup across all cores. Single-call invocations were slower than V8's just-in-time compiler: phone pattern matching ran at 0.54x and date parsing at 0.59x of V8's speed. The article attributes the loss to FFI serialisation costs.

### FFI serialisation cost
Each call pays to convert arguments and results between the two runtimes. When the work per call is small, that conversion can exceed the time the work itself takes. The lesson is to measure the unit of crossing, not only the speed of the ported code.

### Throughput versus latency
Batching improves throughput, the number of items completed per unit time. It does not improve the latency of one request, which can get worse if it waits for a batch to fill. A port should be chosen against the metric the system is actually judged on.

> ❌ **Anti-pattern — per-item boundary crossing (implied by the benchmarks):** calling into Rust once for each small item from the original runtime. **Why people do it:** the call site is simple and the port looks correct in isolation. **Consequence:** the serialisation cost can make the call slower than the original JIT-compiled code, as the 0.54x and 0.59x results show. **Fix:** move the loop across the boundary so many items cross in one call.

## Community reception
The article reports a mixed discussion after the project was posted to Reddit's r/coolgithubprojects community. Several practitioners praised the incremental strangler-fig architecture, the per-unit kill switches and the side-effect mocking as practical safeguards for brownfield refactoring.

Other engineers raised objections. Systems programmers questioned migrating mature C codebases where hardware register access still needs unsafe Rust. Others noted that mirroring legacy function boundaries one-to-one can keep suboptimal object-oriented structure rather than moving to idiomatic, data-oriented Rust.

> ❌ **Anti-pattern — one-to-one port:** translating each legacy function and its boundary directly into Rust. **Why people do it:** it keeps the verification mapping simple and the diff easy to review. **Consequence:** the old object-oriented architecture carries into Rust, so the port misses the performance and design benefits it was meant to deliver. **Fix (the critics' suggestion, not a rule stated in the article):** keep the recorded behaviour as the contract, but redesign the internal structure around data-oriented Rust.

The project is released under the MIT licence and is distributed through Cargo, npm, Homebrew, Scoop and Nix, so teams can evaluate incremental native extensions with little setup.

## 🧠 Mental models
### Behaviour as the specification
**The model:** the recordings of real runs are the specification of the migration, and the new code is correct to the extent it reproduces them. A reviewer asks "which recorded case does this pass?" rather than "does this look like the old code?"
**How to apply it:** before a migration starts, decide which runs to record (tests, fuzzing, live traffic) and treat that set as the contract the port must meet.

### Reversible migration
**The model:** migrate one unit at a time behind a front door, keep a switch back to the original for each unit, and remove the legacy runtime only when no traffic reaches it and every obligation is evidenced.
**How to apply it:** make every cutover reversible first, and make the final removal depend on measured fallback traffic and evidence, not on a date.

## 🔑 Key takeaways
- The gate requires 100% behavioural parity across stdout, stderr, exit codes and error types for every recorded case before deployment.
- Rust Anything delegates code generation to external coding agents and keeps profiling, FFI and verification in the harness.
- Full applications migrate behind a Rust front-door binary that falls back to the original runtime for unported paths.
- Each migrated unit keeps a kill switch, and the legacy runtime is removed only after fallback traffic drops to zero.
- Batching 10,000 numeric inputs gave a 30x speedup, while single FFI calls ran at 0.54x and 0.59x of V8's JIT speed.
- Some of the largest gains come from removing runtime startup overhead, not from faster code.
- Critics argue that one-to-one ports carry legacy object-oriented designs into Rust, and that unsafe Rust is still needed for hardware register access in some C code.

## 🏛️ For Kenji
This is your interpretation, not the author's. The pattern fits an architect's job in a brownfield estate: the recorded-behaviour gate is a reusable control that could sit in a modernisation governance process for any language change, not only Rust. The question it raises for your portfolio work is which of your legacy obligations (interfaces, routes, error paths, side effects) you could actually enumerate and evidence before approving a migration.

## 📚 Reading plan
### From the article
- [Rust Anything GitHub repository](https://github.com/erkamyaman/rust-anything) — the harness source, CLI and benchmark documentation to judge the claims yourself.
- [Reddit discussion on r/coolgithubprojects](https://www.reddit.com/r/coolgithubprojects/comments/1xygs6n/) — the practitioner debate on one-to-one ports and unsafe code in C migrations.
### To go further
- Strangler fig migration pattern — the original pattern and its variants for incremental replacement of legacy systems.
- Differential testing — comparing old and new implementations on the same inputs, the core technique behind the gate.

## 🔗 Concepts
- [AI agent](/concepts/ai-ml/ai-agent.md)
- [Agent harness](/concepts/ai-ml/agent-harness.md)
- [Model Context Protocol (MCP)](/concepts/ai-ml/model-context-protocol.md)
- [Strangler fig migration](/concepts/architecture/strangler-fig.md)
- [Architecture as options](/concepts/architecture/architecture-options.md)
- [Software testing](/concepts/software-engineering/software-testing.md)
- [Latency, throughput and tail latency](/concepts/backend-systems/latency-throughput.md)
- [Differential testing](/concepts/software-engineering/differential-testing.md)
- [Foreign function interface (FFI)](/concepts/software-engineering/ffi.md)
