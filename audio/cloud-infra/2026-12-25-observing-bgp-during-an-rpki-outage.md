---
type: Narration
title: Observing BGP during an RPKI outage
description: Audio episode (about 8 minutes) on the note "Observing BGP during an RPKI outage".
narrates: /notes/cloud-infra/2026-12-25-observing-bgp-during-an-rpki-outage.md
lang: en
order: 2
est_minutes: 8
style: dialogue
notion_url: https://app.notion.com/p/441baf74172d81b18e36c1143e35b8e9
---
A: {Upbeat, curious, leaning in} Today's pick is "Observing BGP during an RPKI outage," a Cloudflare blog post by Bryton Herdes and Ties de Kock, published in December. Why should an architect care about internet routing?

B: {Calm, confident, a touch wry} Because this is really a story about a shared root of trust. Border Gateway Protocol, BGP, is how networks tell each other which address blocks they can reach. Here, one certificate was published early, some networks treated it as broken, and everything beneath it dropped out of their results.

A: {Surprised, half laughing} Everything? From one certificate?

B: {Calm, explaining with natural pauses} Yes, and that's the uncomfortable part. The certificate belongs to the RIPE NCC, the regional Internet registry for Europe, the Middle East and parts of Central Asia. It sits inside the Resource Public Key Infrastructure, RPKI, which lets networks check routes against signed statements about who may announce which address blocks. |Right.|

A: {Curious, leaning in} Quick detour: what's a trust anchor?

B: {Patient, clear} It's the top certificate that everything else chains back to. Relying parties, the software that downloads and validates this data before feeding routers, start from it. The standards had a fallback rule for a broken manifest elsewhere, keeping the last good one, but none for this top certificate.

A: {Skeptical, leaning in} So one broken top certificate can wipe out everything beneath it.

B: {Calm} Right. The article calls that the blast radius of a root. And the timing was odd. The certificate was visible to relying parties for up to fifteen minutes before it was valid.

A: {Amused} Fifteen minutes early. <chuckles> That's a rough way to launch.

B: {Calm, confident} It works fine until it doesn't. |Mm-hmm.| The safeguards arrived the same day. RFC 10097, a Request for Comments, was published on November eighteenth, and it defines tiebreaking rules for replay attacks and for not-yet-valid certificates. The main validator, Routinator, hadn't implemented it yet.

A: {Curious, a bit puzzled} Wait, the fix landed on the outage day itself?

B: {Dry, measured} Pretty much. How relying parties behaved that day depended on whether they had those safeguards.

A: {Curious} Replay attack? What's that?

B: {Patient} Someone reuses an old, legitimately signed object in place of a newer one, so the system rolls back to stale data.

A: {Leaning in} Okay. So what's the big idea they want us to keep?

B: {Calm, confident explanation with natural pauses} Two design rules. <short pause> First, when a validator can't give a definite answer, don't turn unknown into unreachable. Second, don't store the validation result in routes you pass to other networks.

A: {Reflective, checking} So: fail open on NotFound, and keep validation state out of the routes you send out. Did I get that?

B: {Warm, brief} Exactly. Now the evidence, in order.

A: {Curious, leaning in} Walk me through it. What did the routing data show?

B: {Calm} NotFound means no signed authorisation covers the route at all. The authors used the RIPE Routing Information Service collectors, which record what neighbouring networks announce. They compared that with a snapshot of validation data from before the incident. They expected two things: Invalid routes would move to NotFound, and Valid routes would too.

A: {Surprised} Thousands of Invalid prefixes became visible?

B: {Calm, explanatory} Going by the chart, Invalid routes under that trust anchor rose from about twenty-two thousand to about twenty-six thousand. The paths towards them jumped from about seventy thousand to about two hundred and fifty-five thousand. |Oh.| Invalid routes under other trust anchors stayed flat.

A: {Curious} Why would Invalid routes suddenly show up?

