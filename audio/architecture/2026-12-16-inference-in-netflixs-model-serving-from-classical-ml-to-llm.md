---
type: Narration
title: 'Inference in Netflix’s Model Serving: From Classical ML to LLMs'
description: 'Audio episode (about 7 minutes) on the note "Inference in Netflix’s Model Serving: From Classical ML to LLMs".'
narrates: /notes/architecture/2026-12-16-inference-in-netflixs-model-serving-from-classical-ml-to-llm.md
lang: en
order: 1
est_minutes: 7
style: dialogue
---
A: {Upbeat, curious, leaning in} Today's episode is a Netflix Tech Blog post titled "Inference in Netflix's Model Serving: From Classical ML to LLMs," by Rajat Shah, Fan Yang and Daneo Zhang. ML is machine learning, and LLM is large language model.

B: {Calm, confident} Why should an architect care? Because it's a real case of pulling a shared runtime out of an application. Netflix moved model inference into its own service, and every model type now runs through one path. |Mm-hmm.|

A: {Curious} Every type? Even large language models?

B: {Calm, confident explanation with natural pauses} Yes. <short pause> Classical machine learning, deep learning and LLMs all share that path. So where a model runs becomes a deployment choice, not a rewrite.

A: {Thoughtful, slowing down} So what's the thesis, in plain words?

B: {Calm, confident explanation with natural pauses} Netflix stopped running models inside the serving application. Inference now runs in a dedicated, standards-based service, under one control plane. <short pause> Quick detour: a control plane is the management layer that deploys and routes services, while the data plane is what actually serves traffic.

A: {Reflective, checking it landed} So the model can move without the workflow noticing.

B: {Warm, agreeing} |Yeah.| Right, that's the idea. Let's walk through it.

A: {Curious, leaning in} What counts as a model at Netflix?

B: {Calm} It's a self-contained workflow that turns a request into a result. It fetches its data, builds features, runs a trained artifact, then post-processes the output into a score or a ranked list. It ships as one versioned artifact, so the same logic runs in training and in live serving.

A: {Curious} And the piece that runs the trained model?

B: {Calm, confident explanation with natural pauses} That's the inference step. It executes the model on prepared inputs and manages loading and resources. Most of the article is about where that step runs and how it scales. The rest of the workflow stays fixed.

A: {Thoughtful} Give me the example.

B: {Warm, explanatory} The running example is the Continue Watching row. The workflow fetches facts about the member and each candidate title, computes features as tensors, which are arrays of numbers, scores each title with a neural network, then ranks and logs the result. The scoring call is the inference step.

A: {Quick and curious} Quick detour: what's a contract here?

B: {Calm} It's a typed agreement on what goes in and what comes out of the inference step. Classical learners take a feature vector and return a score. Deep learning models take batched tensors. LLMs take a chat request in the OpenAI API format. So you can swap a linear model for a neural network, or an LLM, and the surrounding workflow stays intact.

A: {Skeptical, half-joking} So the contract is the seam.

B: {Calm} Exactly. That seam lets Netflix change how inference executes without touching the workflow.

A: {Curious} Where did inference live before all this?

B: {Calm, confident} In the Java process, through JNI. Quick detour: the Java Native Interface is how Java code calls libraries written in C or C++. Netflix services are mostly Java, but ML tools are mostly Python. Deep learning needed a native runtime like LibTorch, which has no Java version, so they used JNI bindings.

A: {Thoughtful} And that held up for a while?

B: {Calm} Until the models got heavier. <short pause> The article lists four ceilings.

A: {Leaning in} Go on.

B: {Calm, confident explanation with natural pauses} Reach: every upgrade meant upgrading each binding, and engines like Triton and vLLM couldn't be used at all. Shared resources: request threads and inference thread pools compete for the same cores, with one set of settings for every model. Memory: weights can sit off heap, so native memory grows while the heap looks healthy, until the operating system kills the process. And one scaling knob: to add inference capacity, you scale the whole application.

A: {Surprised, half laughing} The heap looks fine and the process still dies?

B: {Wry, calm} <chuckles> Yes. That's why watching only the heap is an anti-pattern.

A: {Curious} So what did Netflix do?

B: {Calm} First, an intermediate step, the Model Scoring Service. Its inference step called a separate cluster over gRPC, a typed remote-call framework. Since the call implemented the same contract, almost nothing else changed. For researchers it was mostly invisible.

A: {Upbeat} And the final design?

B: {Calm, confident} Three changes. <short pause> One control plane deploys and routes both the workflow and the inference clusters. A standard protocol, the Open Inference Protocol, also called KServe V2 and sent over gRPC, replaces the custom API. And one inference path for every model, because JNI is being deprecated.

A: {Curious} Who actually runs the model?

B: {Calm, explanatory} Each container pairs a Java frontend with a pluggable engine. Quick detour: an engine is the runtime that executes the model. Triton, NVIDIA's open-source inference server, handles large deep networks. A Python backend covers general Python models. vLLM, a high-throughput engine, serves LLMs. Adding a framework means plugging in an engine, not finding a Java library.

A: {Curious} Can other callers use this cluster?

B: {Calm} Yes. Python services, batch jobs or LLM applications that already have tensors or prompts can call it directly, |Right.| with no workflow cluster in front.

A: {Thoughtful, practical} Where would an architect see this?

B: {Calm} Whenever you split a heavy shared component from the app that calls it. One heavy model can starve the light ones, and scaling the whole app for one model wastes spend. |Mm-hmm.| Netflix defaults to remote inference and reserves co-location for latency-critical or very lightweight models.

A: {Serious, leaning in} Now, what should we watch out for?

B: {Calm} Two clusters must deploy, scale and roll back together, and the inference cluster has to be up before the workflow is declared ready.

A: {Curious} And co-location? Why not use it everywhere?

B: {Calm, confident explanation with natural pauses} It removes the network hop, but it couples the containers. They share one CPU budget, one scaling unit and one failure domain. Netflix uses it only where the saved latency beats that coupling.

A: {Pointed} And was the network the culprit in the benchmark?

B: {Calm, confident} No. At the median, the hop added about two milliseconds out of six hundred eighty-one. Most of the one hundred sixty-one millisecond gap came from queueing and thread contention inside the inference cluster. |Oh.| Quick detour: p99 is the latency that ninety-nine percent of requests beat. Break a gap into its parts before you blame the network.

A: {Surprised} And after tuning?

B: {Calm} Remote improved, but it still trailed co-located by about sixteen percent at the median and eighteen percent at p99. In return, it scales independently and can run on GPUs. The article calls that a trade-off, not a win.

A: {Cautious} Does this generalize?

B: {Calm} Not by the author's account. It covers one CPU-based recommendation workload. It doesn't rank topologies in general, and it doesn't cover LLM serving.

A: {Calm, wrapping up} <long pause> So: Netflix moved inference out of the serving application into a dedicated, standards-based service. One path now covers classical models, deep learning and LLMs, so placement is a deployment choice. The price is a second control plane, a network hop, and a standard API that clients must adopt. Two questions for you, Kenji. In your own estate, what would have to be true for a dedicated inference tier to pay back its second control plane? And when a latency gap appears, how would you split it into network, queueing and compute before choosing a fix?
