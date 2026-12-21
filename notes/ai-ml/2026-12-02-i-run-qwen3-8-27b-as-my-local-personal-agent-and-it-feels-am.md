---
type: Article Summary
title: I Run Qwen3.8–27B as My Local Personal Agent — And It Feels Amazing
description: A local 27B model under a memory-keeping agent harness can handle most daily work privately and at near-zero
  marginal cost.
resource: https://medium.com/@axdliu/i-run-qwen3-8-27b-as-my-local-personal-agent-and-it-feels-amazing-ddadf3179c9e
tags:
- ai-ml
- agent-harness
- agent-memory
- ai-agent
- hallucination
- human-in-the-loop
- inference-tradeoffs
- kv-cache
- quantization
- transformer
- large-language-model
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-02T06:47:00-03:00'
sources:
- resource: https://medium.com/@axdliu/i-run-qwen3-8-27b-as-my-local-personal-agent-and-it-feels-amazing-ddadf3179c9e
  title: I Run Qwen3.8–27B as My Local Personal Agent — And It Feels Amazing
  author: Arnold Liu
status: stable
source_url: https://medium.com/@axdliu/i-run-qwen3-8-27b-as-my-local-personal-agent-and-it-feels-amazing-ddadf3179c9e
source: Medium save
source_type: medium
published: '2026-08-17'
domain: ai-ml
concepts:
- agent-harness
- agent-memory
- ai-agent
- hallucination
- human-in-the-loop
- inference-tradeoffs
- kv-cache
- quantization
- transformer
- large-language-model
- local-inference
- linear-attention
- model-serving
selected_by: saved-backlog
content: member-session
complete: 'yes'
notion_url: https://app.notion.com/p/42abaf74172d81bc8a93e46bb5c33129
---

## 🎯 Core thesis
A local 27B model (Qwen3.8–27B, 4-bit quantized) running under a stateful [agent harness](/concepts/ai-ml/agent-harness.md) is good enough to act as a trustworthy personal agent for daily work, so routine tasks no longer need paid cloud API calls.

## 🧭 Why the author wrote it
The author kept paying for cloud API calls for routine work such as summaries, refactors, action items and drafted replies, roughly \$40 to \$120 a month and about \$720 a year, and he was uneasy sending private product and customer material to third parties. If the thesis holds, a high-memory machine he already owned can handle most daily work for near-zero marginal cost and without the data leaving the device.

## Introduction
The article opens by saying that Qwen3.8–27B is the first local model the author trusts as a personal agent for real work, not a toy like earlier local models. The claim rests on two weeks of daily use. The article has no heading for this preamble, so it is labelled here.

## Why I Stopped Reaching for the Cloud API

### Local inference
Local inference means the model runs on hardware you control, so each prompt is processed on your machine instead of on a provider's servers. The author's daily tasks (summarize, refactor, extract action items, draft a reply) are "not rocket science", and he says the local model matches cloud quality for them, roughly. Once the hardware is paid for, each extra query costs only electricity, which the author describes as "zero marginal cost". He argues the economics flip "when the local model is good enough for 80% of daily tasks", and he suggests this holds for a solo builder or a small team.

> 🔎 Added context: "Zero marginal cost" means the cost of one more query is close to nothing, because the fixed cost of the hardware is already spent.

### Data privacy
The author works with early-stage product docs, customer notes and internal code, and does not want to send that to a third-party API just to get a summary. With a local model the data never leaves the machine, so there is no retention policy to read and no enterprise plan to negotiate. He calls privacy the "bigger win", ahead of cost. The point is about where data goes, not only about how much it costs to process it.

## The Setup: Mac Studio M4 Max + Ollama + Letta

### Unified memory
The author is not running a datacenter. He runs a Mac Studio with an Apple M4 Max and 128GB of unified memory, with no discrete GPU and no CUDA. The GPU cores and the CPU share one memory pool, and the author says this "matters a lot for a 27B model". On this machine the weights, long context, embeddings and Letta's memory machinery can all coexist with headroom.

> 🔎 Added context: On a separate-VRAM card, the model weights have to fit in the card's own memory, which is usually much smaller than system RAM. A shared pool removes that split.

