---
type: Article Summary
title: 'Beyond prefill-decode: scaling open-weight multimodal LLMs with TEPD disaggregation'
description: Splitting tokenization and vision encoding from prefill, with exact cache-aware routing, cut Cloudflare's p95
  TTFT 51.9% and raised throughput 24.2%.
resource: https://blog.cloudflare.com/tepd-disaggregation
tags:
- ai-ml
- prefill-decode-disaggregation
- kv-cache
- model-serving
- tokenization
- caching
- load-balancing-backpressure
- consistency-models
- open-weight-model
- kv-cache-aware-routing
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-29T06:47:00-03:00'
sources:
- resource: https://blog.cloudflare.com/tepd-disaggregation
  title: 'Beyond prefill-decode: scaling open-weight multimodal LLMs with TEPD disaggregation'
  author: Kaushik Chatterjee and Kevin Flansburg
status: stable
source_url: https://blog.cloudflare.com/tepd-disaggregation
source: Cloudflare
source_type: blog
published: '2026-12-23'
domain: ai-ml
concepts:
- prefill-decode-disaggregation
- kv-cache
- model-serving
- tokenization
- caching
- load-balancing-backpressure
- consistency-models
- open-weight-model
- kv-cache-aware-routing
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/445baf74172d81dfabe5d881d7396407
---

## 🎯 Core thesis
Splitting tokenization and vision encoding out of the prefill pod into independently scalable services (TEPD disaggregation), combined with routing on exact token-level cache knowledge, lowers time to first token and raises throughput for multimodal LLM serving.

## 🧭 Why the author wrote it
Open-weight models now accept images natively, and on Cloudflare's Workers AI the CPU tokenization and GPU vision-encoder work compete with prefill on the same pod, inflating TTFT and eating KV cache memory. If the thesis holds, each stage can be scaled, tuned and failed on its own, so a burst of large images no longer forces more expensive prefill GPUs.

## Introduction
Workers AI hosts serverless endpoints for frontier open-weight LLMs, including GLM 5.3, Inkling 2 Small, Gemma 4 26B and DeepSeek-V4.1-Flash-1214. Cloudflare had already adopted prefill-decode (PD) disaggregation, which lets compute-bound prefill and memory-bound decode scale independently based on real traffic. The full inference pipeline has more stages than that. Before prefill can start, the input must be converted into tokens, usually on the CPU, and this can contribute significantly to time to first token (TTFT) when large requests compete for tokenization resources. Native multimodal models add a second problem: image preprocessing and vision encoders compete with the language model for GPU memory, which reduces the KV cache and can cause out-of-memory errors on large inputs.

The authors' answer is tokenize-encode-prefill-decode (TEPD) disaggregation. They separate tokenization and vision encoding into independently scalable services, plan to apply the design to every model on the service, and first implemented and benchmarked it on DeepSeek-V4.1-Flash-1214. The tokenizer runs entirely on CPUs, and four single-GPU encoder replicas support the whole production deployment. The architecture also enables KV cache-aware routing without session affinity hints, and it skips redundant image preprocessing and encoding on cached requests. In production the authors report a 51.9% reduction in p95 TTFT and 24.2% more prompt tokens per second.

## Understanding tokenization and encoding
A request that contains text and images cannot be fed to the model directly. Both must first become numerical representations, called embeddings, that the model can process.

Figure (diagram, described from the image): a chat request (text plus image) goes through a chat template, which adds role tags and an image marker, and then through the tokenizer, which maps the prompt to token IDs. The result is a prompt token sequence of text, image slots and text. The image also goes to an image processor, which has a processor cache, and that step tells the tokenizer output how many image slots to reserve. Image tensors go to the vision encoder, which has an encoder cache. A KV prefix cache lets prefill skip the cached prefix. The prefill embeddings are text, vision and text.

