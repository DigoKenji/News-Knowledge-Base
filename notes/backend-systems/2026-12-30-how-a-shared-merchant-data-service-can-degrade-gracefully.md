---
type: Article Summary
title: How a shared merchant data service can degrade gracefully
description: A shared read service degrades gracefully only when every cache fallback is bounded, callers are isolated by
  business impact, and stale data is freshness-limited.
resource: https://engineering.grab.com/shared-merchant-data-service
tags:
- backend-systems
- cascading-failure
- retry-storm
- circuit-breaker
- admission-control
- load-shedding
- caching
- latency-throughput
- fault-tolerance
- rate-limiting
- bulkhead
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-30T06:47:00-03:00'
sources:
- resource: https://engineering.grab.com/shared-merchant-data-service
  title: How a shared merchant data service can degrade gracefully
  author: Kang Huang
- resource: https://www.infoq.com/news/2026/12/grab-merchant-data-resilience
  title: Grab Redesigns Shared Merchant Data Service to Contain Cascading Failures
  author: Leela Kumili (InfoQ)
status: stable
source_url: https://engineering.grab.com/shared-merchant-data-service
source: Grab Engineering
source_type: blog
published: '2026-11-18'
domain: backend-systems
concepts:
- cascading-failure
- retry-storm
- circuit-breaker
- admission-control
- load-shedding
- caching
- latency-throughput
- fault-tolerance
- rate-limiting
- bulkhead
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/446baf74172d8114b610d36a14880b29
---

## 🎯 Core thesis
A shared read service degrades gracefully only when every fallback to a shared dependency is bounded, callers are isolated by business impact, and stale data is served only inside an explicit freshness window.

## 🧭 Why the author wrote it
The merchant data service (MDS) suffered a localized cache glitch that spread into database exhaustion and a drop in availability. The trigger was small; the damage came from each layer passing more work downstream. If the thesis is right, the fix is not a better cache alone but explicit limits on what every layer does when the cache fails.

## Introduction
The introduction sets the stakes. Cache reads began to time out, fallback requests added pressure to the database, and availability fell. The trigger was localized, and the broader impact came from how each layer responded. The central lesson is that a fallback is not a safety net unless its work is bounded.

### Fallback amplification
A fallback is a second path that takes over when the first path fails. If the fallback has no budget, its load is unbounded and lands on whatever sits behind it, so the failure grows instead of being contained. The article's framing is that the same local fault can stay small or become a system-wide problem, depending on whether each layer caps the work it forwards. Treat every fallback as a source of load that needs its own limit.

## The merchant data service and its cache
MDS is a shared read service for merchant information. Client applications ask questions such as "Is this outlet open?", "Does this merchant accept orders manually?", and "What are this merchant's settings?". It supports many product and operational workflows and handles high-volume, read-heavy traffic. Merchant data changes less often than it is read, so MDS uses a cache-aside design.

> 🖼️ **Figure (described):** Figure 1 (the design BEFORE the fix): six callers (order, cashier, partner, ads, operation services and batch jobs) share one circuit breaker, one Redis connection pool and one database connection pool.

In normal operation this works well. The database sees only cache misses, which are a small fraction of traffic. The design depends on one assumption that is rarely written down: cache failures look like cache misses only occasionally. Without bulkheads, the service is like an undivided ship, where a small hull breach (a minor cache glitch) floods every compartment and sinks the vessel under a database load it was never built to carry.

### Cache-aside design
> 🔎 Added context: In cache-aside, the application checks the cache first, reads the database only on a miss, and writes the result back to the cache. The database therefore sees only the share of traffic the cache does not serve.

Cache-aside suits data that is read often and changes rarely, such as merchant settings. The cache is filled by the application rather than by the database, so the application decides what is cached and for how long. The benefit is low database load in normal operation. The cost is that the application must handle a cache failure itself, which the article shows was not planned for.

