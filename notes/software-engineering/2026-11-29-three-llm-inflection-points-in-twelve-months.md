---
type: Article Summary
title: Three LLM inflection points in twelve months
description: Coding agents passed three inflection points in a year, and Fable-class frontier models now set the baseline
  for what to expect.
resource: https://simonwillison.net/2026/Nov/24/llm-inflection-points
tags:
- software-engineering
- ai-agent
- large-language-model
- software-engineering
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-11-29T06:47:00-03:00'
sources:
- resource: https://simonwillison.net/2026/Nov/24/llm-inflection-points
  title: Three LLM inflection points in twelve months
  author: Simon Willison
status: stable
source_url: https://simonwillison.net/2026/Nov/24/llm-inflection-points
source: Simon Willison
source_type: blog
published: '2026-11-24'
domain: software-engineering
concepts:
- ai-agent
- large-language-model
- software-engineering
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/427baf74172d816da9afdeb9ba481877
---

## 🎯 Core thesis
Over the past twelve months, LLMs and coding agents have passed three distinct inflection points, each unlocking kinds of work that were unreliable before.

## 🧭 Why the author wrote it
The author built this post from a keynote at the AI Engineer Code Summit, which was organised around three inflection points in what LLMs and coding agents can do. He examines the inflection-point theme in more depth, using his own daily experience as evidence. If the thesis holds, the practical question for engineers shifts from whether these tools are useful to which work they can now be trusted with.

## Coding agents in November 2025

Today, November 24th 2026, is the first anniversary of the release of Claude Opus 4.5, which the author calls a consequential model in hindsight. He quotes Anthropic's announcement, which said that testers found the model handles ambiguity and reasons about tradeoffs without hand-holding:

> Testers noted that Claude Opus 4.5 handles ambiguity and reasons about tradeoffs without hand-holding. They told us that, when pointed at a complex, multi-system bug, Opus 4.5 figures out the fix. They said that tasks that were near-impossible for Sonnet 4.5 just a few weeks ago are now within reach.

The author says this held up in his own use.

