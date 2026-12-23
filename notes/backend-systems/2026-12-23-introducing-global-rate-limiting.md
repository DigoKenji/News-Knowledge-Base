---
type: Article Summary
title: Introducing global rate limiting
description: Per-data-center rate limits miss distributed traffic, so Cloudflare counts globally and replicates only the keys
  that need it.
resource: https://blog.cloudflare.com/global-rate-limiting
tags:
- backend-systems
- reliability
- rate-limiting
- anycast-routing
- distributed-system
- consistency-models
- caching
- replication-partitioning
- load-balancing-backpressure
- admission-control
- fault-tolerance
- scalability
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-23T06:47:00-03:00'
sources:
- resource: https://blog.cloudflare.com/global-rate-limiting
  title: Introducing global rate limiting
  author: Andrew Jeffery, Andrei Berlin, Daniele Molteni
status: stable
source_url: https://blog.cloudflare.com/global-rate-limiting
source: Cloudflare
source_type: blog
published: '2026-12-21'
domain: backend-systems
subdomain: reliability
concepts:
- rate-limiting
- anycast-routing
- distributed-system
- consistency-models
- caching
- replication-partitioning
- load-balancing-backpressure
- admission-control
- fault-tolerance
- scalability
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/43fbaf74172d8110addbccd3716c7465
---

## 🎯 Core thesis
A rate limit that counts requests separately in each data center cannot protect an origin from traffic spread across the world, so Cloudflare counts globally and replicates only the small share of counters that are actually used in several places.

## 🧭 Why the author wrote it
Rate limiting exists to stop any one actor from overusing a shared resource. Cloudflare's existing limits count per data center, so a customer's API key or session can exceed the origin's real capacity while every local check still passes. If the thesis is right, a customer can set one limit that matches what the origin can handle, on characteristics beyond IP addresses.

## Opening: the announcement (untitled in the article)
The article opens by framing rate limiting as a core security primitive that prevents overuse by any one actor and encourages fairer usage. Cloudflare describes its network as one of the largest proxy anycast networks in the world, with more than 340 data centers serving more than 500 Tbps. The authors say this lets them serve 95% of the Internet-connected population with less than 50 ms latency, and absorb very large DDoS attacks without customers noticing.

The announcement itself is that rate limits configured now apply to total traffic across all 340+ data centers, not to each data center on its own. Counters from every location are combined into one global count, and every data center enforces against it. The feature reuses the infrastructure and sliding window algorithm behind the existing rate limiting, and it is in early access as part of Advanced Rate Limiting. IP-based rules do not use global counters.

### Rate limiting
> 🔎 Added context: Rate limiting caps how many requests one client or key may make in a time window, such as 10 requests per 10 seconds. Its job is to protect shared capacity, including an origin server behind a proxy.

The article calls it a core security primitive: a control whose purpose is fairness and protection, not just throughput tuning.

### Anycast network
> 🔎 Added context: In anycast routing, many servers share one IP address and the network delivers each request to the nearest one. Cloudflare's proxies sit behind this address, so a user's traffic normally lands in a nearby data center.

The article relies on this property: the size of the network lets it absorb large attacks, and it also means one customer's traffic is split across many local points of entry.

### Global rate limiting
The new behaviour is that a rule's threshold applies to the sum of counts from all data centers. The article is explicit that this is additive to the existing sliding-window counting, not a replacement for it.

## The problem with current rate limiting
With the current Rulesets rate limiting, requests are limited at data center scope. Anycast routes each user to the nearest data center, which evaluates rules using only its local view. The article's example uses a limit of 10 requests per 10 seconds: matching requests in San Francisco below the threshold continue to the origin.

### Per-data-center counting
Each data center keeps its own counter for each rule. For IP-based limits this works well, because IP routing is geographically stable, especially over the minute-scale windows used for counting. It stops working when rules match on headers or other characteristics, or when a team wants to cap total requests to one path regardless of source IP.