The chat template formats messages, tool definitions and other request parameters into one text prompt. A tokenizer then breaks that text into tokens, which can be words, parts of words or single characters, and assigns each token a numerical ID. Each image is represented by a special placeholder that marks its position in the prompt.

### Tokenization
Tokenization splits text into the units a language model reads and writes, usually subword pieces learned from data, and it sets the model's input vocabulary. Each token maps to an integer ID, and the model looks up a learned embedding for each ID. It matters for serving because the step runs on the CPU before any GPU work starts, so it adds latency that does not show up in GPU utilization.

### Embeddings
An embedding is a learned vector of numbers that represents a unit of input. For text, the language model looks up one embedding per token. For images, the vision encoder processes the raw image and produces embeddings directly. Both produce vectors of the same dimensionality, which is what allows the image embeddings to be inserted into their reserved positions in one sequence.

### Attention and the KV cache
During prefill, the model uses attention to work out how the parts of the input relate to each other. While it does this, it computes and stores intermediate keys and values in the key-value (KV) cache. During decode, the model reuses those stored keys and values to attend to each new token without reprocessing the whole prompt. The cache is what makes multi-turn serving cheap, and it is also what competes with other GPU memory users.

### Caching opportunities
Imagine uploading a chart and asking a series of questions about it. Each request resends the chart and the growing conversation, so ideally only the new messages need processing. There are three places to reuse earlier work:

* **Image metadata cache:** avoids resizing and normalizing the same image again.
* **Image embeddings cache:** avoids running the image through the vision encoder again.
* **KV cache:** avoids repeating prefill for the part of the conversation already processed.

Cloudflare shares the KV cache across prefill pods using Mooncake. The image processor and vision encoder caches, however, are local to each pod. Before the change, a request routed to another pod could repeat image preprocessing and encoding even when the conversation history was in the distributed KV cache. For requests with many large images, this repeated work could significantly increase TTFT.

### The challenges of monolithic inference
Caching does not solve the problem that tokenization, encoding and prefill on one pod create four other issues.

#### Request queueing
Tokenization is CPU-intensive. With a single tokenizer worker, which is the default for most open-source inference engines such as vLLM, one large request can delay every request behind it, even when those are small. While tokenization is the bottleneck, GPUs sit idle waiting for the CPU to prepare the next batch.

> ❌ **Anti-pattern — single shared tokenizer worker:** running tokenization in the same process as inference with one worker. **Why people do it:** it is the default configuration and it works at low load. **Consequence:** one long prompt stalls the queue and leaves GPUs idle. **Fix:** give tokenization its own scalable CPU pool.

#### GPU memory usage
The vision encoder needs GPU memory for its weights, intermediate activations and cached embeddings. Reserving that memory sets the ceiling on supported image input sizes, but it reduces the memory left for the KV cache. In production, large multimodal requests arrive sporadically at each prefill pod, so the dedicated encoder memory sits mostly idle on average. The result is a trade-off between supporting larger inputs and keeping KV cache memory.

> ❌ **Anti-pattern — static encoder memory on prefill pods:** reserving encoder memory on every prefill GPU. **Why people do it:** the encoder runs next to the model, so it looks simplest. **Consequence:** the reserved memory is idle most of the time and the KV cache shrinks. **Fix:** move the encoder to its own pool, sized for image traffic.

#### Failure isolation
Image processing adds failure modes. Most errors affect only one request, but a fatal failure can take a whole prefill pod out of service and interrupt unrelated requests. This happened when new encoder implementations were deployed for novel model architectures. Restarting a prefill pod can take several minutes to reload weights and initialize the inference engine.

> ❌ **Anti-pattern — co-located failure domains:** letting an experimental encoder share a process with prefill. **Why people do it:** it avoids a network hop and a separate deployment. **Consequence:** a crash in the encoder takes down prefill for unrelated requests, and recovery costs minutes. **Fix:** isolate the encoder so its failures stay within its own pool.

