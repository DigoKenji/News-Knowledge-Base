---
type: Article Summary
title: How Uber Validates Failover Resilience In Production
description: Uber validates failover capacity by automating live-traffic load tests per service in production, with a PID
  controller and layered safety checks.
resource: https://www.uber.com/us/en/blog/validating-production-failovers
tags:
- cloud-infra
- traffic-drain
- service-mesh
- fault-tolerance
- cascading-failure
- load-balancing-backpressure
- availability-reliability
- observability
- blast-radius
- canary-deploy
- software-testing
generated:
  by: claude-haiku (Project_News daily run)
  at: '2027-01-01T06:47:00-03:00'
sources:
- resource: https://www.uber.com/us/en/blog/validating-production-failovers
  title: How Uber Validates Failover Resilience In Production
  author: Johan Mena, Tony He, Jingyu Cai
- resource: https://www.infoq.com/news/2026/12/uber-failover-testing/
  title: InfoQ news item that pointed to the post
status: stable
source_url: https://www.uber.com/us/en/blog/validating-production-failovers
source: Uber Engineering
source_type: blog
published: '2026-12-03'
domain: cloud-infra
concepts:
- traffic-drain
- service-mesh
- fault-tolerance
- cascading-failure
- load-balancing-backpressure
- availability-reliability
- observability
- blast-radius
- canary-deploy
- software-testing
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/448baf74172d814199a8f682898c84d2
---

## 🎯 Core thesis
Failover resilience can be validated continuously for individual services by shifting live production traffic onto them under automated safety controls, instead of relying only on infrequent company-wide drills.

## 🧭 Why the author wrote it
Uber's failover testing depended on company-wide production drills that were hard to coordinate and rarely ran at peak traffic, and an October 2020 incident showed that a failover which is never validated can become an outage of its own. If the thesis holds, each critical service can be checked on a regular basis, so confidence in failover does not decay between drills.

## Overview
The overview states that validating failover depended entirely on company-wide drills, which were difficult to coordinate. Uber's answer is Muttloader, a system that automates load tests on individual services directly in production, so that key services can be checked safely and continuously. The stated payoff is more confidence that the company-wide drills will succeed.

### Failover resilience
Failover means moving traffic away from a failed or unhealthy location, such as a data center region, and onto the capacity that remains. Resilience in this sense is about whether that remaining capacity can absorb the displaced load at the moment it is needed, which is usually peak traffic. The article treats this as a capacity question as much as a correctness question: a failover can be logically correct and still fail because the receiving side has no headroom.

### Muttloader
Muttloader is the system the article describes. Its job is to apply a planned sequence of traffic drains to one service so that the service reaches a target load, while watching its health and stopping the test if it degrades. The rest of the article explains how it plans, executes, monitors and protects itself.

## The Problem With Not Testing Resilience
The article opens with an incident from October 2020. A database cluster that tracked Delivery orders failed in one data center region, and roughly half of orders were left unassigned for hours during the busiest time of the week. On-call teams ran a regional failover to divert traffic away from the broken cluster. The remaining region was already strained by high demand, and it overloaded, so the mitigation became an outage of its own.

The article's figure for this setup shows traffic entering at the edge and split 50% to the DCA region and 50% to the PHX region. Each region has regional infrastructure and several zones, and each zone runs the full set of services. DCA also has a canary zone.

Uber already had a failover testing process, but the incident showed two things: resilience at peak traffic is necessary for business continuity, and it has to be validated continuously, not once in a while.

The existing process was company-wide drills executed directly in production. The article says these gave high result fidelity, but they were run rarely for three reasons: they needed significant coordination across many teams, they did not always run at peak traffic because of risk, and one under-provisioned service could abort the whole drill. Services deploy continuously, so the confidence that a failover would be safe falls the longer it has been since the last drill. The question the article sets up is how to raise confidence in failover resilience without running a full drill every day.

