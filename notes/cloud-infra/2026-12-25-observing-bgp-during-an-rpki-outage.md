---
type: Article Summary
title: Observing BGP during an RPKI outage
description: The article argues failing open on NotFound is the safest RPKI design, shown by a November 2026 RIPE NCC certificate
  incident.
resource: https://blog.cloudflare.com/bgp-during-rpki-outage
tags:
- cloud-infra
- correlated-failure
- fault-tolerance
- availability-reliability
- distributed-system
- fail-open-validation
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-25T06:47:00-03:00'
sources:
- resource: https://blog.cloudflare.com/bgp-during-rpki-outage
  title: Observing BGP during an RPKI outage
  author: Bryton Herdes and Ties de Kock
status: stable
source_url: https://blog.cloudflare.com/bgp-during-rpki-outage
source: Cloudflare
source_type: blog
published: '2026-12-18'
domain: cloud-infra
concepts:
- correlated-failure
- fault-tolerance
- availability-reliability
- distributed-system
- fail-open-validation
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/441baf74172d81b18e36c1143e35b8e9
---

## 🎯 Core thesis
Networks running RPKI validation should fail open on NotFound routes and should keep RPKI validation state out of BGP path attributes, because a single not-yet-valid root certificate showed how much routing depends on one trust anchor.

## 🧭 Why the author wrote it
On 18 November 2026 the RIPE NCC's trust anchor certificate was published before it was valid, and relying parties that could not handle this dropped everything under it from their validation results. The authors use BGP route collector data to measure what that did to routing, and they conclude that failing open and keeping validation state out of routes are the right designs.

## Introduction (no heading in the original)
On November 18, 2026, something went wrong with the renewal of the RIPE NCC's RPKI trust anchor (TA) certificate. RIPE NCC is the Regional Internet Registry (RIR) for Europe, the Middle East and parts of Central Asia. A RIPE Labs article by Job Snijders and Tim Bruijnzeels explained what happened and showed how protocol changes, or operator actions such as deploying diverse validator implementations, could help with similar incidents. The authors note that RPKI is usually discussed as a routing security tool, but the incident showed how important it has also become to the stability of Internet routing. This article looks at what happened in BGP during the incident.

### RPKI (Resource Public Key Infrastructure)
RPKI is the system that lets networks check routes against signed statements about who may announce which IP prefixes. The article treats it as a routing security tool whose failure can also disrupt routing itself.
> 🔎 Added context: RPKI route origin validation (ROV) tags each route as Valid, Invalid or NotFound, depending on whether a signed Route Origin Authorization (ROA) covers it. A NotFound route has no covering ROA at all.

## Propagation of RPKI information to Relying Parties (RPs)
> 🔎 Added context: Figures marked "the chart shows" or "read from the chart" in this note come from the article's images and are approximate.

To understand what the authors saw in BGP, they first looked at the timing of the certificate renewal. The certificate was signed with a validity period starting at 14:25:43 UTC on November 18, but it entered the publication process at 14:10:02 UTC that same day.

```text
$ openssl x509 -in ripe-ncc-ta.cer -noout -text 
Certificate:
  Data:
    Version: 3 (0x2)
    Serial Number: 301 (0x12d)
    Signature Algorithm: sha256WithRSAEncryption
    Issuer: CN=ripe-ncc-ta
    Validity
      Not Before: Nov 18 14:25:43 2026 GMT
      Not After : Feb 18 14:25:43 2027 GMT
    Subject: CN=ripe-ncc-ta
```

**What this does:**
- Runs `openssl x509` on the trust anchor certificate file and prints its full contents in text form.
- `Version: 3` and `Serial Number: 301 (0x12d)` identify the certificate and its format.
- `Issuer` and `Subject` are both `CN=ripe-ncc-ta`, which marks it as a self-issued root certificate.
- `Not Before: Nov 18 14:25:43 2026 GMT` is the moment the certificate becomes valid, which is the timestamp the authors compare with the publication time above.
- `Not After: Feb 18 14:25:43 2027 GMT` is the end of the validity period.

This means that it was visible to relying parties for up to 15 minutes *before* it was valid.

