---
type: Article Summary
title: Scaling Service-to-Service Authorization at Uber
description: At Uber's scale, authorization's hard part is managing policy lifecycle, not the policy decision itself.
resource: https://www.uber.com/us/en/blog/service-to-service-authorization/
tags:
- security
- iam
- zero-trust-architecture
- authentication-authorization
- least-privilege
- shadow-testing
- canary-deploy
- blast-radius
- ci-cd
- policy-as-code
- identity-access-management
- observability
- service-mesh
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-26T06:47:00-03:00'
sources:
- resource: https://www.uber.com/us/en/blog/service-to-service-authorization/
  title: Scaling Service-to-Service Authorization at Uber
  author: Yangmin Zhu, Amogh Budhkar, Gustavo Ciotto Pinton, Matt Mathew
status: stable
source_url: https://www.uber.com/us/en/blog/service-to-service-authorization/
source: Uber Engineering
source_type: blog
published: '2026-12-18'
domain: security
subdomain: iam
concepts:
- zero-trust-architecture
- authentication-authorization
- least-privilege
- shadow-testing
- canary-deploy
- blast-radius
- ci-cd
- policy-as-code
- identity-access-management
- observability
- service-mesh
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/442baf74172d8184a44ceccbc32fc0f3
---

# Scaling Service-to-Service Authorization at Uber

## 🎯 Core thesis
At Uber's scale, the hard part of service-to-service authorization is managing the policy lifecycle (discovering real dependencies, rolling policies out safely, and keeping them least-privilege over time), not the policy decision itself.

## 🧭 Why the author wrote it
Uber's earlier post in this series made workload identity a platform service, which establishes who is making a connection but not whether that connection should be allowed. Enforcing authorization across thousands of long-running workloads, many of whose dependencies were never fully documented, risks a production outage with every missing edge. If the thesis is right, authorization has to be engineered with the same rigor as a production deployment pipeline: telemetry first, staged rollout, and rollback.

## Introduction
Authentication answers which workload is connecting. Authorization adds a second layer of defense in a Zero Trust architecture by restricting which destination services an authenticated workload identity may reach, according to policy. The article's point is that evaluating a policy is the easy part. Determining what the policy should contain is hard, because thousands of workloads had communicated for years, not every dependency was known to its owners, and some only appeared during infrequent business or operational workflows. Missing one legitimate relationship could turn enforcement into an outage. The article covers how Uber discovered relationships from production behavior, introduced and evolved policies safely, kept the burden off application teams, and scaled central enforcement to more than 3 million authorization decisions per second.

#### Zero Trust authorization
> 🔎 Added context: Zero Trust means no implicit trust based on network location.

Here, a caller that has been authenticated still needs an explicit policy that allows it to reach a given destination. The article treats authorization as a separate control from authentication, so a valid identity is not automatically a permitted one.

### Architecture
The service mesh binds a workload identity to each outbound connection and sets up mutual TLS (mTLS) between caller and destination. On the destination host, Envoy receives the authenticated connection, extracts the verified caller identity, and enforces the destination workload's policy with its RBAC network filter.

> 🔎 Added context: Envoy is a proxy that handles network traffic on behalf of the workloads on a host. RBAC here means role-based access control, applied to network connections based on the caller's identity.

#### Policy authoring and distribution
Authorization policies are written in Charter, Uber's internal policy-management system, so service owners can say which workloads may call their services without learning Envoy configuration. Charter policies are distributed through Uber's config distribution system to Envoy Managers across the fleet.

#### Envoy Manager and the service-to-port map
Envoy Manager combines each policy with its knowledge of which workloads run on the host and which ports they listen on, then translates the result into Envoy RBAC configuration. For every inbound connection, Envoy identifies the destination workload, evaluates its policy against the verified caller identity, and forwards the connection only when it is authorized. Figure 1: on the destination host, inbound mTLS reaches Envoy, which routes to Workload C (ports 8000, 8001) or D (ports 9000, 9001). Envoy Manager configures Envoy from the authorization policies plus a service-to-port map.