### Ollama
The stack is a short list: Ollama for local [model serving](/concepts/ai-ml/model-serving.md) (Qwen3.8–27B, quantized), Letta as the personal-agent harness, optional MLX builds for Apple-native runtimes, and human approval on anything that writes files or runs shell commands. The author stresses what is missing: no vLLM cluster, no Kubernetes and no orchestration. The setup is "a model on the machine, and an agent layer that remembers who I am".

> 🔎 Added context: Ollama is an open-source tool that downloads and serves local models behind a simple API, so other tools can call them.

## What 27B Actually Costs in Memory
The author gives rough weight sizes for a 27B parameter model:

| Format | Approx. weight size | Author's note |
|---|---|---|
| BF16 / FP16 | ~56GB | Possible on 128GB unified memory, but wasteful for daily agent use |
| Q8 | ~28GB | Not stated |
| Q5_K_M | ~18–20GB | Not stated |
| Q4_K_M | ~17GB | The author's daily driver |
| Q3_K_M | ~14GB | Usable, but the quality drop is more obvious |

### Quantization
[Quantization](/concepts/ai-ml/quantization.md) stores the weights in lower-precision numbers, such as 4-bit instead of 16-bit, to shrink memory use. The author runs a 4-bit-class quant because it is the sweet spot: the quality drop from full precision is small for practical tasks, and memory fits easily on the M4 Max with room for context. Lower bit widths shrink the file further but make quality loss more visible, as the Q3 row shows. The article also says the cost is real: at 4-bit the author sometimes sees small logic slips, so he double-checks high-stakes output.

For other hardware, the author says Q4_K_M is still the common sweet spot on a 24GB NVIDIA card, but the [KV cache](/concepts/ai-ml/kv-cache.md) must be watched closely. On a 16GB machine, expect shorter context or a heavier quant compromise. He concludes that 27B "is not for every machine".

> 🔎 Added context: The names such as Q4_K_M are common labels for quantization formats in local model tooling; the article does not explain the naming.

## Long Context That Does Not Choke
The author says this part surprised him most.

### Hybrid attention
Qwen3.8 uses a hybrid attention design. Most layers are Gated DeltaNet (linear attention), and a smaller set are full attention. The official model card, as cited by the author, describes a 3:1 split across 64 layers. The author credits this design for a 27B dense model that carries a native context of 262K tokens without a normal-sized KV cache. The article does not give the exact cache size it avoids.

> 🔎 Added context: Full attention compares every token with every other token, so its cost grows quickly with length. Linear attention keeps a fixed-size running state, so its cost grows about linearly with length.

### KV cache
The KV cache stores the attention keys and values already computed for earlier tokens, so they are not recomputed at each step. The author's warning about the 24GB NVIDIA card, to "watch KV cache carefully", shows that usable context depends on the cache as well as on the weights. This is why a model that fits in memory can still run short of room for long prompts.

### Hallucination
The author pasted a 40-page PDF transcript into context, and the model still tracked what was said on page 3 when asked about page 38. In a test on a product spec of about 28K tokens, he asked it to find contradictions between the early architecture section and the later API section. It found two, both real, and both the author had missed. He contrasts this with older local models, which "would hallucinate, lose the thread, or give a vague summary". The evidence is the author's own tests, not a benchmark.

## Letta: Why the Model Alone Is Not Enough
The author runs Qwen3.8–27B under Letta, not as a naked chat loop. A strong local model, he says, is half the story; a personal agent also needs memory that survives across days.

> ❌ **Anti-pattern — Naked chat loop:** Running the model as a bare chat loop with no memory layer or tools around it. **Why people do it:** It is the simplest setup to start with, a model and a chat window (🔎 interpretation; the article does not say why people do it). **Consequence:** The model forgets you between sessions; the author calls it "a very good local chatbot" rather than a personal agent. **Fix:** Put an agent harness with persistent memory in front of the model, as the author does with Letta.