### Regional failover
A regional failover moves all of the traffic for one region to another region, which is a large and sudden change in load for the receiving side. Its safety depends on the spare capacity in the surviving region and on whether that capacity holds up when the extra load arrives. The article uses the 2020 incident to show that a failover plan which looks sound on paper can still overload the target.

> 🔎 Added context: a drill is a planned, full-scale rehearsal of a failover, usually run in production so that the results are realistic.

> ❌ **Anti-pattern - testing resilience on a schedule:** running failover validation only during occasional drills, so confidence is highest right after a drill and falls as services change. **Why people do it:** full drills are expensive to coordinate and risky at peak. **Consequence:** the failover plan is trusted long after it stopped matching the running system. **Fix:** validate each critical service continuously with automated tests that do not need a full drill.

### Cascading failure
A cascading failure spreads because the reaction to one failure overloads something else. In the 2020 incident, the failover was the reaction, and it pushed the surviving region past what it could handle. The article's lesson is that the mitigation for a failure has to be tested against the load it creates, not only against the failure it was designed for.

## Simulated Load Isn't Enough
The obvious answer was to copy the failover scenario into a staging environment and load test it with synthetic traffic on a regular basis. The article argues that this fails at Uber's scale for five reasons:

- **Setup cost:** standing up staging with the right downstream dependencies and realistic payloads is expensive for a service team and very hard for a central team.
- **Maintenance:** with thousands of services changing continuously, keeping staging and production in sync is not feasible, and realistic synthetic traffic needs ongoing work that exceeds the bandwidth of any single team.
- **Difficult tools:** Uber had load testing tools that could generate synthetic failover traffic, but they needed broad infrastructure knowledge to set up for complex failover scenarios, so engineers adopted them only to a limited degree.
- **Low fidelity:** production traffic changes organically through the day, cache hit rates fluctuate, and users behave unexpectedly. The article adds that even a single parameter in a request can change a service's execution path and throw off the results.
- **Side-effect risk:** capturing and replaying real requests, as Uber's Ballast framework does, suits isolated workloads, but guaranteeing that replayed requests cause no side effects in production is hard to do centrally, especially for writes.

The conclusion is that to validate failover resilience for real, the test has to use live traffic. The article's summary of the dilemma is: there is just one problem, and it is production.

### Staging-based synthetic load testing
This approach builds a copy of the service's environment, including its downstream dependencies, and drives it with generated traffic that imitates production. Its appeal is that it is safe, because nothing real is at risk. Its weakness, as the article explains, is that the copy drifts from production and the traffic stops resembling what production receives, so the result says less each month. The cost of keeping both current grows with the number of services.

> ❌ **Anti-pattern - load testing only a staging copy:** treating a synthetic environment as proof that production can absorb failover load. **Why people do it:** it is safe and easy to explain. **Consequence:** results describe an environment that no longer matches production, so they give false confidence. **Fix:** where the risk can be bounded, test the real service with live traffic and rely on automated safety controls.

### Traffic capture and replay
Capture and replay records real requests and sends them again to a system under test. The article names Uber's Ballast framework as an example and says it is a good fit for validating the performance of isolated workloads. The difficulty is that a replayed request can trigger writes and other side effects, and guaranteeing that none of them reach production is hard when the system is shared across many teams.

### Production fidelity
Fidelity here means how closely a test reproduces what production actually does. The article's list of problems with simulation, such as organic traffic shifts, fluctuating cache hit rates and unpredictable user behavior, are all reasons that simulated traffic can look right and still produce misleading results. Live traffic is the only input that contains these properties without having to model them.

## Muttloader: Increasing Load By Rerouting Live Traffic
Traffic drains are mitigation operations. They use Uber's Muttley service mesh load balancer to move production requests away from unhealthy instances. Draining has a side effect: the remaining healthy instances take more load. Uber first used that side effect by hand, running ad hoc load tests on critical services to reduce the risk of the more complex and expensive failover drills.

