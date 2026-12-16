---
type: Article Summary
title: 'Inference in Netflix’s Model Serving: From Classical ML to LLMs'
description: Netflix moved model inference into a dedicated, standards-based service so every model type shares one inference
  path.
resource: https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1
tags:
- architecture
- inference-tradeoffs
- training-vs-inference
- grpc
- latency-throughput
- control-plane
- scalability
- microservices
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-16T06:47:00-03:00'
sources:
- resource: https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1
  title: 'Inference in Netflix’s Model Serving: From Classical ML to LLMs'
  author: Rajat Shah, Fan Yang, Daneo Zhang
status: stable
source_url: https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1
source: Netflix Tech Blog
source_type: medium
published: '2026-12-11'
domain: architecture
subdomain: software-architecture
concepts:
- model-serving
- inference-tradeoffs
- training-vs-inference
- grpc
- latency-throughput
- control-plane
- scalability
- microservices
- distributed-system
- deep-learning
- large-language-model
- mlops-llmops
selected_by: architecture
content: open
complete: 'yes'
foundation_candidates:
- model serving
- inference engine
- control plane
notion_url: https://app.notion.com/p/438baf74172d81dc95e5c1e30f767a58
---

## 🎯 Core thesis
Netflix moved ML inference out of the serving JVM into a dedicated, standards-based inference service under one control plane, so classical ML, deep learning and LLMs share a single inference path and placement becomes a deployment choice.

## 🧭 Why the author wrote it
Running the model inside the serving application was simple until models became compute-heavy and the JNI-based setup hit four ceilings: runtime reach, shared resources, memory management and a single scaling knob. The post explains how Netflix moved inference out of process, what that cost, and how one inference path now covers every model type. If the thesis holds, inference can scale, tune and change hardware independently of the workflow that calls it, but the platform must then run two clusters as one.

## Opening: from function call to out-of-process service
Historically, running a model at Netflix looked like a function call. The inference step, which executes the trained model, ran in the same JVM as the rest of the serving workflow, and for a long time that kept things simple. As models grew more compute-heavy, the runtimes needed lacked a Java implementation, models competed for thread pools and memory, and the only way to scale inference was to scale the entire serving application. The post covers how inference moved out of process, what that cost, and how a single inference path was built for classical ML, deep learning and LLMs.

This is the second post in a series on ML model serving at Netflix. The first covered the platform's API abstraction and traffic routing. The platform was built so researchers can test new hypotheses quickly and release models safely at scale. As of 2026 it supports hundreds of model types and versions and handles about 1 million requests per second.

## What a model is at Netflix
At Netflix a "model" is a self-contained **workflow** that turns a request into a result. It declares the data it needs, transforms that data, encodes features or tensors, runs inference with a trained artifact, and post-processes the output into a score, a ranked list, a selected bandit arm or LLM output. The workflow ships as one versioned artifact, so the same logic runs during offline training and online serving.

### Model workflow
A workflow is a sequence of typed steps defined with an internal algorithm workflow library and DSL. Each step type (data fetching, transformation, feature computation, inference) has a contract, and steps interact only through those contracts. Because of that, the workflow decides what data to fetch, how to build features, how to run inference and how to assemble the final result. The same library executes the workflow at serving time as at training time.

### Model serving
The article uses "model serving" for the whole end-to-end execution of the workflow. It takes an application request, gathers data, fetches or encodes features, invokes a trained model and turns raw outputs into application output. Callers supply only standard request context (member, country, device) plus domain context, and the workflow computes the result.

### Inference step
The inference step is narrower. It executes the trained model on prepared inputs through an inference engine and returns outputs. It also includes the model loading, readiness and resource management that support execution. Most of the article is about where this step runs and how it scales, while the rest of the workflow stays fixed.

## Continue Watching: a worked example
The Continue Watching row is the running example. The application asks for the row for a member context and a set of candidate titles. The workflow fetches facts about the member and each title, computes features as tensors, scores each candidate with a trained neural network, filters and ranks titles by score, and logs the result. The scoring call is the inference step, and it is the focus of the post.

## Workflow contracts and the three inference contracts
For inference, the contract defines what data goes in and what output later steps can consume. Netflix supports three contracts depending on model type.

