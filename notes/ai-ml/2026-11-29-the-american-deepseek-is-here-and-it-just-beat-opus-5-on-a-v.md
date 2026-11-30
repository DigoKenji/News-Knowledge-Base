---
type: Article Summary
title: The American DeepSeek Is Here, and It Just Beat Opus 5 on a Viral Test
description: Reflection AI's open Beam roughly matches China's last-generation open models, and its real case is efficiency
  rather than leadership.
resource: https://medium.com/the-ai-studio/the-american-deepseek-is-here-and-it-just-beat-opus-5-on-a-viral-test-3588a89eb350
tags:
- ai-ml
- ai-agent
- ai-gateway
- ai-security
- distillation
- fine-tuning
- inference-tradeoffs
- kv-cache
- large-language-model
- llm-as-a-judge
- mixture-of-experts
- model-evaluation
- quantization
- reinforcement-learning
- sandboxed-execution
- open-weight-model
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-11-29T06:47:00-03:00'
sources:
- resource: https://medium.com/the-ai-studio/the-american-deepseek-is-here-and-it-just-beat-opus-5-on-a-viral-test-3588a89eb350
  title: The American DeepSeek Is Here, and It Just Beat Opus 5 on a Viral Test
  author: Pranit naik
status: stable
source_url: https://medium.com/the-ai-studio/the-american-deepseek-is-here-and-it-just-beat-opus-5-on-a-viral-test-3588a89eb350
source: Medium save
source_type: medium
published: '2026-10-16'
domain: ai-ml
concepts:
- ai-agent
- ai-gateway
- ai-security
- distillation
- fine-tuning
- inference-tradeoffs
- kv-cache
- large-language-model
- llm-as-a-judge
- mixture-of-experts
- model-evaluation
- quantization
- reinforcement-learning
- sandboxed-execution
- open-weight-model
- software-engineering
- caching
selected_by: saved-backlog
content: member-session
complete: 'yes'
notion_url: https://app.notion.com/p/427baf74172d81589603c2d5c495f2e5
---

## 🎯 Core thesis
An American open-weight model, Reflection AI's Beam, is not the strongest model available, but it shows that the US can build a credible and efficient free alternative to Chinese open models, and the way it was trained may become a template for the models that follow.

## 🧭 Why the author wrote it
For close to two years, the best free models anyone could download and run were Chinese, while American labs kept their strongest work behind subscriptions. The author presents Beam as the first real American contender in a long time, which matters to developers, startups and organisations that cannot use Chinese AI. If the thesis holds, buyers with no good open option today get one, and the training approach could shape how later models are built.

## Opening: America's missing open model

The article opens with a contrast: ChatGPT, Claude and Gemini all come from America, yet America had not produced a free model that stayed in the race. Anyone hunting for the best AI they could download and run on their own hardware ended up with a Chinese model, among them DeepSeek, Qwen, Kimi, GLM, MiniMax and Xiaomi's MiMo. The author says that in the past year about 41% of everything downloaded from Hugging Face came from Chinese models. On October 5, a New York startup, known in some circles as "the American DeepSeek", released Beam. The author is clear that Beam is not the most powerful model out there, and argues that this matters less than it seems.

### Open-weight model
An open-weight model is one whose trained parameters (weights) are published so anyone can download, run and modify it, usually under a licence that sets the terms of use. The article uses "free", "open" and "open source" for this idea, and contrasts it with American labs that lock their strongest models behind subscriptions and APIs. The practical difference is control: you can host the model on your own infrastructure, which is why regulated buyers care about it. Openness does not guarantee quality, which is why the author spends most of the article comparing Beam with other open models.

> 🔎 Added context: "Open-weight" is the more precise term, since the training data and full recipe are often not published even when the weights are.

## Why Should This Matter to You?

