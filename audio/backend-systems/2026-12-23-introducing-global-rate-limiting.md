---
type: Narration
title: Introducing global rate limiting
description: 'Audio episode (about 6 minutes) on the note "Introducing global rate limiting".'
narrates: /notes/backend-systems/2026-12-23-introducing-global-rate-limiting.md
lang: en
order: 3
est_minutes: 6
style: dialogue
notion_url: https://app.notion.com/p/43fbaf74172d8110addbccd3716c7465
---
A: {Upbeat, curious, leaning in} Today's piece is "Introducing global rate limiting," from Cloudflare, written by Andrew Jeffery, Andrei Berlin and Daniele Molteni, published December twenty-first. <short pause> Why should an architect care?

B: {Calm, confident explanation with natural pauses} Because a limit can pass every local check and still fail the server it protects. Think of rate limiting as a bouncer counting requests per client. The trouble starts when that bouncer works in more than three hundred forty places at once.

A: {Surprised, half laughing} Wait, really? That many?

B: {Calm, confident} Yes. Cloudflare's network serves about ninety-five percent of the Internet-connected population with under fifty milliseconds of latency. Speed is excellent. Counting is the problem.

A: {Thoughtful, slowing down} Give me the thesis in plain words.

B: {Calm, confident explanation with natural pauses} Counting separately in each data center can't protect the origin server, the real machine doing the work, from traffic spread across the world. So Cloudflare counts globally, but replicates only the small share of counters actually used in several places.

A: {Nodding, checking} So global counting, but not for everything. Got it.

A: {Curious, leaning in} Start with the basics. What's rate limiting, here?

B: {Calm} It caps how many requests one client or API key can make in a time window, like ten requests per ten seconds. |Mm-hmm.| The article calls it a core security primitive, so its job is fairness and protection.

A: {Curious} Quick detour: what's anycast routing?

B: {Clear, patient} Many servers share one IP address, and the network delivers each request to the nearest one. So a user's traffic usually lands in a data center close by. That's great for speed, but it splits one customer's traffic across many local entry points.

A: {Picking up the thought} So each site only sees its own slice. <short pause> Right?

B: {Calm} |Right.| And that's where the rate limit breaks.

A: {Leaning in} Show me the breakage. Walk me through the example.

B: {Calm, explaining} The limit is ten requests per ten seconds. Six matching requests land in San Francisco, six in London. Each site counts six, under ten, so both let everything through. <short pause> The origin receives twelve.

A: {Surprised, half laughing} Twelve, against a limit of ten? <laugh>

B: {Calm} Every local check passed. The global limit quietly broke.

A: {Serious} So per-data-center counting holds for IP addresses, but not for everything?

B: {Calm, confident} Right. IP routing is geographically stable, so IP-based limits behave. They fail when rules match headers or other characteristics, or when a team wants one total cap on a path, whatever the source.

A: {Curious} So what do teams do today?

B: {Calm} Often they tune a separate threshold per data center until the origin behaves. |Oh.| That number is only loosely tied to real capacity, so a spread-out spike still gets through.

A: {Thoughtful} Makes sense. So how does the global count work without slowing every request?

B: {Calm, explaining} Matching requests are tracked immediately at the edge data center where they enter. Tiered replication then periodically aggregates the tallies across locations. Each site enforces against continuously updated totals.

A: {Curious} Quick detour: what does asynchronous mean here?

B: {Clear} No request waits for a round trip to another region. It checks the latest counter it has. The cost is that counts can lag during sharp spikes, so a few extra requests may pass.

A: {Hmm, skeptical} Then what stops those extra requests?

B: {Calm, confident} A local backstop. Each data center also checks its own count, as before, so one that crosses the limit enforces at once. If coordination fails, rules fall back to per-data-center enforcement. |Right.| Protection is never weaker than before global counting.

A: {Curious, leaning in} Replicating every counter everywhere sounds expensive.

B: {Calm} It would be. Most counters never leave their home data center. About ninety-nine percent are incremented from a single data center. So the real job is finding the rare shared one percent.

A: {Impressed} And how do they find those?

B: {Patient, explaining} They tried predicting which counters would go global. That failed, because prediction skipped real global counters and replicated local ones. So they built a cheap global registry instead.

A: {Curious} Quick detour: what's a fingerprint?

B: {Clear} It's a hash of the key, a short code much smaller than the key itself. Two keys can share one, which only causes extra replication, not catastrophe. When the same fingerprint appears from a second place, the counter is promoted and replicated up the hierarchy.

A: {Thoughtful} Where does this show up in a system I design?

B: {Calm, confident} Anywhere a control adds up to a global figure. The article's examples are API keys and session IDs, which create far more keys than IP addresses. Or a cap on total requests to one path, regardless of source.

A: {Picking up the thought} So the design question is which characteristic you count globally.

B: {Calm} Yes, and the cost follows how many places each key is really used from, not how many keys exist.

A: {Serious} What should I watch out for?

B: {Calm} First, direct fan-out. If every data center sends counters to every other, bandwidth grows with the number of sites, and smaller ones can be overloaded. The fix is tiered push: proxy, data center, region.

A: {Curious} And backpressure? Quick detour.

B: {Clear} The receiving tier signals upstream when it can't keep up, so the sender slows down. Subscribers to higher tiers get aggregated values, which keeps volume low.

A: {Hmm, wary} And the open problems?

B: {Calm} High-cardinality keys. Cardinality is just the number of distinct keys a rule creates. Session IDs and API keys produce very many, though few become global. The team also wants to shorten the propagation window before general availability.

A: {Warm, summarizing} <long pause> Quick recap. Per-data-center limits let spread-out traffic exceed an origin's intended limit while every local check passes. Global counting fixes that by replicating only the small share of counters used in several places, with a local backstop and a fallback. The core habit is to observe with a cheap registry, not predict.

A: {Playful, challenging} Two questions to chew on, Kenji. Which of your local limits quietly add up to a global number nobody watches? And when coordination fails, what does your system fall back to, and have you ever tested it?
