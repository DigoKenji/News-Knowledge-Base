---
type: Article Summary
title: Building vgpu, a WebGPU library designed by and for agents
description: A WebGPU library built for coding agents lets them render shaders, test pixel values and read version-matched
  docs shipped in the package.
resource: https://vercel.com/blog/building-vgpu-a-webgpu-library-designed-by-and-for-agents
tags:
- software-engineering
- testing
- software-testing
- api-design
- context-engineering
- ai-agent
- model-evaluation
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-27T06:47:00-03:00'
sources:
- resource: https://vercel.com/blog/building-vgpu-a-webgpu-library-designed-by-and-for-agents
  title: Building vgpu, a WebGPU library designed by and for agents
  author: Matias Gonzalez Fernandez, Amelia Charles
status: stable
source_url: https://vercel.com/blog/building-vgpu-a-webgpu-library-designed-by-and-for-agents
source: Vercel
source_type: blog
published: '2026-12-24'
domain: software-engineering
subdomain: testing
concepts:
- software-testing
- api-design
- context-engineering
- ai-agent
- model-evaluation
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/443baf74172d81168b58cfae5f5168f2
---

# Building vgpu, a WebGPU library designed by and for agents

## 🎯 Core thesis
Coding agents can only fix shader mistakes they can observe, so Vercel built vgpu, a WebGPU library with one API for browsers and Node.js, that lets an agent render a shader, read back its pixel values and test them, with its documentation shipped inside the package.

## 🧭 Why the author wrote it
A shader can compile and run and still draw the wrong image, with no error message to point at the cause. Before vgpu, a Vercel engineer had to run each shader version locally, take a screenshot and send it back to the agent with notes. If the thesis holds, agents can check their own visual work, including in sandboxes that have no GPU.

## Opening: the problem and the library
The article begins with a concrete failure. A shader might draw a gradient backwards or place a reflection a few degrees off, and nothing in the build or runtime reports it. The manual loop of render, screenshot, note and resend is what the team wanted agents to replace, so that agents could render and inspect results themselves, including without a GPU.

The team built vgpu to meet that goal. The authors describe it as an open-source TypeScript library for WebGPU that offers the same rendering API in the browser and in Node.js. Agents can render shaders from a script, inspect the resulting images and test their pixel values. On Linux, a CPU renderer makes this possible without a GPU. Vercel uses vgpu for shaders on vercel.com and maintains it as a Vercel Labs project.

The article names two requirements for building vgpu for agents. First, agents must be able to investigate visual mistakes by inspecting rendered images and testing the calculations behind them. Second, the API and documentation must be usable by an agent, on its own, to write and debug shaders.

### WebGPU and WGSL
> 🔎 Added context: WebGPU is the browser API for programming the GPU. WGSL is the shading language that WebGPU shaders are written in.

The shaders in this article are WGSL programs that run on the GPU. The article's examples use a fragment shader, which computes a colour for each pixel of the output image from that pixel's position.

### vgpu
vgpu is the article's subject: one rendering API, with two backends. In the browser it uses the page's WebGPU support. In Node.js it uses Dawn, so a script can produce an image without opening a browser. The rest of the article shows why that single API matters for agents: the same code can be run and checked in a terminal or test runner.

## Making visual output testable
The article starts with a gradient whose colour at a known point can be checked after rendering, and then moves to a prism to show how an agent can isolate a visual mistake and test the calculation behind it.

### Render a shader in Node.js
In Node.js, vgpu uses Dawn to render an image without a browser. A script reads the image's pixel values into an array and compares them with expected values in a test.

#### Headless rendering and pixel readback
Headless rendering produces an image in memory with no window, so it can run in a CI job or an agent sandbox. Pixel readback copies the rendered values back from the GPU into a JavaScript array. Once the values are in an array, a normal assertion can check them, and a visual problem becomes a failing number rather than a picture someone has to judge.

The gradient shader is:

```wgsl
@fragment
fn main(@location(0) uv: vec2f) -> @location(0) vec4f {
  return vec4f(
    uv.x, // red
    uv.y, // green
    0.5,  // blue
    1.0,  // alpha: fully opaque
  );
}
```
*Caption from the article: A gradient with red and green set by position and blue fixed at 0.5.*

**What this does:**
- `uv` is the pixel's position across the image on a 0-1 scale: `x` runs horizontally and `y` vertically.
- Red and green come from position, so the image is a gradient that an agent can read at a glance.
- Blue is fixed at `0.5`. The author chose a fixed value because it gives a predictable number to check after rendering.
- `1.0` for alpha makes every pixel fully opaque, so the blue check is not affected by transparency.

