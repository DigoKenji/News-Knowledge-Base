---
type: Narration
title: Rust Anything Automates Incremental Rust Migrations Using Behavioral Recording and Replay
description: Audio episode (about 7 minutes) on the note "Rust Anything Automates Incremental Rust Migrations Using Behavioral Recording and Replay".
narrates: /notes/software-engineering/2026-12-20-rust-anything-automates-incremental-rust-migrations-using-be.md
lang: en
order: 3
est_minutes: 7
style: dialogue
---
A: {Upbeat, curious, leaning in} Today's story is about rewriting legacy code in Rust, and the pitch is that AI agents can do most of the translation. <short pause> So why should an architect care?

B: {Calm, confident explanation with natural pauses} Because migrations usually stall on one question, and it isn't writing the code. It's proving that the rewritten module still behaves like the old one, especially at the edge cases. This piece from InfoQ, written by Olimpiu Pop, describes a way to answer that with evidence.

A: {Curious, a little skeptical} So the agent writes the Rust, and then what?

B: {Calm, confident explanation with natural pauses} The tool is called Rust Anything. It's an open-source verification harness and a Model Context Protocol server, or MCP, so coding agents can plug into it. Claude Code, Codex, Cursor, Gemini CLI and OpenCode are all named. <short pause> The agent generates the code, and the harness handles the rest.

A: {Thoughtful, slowing down} Okay. What's the big idea in one sentence?

B: {Calm, confident explanation with natural pauses} Automated rewrites become safe when you record how the old application really behaves, and block deployment until the new code reproduces every recorded case.

A: {Satisfied} So the recordings are the specification. <short pause> The new code is only as correct as it is to them.

B: {Calm, confident explanation with natural pauses} Yes. Let's go in order, starting with the recordings. The tool captures production inputs, outputs, side effects and failure modes across twelve languages. A candidate port is judged against that observed behaviour, not against someone's reading of the old source. The gate requires one hundred percent behavioural parity before deployment is allowed.

A: {Curious, leaning in} Quick detour: what's record-and-replay?

B: {Calm} It's a general testing idea. You save real executions and replay them later as regression tests. Here the recordings act as the acceptance criteria for the port.

A: {Nodding} Right. <short pause> And who actually writes the Rust?

B: {Calm, confident explanation with natural pauses} The coding agents. Rust Anything doesn't generate Rust itself. It hands generation to an external agent and keeps the control logic in the harness. That separation is why the same gate works with any of the listed agents. The design accepts that generated code will be imperfect, and makes acceptance mechanical.

A: {Curious} Then let's talk about the harness. Quick detour: what's an agent harness?

B: {Calm, confident explanation with natural pauses} It's the software around a language model that turns it into an agent. It builds the context, exposes the tools, runs the loop, enforces the rules and keeps state between steps. Here it also profiles, records, bridges languages and checks results.

A: {Thoughtful} So the model writes the code, and the harness decides whether it counts.

B: {Calm} Exactly. There are two shapes of migration. For one hot function, you profile, find the hot loops, scaffold native bindings and replace only that function. Bindings are provided for JavaScript and TypeScript through napi-rs, and for Python through PyO3.

A: {Curious, leaning in} For a whole tool or service, that's the strangler fig, right?

B: {Calm, confident explanation with natural pauses} Yes. The fig grows around a host tree and eventually replaces it. For a whole command-line tool or an HTTP service, you put a Rust front-door binary in front of the application. It routes requests to the ported crates and falls back to the original runtime for anything not migrated yet. Callers see one application.

A: {Genuinely interested} So the old system keeps running. <short pause> What stops a bad port from hurting people?

B: {Calm, confident explanation with natural pauses} Two things. Each migrated unit keeps a kill switch that reverts execution to the original runtime if regressions appear. A bad port becomes a rollback, not an incident. Second, an obligations tracker maps every exported interface, CLI flag, environment variable, HTTP route and intentional error path against recorded evidence. |Mm-hmm.| A migration isn't finished while any obligation lacks evidence.

