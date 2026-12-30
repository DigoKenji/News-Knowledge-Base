---
type: Narration
title: How a shared merchant data service can degrade gracefully
description: Audio episode (about 7 minutes) on the note "How a shared merchant data service can degrade gracefully".
narrates: /notes/backend-systems/2026-12-30-how-a-shared-merchant-data-service-can-degrade-gracefully.md
lang: en
order: 2
est_minutes: 7
style: dialogue
notion_url: https://app.notion.com/p/446baf74172d8114b610d36a14880b29
---
A: {Upbeat, curious, leaning in} Today's piece is from Grab Engineering, written by Kang Huang. It's called How a shared merchant data service can degrade gracefully. Why should an architect care?

B: {Calm, confident explanation with natural pauses} Because a small cache glitch turned into database exhaustion and a real drop in availability. <short pause> The trigger was tiny. The damage came from how each layer responded.

A: {Surprised, half laughing} Wait, really? A small glitch did all that?

B: {Calm} Yes. |Mm-hmm.| And the fix isn't a better cache alone. It's explicit limits on what every layer does when the cache fails.

A: {Thoughtful, slower} So what's the core thesis, in plain words?

B: {Calm, confident explanation with natural pauses} A shared read service degrades gracefully only under three conditions. Every fallback to a shared dependency is bounded. Callers are isolated by business impact. And stale data is served only inside an explicit freshness window.

A: {Warm, checking it landed} So: bounded fallbacks, impact-based isolation, and time-limited stale data. Did I get that?

B: {Calm} You got it. Let's start with the service itself.

A: {Curious, leaning in} So what is the merchant data service, or MDS?

B: {Calm} It's a shared read service for merchant information. Apps ask things like, is this outlet open, or does this merchant accept orders manually? Reads far outnumber changes, so it uses cache-aside.

A: {Curious} Quick detour: what's cache-aside?

B: {Calm, confident explanation with natural pauses} The application checks the cache first. On a miss, it reads the database and writes the result back to the cache. <short pause> So the database only sees the share of traffic the cache doesn't serve.

A: {Nodding, reflective} Good. So what's the catch?

B: {Calm} The design treats a cache failure exactly like a miss. |Oh.| That's safe only while failures are rare. When Redis is slow or erroring, every read falls through to a database sized for a small miss rate.

A: {Surprised} So the database suddenly gets nearly everything.

B: {Calm} Essentially. That's the first of three gaps the incident exposed.

A: {Serious, leaning in} What actually happened, step by step?

B: {Calm} Cache reads timed out and fell back to the database. Fallback demand rose, database errors climbed, and callers started retrying. That's a cascading failure: a local fault triggers a response that adds load, which causes more faults. The article links this to Google's Site Reliability Engineering book, SRE for short.

A: {Curious} Quick detour: what's a retry storm?

B: {Calm, explaining} Surge of retried requests, hitting a struggling dependency all at once. Retries look safe for a transient error. <short pause> Against a saturated dependency, though, they're extra load, not recovery. |Right.| That's why recovery took longer.

A: {Upbeat, leaning in} So what did the redesign change?

B: {Calm, confident} An admission controller now sits right before the database on the fallback path. Each fallback query must take capacity from a shared token budget before it runs. If none is left, the request is rejected quickly, not queued.

A: {Curious} What does admission control mean, in plain terms?

B: {Calm} Deciding, for each request, whether to admit it based on current capacity. Think of the token budget as a shared pool of units of database work. Each query spends units, and when the pool is empty, the request is refused.

A: {Skeptical} Doesn't that refuse real users?

B: {Calm} Sometimes, yes. |Yeah.| The article says so openly. In the controlled load tests, the limiter traded some request success for lower database saturation.

A: {Stunned, quiet} How bad did it get without the limiter?

B: {Calm, confident explanation} Central processing unit, or CPU, use climbed to three hundred fifty-nine percent at five thousand queries per second, or QPS. With the limiter, it flattened at an eighty-six percent ceiling. The limiter doesn't make the database faster. It caps the work it accepts.

A: {Stunned, quiet} Wow. <gasp> So the rejections are the price of staying out of saturation.

A: {Curious} Does every query cost the same?

B: {Calm} No. A point lookup costs one unit for critical callers, two for standard, and three for deferrable. An indexed range seek costs three, four or five. Lower-priority work burns its share faster. Those values are illustrative, not production settings.

A: {Thoughtful} And the bulkheads?

B: {Calm, confident explanation with natural pauses} The bulkhead is a ship's watertight wall. A breach floods one compartment, not the whole hull. In MDS, each request class gets its own cache connection pool and its own circuit breaker. The circuit breaker stops calls to a failing operation, so that path gets room to recover.

A: {Quick, sharp} So a flood in batch jobs can't drain the order path?

B: {Calm} Mostly. |Right.| But the article is explicit: if the shared dependency itself fails, every class feels it. Bulkheads reduce interference. They don't protect against a database that's down.

A: {Practical, curious} What can an on-call engineer do mid-incident?

B: {Calm} Scoped runtime traffic controls, with no deployment. <short pause> Rules run from narrow to broad: one client and one operation, then one request class and one operation, then a whole request class. Health checks stay exempt, so health-based routing keeps working.

A: {Impressed} So you target the exact source first, and widen only if you must.

A: {Skeptical} What about the callers? Their retries are part of the loop.

B: {Calm} The SDK now has an opt-in cache. On approved read paths, it can serve a stored value when fresh reads fail. <short pause> Every value carries its own freshness window, and past that window, the caller gets an error.

A: {Practical, leaning in} Where would this matter in a system an architect designs?

B: {Calm} Any shared read service with callers of very different importance. The article's examples run from order and cashier traffic at the top, through partner and ads, down to operation services and batch jobs. <short pause> Priority should come from authenticated identity, not a header a caller sets.

A: {Serious} What are the traps?

B: {Calm, confident} First, trusting caller-supplied priority. One batch job sending a high-priority label can claim capacity meant for user-facing reads. <short pause> The fix is to derive the class from identity, and default unknown callers to the lowest class, P2.

A: {Surprised, half laughing} So an unknown caller starts at the bottom of the list.

B: {Calm} Right. Second, stale data without a limit. |Yeah.| Any client that returns whatever it last cached can serve stale answers indefinitely, unnoticed. The fix is a freshness window per value.

A: {Concerned} And third?

B: {Calm} Testing controls one at a time. Retries, cache expiry, limiters and stale serving interact, so failures often come from how they combine. Test them together under realistic overload.

A: {Slow, reflective} <long pause> Quick recap. No shared service can make its dependencies infallible. What it controls is how much work it sends toward a failing dependency, whose work goes first, and what callers do when answers are delayed. Bound every fallback, isolate callers by impact, and serve stale data only on approved paths.

A: {Thoughtful, calm} Two questions to carry with you. Why does a fallback without a budget amplify a failure instead of containing it? And why is priority from authentication safer than a label the caller sets?