### Partitioned counters and the lost global view
The article's second example makes the gap concrete. With a limit of 10 requests per 10 seconds, six matching requests in SFO and six in LHR (London) each stay below the local threshold, yet the origin receives 12 requests. Traffic spread across data centers can therefore exceed the application's intended global limit while staying under the threshold everywhere, which leaves origins unprotected against highly distributed traffic.

Cloudflare's existing DDoS protection can coordinate across data centers for distributed attacks based on IP information. It does not let customers apply custom, application-specific limits globally.

> ❌ **Anti-pattern — tuning limits per data center by trial and error:** setting a separate threshold for each data center and adjusting it until the origin behaves. **Why people do it:** the platform gives no global count, so the only available knob is a local number. **Consequence:** the limit is loosely coupled to the origin's real capacity, and a distributed spike still gets through. **Fix:** count the characteristic globally, so one threshold reflects the traffic the origin actually sees.

With the global threshold, six SFO requests and six LHR requests cross the limit together, and later requests are stopped before they reach the origin, based on the combined counts.

## How global rate limiting works
Matching requests are tracked immediately at the edge data center where they enter the network. Tiered replication periodically aggregates and synchronizes these tallies across locations, so each data center evaluates traffic against continuously updated global totals. The authors keep request latency minimal by evaluating locally and syncing deltas in the background. The cost is that global metrics can lag during sharp spikes.

### Asynchronous counting and the local backstop
Global counting is asynchronous. Requests are evaluated against the latest available counter values, not after a cross-region round trip. Counts can lag during sharp spikes, so extra requests may pass before every data center sees that the global threshold is reached.

To cover that window, each data center also checks the rule against its own local count, as today. If one data center crosses the limit before the global count catches up, it enforces at once. If global coordination is delayed or unavailable, rules fall back to per-data-center enforcement, so protection is never weaker than it was without global counting.

### Who gets access and how to use it
Global rate limiting is enabled per rule, by ticking a checkbox in the dashboard or by dropping `cf.colo.id` from the `characteristics` field through the API. It works with every field except `ip.src` and `cf.unique_visitor_id` as characteristics. Access is in early access for Advanced Rate Limiting customers, through the account team.

#### Characteristics
A characteristic is the key a rule counts on, such as an API key or session ID. The article's point is that high-cardinality keys like these are exactly where a per-data-center count fails, which is why the feature targets them.

## How we built it
The article reduces the problem to one requirement: replicate a counter and its value from one server in one data center to another server in another data center. The difficulty is doing that at the scale of 340+ data centers and tens of billions of active counters.

### Observing the geographic distribution of counters
Replicating every counter everywhere would waste bandwidth, since most counters never leave their home data center. The team used sampled request analytics to ask, for each counter, in how many data centers it was read or incremented. Because the data is heavily sampled, they computed both a pessimistic and an optimistic estimate, and both told the same story.

The key numbers are these. About 99% of counters are incremented from a single data center within their observed 10-minute and 12-hour windows. The frequency distribution falls steeply: there are over 100 times fewer keys seen in two data centers than in one, and roughly 10 times fewer again for three. The problem is therefore not replicating tens of billions of counters, but finding the roughly 1% that need replication and replicating them quickly and cheaply.

#### Counter cardinality
Cardinality is the number of distinct keys a rule creates from its characteristics. The article notes that tens of billions of active counters exist globally, with some incremented very often and others almost never.

#### Sampling-based estimation
Sampled analytics cannot count every key exactly, so the authors bound the answer with a pessimistic and an optimistic estimate. Agreement between the two gives confidence in the conclusion without exact counts.

### Discovering the global counters
The team first tried to predict which counters would become global. That failed: prediction created edge cases where a truly global counter was skipped or a local one was replicated, made capacity and accuracy hard to reason about, and was hard to explain to customers or to themselves.

They built instead a cheap global registry of all active counters that answers one question: is this counter accessed anywhere else in the world? A discovery service runs globally and collects small fingerprints (hashes) of counter keys. A central top tier collates them and records which data center each fingerprint came from. When the same fingerprint arrives from a second place, the counter is promoted and must be replicated up the hierarchy. Each data center tier forwards hashes for its data center and receives these promotions.