> ❌ **Anti-pattern — requiring service owners to write Envoy configuration:** Teams would edit proxy rules directly. **Why people do it:** Not stated in the article. **Consequence:** Not stated in the article; the article's design avoids it by putting policy in Charter. **Fix:** Keep the policy language at the service-owner level and let a translator such as Envoy Manager produce the proxy configuration.

## Creating Authorization Policies at Scale
Thousands of Uber workloads had already been talking for years. Some dependencies were well understood, but many call paths had built up over more than a decade of evolution in the service-oriented architecture, and others only showed up under specific conditions such as scheduled jobs, ad hoc operational workflows, or quarterly processes. Asking every owner to list every legitimate caller was impractical, and missing one dependency could cause an outage once enforcement began. So the team bootstrapped candidate policies from existing production communication patterns instead of writing them by hand.

> ❌ **Anti-pattern — manual enumeration of callers:** Each service owner lists every legitimate caller from memory. **Why people do it:** Not stated in the article; it is the obvious first approach when no inventory exists. **Consequence:** Dependencies that appear only under rare conditions are missed, and one miss becomes an outage once enforced. **Fix:** Derive the caller list from observed production traffic, then have owners review it.

### Learning from Production Traffic
The team first turned on Envoy RBAC in shadow mode across all workloads and analyzed the connection logs. In shadow mode the policy is evaluated and denials are recorded, but traffic is not blocked. Per-connection logs at Uber's scale exceeded what the logging infrastructure could sustainably ingest for fleet-wide analysis, so the team moved mainly to aggregated metrics on M3, Uber's metrics platform. The aggregates still capture the authenticated caller relationships needed to generate policy, while cutting telemetry volume sharply.

The observation window was a business decision, not an arbitrary lookback. Trips and deliveries generate traffic continuously, but monthly payment processing, quarterly reporting, scheduled jobs, and ad hoc workflows run on very different cadences. The team chose a window of several months to capture both continuous and infrequent processes before generating candidate policies.

Fleet-wide analysis also exposed patterns that no single workload owner could see (Figure 2):
- Pattern A: a typical product service with fewer than 20 callers.
- Pattern B: a MySQL HealthCheck probing 2000+ MySQL instances (fan-out). Some infrastructure systems fan out across many services to collect operational information or act as shared proxies.
- Pattern C: 3000+ workloads calling one Config Service (fan-in). Some systems have high fan-in because they provide common configuration, validation, or infrastructure.

These relationships could be continuous, periodic, or entirely on-demand. The team worked with the owners of these systems, more than 15 platform teams spanning storage, build and other infrastructure, to model the common patterns explicitly. Relationships such as MySQL inter-node replication or health monitoring across many Apache Cassandra clusters were then encoded once, not rediscovered and maintained for every instance.

> ❌ **Anti-pattern — rediscovering common relationships per instance:** Each database or cluster gets its own hand-maintained rule for the same shared traffic. **Why people do it:** Not stated in the article. **Consequence:** Rules drift apart and must be maintained many times over. **Fix:** Model the shared pattern once with its owning platform team and reuse it across instances.

### Finding a Manageable Policy Baseline
Granularity was a key design choice. Authorization at the individual service API level was considered first, but across more than 100,000 APIs it would have created significant policy-management overhead. The default boundary became the service and environment, with finer-grained policies added only where the extra restriction justified the operational cost.

> ❌ **Anti-pattern — per-API policy granularity as the default:** Every API gets its own access rule. **Why people do it:** Not stated in the article; it looks like the most precise option. **Consequence:** More than 100,000 APIs means a large policy-management burden for little gain on most of them. **Fix:** Use the service and environment as the baseline boundary and tighten only where asset criticality or business risk justifies it.