### Feature vector to numerical score
Classical learners such as logistic regression and gradient-boosted trees take a feature vector and return a score. This is the simplest contract, and it is what most traditional ML in a recommendation or ranking workflow uses. The contract hides whether the score comes from a linear model or a tree ensemble.

### Tensor to tensor
Deep learning models take named, typed and shaped tensors, batched across candidates, and return named output tensors. Batching across candidates is the reason tensor contracts map well onto GPU or batched engines.

### OpenAI API
LLMs take a chat or completion request and return generated output. The workflow treats the LLM call like any other inference step, so an LLM can be swapped in with minor adaptation.

Each contract plugs into the same inference step. A workflow can replace a linear regression with a neural network, or call an LLM, while the surrounding structure stays intact. The contracts are also the seam that lets Netflix change how inference executes and optimise it as models grew heavier, without changing the workflow around it.

## Running inference in the JVM with JNI
Netflix microservices are mostly Java applications built on a "paved path" of production-grade tooling for running, scaling and integrating services. The flip side is that ML tools and frameworks are Python-centric and often lack Java support. The first design treated inference as just another unit of computation. If a Java library can execute the trained weights, inference is an ordinary library call. For linear models and gradient-boosted trees (XGBoost, CatBoost and similar), a lightweight Java library or thin binding already exists, so the framework's library is used directly, with framework-specific implementations behind the same contract.

Deep learning models need a full native runtime such as LibTorch or TensorFlow, and neither has a Java implementation. Netflix used JNI bindings. The inference step is still a Java component that adheres to the contract. When it must load and run the model graph and weights, it delegates to the native runtime through JNI. Researchers export models to the framework's portable format, such as a TensorFlow SavedModel or a TorchScript program, and package them with the workflow. To them the inference step works like a Java function call: input tensors go in and output tensors come back.

> 🔎 Added context: JNI (Java Native Interface) is the standard way Java code calls native libraries written in C or C++. LibTorch is the C++ runtime behind PyTorch, and TorchScript is PyTorch's serialized, framework-independent model format.

## Four ceilings of JNI inference
JVM inference via JNI kept things simple and added useful capabilities, but as models grew the design hit four ceilings.

### Ceiling 1: JVM-reachable runtimes only
JNI enabled several model types but had a high maintenance cost. Upgrading a framework version required upgrading its JNI binding, and every model that consumed the library had to upgrade too. It was also impossible to use other engines such as Triton and vLLM.

### Ceiling 2: shared resources
Request threads, the workflow's worker pool and the inference runtime's thread pools compete for the same cores. All inference models share one resource pool and one set of inference settings at process level, so tuning for an individual model is impossible. The problem worsens when one application hosts many models with a mix of heavy and light ones.

> ❌ **Anti-pattern — one shared pool for every model:** all models in one process share the same thread pools and inference settings, scaled as a single unit. **Why people do it:** it is the simplest deployment, and the in-process design "kept things simple". **Consequence:** heavy models starve light ones, and no model can be tuned alone. **Fix:** give inference its own resources and tuning, separate from the rest of the workflow (the direction the article takes).

### Ceiling 3: heap and native memory
Managing heap and native memory inside one application instance, with one memory pool, is hard. Weights and tensors can live off-heap behind small Java heap objects. Native memory can therefore grow while the heap looks healthy, until the operating system kills the process.

> ❌ **Anti-pattern — watching only the heap:** the heap looks healthy while native memory grows behind small heap objects. **Why people do it:** heap metrics are the default signal in JVM applications. **Consequence:** the operating system kills the process with no earlier warning. **Fix:** keep weights and tensors out of the shared process memory pool, which is what a separate inference service does.

### Ceiling 4: a single scaling knob
To scale inference, the whole application must scale. As models became more compute-heavy this became inefficient, because the rest of the workflow (data collection, feature computation) was scaled along with it.

> ❌ **Anti-pattern — scaling the whole application for inference:** adding capacity for the model also adds capacity for everything else. **Why people do it:** it is the only knob when inference is in-process. **Consequence:** wasted spend and inefficient scaling as models get heavier. **Fix:** scale inference separately from the serving application.