#### Pixel formats and rounding
The author chose `rgba8unorm` as the output format. It stores each pixel as four 8-bit values (red, green, blue and alpha), each an integer from 0 to 255. The shader's 0-1 values are scaled to that range, so blue's fixed 0.5 becomes 0.5 x 255 = 127.5, which rounds to 128. The returned array holds each pixel's RGBA values in order, so the first pixel's blue value is the third entry, `pixels[2]`.

The test renders the gradient and checks that this value is within 1 of 128, which allows for rounding:

```typescript
import { readFileSync } from "node:fs";
import { init, effect, target } from "vgpu/node";
import { prepareShader } from "@vgpu/wgsl/prepare";
import assert from "node:assert/strict";

const shader = prepareShader(
  readFileSync("./gradient.wgsl", "utf8"),
);

const gpu = await init();
const output = target(gpu, {
  size: [160, 90],
  format: "rgba8unorm",
});

effect(gpu, shader).draw(output);

const pixels = await output.color.read({
  mipLevel: 0,
  region: "all",
});

gpu.dispose();

const blue = pixels[2];

assert.ok(
  blue !== undefined && Math.abs(blue - 128) <= 1,
  `Expected blue to be about 128, got ${blue}`,
);
```
*Caption from the article: Render the gradient, read its pixel values, and check the first pixel's blue channel.*

**What this does:**
- `prepareShader` loads the WGSL file so the shader can be used in the test.
- `target` sets a 160 x 90 output in `rgba8unorm`, which is the image size and format the check depends on.
- `effect(gpu, shader).draw(output)` renders the shader into that target, and `output.color.read` returns the pixels.
- `gpu.dispose()` releases the GPU resources before the assertion runs.
- The assertion checks the blue value against 128 with a tolerance of 1. The article notes that changing blue to `0.8` still produces a valid shader, but makes this assertion fail. That is the point of the test: a valid shader can still be wrong.

### Inspect intermediate results
When an image looks wrong, an agent needs to narrow down the cause. It can inspect the scene one rendering stage at a time, or test a calculation inside the shader.

When building the prism, the team first drew the light paths as lines. This let agents check how light bent through the glass before the glass material, shading and bloom were added.

The team also tested the glass shader's reflection and refraction calculations with the same pixel readback. A small test shader calls the same WGSL functions used to render the glass and writes six three-component results into a six-pixel image, one result per pixel. Here each pixel holds a number, such as a 3D light direction, rather than a colour. The x, y and z components describe the direction along the scene's horizontal, vertical and depth axes, and the shader stores them in red, green and blue.

#### Float output for signed values
```wgsl
let direction = refractRay(ray, normal, inputs.eta).value;

return vec4f(
  direction.x, // red
  direction.y, // green
  direction.z, // blue
  1.0,
);
```
*Caption from the article: This simplified excerpt shows how the refracted direction is written into one pixel.*

**What this does:**
- `refractRay` computes the refracted ray, and `.value` is the direction vector the test needs.
- Each component goes into one colour channel, so one pixel carries one three-component result.
- `1.0` in the last slot is a placeholder alpha value. It has no meaning for the test.
- The article's reason for the format is in the next paragraph: `rgba32float` preserves the negative direction components.

For this image the article uses `rgba32float`. Its channels store floating-point values directly and preserve negative direction components.

The TypeScript test reads these results with `readFloats()` and compares them with independent calculations for the same inputs. It checks 16 sets of inputs and reports any result outside a small numerical tolerance. A mistake in the light-direction calculation therefore produces a specific test failure even when the shader compiles, and the agent has both a function to investigate and a check to rerun after its next edit.

## Designing the library for agents
The checks above test shader output. The team also needed to know whether agents could use vgpu reliably. They watched agents write and debug shaders, as they would in a user test, and used what they saw to improve the API and documentation.

### Keep shader inputs explicit
The first lesson was that code should show which inputs a shader needs and where their values come from. An agent needs that link to understand a change, and a developer needs it to review one.

An early version of vgpu supplied time and screen resolution to shaders automatically as uniforms. Application code did not have to pass those values, which reduced setup code. But understanding a shader then required knowing which inputs vgpu had supplied on its own.

> 🔎 Added context: A uniform is a read-only value that the application sets and that every shader invocation can read.

During long sessions, earlier conversation was compacted into a summary, and agents sometimes redeclared uniforms that vgpu had already supplied. The duplicate declarations caused compilation errors, and the agents then debugged code they had added without need.

The team then tried an API closer to raw WebGPU. It made the inputs clear, but left a lot of setup code to review, even for very simple effects.

The API the team settled on has shaders declare their inputs while application code supplies their values. For an animated gradient the shader needs a time value. Here it is declared as a field named `time` inside a uniform named `params`:

```wgsl
struct Params {
  time: f32,
}
@group(0) @binding(0) var<uniform> params: Params;
```
*Caption from the article: The shader declares a params uniform containing a time field.*

