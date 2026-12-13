---
type: Narration
title: What’s a “software factory” anyway?
description: Audio episode (about 8 minutes) on the note "What’s a “software factory” anyway?".
narrates: /notes/software-engineering/2026-12-13-whats-a-software-factory-anyway.md
notion_url: https://app.notion.com/p/435baf74172d81a28f63d64c7afc50c1
lang: en
order: 2
est_minutes: 8
style: dialogue
---
A: {Upbeat, curious, leaning in} Today's piece is "What's a software factory anyway?", by Gergely Orosz, from Pragmatic Engineer. Why should an architect care? <short pause> Because the phrase is suddenly everywhere.

B: {Calm, confident explanation with natural pauses} Right. Almost every vendor seems to be selling one now. The author's point is that most of it is better developer tooling, not some new kind of factory.

A: {Skeptical, half smiling} So is it just a rebrand?

B: {Measured, reassuring} Partly. The author traces the phrase back to 1968, and that history is the useful part.

A: {Serious, careful} One heads-up first. Our notes say the source was only partly available, so the vendor section isn't covered. We'll stick to what's here.

A: {Accepting, nodding} Fair enough. Let's start with the big idea.

B: {Calm, clear} The thesis is simple. Software factories have come back since 1968, and they mostly failed when they meant centralised, standardised production. The 2026 wave, in the author's view, is mostly better tooling and automation.

A: {Checking, nodding} So in one line: judge these products by the tooling they add, not the name?

B: {Confident} Exactly. That's the test.

A: {Curious, leaning in} Okay, walk me through it. Quick detour first: what exactly is a software factory?

B: {Calm, explanatory} It's a centrally run, standardised system for producing software, with tools, procedures and an organisation built around it. <short pause> The phrase goes back to Bob Bemer in 1968, in a paper called "The economics of software production."

A: {Interested, leaning forward} And what did he want?

B: {Explaining, measured} He pictured programs built, checked and used entirely with tools inside one environment, with controls for productivity and quality. He wanted efficiency data so managers could estimate cost and schedule. |Right.| General Electric, his employer, left the computer business in 1970, so it never happened there.

A: {Curious} What about the rest of the story?

B: {Calm} By the mid-1970s, factories had been built in Japan and the US. Hitachi's was the first, and it worked surprisingly well, because the focus was development practice, not automation. Hitachi wanted to fix three things: a shortage of programmers, customer complaints about bugs, and managers who wanted control over costs.

A: {Impressed} And did it work?

B: {Warm, explanatory} Training paid off. In 1974, only seven percent of projects were behind schedule, against seventy-four percent in 1970. <short pause> That's roughly a tenfold improvement. |Oh.| But late projects stayed around thirteen to nineteen percent from 1976 to 1985.

A: {Surprised} So they almost beat the "software is always late" problem?

B: {Calm} Almost, mostly by training people.

A: {Curious, leaning in} What about the American side?

B: {Explaining} SDC, System Development Corporation, built its own Software Factory between 1976 and 1978. It combined integrated tools, standard procedures, and a matrix organisation that split system design at customer sites from development in the factory.

A: {Leaning in} Sounds solid. So what went wrong?

B: {Calm, slightly grim} Nine of its first ten projects finished on time. The tenth, a Los Angeles Police Department system, broke it. <short pause> Engineers knew little about police work, scope crept, and requirements analysis alone took two years.

A: {Gasp, mock dismay} Two years on requirements? <gasp> Ouch.

B: {Calm, matter-of-fact} Right. |Hmm.| The lesson is domain knowledge. SDC went back to dedicated project teams afterward.

A: {Curious, leaning in} So what made the phrase loud again in 2026?

B: {Explaining, relaxed} AI models got good at writing code, and developers started running several agents at once. That feels like managing a team. The next step is agents checking each other's work while the engineer sleeps.

A: {Puzzled, leaning in} That's where Ralph loops come in, right?