#### Scaling
A workload of long text prompts needs tokenization capacity but no encoder. A workload of many high-resolution images needs a lot of encoder capacity. When the stages run together, scaling any one of them means scaling all of them, including the expensive prefill GPUs.

To address these four challenges, the authors separated tokenization and vision encoding from prefill so that each stage can be scaled, optimized and isolated independently.

## Enabling disaggregated tokenization and encoding
In the new architecture, a custom load balancer written in Rust orchestrates tokenization, encoding, prefill and decode.

Figure (diagram, described from the image): an API request reaches the load balancer, which computes image grids and routes requests. The load balancer sends text and image grids to the tokenizer (CPU), which returns token IDs. It sends page hashes to KV Lookup, the cache index, which returns cached prefixes. Images outside the cached prefix go to the vision encoder (GPU), which sends vision embeddings straight to the prefill GPU. Token IDs and image positions go to both prefill and decode. Prefill exchanges KV data with Mooncake, the shared KV cache, and passes the KV cache to decode (GPU), which outputs generated text. Mooncake and prefill publish cache events to KV Lookup.

The tokenizer service runs vLLM's `launch render` entrypoint. It performs chat templating and tokenization without loading model weights or starting an inference engine. Reusing vLLM's own preprocessing pipeline keeps tokenization consistent across services and avoids maintaining a separate implementation as vLLM changes. The service returns the full token ID sequence, plus the position and length of each image placeholder.

To reserve the right number of positions per image, the tokenizer needs the dimensions of the image's visual feature grid. vLLM supports metadata-only image requests for DeepSeek-V4.1-Flash-1214, which replace each image with its grid dimensions and a hash of its contents. The authors extended this to vLLM's standalone renderer for the tokenizer service.

Two alternatives were rejected. Sending the image to the tokenizer for preprocessing would duplicate work and move large payloads. Getting the grid from the encoder would mean encoding before knowing whether a KV cache hit makes encoding unnecessary.

> ❌ **Anti-pattern — encode-first routing:** encoding every image before deciding where the request goes. **Why people do it:** the encoder is the only component that knows the grid size. **Consequence:** the encoder does work even when the cache would have covered the image. **Fix:** derive the grid from image dimensions in the load balancer, so the cache check can happen before encoding.

Because DeepSeek's grid size depends on the image's dimensions and not its contents, the load balancer can reproduce the model's image-sizing algorithm and read the dimensions from the image header without decoding pixels. For example, a 1024 × 768 image produces a 19 × 25 grid of visual features, which occupies 496 token positions once row separators and image delimiters are included. This lets the system tokenize the whole request and determine the KV cache hit before calling the encoder.

### KV cache-aware routing
With the full token sequence in hand, the load balancer can estimate how much of the prompt each prefill GPU can reuse before routing. Previously it used an approximate token count and the account's historical average cache-hit rate to estimate prefill time. A major source of error was clients moving long conversations to Workers AI when another provider ran out of capacity. Without the exact tokens and a look at the cache contents, the cache hit is very hard to predict.

#### Pages and hashing
vLLM organizes the KV cache into fixed-size pages. The load balancer reproduces vLLM's hashing algorithm, combining each page's token IDs, any image identifiers and the previous page's hash. The result is a chain of hashes that identifies each prefix. The load balancer then looks for the longest cached prefix, meaning the longest run of matching pages from the start of the prompt.

#### Cache tiers: L1, L2, L3
The cache has two places to look. L1 and L2 are GPU memory and host DRAM on individual prefill pods. To reuse those pages, the request must go to the pod that holds them. L3 is Mooncake, the distributed KV cache. Any prefill pod can read from it, but the pages must be copied over the network into GPU memory.

An L1 hit saves considerably more time than the network transfer alone. In an early staging test, the median Mooncake read took 8 ms. Yet requests that needed a read took a median of 486 ms from arrival to scheduling, compared with 11 ms for local hits. The extra time came from waiting four to five prefill scheduler steps instead of one. In that vLLM version, the scheduler sent the read to the worker with the next batch and learned of completion in a later batch's results. The team patched the Mooncake connector to start the read as soon as vLLM allocates destination pages, and the worker now reports completion straight to the scheduler, so short reads can finish within the same step.

