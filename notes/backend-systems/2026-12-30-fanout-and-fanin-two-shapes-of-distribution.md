---
type: Article Summary
title: 'FanOut and FanIn: Two Shapes of Distribution'
description: Fanout and fan-in shape distributed work, and bounding branches, waits, retries and queued load keeps systems
  within capacity.
resource: https://blog.bytebytego.com/p/fanout-and-fanin-two-shapes-of-distribution
tags:
- backend-systems
- distributed-system
- load-balancing-backpressure
- message-queue
- latency-throughput
- retry-storm
- idempotency
- availability-reliability
- fault-tolerance
- scalability
- observability
- batch-stream-processing
- replication-partitioning
- fanout-fan-in
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-30T06:47:00-03:00'
sources:
- resource: https://blog.bytebytego.com/p/fanout-and-fanin-two-shapes-of-distribution
  title: 'FanOut and FanIn: Two Shapes of Distribution'
  author: ByteByteGo
status: stable
source_url: https://blog.bytebytego.com/p/fanout-and-fanin-two-shapes-of-distribution
source: ByteByteGo
source_type: blog
published: '2026-12-17'
domain: backend-systems
concepts:
- distributed-system
- load-balancing-backpressure
- message-queue
- latency-throughput
- retry-storm
- idempotency
- availability-reliability
- fault-tolerance
- scalability
- observability
- batch-stream-processing
- replication-partitioning
- fanout-fan-in
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/446baf74172d815db513db219091ec03
---

## 🎯 Core thesis
Before adding machines, reshape how work branches out (fanout) and how it converges (fan-in), because those two shapes multiply load, latency and failure risk.

## 🧭 Why the author wrote it
Distributed systems are usually drawn as components such as services, databases, caches and queues. The article starts from a different question: how work moves between those components, whether one piece of work branches into many operations, and whether many streams converge on one destination. If the thesis holds, scaling means first bounding and reshaping that movement, not only adding servers.

## Introduction
### Fanout
Fanout means work spreads from one source toward multiple destinations. It covers two intents. One is broadcasting: an ArticlePublished event is received by an indexing service, a notification service and an analytics service, and each performs a different action on the same event. The other is dividing a workload: 10K photographs are split so that each worker receives a different subset. A message broker often handles the distribution, for example a RabbitMQ fanout exchange that routes a message to every bound queue. Each variation has its own cost. Broadcasting adds deliveries as subscriptions grow, partitioning adds scheduling and coordination, and expanding a request adds dependencies and downstream calls.

### Fan-in
Fan-in means work from multiple sources comes together at a shared destination or processing stage. The article's dashboard example makes the pair concrete. A dashboard build request triggers separate calls for account details, recent activity and recommendations, which is a request fanout. When those responses return to the service building the dashboard, that return path is fan-in. Many applications sending jobs into one queue, or many log streams feeding one storage pipeline, are also fan-in, even when every job is handled as a separate entity.

### Shape of a workload versus the path of one item
The article separates the shape of a whole workload from the path of one item. A load balancer spreads many requests across servers while choosing one server for each request. A single request that triggers five downstream calls, by contrast, creates five branches for that one request. Keep both views in mind: a system can look lightly loaded per request while its aggregate fanout is very large.

## How Fanout Works
Fanout patterns broadcast information or divide work. The article stresses that although fanout describes one-to-many movement, the destinations do not have to do identical tasks. It is not just a matter of counting arrows; the meaning of each branch matters. Each consumer performs a different action based on the same event, or each worker processes a different slice of the same job. Whichever form is used, the number of branches becomes the main driver of cost.

## How Fanout and Fan-In Work Together
### Scatter-gather
Scatter-gather connects the two shapes. A component distributes work to several receivers (the scatter stage, which is fanout), then combines their responses (the gather stage, which is fan-in). The complete operation therefore contains both shapes. The article's example is a search index split into three shards. A coordinator sends the query to all three, each shard searches its own documents and returns candidates, and the coordinator merges and ranks them into one response.