### Claude Code
Claude Code was nine months old at that point, having been [introduced alongside Claude 3.7 Sonnet](https://www.anthropic.com/news/claude-3-7-sonnet) on February 24th, 2025.

> 🔎 Added context: Claude Code is Anthropic's coding agent, which works inside a developer's terminal and codebase, reading files, running commands and making edits.

Before Opus 4.5, the author did not use it as a daily driver because it did not feel reliable enough. He had to correct it often enough that it was not a clear accelerant. Opus 4.5 was the first model he used with Claude Code where the default result was generally the right thing. For most of his daily coding problems, Opus got them right, and it was clearly faster than working through them himself.

### GPT-5.1-Codex
In the same month, OpenAI released GPT-5.1 Instant, GPT-5.1 Thinking, GPT-5.1-Codex and GPT-5.1-Codex-Max. The author says they had a similar effect on the Codex coding agent, which became reliably useful for many of his coding tasks.

> 🔎 Added context: The article refers to OpenAI's Codex coding agent without describing it. It is OpenAI's agent for writing and editing code.

The timing suited him. The December holidays gave many people, the author included, time to experiment with the new tools, and by January they were ready to use them for actual work.

## Fable class models in June/July

We got our first hint of Claude Fable in April, when Anthropic announced Claude Mythos and [said that it was *too dangerous* to release](https://simonwillison.net/2026/Apr/7/project-glasswing/), due to its improved cybersecurity capabilities. Mythos could not only find security vulnerabilities, it could also work out how to exploit them.

### Claude Fable 5
In June the author got to use the release, Claude Fable 5, which he describes as a defanged Mythos. It would solve most problems but would actively block you from using it for security work. He had it for three glorious days before the US government took it away. Fable 5 was placed under export controls that effectively banned the model, and it did not return until July 1st.

> 🔎 Added context: Export controls are government rules that restrict the export of certain technology, here an AI model. The article presents their effect as a practical ban for users, and that is the author's account.

### Fable class models
The author introduces "Fable class models" as his own label for models of this kind, which he says introduced him to a new level of behaviour. He illustrates the idea with examples rather than a formal definition. In June he wrote about how [Claude Fable is relentlessly proactive](https://simonwillison.net/2026/Jun/11/fable-is-relentlessly-proactive/). When he asked it to help fix a display glitch in Safari, it spun up its own `pyobjc-framework-Quartz` screenshot mechanism and a CORS-enabled localhost logging server to help resolve the bug.

> 🔎 Added context: CORS (Cross-Origin Resource Sharing) is a browser rule that controls which web origins may call a server. A CORS-enabled localhost server accepts requests from a web page served from another origin, which is what a browser-based debugging tool needs.

A more recent example is his [mysterious beep finder](https://simonwillison.net/2026/Nov/9/mysterious-beeps/). He gave Opus 5.5 and then Fable 5.2 access to five WebAudio microphones in a room full of boxes, and the model triangulated the source of an infuriating mysterious beep to within about 40cm.

> 🔎 Added context: WebAudio is the browser API for capturing and processing audio. Triangulation locates a sound source by comparing when it arrives at several microphones at known positions.

The author's summary of the pattern is: "Give it a goal, give it the right tools, and watch it cook."

He classes Claude Fable 5, 5.1, 5.2 and Claude Opus 5.5 as Fable class, and thinks of Opus 5.5 as "cheap Fable". He also says GPT-6 Astra got there for him, and he thinks the new Gemini 4 Neon may count as well. These models now represent the baseline he expects from a frontier model.

## 3D modeling and game development in September/October

Over the past four months, frontier LLMs got "really good" at 3D modeling. Set them up [with Blender](https://til.simonwillison.net/llms/blender-coding-agents-macos) or ask them to write Three.js code, and they will produce credible models of almost anything you ask for.

> 🔎 Added context: Three.js is a JavaScript library for drawing 3D scenes in a web browser.

He first noticed this with Claude Fable 5. It "really kicked into gear" with Opus 5.5, GPT-5.6 Sol, GPT-6 Astra and, most recently, the Gemini 4 family. As an example, he links to [Gemini 4 Neon's attempt](https://static.simonwillison.net/static/2026/gemini-4-neon-yonkers/index.html) at this prompt: "Make a three js animation where yonkers stands up as a big mech (cool stand up motion) and stomps around manhattan and queens and Brooklyn, use openstreetmap mapping data".

### 3D spatial awareness
The author says 3D spatial awareness is crucial if you want to use vision LLMs for robotics. He does not know whether the 3D modeling ability is a side effect of labs focusing on spatial awareness, or the other way round.

### Fun as a human pursuit
In August he had Fable 5 build him a raccoon heist game. It had 3D graphics and looked like a game, but it played really poorly. GPT-5.6 Sol Ultra [did a much better job](https://simonwillison.net/2026/Aug/7/moonlight-mayhem/), but the game was still pretty dull after the first 90 seconds of play. He was somewhat relieved that designing a game that was *fun* appeared to remain a uniquely human pursuit, and he used that in a September talk to reassure people that humans still had a role to play.

### Playtesting with Opus 5.5
He then told Claude Opus 5.5 "This game isn't fun enough yet. Make it a LOT more fun." His Battledrones Command & Conquer-style RTS went from boring to deeply entertaining overnight, after [Opus spent 12 hours playtesting](https://simonwillison.net/2026/Oct/20/battledrones/#v4-the-fun-update) new features and rebalancing the gameplay. Opus 5.5 was the first model he had used that appeared to understand fun. Later, several small game projects produced results that kept him engaged for significant amounts of time, from prompts such as "Think hard about how to make sure it is both fun and beautiful". The model is also good at 3D modeling. He shows the "Goliath" mech from Battledrones in a [model viewer debug tool](https://simonw.github.io/battledrones/models.html).

Opus 5.5 came out on September 22nd, 2026. Since then he has been to two conferences where people showed him game projects that really did feel like proper, worthwhile games. The indie games scene has [descended into a culture war](https://kotaku.com/big-walk-ai-disclosure-igf-awards-vg-chat-2000755514) over AI-assisted programming, and many people call GTA VI [the last pre-generative AI blockbuster](https://gamingbolt.com/gta-6-is-the-last-pre-ai-blockbuster-video-game-of-its-kind-says-former-take-two-ceo). The author concludes: "It feels like another inflection point to me."

## Is Fable 5.2 an inflection point too?

The author is still deciding whether Fable 5.2 is a new inflection point or just another incremental improvement. He says he is "getting *so much* done" with it, and that its taste almost exactly matches his own. He has been working through gnarly problems he had been thinking about, or procrastinating on, for several years.

The release notes behind this show a lot of change in a short time. [Datasette 1.0a42](https://docs.datasette.io/en/latest/changelog.html#a42-2026-11-08), [1.0a43](https://docs.datasette.io/en/latest/changelog.html#a43-2026-11-15) and [1.0a44](https://docs.datasette.io/en/latest/changelog.html#a44-2026-11-22), plus [LLM 0.37](https://llm.datasette.io/en/stable/changelog.html#v0-37), [0.37.1](https://llm.datasette.io/en/stable/changelog.html#v0-37-1), [0.37.2](https://llm.datasette.io/en/stable/changelog.html#v0-37-2), [0.37.3](https://llm.datasette.io/en/stable/changelog.html#v0-37-3) and [0.38](https://llm.datasette.io/en/stable/changelog.html#v0-38), all landed in the last three weeks, representing a flood of fixes, features and improvements.

### Describing software as the interface
If this is an inflection point, the author says the key feature is:

> *if you can imagine and then clearly describe a piece of software, Fable can build it*

He calls that a wild thing to say, but says it matches his experience over the past few weeks. He concludes that software development has transformed beyond recognition in the last year, and that he does not expect to go back to typing most of his code by hand.

## More recent articles
The post ends with four more recent posts from the author's blog. They are navigation rather than part of the argument:

- [Code-driven AI illustrations are more useful than images from dedicated image models](https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations/) - 28th November 2026
- [Ladybird's first alpha release](https://simonwillison.net/2026/Nov/23/ladybird/) - 23rd November 2026
- [Running the full server-side Datasette Python app in the browser with service workers and Pyodide](https://simonwillison.net/2026/Nov/17/datasette-lite/) - 17th November 2026
- [Locating the source of a mysterious beep with Claude](https://simonwillison.net/2026/Nov/9/mysterious-beeps/) - 9th November 2026

> 🔎 Added context: Pyodide is a build of Python that runs in the browser through WebAssembly, which is what lets the Datasette app run client-side in the linked post.

## 🧠 Mental models
### Fable class as the baseline
**The model:** A frontier model is judged by whether it proactively solves a whole problem from a goal and a set of tools, not by whether it answers one question well. The author now expects this from any frontier model, so Fable class is the bar rather than the exception.
**How to apply:** When assessing a new model, give it a concrete goal and realistic tools, then compare its result with the Fable-class bar rather than with earlier chat answers.

### Give it a goal, give it the right tools
**The model:** Capability shows when the model has a goal and the means to act on it. In the beep example, the microphones were the tools that made triangulation possible.
**How to apply:** State the outcome, expose the instruments, APIs or build tools it needs, and let it iterate until it can show a result.

### Pair a quality bar with a way to test it
**The model:** A short, vague quality bar such as "make it a LOT more fun" drove large improvements once the model could playtest its own game for 12 hours and rebalance it.
**How to apply:** Give the model a way to observe its own output, so it can measure its progress against the quality goal rather than guessing.

## 🔑 Key takeaways
- Opus 4.5, released in November 2025, was the first model the author used with Claude Code where the default result was generally right, which made Claude Code his daily driver.
- In the same month, the GPT-5.1 family made OpenAI's Codex agent reliably useful for many of his coding tasks, and by January he was using these tools for real work.
- Fable-class models act proactively: to fix a Safari display glitch, Fable built its own screenshot mechanism and a CORS-enabled localhost logging server.
- The author had Fable 5 for three days before US export controls effectively banned it, and it did not return until July 1st.
- Frontier models got good at 3D modeling in September and October, while the August raccoon heist test showed a game that looked right but played poorly.
- Opus 5.5 spent 12 hours playtesting and rebalancing Battledrones after one prompt, which the author takes as evidence that it understood fun.
- Clearly describing a piece of software is now enough for Fable 5.2 to build it, though the author is still unsure whether this is a new inflection point.

## 🏛️ For Kenji
This is your interpretation, not the author's. For an architect, the shift is that a clear specification may become the main input to delivery, so the scarce skill moves toward defining quality attributes, boundaries and acceptance tests that a model can be measured against. The article also describes models working in a loop with real tools and feedback, which raises a governance question: which decisions in your systems should keep a human reviewer, and how would you know a generated result is right?

## 📚 Reading plan
### From the article
- [the video](https://www.youtube.com/watch?v=9RKrSF9d2SE) — the keynote talk this post builds on.
- [Claude Opus 4.5 announcement](https://www.anthropic.com/news/claude-opus-4-5) — the source of the quoted claims about ambiguity and multi-system bugs.
- [said that it was *too dangerous* to release](https://simonwillison.net/2026/Apr/7/project-glasswing/) — the April context for Claude Mythos and its security capabilities.
- [Claude Fable is relentlessly proactive](https://simonwillison.net/2026/Jun/11/fable-is-relentlessly-proactive/) — the Safari example in full.
- [Locating the source of a mysterious beep with Claude](https://simonwillison.net/2026/Nov/9/mysterious-beeps/) — the five-microphone triangulation case.
- [Battledrones v4 "the fun update"](https://simonwillison.net/2026/Oct/20/battledrones/#v4-the-fun-update) — the 12-hour playtest in detail.
- [Datasette 1.0a44 changelog](https://docs.datasette.io/en/latest/changelog.html#a44-2026-11-22) — the most recent of the release notes behind the Fable 5.2 claim.

### To go further
- Export controls on AI models — why governments restrict model access, and what that means for teams that depend on one vendor.
- Verification cost of AI-generated code — how much review and testing it takes before generated code actually saves time.
- Generating 3D output with Blender and Three.js — how agents produce 3D scenes and how their output can be checked.

## Concepts
- [AI agent](/concepts/ai-ml/ai-agent.md)
- [Large language model and foundation model](/concepts/ai-ml/large-language-model.md)
- [Software engineering](/concepts/software-engineering/software-engineering.md)
