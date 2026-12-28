---
type: Article Summary
title: Fair and adaptive admission control for multi-tenant systems
description: Process-local adaptive admission control with tenant-fair queueing keeps shared services healthy and confines
  overload to the offending tenant.
resource: https://www.databricks.com/blog/fair-and-adaptive-admission-control-multi-tenant-systems
tags:
- backend-systems
- adaptive-concurrency-limit
- cascading-failure
- gc-pressure
- latency-throughput
- availability-reliability
- admission-control
- load-shedding
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-09T06:47:00-03:00'
sources:
- resource: https://www.databricks.com/blog/fair-and-adaptive-admission-control-multi-tenant-systems
  title: Fair and adaptive admission control for multi-tenant systems
  author: Jiaying Wang, Gaurav Nanda, Darci Peoples
status: stable
source_url: https://www.databricks.com/blog/fair-and-adaptive-admission-control-multi-tenant-systems
source: Databricks
source_type: blog
published: '2026-12-04'
domain: backend-systems
concepts:
- adaptive-concurrency-limit
- cascading-failure
- gc-pressure
- latency-throughput
- availability-reliability
- admission-control
- load-shedding
- ai-gateway
- microservices
- rate-limiting
selected_by: theme
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/431baf74172d815ca47afcf3a2866576
---

## 🎯 Core thesis
Shared multi-tenant services need a local, zero-configuration admission controller that adapts concurrency to each process's real-time health and enforces tenant fairness under overload, because predefined rate limits cannot see process health or the real cost of each request.

## 🧭 Why the author wrote it
Databricks runs hundreds of [microservices](/concepts/architecture/microservices.md) for thousands of tenants on shared infrastructure, so one tenant's traffic surge or resource-intensive operation can degrade service for everyone else. Distributed [rate limiting](/concepts/backend-systems/rate-limiting.md) already provides the first line of defense, and the article argues a second, in-process layer is needed. If that layer works, non-offending tenants keep high availability and low latency during an overload.

## The isolation problem in shared infrastructure
This opening section frames the stakes, names distributed rate limiting as the existing baseline, and introduces Adaptive Admission Control (AAC) as its complement. The authors call tenant isolation "a fundamental engineering challenge" for the platform.

### Tenant isolation
Tenant isolation means that one customer's load does not degrade the service that other customers receive. The article frames it as the central problem of operating a large shared platform: "an unexpected traffic surge or resource-intensive operation from one customer can propagate through shared services and degrade platform performance for others." The key word is propagate, because the damage travels through shared components rather than staying inside the offending tenant's own traffic. Isolation therefore has to be designed into the shared path itself.

### Distributed rate limiting
Distributed rate limiting caps how much traffic a caller may send, with the counting shared across many machines. The article describes it as "an essential first line of defense" that protects both ingress and service-to-service traffic and establishes baseline tenant isolation. Its limit, according to the authors, is that predefined rate limits "cannot respond directly to real-time process health or fully account for requests with substantially different execution costs and resource requirements." Even when every tenant stays inside its rate limit, a spike from one tenant or a degraded replica can still overload a server. That is why the article treats it as necessary but not sufficient.

### Adaptive Admission Control (AAC)
AAC is the article's second layer: a safeguard that runs inside each process and decides how much work that process should accept right now. The authors describe it as "a zero-configuration safeguard that monitors process health, dynamically adjusts local concurrency, and preserves tenant fairness under overload." It is integrated into the unified RPC framework and is on by default for JVM services, including those powering Model Serving, [AI Gateway](/concepts/ai-ml/ai-gateway.md) and Genie. The team has also extended it to Rust, Go and Python services, such as those powering AI Functions.

## Why shared-platform overload happens
The article lists the workloads this platform carries: SQL analytics, streaming pipelines, batch processing, and AI model training and inference. All of them run on a large multi-tenant platform where many services and infrastructure components are shared across customers. This section explains why overload is hard to contain in that setting.

### Multi-service request fan-out
A single user request can cross several service boundaries and fan out to downstream dependencies. Each hop adds work for a service that may be shared with other tenants. The article says overload "commonly originates from unintended traffic spikes or resource-intensive operations generated by individual tenants." Because one tenant's request can touch many shared services, a local problem in one place can reach every dependent service.