### The hidden assumption: cache failures look like misses
The design treats a cache failure and a cache miss the same way. That is safe only while failures are rare and brief. When Redis is slow or erroring, every read falls through to the database, and the database was sized for a small miss rate, not for all reads. The article names three resulting gaps later, and the first is that cache errors followed the same path as normal misses.

> ❌ **Anti-pattern — Treating cache errors as ordinary misses:** a timed-out or failed cache read takes the same path as a normal miss, so a cache outage becomes a full read load on the database. **Why people do it:** the miss path is the one the design is built around. **Consequence:** the database receives work it was never built to carry. **Fix:** classify cache errors separately from misses and bound the database work they can trigger.

> 🔎 Added context: The "why" line is my inference from the design described in the article, not a statement the author makes.

## Anatomy of a cascading failure
A cache disruption made reads time out and fall back to the database. Fallback demand rose, database errors and connection pressure increased, callers saw more failures, and availability dropped. The article ties this to the Google SRE book's description of a cascading failure: a local fault triggers a response that adds load, which causes more faults.

### Cascading failure
A cascading failure spreads because the reaction to one failing component overloads others, which then fail and pass the problem on. Here, each cache miss added database work, the slower database caused callers to time out, and retries added load to the already degraded path. The local cache problem became a feedback loop, not a simple outage. The key diagnostic is that the response to the fault, not the fault itself, carried the damage.

> 🖼️ **Figure (described):** Figure 2, a loop: Redis latency/glitch -> cache timeouts/errors -> MySQL fallback -> database resource exhausted -> endpoint errors -> retries/reconnects -> Redis resource exhausted -> back to cache timeouts/errors.

### Retry amplification
Retries and reconnects are the part of the loop that most often hides in client code. During the incident they kept adding load while the cache and database tiers were already constrained. The article says a retry against a saturated dependency is extra load, not recovery. Recovery took longer for exactly this reason, and temporary mitigations reduced symptoms without restoring headroom.

> ❌ **Anti-pattern — Retrying into a saturated dependency:** callers retry failed or timed-out reads against the same degraded path. **Why people do it:** a retry looks like the safe default for a transient error. **Consequence:** retries add load exactly when the dependency has least capacity, which keeps the loop closed. **Fix:** bound retries with a retry budget, and count timed-out work as work that still consumes capacity.

> 🔎 Added context: "Retry budget" means a cap on how many retries the system will issue in a time window. The article lists managing retry budgets end to end as future work.

Recovery needed two things: restored headroom and lower incoming pressure. Short-term changes on the client and request path reduced exposure to the immediate trigger, but the article is clear that the core vulnerability remained. A dependency failure could still flood shared resources with unbounded, unprioritized work.

## The questions the redesign had to answer
The cascade exposed three gaps. Cache errors followed the same path as normal misses. Fallback work had no firm admission bound. Callers with different business impact competed for shared capacity. These gaps led to five questions:

1. Which requests should survive when capacity is scarce?
2. How much cache-fallback traffic may reach each database?
3. How do we stop one workload class from exhausting resources used by another?
4. Do all clients need real-time data, or can their use cases tolerate a bounded delay in seeing updates?
5. Can callers use a recently observed value when fresh data is temporarily unavailable?

These questions point to one objective: preserve interactive reads while shedding work that can wait. The design principles are:

- Keep interactive reads available for as long as capacity allows.
- Shed background and batch work before user-facing work.
- Bound database work caused by cache failures.
- Fail fast when a dependency is saturated instead of building an unbounded queue.
- Serve stale data only on approved read paths with explicit freshness limits.
- Give on-call engineers scoped controls that do not require a deployment.

Five mechanisms put these principles into practice, starting at the database boundary and working outward to the client application.

### Impact-based prioritisation
Prioritising requires knowing how much each request matters to the business. The article's answer is to rank callers by impact, not by how the network sees them. Then every downstream control uses the same ranking, so the database limiter, circuit breakers, cache connections and traffic controls make consistent decisions.

### Fail fast over unbounded queues
When a dependency is saturated, a queue only delays the failure and adds memory and waiting time. The article prefers rejecting the request promptly, so the caller can react. This principle shapes the admission controller in Step 2.