Figure 3 shows the generation flow: observe production traffic in Envoy shadow mode, aggregate access relationships in M3, generate a baseline policy for the target workload (ALLOW callers 1..N), then run shadow validation before production deployment. Automated workflows applied the same decisions to every system, so telemetry became candidate baseline policies consistently across the fleet. As coverage grew and policies were refined, shadow-denial metrics converged toward zero.

The key lesson is that authorization cannot depend on thousands of teams rebuilding years of dependencies by hand. The platform has to turn production behavior into a manageable least-privilege baseline automatically.

## Rolling Out Access Policies Safely
A logically correct policy can still cause an outage when deployed into an evolving ecosystem. An infrequently used dependency or an unexpected traffic pattern could cause legitimate calls to be denied. At Uber's scale, turning a policy into a blocking decision became a reliability problem as much as a security problem.

### Establishing Readiness Before Enforcement
Before a workload moved from shadow mode to enforcement, the team introduced readiness checks. Policy generation was paused, and the team verified that shadow denials had converged to zero and that no denials had appeared over a defined lookback period. Early in the rollout, a human reviewed the generated policy and its telemetry before enforcement. Adoption was staged by business-criticality tier and by organization, so lower-risk systems could teach the team before more critical ones were changed.

> ❌ **Anti-pattern — enforcing before readiness is verified:** Switching a workload from shadow mode to blocking as soon as the policy is generated. **Why people do it:** Not stated in the article. **Consequence:** The article's own framing is that one missing legitimate relationship can turn enforcement into a production outage. **Fix:** Require zero shadow denials over a defined lookback period, plus human review, before enforcement.

### Treating Policy Changes Like Deployments
Enforcement followed the same principles as a high-risk production deployment. Uber runs across multiple zones in multiple regions, so changes rolled out incrementally: first a canary zone, then one zone at a time through the config distribution system (Figure 4: Policy v1 and v2 enter a Policy Simulator, a Policy Deployer rolls v2 to the canary zone, then Region 1 Zone 1, Zone 2, up to Region N Zone M; the v2-versus-v1 delta in the denial metric is monitored, and new denials trigger rollback).

Each rollout was monitored for new authorization denials. If a change introduced denials, the rollout stopped and rolled back automatically while the service owner was notified. Bake times between zones depended on business criticality, with longer validation for more critical systems.

For changes to enforced policies, especially caller removals, the team added a simulation phase. The proposed policy was evaluated against historical traffic, and potentially impacted callers were surfaced before rollout so they could be explicitly acknowledged. An emergency mechanism to disable authorization quickly was also kept. The simulation step is described in a separate Uber post on determinism and safety in IAM policy changes.

> 🔎 Added context: A bake time is a pause at each stage of a rollout, during which the change is watched before it is extended further. Denial monitoring means counting requests the new policy rejects and comparing that count with the previous version.

### Learning from Production Scars
Controls could not predict every behavior. One service had more than three months of clean observation, but a manually triggered advertising campaign introduced a call path that had never appeared in that window. The lesson is that history is strong evidence for a policy but cannot guarantee that all future business activity has been seen.

> ❌ **Anti-pattern — treating a clean observation window as complete proof:** Concluding that a policy is final because months of traffic showed no denials. **Why people do it:** Not stated in the article; the clean window is the evidence the team had. **Consequence:** A campaign or other rare workflow hits a path the policy never allowed. **Fix:** Use historical traffic as evidence, keep the monitoring and rollback path, and expect occasional misses.

The team also found a platform-level failure mode. Updating Envoy RBAC configuration could drain long-lived connections on the affected filter chain. A broad policy change could therefore cause connection churn across thousands of hosts within seconds, with latency spikes for stateful systems.

The fix had three parts:
- Retain multiple policy versions so existing connections can keep their previous configuration.
- Make policy translation deterministic. If identical input produced a different ordering of callers, Envoy could treat it as a new version even though authorization intent had not changed. Stable ordering removed these spurious updates and their connection drains.
- Treat removals differently from additions. Additive updates can wait for normal propagation, while caller removals bypass version batching so access is revoked promptly.