A: {Impressed} So "everything the old system promised" becomes a countable list.

B: {Calm} Right. The last step is the lift. Once fallback traffic drops to zero and every obligation passes, the legacy runtime is removed. That's the only irreversible move, and it depends on evidence, not on a calendar date.

A: {Skeptical} But recordings are only as good as their inputs, surely?

B: {Calm, confident explanation with natural pauses} Exactly. Narrow recordings let a port pass and still fail in production, so the harness widens what it records. It takes inputs from synthetic fuzzing, which covers unusual values, and from existing suites such as Jest or pytest, which encode what the team already believes matters. <short pause> It also pins the clock and the random number generators, so the same input gives the same output. And it intercepts side effects. Outgoing webhooks and email go through local stand-in proxies, and the SQLite database is dumped after each request.

A: {Surprised, half laughing} Dumping the whole database after every request? <chuckles> That's thorough.

B: {Calm} It's the only way to check that state changes match the original. Pure return values aren't enough.

A: {Upbeat} Where does this show up in a system you design?

B: {Calm, confident explanation with natural pauses} Think of a brownfield estate, a legacy estate you're modernising around. The recorded-behaviour gate is a reusable control. It could sit in a modernisation governance process for any language change, not only Rust. The gate is system-level acceptance testing, where the recorded runs are the suite, and nobody wrote those expectations by hand for the new code.

A: {Thoughtful} And the front door and the kill switch are the same idea, buying reversible options.

B: {Calm} Yes, that's the architecture-as-options idea. Make every cutover reversible first.

A: {Serious, leaning in} Now the caveats, because the benchmarks look huge. A fifty-nine-file formatting workload with a partial Rust Prettier port went from three point six three seconds to about a fifth of a second.

B: {Calm, confident explanation with natural pauses} Most of that came from not starting Node.js for every invocation. For short command-line runs, the fixed cost of starting the runtime can dominate. It's a different kind of gain from faster algorithms.

A: {Curious} And the cost of crossing the boundary?

B: {Calm, confident explanation with natural pauses} That's the sobering part. On the Maskito input-masking library, batching ten thousand numeric inputs gave a thirty-times speedup across all cores. But single calls ran at about half of V8's speed, the JavaScript engine's just-in-time compiler, for phone patterns and date parsing. The article blames the serialisation. Every call converts arguments and results across the foreign function interface, or FFI, and when the work per call is small, that conversion costs more than the work.

A: {Surprised} So a port can be slower per call than the code it replaces.

B: {Calm} Yes. The fix is to move the loop across the boundary so many items cross in one call. Batching improves throughput, the number of items per unit of time. It doesn't improve the latency of one request, which can get worse while it waits for a batch to fill. <short pause> So choose the port against the metric you're actually judged on.

A: {Thoughtful} Last caveat. The critics.

B: {Calm, confident explanation with natural pauses} Some practitioners praised the incremental design, the per-unit kill switches and the side-effect mocking. Others made two points. Mirroring legacy function boundaries one-to-one carries the old object-oriented structure into Rust, which misses the design benefits. Their suggestion, which isn't a rule in the article, is to keep the recorded behaviour as the contract but redesign the internals around data-oriented Rust. |Right.| And hardware register access in mature C code still needs unsafe Rust.

A: {Skeptical} So the gate can't make that part go away.

B: {Calm} No. It's a real limit, and the scans reject unverified unsafe blocks, so someone still has to justify each one.

<long pause>

A: {Warm, summarising} Three sentences to recap. Rust Anything treats recorded real behaviour as the contract, and the gate blocks deployment until every recorded case matches. Migration happens one unit at a time behind a front door, with a kill switch on each unit, and the old runtime goes only when traffic is gone and every obligation has evidence. The speedups are real, but much of them come from removing startup cost and batching across the boundary, not from magic.

A: {Reflective, slowing down} Two questions to think about. <short pause> First, what does the gate compare for each recorded case? <short pause> Second, why does batching help throughput but not the latency of one request?