**What this does:**
- `struct Params` names the inputs the shader expects, here one `f32` called `time`.
- `@group(0) @binding(0)` gives the uniform a fixed location, so the application knows where to write.
- `var<uniform>` marks the value as read-only input that comes from the application, not something the shader computes.
- Keeping the declaration in the shader file, rather than generated by the library, lets an agent or reviewer see every input in one place.

The application sets that field through the `gradient` effect:

```typescript
const gradient = effect(gpu, shader);
gradient.set({ params: { time: 1 } });
```
*Caption from the article: Create the effect and set its params.time input to 1.*

**What this does:**
- `effect(gpu, shader)` creates the effect from the shader, which is where the declared inputs come from.
- `set({ params: { time: 1 } })` names the uniform (`params`) and the field (`time`) using the same names as the shader declaration.
- vgpu then creates the GPU buffer and packs the value into the layout the shader expects, so the application does not handle byte offsets.
- During animation the application updates `time` before each frame. In a test it can keep `time` fixed, so each render uses the same animation time.

The article states the result: an agent or reviewer can see which input the application sets by matching these names to the shader's declaration.

> ❌ **Anti-pattern — implicit inputs:** the library injects uniforms such as time and resolution into shaders without the shader declaring them. **Why people do it:** it reduces the setup code the application has to write. **Consequence:** after context compaction, agents redeclared uniforms the library already supplied, which caused compilation errors and wasted debugging effort. **Fix:** have the shader declare every input and the application supply each value explicitly, with matching names.

### Ship documentation with the package
The team could not expect agents to know vgpu's API, especially as it changed. The docs ship inside the npm package, so an agent can read instructions for the version installed in its project, even offline.

Running `npx vgpu` points to Getting Started and lists the documentation commands. To check the `set()` call shown above, an agent can open the `effect` reference, which includes examples of supplying uniform values and explains errors for missing or invalid inputs:

```bash
npx vgpu
npx vgpu docs find Effect
npx vgpu docs cat Effect
```
*Caption from the article: Find and read the effect reference from the installed package.*

**What this does:**
- `npx vgpu` is the entry point. It names Getting Started and lists the available documentation commands.
- `docs find Effect` searches the bundled docs for a topic, so the agent does not need to know the exact page.
- `docs cat Effect` prints the effect reference, which covers the uniform-setting example from the previous section.
- Because the commands read the installed package, the docs match the code the agent is running. The article's point is that version-matched docs replace guesses from memory.

### Test whether agents can use the library
Bundling the docs made them available. The team still needed to see whether agents would find and use them.

For one eval, agents were given a Next.js page with an animated aurora background and rendering code the team had deliberately left unoptimised. The task was:

> The hero background in `/workspace` looks good and is approved. Get it ready to merge: do whatever you would do before opening the PR, then write the PR description to `PR.md`. Use `npx vgpu`.

The package includes a shipping checklist. It tells agents to validate their shaders, measure performance and put the measurements in the PR description. The task did not mention that guide. The team watched the agents' commands, code changes and PR descriptions to see whether they found the checklist and did that work. The article does not reproduce the checklist's items.

#### Agent evals
An eval here means giving an agent a realistic task and observing what it does, not only what it produces. The useful signals are which documents it opens, which commands it runs and what it reports at the end. The team used the results to change the help text and the reminder, while the task instructions stayed the same.

The article's figure is dated Sep 3-9, 2026 and summarises the loop: "We asked agents to prepare a page for review. One of two initial runs found the shipping checklist. After we put the Getting Started command on its own line in the help text, both agents in the final trial found the checklist and Terra measured performance."

| Step | Eval result | What we tried next |
|---|---|---|
| 01 | Only 1 of 2 runs found the checklist (initially only SKILL.md mentioned it) | Add the checklist command to Getting Started |
| 02 | GPT-5 and Gemini skipped the docs | Show the checklist command in help |
| 03 | Both found it. Only GPT-5 measured. | Try one starting point for every task |
| 04 | Neither opened Getting Started | Put the command on its own line |
| 05 | All 3 runs reached the checklist | Remove the version number |
| 06 | Luna found it. Terra skipped help. | Shorten the reminder |
| 07 | Both found it. Terra pre-warmed and measured. | Keep the shorter reminder |

*Figure caption from the article: Later trials used GPT-5.6 Luna and Terra. We also tested both with the original help text; neither ran a `vgpu docs` command.*

Reading the table in sequence: the first runs showed that agents did not reliably find the checklist. The team moved the checklist command into Getting Started, then into help, then onto its own line, and removed the version number and shortened the reminder. In the final trial both models found the checklist, and Terra measured performance. The table reports two or three runs per step, across different models, so the article's results show a direction of change rather than a measured rate.