The broader lesson: access-policy rollout needs at least the same engineering rigor as software deployment.

## Keeping Authorization Policies Relevant
Creating and safely enforcing an initial policy is not the end. Workloads, dependencies, and business priorities keep changing, so least privilege has to be maintained over time rather than treated as a one-time migration.

As the generation and rollout systems matured, service teams increasingly relied on automation for their initial baseline policies. Human review mostly confirmed that expected callers were present, using much of the same traffic data the automation used. With shadow-mode validation, zero-denial thresholds, and staged rollout building confidence, the team moved to fully automated deployment of initial baseline policies. Human review continues for later incremental changes, such as new service integrations, where the scope is narrower and the intended access is clearer.

> ❌ **Anti-pattern — wildcard identities that grant a whole class of services:** Writing an identity such as `spiffe://…/services/*` so one rule covers many callers. **Why people do it:** Not stated in the article. **Consequence:** The baseline is weakened silently, because one rule admits services nobody reviewed. **Fix:** Reject wildcard-style grants in the policy system, as Charter does here.

Charter guardrails keep changes from weakening the baseline. They reject malformed SPIFFE identities and block overly broad permissions, such as wildcard-style grants to an entire class of services. Service owners can still manage their own policies, but each change stays inside a defined security model.

Developer-facing hints help teams notice authorization changes earlier. Linters detect code changes that add new service-to-service call paths and tell the developer that the authorization policy may need updating. This helps during code review and reduces the chance that a new integration ships without its access policy.

> ❌ **Anti-pattern — stale permissions that are never removed:** Callers that stopped existing or stopped calling remain allowed indefinitely. **Why people do it:** Not stated in the article. **Consequence:** Policies drift from actual dependencies and keep access that is no longer needed. **Fix:** Identify callers inactive for a defined period and recommend removing them. The article says this workflow is being extended.

Figure 5 shows policy review request volume from 25 October to 7 November. Daily peaks ran roughly 30 to 90 requests, and the highest, above 90, came around 4 November. The team tracks review volume and approval latency alongside security benefits to judge where stricter authorization is worth its operational cost. Every workload meets the same baseline, and extra granularity and review rigor are added where asset criticality and business risk justify them.

## Conclusion
The article's conclusion is that the policy decision was the easy part. The harder work was building the systems around it so that service-to-service authorization stayed safe, scalable and sustainable.

Three lessons stand out:
- **The hard part of authorization is managing its life cycle.** Discovering legitimate relationships, translating them into manageable policies, and tightening least privilege as systems change must happen without thousands of teams maintaining everything by hand.
- **Authorization needs reliable infrastructure once it evaluates every connection.** Generation, translation, distribution and enforcement can all disrupt live traffic, so changes need CI/CD rigor at least as strong as application deployments, with simulation, incremental rollout, monitoring, rollback and blast-radius controls.
- **Security at scale needs central automation with selective human involvement.** Automate the repetitive, high-confidence parts, give strong guardrails and developer feedback, and reserve human review for changes where intent or risk needs judgment.

Figure 6 is a dashboard showing a maximum of 3.55M authorization decisions per second and 255.9k callers in policies. The text gives the same scale as over 3.5 million decisions per second and over 255,000 callers, after four years of work. Next, the team is extending the foundation toward verifiable delegation (which agent is acting, on whose behalf, and with what authority), execution context, and dynamic authorization for agentic workflows.

## 🧠 Mental models

### Lifecycle over decision
**The model:** In service-to-service authorization, the evaluation of a rule is cheap. The expensive parts are finding the right rules, changing them safely, and keeping them current.
**How to apply it:** When estimating an authorization project, budget most of the effort for discovery, rollout and maintenance, not for writing the policy engine.

### Policy changes are production deployments
**The model:** An access policy that can block live traffic deserves the same staging, canary, monitoring and rollback as application code. The article notes that an access-policy rollout needs at least the same rigor as a software deployment.
**How to apply it:** Simulate the change against history, roll it out one zone at a time with bake times, and watch the denial metric for each stage. Keep an emergency disable.