### Explicit result contract
The coordinator decides what counts as completion. A search that promises full coverage must cover every relevant shard, while a product comparison page might return the offers received before a deadline and state that some providers did not respond. Absence changes the meaning of a result: a missing search shard does not mean its documents contain no matches, and a provider timeout does not mean the provider has no availability. The gathering process therefore needs a result contract that states which inputs are required, which may be omitted, and how incompleteness is represented. Plain event broadcasting does not need this return path, because the publisher of ArticlePublished may never collect the indexing, notification and analytics results.

> ❌ **Anti-pattern — treating missing branches as empty results:** returning a combined response that silently omits a shard or a timed-out provider and presents it as complete. **Why people do it:** (not stated by the author) the response looks normal, so the gap is easy to miss. **Consequence:** a user sees "no matches" or "no availability" when the truth is "unknown". **Fix:** define required and optional inputs in the contract and mark partial results as partial.

## How Fanout Multiplies Work
### Parallel execution and backend load
Parallel execution can reduce elapsed time, but it does not reduce the work that must be performed. The article's example is an API that receives 1K requests per second, where each request triggers 20 downstream calls. That layer generates approximately 20K calls per second before retries. A small increase in branches per request can therefore cause a large increase in backend traffic.

> ❌ **Anti-pattern — adding branches without counting them:** raising the number of calls one request makes, without checking the multiplied rate. **Why people do it:** (not stated by the author) each added call looks small when considered alone. **Consequence:** backend traffic grows by the product of request rate and branches, far beyond the change that was reviewed. **Fix:** track branches per request and active downstream calls as first-class signals.

### Waiting for the slowest required branch
Waiting for output adds a second cost. Suppose three independent calls take 40, 80 and 300 milliseconds. Run sequentially, they take roughly 420 milliseconds. Launched together and all required, they take roughly 300 milliseconds. Parallelism helps, but the slowest required branch still controls the overall completion time.

### Tail latency
As the number of required branches grows, there are more chances to hit an unusually slow response. These occasional slow responses form the tail latency of a service. Delays that seem rare in individual components become much more significant when a large request depends on many of them.

> 🔎 Added context: Tail latency is usually described with percentiles such as p99, meaning the latency that 99% of requests beat. This is a standard definition, not a figure from the article.

### Mandatory versus interchangeable branches
Failures behave very differently when every branch is mandatory. The article's example is 50 calls that each succeed independently 99% of the time. The chance that all 50 succeed is only about 60%.

> 🔎 Added context: 0.99 raised to the 50th power is about 0.605, which is where the article's "about 60%" comes from.

Fanout does not always reduce reliability, however. When you call independent replicas and accept one valid answer, the chance of success improves. The result depends on whether each branch is a mandatory piece of the answer or an interchangeable alternative.

### Retries multiply work
In the fanout pattern, retries can amplify work. If one branch fails and the application repeats the entire operation, it may repeat many successful calls as well. When an overload caused the original failure, this extra traffic can make recovery much harder. The section ends with an unfinished sentence that begins "Amazon's". The source page cuts it off, so this note does not complete it.

> ❌ **Anti-pattern — repeating the whole operation after one branch fails:** retrying the full fanned-out operation when only one branch failed. **Why people do it:** (not stated by the author) it is the simplest retry wrapper to write around a multi-call operation. **Consequence:** successful calls are repeated, adding load at the moment an overloaded dependency is trying to recover. **Fix:** retry only the failed branch, within a budget, as described in the control section.

## How Fan-In Works
### Aggregation
Fan-in becomes aggregation when inputs must be combined into a meaningful result. Convergence in general includes any stream of work arriving at one place. A monitoring system might combine several measurements into a regional total, and a reporting job might combine summaries from several data partitions into one package.

### The three aggregator decisions
An aggregator must decide three things: how to identify related inputs, when enough input has arrived, and how to combine them. The article's example is a report split into ten tasks. Each result carries a shared report ID and a distinct task ID. The report ID groups the results, the task ID identifies which contribution arrived, completion requires ten distinct successful task results, and the combination rule builds the report. Results can arrive in any order, so if the report must preserve task order, use task positions rather than arrival order.

