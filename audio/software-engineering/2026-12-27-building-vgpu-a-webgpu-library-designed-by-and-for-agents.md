---
type: Narration
title: Building vgpu, a WebGPU library designed by and for agents
description: Audio episode (about 8 minutes) on the note "Building vgpu, a WebGPU library designed by and for agents".
narrates: /notes/software-engineering/2026-12-27-building-vgpu-a-webgpu-library-designed-by-and-for-agents.md
lang: en
order: 3
est_minutes: 8
style: dialogue
notion_url: https://app.notion.com/p/443baf74172d81168b58cfae5f5168f2
---
A: {Upbeat, curious, leaning in} Here's a puzzle to start. Can a coding agent tell when a graphics program is wrong? <short pause> One shader can compile, run, and still draw the wrong picture.

B: {Calm, confident explanation with natural pauses} Right, and nothing in the build or the runtime complains. The article is "Building vgpu, a WebGPU library designed by and for agents," from Vercel, by Matias Gonzalez Fernandez and Amelia Charles. WebGPU is the browser API for programming the graphics chip. <short pause> For an architect, the useful part is the design choice behind it.

A: {Curious, a little skeptical} Why should someone who designs systems care about a graphics library?

B: {Warm, patient} Because it's a case study in designing for an agent, not a person. The names, the explicit inputs, and the docs shipped with each version decide whether the agent can use the system correctly.

A: {Eager, leaning in} Okay, so what's the big idea?

B: {Calm, confident explanation with natural pauses} First, a quick detour. An AI agent is a language model that picks its own steps, using tools, toward a goal. Shaders are small programs that run on the graphics processing unit, or GPU, and decide the colour of each pixel. The thesis is simple: coding agents can only fix shader mistakes they can observe. So vgpu lets an agent render a shader, read back its pixel values, and test them.

A: {Thoughtful, restating} So the agent checks its own work, instead of waiting for someone's screenshot. <short pause> Got it.

B: {Calm, explanatory} Exactly. Before vgpu, a Vercel engineer ran each shader version locally, took a screenshot, and sent it back with notes. If the thesis holds, agents can check visual work themselves, even in sandboxes with no GPU.

A: {Curious, leaning in} Walk me through the first idea. How do you test an image?

B: {Calm, confident explanation with natural pauses} Software testing means running code under controlled conditions to find defects and build confidence it meets its requirements. Here, you render the image headless, meaning with no window, so it can run in a continuous integration job, the automatic checks that run on every change. Then you read the pixels back from the GPU into an array. Once they're numbers, a normal assertion can check them. Now a visual bug becomes a failing number.

A: {Surprised, half laughing} Wait, a failing number for a picture?

B: {Amused, relaxed} <chuckles> Yep. Their example is a gradient, where red and green come from position and blue is fixed at 0.5. Half of 255 is 127.5, which rounds to 128. So the test checks that the first pixel's blue value is within one of 128. |Mm-hmm.|

A: {Curious} And if someone changes blue?

B: {Calm, confident} The article tries blue at 0.8. The shader is still valid, but the assertion fails. <short pause> That's the whole point: a valid shader can still be wrong.

A: {Thoughtful} Okay, and the second idea is about inputs, right?

B: {Calm, explanatory} Right. The first version fed time and screen size to shaders automatically. That saved setup code, but understanding a shader meant knowing what the library had quietly supplied. Quick detour: a uniform is a read-only value the application sets and every shader run can read.

A: {Curious, leaning in} So what broke in practice?

B: {Calm} Quick detour: context engineering is designing everything a model sees on each call, so it has what it needs inside a finite window. In long sessions, earlier conversation gets compacted into a summary. Agents then redeclared uniforms the library already supplied, which caused compile errors.

A: {Thoughtful, restating} So the summary dropped the fact that the library already supplied time.

B: {Calm, confident explanation with natural pauses} Exactly. So the team settled on shaders declaring their own inputs. Here, a declaration named Params holds a field called time, and the application sets that field to one. The declaration stays in the shader file, so a reviewer sees every input in one place. |Right.|

A: {Curious} And the third idea is docs, right?

B: {Calm, explanatory} Yes, and it's API design. Quick detour: an API, or application programming interface, is the contract that software parts use to talk to each other. Designing one means choosing its operations, data formats, errors and versions. The docs ship inside the npm package, the JavaScript package manager. So an agent can search the bundled docs and read the reference for the installed version, even offline.

A: {Curious} Why not trust the agent's memory of the library?

B: {Calm} Because the API changes, and memory goes stale. So the team asked whether agents would actually find the docs. That's model evaluation: measuring how a model behaves on tasks it hasn't seen, with metrics chosen for the job. For generative AI, the metrics are often benchmarks or judges. This team used something simpler, a realistic task, and watched what agents did.

A: {Curious} What was the task?

B: {Calm, explanatory} The setup was a Next.js page with an animated aurora background, and rendering code the team had left unoptimised on purpose. The task was to get it ready to merge and write the pull request description. It didn't mention the shipping checklist, which tells agents to validate shaders, measure performance, and record the numbers. |Yeah.|

A: {Surprised} So the checklist was there, but nobody pointed to it?

B: {Calm, measured} Right. Only one of the two first runs found it. So the team moved the checklist command into Getting Started, put it on its own line, removed a version number, and shortened the reminder. By the final trial, both agents found the checklist, and one measured performance. |Hmm.|

A: {Skeptical, measured} So the fix worked?

B: {Calm, careful} Be careful with that. It was two or three runs per step, across different models. So it shows a direction of change, not a measured rate. A few runs like this are a starting point, not proof.

A: {Thoughtful, leaning in} Where does this show up in a system an architect designs?

B: {Calm, explanatory} Anywhere an agent works against code you own. The note's three moves carry over. Give every input a name and a source. Turn results into numbers a test can assert on. And ship docs with the exact version, so the agent reads what's installed, not what it remembers.

A: {Serious, cautious} What are the traps, then?

B: {Calm} The big one is implicit inputs. The library injects values without the shader declaring them. It saves setup code, but it breaks after compaction. |Right.| The fix is simple: declare every input, and supply each value with a matching name.

A: {Thoughtful} And the other trade-off?

B: {Calm, explanatory} An API closer to raw WebGPU made inputs clear, but left a lot of setup code to review, even for simple effects. And when a whole scene is wrong, debug it one stage at a time. The team drew light paths before adding glass, shading, and bloom, a glow effect.

A: {Calm, summarizing} <long pause> Quick recap. Vercel built vgpu so agents can render shaders, read pixels back, and test them. The API makes inputs explicit and ships docs with the package. And small agent evals showed that where the command sits in the help text changed whether agents found the checklist.

B: {Warm, unhurried} Good summary.

A: {Slow, thoughtful} Two questions to carry into your next design review, with no answers from me. <short pause> First, what would a known-answer check look like for one of your architecture decisions? <short pause> Second, could an agent run that check without asking you for help?
