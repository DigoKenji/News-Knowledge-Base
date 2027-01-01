---
type: Article Summary
title: 'Re-architecting GitHub’s DNS: Building a simpler, more resilient stack'
description: GitHub consolidated its DNS onto one PowerDNS stack that answers from locally replicated state instead of zone
  transfers.
resource: https://blog.github.com/engineering/architecture-optimization/re-architecting-githubs-dns-building-a-simpler-more-resilient-stack
tags:
- cloud-infra
- replication-partitioning
- consistency-models
- shadow-testing
- object-storage
- caching
- anycast-routing
- fault-tolerance
- observability
generated:
  by: claude-haiku (Project_News daily run)
  at: '2027-01-01T06:47:00-03:00'
sources:
- resource: https://blog.github.com/engineering/architecture-optimization/re-architecting-githubs-dns-building-a-simpler-more-resilient-stack
  title: 'Re-architecting GitHub’s DNS: Building a simpler, more resilient stack'
  author: Fabian Aguilar Gomez
status: stable
source_url: https://blog.github.com/engineering/architecture-optimization/re-architecting-githubs-dns-building-a-simpler-more-resilient-stack
source: GitHub blog
source_type: blog
published: '2026-12-28'
domain: cloud-infra
concepts:
- replication-partitioning
- consistency-models
- shadow-testing
- object-storage
- caching
- anycast-routing
- fault-tolerance
- observability
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/448baf74172d8170abddf23a6555669b
---

## 🎯 Core thesis
GitHub replaced its layered internal DNS stack with one consolidated PowerDNS platform in which every host answers queries from locally replicated state, instead of passing zone data from primary servers to secondaries.

## 🧭 Why the author wrote it
The article starts from an operational problem: when an internal DNS lookup failed at GitHub, the same symptoms could come from the resolver, the authoritative server or the record synchronization system, so diagnosis and recovery were slow. The Edge Foundation team argues that fewer components, fewer handoffs and a design where each host serves from local records make failures easier to diagnose and changes easier to manage. If that is right, an incident touches fewer systems and recovery depends on understanding fewer behaviours.

## Initial problem
The Edge Foundation team operates several critical parts of GitHub's front door: DNS, CDN, edge networking and GitHub Pages. The legacy DNS design was fragile because a single lookup could depend on three different DNS systems, each with a distinct responsibility.

### Recursive resolver and cache
Unbound was the recursive resolver and caching layer. It received DNS queries, reused cached answers when it could, and forwarded the requests that needed authoritative resolution. Clients talk to this layer first, so every lookup passes through it, and its cache decides how often the rest of the chain is touched at all.

### Intermediary authoritative nameserver
NSD answered for the zones it was configured to serve. It sat between the resolvers and the hidden primary, so the serving layer was a separate hop with its own configuration and behaviour.

### Hidden primary
PowerDNS was the hidden primary and the source of authoritative DNS data. It held the canonical zone information, and the serving layer obtained its updates from it. In DNS terms a primary is the master copy of a zone, and "hidden" means it is a source for replication rather than a server that answers clients directly.

### External authoritative providers
Public DNS added another layer. GitHub used Amazon Route 53 and NS1 as external authoritative providers for internet-facing zones, which gave redundancy outside its own infrastructure. Each provider had its own API, configuration model, propagation behaviour and monitoring surface, so keeping records synchronized between them made public DNS changes harder to validate and troubleshoot.

### Handoffs between systems
The central point of this section is that the problem was the handoffs, not any one system. A failed resolution could originate in the cache, the intermediary serving layer, the authoritative source or the synchronization path connecting them, so recovery depended on understanding all three systems.

**Figure.** Legacy internal DNS. Client queries Unbound (recursive resolver and cache; cache hits answered directly). Internal-zone cache misses go to NSD (internal authoritative zones), public-name cache misses go to the wider internet DNS. PowerDNS, the hidden primary with canonical zone data, feeds NSD by zone replication (AXFR/IXFR), separate from client lookups.

In the legacy design, the replication path from PowerDNS to NSD was separate from the path client lookups take. That separation is exactly the synchronization path the article identifies as part of the failure surface.

## Excelsior
Code-named after the Excelsior-class starship, the new internal DNS architecture standardizes the entire stack on PowerDNS. One product family covered every DNS role the team needed. The PowerDNS Recursor replaced Unbound for recursive resolution and caching, and the PowerDNS Authoritative Server replaced NSD and the previous authoritative PowerDNS layer. The consolidation turned three separately operated systems into a single platform and reduced the required footprint to one machine per deployment.

