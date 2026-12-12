---
type: Narration
title: What an early digital platform can still teach enterprise architects about transformation
description: Audio episode (about 7 minutes) on the note "What an early digital platform can still teach enterprise architects about transformation".
narrates: /notes/architecture/2026-12-12-what-an-early-digital-platform-can-still-teach-enterprise-ar.md
lang: en
order: 1
est_minutes: 7
style: dialogue
notion_url: https://app.notion.com/p/434baf74172d816e8a24f2cd311de6ad
---
A: Today's piece is called "What an early digital platform can still teach enterprise architects about transformation." It's by Holt Hackney, in Architecture and Governance Magazine.

B: And it starts somewhere unusual. Most transformation stories open with technology. This one opens with a constraint.

A: What kind of constraint?

B: Between twenty twelve and twenty fifteen, a Ukrainian beauty brand built a platform for its independent partner salons. But the owner had no authority to order those salons to use it.

A: So why should an architect care about salons from over a decade ago?

B: Because that's your position when you design a partner network today. The partners own their capacity, and they can walk away.

A: Okay, give me the big idea in plain words.

B: If you can't command people to use a platform, you design something they'll willingly adopt. The case points to four ingredients: a standard interface, local operational control, routine guidance and a cheap first step. And one honest caveat: the evidence shows what the designers intended, not whether it worked.

A: So, design for adoption, not command, and don't confuse the blueprint with the results.

B: That's it.

A: Let's start with the setting. What did the salon world look like?

B: Low digital maturity and fragmented service provision. Whatever coordination the platform got had to be something salons chose. The author calls that the defining feature of the case.

A: Quick detour, then. The concept underneath all this is a platform ecosystem. What is it?

B: It's a network of independent participants connected to a shared platform owner, who sets the interface and the governance rules. The article also uses the phrase service ecosystem. That's a network of partners, franchisees or agents who own their own capacity and can leave.

A: And how do we know what this platform actually looked like?

B: From archival documents. Design materials and functional specs, a list of connected salons, a subscription agreement, a user manual with screenshots, and archived web pages. No interviews, no usage logs, no partner feedback.

A: Wait, so nobody measured whether salons used it?

B: Not in this material. Those documents show intent and the support that was prepared. They aren't proof of success.

A: Got it. Now the principles. What's the first one?

B: Standardize the interface, not the business. Appointments moved through a sequence of statuses, like request, confirmed and completed. Scheduling and the service itself stayed with each salon, while the network could still pull operational information together.

A: That sounds like a classic architect's move.

B: It is. Agree the contract between participant and network, and leave the implementation to the participant. Think of a postal system: everyone agrees on the address format, but nobody tells you how to run your house.

A: The study had a name for that shared status layer, didn't it?

B: It called it a meso-level coordination layer. Meso just means the middle tier, between the whole network and each individual salon. The author cites research saying coordination there has to work without removing local discretion over staffing, scheduling and service delivery.

A: Next idea?

B: Keep demand and operations in one record. The design documents describe turning online engagement into booking requests inside the same system. The customer and the booking would live in one shared record.

A: Why does that matter?

B: In the author's reading, demand arrives as a request the partner can accept, not as a promise someone made on the partner's behalf. But it's a design ambition. Nothing measured it.

A: Then there's guidance. That doesn't sound like architecture.

B: That's the provocative part. The user manual covers routine things: handling a cancellation, updating a status, managing a schedule. The designers seem to have treated that guidance as a necessary step between the technical architecture and effective coordination.

A: And if you skip it?

B: The author's reading is that in a low-maturity setting, partners would improvise. And they'd do it exactly when a new system is easiest to work around.

A: What about getting partners in the door?

B: Lower the cost of the first step. Onboarding materials had structured guidance, training content and commercial terms framed to reduce initial risk. The subscription agreement set access conditions and a monthly fee model.

A: Is there a label for that stance?

B: Enabling governance. You make participation easy to start and attach support to it, instead of relying on enforcement. The article cites platform governance research for it, but gives no figures on how well it worked.

A: And what did the salons keep for themselves?

B: Staffing, scheduling and service delivery. The author adds a personal point here. Their own reading, not a finding of the study, is that a shared layer is easier to accept, and harder to misuse, when its specification says what it excludes.

A: There's one more principle, isn't there?

B: Decide how you'll know it works. It's the one the case can't illustrate, because there are no usage logs, feedback or payment records. So the advice is to decide in advance what you'd need to observe, then collect it.

A: Let's bring it into a real design. Where does this show up?

B: In any platform or franchise network that depends on partners who can walk away, like a partner or vendor network you'd design or govern. The author suggests some Monday steps, admittedly untested. Write the shared interface on one page: the objects that cross the network boundary, and their states. Then write down what the network won't standardize.

A: And the rest of the list?

B: Draft guidance for the first situations likely to break the flow, before you finalize features. Price the partner's first step in time, money and risk. And agree what you'll measure, and how, before launch.

A: So what should we watch out for?

B: The biggest trap is reading design documents as outcomes. That's treating a spec, a contract or a manual as proof that people used the system. The fix is to label every claim as intent or result.

A: What else?

B: Architecture without guidance, where you ship screens and workflows and leave routine situations to each partner. And a shared layer with no stated exclusions, which defines what it does but not what it leaves alone.

A: Is there a cost to standardizing only the interface?

B: Yes. The network gets aggregated information, not control over local operations. And choosing to enable rather than control implies weaker enforcement.

A: Let me recap. When partners can walk away, coordination becomes a matter of adoption, so you standardize the contract and leave the business local. Guidance and a cheap first step are part of the design, not extras. And this case shows intent only, so decide your measures before launch.

A: Two questions to think about. What does a meso-level coordination layer standardize, and what did it leave with each salon? And why can't this archive tell us whether the platform actually worked?
