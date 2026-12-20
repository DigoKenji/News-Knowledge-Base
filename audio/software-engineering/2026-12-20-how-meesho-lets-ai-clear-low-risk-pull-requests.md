---
type: Narration
title: How Meesho lets AI clear low-risk pull requests
description: Audio episode (about 8 minutes) on the note "How Meesho lets AI clear low-risk pull requests".
narrates: /notes/software-engineering/2026-12-20-how-meesho-lets-ai-clear-low-risk-pull-requests.md
lang: en
order: 2
est_minutes: 8
style: dialogue
---
A: {Upbeat, curious, leaning in} Today's episode is about how Meesho lets artificial intelligence, AI, clear low-risk pull requests. Meesho is an Indian e-commerce marketplace, and the article comes from OpenAI News, published on December fifteenth. Why should an architect care?

B: {Calm, confident explanation with natural pauses} Because the real question is who gets to approve a change. As AI writes more code, a change can look correct in one service and still break the services that depend on it. Reviewing only the diff misses that.

A: {Thoughtful, slowing down} So the reviewer has to look past the lines that changed. Okay. What did Meesho actually build?

B: {Warm, matter-of-fact} It's a tool called mReview. The interesting part is how they judge it. |Right.| They don't count comments. They count how many of those comments developers resolve. Principal engineer Vibin Reddy puts it plainly: "We know the developers are trusting the tool only if they're resolving the comments."

A: {Surprised, half laughing} Wait, so a comment nobody acts on is basically noise?

B: {Calm, confident explanation} Pretty much. Comments only help if someone acts on them, so resolution is a better signal of trust than volume.

A: {Curious, leaning in} Okay, so what's the core idea?

B: {Calm, confident explanation with natural pauses} The thesis is that an AI reviewer earns trust only by checking its own findings against the code, and by sending riskier changes to humans. <short pause> So auto-approval applies only to low-risk changes with every comment resolved.

A: {Warm, checking the landing} So the machine checks its own work, and people keep the risky calls.

B: {Calm} Exactly, and the details are where it gets interesting.

A: {Curious, leaning in} Okay, let's go piece by piece. Why does mReview read the code around a change?

B: {Calm, confident explanation with natural pauses} Because the hardest bugs sit outside the lines an engineer touched. That's where blast radius comes in. Quick detour: blast radius is the set of consumers, repositories or services affected when a component's interface changes. It tells you how risky a change is, and who has to be involved. |Hmm.| mReview is built around exactly that risk.

A: {Puzzled, playful} Okay, and what does it run on? I saw GPT-6.1 Sol and something called the Codex SDK.

B: {Calm, confident explanation} GPT-6.1 Sol is a large language model, the kind of AI that reads and writes text. Meesho picked it because it can reason through problems that span large amounts of code. The Codex SDK is the tooling used to drive it. Quick detour: an SDK, or software development kit, is a library that lets your own program call a product's features from code, instead of through a user interface. The article doesn't say which calls mReview makes.

A: {Curious} So "multi-agent" means several of those running at once?

B: {Calm, confident explanation} Right. That's multi-agent orchestration. Quick detour: an AI agent is a language model that decides its own steps, uses tools, and adapts to what it observes, with limited human supervision. mReview runs three specialists side by side. One looks for errors in how the code works, one for security issues, and one for changes that could slow an application down. Each one flags possible issues even when unsure, because a missed bug costs more than a false alarm.

A: {Skeptical, leaning in} Wait, if every detector flags things, won't reviewers drown in noise?

B: {Calm, explanatory} That's the key design choice. <short pause> Another agent checks each finding. It traces the change through the code that calls it, and through the services it interacts with. If it can't point to code that supports the finding, the finding is dropped. Quick detour: this is adversarial review. The second agent's job is to find the flaw in the first agent's claim, not to repeat it.

A: {Impressed} So the noise gets accepted at detection, then removed later.

B: {Warm, matter-of-fact} Exactly. Another agent merges duplicates, and only blockers and warnings reach the pull request. The article doesn't define those two levels in detail, so take them as its own terms. |Yeah.|

A: {Playful, leaning in} The article has a great example of a test that can't fail.

B: {Calm, explanatory} One pull request added product prices to an analytics report, along with a test meant to check that each price stayed matched with the right item. The test gave every item the same price. Swapping two items wouldn't change anything, so the test would pass even with the order wrong. <short pause> mReview flagged it as a blocker, and the fix landed before the change merged. Quick detour: a tautological test is one whose check cannot fail, so it passes whether the code is right or wrong.

A: {Thoughtful} And that gets worse as coding agents write more of the tests themselves.

B: {Calm, explanatory} Right. That connects to the verification tax, the growing share of engineering time spent checking AI-generated code, which can cancel out the speed you gained by generating it. It's a recent, informal term. The article's point is that tests written by agents need the same scrutiny as the code they cover.

A: {Serious, leaning in} And when does it approve without a human?

B: {Calm, confident explanation with natural pauses} Only when a pull request is rated low risk and every comment on it is resolved. Both conditions must hold. If mReview is uncertain about risk, it assigns the higher level. That's human-in-the-loop: a designated person reviews or approves the output before action is taken, and keeps responsibility for the decision.

A: {Upbeat, curious} So where does this show up in a system an architect designs?

B: {Calm, confident explanation} Anywhere an automated reviewer or scanner runs. The article's own examples are cross-service impact, where a change is locally correct but breaks a dependent service, and the test with the same price for every item. The same pattern applies to architecture governance: a review control that checks blast radius and routes uncertain changes to people is a governance mechanism, not only a tooling choice.

A: {Serious, leaning in} What should we watch out for?

B: {Calm} Three things. First, sending every detector output straight to the pull request. Those comments point at no real code, and people stop trusting the tool. The fix is a verification stage before anything is posted.

A: {Quick} Second?

B: {Calm} Test data where every input is identical, so the assertion passes for any output. <short pause> Give each case distinct data, and check that a deliberately wrong version makes the test fail.

A: {Thoughtful} And third?

B: {Calm, explanatory} Gating on one condition only. Low risk alone isn't enough, and resolved comments alone aren't enough. Default ambiguous changes to human review. |Mm-hmm.|

A: {Warm, summarizing} <long pause> Meesho's reviewer earns trust by checking its own findings against the code, and by measuring whether developers act on its comments. It reads beyond the diff, because blast radius lives in dependent services. And it auto-approves only low-risk changes with every comment resolved.

A: {Curious, inviting} Two questions for you to think about, Kenji. <short pause> What evidence would an automated finding need in your own organization before it counts? And which of your services would sit inside the blast radius of the next change you ship?