### PowerDNS Recursor
The Recursor handles recursive resolution and caching, the job Unbound did before. It comes from the same product family as the authoritative server, which is the point of the consolidation.
> 🔎 Added context: A recursor answers client queries from its cache or by asking other servers on the client's behalf. In this design it also forwards queries for local zones to the authoritative server on the same host.

### PowerDNS Authoritative Server
The Authoritative Server serves the zones held on the host. It replaces both NSD and the earlier authoritative PowerDNS layer, so one component now fills two roles the legacy design kept apart. Its state lives in a local LMDB database, which the rest of this design depends on.

### dnsdist
The consolidation also gave the team access to dnsdist, PowerDNS's DNS-aware traffic-management layer. It is the first hop a client query reaches on an Excelsior host.
> 🔎 Added context: dnsdist sits in front of DNS servers and directs incoming queries to them. The article does not detail its rules, so treat its exact role in GitHub's setup as the article describes it: traffic management at the front of each host.

**Figure.** One Excelsior host. Client -> dnsdist -> PowerDNS Recursor (recursive resolution and cache) -> PowerDNS Authoritative (serves local zones) for internal zones, or wider internet DNS for public-name cache misses. The Zone Updater polls the Authoritative REST API and updates the recursor's forward-zones. State: Authoritative reads a local LMDB; Lightning Stream reads and merges that state and publishes and retrieves snapshots in Azure Blob Storage, through which other hosts sync. DNS is served from local state; Blob Storage is not in the query path.

The key property of the host is stated directly in the figure: DNS is served from local state, and Blob Storage is not in the query path.