### Overload from individual tenants
The article's claim is that overload usually starts with one source rather than with uniform growth in demand. Either a traffic spike or one resource-intensive operation can be enough to push a shared service past what it can handle. The authors then note that the two standard controls, a per-tenant rate limit and a fixed per-server concurrency limit, "guard against this poorly, for two reasons." Those two reasons are developed in the next section.

## Why static limits fail
The authors give two reasons why static limits are a poor fit for shared services. The first is that they count requests while load depends on what each request does. The second is that they assume capacity is fixed while real capacity changes under the process.

### Static limits
A static limit is a fixed number chosen in advance, such as a per-tenant rate or a per-server concurrency ceiling. Such a limit is easy to reason about and to configure, which is why it is the default in many systems. The article's objection is that the limit cannot adjust to what the process is actually doing at a given moment. It is therefore either too strict for light traffic or too loose for heavy traffic.

> ❌ **Anti-pattern — static request-count limits:** a fixed number of requests per tenant or per server is treated as the protection. **Why people do it:** the limit is simple to set and easy to explain; this motive is inferred, not stated in the article. **Consequence:** the article says a limit set low enough for expensive bursts "needlessly rejects cheap traffic," while a limit high enough for cheap traffic lets a few expensive requests overload the server without ever being reached. **Fix:** control admission by the process's measured health and the work in flight, rather than by a request count chosen in advance.

### Request cost versus request count
The article's point is that the same count of requests can impose very different loads. "One expensive query can consume as much CPU and memory as a large number of cheap metadata lookups." A counter treats both as one unit of work, so it cannot tell a dangerous burst from a harmless one. Admission decisions need to reflect execution cost, which the process observes only while it runs. The article ties this to the requirement that AAC "dynamically determines how much work the process can safely handle based on its runtime health and the workload in flight."

### Capacity that changes at runtime
Capacity is not a constant. The article lists "a garbage collection pause, CPU throttling, a degraded node, or a slow downstream dependency" as conditions that shrink what a replica can handle at a given moment. A limit chosen in advance "cannot shrink with it," so requests queue, clients retry, and the slowdown spreads to dependent services. This is the mechanism by which one replica's trouble becomes a wider incident.

## Four principles of service protection
The authors state that effective protection "requires an in-process mechanism built around four core principles." Each principle is also a design constraint that the rest of the article satisfies.

### Tenant fairness
When capacity is constrained, the system should find the source of excess load and keep other tenants available. The principle sets the goal of the overload behaviour: the cost of overload should fall on the tenant creating it. Fairness here is a property of who gets rejected, not only of how many requests are admitted in total.

### Real-time response
The system must react immediately to degradation from conditions such as GC pauses, CPU throttling, or slow downstream dependencies. The article concludes from this that a network call to a centralized service is the wrong design, because each process needs "its own local control loop that protects its resources." Local control is what allows a reaction within the timescale of the degradation.

### Zero-configuration operation
Service owners should not need to tune thread pools, concurrency limits or queue sizes for each workload. The authors make this a requirement, not an aspiration. It shifts the burden of choosing limits from every service team to the framework, which is the reason AAC is integrated at the framework layer.

### Work-conserving behaviour
Fair throttling should happen only when a server is unhealthy. "A healthy server doesn't throttle, even if some tenants use more resources than others." The principle prevents a fairness mechanism from becoming an artificial cap that wastes capacity when nothing is wrong.

## Prior art and the AAC synthesis
The authors say AAC "builds on ideas demonstrated by several large-scale production systems" and then bring those ideas together for a multi-tenant enterprise environment. The section credits each source with one specific influence, and the article gives no further detail on any of them.

### LinkedIn Hodor and JVM scheduling delay
LinkedIn's Hodor influenced the decision to use JVM scheduling delays as an overload signal. The idea is that the runtime's own scheduling lag is a direct measure of whether the process is keeping up. AAC's Hiccup Sampler is built on this signal.

### Netflix concurrency-limits
Netflix's concurrency-limits explored adaptive concurrency control, which is the idea of letting a concurrency limit move with observed conditions rather than staying fixed. AAC's concurrency loop belongs to this family of ideas.