#### Fingerprint hashing
A hash of the key is much smaller than the key itself, so the registry can hold and compare far more keys. The article accepts collisions: two keys sharing a hash only cause extra counters to be replicated, which is not catastrophic.

#### Promotion
A promotion is the signal that a counter has been seen in more than one place and must be replicated to where it is needed. It is what reduces the replication volume to the small set that spans regions.

> ❌ **Anti-pattern — predicting which state will be global:** trying to forecast in advance which counters will need global treatment. **Why people do it:** prediction looks cheaper than observing. **Consequence:** it skips real global counters, replicates ones that cannot be global, and makes behaviour hard to explain. **Fix:** observe actual access across locations with a cheap registry, and let the observed data decide.

### Replicating the global counters
Once the set is small, it still must be moved. Sending each counter directly from one data center to more than 340 others would waste network bandwidth and could overload data centers not built for it. The team instead used a push-based tiered model.

The bottom tier runs in-process in the request proxy (FL2), so overhead on each request stays minimal. Periodically it syncs delta updates and requests for values up to the data center tier, which mostly aggregates them before syncing to the top tier, the region. The region tier then shares information peer-to-peer. Updates flow up the hierarchy, and lower tiers subscribe to counters in higher tiers to receive lower-volume aggregated values, applying backpressure when they cannot keep up. The system is asynchronous, so a machine failure leaves it working on local data. It is also fully in memory, and a cache policy plus each counter's expiry time decide which counters to keep when memory is limited.

#### Push-based tiered replication
Data moves up a hierarchy (proxy, data center, region) as deltas, rather than from every node to every other node. This spreads the work and limits fan-out. The trade-off is propagation delay, which the article accepts.

#### Backpressure
A receiving tier signals upstream when it cannot keep up, so the sender slows down instead of overwhelming it. Subscribers to higher tiers receive aggregated values, which keeps the volume low.

#### In-memory counters with cache eviction
Keeping counters in memory makes access fast, but memory is limited. A cache policy keeps the most useful counters, and each counter's expiry time guides eviction, so stale counters are dropped.

> ❌ **Anti-pattern — direct fan-out replication:** each data center sends its counters straight to every other data center. **Why people do it:** it is the simplest design to draw. **Consequence:** bandwidth grows with the number of data centers, and smaller or older sites can be overloaded. **Fix:** a tiered push model that aggregates at each level and lets lower tiers subscribe to what they need.

## What's next
Reaching general availability means solving problems that appear only at full scale. Rules on high-cardinality characteristics, such as session IDs or API keys, produce very many keys for the discovery service to fingerprint, though few of them ever become global. The team also wants to shorten the propagation window, so that a counter seen in several data centers is enforced globally before a spike gets through. Both goals must be met while replication stays reliable across more than 340 data centers on different hardware.

Longer term, the plan is general availability for Advanced Rate Limiting and Workers. Until then, access is through the account team.

### High-cardinality characteristics
Session IDs and API keys create far more keys than IP addresses, so the discovery and counting cost grows even though most keys stay local. This is the scaling pressure the article names as the main open problem.

### The propagation window
The window is the time between a counter being seen in several places and every data center enforcing the global threshold. Shrinking it reduces how many requests can pass during a spike.

## Acknowledgments
The authors say the project took almost a year of effort from many people. They credit contributors to the early stages and initial version, product insight that guided the project, the discovery service built during an internship, the integration with FL2, and the leadership and support behind the work.

## 🧠 Mental models
### Find the rare shared keys
**The model:** most counters are used in one place, so the cost of global coordination is set by the small share that spans places, not by the total number of keys.
**How to apply it:** before designing replication, measure how many locations each key is actually used from, and replicate only the keys that cross that threshold.

### Count locally, reconcile in the background
**The model:** decisions use the latest local view, while global totals arrive asynchronously and may lag during spikes.
**How to apply it:** accept bounded staleness for global aggregates, keep a local check as a backstop, and make the lag an explicit part of the design.

