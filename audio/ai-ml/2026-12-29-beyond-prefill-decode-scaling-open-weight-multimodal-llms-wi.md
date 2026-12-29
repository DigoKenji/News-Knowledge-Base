---
type: Narration
title: 'Beyond prefill-decode: scaling open-weight multimodal LLMs with TEPD disaggregation'
description: 'Audio episode (about 7 minutes) on the note "Beyond prefill-decode: scaling open-weight multimodal LLMs with
  TEPD disaggregation".'
narrates: /notes/ai-ml/2026-12-29-beyond-prefill-decode-scaling-open-weight-multimodal-llms-wi.md
lang: en
order: 3
est_minutes: 7
style: dialogue
notion_url: https://app.notion.com/p/445baf74172d81dfabe5d881d7396407
---
A: {Upbeat, curious, leaning in} Today's episode comes from Cloudflare, written by Kaushik Chatterjee and Kevin Flansburg. The title is "Beyond prefill-decode: scaling open-weight multimodal LLMs with TEPD disaggregation." <short pause> Why should an architect care?

B: {Calm, confident explanation with natural pauses} Because it's a clean case of a serving stack hiding several cost drivers behind one latency number. Cloudflare runs open-weight models on Workers AI, and once those models accept images, the work piles up on the same machines.

A: {Curious, a little skeptical} Piles up how? <short pause> Isn't the model just the model?

B: {Amused, relaxed} Not quite. |Mm-hmm.| Before the model does anything, text has to be tokenized, meaning split into the units the model reads. Images have to be encoded, turned into numeric vectors called embeddings. Both steps compete for the same hardware the model needs.

A: {Surprised, half laughing} So the first response gets slower?

B: {Calm, measured} Exactly. Time to first token, the delay before the answer starts, is what suffers. The authors report the slow tail of that delay dropped just under fifty-two percent after their change.

A: {Thoughtful, leaning in} So what's the big idea?

B: {Confident} Split tokenization and image encoding out of the prefill pod, into services that scale on their own. Then route each request using exact knowledge of what's already cached. Prefill is the phase where the model reads the whole prompt.

A: {Checking it landed} So the stages get separate pools, and the router gets smarter. <short pause> Got it.

B: {Warm, quick} |Right.| That's the one-line version. Let's walk through it.

A: {Curious, setting up} Quick detour first: what's prefill-decode disaggregation?

B: {Calm, confident explanation with natural pauses} Language model inference has two phases. Prefill reads the whole prompt in one heavy burst of computation. Decode then generates the answer one token at a time, leaning on memory. Disaggregation runs those phases on separate GPU pools, so each scales with its own traffic.

A: {Thoughtful} Okay. So where do tokenization and encoding come in?

B: {Explaining, patient} Tokenization breaks text into subword pieces, each mapped to an integer ID. It runs on the CPU, before any GPU work starts. The default setup uses one tokenizer worker, so one big request can hold up everyone behind it.

A: {Surprised} And the GPUs just sit there while that happens?

B: {Calm} Yes. <short pause> Encoding is the image side. A vision encoder turns each image into embeddings, and it needs GPU memory for its weights. Reserve that memory on every prefill GPU, and it sits mostly idle while the cache shrinks.

A: {Curious, leaning in} Quick detour: what's a KV cache, and why do we keep hearing about it?

B: {Calm, confident explanation with natural pauses} The KV, or key-value, cache stores the intermediate keys and values from prefill, so the model doesn't recompute them for every new token. That makes multi-turn chat cheap. It also competes with everything else for GPU memory.

A: {Thoughtful} So image work eats cache space. <short pause> Got it.

B: {Explaining} |Yeah.| And there's failure. A crash in an experimental encoder can take down a whole prefill pod, and restarting one can take several minutes.

A: {Sighing, mock dismay} Several minutes? <sigh> That's a long outage.

B: {Calm} Which is why the authors split the stages, so each can be scaled, tuned and isolated.

A: {Upbeat, leaning in} Now routing, the second big idea. What does the load balancer actually do?

B: {Explaining} It tokenizes the whole request first, which is cheap on the CPU. Then it looks for the longest run of cached pages from the start of the prompt. Pages are fixed-size chunks of the cache, each identified by a hash chain.

A: {Curious} And it knows which GPU holds them?

B: {Explaining} Cached pages can sit on one pod, or in a shared store called Mooncake. A local hit is much faster than a network read. The index tracking all of this is eventually consistent.

A: {Puzzled} Quick detour: what does eventually consistent mean?

B: {Calm} |Hmm.| Updates take time to reach every copy. So the index can briefly think a page is cached when it was just evicted. The design fails fast on that, then retries with fresher state.

A: {Thoughtful} So it's sometimes wrong, but cheap to recover from.

B: {Warm} Exactly. Now the encoder piece. The router works out each image's grid size from its dimensions alone, without decoding pixels. Then it checks the cache and skips encoding anything already covered.

A: {Surprised, half laughing} Wait, you can size it without looking at the picture?

B: {Explaining} For this model, yes. An image of one thousand twenty-four by seven hundred sixty-eight pixels becomes a nineteen by twenty-five grid. With separators, that's four hundred ninety-six token positions. Encoders then send embeddings straight to the prefill GPU.

A: {Curious, leaning in} Where would this show up in a system an architect designs?

B: {Confident} Any shared model platform where several stages hide behind one latency number. In the encoder test, the split setup reached about four times the request throughput of the baseline at thirty-two concurrent requests, and encoded about eighty percent fewer images.

A: {Skeptical} Four times, with four more GPUs? <short pause> That's not a fair fight.

B: {Calm} |Oh.| Fair point. The authors put it at about three times per active GPU, so the gain is real, just smaller.

A: {Curious} And in production?

B: {Calm, measured} After cutover, median time to first token dropped below one second, and prompt throughput rose about twenty-four percent. The authors say the traffic windows differed, so it isn't a controlled experiment.

A: {Upbeat, leaning in} Okay, now watch out. What are the traps?

B: {Explaining} The big one is session-affinity routing. Clients send a session ID so a conversation lands on one pod. A reused or wrong ID can overload a pod with unrelated requests.

A: {Thoughtful} So the router should use the cache itself, not client hints.

B: {Explaining} |Mm-hmm.| Exactly. The other trap is buffers without owner-based release. Timed-out requests left embeddings sitting in a four-gigabyte buffer, which could block all new image requests on that GPU.

A: {Thoughtful, calm} Right. <long pause> Quick recap. Stages with different bottlenecks each get their own pool. Derive what you can from metadata before doing costly work. And when routing depends on a distributed index, expect it to be wrong sometimes and plan to recover.

B: {Warm, quiet} Two recall questions for you. <short pause> First: what can the load balancer check before it calls the encoder? Second: why does the encoder transfer buffer need release rules?