### Publication process
The publication process has several steps before RPKI objects become visible to routers. The article's diagram shows the RIPE NCC setup: the CA software sends objects to publication servers in two data centres plus one outside the RIPE NCC network, and over NFS to an rsync server. Load balancers and a CDN then serve them to relying party software (such as Routinator or rpki-client) over HTTPS (RRDP, TCP/443) or rsync (TCP/873).

### Relying party (RP)
A Relying Party starts its validation process by downloading the TA certificate for each trust anchor. The TA certificate is available at a well-known URL given in the Trust Anchor Locator (TAL) file. For the RIPE NCC this is an HTTPS URL, with rsync as a backup.
> 🔎 Added context: A relying party is the software that downloads and validates RPKI data and then feeds the results to routers. The TAL is the small file that tells that software where to fetch the trust anchor certificate and its public key.

### Failed-fetch behavior (RFC 9286)
When a manifest is invalid or incomplete elsewhere in RPKI, the RP should keep using the most recent manifest it validated, along with all objects listed on it. This is the "failed-fetch" behavior defined in RFC 9286. The TA certificate was the only object in RPKI for which no such behavior was defined. Because it sits at the root of the tree, a problem with it removes **everything** under that trust anchor from the validation result.

> ❌ **Anti-pattern — hard failure at the root:** an RP discards the whole trust anchor when its certificate cannot be used, such as when it is not yet valid. **Why people do it:** the article does not say; the standards simply had no failed-fetch rule for TA certificates. **Consequence:** every object under that trust anchor disappears from validation, as happened on November 18. **Fix:** implement the tiebreaking safeguards in RFC 10097, which the article describes below.

### Trust anchor certificate and transport downgrade
In the initial RPKI standards only rsync was used to fetch these URLs. That left the door open for attackers to switch one certificate for another. HTTPS was added in 2019 (RFC 8630), but attackers can still force a downgrade to rsync.
> ❌ **Anti-pattern — rsync as a fallback for trust anchors:** an RP accepts whatever transport the attacker forces, including rsync. **Why people do it:** the article gives no reason; rsync was the original and only transport. **Consequence:** an attacker can substitute a certificate. **Fix:** the article does not state a complete fix. It notes that HTTPS exists (RFC 8630) but that a downgrade to rsync is still possible.

### Replay attacks and RFC 10097
The risk posed by an invalid trust anchor certificate was disclosed to RP developers in February 2022, together with mitigations. That work led to RFC 10097, which was published on November 18, the very day of the incident. RFC 10097 defines tiebreaking rules that mitigate two risks: a replay attack involving an old certificate, and not-yet-valid certificates breaking RPKI validation. How RPs responded on November 18 depended on whether they had implemented these safeguards.
> 🔎 Added context: A replay attack reuses an old, legitimately signed object in place of a newer one, so the attacker rolls the system back to stale data.

### Measuring which relying parties were affected
To estimate how many RPs were affected, the authors used the access logs of the trust anchor certificate. The number of relying parties retrieving the new, not-yet-valid certificate rises over time. They can also see when those RPs came back to download the certificate again, which indicates when they would have recovered the RIPE NCC's Validated ROA Payloads (VRPs). The article's chart shows this count climbing after publication, peaking around the moment the certificate became valid, and then falling off with a long tail.

The authors compared this with the output of validators they were already monitoring for two other projects, RPKI flutter and ReRPKI (ROA change response time measurements at TU Dresden), and found that the affected periods fit the window seen in the web server logs.

### Routinator and rpki-client
Other relying party implementations may also have been affected, but the authors focus on Routinator. Routinator has the biggest market share and had not yet implemented RFC 10097 at the time of the incident. The second most widely implemented, rpki-client, had been patched since version 9.1, released in June 2024.

As a result, when Routinator failed to retrieve a valid RIPE TA certificate on November 18, RPKI validation was broken for many networks using the software.

> ❌ **Anti-pattern — dependence on one dominant validator:** many networks rely on the same validator software, so one implementation's gap affects all of them at once. **Why people do it:** the article does not say; it notes only that Routinator has the largest market share. **Consequence:** on November 18 RPKI validation broke for many networks at once. **Fix:** deploy diverse validator implementations, as the RIPE Labs article suggests.