#### KV Lookup
Querying every prefill pod and the Mooncake metadata service for each request would be slow. Instead the authors built KV Lookup, a Rust service that keeps an eventually consistent index of cached pages. It subscribes to ZeroMQ events that vLLM and Mooncake publish as they add and remove pages. Given a request's page hashes, it returns the length of the cached prefix on each GPU and in Mooncake. During rollout, each KV Lookup replica tracked about 745 million Mooncake cache keys in roughly 10 GiB of RAM, using compact 64-bit hashes, with a p95 lookup latency of 5 ms.

#### Estimating prefill time
Knowing how many pages must be fetched from Mooncake helps estimate load time. To estimate prefill per pod, the system uses the exact prompt length and the predicted cache hits for each GPU. Inspired by DeepInfer, it accounts for:

* The number of cached tokens to load from Mooncake.
* The number of uncached tokens.
* The quadratic cost of attention over the context length.
* The scheduler step overhead based on batch size.
* Any requests already in the prefill queue.

Comparing these costs lets the router minimize per-request TTFT, spread work evenly and avoid building queues inside individual prefill pods. Clients no longer need to send session affinity headers for efficient routing.

> ❌ **Anti-pattern — session-affinity routing:** clients send a session ID so that all of a conversation lands on one pod. **Why people do it:** it is simple and needs no cache index. **Consequence:** an inaccurate or reused session ID can send unrelated requests to the same pod and overload it. **Fix:** route on exact page hashes, so the router sends a request where its prefix is already cached, without client hints.

> ❌ **Anti-pattern — approximate cache estimates:** estimating prefill time from an approximate token count and the account's historical cache-hit rate. **Why people do it:** exact tokenization seems costly at routing time. **Consequence:** long conversations from other providers break the estimate, so TTFT predictions and placement are poor. **Fix:** tokenize first, which is cheap on CPU, then check the actual cache contents.

### Improving disaggregated vision encoding
A key optimization is skipping re-encoding for images fully covered by a reusable KV cache prefix. The load balancer sends the remaining images in parallel to the encoder service, which runs vLLM in `--mm-encoder-only` mode. DeepSeek's vision transformer is a self-contained part of the model, so it can be served on dedicated GPUs without loading the language model.

The encoder does not return vision embeddings to the load balancer. It transfers them directly into the selected prefill pod's GPU memory, using vLLM's Encoder Cache (EC) Connector and Mooncake's remote direct memory access (RDMA) transport. The load balancer gives each image a unique transfer ID, so the prefill pod can match incoming embeddings to their requests.

In parallel, the load balancer sends a metadata-only request with the token IDs, image positions and image transfer information to the prefill and decode pods. This avoids repeated tokenization and image preprocessing on either pod. It also lets prefill begin loading cached KV pages and processing the prompt without waiting for every image to finish encoding.

KV Lookup's view is eventually consistent, so it can wrongly predict a cache hit. For example, a cached prefix may be evicted after the system has decided to skip encoding an image. When that happens, the prefill pod detects the missing embedding and fails fast. The load balancer then retries the request with a more current view of the cache.

### Managing the encoder transfer buffer
Each prefill GPU reserves a 4 GiB buffer for vision embeddings, which can arrive before vLLM schedules the request. Testing revealed a leak in vLLM's Mooncake EC Connector. If a request timed out while waiting for its last image, the embeddings already received could stay in the buffer indefinitely. Over time the buffer could fill and stop the GPU from accepting new image requests. The authors submitted an upstream fix that releases embeddings when a request ends, unless another active request still needs them.

