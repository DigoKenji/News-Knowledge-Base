---
type: Narration
title: All Tech Debt is NOT Created Equal
description: Audio episode (about 7 minutes) on the note "All Tech Debt is NOT Created Equal".
narrates: /notes/software-engineering/2026-12-27-all-tech-debt-is-not-created-equal.md
lang: en
order: 2
est_minutes: 7
style: dialogue
notion_url: https://app.notion.com/p/443baf74172d812aae52e7e17539b32e
---
A: {Upbeat, curious, leaning in} Today's episode is "All Tech Debt is NOT Created Equal," an InfoQ talk by Joy Ebertz. Why should an architect care? Because every system you design carries debt, and someone has to decide what gets paid first.

B: {Calm, confident explanation with natural pauses} The talk's claim is that you shouldn't rank debt by how much it annoys engineers. Rank it by turning its costs into business terms, so it can be weighed against product features.

A: {Skeptical, half smiling} Engineers won't love that. <short pause> Isn't fixing the code the responsible choice?

B: {Warm, patient} Usually it feels that way. Ebertz describes a career arc many of us recognize: ship a lot early, then swing toward wanting everything perfect. |Mm-hmm.| But the business has to survive first.

A: {Curious} What's the big idea, then?

B: {Calm, explaining slowly} Technical debt is the future cost of choosing a quick fix now instead of a better one. Like financial debt, it charges interest, which is extra effort on every later change, until someone refactors it away. The thesis: <short pause> price that interest, then compare it with everything else.

A: {Checking, quietly} So debt gets the same business case as a feature.

B: {Brisk, agreeing} Yes. |Right.| Six questions get you there.

A: {Focused, leaning in} Walk me through them.

B: {Patient} First, the cost of doing nothing, on three axes. Breadth: is it a few developers, or nearly everyone? Depth: how bad is it for each person? Cascading: does it spread? A big customer leaves, and talks five others into leaving too.

A: {Sharp, half laughing} <chuckles> So one login bug can cost you five customers. <short pause> What about security?

B: {Calm} Security is the ticking time bomb. Most patches are small, and the talk says "yes, you should just do it." The gnarly ones need judgment about how likely the hit is, and how bad it would be. That's part of vulnerability management: the ongoing program of finding holes, ranking them by severity and exposure, fixing them, and checking the result.

A: {Thoughtful} Second question: the cost of fixing it.

B: {Calm} People forget the bigger parts. There's opportunity cost, the features you didn't build. There's training, when everyone learns a new framework. And there's running both systems, which the speaker says means paying "twice as much."

A: {Wincing} Twice. Please tell me there's a story.

B: {Wry, relaxed} There is. An authorization switchover looked ready. Then the team ran shadow testing, which means feeding the new system a copy of live traffic while the old one still controls the real outcomes. |Oh.| They discovered a feature they'd completely forgotten. The mirror caught it before customers did.

A: {Skeptical, playful} Third: do we need the right fix? Isn't that the professional choice?

B: {Calm} Often it's the expensive one. The talk says "sometimes you can get 80% of what you want for a really small fix." A nightly job could drop the test database, instead of cleaning up after every test. One four-week feature could have been an hour of hardcoding, limited to one space.

A: {Curious} Fourth: is now the right time?

B: {Patient} Check the trends. Is the system improving on its own? If a bad pattern is spreading, the longer you wait, the more copies appear, and the switch gets harder. But if the pain will fade, waiting can win. Tools matter too. The speaker now does some tasks with artificial intelligence, AI, that "would have been really hard and annoying" before. |Right.|

A: {Wry} Fifth: will we reach the finish line?

B: {Amused, weary} One PHP codebase got models that were thousands of lines long. The team added actions, then a framework team added "new actions," then "new, new actions." The migrations never finished, so all three survive. Ebertz's verdict: several generations side by side is a giant mess.

A: {Incredulous} Three versions of one idea, all alive?

B: {Calm} Yes. A reseller feature that synced data between Salesforce and an internal system reversed direction, then stalled three-quarters of the way through, when its developers were reassigned. The code still flows data both ways. The advice: keep the original direction and make small changes.

A: {Skeptical} Sixth: will it actually make things better?

B: {Patient} Original decisions weighed pros and cons. Over time, teams fixate on the cons, and the replacement fixes some while forgetting the pros. Take identity and access management, IAM, the systems that manage identities and control what each can access. One team swapped in a third-party authentication service. At first the pros outweighed the cons. Then vendor bugs piled up, and some customers kept their legacy single sign-on, SSO, so the team still ran its own. |Mm-hmm.|

A: {Thoughtful} So the checkpoints matter.

B: {Calm} Right. Ask whether the project is still worth continuing, or should be shut down. People are always a little scared to shut down something they've advocated for.

A: {Curious, leaning in} How do you get leadership to fund this?

B: {Calm, confident} Split the costs in two. Current cost is the ongoing cost of the problem. Future cost is the fixed cost of the fix, plus maintaining it. The speaker says a project is "a non-starter if your incremental future cost is bigger than your incremental current cost."

A: {Amused} Give me a number.

B: {Calm} A security patch: the chance of exploitation is "very small, 5%." Expected cost is probability times impact. The fix is small, so it's "probably worth doing for most people."

A: {Curious} And AI? Doesn't it just make slop faster?

B: {Calm, explaining} The talk says AI is magnifying problems we already had. Vibe coding, prompting an AI, accepting its output, and judging success by whether it seems to work, without formal specs or tests, is fine for a walled-in internal tool. <short pause> It's risky for migrations, security, and hard-to-reverse changes.

A: {Skeptical} So do we care?

B: {Calm} The speaker's answer: "It depends. We care if it's creating slop in those big ways." Small, easy-to-clean-up slop is fine.

A: {Blunt} What's the trap to avoid?

B: {Patient} Arguing from seniority. Leadership hears "I'm senior, trust me," and the project gets refused. Translate the problem into comparable costs instead.

A: {Warm, summarizing} So: debt matters, and it should be priced in business terms, like any feature. Six questions give you the structure, from the cost of doing nothing to whether the project will really help. And AI amplifies existing debt, so focus your worry on the high-stakes areas.

A: {Warm, inviting} <long pause> Two questions to chew on. <short pause> Which unfinished migration in your systems would you stop, finish, or shrink? And where would you accept AI slop, and where wouldn't you?