## Validating Excelsior with dnstap
[dnstap](https://dnstap.info/) was central to how the team validated Excelsior. Before moving production traffic, they used its shadowing capability to duplicate real DNS queries and send a copy to the new PowerDNS stack, while the existing stack kept providing the client-facing response. Because the shadow response was never returned to the requester, Excelsior could be exercised with representative production traffic without putting availability at risk.

### Shadowing as validation
Shadowing let the team compare the old and new paths, identify response differences, and observe latency and resource usage under realistic load. It produced evidence that the consolidated stack behaved correctly and could handle production demand before it was made authoritative for live queries. The article's result is a simpler architecture with fewer handoffs, more consistent observability, and a data-driven path to cutover.

**Figure.** Shadowing. In the dns-cache host, Unbound answers the client through the legacy DNS and emits dnstap (protobuf) messages to a dnstap-monitor service, which replays the queries to Excelsior through a load balancer and reads the responses.

**Figure.** dnstap monitoring dashboard, about one hour of replay traffic (values read from the chart, approximate): replay count around 1M per interval; the responses-match donut is almost entirely one colour, and no percentage is readable; Unbound max response time mostly 200-400 ms across hosts, Recursor max around 200-250 ms; Recursor p99 mostly 20-50 ms. A 'who is faster?' donut shows one side winning in the large majority of cases, but its legend is not visible.

The dashboard supports the article's claim only in direction: the Recursor's maximum response time sits below the legacy Unbound's (approximate values read from the chart), and the match rate cannot be read from the figure. The article gives no exact percentages, so the exact comparison is not available here.

## Moving beyond zone transfers
Traditional DNS replication relies on full or incremental zone transfers, AXFR and IXFR, to copy zone data from a primary authoritative server to its secondaries. The team chose not to make zone transfers the foundation of Excelsior, because they would preserve the same primary-and-secondary hierarchy they were trying to remove. Transfers require permissions, notifications, serial-number coordination and explicit knowledge of which servers own or consume each zone. They also tie state distribution to the availability and connectivity of designated authoritative hosts. The article adds that the lack of observability left the team flying blind, with no insight into which zones were up to date.

### Zone transfers (AXFR and IXFR)
Zone transfers are the standard DNS way to copy a zone from a primary to its secondaries. AXFR copies the whole zone and IXFR copies only the changes. The article's objection is not that transfers do not work, but that they encode a hierarchy and a coordination model that the new design wanted to remove.
> 🔎 Added context: A zone is the portion of the DNS namespace that one authoritative server answers for, such as one domain and its records.

### Every host runs the same stack
Every Excelsior host runs the same authoritative stack and receives the same replicated state. A host does not need to locate a primary or request a transfer before it can serve a zone. Each machine is independently useful, and the special-purpose transfer path is removed from normal state synchronization.

> ❌ **Anti-pattern - Zone transfers as the state backbone:** primary-and-secondary replication as the main way to move authoritative data between hosts, which is what the article describes as the traditional model. **Why people do it:** it is the standard DNS replication mechanism, as the article describes. **Consequence:** distribution depends on the availability and connectivity of the designated authoritative hosts, and operators cannot see which zones are current. **Fix:** give every host the same stack and the same replicated state, so a host can serve a zone without locating a primary or requesting a transfer.

## Replicating PowerDNS state with Lightning Stream
To distribute state across Excelsior hosts, the team chose [Lightning Stream](https://github.com/PowerDNS/lightningstream), an open source PowerDNS tool that synchronizes PowerDNS Authoritative LMDB databases through shared object storage. Its multi-writer model lets any instance publish changes while all instances converge on an eventually consistent global view of DNS data.

### Lightning Stream
Lightning Stream is the replication engine. Each instance can publish changes, and the instances converge on the same data over time rather than instantly. Its storage is pluggable, which matters because the original implementation targeted S3-compatible storage only.
> 🔎 Added context: Eventually consistent means replicas may briefly disagree but converge once writes settle. Multi-writer means any node can accept changes, not just one designated primary.

### Simpleblob and the Azure backend
Excelsior needed Azure Blob Storage, so the team [contributed](https://github.com/PowerDNS/simpleblob/pull/114) an Azure backend to [Simpleblob](https://github.com/PowerDNS/simpleblob), the PowerDNS Go library that provides a common interface for object-storage operations. They then integrated that backend into Lightning Stream. The synchronization engine stays free of provider-specific storage logic, because the storage details sit behind the common interface.

> ❌ **Anti-pattern - Permanent internal fork:** carrying a private modification of an upstream tool to add a missing backend. **Why people do it:** the article does not give a reason; a private patch is often the quickest way to get a missing backend. **Consequence:** the team would maintain the divergence indefinitely. **Fix:** contribute the change upstream, as the team did, which also made the Azure option available to other Lightning Stream users.

### Snapshots and convergence
With the Azure backend in place, Lightning Stream reads changes from each host's local LMDB database and stores snapshots in a shared Blob Storage container. Other Excelsior hosts retrieve and merge those snapshots into their own databases. DNSSEC keys and other authoritative state move with the database, so every host reaches the same view without direct server-to-server zone transfers.

**Figure.** Average record propagation speed dashboard: individual records take roughly 0.5 to 1.7 minutes; the average state propagation is 1.07 minutes (range shown 32.5 s to 1.6 min).

Blob Storage is a durable coordination point, not part of the DNS query path. Each host answers queries from its local database and can keep serving during a temporary storage interruption. The trade-off the design accepts is visible in these numbers: propagation takes minutes, not milliseconds.

## Keeping the recursor in sync
Replicating the authoritative database solves only part of the problem. The recursor must also know which zones are available locally and should be sent to the authoritative service. The team built the Zone Updater to manage that relationship explicitly.

### Zone Updater
The Zone Updater polls the PowerDNS Authoritative REST API, compares the authoritative zones available locally with the recursor's current configuration, and detects additions or removals. When the zone set changes, it rewrites the recursor's [forward-zones](https://doc.powerdns.com/recursor/settings.html#forward-zones) configuration so queries for those zones go to the local authoritative server. The recursor then reloads the targeted configuration without using AXFR or IXFR to discover and copy the zone.
> 🔎 Added context: A forward zone tells a recursor which server to ask for names inside a given domain, instead of resolving them through the wider DNS hierarchy.

### Separating data movement from query routing
Lightning Stream distributes the zone data, and the Zone Updater makes that data reachable through the query path. The article argues that this separation is more observable and controllable than using zone transfers for both state movement and server coordination. Each responsibility can be inspected and changed on its own.

**Figure.** client flow. Client request (/etc/resolv.conf) -> physical host? Anycast; Azure host? Azure Load Balancer -> dnsdist -> PowerDNS Recursor -> cached? return the cached result; not cached and zone in forward-zones (internal)? PowerDNS Authoritative; otherwise (external) recurse to the internet; the result goes back through the recursor to the client.

The client flow shows the full path. On physical hosts the request reaches a node through anycast routing, and on Azure hosts it passes through an Azure Load Balancer. From there it goes through dnsdist and the Recursor, which either returns a cached result, answers from the local authoritative server for zones listed in forward-zones, or recurses to the internet.

## Take this with you
The article's closing argument is that consolidating recursive, authoritative and traffic-management roles within the PowerDNS ecosystem reduces the number of systems and handoffs in each query. Moving away from zone transfers removed the operational coupling between primary and secondary servers. Lightning Stream with Azure Blob Storage gave the team a durable, Azure-native way to replicate DNS data, and the Zone Updater keeps recursor routing aligned with the zones available on each host.

The article says these changes make the stack easier to deploy, validate, observe and recover. Each host serves from local state, updates move through defined paths, and fewer specialized components need coordinating during routine changes or incidents.

**Explore the building blocks.** [Learn more about PowerDNS](https://github.com/PowerDNS/pdns) and [see how Lightning Stream works](https://github.com/PowerDNS/lightningstream).

## 🧠 Mental models
### Shadow the answer, never return it
**The model:** a new system can take live production traffic as a copy while the old system still produces the client-facing answer. Its output is compared and measured, but it cannot affect the outcome.
**How to apply it:** before cutover, duplicate real queries to the candidate, discard its responses for clients, and compare behaviour, latency and resource use under realistic load.

### Separate state movement from query routing
**The model:** one component moves data between hosts, and another component changes what the query path uses. Each can then be observed and changed without the other.
**How to apply it:** ask, for any sync design, which component moves the data and which one makes it reachable, and whether each can be checked on its own.

### Keep the coordination store out of the query path
**The model:** shared storage can coordinate replication, but it should not be needed to answer a query. Hosts keep serving from local state when the store is unavailable.
**How to apply it:** check whether a query depends on a remote call at request time. If it does, a storage outage becomes a DNS outage.

## 🔑 Key takeaways
- The legacy failure mode was the handoffs between cache, intermediary server, authoritative source and synchronization path, not any single component.
- Excelsior replaced three separately operated DNS systems with one PowerDNS platform, with one machine per deployment.
- dnstap shadowing let the team compare the old and new paths on real production queries without returning shadow responses to clients.
- Zone transfers were rejected because they keep the primary-and-secondary hierarchy and tie state distribution to designated hosts.
- Lightning Stream replicates each host's LMDB state through Azure Blob Storage, with the Azure backend contributed upstream through Simpleblob.
- Propagation is measured in minutes (average state propagation of 1.07 minutes on the dashboard), and Blob Storage stays out of the query path.
- The Zone Updater keeps recursor forward-zones aligned with each host's local authoritative zones, so routing follows the data.

## 🏛️ For Kenji
_This is an interpretation, not the author's._ The same separation of state movement from query routing applies to any architecture with a primary-and-secondary hierarchy, including the data and integration layers you review. The article also suggests that a shadow run on real traffic is a cheaper way to earn cutover confidence than a test environment. Which of your current systems depend on a designated primary that a replicated-state design could remove, and what observability would you need first to know that the replicas are current?

## 📚 Reading plan
### From the article
- [Lightning Stream](https://github.com/PowerDNS/lightningstream) - the open source replication tool at the center of the state design.
- [dnstap](https://dnstap.info/) - the capture standard behind the shadowing validation.
- [PowerDNS Recursor](https://www.powerdns.com/powerdns-recursor) - the component that replaced Unbound.
- [PowerDNS Authoritative Server](https://doc.powerdns.com/authoritative/index.html) - the component that replaced NSD.
- [dnsdist](https://www.powerdns.com/powerdns-dnsdist) - the traffic-management layer in front of each host.
- [Simpleblob contribution](https://github.com/PowerDNS/simpleblob/pull/114) - the Azure backend change, useful for seeing how the upstream work was scoped.
- [forward-zones](https://doc.powerdns.com/recursor/settings.html#forward-zones) - the recursor setting the Zone Updater rewrites.
- [PowerDNS](https://github.com/PowerDNS/pdns) - the main project, for the wider ecosystem.
### To go further
- Zone transfers in DNS (AXFR and IXFR) - to see what the design gave up and why the article rejects them.
- Shadow testing and traffic mirroring - general techniques for validating a new system on live traffic.
- Eventually consistent multi-writer replication - the model behind Lightning Stream's convergence.
- Anycast routing - how a shared IP address sends each client to a nearby host.

## 🔗 Concepts
- [Replication and partitioning (sharding)](/concepts/backend-systems/replication-partitioning.md)
- [Consistency models](/concepts/backend-systems/consistency-models.md)
- [Shadow testing](/concepts/software-engineering/shadow-testing.md)
- [Object storage](/concepts/cloud-infra/object-storage.md)
- [Caching](/concepts/backend-systems/caching.md)
- [Anycast routing](/concepts/backend-systems/anycast-routing.md)
- [Fault tolerance and redundancy](/concepts/backend-systems/fault-tolerance.md)
- [Observability (logs, metrics, traces)](/concepts/cloud-infra/observability.md)