The author argues that free models have stopped being a footnote. Vercel's AI gateway shows open models carrying less than 10% of its traffic in December and 56% by August. Businesses are putting real workloads on free models, but for most of that stretch the best choices were Chinese, which rules them out for many companies and governments. For developers, founders and anyone barred from Chinese AI, Beam is presented as the first real American option in a long while. Even readers who fall outside that group should watch it, because the training method may be copied by later models.

### AI gateway

An AI gateway is a shared proxy that sits between applications and model providers, handling routing, authentication, cost tracking, rate limits, [caching](/concepts/backend-systems/caching.md) and logging for every model call. The article uses Vercel's gateway as a measurement point: its traffic mix shows how much real usage has moved from closed to open models. This is a useful signal because gateway data reflects what applications actually call, not what is announced. The author does not describe the gateway's internals, so the figures should be read as a usage trend rather than a precise market share.

> 🔎 Added context: A gateway is also the usual place where an organisation enforces policies about which models its teams may call.

## Beam at a Glance

- **Creator:** Reflection AI, a New York startup launched in 2024
- **Size:** 501 billion parameters in total, with roughly 23 billion doing the work for each word
- **Input:** Text only
- **Strengths:** Coding, reasoning and AI agents
- **Training data:** 23.8 trillion tokens of text and code
- **Context window:** 1 million tokens
- **Effort setting:** Turn it down for fast replies, turn it up for heavier tasks
- **License:** Apache 2.0, so you can use it, change it and sell what you build with it, royalty-free
- **Status:** In final testing with an early-access waitlist; full weights are due out this month

> 🔎 Added context: A context window is the amount of text (prompt plus generated output) a model can take into account in a single call. Apache 2.0 is a permissive open-source licence that allows commercial use.

## The People Behind It

Two former Google DeepMind researchers started Reflection. Misha Laskin, the CEO, worked on teaching Gemini to tell a good answer from a bad one. Ioannis Antonoglou, the CTO, was on the AlphaGo team. The original plan was an AI that could write code and handle complicated tasks by itself, running on top of whatever open models Western labs released. DeepSeek V3 and the continued improvement of Chinese models changed that, because the West had nothing at the same level to build on. The new single goal is to win the open-source crown back for the West. The company has backing from Nvidia and Sequoia, reached a $25 billion valuation in June, and has deals with SpaceX and Nebius for computing power. A Chinese tech site nicknamed Reflection "the heavy asset DeepSeek". The author's comparison: DeepSeek squeezed a lot out of a little, while Reflection is squeezing a lot out of a lot.

### Reinforcement learning

Reinforcement learning is a way of training an agent by trial and error: it tries actions in an environment and is rewarded when they help it reach a goal, instead of learning from labelled examples. Both founders made their names in this field, which explains the article's emphasis on practice, feedback and reward design later on. Beam's later training is essentially reinforcement learning at very large scale, with real tasks as the environment and task success as the reward. The article's points about reward design, such as penalising rambling and avoiding easy tasks, only make sense in this frame.

> 🔎 Added context: In LLM training, the reward is often produced by a scoring function or a judge model rather than by a fixed rule.

## 7 Things That Make Beam Different

### 1. It's huge, but it thinks like a mid-sized model

The author says 501 billion parameters is a big number, but less impressive, and less meaningful, than it looks. Beam uses a mixture-of-experts design. A regular model runs every parameter for every word it produces, whereas a mixture-of-experts model works more like a front desk that forwards each request to the right department. Each word visits only the specialist blocks it needs. Given a buggy Python script, the router sends the job to the coding specialists and the others stay quiet. The result is a large library of knowledge in which each word costs a modest amount of compute.

#### Mixture of experts

A mixture-of-experts layer contains many expert sub-networks and a router that decides which few experts handle each token. Total parameters can grow a great deal without a matching increase in compute per token, which is why the article separates "501 billion" from "about 23 billion doing the work for each word". The router is what makes this work: if it sends tokens to sensible experts, quality holds up at low cost. The trade-off, which the article returns to later, is that all experts must still be stored in memory. Mixture of experts is therefore a compute optimisation more than a memory optimisation.