Those manual tests were hard to run well. Several engineers had to time and execute a sequence of drains while watching dashboards closely. If the service degraded, the test failed and someone aborted it by hand. If the service reached the target load and held it for the required time, the test succeeded.

Muttloader automates exactly this. It runs a sequence of Muttley drains for load testing, and it builds the planning, execution, monitoring and safety that an engineer used to provide by hand into the platform. It takes two main inputs: a service and a load target, which is typically a CPU utilization percentage. During the test it moves live requests onto fewer instances, and it tries to reach the target while keeping those instances healthy. It has two main components, a traffic shifter and a health monitor.

The article's figure for these components shows the traffic shifter, which uses a PID controller to compute adjustments and a traffic gateway that reroutes traffic through the service mesh. It drains some instances so the remaining ones take more load. The health monitor collects real-time metrics on resources, errors, latency, alerts, platform anomalies and SLAs, and it aborts the test if a threshold is breached.

### Traffic drain
A traffic drain removes some instances of a service from rotation, so their share of requests goes to the others. Normally it is a mitigation for unhealthy instances. Muttloader reuses the same mechanism on healthy instances on purpose, which turns an incident tool into a test tool. Because the mechanism already exists and is already trusted in production, the test does not need a new way to change traffic.

### Service mesh load balancing
A service mesh carries traffic between services through a layer of proxies, and in Uber's case the Muttley load balancer performs the rerouting. Because rerouting happens in that layer, Muttloader can shift load without changing application code. The article relies on this to make the test a property of the platform, not of each service.

### CPU utilization as the load target
CPU utilization is the usual target because it is a direct measure of how hard the instances are working. The article's example sets a 60% CPU target. Pushing a service to that number tests whether its remaining instances can carry the displaced load at a realistic level of work.

## Moving Traffic On Autopilot
At the core of Muttloader is a traffic shifter driven by a PID controller. The controller runs a control loop in which each iteration computes the difference between the current and target load, then outputs a precise traffic adjustment percentage to close that gap. After it reaches the CPU target, it keeps making small adjustments to hold the target for a configurable duration, even as incoming traffic changes organically. The article notes that this matters because Uber's traffic is highly cyclical.

> 🔎 Added context: a PID controller adjusts its output from three terms - a proportional term for the current error, an integral term for error accumulated over time, and a derivative term for how fast the error is changing.

Tuning a PID controller is normally a manual task for each service. The article says that doing this for thousands of services, with very different capacities and traffic profiles, is operationally impossible. Uber's approach is to find a default configuration that is safe for most services without tuning, and to expose a few knobs for services that need something different.

### PID controller
In this design the controller takes the gap between the measured CPU and the target CPU and turns it into a traffic adjustment. Each step corrects part of the gap, and the loop repeats until the target is met and held. The design question is how aggressive the corrections should be. Too aggressive and the controller overshoots and overloads the service. Too passive and the test takes too long to be useful.

### Default configuration
Through empirical simulation, the article found that the controller behaves well when the proportional (P) and derivative (D) parameters are set to low fixed values, which prevents overshoot on the CPU target. The integral (I) parameter is set dynamically from properties of the service: its capacity and its ratio of requests per second to CPU utilization. Both are derived from real-time metrics before the test starts. The result is that the controller reaches its target at a reasonable pace, and the service owner does not need to know anything about the service under test.

The article's example shows one test that ran from 13:18 to 13:58. Values read from the chart, approximate: the CPU target was 60%, and p99 CPU utilization rose from about 29% to 55-60% in steps and was then held. Requests per second in the zone under test rose from about 8.5K to about 22K while other zones dropped. Both returned to baseline right after the test.

### Tuning knobs: step duration and step limit
For services that need something different, the article exposes two knobs here. The step duration sets how often the PID controller performs an iteration, which indirectly changes how aggressive it is. The step limit caps the number of steps the system can execute before it gives up, so a test cannot run indefinitely while it fails to reach its target.