> ❌ **Anti-pattern — buffers without owner-based release:** holding transferred embeddings until a timeout or never. **Why people do it:** the buffer is shared, so releasing it per request is easy to forget on error paths. **Consequence:** a few timed-out requests can fill the buffer and block all new image requests on that GPU. **Fix:** release embeddings when the request ends, unless another active request still references them.

## Results
The authors measured the tokenizer service separately from GPU inference. Each CPU replica ran one vLLM renderer worker with three vCPUs, and used fastokens 0.3.5, a Rust-backed byte-pair encoding (BPE) tokenizer, to reduce tokenization overhead. The test prompts were 64K-token prompts curated from 16 public-domain books, distributed evenly across replicas.

### Tokenizer disaggregation
The request rate was raised until the queue began to grow, then three 60-second trials ran at a lower rate. Throughput scaled almost linearly, from 5.25 million input tokens per second with one replica to 29.13 million with six.

Figure (table, read from the image): tokenizer throughput with 3 vCPUs per replica.

| Replicas | Input tokens per second (millions) |
|---|---|
| 1 | 5.25 |
| 2 | 9.97 |
| 4 | 18.90 |
| 6 | 29.13 |

The figure caption notes that a dashed line shows how throughput would scale if each replica added the same capacity as the first.

The full API was then tested with four H200s for prefill and eight for decode. Cache-aware routing was disabled, and the GPU caches were primed so each prompt needed only about 64 tokens of prefill. Each request generated eight tokens. With 64K prompts, two renderers matched the throughput of local tokenization at 104 requests per second, with a p95 wait for a renderer worker under 1 ms. Adding more replicas gave no further throughput gain.

For million-token prompts at 4.5 requests per second, p50 TTFT rose from 1.01 seconds with local tokenization to 1.43 seconds with two renderers. In a separate test, one renderer spent an average of 10 ms tokenizing a million-token prompt and 73 ms converting the token IDs to JSON. The benefit in production is that the token IDs exist before a prefill GPU is chosen, so each request can go to a GPU that already holds its cached prefix.

### Encoder disaggregation
The team deployed the baseline PD deployment next to the new TEPD architecture. Both used a single 4xH200 prefill pod and a single 8xH200 decode pod. The TEPD setup added four 1xH200 encoder replicas and four CPU-only tokenizer replicas. The test replayed 512 MP-DocVQA questions, each with four to six document pages, at concurrency levels of 4, 16 and 32. Each level ran three trials, with eight output tokens per request.

Figure (table, read from the image): PD (12 GPUs) vs TEPD (16 GPUs), warm KV cache.

| Concurrent requests | PD req/s | TEPD req/s | PD p90 TTFT (s) | TEPD p90 TTFT (s) | PD images encoded | TEPD images encoded |
|---|---|---|---|---|---|---|
| 4 | 5.94 | 13.92 | 0.94 | 0.28 | 1,487 | 291 |
| 16 | 13.40 | 44.47 | 1.92 | 0.37 | 1,496 | 251 |
| 32 | 17.02 | 70.81 | 3.16 | 0.49 | 1,485 | 278 |

The figure covers three runs and 7,758 submitted images per point, with p90 TTFT averaged across runs.

At four concurrent requests, TEPD delivered 2.3x the request throughput of PD. At 32 it reached 4.2x, or 3.1x per active GPU, since TEPD used 16 GPUs against PD's 12. The p90 TTFT fell 84%, from 3.16 seconds to 0.49 seconds. Both configurations reused 99.36% of prompt tokens. At 32 concurrent requests, TEPD encoded 278 images instead of 1,485, an 81% reduction.

### KV cache-aware routing results
The new router was compared with the previous one on the QuALITY benchmark, which has 2,086 questions across 115 articles, with several questions per document. Because the article comes before each question, all requests about the same article share an exact prefix. That makes cache hit improvements easy to measure.

Figure (table, read from the image): QuALITY benchmark at 48 concurrent requests.