### Fall back to the weaker local rule, not to nothing
**The model:** when coordination breaks, the system returns to the older per-location enforcement, so it is never less protected than before the feature existed.
**How to apply it:** for any new distributed control, define the degraded mode as the previous behaviour and test that it is reached when the coordinator is unavailable.

### Register first, predict never
**The model:** a cheap registry that answers "have we seen this elsewhere?" beats a forecast of which items will matter.
**How to apply it:** when a decision depends on usage you cannot predict, collect cheap signals (hashes, counts) and let observed promotion drive the action.

## 🔑 Key takeaways
- Per-data-center rate limits let traffic spread across locations exceed an origin's intended limit while every local check still passes; the article's example is 12 requests reaching the origin against a limit of 10.
- Global rate limiting sums matching requests across more than 340 data centers and enforces one threshold, but only for characteristics beyond IP addresses such as API keys and session IDs.
- About 99% of counters are incremented from a single data center in the observed 10-minute and 12-hour windows, so replicating only the shared minority is the core of the design.
- Predicting which counters will become global failed in practice; a cheap global registry of key fingerprints that records promotions worked instead.
- Replication is push-based and tiered (proxy, data center, region), with backpressure and in-memory caching, so no data center has to send to all 340+ others.
- Global counts are asynchronous and can lag during sharp spikes, so each data center also enforces its local threshold, and the system falls back to per-data-center enforcement when coordination is unavailable.
- Remaining open problems are high-cardinality keys and the propagation window, which must shrink before general availability.

## 🏛️ For Kenji
Staff-level architecture work often meets this shape: a control that is correct locally but wrong globally, where the fix is an asynchronous global view with a local backstop. The article's most transferable move is replacing prediction with cheap observation, and sizing replication by how many places a key is actually used. A question it raises for your own designs: which of your local limits or quotas silently sum to a global figure nobody is watching, and what degraded mode do they fall back to when the coordinator fails? (This is an interpretation, not the author's.)

## 📚 Reading plan
### From the article
- [DDoS threat report 2025 Q4](https://blog.cloudflare.com/ddos-threat-report-2025-q4) — the scale of distributed attacks that the network is built to absorb.
- [sliding window algorithm post](https://blog.cloudflare.com/counting-things-a-lot-of-different-things/) — the counting method that global rate limiting reuses.
- [how we make sense of too much data](https://blog.cloudflare.com/how-we-make-sense-of-too-much-data/) — how sampled analytics support estimates at internet scale.
- [FL2](https://blog.cloudflare.com/20-percent-internet-upgrade/) — the request proxy where the bottom replication tier runs.
- [rate limiting rules documentation](https://developers.cloudflare.com/waf/rate-limiting-rules/) — which characteristics you can match and how rules are configured.
### To go further
- Consistency models, from eventual to linearizable — to judge what a lagging global counter guarantees.
- Anycast routing and its effect on where traffic lands — to see why IP-based limits stay local.
- Hash-based sets and fingerprinting with collisions — to reason about the registry's false positives.
- Backpressure in tiered and streaming systems — to design the subscription model between tiers.

## 🔗 Concepts
- [Rate limiting](/concepts/backend-systems/rate-limiting.md)
- [Anycast routing](/concepts/backend-systems/anycast-routing.md)
- [Distributed system](/concepts/backend-systems/distributed-system.md)
- [Consistency models](/concepts/backend-systems/consistency-models.md)
- [Caching](/concepts/backend-systems/caching.md)
- [Replication and partitioning (sharding)](/concepts/backend-systems/replication-partitioning.md)
- [Load balancing and backpressure](/concepts/backend-systems/load-balancing-backpressure.md)
- [Admission control](/concepts/backend-systems/admission-control.md)
- [Fault tolerance and redundancy](/concepts/backend-systems/fault-tolerance.md)
- [Scalability (vertical and horizontal)](/concepts/backend-systems/scalability.md)