### Soak duration
The soak duration sets how long the final load target must be sustained before a test counts as successful. The article's reason for it is that some problems, such as file descriptor leaks, only appear at certain loads after some time has passed. A short test at the right load can miss them.

The article then makes the key transition: the traffic shifter is an important component, but it only works while the service stays healthy. That is the job of the health monitor.

## Safety Is The Product
Stakes are high when tests run in production. The article says the core component that keeps Muttloader tests safe is the health monitor, which is split into several subcomponents. These are covered in the sections that follow.

### Health monitor
The health monitor watches the service while the test runs and decides whether the test must stop. It is made of three kinds of checks: a pre-test eligibility decision, continuous monitoring of many signals during the test, and safeguards on the platform itself. The article's design idea is that each kind of check catches a different kind of risk, so no single check has to be perfect.

## Service Eligibility
Filtering out services that are unlikely to complete a load test safely is described as paramount. The Eligibility Validator is the safety component that decides whether a live-traffic test on a candidate service will be safe. It runs just before the test starts. The article lists four invariants it checks:

- **Capacity:** capacity must be spread appropriately across zones and regions, so there is somewhere to send the displaced load.
- **Traffic:** traffic must be high and consistent enough, with low volatility, to reach the desired load target.
- **Topology:** the topology must allow quick and safe traffic redirection, so issues can be mitigated fast if they appear.
- **Scalability:** CPU utilization must scale somewhat predictably with requests per second, so the PID controller works correctly.

The article's figure for this stage shows the validator checking traffic volume, traffic volatility, compliance, capacity distribution, networking topology and scalability profile. Eligible services run the test, and the others stop there.

The article accepts the cost: not all services pass, so they cannot be load tested with live traffic. The author's reasoning is that the alternative is testing services that Uber cannot keep safe.

### Eligibility validator
The validator is a gate placed in front of the test rather than a monitor running during it. Its value is that it stops the system from ever starting a test that has little chance of being safe. Because the check runs just before each test, it reflects the service's current state rather than an old assessment.

### Predictable CPU-to-request scaling
A PID controller that adjusts traffic based on CPU needs a relationship between CPU and requests per second that is roughly predictable. If CPU rises in an erratic way as requests rise, the controller's corrections will not map to the result it expects. The article treats this as one of the invariants that a service must satisfy.

> ❌ **Anti-pattern - testing every service regardless of fit:** running load tests on any service that has a target and a schedule. **Why people do it:** it maximizes coverage and looks thorough. **Consequence:** some tests run on services that cannot be kept safe, which puts production at risk for a number that is not worth it. **Fix:** gate each test with an eligibility check and accept that some services will be excluded. This is the article's stated choice.

## Anomaly Detection and Signal Monitoring
After a service is judged eligible, the article says its safety must be guaranteed with a high degree of confidence. During a test, Muttloader continuously watches hundreds of signals to decide whether to stop. The set of monitored metrics came from running and analyzing tens of thousands of load tests and trying several algorithms.

Every service has high-priority alerts in Uber's in-house alerting system, defined by the engineers who own the service. Muttloader subscribes to them during a test, but with higher sensitivity, using tighter abort thresholds. The goal is to detect degradation before the alerts fire, so that on-call engineers are not disturbed and business SLAs hold.

Muttloader polls service metrics regularly and applies its own rulesets to decide whether to stop. The article says one of the best overload metrics is request queue processing latency, which rises before response latency spikes, so it is watched closely as a stop signal. Container CPU and memory are checked against static thresholds, and response latency is checked against baselines computed before each test. Any unexpected process exit aborts the test immediately, even if the exit is unrelated to the test.

Some conditions that stop tests are temporary and unrelated to the service under test, but they still affect production safety. The article lists network packet loss, higher inter-zone and intra-zone latency, degradation in key Muttloader dependencies such as the control plane for traffic drains, and company-wide operation lockdowns.