| Metric | Previous router | KV cache-aware router | Relative change |
|---|---|---|---|
| GPU cache hits (L1), share of prompt tokens | 58.2% | 87.3% | +50.0% |
| Mooncake loads (L3), share of prompt tokens (lower is better) | 33.2% | 5.0% | -84.9% |
| Mean engine queue time | 83 ms | 13 ms | -84.3% |
| p90 prefill time | 593 ms | 448 ms | -24.5% |
| p90 time to first token | 783 ms | 698 ms | -10.9% |

The figure notes that Mooncake loads are a share of all prompt tokens, and that the p50 TTFT was unchanged.

The full validation set was run five times at 48 concurrent requests. KV cache-aware routing raised the GPU cache hit rate from 58.2% to 87.3%. With more prompt tokens already in GPU memory, only 5.0% had to come from Mooncake, down from 33.2%. Engine queue time fell by 84%.

## TEPD in production
After production traffic for DeepSeek-V4.1-Flash-1214 moved to TEPD, p50 TTFT dropped below one second. p95 TTFT fell 51.9%, from 10.31 seconds to 4.96 seconds. Prompt throughput rose 24.2%, and p99 wait in the prefill queue fell by half, from 4.43 to 2.20 seconds.

Figure (table, read from the image): production, before vs after cutover.

| Metric | Before | After | Relative change |
|---|---|---|---|
| Time to first token, p50, all requests | 1.19 s | 0.92 s | -22.8% |
| Prefill queue time, p99, all requests | 4.43 s | 2.20 s | -50.4% |
| L1 cache hit rate (GPU memory) | 33.84% | 51.02% | +50.7% |
| L3 cache hit rate (Mooncake, on L1 misses) | 76.05% | 85.69% | +12.7% |
| Prompt throughput, tokens per second | 5.34M | 6.63M | +24.2% |

The figure covers Workers AI production traffic on December 9 and 10. TEPD handled 0.8% of requests before cutover and about 89% after. The traffic mix and fleet size differed between the two windows, so the comparison is not a controlled experiment.

With KV cache-aware routing, 51% of prompt tokens were found in the prefill GPU's local cache (L1), up from 34%. For tokens that missed L1, 86% could be reused from Mooncake (L3), up from 76%. The system also avoided redundant encoder calls for multimodal requests whose prefixes were already cached, skipping 92.36% of encodings.

## What's next
The authors describe TEPD as an extension of traditional PD disaggregation that improves throughput and tail latency for multimodal models. They plan to disaggregate tokenization and encoding, where applicable, across the rest of their catalog over the coming weeks. They are also working on upstream vLLM patches for the scheduling and Mooncake L3 loading issues described above, and on upstreaming changes with the SGLang team so that TEPD can run in that open-source engine. Finally, they hope to write soon about further load-balancing changes inspired by DeepInfer.

## 🧠 Mental models
### Separate by bottleneck, scale by bottleneck
**The model:** each stage of inference is limited by a different resource, such as CPU for tokenization, GPU compute for the encoder, and memory bandwidth for decode. When stages are coupled, a spike in one forces you to scale all of them, including the expensive GPUs.
**How to apply it:** list the pipeline stages with their dominant resource, give each its own pool, and scale each pool on its own signal, such as tokenizer replicas for text-heavy traffic and encoder replicas for image-heavy traffic.

### Derive what you can from metadata, not content
**The model:** when a decision depends only on a header or a hash, make it before doing expensive work on the content.
**How to apply it:** reproduce the model's sizing rule in the router so it reads image dimensions from the header, and use a content hash as the image's cache identity. This lets the router check the cache before encoding anything.

### Fail fast on stale knowledge, then retry with fresher state
**The model:** a distributed index is only eventually consistent, so some predictions will be wrong. The design goal is to make the wrong prediction cheap to detect and safe to retry.
**How to apply it:** when a prefill pod finds a missing embedding, it fails immediately and the load balancer retries with a newer view of the cache. Apply the same pattern to any cache index that routing decisions depend on.

