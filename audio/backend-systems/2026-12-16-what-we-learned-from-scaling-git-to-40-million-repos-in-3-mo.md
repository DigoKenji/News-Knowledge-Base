---
type: Narration
title: What we learned from scaling Git to 40 million repos in 3 months
description: Audio episode (about 7 minutes) on the note "What we learned from scaling Git to 40 million repos in 3 months".
narrates: /notes/backend-systems/2026-12-16-what-we-learned-from-scaling-git-to-40-million-repos-in-3-mo.md
lang: en
order: 3
est_minutes: 7
style: dialogue
---
A: {Upbeat, curious, leaning in} Today's episode is about Git hosting, and it's more interesting than it sounds. Cloudflare published a post called "What we learned from scaling Git to 40 million repos in 3 months," by Dhruvil Moradiya.

B: {Calm, confident} The numbers are the hook. Their product, Artifacts, grew roughly fivefold in ninety days, past forty million repositories, with over half a million new ones created every day.

A: {Half laughing, skeptical} Okay, but why should an architect care about a Git host? <short pause> Most of us aren't running one.

B: {Warm, direct} Because the workload is changing. The usual story is one giant monorepo, a single repository holding many projects, that thousands of agents hit at once. Cloudflare's customers do the opposite. They create a repo for every project, every agent session, every task.

A: {Curious, leaning forward} So what changes when you have millions of tiny repos?

B: {Calm, confident explanation with natural pauses} Your priorities. You need near-instant repo creation, strict isolation, zero overhead while a repo sits idle, and fast access without booting a sandbox. <short pause> A sandbox is an isolated environment where untrusted or generated code runs with limited access.

A: {Thoughtful, slowing down} Give me the thesis in plain words.

B: {Calm, confident explanation with natural pauses} Give every repository its own single-threaded Durable Object. That's a lightweight server with a private database inside, and it handles one request at a time. |Mm-hmm.| So instead of one shared repo everyone fights over, you get millions of small, isolated ones, each with its own owner.

A: {Checking that it landed} So, one owner per repo, rather than one lock everyone competes for.

B: {Calm} Right. No separate lock service is needed.

A: {Curious} Walk me through the main ideas. Start with where the data lives.

B: {Calm, confident explanation with natural pauses} Inside that Durable Object sits SQLite, a small database engine that runs in the same process as the code. <short pause> So a read is a local lookup, not a network trip. Artifacts stores the raw compressed Git objects there, next to plain tables for commits, directory trees and history. SQL, short for structured query language, is how you ask those tables questions.

A: {Surprised} <gasp> Wait, so a read doesn't have to unpack Git data every time?

B: {Calm, confident explanation with natural pauses} Right, for app code. Calls like readFile, readTree and readCommit query those tables directly. They run at about forty-two milliseconds at p50, which is the median, so half of requests are faster. |Mm-hmm.| Those reads have grown over two hundred times since early September, to more than thirty million a day.

A: {Impressed} Thirty million a day. <short pause> And that's where the anti-pattern comes in, right?

B: {Calm} Yes. Booting a sandbox just to read one file. The sandbox is the one place every Git tool works, so people default to it, then pay for capacity they never use. The fix is the direct read.

A: {Curious} Now pushes. What happens when a big push lands?

B: {Calm, confident explanation with natural pauses} Git bundles the new commits into one compressed stream, called a packfile. Quick detour: that's Git's single transfer format for a set of objects, used for both push and fetch. Artifacts doesn't hold the whole stream in memory. <short pause> It parses and verifies each object as it arrives, and saves them in small batches, marked hidden. |Right.| Once everything checks out, the rows flip to visible, with no second copy of the data.

A: {Half laughing} So nobody sees half a push.

B: {Calm} Exactly. Write it where readers can't see it, verify it, then publish. That pattern works far beyond Git.

A: {Serious} Let's talk security. Repo-scoped tokens.

B: {Calm, explanation} Most of us keep one SSH key, short for secure shell, or a personal access token on the laptop. It unlocks every repo you can reach, and it sits there for months. An agent that goes off the rails, or a compromised sandbox, can wander into someone else's project. So each sandbox gets a short-lived token locked to one repository. Artifacts mints hundreds of millions of these a month, which makes authentication its second busiest operation, behind reads.

A: {Curious} And the engine change? The team went from Zig to TypeScript.

B: {Calm, confident explanation with natural pauses} The first engine was written in Zig and compiled to WebAssembly, a compact binary format that runs inside the runtime. Zig gave manual memory control, needed to fit parsing inside the Durable Object limit of one hundred twenty-eight megabytes. <short pause> The team learned the real win was streaming. Memory now depends on the size of one object, not the whole push. That's what let a TypeScript rewrite, gitty-js, fit in the same budget.

A: {Surprised} So the design mattered more than the language.

B: {Calm} |Right.| The memory budget came from the design. And the rollout ran both engines side by side behind a feature flag, a runtime switch, with no data migration.

A: {Curious} Where does this show up in a system you'd design?

B: {Calm} The note gives three examples. First, forks: platforms copy a starter template again and again, and a shallow fork copies one commit's tree with no history, so a new user doesn't inherit the whole log. Second, residency: pin a namespace to the EU or the U.S., and every repo in it stays in that jurisdiction. Third, sandboxes for agents, each with its own scoped token.

A: {Serious} Now the trade-offs. What matters most?

B: {Calm} The long-lived credential. One key for every repo, valid for months. The second is the warm replica per repo. <short pause> Dedicating a container, or warm replicas, to every repository sounds responsive, but the article says it's too slow and too expensive at tens of millions of repos.

A: {Thoughtful} So the trade is responsiveness against cost, at that scale.

B: {Calm} Right. |Mm-hmm.| The article's answer is one Durable Object per repo, which costs nothing while idle except storage.

A: {Calm, summarizing} <long pause> Let's wrap. Git hosting for agents means millions of small, short-lived repos, not one monorepo. Each repo gets its own Durable Object, pushes stream into storage and stay hidden until verified, and every sandbox holds a token scoped to one repository. The lesson is that isolation and streaming design matter more than the language you pick. Two questions to think about. What is the smallest unit in your platform that you could isolate and revoke on its own? And does your governance model track that unit, or only the team that owns it?