### Step 1: Know who is calling and how much it matters
Instead of relying on caller-supplied labels, MDS derives a request class from authentication. The table below shows the three classes by operational criticality.

| Class | Meaning |
|---|---|
| **P0 (Critical)** | Interactive reads with direct user impact, such as the consumer app's API |
| **P1 (Standard)** | Routine production reads |
| **P2 (Deferrable)** | Background, batch, and unclassified work that can wait |

#### Authentication-derived request class
Classing by authentication means the class follows the verified identity of the caller, not a header the caller sets. A client cannot claim a higher class by asking for one. The same class is then reused by every downstream control, so priority is decided once.

#### Default to the lowest class
Clients without an explicit policy receive P2 by default. This stops new or unclassified callers from claiming scarce capacity. Promotion to a higher class requires a reviewed policy change, not a code change, so the decision goes through governance.

> ❌ **Anti-pattern — Trusting caller-supplied priority:** a caller sends a priority label and the service honours it. **Why people do it:** it is the simplest way to pass intent along. **Consequence:** any caller, including a batch job, can claim capacity meant for user-facing reads. **Fix:** derive the class from the authenticated identity and default unknown callers to the lowest class.

### Step 2: Put a budget in front of the database
The key change is an admission controller placed immediately before the database on the cache-fallback path. Each fallback query must acquire capacity from a shared token budget before it runs. If capacity is unavailable, the request is rejected promptly instead of joining a queue for an already saturated database.

#### Admission control with a shared token budget
Think of the token budget as a shared pool of units of database work. Each fallback spends units before it runs, and when the pool is empty the request is refused. The overall budget is coordinated across service instances and managed through runtime configuration, so it can be tuned without a redeploy.

#### Separate budgets per workload role
Independent limits protect different database workloads, so pressure in one area does not consume all capacity available to another. This is the same isolation idea as Step 3, applied to the database limiter.

#### Query cost weighting
Each fallback consumes capacity according to the work it is expected to perform. Lower-priority work carries a higher relative cost than interactive point lookups. The article says this relationship is illustrative, not a production setting, and that production values come from runtime configuration.

| Query type | Base cost | P0 total | P1 total | P2 total |
|---|---|---|---|---|
| Point lookup by ID | 1 | 1 | 2 | 3 |
| Indexed find or range seek | 3 | 3 | 4 | 5 |

Under contention, a more expensive lower-priority query uses its share faster than a point lookup from an interactive caller. Weighting gives higher-impact work a better chance to proceed, but it does not reserve capacity. If interactive demand itself exceeds the shared limit, some interactive requests may still be rejected. A shared weighted budget also avoids leaving capacity idle when one class has little demand.

#### Early rejection of P2 during cache errors
When a cache read fails because of a dependency error (not an ordinary miss or invalid data), P2 requests are rejected before they reach the database limiter. This preserves more database budget for interactive and routine work during a broad cache disruption. Note the distinction: the rule applies to dependency errors, not to every miss.

> ❌ **Anti-pattern — Queuing for a saturated database:** fallback requests wait in line for database capacity that is already exhausted. **Why people do it:** waiting looks more graceful than an error. **Consequence:** queued work still holds memory and time, and the wait itself becomes a failure. **Fix:** admit or reject at the boundary, using a budget, and return a fast failure when none is available.

### Step 3: Bulkheads for connections and failure signals
Admission control limits *how much* work reaches the database. Bulkheads limit *who can starve whom* along the way. The name comes from the watertight compartments in a ship's hull: a breach floods one compartment, not the whole ship.

#### Bulkhead
A bulkhead isolates workloads so that a failure in one cannot drain resources needed by another. In MDS the resources are connection pools and circuit breakers, split by request class. The article's point is that isolation must be real at the shared points, not only physical.

#### Connection pools per request class
Each request class uses an independent cache connection pool. Slow background reads can exhaust their own pool without consuming connections needed by interactive traffic. The article says separate pools help most when slow operations hold connections longer and pool exhaustion could turn slowness into failure.

