---
type: Narration
title: Scaling Service-to-Service Authorization at Uber
description: Audio episode (about 8 minutes) on the note "Scaling Service-to-Service Authorization at Uber".
narrates: /notes/security/2026-12-26-scaling-service-to-service-authorization-at-uber.md
lang: en
order: 3
est_minutes: 8
style: dialogue
notion_url: https://app.notion.com/p/442baf74172d8184a44ceccbc32fc0f3
---
A: {Upbeat, curious, leaning in} Today's topic is a piece from Uber Engineering called "Scaling Service-to-Service Authorization at Uber," written by Yangmin Zhu, Amogh Budhkar, Gustavo Ciotto Pinton, and Matt Mathew, published on December eighteenth. Why should an architect care?

B: {Calm, confident, with a knowing tone} Because the hard part isn't the decision itself. <short pause> Uber had thousands of workloads talking for years, and some connections only appear during quarterly reports or scheduled jobs. |Mm-hmm.| Miss one legitimate caller when you enforce a policy, and you get an outage.

A: {Genuinely curious} Wait, so nobody knew who was calling whom? Okay, what's the thesis in plain words?

B: {Clear, steady} The thesis is that authorization at scale is a lifecycle problem. Evaluating a rule is cheap. Discovering real dependencies, rolling policies out safely, and keeping them least privilege over time is the real work.

A: {Checking the notes, thoughtful} So the decision is cheap, and maintaining it is the project.

B: {Calm} Exactly. |Right.| Let's go step by step, starting with how the pieces fit together.

A: {Curious, leaning in} First, how does this fit into zero trust? I've heard the phrase so often it's gone a little vague.

B: {Explaining patiently} Fair enough. Zero-trust architecture means no implicit trust based on network location. Every request is authenticated and checked against policy at the moment it's made, and each caller gets least privilege, meaning only the access its task needs. Being inside the network doesn't get you through.

A: {Thoughtful, working it out} So authentication is who you are, and authorization is what you're allowed to do.

B: {Calm} Right, two separate steps. Mutual TLS, or mTLS, lets both sides prove who they are before any data flows. |Oh.| Then the destination's proxy checks the policy. Being verified doesn't mean being permitted.

A: {Quick, interested} Quick detour: what's a service mesh, exactly?

B: {Explaining} It's an infrastructure layer of proxies that carries traffic between services. Each connection gets an identity, encryption, and enforced policy, without any change to application code. Think of it as a checkpoint at every door, so no team has to build its own.

A: {Upbeat, moving on} Now, who writes the rules? Do service owners touch proxy configuration?

B: {Calm, confident} No, and that was deliberate. Envoy, the proxy on each host, enforces the rules. Owners write policies in Charter, Uber's internal policy system. Then Envoy Manager combines each policy with which workloads run on each host and which ports they use, and produces the role-based access control, or RBAC, configuration. |Mm-hmm.| Hand-editing proxy rules was the anti-pattern they avoided.

A: {Surprised, half laughing} Okay, but how do you build the list of callers for thousands of services?

B: {Calm, explaining} You don't ask owners to list them from memory. <short pause> Uber first ran Envoy in shadow mode across all workloads. Shadow mode evaluates the policy and records denials, but blocks nothing. Per-connection logs were too heavy to ingest fleet-wide, so they moved mainly to aggregated metrics on M3, Uber's metrics platform.

A: {Curious, leaning in} And how long do you watch traffic before trusting it?

B: {Explaining} The window was a business decision. Trips and deliveries run constantly, but monthly payments, quarterly reporting, and scheduled jobs run on other cadences. So they watched for several months to catch the infrequent ones.

A: {Thoughtful} So the observation window follows the business calendar, not an arbitrary number.

B: {Calm, confident} Right. And fleet-wide analysis showed patterns no single owner could see. Typical product services have fewer than twenty callers. One MySQL health check probes over two thousand instances. Over three thousand workloads call one configuration service. More than fifteen platform teams modeled those shared patterns once, instead of rediscovering them for every instance.

A: {Skeptical, curious} Why not write a policy per API? That sounds more precise.

B: {Calm, explaining} It is more precise, but across more than one hundred thousand APIs, that's a huge management burden for little gain. <short pause> So the default boundary became the service and environment. Finer rules get added only where the risk justifies the cost.

A: {Upbeat, leaning in} Now the scary part: turning enforcement on.

B: {Calm, explaining} Even a logically correct policy can cause an outage in an evolving system. So before a workload left shadow mode, they ran readiness checks. Shadow denials had to reach zero and stay there over a defined lookback period, and early on, a human reviewed the policy. Rollout was staged by business criticality, so lower-risk systems taught them first.

A: {Surprised, half laughing} So enforcement gets treated like a deployment?

B: {Confident} Exactly. Policy changes got the same care as a high-risk release. <short pause> The change went to a canary zone first, a small slice of traffic where problems show up early. Then it moved one zone at a time, with bake times in between. Bake time is a pause at each stage, while the change is watched before it goes further. If new denials appeared, the rollout stopped, rolled back automatically, and notified the owner. Caller removals were also simulated against historical traffic first, and an emergency switch could disable authorization quickly.

A: {Thoughtful, slower} Did a clean observation window prove the policy was complete?

B: {Calm} No. <short pause> One service had over three months of clean observation, then a manually triggered advertising campaign hit a call path that never appeared in that window. History is strong evidence, but it's never a guarantee. |Yeah.|

A: {Curious, leaning in} And did the platform itself ever cause trouble?

B: {Explaining} Updating Envoy's RBAC configuration could drain long-lived connections on the affected filter chain. So a broad change could churn connections across thousands of hosts within seconds. <short pause> The fix had three parts. Keep multiple policy versions. Make translation deterministic, so identical input gives identical ordering. And let caller removals bypass batching, so access is revoked promptly, while additions wait for normal propagation.

A: {Practical, curious} Where does this show up in a system an architect designs?

B: {Calm, confident} Anywhere you add enforcement to an existing estate where the dependency map is incomplete. Shared platform services are the big one. One configuration service that thousands of workloads call needs a single reviewable policy, not thousands of hand-written ones. And the scale is real: over three and a half million authorization decisions per second, more than a quarter million callers in policies, after four years of work.

A: {Sharp, leaning in} Watch-out time. What trade-offs matter most?

B: {Calm, explaining} Wildcards are one. An identity written with a wildcard at the end grants a whole class of services at once, and the baseline quietly weakens. Charter rejects that. The other is stale permissions. Callers that stopped existing stay allowed indefinitely, so Uber flags inactive callers for removal, and that workflow is being extended.

A: {Quick, interested} And how do developers catch these earlier?

B: {Calm} Linters flag code changes that add new service-to-service call paths, and tell the developer the authorization policy may need updating. That catches the gap during code review, before the new integration ships without access.

A: {Calm, reflective} <long pause> So here's the recap. Authorization at scale is a lifecycle, not a single decision, and the hard work is discovery, rollout, and maintenance. Uber treated policy changes like production deployments, with shadow mode, canaries, simulation, and rollback. And least privilege never finishes, so automate the confident parts and keep humans on the judgment calls.

A: {Warm, encouraging} Two questions to carry with you. First, why did caller removals skip the batching that additions had to wait for? And second, what would you need to see before moving one of your own services from shadow mode into enforcement?
