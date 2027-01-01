---
type: Narration
title: How Uber Validates Failover Resilience In Production
description: Audio episode (about 7 minutes) on the note "How Uber Validates Failover Resilience In Production".
narrates: /notes/cloud-infra/2027-01-01-how-uber-validates-failover-resilience-in-production.md
lang: en
order: 3
est_minutes: 7
style: dialogue
notion_url: https://app.notion.com/p/448baf74172d814199a8f682898c84d2
---
A: {Upbeat, curious, leaning in} Today's episode, How Uber Validates Failover Resilience In Production, is about how Uber checks that failover really works, in production, with live traffic. It's from Uber Engineering, published in December twenty twenty-six, by Johan Mena, Tony He and Jingyu Cai.

B: {Calm, confident} And an architect should care because a backup nobody has tested can become an outage of its own. Uber learned that in October 2020.

A: {Curious, a little skeptical} Wait, really? What happened?

B: {Measured, explaining the incident} One database cluster tracking delivery orders failed. Failover sent its traffic to another region that was already busy, and it overloaded. |Oh.| That's a cascading failure, where the reaction to one failure overloads something else.

A: {Thoughtful} So how do you test failover without a full drill every day?

B: {Calm, confident} <short pause> Drills are planned, full-scale rehearsals run in production, but they're rare and hard to coordinate. The thesis is that you can validate each service continuously, by shifting live traffic onto it under automated safety controls.

A: {Gently repeating it back} So each service gets checked all the time, and safety checks keep it from going wrong.

B: {Amused, relaxed} Pretty much.

A: {Curious} What does failover resilience mean here?

B: {Calm, explaining} Moving traffic off a failed region onto the capacity that's left. Resilience is whether that capacity can absorb the displaced load at peak. <short pause> So it's a capacity question as much as a correctness question.

A: {Thoughtful} Why not load test a staging copy?

B: {Patient, explaining} Staging copies are costly and drift from production. |Right.| Production traffic shifts through the day, cache hit rates fluctuate, and users behave unexpectedly. Synthetic traffic misses all of that.

A: {Wry, half laughing} So it's just one problem, and it's production. <chuckles>

B: {Calm, confident} Exactly. That brings us to Muttloader, Uber's system for this. <short pause> Quick detour: a traffic drain takes some instances out of rotation, so their requests land on the rest. Uber uses it on healthy instances, on purpose, to add load.

A: {Surprised but interested} An incident tool turned into a test tool?

B: {Calm} Yes. The rerouting happens in the service mesh, the layer of proxies between services, so no application code changes. |Mm-hmm.|

A: {Curious} What's the target?

B: {Calm} Usually central processing unit, or CPU, utilization: how hard the instances are working. The controller shifts traffic onto fewer instances until that target is reached, then holds it for a set soak duration.

A: {Quizzical} How does it move traffic without overshooting?

B: {Calm, explaining} It uses a PID controller, which stands for proportional-integral-derivative. It corrects based on the current gap to the target, the gap accumulated over time, and how fast the gap is changing.

A: {Thoughtful} And how aggressive should it be?

B: {Calm} Too aggressive and it overloads the service. Too passive and the test is useless. <short pause> So Uber uses a default configuration that works for most services, with no hand tuning.

A: {Wry, amused} Thousands of hand-tuned controllers, no thanks.

B: {Calm} Right. The traffic shifter only works while the service stays healthy, and that's the health monitor's job.

A: {Leaning in, serious} Then let's talk safety.

B: {Calm, confident} First, eligibility. The eligibility validator checks capacity spread across zones, steady traffic, a topology that allows quick redirection, and CPU that scales predictably with requests. |Yeah.| Services that fail simply don't get tested.

A: {Surprised} Excluded on purpose?

B: {Calm} Yes. Testing a service that can't be kept safe is worse than not testing it.

A: {Curious} What watches during the test?

B: {Calm} Muttloader watches hundreds of signals. It subscribes to each owner's alerts with tighter thresholds. Its best early signal is request queue latency, which rises before response latency spikes.

A: {Curious} So waiting for the alert is too late.

B: {Calm} Right. Alerts fire once users are already affected.

A: {Thoughtful} And the platform itself?

B: {Serious, calm} A platform bug can be as damaging as an overloaded service. So every code change faces automated load tests on synthetic services, and a failed invariant means rollback and human review.

A: {Quick reaction} Sensible. And a test that never stops adding load?

B: {Calm} Every traffic movement sets an expiration time, and a separate system pages the team about any operation that outlives it.

A: {Curious} How big is a test?

B: {Calm} Quick detour: blast radius is how much production gets hit when something goes wrong. Uber keeps each test as small as it can while still being useful.

A: {Thoughtful} And stateful systems, like storage?

B: {Calm} They keep data on particular instances, so their traffic can't simply move to fewer nodes. Uber tests the stateless services in front of them instead.

A: {Upbeat, leaning in} Where does this show up in a system an architect designs?

B: {Calm, confident} Three places. Autoscalers add capacity when load rises, and a measured limit lets them keep a smaller buffer, which the article ties to tens of millions of dollars in savings. Canary releases, where a small share of traffic gets the new version first, can use the same shifter. |Right.| Load balancing comparisons can too.

A: {Serious, leaning in} Watch out. What are the traps?

B: {Calm} Testing on a schedule. Confidence peaks right after a drill and decays as services change. <short pause> Fix it with continuous validation.

A: {Thoughtful} And the opposite, testing everything?

B: {Calm} It maximizes coverage, but some services can't be kept safe. <short pause> Gate each test with eligibility and accept some exclusions.

A: {Skeptical} What about noisy alerts?

B: {Calm} A noisy alert aborts tests that could have finished. Owners can exclude it, which raises success but weakens monitoring. |Hmm.| It's a trade-off they control.

A: {Thoughtful, wrapping up} <long pause> Failover is a capacity question, and drills go stale between runs. Uber's answer is Muttloader, pushing live traffic onto one service at a time. Eligibility gates and tighter-than-alert thresholds make that safe enough for production.

A: {Calm, inviting thought} Two questions to think about. What made the 2020 failover an outage of its own? And why does Muttloader watch queue latency instead of waiting for the alert?