#### Circuit breakers per request class
A circuit breaker stops calls to an operation that is failing, so the failing path gets room to recover. Here each class has its own breaker, evaluated against its own observed errors. A failure in lower-priority traffic therefore does not automatically block interactive work. A failure in the shared dependency can still affect every class, and the article is explicit about that.

> 🖼️ **Figure (described):** Figure 3: three compartments. P0 critical (order, cashier), P1 standard (partner, ads), P2 deferrable (operation service, batch jobs); each shows its own Redis connection pool, circuit breaker and DB query token budget. The figure caption says a P2 flood cannot affect P1 or P0; the text is more careful (a shared weighted budget does not reserve capacity, and a shared dependency failure can still affect every class).

The caption is stronger than the text. The text is the reliable statement: bulkheads reduce interference, but they do not protect against a shared dependency that is itself failing.

Together, these controls contain localized cache faults and noisy workloads. Bulkheads reduce interference while capacity remains. They cannot preserve service if the underlying database is unavailable.

> ❌ **Anti-pattern — Sharing pools and breakers across all callers:** every caller uses the same connection pool and circuit breaker. **Why people do it:** one shared set of resources is simpler to run and to size. **Consequence:** a slow background job exhausts the connections an interactive request needs, and physical separation alone does not help. **Fix:** split pools and breakers by request class, and keep the shared dependency's own limits in place.

### Step 4: Give responders a scoped control
Automatic controls address failure modes the team anticipated. Incidents reveal new scenarios, so the article adds a human-operated lever: reduce traffic from one client or workload without waiting for a code release.

#### Scoped runtime traffic controls
MDS supports scoped traffic controls managed through centrally controlled runtime configuration. Rules can target progressively broader scopes. The patterns below are illustrative.

| Scope pattern | Targeted request group |
|---|---|
| client:endpoint | A particular client and operation |
| criticality:endpoint | A request class accessing a particular operation |
| criticality: | An entire request class |

The scopes run from narrow to broad, so a responder can target the exact source of load first and widen the rule only if needed.

#### Gradual rollout and health-check exemption
Matching policies can be applied gradually by percentage instead of as an all-or-nothing block. Throttled requests receive a standard unavailable response. Health checks remain exempt so that health-based routing keeps working. Responders can adjust scope and protection level during an incident without a code deployment.

> ❌ **Anti-pattern — Waiting for a release to reduce load:** the only way to cut traffic from a noisy client during an incident is a code change and deploy. **Why people do it:** traffic controls are often added after the first incident, not designed in. **Consequence:** the incident runs for the length of the release cycle. **Fix:** provide runtime, scoped controls that operators can use without a deployment.

### Step 5: Move safe degradation closer to callers
Everything so far protects MDS from load. Callers can also amplify failures. Retries and synchronized cache expiry can add pressure while MDS is recovering. Server-side shedding turns excess traffic away, but a rejected request is still a failed request for the user behind it.

For some relatively stable fields, a recent value is preferable to an error. More time-sensitive data may need stricter freshness limits or must always be read fresh. The MDS client SDK now includes an opt-in cache, so approved read paths can make this trade explicitly, within a bounded freshness policy.

#### Client-side bounded stale cache
The SDK caches values on the client and can serve them when fresh reads are unavailable, but only on read paths that opt in. The cache is a deliberate trade of freshness for availability, made per path, not a global default.

#### Per-value freshness window
Every cached value carries its own freshness window. The SDK stores freshness metadata with each value, including when it was stored and the boundaries for fresh and approved-stale use. Cache retention covers only that bounded window, while the SDK decides whether a value may be served. Keeping the metadata with the value makes the same policy work across supported cache backends.

> 🖼️ **Figure (described):** Figure 4, SDK read sequence: client asks the SDK; SDK reads its cache. Fresh hit: return it. Miss or stale candidate: call MDS. If MDS succeeds: store the envelope and return fresh data. If MDS errors and the degradation is eligible and a stale value exists: return the bounded stale value. If there is no usable stale value: return the error.

