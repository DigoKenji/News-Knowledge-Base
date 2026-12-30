---
type: Narration
title: 'FanOut and FanIn: Two Shapes of Distribution'
description: 'Audio episode (about 7 minutes) on the note "FanOut and FanIn: Two Shapes of Distribution".'
narrates: /notes/backend-systems/2026-12-30-fanout-and-fanin-two-shapes-of-distribution.md
lang: en
order: 3
est_minutes: 7
style: dialogue
notion_url: https://app.notion.com/p/446baf74172d815db513db219091ec03
---
A: {Upbeat, curious, leaning in} Today's episode is "FanOut and FanIn: Two Shapes of Distribution," from ByteByteGo, published December seventeenth. Why should an architect care? <short pause> Because most scaling advice skips the arrows between the boxes.

B: {Calm, confident explanation with natural pauses} Right. Architecture diagrams show services, databases, caches and queues. This article asks how work moves between them. Does one request branch into many operations? Do many streams converge on one destination?

A: {Curious, a little skeptical} So the arrows matter more than the boxes?

B: {Calm, confident} That's the core idea. |Mm-hmm.| Before adding machines, reshape how work branches out, which is fanout, and how it converges, which is fan-in. Those two shapes multiply load, latency and failure risk.

A: {Thoughtful} So scaling starts with the shape of the work. <short pause> Adding servers comes later.

B: {Warm, nodding} Exactly.

A: {Upbeat, leaning in} Let's start with fanout.

B: {Calm, explaining} Fanout means work spreads from one source toward many destinations. It serves two intents. One is broadcasting. An article-published event reaches an indexing service, a notification service and an analytics service, and each does something different with it.

A: {Quick, interested} And the other intent?

B: {Calm} Dividing a workload. Ten thousand photographs get split so each worker gets a different subset. Quick detour: a message broker often handles distribution. RabbitMQ, for example, has a fanout exchange that routes one message to every bound queue.

A: {Thinking aloud} And fan-in is the reverse?

B: {Calm, explaining} Yes. Many sources meet at one destination. The article's dashboard example shows both. Building one dashboard triggers calls for account details, recent activity and recommendations. That's fanout. When the responses return, that's fan-in.

A: {Surprised, half laughing} So one page load uses both shapes?

B: {Amused} Exactly. <short pause> Put them together and you get scatter-gather. Quick detour: a component scatters work to several receivers, then gathers their answers. The note's example is a search index split into three shards. The coordinator sends the query to all three, then merges and ranks the candidates.

A: {Curious} Where does this get tricky?

B: {Explaining} In missing branches. A search promising full coverage must cover every shard. A missing shard doesn't mean no matches, and a timed-out provider doesn't mean no availability. So the gathering stage needs a result contract, stating what's required, what's optional, and how partial results get marked.

A: {Concerned} So "empty" and "unknown" look identical unless someone designs for the difference.

B: {Firm} Right. |Yeah.| Plain broadcasting doesn't need that return path, though. The publisher of an article-published event may never collect the results.

A: {Curious} Does parallel execution help?

B: {Calm} It cuts elapsed time, not total work. Say an API gets one thousand requests per second, and each request triggers twenty downstream calls. That layer sees about twenty thousand calls per second before retries. Small increases per request multiply across the whole load.

A: {Genuinely surprised} Twenty thousand from one thousand? <gasp>

B: {Calm} Yep. |Hmm.| Waiting is a second cost. Three independent calls take forty, eighty and three hundred milliseconds. Run in sequence, that's about four hundred twenty. Run together, all required, about three hundred. The slowest required branch sets completion time.

A: {Thoughtful} And more required branches means more chances to hit a slow response.

B: {Explaining} Yes, that's tail latency. Quick detour: it's usually described with percentiles such as p99, the latency that ninety-nine percent of requests beat.

A: {Skeptical} Does fanout always hurt reliability?

B: {Calm} No. If fifty mandatory calls each succeed ninety-nine percent of the time, all fifty succeed only about sixty percent of the time. But call independent replicas and accept one valid answer, and your odds improve. It depends on whether each branch is required or interchangeable.

A: {Quick, pointed} And retries?

B: {Explaining} Repeating the whole fanned-out operation repeats successful calls too. If an overload caused the failure, that extra traffic makes recovery harder. Retry only the failed branch, within a budget, with jitter, which is random variation in the wait so clients don't retry together.

A: {Upbeat} Now the converging side.

B: {Calm, explaining} Fan-in becomes aggregation when inputs combine into one result. The article's example is a report split into ten tasks. Each result carries a shared report ID and its own task ID. The aggregator groups by report, counts distinct successful tasks, and builds the report only at ten.

A: {Quick} Why distinct? <short pause>

B: {Explaining} A worker can finish, lose the acknowledgement and send the result again. |Oh.| If you count deliveries, one duplicate makes an incomplete report look complete. Key each contribution by task ID. And since results arrive in any order, place them by task position, not arrival order.

A: {Amused} So the bug only shows up when the network misbehaves. <chuckles>

B: {Dry} Which is exactly when you least want surprises.

A: {Curious} What about endless streams, where the inputs never stop?

B: {Calm} Then you can't wait for everything, so you use windows, fixed time intervals. Quick detour: event time is when a measurement happened, and arrival time is when the system received it. A late measurement needs a policy. Update the earlier window, route it elsewhere, or drop it. The aggregator also holds partial totals and task IDs, which must survive a crash and be cleaned up when abandoned.

A: {Concerned} And a queue soaks up the burst, right?

B: {Firm} Temporarily. Take two hundred devices, each sending sixty measurements per second. That's twelve thousand per second. If the pipeline handles ten thousand, the backlog grows by two thousand every second. In one minute, that's a hundred twenty thousand waiting measurements.

A: {Serious} So decide early: add capacity, reduce input, or reject work.

B: {Calm} Right. Watch queue age, not just length. The oldest waiting item shows how late the work is. Also watch hot keys. One busy customer can overwhelm its partition while the rest of the cluster sits idle. And more workers help only if they aren't stuck behind a shared record or storage limit.

A: {Upbeat} Where does this show up in systems an architect designs?

B: {Calm, explaining} Wherever one request calls many services. A query containing a customer ID should reach one partition, not every shard. Filter event subscriptions so nobody gets messages they'd discard. For metrics, local collectors can send partial totals to regional aggregators, then to a global one.

A: {Thoughtful} Partial totals. But what about averages?

B: {Explaining} That's the trap. Group one has two items averaging ten. Group two has eight items averaging twenty. Average the averages and you get fifteen, which is wrong. Send sums and counts instead, and you get eighteen. Divide only at the end.

A: {Serious} What should we watch for most?

B: {Firm} Per-request limits that ignore the total. A thousand concurrent requests, each making twenty calls, still means twenty thousand calls. Bound concurrency across requests, not just inside one. <short pause> And don't give every nested call a fresh five-hundred-millisecond timeout. Pass the remaining deadline down.

A: {Quick, reacting} So each call looks fine, and the total overshoots.

B: {Calm} Yes. |Right.| And retries are only safe when the operation is idempotent, meaning repeating it has the same effect as doing it once.

A: {Calm, reflective} <long pause> Quick recap. Fanout multiplies calls, and fan-in concentrates load. Limit both, state what a complete result means, and carry sums and counts between stages. Those shapes, more than server count, decide whether a system stays within capacity. Two questions for you, Kenji, with no answers from us. <short pause> First, where in your current design does one request fan out to the most calls? Second, when your team's aggregation counts results, does it count distinct tasks or raw deliveries?