B: {Calm, explanatory} Right. Quick detour: a Ralph loop is a naive loop that repeatedly prompts a coding agent from a clean context, until the plan's success criteria are met.

A: {Amused} Named after the Simpsons kid? That's a bold choice.

B: {Calm, dry} Ha, yes. Geoffrey Huntley described it in mid-2025, and in its purest form it's a Bash loop. He said it "has defects, but these are identifiable and resolvable through various styles of prompts."

A: {Thoughtful, slightly rueful} So did it stick?

B: {Calm} Sort of. Loop engineering was a buzzword for a few months, then harnesses built looping in behind a simple command. Quick detour: an agent harness is everything around the model that assembles its context, offers tools, and runs the loop.

A: {Thoughtful} So most of us don't need to build our own loop anymore.

B: {Confident} Unless you build a harness. The note calls hand-building your own looping environment an anti-pattern.

A: {Curious, leaning in} Now the dark factory. That sounds dramatic.

B: {Explaining, measured} The name comes from factories run by robots with no lights, since no humans are there. Dex Horthy, who coined context engineering, spent much of a year trying to build one. It worked for a few months, until the codebase got too complex to fix. So he threw it away.

A: {Surprised, half laughing} Wow. So what's the middle ground?

B: {Calm, clear} Horthy's key distinction is that in the micro, you can have many dark loops. If a review agent flags a problem, it goes back to the builder agent to fix. No human needed for that loop. The full dark factory, where nobody reads any code, is the version that failed for him.

A: {Skeptical} And "slop in, slop out" is his rule?

B: {Calm, firm} Yes. <short pause> If you outsource your thinking, |Mm-hmm.| you get garbage. So keep the specification and design decisions with a human, and let the agent do the execution. Quick detour: human-in-the-loop means a designated person reviews or approves AI output before any action is taken.

A: {Upbeat, curious} Did companies actually build these?

B: {Calm, measured} Yes. OpenAI, Ramp, Stripe, Uber and Monzo all describe similar setups, with cloud coding harnesses, AI code review and agentic production monitoring.

A: {Skeptical, leaning in} So is that a new kind of factory?

B: {Measured} The author's verdict: what he saw was improved developer tooling, which is impressive in itself. <short pause> But AI writes far more code, far faster. That means much more code for humans to review, which makes human code review look doomed.

A: {Thoughtful} And that's where the verification tax comes in, I'm guessing.

B: {Calm, explanatory} Right. The verification tax is the cost of checking work you didn't write yourself. Writing code gets cheaper, but every line still needs understanding, review and tests.

A: {Curious, leaning in} So where does this show up for an architect?

B: {Explaining, calm} The note reads a factory as an architecture decision about where standards, domain knowledge and review capacity sit. If a team has review capacity, dark loops can extend it. If it lacks domain knowledge, a central factory tends to fail, as SDC did.

A: {Thoughtful} So it's less about tools, more about where the knowledge lives.

B: {Confident} Exactly. |Yeah.| The tools are the easy part.

A: {Serious, leaning in} What should we watch out for most?

B: {Calm} Four anti-patterns. One central factory whose staff lack the domain knowledge. One methodology forced on every kind of software. Building your own looping environment. And the fully dark factory, with no human reading the code.

A: {Amused, half laughing} The fully dark one sounds like a sales pitch.

B: {Amused, relaxed} <chuckles> It does. The note treats it as the failure, not the goal.

A: {Warm, summarizing} <long pause> Software factories have been tried since 1968, and they mostly failed when they meant centralised production. The 2026 wave is mostly better tooling, and it creates more code to review. Judge these products by what they add.

A: {Calm, reflective} Two questions to think about, and I'll leave the answers to you. First, which parts of your architecture governance could safely run as dark loops, and which still need a human who can read the code? Second, where does the domain knowledge sit in your systems, and is it close to the people who build them?