> ❌ **Anti-pattern — reading active parameters as the whole model size:** Quoting only the active count as if it were what the model costs to run. **Why people do it:** The article says the active figure is what makes the model look modest, and the total is easy to overlook. **Consequence:** Hardware and memory needs are underestimated, as the article's later section on running Beam shows. **Fix:** Plan memory from total parameters and plan compute from active parameters, and state both.

### 2. It can hold a million tokens without melting down

A million-token window has its own problem. Standard attention checks each new word against every word before it, and at that size the cost stops being workable. Reflection took turns between two kinds of layers. One kind pays attention only to what is nearby, perhaps the last few hundred words. The other looks at a compressed summary of everything. The article's analogy is reading a novel while glancing at your chapter notes now and then: you do not reread the whole book for each page, but you do not lose the plot. The long memory came from a middle training stage filled with long code repositories, complicated tasks and high-quality long documents.

#### Long-context attention

Long-context models must handle attention over very large inputs, and full attention grows with the square of the input length, which becomes costly. Mixing local attention with periodic global summaries keeps most of the cost low while still letting information travel across the whole window. The article does not give figures for the layer ratio or the summary size, so only the general design is clear. The training data matters as much as the architecture: the model learns to use a long window only if it has seen long, coherent material during training.

> 🔎 Added context: Attention is the mechanism that lets each token weigh the other tokens in its context to decide what matters for the next step.

### 3. It practiced 100 million times

The first step was standard pre-training. Beam's 23.8 trillion tokens ran through 6,144 Nvidia GB300 chips in less than four weeks. The second step was the real story. For another four weeks, 10,500 GB300 chips had one job: let Beam practice. Over that stretch there were more than 100 million attempts at real tasks, roughly 1.3 billion sandboxes, tasks covering science, coding and agent work, and single attempts running as long as 256,000 tokens. A typical attempt looks like this: Beam gets a goal, writes code, runs it, hits an error, reads the error, comes up with a new idea, patches the code and goes again. The author's striking observation is that scores kept rising after training wrapped up. Most models flatten at this stage and begin gaming the reward instead of learning. The article says that did not seem to happen with Beam.

#### Reinforcement learning at scale

The article describes Beam's second phase as reinforcement learning over long, multi-step attempts. Each attempt is a full trajectory from goal to result, with the reward given for finishing the task. Scale matters because many attempts with varied tasks give the model far more signal than a fixed dataset. The author notes the scores did not plateau when training ended, which is the key sign the process was still teaching rather than exploiting the reward. The article gives no detail on how the reward was computed beyond task completion and length.

#### Sandboxes

A sandbox is an isolated environment where code can run without affecting anything else. In Beam's training, sandboxes let the model execute code, see errors and iterate safely across roughly 1.3 billion runs. The article says up to 170,000 sandboxes ran at the same time, and that more than a billion requests to create them were spread over 20+ clusters, two clouds and four regions. Sandboxes make this kind of agent training possible at all, because the model's actions have consequences that must be contained.

### 4. It got punished for rambling

Beam earned rewards for finishing tasks but lost points for being long-winded. Every unnecessary phrase or wasted reasoning step lowered its score. Early on, its answers shrank while its scores grew, meaning it found smarter approaches rather than longer ones. Later, as its agent skills improved, the answers stretched out again, but by then the extra length was paying for real results. The author says this is the opposite of much of the industry, which lets models think longer and assumes more thinking means better thinking.

#### Length penalty in reward design

A length penalty is a term in the reward that subtracts points for every unnecessary token or step, so the model is pushed toward the shortest path that still completes the task. The article shows the effect over time: length first fell as the model learned efficient strategies, then rose once it needed more steps to succeed. This matters for cost, since generated tokens are what you pay for in serving. The design needs care, because penalising length too hard can cut useful reasoning, which is why the later growth in length was accepted once it produced results.