### Amazon fairness in multi-tenant systems
Amazon's work on fairness in multi-tenant systems informed the decision to make tenant identity a first-class input to admission control. This is why AAC does not treat all requests as equal: the tenant behind each request affects how it is admitted.

### WeChat DAGOR and traffic priority
WeChat's DAGOR influenced the approach to propagating traffic priority across service boundaries. Priority is carried with the request, so a downstream service can see how urgent the work is. This is the basis of the workload-aware priority that AAC uses.

### Workload-aware traffic priority
The article describes AAC as allowing services "to distinguish latency-sensitive requests from deferrable work when making admission decisions under constrained capacity." Priority is therefore a second input beside tenant fairness. Under constrained capacity, latency-sensitive work can be served ahead of work that can wait.

### Meta Fail at Scale and queue draining
Meta's Fail at Scale informed the decision to use CoDel to ensure queue draining. Queued work is only useful if it is served before it is too old to matter, so the queue has to be kept moving.

> 🔎 Added context: CoDel (Controlled Delay) is a queue-management algorithm that watches how long items wait in a queue rather than how long the queue is. When that delay stays above a target for a sustained period, it starts dropping work so the queue can drain.

### Uber Cinnamon
The article says Uber "subsequently published Cinnamon, which independently arrived at a similar adaptive load-shedding architecture." The article presents this as independent convergence on the same design, not as a source of AAC. For a reader, it is a second data point that the architecture recurs.

## Integrating AAC into the unified RPC framework
AAC is integrated into the framework that most Databricks services already use. The authors describe the framework as providing "a standardized request-processing layer across the fleet." This placement turns admission control into something built once and applied everywhere.

### Unified RPC framework
The unified RPC framework is the shared request-processing layer that most services are built on. Because every inbound request passes through it, it is a natural integration point for admission control. The article presents this as the reason to implement the control once rather than per service.

### Default-on protection
Because AAC lives in the framework, it protects services "without requiring every service team to design, configure, and operate its own admission-control system." Default-on means a service gets the protection without opting in or tuning it. The trade-off the article accepts is that the framework owns the behaviour, so changes to it reach every service at once.

> ❌ **Anti-pattern — per-team admission control:** each service team designs, configures and operates its own admission controller. **Why people do it:** a service with unusual workload shape may believe its needs are special; this motive is inferred, not stated in the article. **Consequence:** the article's position is that this burden is repeated across the fleet and leaves protection uneven. **Fix:** implement the control once in the shared request layer, and let services opt out only deliberately.

## The request path and its four components
AAC sits "directly in the inbound RPC request path." For each request it chooses among three outcomes: admit immediately, queue until capacity becomes available, or reject. The article names four components that together make this decision.

### Admission control
Admission control is the decision, made for each request, about whether the process should start that work now. In AAC the decision is driven by a concurrency limit that comes from runtime health, not from configuration. The authors emphasise that "AAC requires no service-specific configuration," which distinguishes it from traditional admission-control systems that ask owners to set thread pools, limits and queue sizes by hand.

### Hiccup Sampler
The Hiccup Sampler is a background thread that measures JVM scheduling delays, also known as hiccups, "every few milliseconds." These samples feed a control loop that sets the active request concurrency limit. When scheduling delays rise, the limit goes down; when the process is healthy and nearing its limit, the limit goes up.

### Admission Controller
The Admission Controller is "a semaphore-like component" that enforces the active concurrency limit that the Hiccup Sampler maintains. A request that finds a free permit is admitted immediately; otherwise it is sent to the load-shedding path. The number of permits therefore changes over time as the limit moves.

> 🔎 Added context: a semaphore is a counter of available permits; a caller takes a permit to proceed and returns it when done, so a fixed count caps how many callers run at once.

### Load Shedding Controller
The Load Shedding Controller handles requests that could not be admitted. Load shedding means deliberately rejecting or deferring some work so the rest can complete within its targets. This controller enqueues the waiting requests and uses internal fairness statistics to score each tenant's recent and active load, then assigns the request a queue priority.

### Request Scoped Executor (RSE)
The Request Scoped Executor is "a single-threaded executor scoped to an individual request," through which every admitted request runs. It gives each request its own isolated execution path. It also keeps thread usage in line with the global concurrency limit that the Admission Controller enforces, since each admitted request uses at most one thread at a time.