## Model Scoring Service as an intermediate step
Netflix's intermediate step was the Model Scoring Service (MSS), also covered in the post In-House LLM Serving at Netflix. MSS is a remote extension of the workflow framework. The workflow still collects data and computes features, but its inference step calls a dedicated inference cluster over gRPC instead of a local runtime. Because the inference contract is already defined, the gRPC call implements the same contract and nothing else in the workflow changes. For researchers the move is mostly transparent.

> 🔎 Added context: gRPC is an RPC framework that uses HTTP/2 and Protocol Buffers for typed, efficient service-to-service calls.

## Inference service design: engines behind a Java frontend
Each MSS inference container pairs a Java frontend (workflow integration, discovery, health, metrics) with a pluggable inference engine suited to the model. The engines are NVIDIA Triton on CPU or GPUs for large DNNs, a Python backend for general Python models, or vLLM for LLMs. The frontend translates Netflix's custom API into the Triton engine's ModelInfer API. Netflix has several engine integrations and can add more. A control plane deploys the model to the service and updates the workflow with the deployed cluster's address. The inference cluster must be deployed before the workflow is declared ready for serving.

> 🔎 Added context: Triton is NVIDIA's open-source inference server, and vLLM is a high-throughput engine for serving LLMs. Both are engines behind the same inference service here, not separate architectures.

## Dedicated cluster and what it buys
Inference now runs on its own cluster. Instead of one scaling knob for JVM inference, Netflix can scale inference separately from the serving application, so inference no longer competes for resources with data collection and feature computation. A dedicated cluster also lets it tune inference for a specific model.

The separation opens the door to new frameworks, engines and hardware. Supporting a new framework means plugging in an engine rather than finding or building a Java library. Models can run on GPUs that the CPU-based serving fleet lacks. LLM serving is one example: MSS brought GPU inference to recommendation workflows and later served Netflix's first in-house LLMs. Moving inference out of process also brought other performance gains, shown in the benchmark later. The split has a cost, though. It created a second system with its own control plane and API.

## Three changes and three design principles
The problems pointed to three changes. First, a single control plane that deploys and routes the workflow and inference clusters together. Second, a standard protocol in place of the custom API. Third, a single inference path for every model. The new design keeps the shape of MSS and makes all three.

### Unified control plane
The control plane handles the full model-serving lifecycle. It deploys both the workflow service and the inference service, manages routing rules between them and coordinates the handshake between them. It is flexible enough to support different deployment topologies.

### Standard protocol
Netflix adopts the Open Inference Protocol (KServe V2) over gRPC as the inference API. Clients no longer need Netflix's custom client library or request format, and the service no longer reserializes payloads for most engines. For LLM use cases a different container exposes an OpenAI-compatible API for text-centric clients. Clients can also call the standalone inference service directly with the same protocol.

> 🔎 Added context: The Open Inference Protocol is an industry-standard inference API, also published as KServe V2. It defines common request and response shapes so clients do not need an engine-specific client.

### One paved path for inference
JVM inference via JNI is being deprecated as an option. All inference moves to the inference service, regardless of model type, size, framework or hardware, and every model uses the single inference API.

## Java frontend, pluggable engines and backends
As in MSS, a Java frontend integrates the inference service with the Netflix microservice ecosystem. It is much smaller than the MSS frontend because it no longer handles a custom API and no longer does deployment and routing coordination, which moved to the unified control plane. It implements the core protocol calls (liveness, readiness, model readiness and inference) and provides what every model needs: version selection, request metrics and model lifecycle management.

The pluggable engine design from MSS stays, behind a standard backend interface. Tensor handling and any engine-specific extension parameters live in each engine's backend integration. DNNs (TensorFlow, TorchScript and ahead-of-time compiled PyTorch) run on CPU or GPU images, with Triton batching across requests. LLMs run on GPU images. Netflix uses Triton's Python backend to host the model's own pre- and post-processing around vLLM, or serves the model directly on the stock vLLM engine.

## Decoupling weights from the model package
With JNI removed and a standard inference service added, Netflix also needs to change how model weights are packaged and deployed. The goal is to remove the coupling between weights and the model package while keeping the version alignment the old design had. The article states the goal but does not describe the mechanism.