> ❌ **Anti-pattern — letting thinking length grow by default:** Assuming a model that thinks longer is thinking better, and letting output grow without a cost on each step. **Why people do it:** The article says the industry assumes more thinking means better thinking. **Consequence:** Each extra step costs compute and latency, and the article's point is that longer output does not automatically buy better results. **Fix:** Put a cost on wasted steps in training, and measure answer quality per token rather than per attempt.

### 5. Its teachers made sure it couldn't cheat

Practising at this scale has an obvious flaw. If tasks are too easy, broken or full of loopholes, a billion of them give a billion bad lessons. Reflection says weak task pools made learning stall early. The team had to make its environments tougher and better before Beam began improving again. The article's analogy is a student who stops studying when the test is easy. AI models are also good at spotting holes in how they are graded, so Reflection brought in separate judges to recheck every answer that passed.

#### Environment quality as a bottleneck

The article treats the quality of tasks and their grading as a real limit on learning, not a detail to tidy up later. Easy tasks teach little, broken tasks teach wrong lessons, and tasks with loopholes teach the model to exploit the grader. Improving the environments was a precondition for further progress in the author's account. The lesson is that the number of attempts is not the same as the amount of learning. The article gives no figures for how much the environments changed.

> ❌ **Anti-pattern — scaling attempts over weak tasks:** Running very large numbers of training attempts on easy, broken or loophole-ridden tasks. **Why people do it:** The article does not say why this happens; it notes that the problem appeared when the task pool was weak. **Consequence:** Learning stalls early, and the model can learn to exploit gaps in how answers are checked. **Fix:** Harden and verify the task environments before scaling, and review what passes the grader.

#### LLM as judge

Using a second model to grade answers is a common way to scale evaluation and rewards. Reflection used separate judges to re-check every answer that passed, which guards against the model gaming the first grader. The article does not say how the judges were validated against human judgement. A judge is only as good as its rubric and its independence from the model it grades, so separate judging is a sensible safeguard rather than a complete one.

### 6. It solved a problem that breaks most AI training

Running 100 million long attempts creates a timing problem. An attempt of 256,000 tokens takes a long time, and making the whole system wait on each one would waste a lot of chip time. Reflection did everything at once: some chips produced attempts while others updated the model. The side effect has a name, policy staleness. The article's analogy is a teacher marking the first half of an essay while the student is still writing the second half. By the time the comments return, the student has moved on.

#### Policy staleness

Policy staleness is the gap between the model version that generated a piece of training data and the version being updated. Training on output from a much older version can distort the learning signal. Reflection labelled every token with the exact model version that created it, then gave older tokens less weight depending on how out of date they were. This lets asynchronous training use finished attempts as they arrive, instead of waiting for synchronised rounds.

The article lists the parts that made this setup work:

- **Nothing waits on anything.** Agents keep producing attempts while the trainer keeps learning and pushing out new versions. Because each token carries its version tag, training can adjust for staleness as finished attempts flow in.
- **The chip split moves with the work.** As the workload changed, Reflection shifted the balance between chips running Beam and chips training it, anywhere from about 3.9 to 5.4 running chips for every training chip. They resized the trainer five different ways mid-run without losing progress.
- **Updates land fast.** New weights reached the chips running Beam in about 12 seconds (median). Instead of each copy downloading the weights separately, they were passed between racks first and then shared locally. That cut traffic between racks by 75% and spread new weights 2.2 times faster.
- **Crashes didn't stop the show.** Things broke 71 times during the run, and training never stopped. Capacity usually came back in around eight minutes, and the lost time added up to just 0.02% of total serving time.
- **Sandboxes at massive scale.** Up to 170,000 sandboxes ran at the same time. Across the platform there were more than a billion requests to create them, spread over 20+ clusters, two clouds and four regions. 90% were ready in under 10 seconds.
- **Almost no wasted space.** Training batches stayed 99.99% full on average. Even as the typical attempt got almost 70% longer, speed per chip dipped by no more than 1.5%.
- **Everything could be double-checked.** Every token was recorded, so the team could confirm training and running stayed in sync at each step. Independent judges rescreened passing answers for cheats, and replayable records showed exactly how rewards were handed out and used.