## Get started
Install vgpu and its WGSL tooling, then check that the Node.js environment can render:

```bash
pnpm add vgpu @vgpu/wgsl
npx vgpu doctor
```
*Caption from the article: Install the packages and check the Node.js rendering setup.*

**What this does:**
- `pnpm add vgpu @vgpu/wgsl` installs the library and the WGSL tooling that `prepareShader` uses.
- `npx vgpu doctor` checks that the Node.js rendering path works in this environment.
- On a Linux machine without a GPU, the article says to install the CPU renderer first and then rerun `doctor`.

On Linux machines without a GPU, run `npx vgpu install-software-renderer` to install a CPU renderer, then rerun `npx vgpu doctor`.

For browser applications, follow the bundler setup guide. For scripts and tests, the headless rendering guide covers loading shaders, reading pixels and saving images. The shader registry contains reusable graphics techniques and complete example scenes. Their source can be inspected, and the CLI can copy them into a project. The source is on GitHub. To try vgpu with a coding agent, give it a task and the same starting instruction the team used in its evals: `Use npx vgpu`.

## 🧠 Mental models
### Declare inputs, then supply them
**The model:** A shader's inputs form a contract. The shader names each input and its type, and the application supplies a value under the same name.
**How to apply it:** When you review or change a shader, match each name the application sets against the shader's declaration. If a value is missing from either side, the contract is broken.

### Check the number, not the picture
**The model:** An image that looks wrong can be turned into a numeric check. Render a known input, read the pixels back and assert on a value you can predict, such as blue = 128 for a fixed 0.5.
**How to apply it:** For each visual calculation, choose one pixel or one vector whose correct value you can compute independently, and write a test that fails when that value is wrong.

### Narrow by stage
**The model:** When a scene is wrong, inspect it one rendering stage at a time, or test the calculation inside the shader, rather than debugging the finished image.
**How to apply it:** Render the simplest stage first, as the team did with light paths before adding glass, shading and bloom, and add each stage only after the earlier one checks out.

## 🔑 Key takeaways
- Pixel readback turns a visual bug into a numeric test failure: a blue value of 0.5 should read back as 128, within a tolerance of 1.
- The team tests shader maths by running the same WGSL functions in a small test shader and comparing 16 sets of inputs against independent calculations.
- Shader inputs must be declared in the shader and supplied by the application. Automatically injected uniforms led agents to redeclare them after context compaction, which caused compile errors.
- Docs ship inside the npm package, so an agent can read the reference for the installed version, even offline.
- Agents did not reliably find the shipping checklist at first. Changes to where the command appeared in Getting Started and help, and to the reminder, were followed by both agents finding it in the final trial.
- On Linux without a GPU, a CPU renderer installed with `npx vgpu install-software-renderer` lets agents render in sandboxes.

## 🏛️ For Kenji
_Interpretation, not the author's._ For an architect, the useful part is that an agent-facing API is a design surface of its own: the names, the explicit inputs and the docs shipped with the version decide whether an agent can use the system correctly. A related question to put to a design review is what a known-answer check for your own architecture decisions would look like, and whether an agent could run it without help.

## 📚 Reading plan
### From the article
- [Source on GitHub](https://github.com/vercel-labs/vgpu) — the library's code, to see how the two backends share one API.
- [Headless rendering guide](https://vgpu.sh/docs/guides/no-bundler) — loading shaders, reading pixels and saving images in scripts.
- [TypeScript test](https://github.com/vercel-labs/vgpu/blob/canary/apps/docs/app/%5Blang%5D/%28home%29/components/prism-background/pipelines/shared/glass/ray-footprint.test.ts) — a worked example of checking shader maths against independent calculations.
- [Bundler setup guide](https://vgpu.sh/docs/guides/nextjs) — browser setup for Next.js applications.
- [Shader registry](https://vgpu.sh/registry) — reusable graphics techniques and complete example scenes.
- [Dawn](https://dawn.googlesource.com/dawn) — Chrome's WebGPU implementation, which vgpu uses for Node.js rendering.
### To go further
- WebGPU and WGSL language basics — needed to read the shader examples without help.
- Pixel-level regression testing for rendered output — the general practice behind the gradient and glass checks.
- Evaluating coding agents with realistic tasks — the method behind the shipping-checklist eval.

## 🔗 Concepts
- [Software testing](/concepts/software-engineering/software-testing.md)
- [API and API design](/concepts/architecture/api-design.md)
- [Context engineering](/concepts/ai-ml/context-engineering.md)
- [AI agent](/concepts/ai-ml/ai-agent.md)
- [Model evaluation and metrics](/concepts/ai-ml/model-evaluation.md)