### Alert-based stop conditions
The article describes alerts in two ways. Owners' alerts are a signal of real trouble, but they fire late. Muttloader therefore uses the alerts as a subscription and tightens their thresholds so that it reacts earlier. The design accepts that tighter thresholds will abort more tests.

> ❌ **Anti-pattern - waiting for alerts to fire:** treating the service's normal alerting as the stop signal for a load test. **Why people do it:** alerts already exist and are owned by the service team. **Consequence:** degradation is noticed after it has already reached on-call engineers and may have broken an SLA. **Fix:** monitor the same signals with more sensitive thresholds so the test stops before the alert fires. This is implied by the article's design rather than stated as a warning.

### Request queue latency as a leading signal
Request queue processing latency is the article's favorite overload signal because it rises before response latency spikes. A signal that moves first is useful for a stop rule, because the test can halt before the user-visible damage starts. The article's choice comes from analysis of many tests rather than from intuition.

### Unrelated conditions that stop tests
Some stop conditions come from outside the service, such as packet loss in the network or higher latency between zones. The article's point is that these conditions can make a test unsafe even when the service itself looks healthy, so the test has to stop for them too. Dependencies of Muttloader, such as the traffic drain control plane, are in the same category.

## Platform Safeguards
Eligibility and detection reduce the risk to services during a test. The article also points out that Muttloader itself manipulates production, and that over years of running it, the team learned that a bug in the platform can be as damaging as an overloaded service. The safeguards that follow exist to address the specific issues found along the way.

Uber gates every code deployment to Muttloader with automated end-to-end load tests. These run on synthetic, low-priority production services that the Muttloader team maintains only to validate Muttloader. The tests check production invariants that unit and integration tests find hard to verify. The invariants are that the PID controller loop converges on target loads, that tests halt when services show signs of overload, and that no extra load remains on services when tests finish. If an invariant fails, the code is rolled back and a human reviews it.

### Canary-style gating of Muttloader releases
Each Muttloader change is exercised against dedicated test services before it reaches the fleet, so a broken release is caught in a place where the cost of a failure is low. The article ties this to the invariants that unit and integration tests cannot fully check. The gate is automated, and rollback is the default response to failure.

### Environment partitioning and tiered deployment
Muttloader first ran in one production environment that tested every service. A bug in a release caused an incident on a service with a weekly test scheduled just after the bug was deployed. In response, Uber partitioned the environment by the criticality of the service under test. New code must first bake in an environment that runs only on low-priority services. After a few days, it is promoted to an environment that can run on any service, so high-priority services are protected from code that has not yet been proven.

### Lingering load test detection
The article describes a failure it foresaw early: the system could fail to remove load after a test finished, leaving production services in a permanent load test state. Because many edge cases could cause this, Uber built a separate detection system. Every traffic movement must set an expected expiration time. A second system checks continuously for expired operations and pages the team when it finds one.

## Challenges with Muttloader
Muttloader keeps evolving as the team addresses several engineering challenges. The article presents five of them.

## Containing Blast Radius
The larger the test's scope, the more realistic it is, and the larger the impact if something goes wrong in production. Over the years, Uber has reduced the scope of its tests to the smallest size that still gives reasonable confidence in the results.

### Blast radius
Blast radius here means the amount of production affected when a test goes wrong. The article's approach is to balance realism against this risk by keeping each test as small as it can be while still producing a useful answer.

## Stateful Systems
Muttloader raises load by rerouting requests, which assumes that any instance of a service can serve any request. Stateful systems such as storage layers break this assumption, because requests must land on the instances that hold the data. Their traffic cannot simply be moved onto fewer nodes. Today Uber covers these systems indirectly, by load testing the stateless services in front of them. Directly validating stateful systems is still an open challenge.

### Stateful services
A stateful service keeps data on particular instances, so it cannot be treated as interchangeable capacity. This limits the traffic-drain approach. The article's workaround is indirect: test the stateless layer that depends on the stateful one, and accept that the stateful layer itself is not yet covered.