### Agent harness (Letta)
An agent harness is the software around a language model that turns it into an agent: it builds the context, exposes tools, runs the loop and enforces rules. Letta is an open-source harness for stateful, long-lived agents, and it grew out of the MemGPT line of work. In Letta the agent manages its own context, keeps durable memory and can improve over time instead of forgetting the user each session. The author uses Letta with a local backend, so agent state stays on his machine and no cloud account is needed for the local path. He points Letta at Ollama as the model provider with `connect ollama`, so inference stays local.

### Agent memory
[Agent memory](/concepts/ai-ml/agent-memory.md) is information an agent keeps outside the model and retrieves in later steps or sessions. In Letta the author uses memory blocks and MemFS, which is git-backed memory the agent can read and edit, so preferences and project facts persist. He also uses dreaming, or sleep-time reflection, which runs background passes that consolidate recent conversations into cleaner memory without his input each turn. The effect he reports after a week is that the agent remembers how he likes commits written, which repos matter this month, and what he decided last Tuesday.

> ❌ **Anti-pattern — Junk in memory:** Dumping everything into memory blocks without curation. **Why people do it:** Saving more feels safer than deciding what matters (🔎 interpretation). **Consequence:** The agent "will faithfully remember junk", so later answers inherit bad or stale facts. **Fix:** Audit memory regularly and write deliberate notes, using `/doctor`-style audits and deliberate `/remember` notes as the author does.

## Tool-Calling Still Matters
Qwen3.8–27B supports function calling in the format Ollama and agent frameworks expect. Through Letta the author exposes four tools:

- `read_file(path)` — read a local file
- `write_file(path, content)` — write or overwrite
- `run_shell(cmd)` — execute a shell command, return stdout
- `web_search(query)` — only works when internet is back

The model picks the right tool almost every time. When asked "check what changed in the config file since yesterday", it calls `git diff`, reads the output and explains the change.

### Tool calling
Tool calling lets the model request a named function with arguments, instead of only writing text. The harness runs the function and returns the result to the model, which then reasons over it. The author's example is a `git diff` followed by an explanation of the change.

> 🔎 Added context: Function calling is the generic term for this request-and-result pattern; the article uses it for the same idea.

### Human-in-the-loop
[Human-in-the-loop](/concepts/ai-ml/human-in-the-loop.md) means a designated person reviews or approves the agent's actions before they take effect. The author keeps an approval step on `write_file` and `run_shell`: the model proposes the action, he presses Enter, and then it runs. He does not want an agent deleting files or running arbitrary commands while he is getting coffee. He says this matters more than people think.

> ❌ **Anti-pattern — Autonomous execution without a gate:** Letting an agent run write and shell tools unattended. **Why people do it:** Unattended runs look faster and more convenient (🔎 interpretation; the article does not say why people do it). **Consequence:** In the author's words, "autonomous execution without a gate is how accidents happen", such as deleted files or arbitrary commands. **Fix:** Require human approval for write and shell tools, as the author does.

Tool calling is not fully reliable. The author sees malformed JSON or a strange argument in about 1 call in 10. A retry with "you returned invalid JSON, fix it" usually clears it.

## The Honest Limits
The author says he does not want to oversell the model. He lists five limits:

- **Not frontier-class on the hardest reasoning.** Tricky math proofs or complex SQL window-function puzzles stump it. Cloud frontier models still win there.
- **Quantization has a cost.** At 4-bit he sometimes sees small logic slips that would probably not happen at full precision. For coding and writing that is fine; for high-stakes analysis he double-checks.
- **Speed is not cloud-fast.** Short-context decoding on Apple Silicon is usually slower than a hot NVIDIA 4090 setup, and community reports for M-series Macs often sit in the teens of tokens per second, depending on runtime and quant. Letta tool loops and longer prompts make it slower. Batch work on hundreds of documents adds up.
- **Tool-calling is not bulletproof.** About 1 call in 10 is malformed, as described above.
- **Memory management still needs taste.** Junk in memory is remembered faithfully (see the anti-pattern above).

### Inference tradeoffs
Serving a model trades latency, throughput and cost against one another, and quantization and hardware choices move the balance. The author's trade is clear: interactive chat "still feels fine" on the local box, but he accepts slower throughput than cloud hardware. For batch processing the slowdown matters, because the time adds up across many documents. Local inference is therefore better suited to interactive, private work than to large batch jobs.