### The request flow
The article walks through one request in four steps. First, the request tries to acquire a permit, and the number of permits changes with the limit the Hiccup Sampler sets. Second, if a permit is free, the request runs at once through its RSE. Third, if no permit is free, the Load Shedding Controller enqueues it into a fair queue, ranked by the tenant's recent and active resource use and the request's traffic priority. Fourth, when a permit is released, it goes to the request at the head of the fair queue. The queue orders by least recently consumed capacity, not by arrival time.

### Queue timeouts
Queued requests that wait past a timeout are rejected. The article says that, "borrowing from CoDel, AAC shortens that timeout when the queue hasn't drained recently, so it doesn't waste resources on requests that are unlikely to be served." The idea is that work which will almost certainly time out should be dropped early, freeing the resources it would have consumed.

## Setting the concurrency limit dynamically
The Hiccup Sampler feeds a rolling window of scheduling-delay samples into a control loop that tunes AAC's maximum concurrency. The loop has three outcomes: reduce, increase, or leave unchanged. The article's decision rule is stated in words rather than numbers.

### Hiccup threshold and rolling window
The control loop looks at the share of recent samples that exceed a hiccup threshold. When "a large share" of recent samples exceed the threshold, the limit is reduced, which "decreas[es] the amount of new work admitted into the process." The article does not give the threshold value or the share that counts as large, so those parameters are not stated in this note.

### Adaptive concurrency limit
The adaptive concurrency limit is the number of requests the process admits at once, and it moves with runtime health. When only a small share of recent samples exceed the threshold and active requests are "approaching the current limit," AAC raises the limit to use spare capacity. Otherwise the limit stays where it is. The article summarises the effect as a limit that "contracts when the process is under stress and expands when the process remains healthy, without requiring service owners to determine a static limit in advance."

## Distributing constrained capacity fairly
When the server is overloaded, AAC distributes the remaining capacity fairly among the tenants currently in flight. The fairness logic only engages under overload, which fits the work-conserving principle described earlier.

### Fairness identity
AAC keeps per-request statistics for each fairness identity, which is currently "the combination of RPC method and tenant ID." Because it is a key rather than a fixed rule, the identity can be extended without changing the admission-control algorithm. Keying by method as well as tenant means one tenant's expensive method is accounted separately from that tenant's cheap ones.

### Queue weight and priority
Each queued request gets a weight from three inputs: its tenant's recent load, the active work already admitted for that tenant, and its traffic priority. The article's rule is that "the more capacity AAC has spent or committed to a tenant, the lower that tenant's position in the priority queue." Underserved tenants are admitted first as capacity frees up. This is the mechanism that moves rejections toward the tenant generating excess load.

## Isolated, elastic execution threads
The article notes that many Databricks JVM services run on OS threads. Before AAC, each service managed its own thread pools, and "thread-pool exhaustion was a common cause of overload." The authors therefore introduced an isolated, elastic threading model so that the concurrency limit, not each service's pool sizing, controls how many threads run.

### Thread-pool exhaustion
Thread-pool exhaustion is what happens when all of a service's worker threads are busy and new work must wait or fail. The article identifies it as a common cause of overload in the pre-AAC world. Because each service sized its own pool, the failure point differed from service to service. A central admission limit removes that inconsistency.

### Elastic threading model
Each admitted request gets its own Request Scoped Executor, which is a serial executor. Serial executors are multiplexed over a shared, direct-handoff, unbounded cached thread pool. When an RSE has work, the pool gives it an idle thread or creates a new one. The article's conclusion is that the pool never makes an admitted request wait for a thread, so the concurrency limit alone decides how much work runs.

> 🔎 Added context: a cached thread pool creates threads on demand and reuses idle ones, so it has no fixed size. A direct-handoff queue passes a task straight to a waiting thread instead of buffering it.

### Thread contract for handlers
An RSE runs one task at a time, so however a handler is written, the work it runs through its RSE occupies at most one thread at any moment. The article therefore states that request-processing threads "never exceed the number of admitted requests." When AAC lowers the limit under CPU saturation or throttling, thread usage falls with it. This is a contract the application agrees to, not one the runtime enforces.