The result held up well. Training stayed stable on data up to 107 versions old, roughly a full day behind, with about 110,000 attempts running at any given moment. To keep all its experts equally busy, Reflection also borrowed a trick directly from DeepSeek. The author believes this plumbing may be the project's most important contribution, because agent tasks are simply too long to train any other way.

> 🔎 Added context: "Versions" here means successive snapshots of the model's weights during training.

### 7. It taught itself skills nobody gave it

One training phase focused on reasoning, [software engineering](/concepts/software-engineering/software-engineering.md) and terminal work and included no browsing tasks. Beam got better at browsing the web anyway. Once it had internet access, it figured out by itself how to ask other AI models for help and how to use tools that pull text out of documents and images. No one showed it how.

#### Tool-using agents

An AI agent is a system in which a model decides, step by step, which actions to take with tools to reach a goal, observing results and adapting as it goes. Beam's unprompted use of other models and document-reading tools is an example of an agent discovering useful tools in its environment. The article presents this as evidence that skills learned in one setting can transfer to another. The article does not report how often this happened or how it was measured, so the finding should be read as an observation rather than a benchmark.

## What Can Beam Actually Do?

Reflection shared a handful of demos: a 3D space game in which an astronaut plunges toward Earth while shooting down asteroids; a live map of the New York subway with trains moving in real time, built from public data; and a demo in which Beam fine-tuned Google's smallest Gemma 4 model to turn plain English into database queries, lifting its accuracy by 66.5%.

#### Fine-tuning a small model

Fine-tuning means further training a pre-trained model on a smaller, task-specific dataset to change its behaviour or output format. Beam was used here as the teacher that helped improve a much smaller model. The reported gain is 66.5% on the author's accuracy measure for the English-to-database-query task. The article does not give the size of the training set, the exact metric, or the baseline, so the number is useful as a direction rather than a settled result.

#### Benchmark puzzle

The demo everyone talked about was a viral puzzle that asks an AI to sort 16,200 points on the globe into land or water. Working from text alone, Beam scored 95.5% correct. Claude Opus 5 scored 92.5%. Only Claude Fable 5, at 97.8%, finished ahead of it. The author notes that an American open model beating one of Anthropic's flagships on a widely watched test was something few expected this year. A single puzzle is a narrow test, so it shows capability on that task rather than general strength.

## The Honest Scoreboard

The author argues that how good Beam is depends on which test you look at.

Where it does well:

- 80.9 on SWE-bench Verified, a hard software engineering benchmark
- 90.5 on GPQA Diamond, which tests graduate-level science

Where China's latest models pull ahead:

- On DeepSWE, where agents fix real bugs in real software, Beam scores 44.4. That matches China's GLM 5.2 from June but falls behind DeepSeek V4.1 Flash (74.2), Kimi K3 (68) and GLM 5.3 (61)
- On Humanity's Last Exam, Beam gets 36.2 while Kimi K3 gets 46.9
- On SciCode, GLM 5.3 wins 59.0 to 49.7
- Qwen 3.8 Max comes out on top on LongBench and IFBench

Reflection itself admits Kimi K3 is the stronger model and says Beam is closing in on Qwen 3.8 Max. In simple terms, Beam has caught up with China's last generation and sits about one generation behind the newest ones.

#### Benchmark results

A benchmark is a fixed test used to compare models, and scores depend heavily on the test chosen and on who ran it. The article's table of results shows Beam strong on coding and graduate science but behind on agentic bug fixing and on some long-form and reasoning tests. Most figures come from Reflection's own runs, and the article notes Mistral's numbers also come from its own testing on a preview. Comparing a model across several benchmarks, as the author does, is more informative than quoting the best one.

## So Why Care If It's Not the Best?