## What I Actually Use It For
Every week, Qwen3.8–27B with Letta does these things for the author:

- Summarizing long Slack threads and meeting transcripts
- Drafting replies to customer emails (he edits before sending)
- Stubbing out Python and TypeScript functions
- Reviewing git diffs and explaining what changed
- Extracting action items from notes
- Answering questions about his own documents with long context
- Carrying project preferences across days without re-explaining the setup

None of these need frontier-model reasoning. All of them used to cost API calls, and now they are free, private and sticky, in the author's words.

## The Takeaway
The author's closing advice, for anyone with a high-memory local machine who still pays for cloud APIs on routine tasks, is a five-step trial:

> 📋 **Checklist — Trying a local personal agent**
> - [ ] Install Ollama and pull Qwen3.8–27B (4-bit class quant).
> - [ ] Put Letta in front of it as the personal-agent harness, with a local backend.
> - [ ] Connect Ollama, turn on memory, and keep human approval on write/shell tools.
> - [ ] Run it for a week on your daily work.
> - [ ] Keep the API key for the hard stuff.

The author expects that, as with him, about 80% of daily work will not need the hard stuff. He closes with: "The future of personal AI is not a bigger cloud bill. It is a model that lives on your desk, and an agent that remembers why you asked."

## 🔑 Key takeaways
- A 27B model at Q4_K_M (about 17GB of weights) fits a 128GB Mac Studio with room left for long context, embeddings and agent memory at the same time.
- Qwen3.8's hybrid attention, with most layers as Gated DeltaNet, lets a 27B dense model carry 262K native context without a normal-sized KV cache, per the model card the author cites.
- The model alone is not enough: Letta's persistent memory across days is what turns a good local chatbot into a personal agent.
- Keep human approval on `write_file` and `run_shell`; the author says autonomous execution without a gate is how accidents happen.
- Local is not a free speed upgrade: decoding on Apple Silicon is usually slower than a hot NVIDIA 4090 setup, and about 1 in 10 tool calls are malformed.
- Quantization brings small logic slips at 4-bit, so high-stakes outputs still need double-checking.
- Routine work moves local, and the cloud API stays for hard reasoning, since the author expects about 80% of daily tasks to need no frontier model.

## 🏛️ For Kenji
This is your interpretation, not the author's. For an architect, the useful part is the separation of concerns: the model is one component, and the harness (memory, tools, approval gates) is where the governance sits. The question it raises for your teams is which routine AI tasks could move to a local model, and what memory hygiene and approval controls would have to exist before those tasks run unattended.

## 📚 Reading plan
### From the article
- [https://docs.letta.com/](https://docs.letta.com/) — Letta's documentation, for the agent harness the author runs the model under.

### To go further
- MemGPT line of work — the research lineage that Letta grew out of, on how agents manage their own context and memory.
- Linear attention and Gated DeltaNet — the mechanism behind Qwen3.8's hybrid attention, and how it trades full attention for a fixed-size running state.
- KV cache sizing for local models — how cache memory limits context length on a fixed-memory machine.
- Quantization formats such as Q4_K_M — what the naming means and how size trades against quality.
- Ollama documentation — how local model serving and provider setup work.

## 🔗 Concepts
- [Agent harness](/concepts/ai-ml/agent-harness.md)
- [Agent memory](/concepts/ai-ml/agent-memory.md)
- [AI agent](/concepts/ai-ml/ai-agent.md)
- [Hallucination](/concepts/ai-ml/hallucination.md)
- [Human-in-the-loop](/concepts/ai-ml/human-in-the-loop.md)
- [Inference throughput/latency/cost](/concepts/ai-ml/inference-tradeoffs.md)
- [KV cache](/concepts/ai-ml/kv-cache.md)
- [Quantization](/concepts/ai-ml/quantization.md)
- [Transformer and attention](/concepts/ai-ml/transformer.md)
- [Large language model and foundation model](/concepts/ai-ml/large-language-model.md)
- [Local inference](/concepts/ai-ml/local-inference.md)
- [Linear attention](/concepts/ai-ml/linear-attention.md)
- [Model serving](/concepts/ai-ml/model-serving.md)