> ❌ **Anti-pattern — relying on arrival order:** assembling the report in the order results arrive. **Why people do it:** (not stated by the author) it needs no extra bookkeeping. **Consequence:** the report's order depends on timing and can change between runs. **Fix:** place each result by its task position.

### Duplicate detection
Ten messages are not necessarily ten distinct results. A worker can finish its task, lose the acknowledgement and send the result again. If deliveries are counted without recognizing duplicates, an incomplete report can appear complete. Depending on the operation, duplicate detection is required.

> ❌ **Anti-pattern — counting deliveries instead of distinct results:** incrementing a counter for every message received. **Why people do it:** (not stated by the author) in normal operation deliveries and results match, so the shortcut appears to work. **Consequence:** one redelivered result makes an incomplete report look finished. **Fix:** key each contribution by its task ID and count distinct successful task IDs.

### Continuous streams and windows
Continuous streams raise a different completion problem, because the inputs may never stop. A monitoring system cannot wait for every measurement it will ever receive, so it might work with one-minute windows. Even then, arrival time and event time can differ. The system must decide, under a defined policy, whether to update the earlier window, route the late measurement elsewhere or exclude it.

> 🔎 Added context: Event time is when a measurement happened, and arrival time is when the system received it. A window groups a stream into fixed time intervals so that completeness can be judged per interval.

### Aggregation state
Aggregation also creates a different kind of state. The system must remember partial results, received task IDs and running totals. It needs a way to recover that state after a crash and to remove abandoned groups eventually. Otherwise, one permanently missing input can leave unfinished aggregation state accumulating indefinitely.

## How Fan-In Deals With Load
### Combined arrival rate
Fan-in can concentrate load even when every producer behaves as expected. The article's example has 200 devices, each sending 60 measurements per second, which together produce 12K measurements per second. If the receiving pipeline can sustainably process only 10K per second, its backlog grows by 2,000 every second. With those rates constant and nothing discarded, one minute adds 120K waiting measurements. The problem comes from the combined arrival rate.

### Queues buy time
A queue absorbs temporary bursts. Producers keep sending while consumers process at a controlled pace, which is the purpose of the queue-based load-leveling pattern. Buffering cannot compensate indefinitely, though, when arrivals come in much faster than processing capacity. Eventually you must increase capacity, reduce the incoming work, or accept rejection or loss, according to the application's requirements.

> ❌ **Anti-pattern — treating the queue as unlimited capacity:** letting the backlog grow while arrivals exceed processing. **Why people do it:** (not stated by the author) a growing queue does not produce an immediate error. **Consequence:** the backlog keeps increasing, as the 2,000-per-second example shows. **Fix:** compare arrival and processing rates, and decide in advance how to add capacity, reduce input, or reject work.

### Queue age, not just length
Queue length shows only one part of the picture. The age of the oldest waiting item tells you how delayed the work has become. A queue holding old notifications can be a serious user-facing problem even when plenty of storage is available. A slow job can also delay unrelated work when a shared queue feeds limited capacity. Separate queues or worker pools for different workload classes can help, although they add scheduling decisions.

### Receiver limits
The receiving service may be limited by CPU for processing, memory for partial results, network bandwidth, storage throughput, or contention on a shared record. Adding workers helps only when the constrained resource can benefit.

> ❌ **Anti-pattern — adding workers to the wrong bottleneck:** scaling consumers when the real limit is a shared record or storage throughput. **Why people do it:** (not stated by the author) more workers is the most common first response to a backlog. **Consequence:** the extra workers queue up behind the same constraint and add no throughput. **Fix:** identify which resource is saturated before scaling.

### Hot keys
Fan-in can also produce uneven load. If events are partitioned by customer ID, one exceptionally busy customer can overwhelm its partition while the others stay lightly used. This is a hot key. A large cluster can therefore contain a small overloaded convergence point.

## How to Control the Amount of Work
Once the shapes are visible, place limits where work branches and where it converges. The aim is to keep work moving within the capacity that is available.