## Standalone use of the inference cluster
A standard protocol and a standalone lifecycle make the inference cluster useful beyond the workflow framework. The service supports both the KServe V2 protocol and the OpenAI API. Callers that already have tensors or prompts, such as Python services, batch jobs or LLM applications, can use the same artifacts, engines and operational tooling without a workflow cluster in front. An inference-only deployment is a change to the deployment spec, not a redesign.

## Operating two clusters and choosing a topology
Splitting the workflow and inference into two services creates new operational problems. Two clusters must deploy, validate, scale and roll back together while still behaving as one service to the application that calls them. Netflix built capabilities into the serving system to handle this.

The article also explored other topologies for the inference service: a second container next to the workflow on the same host, called over loopback, or a library embedded in the workflow serving cluster. Because the frontend, protocol and artifacts are the same, switching topology needs no model change, only a deployment configuration change.

### Co-located versus remote
Running co-located ran in production experiments. It removes the network hop, but it re-couples what the split separated: one CPU budget, one scaling unit and one failure domain for both containers. Netflix defaults to remote inference. It reserves co-location for latency-critical or very lightweight models, where overall cost (including maintenance and tuning) outweighs the savings from independent scaling.

> ❌ **Anti-pattern — two control planes for one service:** deploying and routing the workflow and the inference service with separate tools. **Why people do it:** each cluster was built first, with its own API. **Consequence:** the two clusters drift apart and the application sees two services. **Fix:** one control plane that deploys, routes and handshakes both clusters.

## Benchmark setup
The team compared three ways of running inference on one CPU-based recommendation workload with large candidate batches. Requests averaged about 16 MB and 55,000 candidate items. In the legacy JVM setup, the workflow and the model runtime share one JVM and call the runtime over JNI. In the co-located setup, an inference container runs next to the workflow container on the same host. In the remote setup, a separate inference cluster serves the workflow over the network.

Within each run, every setup received the same offered load from the same load generator. Latency was measured on the server side across the full model-serving request, including the inference call. It used successful requests from the middle of each run: 50 of 60 minutes in the first run and 25 of 30 minutes in the second. Total CPUs counted all instances of the workflow and inference tiers, and the remote setup split its allocation between the two clusters.