B: {Calm} Because the validator broke, so networks depending on it stopped filtering them. <short pause> Many had the correct origin but the wrong maxLength. Quick detour: maxLength caps how long an address block can be and still count as valid. Set it wrong, and a correct announcement looks Invalid.

A: {Half laughing} So the safety net had holes, and the holes were mostly accidents?

B: {Dry} Some looked like traffic engineering between networks. Others were accidents the covering authorisation would normally catch. The authors call the extra visibility an expected side effect of failing open.

A: {Leaning in} Now the scarier part. Did valid routes disappear?

B: {Calm, careful} Yes, but only a handful. <short pause> At most eighty-five previously Valid prefixes vanished, because some upstream networks reject NotFound routes. The peak was around fourteen thirty-five UTC, and almost everything was back by about fifteen oh-five.

A: {Puzzled} Why would anyone reject NotFound? Isn't that the strict, safe choice?

B: {Wry, explaining} It looks strict, but it's fragile. <short pause> If the validator fails, or the RTR session carrying validated data to routers drops, RTR meaning RPKI-to-Router, the router loses its data. Then it rejects routes it would otherwise keep.

A: {Thoughtful} So failing open means accepting the route when the answer is unknown?

B: {Calm} Yes. A validator failure then doesn't become an outage for that prefix. Most operators accept NotFound, and the authors say failing open is the safest approach.

A: {Leaning in} Okay, third idea. Where's the churn coming from?

B: {Calm} Some networks tag each route with its RPKI result, using a BGP community, which is a label that travels with the route. |Mm-hmm.| So when that result changes, even one that should change nothing about routing, the update goes out to outside neighbours.

A: {Surprised} How much update traffic are we talking about?

B: {Calm, explaining} Peaks of about 497,000 updates a minute when prefixes lost the Valid tag, and about 452,000 when they regained it. <short pause> The two largest contributors were F5 and the France-IX Paris route server, with roughly 770,000 and 710,000 routes flipped.

A: {Curious} Route servers sit at Internet exchanges, the shared points where networks connect, right?

B: {Calm} Right. The authors' fix is to follow RFC 10102, best current practice BCP 250, and stop storing RPKI state in routes sent to external BGP neighbours.

A: {Thoughtful, leaning in} Where does this show up in systems an architect designs?

B: {Calm} Anywhere there's a shared root of trust: certificates, identity providers, signing keys. This whole thing is a distributed system, independent networks coordinating without a shared clock. If that root fails, everything depending on it goes at once. That's correlated failure, where parts meant to fail independently fail together because they share a hidden cause.

A: {Curious} So the redundancy was never really redundant?

B: {Calm, confident explanation with natural pauses} Exactly. Fault tolerance and redundancy assume the copies fail independently. Here, validation for everything under the RIPE NCC hinged on one certificate. Availability is the fraction of time something is ready when needed. Ninety-nine point nine percent still allows roughly eight and three-quarter hours down a year. That's the famous nines.

A: {Amused, half laughing} Eight hours of downtime is the goal?

B: {Dry} That's the budget. |Yeah.| Reliability is about working without failing over time. Availability is about being there when someone needs you.

A: {Leaning in} So what should we watch out for?

B: {Calm} Three things. <short pause> First, hard failure at the root: discarding a whole trust anchor when its certificate can't be used. Second, rsync as a fallback. HTTPS was added in 2019, but attackers can still force a downgrade to rsync, and swap one certificate for another.

A: {Skeptical} And the third?

B: {Calm} Dependence on one dominant validator. Routinator has the biggest market share and hadn't implemented RFC 10097, so validation broke for many networks at once. The remedy is diverse validator implementations.

A: {Warm, unhurried} <long pause> On November eighteenth, an early certificate broke validation for every network whose software couldn't cope. The authors' answer is to fail open on NotFound routes, and to keep validation state out of routes sent to other networks.

B: {Calm} Two questions to carry with you. First, without looking back, what does NotFound mean, and why does rejecting it turn a small validator hiccup into an outage? Second, what's the case against tagging routes with local validation state?