### Bounded concurrency
A request with 1K subtasks does not need to launch all 1K calls at once. A worker pool can run a limited number at a time. That may lengthen completion time for that request, but it reduces immediate pressure on shared resources. Limits are also needed across requests: if each of 1K concurrent requests launches 20 more calls, the system still permits 20,000 calls.

> ❌ **Anti-pattern — bounding concurrency only inside one request:** each request is limited, but the total is not. **Why people do it:** (not stated by the author) per-request limits are local to the code that is being written. **Consequence:** 1K concurrent requests with 20 calls each still produce 20,000 calls. **Fix:** add a shared limit across requests as well.

### Deadline budget
Give the whole operation a deadline. If the caller has 500 milliseconds and preparation consumes 100, the downstream work must fit the remaining 400 milliseconds, including the time needed to combine and return results.

> ❌ **Anti-pattern — a fresh timeout at every nested call:** giving each nested call its own full 500-millisecond allowance. **Why people do it:** (not stated by the author) each call's timeout is set in isolation. **Consequence:** the nested calls together overshoot the original request's budget. **Fix:** pass the remaining deadline down, so each call inherits what is left.

### Cancellation
When the request expires, downstream activities should receive cancellation where it is supported, and they should stop work that is no longer useful.

### Budgeted retries and jitter
Retry only eligible failed operations, within the remaining deadline. Cap the number of attempts and wait longer between them. Jitter, a random variation added to the wait, helps prevent clients from retrying together. If an operation has side effects, you also need a way to avoid repeating those effects.

> 🔎 Added context: Idempotency means that repeating an operation has the same effect as doing it once. It is the usual way to make retries of side-effecting operations safe.

### Backpressure
Backpressure means a slower stage influences how quickly an upstream stage supplies work. A consumer might request smaller batches or accept fewer concurrent operations.

### Isolation and explicit degradation
Separate consumer queues or connection pools can keep a struggling analytics task from consuming the capacity that notifications need. This isolation has limits when branches still share a broker, a database or a network.

### Optional results
For user-facing requests, identify optional results in advance and handle them accordingly. A page might omit recommendations while still showing its essential content.

## Conclusion
### Reshape the work before adding machines
Reshaping the work pattern comes before adding machines. Capacity increases can help, but sometimes the better improvement is changing how much work branches out or converges.

### Reduce fanout by routing precisely
Unnecessary fanout can be reduced by routing more precisely. A query that contains a customer ID identifying one data partition should contact that partition instead of broadcasting to every shard. Filtering irrelevant event subscriptions avoids deliveries that recipients would immediately discard.

### Partition fan-in
Fan-in can be partitioned by assigning different customers, reports or devices to different aggregators, so each aggregator handles a subset of the state. This works when those groups can progress independently. The partitioning scheme must still account for hot keys and any ordering requirements.

### Aggregate in stages
Instead of sending every raw measurement to one central service, local collectors can send partial totals to regional aggregators, which then send regional totals onward. This reduces traffic and processing at the final convergence point. The article's figure "Aggregate in stages" shows devices -> local -> regional -> global, with each stage passing (sum, n).

### Partial results must carry enough information
Partial results must preserve enough information for a correct final answer. Counts and sums combine naturally. For an average, each collector sends a sum and a count, and the final stage adds them and divides the combined sum by the combined count. The article's example: group A has 2 items averaging 10, and group B has 8 items averaging 20. The average of the two averages gives 15, which is wrong. Summing and counting gives (20+160)/10 = 18, which is right.

> ❌ **Anti-pattern — averaging local averages:** taking the mean of per-group averages. **Why people do it:** (not stated by the author) each group's average is already available, so averaging them looks like a free final step. **Consequence:** when groups have different sizes, the result is generally wrong, as the 15-versus-18 example shows. **Fix:** send sum and count from each stage and divide only at the end.

### Measure the pattern
Measurements must match the pattern. For fanout, the useful signals are branches per request, active downstream calls, retry attempts and slow required branches. For fan-in, the useful signals are arrival rate, processing rate, oldest-item age, unfinished aggregation state and load per partition.