The first run offered 120 requests per second to all three setups. The second run tuned the inference engine and tested only co-located and remote at 130 requests per second. Netflix reduced the chunk size (the groups in which a request's candidates are sent to the engine) from 8,000 to 6,000 items. For the remote setup it raised model instances per inference pod from 24 to 32. The remote setup used 296 CPUs, about 16% more than co-located, because an earlier run at that size had matched co-located p50 latency.

## Benchmark results and how to read them
The article is careful about what the numbers mean. They cover one workload and its tested configurations. They do not rank topologies in general and do not extend to LLM serving.

Moving inference out of the workflow's process made the biggest difference. The legacy JVM JNI setup handled only 89 of the 120 requests per second offered, with a p99 near 7.9 seconds and about 1.7% errors. Co-located used the same 256 shared CPUs as JVM JNI, which suggests the gap comes from how inference runs: the separate setups use the framework's native runtime directly, with batching, instead of JNI bindings inside the JVM. The author did not profile this to confirm it.

The network hop was not where remote inference lost time. At p50 it added about 2 ms out of 681 ms. Most of the 161 ms p50 gap between remote and co-located at equal CPU counts came from queueing and thread contention inside the inference cluster. Remote's higher p99 in the first run was largely due to a few workflow pods running at 100% CPU, while the cluster average was 24%. An average hides hot pods.

In the second run, with tuned engine settings and about 16% more CPUs, remote inference improved both p50 and p99: p50 fell from 681 to 609 ms, and p99 from 3,464 to 2,345 ms. It still trailed co-located by about 16% at p50 and 18% at p99. In return, remote inference can be tuned and scaled independently of the workflow and can run on GPU hardware.

> 🔎 Added context: p50 is the median latency and p99 is the latency that 99% of requests beat. Tail latency (p99 and above) is what large-scale users hit far more often than the average suggests.

## Conclusion, what is next and acknowledgements
Inference at Netflix has evolved with modelling techniques, from traditional ML to deep neural networks to LLMs. Running inference inside the serving application kept things simple until models outgrew the process. A standalone inference service gave inference its own hardware, at the cost of a second control plane and operational overhead. The unified inference service keeps the separation and removes most of those costs through a standard protocol, a pluggable engine and one control plane for both clusters. The result is a single inference path for traditional ML, deep learning and LLMs, in which placement is a deployment choice rather than a model rewrite.

Future work includes automatically tuning engine configurations for latency and cost targets, sharing inference capacity across applications, and adding more frameworks and protocols behind the same frontend. The article thanks the engineers who worked on the inference service and the unified control plane.

## 🧠 Mental models
### The inference contract as a seam
**The model:** A typed contract between the workflow and the inference step lets the implementation behind it change without touching the workflow. The contract is what keeps a linear model, a neural network and an LLM call interchangeable.
**How to apply it:** Before changing how a component runs, define the input and output contract it must keep. Then ask whether the change can be made behind that contract alone.

### One CPU budget, one scaling unit, one failure domain
**The model:** Co-locating two containers removes the network hop but makes them share one budget, one scaling decision and one failure domain. Separating them buys independent scaling and failure isolation at the cost of a network hop and a second deployment.
**How to apply it:** Default to separation for shared or heavy workloads. Co-locate only when the latency saved outweighs the cost of coupling, which the article reserves for latency-critical or very lightweight models.

### Find the time before blaming the network
**The model:** In the benchmark, the network hop cost about 2 ms of 681 ms at p50, while most of a 161 ms gap came from queueing and thread contention inside the cluster.
**How to apply it:** Break a latency gap into its parts (network, queueing, compute) before choosing an architecture to fix it.

## 🔑 Key takeaways
- Running inference inside the serving JVM via JNI capped runtime reach, upgrade cadence, shared thread and memory pools, and scaling granularity, which is why Netflix moved it out of process.
- In the benchmark, moving inference out of the workflow's JVM mattered most: the legacy setup handled 89 of 120 requests per second with a p99 near 7.9 seconds and about 1.7% errors.
- The network hop cost about 2 ms of 681 ms at p50. Most of the 161 ms p50 gap between remote and co-located at equal CPU counts came from queueing and thread contention inside the inference cluster.
- Netflix defaults to remote inference and reserves co-location for latency-critical or very lightweight models, because co-location re-couples CPU budget, scaling and failure domain.
- A standard protocol (Open Inference Protocol over gRPC), one inference API and one control plane for both clusters are the three changes that let classical ML, deep learning and LLMs share one path.
- After tuning and about 16% more CPUs, remote inference still trailed co-located by about 16% at p50 and 18% at p99, but it can scale independently and run on GPUs. The article presents this as a trade-off, not a win.
- The author limits the results to one CPU-based workload. They do not rank topologies in general or apply to LLM serving.

## 🏗️ Architecture lens
| Aspect | In this article |
|---|---|
| TOGAF domains | Application (MSS and the inference service, Java frontend, custom API replaced by a standard protocol, microservice paved path) and Technology (CPU and GPU fleets, clusters, engines, deployment topologies). Data and Business only lightly: weights packaging and tensor contracts are touched, and member-facing outputs (Continue Watching, fraud scoring) appear as context, but no data or business architecture is modelled. |
| Scope | Segment or capability. The article describes one shared inference platform used by many Netflix workflows. It is neither enterprise-wide nor a single project. |
| Stakeholders and concerns | Researchers (export models and keep the workflow unchanged); platform and infrastructure teams (deployment, rollback, cost, two control planes becoming one); callers such as Python services, batch jobs and LLM applications (standard protocol, no workflow cluster needed); recommendation workflow owners (latency, throughput, GPU access). |
| Frameworks and notations | None named. The article names protocols and engines (Open Inference Protocol / KServe V2, OpenAI API, gRPC, Triton, vLLM, JNI) but no architecture framework or notation such as TOGAF, ArchiMate or BPMN. |

### Decisions and trade-offs
- **In-process JNI versus out-of-process service:** Options were keeping inference in the JVM through JNI or moving it to a dedicated cluster. Netflix chose the cluster. It costs a second system with its own control plane and API, plus a network hop of about 2 ms at p50.
- **Remote versus co-located topology:** Co-location removes the hop, but shares one CPU budget, scaling unit and failure domain. Netflix defaults to remote and reserves co-location for latency-critical or very lightweight models. The cost is a larger tuning and maintenance burden for remote, and about 16% more CPUs in the benchmark.
- **Custom API versus standard protocol:** Netflix adopts Open Inference Protocol (KServe V2) over gRPC. The cost is that clients must move off the custom client library and request format, and LLM clients get a separate OpenAI-compatible container.
- **Keep JNI as an option versus one paved path:** Netflix is deprecating JNI and routing all inference through the service. The cost is that every model moves to the single API. The article does not describe the migration effort.
- **Coupling weights to the model package:** The article states the intent to remove this coupling while keeping version alignment. It does not describe the chosen mechanism, so no decision is recorded beyond the goal.
- **One control plane versus two:** Netflix unifies deployment, routing and the handshake for both clusters. The cost is that the inference cluster must be deployed before the workflow is declared ready.
- **Engine tuning in the benchmark:** Netflix reduced chunk size from 8,000 to 6,000 items and raised instances per pod from 24 to 32 for remote inference. The article does not give a cost for this tuning beyond the CPU count it needed (296 CPUs, about 16% more).

### Foundations it rests on
- [Architecture domain](/foundations/architecture-domain.md) — the article never uses the term "domain"; it covers Application and Technology, and touches Data and Business only lightly.
- [Application Architecture](/foundations/application-architecture.md) — the article uses "application" for a deployable serving service, a narrower sense than TOGAF's groups of business-function capabilities.
- [Technology Architecture](/foundations/technology-architecture.md) — the article describes the technology services and components directly: CPU and GPU fleets, engines, clusters and topologies.
- [Architecture](/foundations/architecture.md) — the article describes the system's elements, relationships and design principles informally ("contracts", "seam", "paved path"), without the ISO 42010 framing.
- [Business capability](/foundations/business-capability.md) — the article names member-facing outputs as business context, but does not model capabilities.

## 🏛️ For Kenji
This is your interpretation, not the author's. In an architect's work, the article is a worked case of splitting a shared runtime out of an application, and of the cost of doing so: a second control plane, a network hop and a standard API that clients must adopt. It maps to Application and Technology decisions and to a platform-capability trade-off that matters for MBA-level make-or-buy analysis. Question it raises: in your own estate, what would have to be true for a dedicated inference tier to pay back its second control plane?

## 📚 Reading plan
### From the article
- No links are cited in the article text. The author refers to earlier posts by title only (In-House LLM Serving at Netflix, and the series' first post on the API abstraction and traffic routing); search for those titles on the Netflix Tech Blog.
### To go further
- Netflix's earlier series post on the platform's API abstraction and traffic routing — the layer this inference design sits beneath.
- In-House LLM Serving at Netflix — the MSS-era post on LLM serving that the article links to conceptually.
- Open Inference Protocol (KServe V2) — the standard protocol now used as the inference API.
- NVIDIA Triton Inference Server and vLLM — the two engines the design hosts behind one frontend.
- TOGAF 9.2 — the architecture vocabulary used in the lens above.

## 🔗 Concepts
- [Model serving](/concepts/ai-ml/model-serving.md)
- [Inference throughput/latency/cost](/concepts/ai-ml/inference-tradeoffs.md)
- [Training vs inference](/concepts/ai-ml/training-vs-inference.md)
- [gRPC](/concepts/backend-systems/grpc.md)
- [Latency, throughput and tail latency](/concepts/backend-systems/latency-throughput.md)
- [Control plane](/concepts/cloud-infra/control-plane.md)
- [Scalability (vertical and horizontal)](/concepts/backend-systems/scalability.md)
- [Microservices](/concepts/architecture/microservices.md)
- [Distributed system](/concepts/backend-systems/distributed-system.md)
- [Neural networks and deep learning](/concepts/ai-ml/deep-learning.md)
- [Large language model and foundation model](/concepts/ai-ml/large-language-model.md)
- ['MLOps and LLMOps'](/concepts/ai-ml/mlops-llmops.md)