> ❌ **Anti-pattern — Serving stale data without a limit:** a client returns whatever it last cached when the source fails. **Why people do it:** a stale answer looks better than an error. **Consequence:** stale data can be served indefinitely and go unnoticed. **Fix:** store a freshness window with each value, serve stale values only on approved paths, and fail once the window is exceeded.

## What the tests and production data showed
The article reports controlled load tests and production observations. It gives numbers for the load tests, but it does not give a numeric reduction for the SDK cache.

### Admission control limits database fallback
In controlled load tests, admission control rejected excess fallback work before it reached the database. The limiter kept database work within its configured budget as offered load rose, trading some request success for lower database saturation.

Under heavy offered load in these tests, average database CPU use was lower with the limiter than without it.

> 🖼️ **Figure (described):** Figure 5, database CPU vs offered QPS in a controlled load test: without the limiter CPU grows about linearly and reaches 359% at 5,000 QPS; with the limiter it flattens at a ceiling of 86%.

> 🔎 Added context: QPS means queries per second, the rate of requests the service receives each second. A CPU figure above 100% usually means more than one core's worth of work; the article does not explain its scale.

The trade is the important part. The limiter does not make the database faster. It caps how much work it accepts, and the rejected requests are the price of keeping the database out of saturation.

### Priority controls shed lower-priority work first
Tests showed that the controls shed work by priority rather than rejecting all callers equally.

**Isolated circuits.** Lower-priority work gave way first, while interactive reads stayed under their own limits.

**Database admission control.** A shared weighted budget can give higher-impact work more chances to proceed, but it does not reserve capacity. Interactive requests can still fail when the shared dependency is exhausted.

> 🖼️ **Figure (described):** Figure 6, API success rate by class in a load test: deferrable starts to decline at about 800 QPS, standard at 1,000 QPS. At 3,000 QPS success is 95% critical, 68% standard, 23% deferrable.

The figure gives the ordering clearly. Deferrable traffic begins to fall at about 800 QPS, standard at 1,000 QPS, and at 3,000 QPS the success rates are 95% for critical, 68% for standard and 23% for deferrable. Critical traffic is not immune, but it is the last to degrade.

### The SDK cache reduced repeated reads
In the read paths that adopted the SDK cache, client-side caching reduced the number of requests reaching MDS at peak. Reads served from the cache returned faster than reads that needed a network call. The cache also eased load on the cache tier and the application. When fresh reads were temporarily unavailable, clients could fall back to approved stale values instead of failing.

## What we learned
### Every fallback needs a bound
The cache-to-database fallback was designed as a safety net and behaved like an amplifier. A fallback without a budget spreads failure instead of containing it. The same applies to stale data: it is safe only inside an approved freshness window.

### Isolation must follow impact, not topology
Physical separation alone was not enough, because callers still shared the same controls. Isolating by workload impact lets the service choose which work is most likely to survive. Topology describes where things run; impact describes what matters, and only the second drives the right decision under load.

### Latency and queues are failure signals
Incidents can begin with rising latency before visible errors appear. Timed-out work still consumes capacity, and a retry against a saturated dependency is extra load, not recovery. Watching latency and queue depth can give earlier warning than error rates.

### Test the controls together
Circuit breakers, limiters, retries, cache expiry and stale serving interact, and failures often come from how they combine. Testing them together under realistic overload reveals interactions that testing one at a time can miss.

## What comes next
The controls currently focus on MDS and its client SDK. The team is exploring ways to improve coordination across layers, align admission decisions with current capacity, manage retry budgets end to end, and carry server-validated request priority to downstream dependencies. Each item addresses a gap the article has already named: the lack of coordination between layers and the lack of a shared retry limit.

## Closing thoughts
A shared service cannot make its dependencies infallible. Cache systems can fail, and databases can run out of headroom. What the service controls is how much work it sends toward a failing dependency, whose work goes first, and what callers do when an answer is delayed. By bounding fallback work, isolating callers by impact, rejecting excess demand early, and serving stale data only on approved paths, MDS contains cache disruptions without turning them into broader unavailability.