## 🧠 Mental models
### Workload shape versus item path
**The model:** Judge a system by two views at once: the aggregate shape of the work (many requests spread across servers) and the path of one item (one request that creates five branches).
**How to apply it:** Measure branches per request as well as requests per second, because a small per-request fanout multiplies across the whole load.

### The slowest required branch sets the latency
**The model:** When every branch is required, completion time equals the slowest branch, not the average.
**How to apply it:** Ask which branches are truly required. Make optional ones non-blocking, and watch the tail latency of the required ones.

### Mandatory pieces versus interchangeable alternatives
**The model:** Failure math depends on the role of each branch. Mandatory branches compound failure, while independent replicas where one valid answer is enough improve the odds of success.
**How to apply it:** Before fanning out, classify each branch as required or interchangeable, and only then estimate the probability of success.

### Carry sums and counts between stages
**The model:** Partial results combine correctly only when they carry the state the final step needs, such as sums and counts. Averages of averages do not combine correctly.
**How to apply it:** Pass sum and count from each stage, and divide only in the final stage.

## 🔑 Key takeaways
- Fanout multiplies backend traffic: 1K requests per second with 20 downstream calls each means about 20K calls per second before retries.
- Parallel calls cut elapsed time but not total work, and the slowest required branch sets completion time, about 300 milliseconds instead of 420 in the example.
- Fifty mandatory calls that each succeed 99% of the time succeed together only about 60% of the time, while interchangeable replicas can raise the chance of success.
- Fan-in needs a result contract: identify related inputs, decide when enough has arrived, combine them, and detect duplicates.
- Queues only absorb temporary bursts; 200 devices sending 60 measurements per second into a 10K-per-second pipeline grow the backlog by 2,000 every second.
- Bound concurrency and deadlines across the whole request, not per call, and retry only failed branches within a budget, with jitter.
- Partition fan-in or aggregate in stages, and make sure partial results carry sums and counts rather than averages.

## 🏛️ For Kenji
_This is an interpretation, not the author's._ In a Staff architect's review, the article gives a lens for any design in which one request calls many services or many producers feed one consumer: find the branch points and convergence points, then ask what the result contract says when a branch is missing. A question it raises for your architecture governance work: when a team adds fanout or aggregation to a critical path, which completeness guarantee does the business accept, and who makes that decision?

## 📚 Reading plan
### From the article
- The article text cites no links. It names the RabbitMQ fanout exchange and the queue-based load-leveling pattern without giving URLs.
### To go further
- Queue-based load leveling: the pattern the article relies on to absorb bursts; read how it trades latency for smoother processing.
- RabbitMQ fanout exchange: the concrete broker mechanism for sending one message to every bound queue.
- Tail latency: why rare slow responses dominate when one request depends on many components.
- Retry budgets and jitter: how to cap retries within a deadline without synchronized retry waves.
- Hot keys in partitioned systems: how one busy partition key can overload a large cluster.

## 🔗 Concepts
- [Distributed system](/concepts/backend-systems/distributed-system.md)
- [Load balancing and backpressure](/concepts/backend-systems/load-balancing-backpressure.md)
- [Message queue and asynchronous messaging](/concepts/backend-systems/message-queue.md)
- [Latency, throughput and tail latency](/concepts/backend-systems/latency-throughput.md)
- [Retry storm](/concepts/backend-systems/retry-storm.md)
- [Idempotency](/concepts/backend-systems/idempotency.md)
- [Availability and reliability](/concepts/backend-systems/availability-reliability.md)
- [Fault tolerance and redundancy](/concepts/backend-systems/fault-tolerance.md)
- [Scalability (vertical and horizontal)](/concepts/backend-systems/scalability.md)
- [Observability (logs, metrics, traces)](/concepts/cloud-infra/observability.md)
- [Batch vs stream processing](/concepts/data/batch-stream-processing.md)
- [Replication and partitioning (sharding)](/concepts/backend-systems/replication-partitioning.md)
- [Fan-out and fan-in](/concepts/backend-systems/fanout-fan-in.md)