### Blocking and asynchronous handlers
A blocking handler holds its thread for the entire life of the request. An asynchronous handler holds a thread only while one of its callbacks is running, and it holds no thread while it waits on a downstream call. Both fit the RSE model, but they use thread time very differently. Blocking handlers run on the RSE automatically, while asynchronous handlers pass the RSE as the executor for their callbacks.

> ❌ **Anti-pattern — hidden thread pools inside a request:** a handler creates its own pool for parallel work within one request. **Why people do it:** parallelism inside a request is a natural way to speed it up, which the article acknowledges as legitimate. **Consequence:** those threads "are not counted against the concurrency limit," so the process can exceed the limit it believes it enforces. **Fix:** the article's answer is that the service is responsible for sizing that pool, so the team must account for it.

## Result: tenant-driven overload incident
The first case study compares two production overload events on an important early service in the request path. One happened before AAC was enabled and one after its deployment. In both, overload came mainly from excess traffic by a single tenant. The article uses this pair to test how well AAC contains tenant-driven overload.

### Incident setup
The two incidents involved the same service and the same kind of overload driver, which is why the authors consider them comparable. The article describes the incidents as "similar," but it reports them as two separate events rather than a controlled experiment.

> 🔎 Added context: two real incidents differ in traffic mix, time of day and other factors, so a before-and-after comparison is observational evidence. The article's figures are strong, but they are not an isolated test of AAC alone.

### Before AAC
Load from one tenant degraded availability and tail latency for all tenants. Both the offending and the non-offending customers saw higher rejection rates and longer request latency. In this incident, the shared service had no mechanism that separated the cause of overload from its victims.

### Non-offending tenant availability
Without AAC, non-offending tenants had 91.43% availability in the comparable incident. With AAC, their overall availability was 99.79%. The article's summary is that AAC "can enforce fairness under real overload" while protecting availability for the tenants who were not generating the excess.

### Tail latency
The article reports latency as a p90 served latency, meaning the response time that 90% of served requests beat. For non-offending tenants, p90 latency dropped from 327 ms to 52 ms. The result is that the tenants who were not the cause saw a large improvement in responsiveness, not just in whether requests succeeded.

### After AAC
AAC reduced effective concurrency to protect process health. At the same time, fairness at the tenant level ensured that rejections fell primarily on the offending tenant. The article presents this as the mechanism that preserved service quality for everyone else.

## Result: expanding concurrency during a spike
The second case study shows AAC raising its limit when capacity is available. It is the counterpart to the first case, where AAC lowered the limit. The authors state the point directly: AAC "can therefore safely expand concurrency when capacity is available, rather than only reducing concurrency during overload."

### Static concurrency ceiling
Before AAC, a statically configured concurrency limit acted as a hard ceiling. Once active requests reached it, the server started rejecting traffic. This could affect endpoints unrelated to the surge, even though the pods could safely handle more work. The problem is the same one described in the static-limits section: the number was fixed while capacity was not.

### Healthy-signal expansion
In the case study, a critical service faced a sudden surge against a single API endpoint, but its pods stayed healthy and had spare capacity. Healthy JVM hiccup signals let AAC raise the maximum concurrency from about 100 to 750 requests per pod. Active concurrency then rose above 300 requests per pod without unnecessary rejections. The article's outcome is that the service absorbed the spike, pod latency stayed low, and unrelated endpoints kept working normally.

## Conclusion and closing
The conclusion restates the argument in three sentences. Distributed rate limiting is the first defense, and AAC protects each instance from its own health and workload. The combined design lets services shed work under stress, expand when capacity exists, and keep overload confined to the tenant creating it. The closing paragraphs invite readers to join the Databricks engineering team, and the last line is a blog subscription prompt.

### Layered protection
The article's model is two layers. Distributed rate limiting bounds traffic at the edge and between services. AAC bounds concurrency inside each process based on what that process is doing. Neither layer alone covers both the global rate and the local health, which is why the authors keep both.

## 🧠 Mental models
### Count the cost, not the request
**The model:** A request count does not measure load, because one expensive operation can cost as much as many cheap ones. Protection should be based on the work the process is actually doing.
**How to apply it:** When sizing a limit, ask what a single request costs in CPU and memory, and whether a count-based limit would let an expensive burst through.