## Noisy Alerts
When an alert fires during a test, it is not always clear whether it shows a real degradation, a condition that was already present, or noise. Muttloader prioritizes safety, so it aborts tests when alerts fire. That means the success rate of load tests depends on the alert quality of each service. Service owners can relax safety monitoring by excluding alerts they know are noisy.

### Alert quality as a dependency
Because aborts follow alerts, a noisy alert reduces the number of tests that can complete. The article makes this a trade-off that service owners control: they can exclude noisy alerts, which raises test success, but that also reduces the monitoring coverage during the test.

## Hardware Diversity
At Uber's scale, the hardware in two zones, or even inside a single zone, cannot be assumed to be homogeneous. When the worst case matters, Muttloader runs a real-time regression analysis on the candidate service to identify the slowest zone, and it runs the test there.

### Heterogeneous hardware
Mixed hardware means the same CPU percentage can mean different amounts of work in different places. Testing in the slowest zone is the conservative choice: if the service holds there, it is likely to hold elsewhere. The article uses live regression analysis to make that choice per service rather than assume a fixed zone.

## Test Scheduling
Production traffic changes throughout the day, and sometimes a service does not receive enough live traffic for Muttloader to push it to the target. Tests can also affect upstream and downstream services, so Muttloader has to make sure that concurrent tests do not make failures along a dependency chain worse.

### Test scheduling and dependency chains
A test adds load to the service under test and can change the load on its neighbors. Two tests that are safe alone can be unsafe together if they share a dependency. The article lists this as a challenge: Muttloader has to ensure that concurrent tests do not make failures along a dependency chain worse.

## Impact and Results
Muttloader has run tens of thousands of load tests in production over the past five years, without human supervision. It now runs 2,000 load tests per month on close to 500 unique services. The article highlights three results.

First, failover safety improved. Automated tests validate capacity safety for critical services with no manual setup and no active human monitoring. Teams whose services are tested have continuous confidence that those services can handle failover load, which makes failover drills less risky around key dates. In late 2025, Muttloader tests found and fixed 39 critical services that would not have been able to handle predicted failover load during busy holiday periods. In a large outage in 2026, no service running Muttloader tests reported capacity overload issues.

Second, service efficiency improved. Knowing a service's operational limits lets autoscalers provision capacity with less buffer. Muttloader results feed directly into Uber's centralized stateless autoscaler. Across a large fleet, smaller buffers add up to tens of millions of dollars in compute savings. Since 2025, various initiatives have returned more than 125,000 CPU cores.

Third, traffic shifting proved reusable beyond load testing. The same mechanism powers library safety tests, which canary new library releases before they land on main and caught 75 regressions in late 2025. It also powers performance A/B tests that benchmark new load balancing algorithms, and race condition tests that surface bugs visible only under real production conditions.

### Autoscaler buffers
An autoscaler adds capacity when load rises. Its safety margin, or buffer, is a guess unless the service's real limit is known. Measured limits from Muttloader let the autoscaler keep a smaller buffer, which is where the article's savings come from.

### Reusable traffic shifting
The traffic shifter is a general mechanism for moving a controlled share of live traffic. The article shows it being reused for canarying library releases, comparing load balancing algorithms and exposing race conditions. Each use depends on the same safety machinery, so the investment in health monitoring pays off more than once.

## Conclusion
Company-wide failover drills validate whether a fleet of thousands of services can handle failover load, but they need heavy coordination, which keeps them from running often. Muttloader complements them by letting the team validate individual services frequently and safely. Unlike traditional load testing tools that run in non-production environments, Muttloader runs directly in production. It concentrates load on a subset of a service's instances and aborts automatically on signs of degradation. The article's conclusion is that frequent production load tests have made company-wide drills less risky and improved the efficiency of the whole fleet.

### Failover drill as the validation of last resort
The article presents the drill as the full-fidelity check and Muttloader as the frequent check that keeps the drill from being the only evidence. Together they cover the gap that exists when drills are rare. Neither replaces the other in this design.

