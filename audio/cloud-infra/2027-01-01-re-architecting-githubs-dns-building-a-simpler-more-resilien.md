---
type: Narration
title: 'Re-architecting GitHub’s DNS: Building a simpler, more resilient stack'
description: 'Audio episode (about 7 minutes) on the note "Re-architecting GitHub’s DNS: Building a simpler, more resilient
  stack".'
narrates: /notes/cloud-infra/2027-01-01-re-architecting-githubs-dns-building-a-simpler-more-resilien.md
lang: en
order: 2
est_minutes: 7
style: dialogue
notion_url: https://app.notion.com/p/448baf74172d8170abddf23a6555669b
---
A: {Upbeat, curious, leaning in} Today's piece is about DNS, the domain name system, at GitHub. Sounds like plumbing. <short pause> Why should an architect care?

B: {Calm, confident, with a hint of a smile} Because when lookups fail, nothing else works. The article is "Re-architecting GitHub's DNS," by Fabian Aguilar Gomez, published on the GitHub blog in late December. |Mm-hmm.| Its headline result: three separately run DNS systems became one.

A: {Skeptical, half laughing} Three systems for one lookup? <chuckles> That sounds like the problem itself.

B: {Calm, explanatory} Exactly. The author argues the trouble lived in the handoffs between systems, not in any single box.

A: {Curious, leaning in} So what's the big idea?

B: {Calm, confident explanation with natural pauses} GitHub replaced its layered internal DNS with one PowerDNS platform. Every host answers from its own locally replicated copy of the data, rather than receiving copies passed along from a main server.

A: {Reflective} So the one-line version: fewer hops, and every host carries what it needs. <short pause> Did that land?

B: {Amused, relaxed} That's it. Fewer hops, local copies.

A: {Curious, leaning in} Walk me through the old path. What happened on a lookup?

B: {Calm, confident explanation with natural pauses} Clients hit a recursive resolver first, called Unbound. Quick detour: a recursive resolver answers from its cache when it can, and asks other servers on the client's behalf when it can't. <short pause> Its cache decided how often the rest of the chain got touched.

A: {Quick, interested} And the rest of the chain?

B: {Calm, explanatory} Cache misses for internal names went to NSD, an authoritative server, which answers for the zones it holds. Quick detour: a zone is the slice of the namespace one server answers for, like one domain and its records. Behind NSD sat PowerDNS as the hidden primary, the master copy of the data. |Right.|

A: {Dry, half serious} And public names? <short pause>

B: {Calm} Public zones also went through Amazon Route 53 and NS1, each with its own configuration model. Keeping records synced across all of them made changes hard to validate. |Mm-hmm.|

A: {Sympathetic, a little winded} So a failed lookup could start in four places. Good luck finding which.

B: {Calm} Right, and that's the pain. The symptoms looked the same whether the fault was in the resolver, the authoritative server, or the sync path between them.

A: {Upbeat, curious} So what replaced it?

B: {Calm, confident explanation with natural pauses} The new design is code-named Excelsior. Every role now runs on PowerDNS. The PowerDNS Recursor replaces Unbound, and the PowerDNS Authoritative Server replaces NSD and the older authoritative layer. The whole thing runs as one machine per deployment.

A: {Surprised, gasping} One machine? <gasp> That's a lot riding on one box.

B: {Calm, explanatory} It's the point. Each host runs the same stack, with dnsdist in front as the first hop. Quick detour: dnsdist is PowerDNS's traffic-management layer, directing incoming queries to the servers behind it.

A: {Curious, leaning in} How did they trust it before going live?

B: {Calm, confident explanation with natural pauses} Shadowing. They used dnstap to copy real queries to the new stack, while the old stack kept answering clients. The copy's answers were never returned. Quick detour: shadowing means a new system gets live traffic as a copy, and its output is measured but never affects the outcome.

A: {Skeptical, teasing} Nice. But did it actually win?

B: {Measured} The dashboard supports the direction only. The Recursor's maximum response time looked below Unbound's, but the match rate isn't readable, and the article gives no exact percentages. |Hmm.| So I'd call it encouraging, not proof.

A: {Pushing, curious} Now the big design choice. Why not just use standard zone transfers?

B: {Calm, explanatory} Because transfers keep the very hierarchy the team wanted to remove. Quick detour: a zone transfer copies a zone from a primary to its secondaries. AXFR copies the whole zone, IXFR only the changes. Both need permissions, notifications, and serial-number coordination.

A: {Dry, a little wry} And nobody could see which zones were current. <short pause>

B: {Calm} Right, the team was flying blind. |Mm-hmm.| So they picked Lightning Stream, an open-source PowerDNS tool. It publishes each host's local database changes through shared object storage, here Azure Blob Storage. Quick detour: object storage keeps data as named objects in flat buckets, not as files in a folder tree.

A: {Curious} Does every host have to coordinate with every other host?

B: {Calm, confident explanation with natural pauses} No. Lightning Stream is multi-writer, so any instance can publish. Quick detour: eventually consistent means replicas may briefly disagree, but converge once writes settle. The team also contributed an Azure backend to Simpleblob upstream, rather than keeping a private fork.

A: {Upbeat} Upstream over fork, nice.

B: {Calm} And the storage details stay behind a common interface, so the sync engine stays free of provider-specific logic.

A: {Curious, quick} How fast does a change spread?

B: {Calm, explanatory} About a minute on average. Individual records ranged from roughly half a minute to a bit under two. That's the trade-off: minutes, not milliseconds.

A: {Curious} And the recursor? How does it know which zones are local?

B: {Calm, explanatory} The Zone Updater. It polls the authoritative server's REST API, compares its zones with the recursor's configuration, and rewrites the forward zones when the set changes. Quick detour: a forward zone tells a recursor which server to ask for names inside one domain. So queries go straight to the local server.

A: {Upbeat, practical} Where would this show up in a system an architect designs?

B: {Calm, explanatory} The pattern is the lesson. Separate moving data from routing queries, so you can inspect each alone. The client flow runs anycast on physical hosts, an Azure Load Balancer on Azure hosts, then dnsdist and the Recursor. Quick detour: anycast means many servers share one IP address, and the network delivers each request to the nearest one.

A: {Pleased, nodding along} So a request lands on the nearest node and follows the same path everywhere.

B: {Calm} Right. And DNS is served from local state. Blob Storage isn't in the query path.

A: {Serious, leaning in} What should we watch out for?

B: {Calm, explanatory} First, zone transfers as the state backbone. Distribution then depends on designated hosts being up, and you can't see which zones are current.

A: {Skeptical} And patching an upstream tool privately?

B: {Calm} That's a permanent internal fork. You'd maintain the divergence forever. The fix is to contribute upstream, as they did.

A: {Pointed, emphatic} And the big one: keep storage out of the query path. <short pause> If a query needs a remote call at request time, a storage outage becomes a DNS outage.

B: {Serious, a little grim} Yeah. Hosts keep serving from local state when storage is down, which is the whole point. |Oh.|

A: {Warm, unhurried, summarizing} <long pause> Quick recap. GitHub collapsed a three-system lookup into one PowerDNS stack. Each host serves from its own replicated state, with no zone transfers. And shadowing real traffic gave them evidence before cutover.

A: {Reflective} Two recall questions for you, Kenji. Why were the shadow answers never sent to clients? And what must a query never depend on at request time?