## The impact on BGP
The authors analysed BGP data from all Routing Information Service (RIS) collectors. To reconstruct which peers were active, they parsed every BGP message from all peers, including notification and state-change messages. RouteViews update files do not contain those message types, so the analysis uses only the RIPE RIS feeds. It also uses only BGP sessions that were stable throughout the day, to reduce noise.

The authors used one snapshot of the VRPs from before the incident to determine the RPKI Route Origin Validation (RPKI-ROV) state of prefixes throughout the day. They expected two things for prefixes covered by ROAs under the RIPE CA:
1. Previously RPKI *Invalid* routes would move to a *NotFound* state.
2. Previously RPKI *Valid* routes would move to a *NotFound* state.

### RPKI Invalid prefixes becoming visible
For the duration of the incident, some previously Invalid routes became visible to networks relying on validators that had not yet implemented RFC 10097.

The first chart shows the number of invalid announcements (prefix plus origin pairs) and the number of paths RIS sees towards them. Thousands of additional Invalid prefixes suddenly became visible to RIS route collectors. Read from the chart, visible Invalid routes under the RIPE NCC trust anchor rose from about 22,000 to about 26,000, and the paths towards them from about 70,000 to about 255,000, while Invalid routes under other trust anchors stayed flat at about 16,000.

The authors also looked at why the prefixes were Invalid, in terms of origin AS or maxLength of the ROAs. The text says that many of these prefixes are originated with the *correct* BGP origin AS but an *incorrect* maxLength.
> 🔎 Added context: A ROA's maxLength limits how specific (how long a prefix) an announcement may be while still being valid, so a wrong maxLength makes a correctly originated announcement Invalid.

Some of these announcements may be an attempt at traffic engineering between networks. Normally they would propagate no further, but without the relevant VRPs they could. Others may simply be accidental announcements that the covering ROA would normally render Invalid. Either way, Invalid processing was broken during the incident, and many more prefixes became visible that would normally be hidden from BGP. The authors call this an expected side effect of failing open with RPKI-ROV.

### Loss of visibility and churn for RPKI Valid prefixes
The authors wanted to understand the change from *Valid* to *NotFound*. One might assume routing should not change at all, because the prefixes are already reachable in both states, since RPKI-ROV is in a permanent state of partial deployment. They tested two questions:
1. Did any previously Valid prefixes become unreachable when they entered the NotFound state? This would mean some providers reject NotFound prefixes in their filters facing customers, instead of accepting both Valid and NotFound.
2. Was there increased BGP churn involving previously Valid prefixes? UPDATE churn can be caused when a network tags the RPKI status into eBGP announcements as path attributes such as communities, and prefixes change between RPKI states. The article notes this practice is discouraged by RFC 10102.
> 🔎 Added context: A BGP community is a tag attached to a route, and eBGP is the BGP session between different networks. Path attributes travel with the route, so a tag set by one network is seen by every network the route passes through.

