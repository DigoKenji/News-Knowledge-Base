---
type: Narration
title: Is Your Approved Architecture Still Valid? Managing Dependencies Beyond the Architecture Review
description: Audio episode (about 7 minutes) on the note "Is Your Approved Architecture Still Valid? Managing Dependencies
  Beyond the Architecture Review".
narrates: /notes/architecture/2027-01-01-is-your-approved-architecture-still-valid-managing-dependenc.md
lang: en
order: 1
est_minutes: 7
style: dialogue
notion_url: https://app.notion.com/p/448baf74172d819097ecff1afcad45d0
---
A: {Upbeat, curious, leaning in} Today's episode comes from Architecture & Governance Magazine, written by Navid Esfahani. It's called "Is Your Approved Architecture Still Valid? Managing Dependencies Beyond the Architecture Review." <short pause> Why should an architect care? Because an approval can look finished long after it stops being true.

B: {Calm, confident, a little wry} The article opens on a Friday morning. Someone wants to retire version one of a shared payments application programming interface, or API, four days early. The last application has moved, and the gateway shows zero calls to it. <chuckles> Sounds safe, doesn't it?

A: {Skeptical, half smiling} Zero calls sounds like proof. <short pause> But the author says no.

B: {Calm, confident explanation with natural pauses} The big idea is this: an architecture approval covers the migration, not the retirement. The old version has to stay up until every dependent application, every approved recovery path and every in-flight payment is confirmed clear of it. |Mm-hmm.|

A: {Checking, restating} So approval means we can move, not that we can switch off. Is that the one-line version?

B: {Brief, agreeing} Yes. Exactly that.

A: {Curious, leaning forward} Okay, first idea. Why isn't zero calls enough?

B: {Calm, explanatory} Because the gateway only counts the release running right now. An API gateway receives calls from applications and forwards them on, so its logs show which version each caller used. But a rollback restores the previous release, and that release still calls version one. |Right.| The count is silent on that path.

A: {Surprised, half laughing} So the safety net is invisible on the dashboard.

B: {Calm} Exactly. The article calls it retiring on traffic alone, and it's the trap to avoid. Fix it by checking the approved design, the gateway logs and the rollback configuration first.

A: {Thoughtful, slowing down} Quick detour, though. Why does an early shutdown matter to the board?

B: {Calm, confident} The board approved the migration on the understanding that the team could reverse it. That's what architecture options means: seeing architecture as buying the right, though not the obligation, to change course later at a known cost. <short pause> Shutting version one on Friday removes the option the approval depended on.

A: {Interested, sharp} Which dates does the reversal depend on? There are two easy to mix up.

B: {Calm, explanatory} The rollback window closes at nine in the morning on Monday, when operations can still start reverting. The support commitment runs to noon on Tuesday, when the API team promised version one would stay up. Retiring on Friday kills both before either is reached.

A: {Curious, leaning in} How do you confirm which version an application really uses?

B: {Calm, explanatory} Don't trust one source. A service name can hide a mismatch, since a team may build against an earlier version. So match the API identifier and the version across every design. <short pause> Then put three pieces of evidence side by side. The approved design shows what was agreed. The gateway logs show what was called on Thursday. The rollback configuration shows what could be called on Saturday. |Mm-hmm.|

A: {Eager, counting on fingers} Three sources, and any disagreement is an open question.

B: {Calm} Right. Until they agree, the consumer isn't confirmed.

A: {Skeptical, leaning in} How does a rehearsal test a rollback?

B: {Calm, explanatory} The test starts a payment in the new release. That release saves a unique reference before it sends the instruction. The hub accepts the payment through version two, but the reply gets cut off and the app times out. <short pause> Now the team restores the old release and keeps the payment records.

A: {Surprised, half laughing} Why not just restore yesterday's database snapshot? It's cleaner.

B: {Calm} Because the run could report success while the failed payment has disappeared from the app's records. So restore only the release, and check the timestamps of the test data.

A: {Curious} And then the restored release has to find that payment.

B: {Calm, explanatory} Yes, through the reference it saved. If the old version's status lookup accepts that reference, the app resolves the outcome without guessing. The article lists what each team should show. The application team can read the original reference and request status through version one. The hub team shows one accepted instruction for that reference. Payment operations watches the app block automatic retries while status is unknown, with an operator receiving the case.

A: {Thoughtful, slowing down} And if the hub's reference never arrived?

B: {Calm, explanatory} Then the app holds only its own reference, and it can't find the payment, even if both versions are healthy. |Oh.| The fallback is reconciliation. <short pause> Quick detour: reconciliation means matching records held by two systems to settle a transaction whose outcome is unknown. An operator compares the app's reference with the hub's record.

A: {Dry, half smiling} Manual work. And how many cases can that take?

B: {Calm} That's a capacity question. The open cases have to fit inside the agreed recovery time. If they can't, the recovery decision gets reopened straight away.

A: {Upbeat, thinking aloud} So where does this show up in a system an architect designs?

B: {Calm, explanatory} In the retirement request. The person scheduling the shutdown may never have attended the architecture review, so the conditions have to be written into the request itself. |Yeah.| Quick detour: architecture governance is the review practice that decides which decisions get scrutiny and how exceptions are handled. The approval's conditions are part of that governance, so they have to travel with the request.

A: {Thoughtful, agreeing} Otherwise the reversal right just vanishes quietly.

B: {Calm, explanatory} Exactly. And the mistake people make most often is reading the Monday deadline as the end date. Nine on Monday only governs when a rollback can start. The previous release could still be serving customers on Tuesday.

A: {Dry, half smiling} So Monday is the start, not the finish. Got it.

B: {Calm} Right, and the fix has a cost. Retirement waits for every owner, and the team may need an extension before Tuesday's commitment expires.

A: {Skeptical} That sounds slow. <short pause> Is it worth it?

B: {Confident} Yes. Owner confirmation is what keeps the board's reversal option real.

A: {Warm, slowing down} <long pause> Quick recap. An approval covers the migration, not the retirement. Zero calls don't prove that nothing still needs the old version, and each date in a plan governs something different. So retire only when every owner confirms, with the design, the evidence and the rehearsal attached to the request.

B: {Calm, reflective} Good one to sit with.

A: {Curious, gently} Two questions to think about on your commute, Kenji. First, which two dates in a plan are easy to merge, and what does each one govern? Second, before switching off a shared API, which three sources of evidence should agree?