## 🧠 Mental models
### Ship compartments (bulkhead)
**The model:** A ship's hull is divided into watertight compartments, so a breach floods one compartment, not the whole ship. Apply the same idea to a shared service: split its resources so that one workload's failure stays inside its own part.
**How to apply it:** For each shared pool, breaker or budget, ask which workloads can drain it, and split it so the most important workload has its own share.

### Fallback as safety net or amplifier
**The model:** A fallback is a safety net only if its work is bounded. Without a bound, the fallback is an amplifier that passes a local fault to shared resources.
**How to apply it:** For every fallback path, write down its maximum load on the shared dependency. If you cannot state a number, the fallback is not yet safe.

### Scopes from narrow to broad
**The model:** Traffic controls work best when rules can target a single client and operation first, then a class of work, and finally an entire class. Narrow rules hurt the fewest callers.
**How to apply it:** Give on-call engineers the narrowest scope that stops the damage, and expose the controls as runtime configuration rather than code.

### Reject early rather than queue
**The model:** When a dependency is saturated, a queue only delays the failure and holds resources while it waits. A prompt rejection lets the caller react, and it keeps the dependency's capacity for work it can finish.
**How to apply it:** Put an admission check in front of each saturated resource, and return a fast, explicit failure when no capacity is available.

## 🔑 Key takeaways
- A cache-to-database fallback without a budget turned a localized cache glitch into database exhaustion and a drop in availability.
- Admission control before the database rejects excess fallback work early, and in controlled load tests it flattened database CPU at an 86% ceiling instead of growing to 359% at 5,000 QPS.
- Priority must come from authenticated identity, not caller-supplied labels, and unclassified callers default to the lowest class (P2).
- Bulkheads split connection pools and circuit breakers by request class, but a shared dependency failure can still affect every class.
- Under overload in tests, deferrable traffic began to fall at about 800 QPS and standard at 1,000 QPS, while at 3,000 QPS critical success was 95%.
- Stale data is safe only within a per-value freshness window on approved read paths, and the SDK decides whether a bounded stale value may be served.
- Controls must be tested together, because retries, cache expiry, limiters and stale serving interact in ways that single-control tests miss.

## 🏛️ For Kenji
_This is an interpretation, not the author's._ For an architect, the article is a worked example of turning a resilience principle into a placement decision: where the budget sits, which resources are split, and who may change the rules at runtime. It also shows that a dependency's failure mode (slow, not down) can be more dangerous than an outage. The question it raises for your own estate is: which fallback path in a shared service has no budget today, and who would own setting one?

## 📚 Reading plan
### From the article
- [Google SRE book, Addressing Cascading Failures](https://sre.google/sre-book/addressing-cascading-failures/) — the canonical account of the feedback loop the article describes.

### To go further
- Bulkhead pattern in resilience engineering — how to isolate workloads by resource pool and breaker.
- Cache-aside and stale-while-revalidate caching — when serving a bounded stale value is a sound trade.
- Token-bucket and weighted admission control — how shared budgets and per-class costs are implemented.
- Retry budgets and retry amplification — how to cap retries across layers so they do not add load during an incident.

## 🔗 Concepts
- [Cascading failure](/concepts/backend-systems/cascading-failure.md)
- [Retry storm](/concepts/backend-systems/retry-storm.md)
- [Circuit breaker](/concepts/backend-systems/circuit-breaker.md)
- [Admission control](/concepts/backend-systems/admission-control.md)
- [Load shedding](/concepts/backend-systems/load-shedding.md)
- [Caching](/concepts/backend-systems/caching.md)
- [Latency, throughput and tail latency](/concepts/backend-systems/latency-throughput.md)
- [Fault tolerance and redundancy](/concepts/backend-systems/fault-tolerance.md)
- [Rate limiting](/concepts/backend-systems/rate-limiting.md)
- [Bulkhead](/concepts/backend-systems/bulkhead.md)