### Evidence, not guarantees
**The model:** Historical traffic is strong evidence for a policy, but it cannot prove that future business activity has already been observed.
**How to apply it:** Keep the observation window tied to the real business cadence, and keep monitoring and rollback in place after enforcement.

### Automate the confident parts, keep humans on the judgment
**The model:** Central automation handles the repetitive and high-confidence work, while human review is reserved for changes where intent or risk requires judgment.
**How to apply it:** Automate baseline generation and deployment once shadow denials are zero, and keep human review for later incremental changes such as new integrations.

## 🔑 Key takeaways
- Discovering real dependencies from production traffic, through shadow mode and aggregated M3 metrics, was the basis for candidate policies, rather than manual enumeration by owners.
- Granularity was set at the service and environment level by default, because per-API policies across more than 100,000 APIs carried too much management overhead.
- Enforcement waited for readiness checks: shadow denials converged to zero and stayed there over a defined lookback period, with human review early on.
- Policy changes were rolled out like deployments, starting with a canary zone, with simulation, denial monitoring and automatic rollback.
- Envoy configuration changes could drain long-lived connections, so the team kept multiple policy versions, made translation deterministic, and let removals bypass batching.
- Least privilege is an ongoing process: Charter guardrails block wildcard identities, linters flag new call paths, and inactive callers are flagged for removal.

## 🏛️ For Kenji
*This is an interpretation, not the author's.* This applies directly to architecture work that introduces enforcement onto an existing estate, where the dependency map is incomplete. The article suggests treating authorization rollout as a lifecycle with its own telemetry, staging and rollback, and that is worth carrying into any Zero Trust roadmap. How would you set the boundary for a shared platform service that many consumers depend on, so that its policy stays reviewable without becoming a bottleneck for the teams that own it?

## 📚 Reading plan

### From the article
- [first blog in this series](https://www.uber.com/us/en/blog/scaling-workload-authentication/) — the authentication side: how workload identity became a platform solution.
- [Charter](https://www.uber.com/us/en/blog/attribute-based-access-control-at-uber/) — how service owners express policies and how Uber's attribute-based access control works.
- [config distribution system](https://www.uber.com/se/en/blog/how-we-unified-configuration-distribution-across-systems-at-uber/) — how policy changes reach Envoy Managers across the fleet.
- [M3](https://www.uber.com/us/en/blog/m3/) — the metrics platform that carried the aggregated caller relationships.
- [adding determinism and safety to Uber IAM policy changes](https://www.uber.com/us/en/blog/adding-determinism-and-safety-to-uber-iam-policy-changes/) — the simulation phase for changes to enforced policies.

### To go further
- Envoy RBAC and the service mesh model: the proxy-level mechanism behind the enforcement described here.
- Shadow mode and canary deployment as release techniques: the general pattern behind the rollout sequence.
- Least privilege and policy as code: the principles behind the baseline and the guardrails.

## 🔗 Concepts
- [Zero-trust architecture](/concepts/security/zero-trust-architecture.md)
- [Authentication vs authorization](/concepts/security/authentication-authorization.md)
- [Least privilege and defense in depth](/concepts/security/least-privilege.md)
- [Shadow testing](/concepts/software-engineering/shadow-testing.md)
- [Canary / blue-green deploy](/concepts/software-engineering/canary-deploy.md)
- [Blast radius](/concepts/software-engineering/blast-radius.md)
- [Continuous integration and continuous delivery (CI/CD)](/concepts/software-engineering/ci-cd.md)
- [Policy as code](/concepts/cloud-infra/policy-as-code.md)
- [Identity and access management (IAM)](/concepts/security/identity-access-management.md)
- [Observability (logs, metrics, traces)](/concepts/cloud-infra/observability.md)
- [Service mesh](/concepts/cloud-infra/service-mesh.md)
