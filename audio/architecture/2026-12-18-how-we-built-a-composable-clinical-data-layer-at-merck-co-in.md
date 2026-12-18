---
type: Narration
title: How we built a composable clinical data layer at Merck & Co., Inc.
description: Audio episode (about 7 minutes) on the note "How we built a composable clinical data layer at Merck & Co., Inc.".
narrates: /notes/architecture/2026-12-18-how-we-built-a-composable-clinical-data-layer-at-merck-co-in.md
lang: en
order: 1
est_minutes: 7
style: dialogue
---
A: {Upbeat, curious, leaning in} Today's piece comes from the AWS Architecture Blog, published on December 17, 2026. It's about how Merck and AWS built a composable clinical data layer. <short pause> Why should an architect care? Because it's a regulated, high-stakes process that got rebuilt around reuse.

B: {Calm, setting the scene} Think of a clinical trial data pipeline as thousands of small operations. Date formatting, medical coding, masking, study-specific logic. <short pause> Put them all in one application, |Right.| and every change rides the same release train.

A: {Wry, half smiling} So a date fix waits for the whole release. Ouch.

B: {Calm, confident explanation with natural pauses} Exactly. And developers can't find what already exists, |Mm-hmm.| so they rebuild it. The same logic ends up in several places.

A: {Curious, leaning in} Okay. So what's the big idea?

B: {Confident, measured} Reuse depends on separating what a capability does from where and how it's used. <short pause> Then independent capabilities get composed into workflows through specifications.

A: {Checking, thoughtful} So in one line: build the parts separately, and describe the combination as data. Did that land?

B: {Warm, simple} Yeah. That's the whole thesis.

A: {Curious, leaning in} Start with the first idea. What's a capability, concretely?

B: {Calm, explaining} Each reusable clinical operation runs as its own function on AWS Lambda. Quick detour: Lambda is serverless compute. The provider runs and scales the servers, and you pay per execution. That lets each piece release on its own.

A: {Skeptical, half smiling} And when a capability outgrows Lambda?

B: {Calm} Then the same packaged code runs on AWS Fargate, which runs containers without you managing servers. The code stays the same. Only the runtime changes.

A: {Skeptical} Doesn't a new version break whoever depends on the old one?

B: {Calm, explaining} The design goal says no. A workflow built on version one should keep giving the same results after version two ships.

A: {Curious} Second idea: how do study teams find these capabilities?

B: {Calm} Through metadata, which is data about data. Each capability describes its inputs, outputs, valid domains and permission boundaries. Upload that to Amazon S3, which is object storage, and it's indexed into OpenSearch automatically. OpenSearch is a search engine.

A: {Intrigued} Third idea, the specifications. What makes them special?

B: {Explaining} They're versioned JSON records of intent. They say what should happen, not how. Because they're data, the system can compare them. A scheduled process scores a study's variables against other studies' specifications and surfaces the closest matches.

A: {Wait, really?} So proven mappings get reused, not rebuilt.

B: {Calm} Right. The composer validates the spec, resolves capabilities against the registry, and compiles it into Step Functions state machines. Quick detour: Step Functions is a managed workflow service. Its native model is composition.

A: {Genuinely curious} Wait, how does a workflow wait for a person?

B: {Calm, explaining with natural pauses} Task tokens. The workflow hands a token to an external system and suspends. |Oh.| When the responsible role acts in the web interface, the token goes back and the workflow resumes. Human review becomes just another step.

A: {Half laughing} And then comes the auditor's favourite question. "What produced this value, from what inputs, approved by whom?"

B: {Calm} Here, that question becomes a programmatic query. Every invocation records its function, its version, and version-stamped inputs and outputs. Those records flow through Amazon SQS, a message queue, into OpenSearch.

A: {Engaged} So where would an architect see this in their own systems?

B: {Calm, explaining} Anywhere one platform serves many variants of a regulated process. The note's clearest example is the SDTM engine inside database lock. Quick detour: the Study Data Tabulation Model, or SDTM, is the format regulators require for submitted clinical data. <short pause> Database lock freezes a verified snapshot of the data for analysis. Before this, datasets came from double programming, and lock was coordinated by manual handoffs.

A: {Impressed} And now the first SDTM package arrives 7 days after the first patient is infused.

B: {Calm} The note says that turned a milestone that often slipped into a predictable one. |Yeah.| SDTM production now runs automatically on any source data change.

A: {Serious, leaning in} Okay, what should we worry about?

B: {Calm} Boundary size first. Too coarse, and you recreate coupling inside the registry. <short pause> Too fine, and the complexity moves into orchestration.

A: {Nodding} So granularity is a judgement call.

B: {Explaining} Yes. Second, don't fold every lock variant into one configurable workflow. A change for one variant can regress the others. Keep them purpose-built, even if they share components.

A: {Half laughing} The one template to rule them all. <chuckles> Tempting, apparently.

B: {Calm} Third, a registry kept as documentation. If nothing enforces contracts, capabilities aren't reliably reusable. The registry has to drive resolution and validation.

A: {Warm, summarizing} Let's recap. Reuse depends on separating what a capability does from where and how it's used. Capabilities are independent units, and workflows are composed from versioned specifications. Human steps are first-class steps, and they're audited like everything else.

<long pause>

A: {Encouraging, a little playful} Two questions to chew on. First, what are the three layers, and which one should a new study change? Second, why did the team keep lock variants as separate workflows instead of one configurable one?