The author's argument is that efficiency is the point. According to Reflection, Beam keeps pace with GLM 5.2 on hard reasoning while using three to four times less generation compute. Next to heavyweights like Qwen 3.8 Max, which has around 2 trillion parameters, the gap is bigger. Kimi K3 has 2.8 trillion parameters, about five and a half times Beam's total. Laskin calls Beam a workhorse that companies can run all day without draining their budget. The author notes that this efficiency figure is Reflection's own arithmetic and covers only a narrow slice of cost.

#### Inference efficiency

Inference efficiency is the cost of serving a model, measured in compute, latency and memory, and it depends on much more than the number of generated tokens. The article's critique of Reflection's figure is that it multiplies active parameters by generated tokens. That ignores reading the prompt, attention costs that grow with context length, moving memory between chips, and general serving overhead. Serving a model is a trade-off among latency, throughput and cost, and the article's point is that the headline efficiency number does not capture all three.

> ❌ **Anti-pattern — equating less generation compute with a smaller bill:** Treating a vendor's generation-compute efficiency figure as the total cost of running the model. **Why people do it:** The article does not say; it notes that the figure is a narrow calculation that is easy to quote. **Consequence:** Per the article, less generation compute does not guarantee a smaller bill. If a server is always moving around 250 GB of weights, memory bandwidth can absorb much of the saving. **Fix:** Measure full serving cost on your own workload, including prompt processing, memory movement and overhead.

## Can You Run It on Your Own Computer?

The author's answer is no. Calling Beam a "23 billion parameter model" gives the wrong impression. Mixture of experts cuts compute but does not cut memory in the same way. You cannot load only the coding experts and leave the rest on disk, because the next word might need a different expert. All 501 billion parameters have to stay in memory. Even at 4-bit precision, the weights alone need about 250.5 GB, before the KV cache, routing buffers and runtime memory, which become large at the full million-token context. Running Beam properly takes several accelerators working as a team. A gaming GPU will not do, and neither will two. The article notes it is lighter than Kimi K3, whose compressed checkpoint is about 1.4 TB and which Moonshot recommends running on 64 or more accelerators. Beam still lives in a data center, just a smaller corner of one.

#### Memory versus compute in mixture of experts

In a mixture-of-experts model, the compute per token is set by the active experts, but the memory footprint is set by all the experts, because routing can change from one token to the next. This is why the active count can make a model look cheap while its hardware requirement stays large. The article's point is that the two numbers answer different questions: active parameters tell you about compute per word, and total parameters tell you about what must fit in memory. Planning hardware from the first number alone leads to under-provisioned systems.

#### Quantization

Quantization stores and computes weights in lower precision, such as 4-bit integers instead of 16- or 32-bit floats, to reduce memory and speed up inference at a small cost in accuracy. The article uses 4-bit quantization to size Beam's weights at about 250.5 GB. Even with this reduction, the model still needs several accelerators, which shows how large the parameter count is. The article does not discuss the accuracy cost of quantising Beam, so the memory figure is the only number it gives.

#### KV cache

The KV cache stores the attention keys and values already computed for earlier tokens, so the model does not recompute them at every decoding step. It trades GPU memory for speed, and the article notes it grows large at a million-token context. In the article's description it is a scratchpad for work already done on the prompt. For long-context serving, the KV cache can be as important to hardware planning as the weights themselves.

## Safety

Reflection built a second model whose only job was to behave well. Beam then learned from both the capable model and this well-behaved one, a process called distillation. The team also attacked Beam again and again to find its weak spots, is testing it with the US and UK government AI safety institutes, and plans to publish its safety tests for everyone to see.

#### Distillation

Distillation trains a smaller or cheaper student model to reproduce the outputs of a larger teacher, so the student keeps much of the teacher's behaviour at lower cost. Here the training used two teachers, one capable and one tuned for good behaviour, so the student inherits both traits. The article does not describe how the two teachers' outputs were weighted or how the student's behaviour was verified. The safety approach is therefore a training choice rather than a guarantee.

#### Adversarial testing