The total volume of BGP UPDATEs during the incident was far beyond the load in the surrounding hours and far beyond the usual volume on the 10 days before and after. These UPDATEs include Invalid, Valid and NotFound prefixes, so they include the convergence around Invalid prefixes moving to NotFound and becoming visible, and the subsequent [path hunting](https://blog.cloudflare.com/going-bgp-zombie-hunting) for newly visible routes as networks updated their VRPs.

Looking only at Valid prefixes, the authors found that some previously Valid prefixes had become invisible, meaning an upstream network filtered them out because it rejects routes in the NotFound state. To find them, they looked for routes visible one hour before the incident that disappeared during it. At most 85 Valid prefixes became invisible when they entered the NotFound state. The chart puts that peak at about 14:35 UTC, with almost all prefixes back by about 15:05.

> ❌ **Anti-pattern — rejecting NotFound routes:** an upstream network filters out routes whose RPKI state is NotFound and accepts only Valid ones. **Why people do it:** the article does not give the reason. **Consequence:** at most 85 previously Valid prefixes disappeared from view during the incident. **Fix:** accept both Valid and NotFound routes. The article explains that rejecting NotFound is risky, because an RPKI failure, or something as simple as RTR (RPKI-to-Router) sessions going down on routers, would take down customer traffic. Most operators are not willing to accept that risk, and failing open with NotFound is the most common practice.
> 🔎 Added context: An RTR session carries validated RPKI data from the validator to routers. If it drops, a router loses its validated data, and a router that rejects NotFound routes then loses routes it would otherwise keep.

Looking specifically at BGP UPDATEs that change the RPKI state community tags on previously Valid prefixes, the authors found a surprisingly high level of churn. In the first wave (red), prefixes lose the BGP community that some networks tag to represent a Valid RPKI state. In the second wave (blue), prefixes regain the communities when they become Valid again. The chart shows a peak of about 497,000 updates per minute in the first wave and about 452,000 in the second.

The authors could attribute some of these updates to the networks setting them, shown in a chart by AS number and the timing of their UPDATEs. The two largest are AS35280 (F5) and AS51706 (the France-IX Paris route server), with roughly 770,000 and 710,000 routes flipped, and several of the others are also Internet exchange route servers. The article calls this a perfect example of networks storing the RPKI validation state in BGP, which creates unnecessary churn.

> ❌ **Anti-pattern — storing RPKI validation state in BGP communities:** a network tags each route with its RPKI validation result and propagates the tagged route to external neighbours. **Why people do it:** the article does not give the reason. **Consequence:** every change of RPKI state, even one that should cause no routing change, sends UPDATE messages across the Internet. **Fix:** follow RFC 10102 (BCP 250) and stop storing RPKI state in routes propagated to eBGP neighbours.

## Lessons learned
The authors have already looked at how implementing RFC 10097 and deploying diverse validator implementations could reduce the effects of similar incidents. The incident also teaches lessons about BGP route filtering during an RPKI outage.

The RPKI Invalid prefixes covered by the RIPE CA that came out into view show the real value of RPKI-ROV. Networks are protected by RPKI, and misorigination mistakes or malicious hijack attempts are hidden from networks that validate routes. In this incident the Invalid prefixes became more widely visible as NotFound prefixes, which most networks accept, as designed during an RPKI outage.

For the BGP prefixes that became fully invisible, the authors say failing open is still the safest way to implement RPKI-based validation. If the validation result for a prefix is NotFound, the prefix should be accepted and not rejected, because this prevents a complete outage for prefixes that enter the NotFound state. To avoid that outage, networks should fail open when running RPKI-ROV by accepting **both** RPKI Valid and NotFound prefixes.

Storing RPKI validation states in transitive BGP attributes such as communities is harmful to Internet routing. During this incident, prefixes that moved from Valid to NotFound should have caused zero churn. Because some networks tagged validation state into BGP and propagated those routes externally, there was a lot of unnecessary churn. The authors recommend that networks follow RFC 10102 (BCP 250) and stop storing RPKI state in routes propagated to eBGP neighbours.

### Fail-open validation
The article's rule: accept both Valid and NotFound prefixes when running RPKI-ROV, so that a validator failure does not turn into an outage for the prefix.

## 🧠 Mental models
### Fail open on NotFound
**The model:** A validator that cannot give a definitive answer should not turn "unknown" into "unreachable". Because NotFound means no covering ROA, a validator failure can produce NotFound for prefixes that are perfectly legitimate.
**How to apply it:** Accept Valid and NotFound routes in your filters. Reserve rejection for results you can prove are wrong, and do not block on NotFound.

### Last known good (failed-fetch)
**The model:** When a newly fetched object is broken, keep using the most recent version that validated, along with everything listed on it.
**How to apply it:** Check where your own pipelines replace a working artifact with a broken one, and decide what the system should keep serving instead. The RFC 9286 behavior is the reference for RPKI manifests, and the article says the TA certificate lacked this rule.

### Blast radius of a root
**The model:** The trust anchor sits at the root of the RPKI tree. A failure there removes everything beneath it at once, not one object at a time.
**How to apply it:** For any shared root of trust, find out what disappears when it fails and whether there is a fallback rule for it.

## 🔑 Key takeaways
- On November 18, 2026, the RIPE NCC trust anchor certificate entered publication at 14:10:02 UTC, before its validity began at 14:25:43 UTC, so relying parties could see it up to 15 minutes early.
- No failed-fetch behavior was defined for trust anchor certificates, so an RP that could not use the new certificate lost everything under the trust anchor. RFC 10097, published on the incident day, adds tiebreaking rules for this case.
- Routinator, with the biggest market share, had not implemented RFC 10097, so RPKI validation broke for many networks using it. The second most widely implemented validator, rpki-client, had been patched since version 9.1 (June 2024).
- Thousands of additional Invalid prefixes became visible, many because of a correct origin AS with an incorrect maxLength. This is an expected side effect of failing open.
- At most 85 previously Valid prefixes became invisible because some upstream networks reject NotFound routes. Most operators accept NotFound, and the authors say failing open is the safest approach.
- Storing RPKI state in BGP communities caused unnecessary UPDATE churn across the Internet, which RFC 10102 (BCP 250) discourages.

## 🏛️ For Kenji
*Interpretation, not the authors':* In an architect's work, the same pattern applies to any shared root of trust (certificates, identity providers, signing keys) whose failure removes everything that depends on it, and to any validator that must decide between fail-open and fail-closed. A question it raises: for our own trust roots and validation paths, what is the fallback when the root is temporarily unusable, and does it also keep metadata that other systems would then propagate?

## 📚 Reading plan
### From the article
- [RFC 10097](https://www.rfc-editor.org/info/rfc10097/) — the tiebreaking rules that mitigate replay and not-yet-valid certificate failures.
- [RFC 10102](https://www.rfc-editor.org/info/rfc10102/) — why RPKI state should not be stored in routes sent to eBGP neighbours.
- [RFC 9286](https://www.rfc-editor.org/info/rfc9286/) — the failed-fetch behavior that protects RPKI manifests.
- [RFC 8630](https://www.rfc-editor.org/info/rfc8630/) — the HTTPS transport for trust anchor certificates, and why rsync downgrades remain possible.
- [RIPE Labs article by Job Snijders and Tim Bruijnzeels](https://labs.ripe.net/author/job/engineering-for-continuity-in-rpki-certification/) — the RIPE NCC's own account of the incident and proposed resilience measures.
- [Routinator](https://nlnetlabs.nl/projects/routinator/about/) — the validator with the largest market share, which had not yet implemented RFC 10097.
- [rpki-client](https://www.rpki-client.org/) — the second most widely implemented validator, patched since version 9.1.
- [RPKI flutter presentation](https://ripe89.ripe.net/presentations/76-rpki-flutter-ripe89-emileaben.pdf) — one of the validator monitoring efforts the authors compared with.
- [ReRPKI](https://rerpki.rpki.net/) — ROA change response time measurements from TU Dresden.
- [RIPE RIS](https://www.ripe.net/analyse/internet-measurements/routing-information-service-ris/) — the route collector data the BGP analysis is built on.
- [Path hunting and BGP zombie hunting](https://blog.cloudflare.com/going-bgp-zombie-hunting) — the convergence behavior the authors saw for newly visible routes.
- [RIPE RPKI overview](https://www.ripe.net/manage-ips-and-asns/resource-management/rpki/what-is-rpki/) — background on what RPKI is.
- [BGP origin validation](https://www.ripe.net/manage-ips-and-asns/resource-management/rpki/bgp-origin-validation/) — how RPKI is applied to routing decisions.
- [Traffic engineering between networks (NANOG 98)](https://nanog.org/events/nanog-98/content/5843/) — the traffic engineering practice the authors mention for some Invalid announcements.
### To go further
- RPKI route origin validation (ROV) — the Valid, Invalid and NotFound states, and why operators choose to fail open.
- BGP communities and path attributes — why tagging routes with local state spreads churn beyond the network that set them.
- Trust anchors and fail-open versus fail-closed design — general patterns for shared roots of trust.

## 🔗 Concepts
- [Correlated failure](/concepts/backend-systems/correlated-failure.md)
- [Fault tolerance and redundancy](/concepts/backend-systems/fault-tolerance.md)
- [Availability and reliability](/concepts/backend-systems/availability-reliability.md)
- [Distributed system](/concepts/backend-systems/distributed-system.md)
- [Fail-open validation](/concepts/backend-systems/fail-open-validation.md)