### Capacity is a moving target
**The model:** The capacity of a replica changes with GC pauses, throttling and slow dependencies. A limit fixed in advance cannot follow it.
**How to apply it:** Pick a runtime signal that shows the process is under stress, such as scheduling delay, and let the limit react to that signal rather than to a constant.

### Queue by recent consumption, not by arrival
**The model:** When capacity frees up, the next request should come from the tenant that has used the least capacity recently. The more a tenant has consumed or committed, the later its requests are served.
**How to apply it:** Track each tenant's recent and in-flight usage, and use it to order the queue. Keep a timeout, and shorten it when the queue is not draining.

### Throttle only when unhealthy
**The model:** A healthy server should not limit anyone, even if some tenants use more. Fairness applies only when the process is under stress.
**How to apply it:** Gate fairness-based rejection behind a health signal, so that a healthy system stays work-conserving.

## 🔑 Key takeaways
- Static request-count limits are a poor protection for shared services: they reject cheap traffic when set low and miss expensive bursts when set high.
- Capacity changes at runtime with GC pauses, CPU throttling, degraded nodes and slow dependencies, so the concurrency limit should follow a local health signal.
- AAC uses JVM scheduling delay sampled every few milliseconds to lower the limit under stress and raise it when healthy and near the limit.
- Fairness is keyed by RPC method and tenant ID, and queued work is ordered by each tenant's recent and in-flight capacity use, with traffic priority as a further input.
- Each admitted request runs in its own Request Scoped Executor, so the concurrency limit also bounds thread usage, provided the handler honours the contract.
- In one overload incident, non-offending tenants' availability went from 91.43% to 99.79% and their p90 latency from 327 ms to 52 ms.
- In a traffic spike, AAC raised the concurrency ceiling from about 100 to 750 requests per pod and absorbed more than 300 active requests per pod without unnecessary rejections.

## 🏛️ For Kenji
This is your interpretation, not the author's. The article is a worked case of a cross-cutting architecture decision: tenant isolation is placed in the shared RPC framework so every service gets it by default, and its trade-off is between zero-configuration protection and the framework owning the behaviour. For your architecture work, the question it raises is which shared services in your own estate would keep their non-offending tenants available under a single tenant's surge, and what runtime signal would tell them to shed load.

## 📚 Reading plan
### From the article
- The article cites no links. It refers to an earlier post on distributed rate limiting, which is not linked in the text. Read the article's own sections on the Hiccup Sampler and the Request Scoped Executor, since those are where the design is specified.

### To go further
- Netflix concurrency-limits — the adaptive concurrency work the article credits; read it to compare a concurrency loop against AAC's.
- LinkedIn Hodor — the origin of using JVM scheduling delay as an overload signal, the basis of AAC's Hiccup Sampler.
- WeChat DAGOR — how traffic priority is propagated across service boundaries, the source of AAC's priority input.
- Meta "Fail at Scale" — the reasoning behind using CoDel to keep queues draining.
- Uber Cinnamon — a published adaptive load-shedding architecture that the article says arrived at a similar design.
- Amazon's work on fairness in multi-tenant systems — the basis for treating tenant identity as an admission input.
- CoDel (Controlled Delay) queue management — the algorithm behind the queue-timeout rule; a reference added here, not cited in the article.

## 🔗 Concepts
- [Adaptive concurrency limit](/concepts/backend-systems/adaptive-concurrency-limit.md)
- [Cascading failure](/concepts/backend-systems/cascading-failure.md)
- [GC pressure](/concepts/backend-systems/gc-pressure.md)
- [Latency, throughput and tail latency](/concepts/backend-systems/latency-throughput.md)
- [Availability and reliability](/concepts/backend-systems/availability-reliability.md)
- [Admission control](/concepts/backend-systems/admission-control.md)
- [Load shedding](/concepts/backend-systems/load-shedding.md)
- [AI gateway](/concepts/ai-ml/ai-gateway.md)
- [Microservices](/concepts/architecture/microservices.md)
- [Rate limiting](/concepts/backend-systems/rate-limiting.md)