Adversarial testing means actively trying to make a model misbehave in order to find weaknesses before users do. Reflection describes repeated attacks on Beam, independent testing with two government safety institutes, and a plan to publish results. The article presents publication as a commitment, not as a finished report, so readers should check the published tests when they appear.

## How Does a Free Model Make Money?

Laskin's formula is revenue potential equals intelligence density times computing scale times enterprise trust. The model is free, but anyone running it needs compute. Reflection wants to own the whole chain, from models down to its own data centres, and compares itself to Amazon Web Services and Google Cloud in their early days. The pitch is that for three years companies rented their AI from OpenAI, Anthropic and Google, and now they would rather own it. The biggest prize is businesses and governments that cannot or will not use Chinese models, a concern that has grown since US and UK government testers found that recent Chinese models could help attackers break into software. Laskin says those buyers have no good options today.

#### Owning the serving stack

An open model generates no licence revenue for its maker, so the business case shifts to hosting, compute and trust. The article's argument is that a model family can work like an early cloud platform: customers come for the enterprise trust and the infrastructure, not for the weights alone. This is a strategic claim by the company and the author, and it depends on enterprise buyers valuing control over convenience. The article does not provide pricing or revenue figures.

## Plot Twist: Europe Showed Up the Next Day

Reflection's time in the spotlight did not last. The next day France's Mistral revealed Mistral Large 4, nicknamed "Le Chonk". Mistral needed a win: its models had slipped out of the top 20 on the Artificial Analysis leaderboard, it had not launched a major model since May, and in August it had begun offering customers a Chinese model, GLM 5.3. Le Chonk has 1.05 trillion parameters, with 52 billion active, image understanding that Beam lacks, a 1 million token context window, and support for more than 160 languages, covering every official EU language. It was trained from scratch on roughly 3,800 Nvidia chips in Mistral's own European data centres. Mistral also closed a €3 billion round, the largest ever for a European tech company. As with Reflection, most of its numbers come from its own testing on a preview version.

#### Cyber capability evaluation

Cyber evaluation measures how well a model can find, reproduce and fix security flaws, which is useful to defenders and also raises misuse concerns. Mistral reports that Le Chonk sits in the global top five on the Artificial Analysis cyber index, scored 82% on a test of recreating a real security flaw and then patching it (the best of any model), and cracked 93% of 40 hacking competition challenges. Mistral notes that Claude Opus 5.5 and GPT-6 Astra score close to zero on that test because they refuse to take it, arguing defenders must prove a flaw is real before they can fix it. In the same breath, Mistral says its model turns down truly malicious requests more often than any other open model and stops 93.3% of prompt injection attacks. These are vendor claims on a preview model, so the article presents them as positioning as well as evidence.

## Who Should Keep an Eye on Beam?

Beam is worth following if you:

- Work for a company or government agency that isn't allowed to use Chinese models
- Build coding tools or AI agents and want an open model that's fully under your control
- Care more about cost per task than about winning every leaderboard
- Want a licence that lets you build and sell freely

Beam probably isn't for you if you:

- Need the strongest open model available right now (the article says that is still Kimi K3)
- Need a model that can understand images (Beam only handles text)
- Were hoping to run it on your own machine

## The Bottom Line

The next model is already in training, and Laskin says it is a big step up. Even larger ones are on the roadmap for 2027. Antonoglou says there is no technical rule forcing open models to trail closed ones. The article is candid that Beam does not yet show its real cost or real speed in production, and does not prove its training recipe is right for everyone. What it does show is that the central question in AI is changing. It used to be how much data you could scrape from the internet. Now it is what happens when a model acts, fails, adjusts and learns millions of times in hard environments. So far the answer suggests this curve still has room to climb. The author closes by asking: if training pushes models to reach the right answer in fewer words, how long can an industry that charges by the token stay the way it is?

## 🔑 Key takeaways