## 🧠 Mental models
### Confidence decays with time since the last test
**The model:** in a system that keeps deploying, the confidence that a failover will work falls as the time since the last test grows. The article states this directly for drills.
**How to apply it:** set a maximum age for each critical service's last failover validation, and treat an expired result as no result.

### Smallest blast radius that still gives confidence
**The model:** the scope of a production test should be the smallest one that still yields a useful answer, because the impact of a mistake grows with scope.
**How to apply it:** start from a single zone or a subset of instances, and widen only when the results justify it.

### Stop before the alert
**The model:** a safety check that waits for the service's own alert arrives too late to prevent the damage the alert describes. Leading signals, such as queue latency, give time to act.
**How to apply it:** for each test, identify a metric that moves before user-visible latency, and set its threshold tighter than the production alert.

### Excluding a service is a valid safety choice
**The model:** the article accepts that some services cannot be tested safely with live traffic, and it treats their exclusion as the correct result rather than a gap to hide.
**How to apply it:** put an explicit eligibility gate in front of any risky production test, and record which services it excludes and why.

## 🔑 Key takeaways
- Failover drills are high fidelity but rare, so confidence in failover decays between them, and Uber's answer is a continuous, per-service test.
- Simulated environments fail at scale because they drift from production, cost too much to maintain and miss properties such as cache behavior and request-level parameters.
- Muttloader reuses traffic drains, a mitigation mechanism Uber already trusts, to move live requests onto fewer instances until a CPU target is reached.
- A PID controller with low fixed proportional and derivative values and a dynamically set integral term reaches targets without per-service tuning.
- Eligibility checks, tighter-than-alert thresholds, a queue latency stop signal and gated, partitioned deployments are what make production testing acceptable.
- Autoscalers can run with smaller buffers when real operating limits are measured, which the article ties to tens of millions of dollars in savings.
- The same traffic shifting mechanism has been reused for library canaries, load balancing comparisons and race condition tests, which extends its value.

## 🏛️ For Kenji
_This is an interpretation, not the author's._ The article's central move is to treat resilience as a property that has to be re-measured, with explicit safety gates, and not as a property that a periodic exercise can certify. In an architect's work this could apply to any failover, capacity or disaster recovery plan that is validated once a year. The question it raises is which of your critical services would fail a failover tomorrow, and what would tell you before an incident does.

## 📚 Reading plan
### From the article
- [Ballast](https://www.uber.com/us/en/blog/introducing-ballast-an-adaptive-load-test-framework/) - the replay-based load test framework the article contrasts with live-traffic testing.
- [PID (proportional-integral-derivative) controller](https://en.wikipedia.org/wiki/PID_controller) - the control loop design behind Muttloader's traffic shifter.
### To go further
- Failover drills and their coordination costs - to see what the drills in the article are trying to achieve.
- Capacity planning and autoscaler buffers - to judge how much headroom a measured service limit can safely remove.
- Canary releases and tiered deployment - to apply the article's gating ideas to your own release pipeline.

## 🔗 Concepts
- [Traffic drain](/concepts/backend-systems/traffic-drain.md)
- [Service mesh](/concepts/cloud-infra/service-mesh.md)
- [Fault tolerance and redundancy](/concepts/backend-systems/fault-tolerance.md)
- [Cascading failure](/concepts/backend-systems/cascading-failure.md)
- [Load balancing and backpressure](/concepts/backend-systems/load-balancing-backpressure.md)
- [Availability and reliability](/concepts/backend-systems/availability-reliability.md)
- [Observability (logs, metrics, traces)](/concepts/cloud-infra/observability.md)
- [Blast radius](/concepts/software-engineering/blast-radius.md)
- [Canary / blue-green deploy](/concepts/software-engineering/canary-deploy.md)
- [Software testing](/concepts/software-engineering/software-testing.md)