## 🔑 Key takeaways
- With the default single tokenizer worker, one large request delays every request behind it, and GPUs sit idle while the CPU catches up.
- DeepSeek's image grid depends on dimensions alone, so the load balancer can tokenize a request and check the cache before calling the encoder.
- Exact token-level routing raised the GPU cache hit rate from 58.2% to 87.3% in the QuALITY test at 48 concurrent requests, and cut engine queue time by 84.3%.
- Separate encoder GPUs gave 4.2x the request throughput of the PD baseline at 32 concurrent requests, and encoded 81% fewer images (278 instead of 1,485).
- In production, TEPD cut p95 TTFT by 51.9%, from 10.31 seconds to 4.96 seconds, and raised prompt throughput by 24.2%, though the traffic windows differed.
- An eventually consistent cache index is acceptable when stale predictions fail fast and the request can be retried with fresher state.
- Shared resources such as the encoder transfer buffer need explicit release rules, since a leak on timed-out requests could stop a GPU from accepting new image requests.

## 🏛️ For Kenji
This is an interpretation, not the authors' claim. The case shows a request path decomposed by resource bottleneck, a pattern that applies when a shared GPU or model-serving platform hides several cost drivers behind one latency number. The move from approximate estimates to exact, cheap-to-compute signals in the routing layer is also worth borrowing for any system where placement decisions depend on state. The question it raises for your work: which stages in your team's serving or data pipelines are coupled in the same way, and what metric would show the coupling before you split them?

## 📚 Reading plan
### From the article
- [Efficiently serve frontier LLMs with Workers AI](https://blog.cloudflare.com/workers-ai-large-models/) — the earlier post on serving large models, which this architecture extends.
- [High-performance LLMs: prefill-decode disaggregation](https://blog.cloudflare.com/high-performance-llms/#prefill-decode-pd-disaggregation) — the two-pool design that TEPD builds on.
- [vLLM PR 62802](https://github.com/vllm-project/vllm/pull/62802) — metadata-only image requests that the tokenizer service depends on.
- [DeepInfer data-parallel load balancing](https://github.com/deepseek-ai/deepinfer/blob/a679bb86ce36e883a98a97733492b686e5b9a08e/doc/inference_deployment_qa.md#data-parallel-load-balancing) — the load-balancing ideas behind the prefill-time estimate.
- [vLLM PR 72012](https://github.com/vllm-project/vllm/pull/72012) — the upstream fix for the encoder transfer buffer leak.
- [Try it out on Workers AI](https://developers.cloudflare.com/workers-ai/models/deepseek-v4.1-flash-1214/) — the hosted DeepSeek-V4.1-Flash-1214 endpoint that runs TEPD on vLLM.
### To go further
- vLLM's `launch render` entrypoint — how chat templating and tokenization can run without loading weights.
- Mooncake distributed KV cache — the shared L3 store and its RDMA transfer model.
- vLLM Encoder Cache connectors — how encoder outputs reach a prefill GPU's memory directly.
- Eventually consistent indexes built from event streams — how KV Lookup tracks cache state.
- Prefill-decode disaggregation in general — the background for splitting one inference pipeline into pools.

## 🔗 Concepts
- [Prefill-decode disaggregation](/concepts/ai-ml/prefill-decode-disaggregation.md)
- [KV cache](/concepts/ai-ml/kv-cache.md)
- [Model serving](/concepts/ai-ml/model-serving.md)
- [Tokenization](/concepts/ai-ml/tokenization.md)
- [Caching](/concepts/backend-systems/caching.md)
- [Load balancing and backpressure](/concepts/backend-systems/load-balancing-backpressure.md)
- [Consistency models](/concepts/backend-systems/consistency-models.md)
- [Open-weight model](/concepts/ai-ml/open-weight-model.md)
- [KV-cache-aware routing](/concepts/ai-ml/kv-cache-aware-routing.md)