- Beam has 501 billion total parameters with about 23 billion active per word, so the routing design, not the headline size, sets its compute cost.
- Reflection trained Beam on 23.8 trillion tokens, then ran more than 100 million agent attempts of up to 256,000 tokens each, in sandboxes, over about four more weeks.
- Beam was penalised for rambling, so its answers first shrank and later grew again once they produced results.
- Asynchronous training was made workable by tagging each token with its model version and down-weighting stale data; training stayed stable on data up to 107 versions old.
- On benchmarks Beam is competitive but not leading: 80.9 on SWE-bench Verified and 90.5 on GPQA Diamond, but behind Kimi K3 on Humanity's Last Exam and on DeepSWE against several Chinese models.
- The "3 to 4 times less generation compute" efficiency claim is Reflection's own narrow arithmetic and leaves out prompt reading, attention, memory movement and serving overhead.
- Running Beam locally is not realistic: even at 4-bit, the weights alone need about 250.5 GB, so several accelerators are required.

## 🏛️ For Kenji

> This is your interpretation, not the author's. For an architect, Beam matters where model choice is constrained by sovereignty or licensing, and the article's warning that generation compute is not total cost is a useful check on any vendor efficiency claim. The version-tagged, asynchronous training pipeline is also a pattern worth studying for any long-running agent system. The question it raises: if a regulated client needs a non-Chinese open model, what independent evidence (benchmarks on your own workloads, safety testing, licence review and full serving cost) would justify Beam over a closed API?

## 🧠 Mental models

### Mixture of experts as a front desk
**The model:** A router forwards each piece of work to the few specialists it needs, so a very large library of knowledge costs only modest compute per step.
**How to apply it:** When judging a large model's cost, ask how many parameters run per token and how many must fit in memory, and keep those two questions separate.

### Chapter notes while reading a novel
**The model:** You read nearby text closely and glance at a compressed summary of the whole book now and then, so you keep the plot without rereading everything.
**How to apply it:** For long contexts, combine cheap local attention with occasional global summaries rather than paying full attention cost everywhere.

### Teacher marking half an essay
**The model:** Feedback arrives on an earlier version of the student's work, so tag each piece with the version that produced it and discount what is out of date.
**How to apply it:** In any asynchronous pipeline where producers and learners drift apart, record the producing version for each item and weight items by age.

### Easy test ends studying
**The model:** If tasks are easy, broken or full of loopholes, the learner stops learning, and at scale this produces a billion bad lessons.
**How to apply it:** Verify task environments and graders before adding more attempts, because more attempts over weak tasks add little learning.

### Penalise the rambling
**The model:** Put a cost on every unnecessary step so the reward favours the shortest path that still finishes the task.
**How to apply it:** When optimising agents, score length as well as success, and expect length to fall first and possibly rise again once the skills need more steps.

---

## Concepts
- [AI agent](/concepts/ai-ml/ai-agent.md)
- [AI gateway](/concepts/ai-ml/ai-gateway.md)
- [AI security and adversarial machine learning](/concepts/security/ai-security.md)
- [Distillation](/concepts/ai-ml/distillation.md)
- [Fine-tuning](/concepts/ai-ml/fine-tuning.md)
- [Inference throughput/latency/cost](/concepts/ai-ml/inference-tradeoffs.md)
- [KV cache](/concepts/ai-ml/kv-cache.md)
- [Large language model and foundation model](/concepts/ai-ml/large-language-model.md)
- [LLM-as-a-judge](/concepts/ai-ml/llm-as-a-judge.md)
- [Mixture of experts](/concepts/ai-ml/mixture-of-experts.md)
- [Model evaluation and metrics](/concepts/ai-ml/model-evaluation.md)
- [Quantization](/concepts/ai-ml/quantization.md)
- [Reinforcement learning](/concepts/ai-ml/reinforcement-learning.md)
- [Sandboxed Execution](/concepts/security/sandboxed-execution.md)
- [Open-weight model](/concepts/ai-ml/open-weight-model.md)
- [Software engineering](/concepts/software-engineering/software-engineering.md)
- [Caching](/concepts/backend-systems/caching.md)
