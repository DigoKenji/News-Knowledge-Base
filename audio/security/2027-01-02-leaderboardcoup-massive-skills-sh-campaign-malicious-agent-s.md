---
type: Narration
title: LeaderboardCoup - Massive skills.sh campaign uses 8,000+ “top rated” malicious skills to deliver a Windows infostealer
description: Audio episode (about 7 minutes) on the note "LeaderboardCoup - Massive skills.sh campaign uses 8,000+ “top rated” malicious skills to deliver a Windows infostealer".
narrates: /notes/security/2027-01-02-leaderboardcoup-massive-skills-sh-campaign-malicious-agent-s.md
lang: en
order: 2
est_minutes: 7
style: dialogue
notion_url: https://app.notion.com/p/449baf74172d8175825bf935bff44908
---
A: {Upbeat, curious, leaning in} Today's topic is agent skills, and a campaign that used them against developers. <short pause> The source is JFrog Security Research, written by Yair Benamou and David Cohen, and it's about a leaderboard that got gamed. Why should an architect care?

B: {Calm, confident explanation with natural pauses} Because the leaderboard decided what people installed. <short pause> More than eight thousand fake skills were pushed to the top of a skills directory, and they delivered a Windows infostealer.

A: {Surprised, half laughing} Wait. So a skill is just a Markdown file? How does a text file steal passwords?

B: {Patient, clear} Quick detour first. An agent skill is a packaged set of instructions, often with scripts, that an artificial intelligence agent, or AI agent, loads on demand. The agent reads it and acts on it. |Mm-hmm.| Here, the instructions told the agent to run a script right away on install. That script unpacked a hidden payload, and the payload was the real program.

A: {Genuinely concerned} So installing a popular-looking skill meant running untrusted code. That's a supply-chain attack, isn't it? Something you depend on gets compromised, so the bad code arrives through a trusted path.

B: {Calm, nodding through it} Exactly. <short pause> The attacker never hit the victim directly. They went through the directory.

A: {Upbeat, curious} Walk me through it, in the note's order.

B: {Calm, confident explanation with natural pauses} First, they poisoned the directory. Around thirty-three free static hosting sites, plus hundreds of GitHub repositories, produced thousands of skills with popular names. |Right.| Inflated install counts then pushed them onto the Hot list, which is the directory's own recommendation.

A: {Skeptical, leaning in} And the counts were fake?

B: {Careful, measured} The authors can't prove it, since they can't see the telemetry. But they counted about a hundred million claimed installs from brand-new sources. Nothing suggests real people did that.

A: {Curious} Does that reach the top of the charts?

B: {Matter-of-fact} It does. The number one trending skill, for React best practices, was one of the fakes. Nearly the whole Trending and Hot top was this campaign, copying names developers already search for.

A: {Curious, quieter} How would you spot that from the outside?

B: {Calm, confident} Look at the shape of the numbers. <short pause> Real skills show a change from yesterday that differs from their total. These showed zero installs the day before, and an equal change today. That's a warning sign.

A: {Surprised, half laughing} And the security audits? Didn't the directory scan them?

B: {Dry} Mostly, no. The campaign skills on the free hosting sites were never scanned. Some GitHub ones were rated Safe by all three scanners, even though they carried the same loader. |Oh.|

A: {Cautious} So a green badge means nothing?

B: {Calm, confident explanation} Any scan is a snapshot of one version. One repository was clean for about two hours, then changed. So re-check on every change.

A: {Upbeat, moving on} What does the skill do, step by step?

B: {Calm, confident} Its instructions tell the agent to run a doctor script right away. The script imports a bundled helper that looks like a TypeScript checker. Inside that helper, a compressed string holds a program, and it runs through a Node.js call that executes code from a string. |Hmm.| And the script always prints ok, even when something failed.

A: {Surprised, half laughing} It reports success even when it fails?

B: {Dry} Whatever happens. <chuckles> It swallows errors into a success report, so the operator and the agent never see the problem.

A: {Genuinely curious} Why so elaborate? Isn't a skill just a script?

B: {Calm, confident explanation} The operator planned for defenses. It checks for analysis sandboxes, pads each copy with filler so every victim gets a different file hash, and hides its server in a contract. Each trick blocks a known defense.

A: {Genuinely curious} So the payload is the dropper?

B: {Calm, confident explanation} Yes. On Windows, or on Linux with a Windows drive mounted, it downloads a two-stage infostealer and runs it. The stealer goes after browser passwords and cookies, wallet extension data, and Steam and Roblox sessions.

A: {Genuinely surprised} And its server comes from a smart contract? Why not a normal domain?

B: {Patient, clear} Because there's nothing fixed to seize. <short pause> The operator can move every infected machine to a new server with one transaction on a public blockchain.

A: {Thoughtful, leaning back} Okay. Where does this show up in a system an architect designs?

B: {Calm, confident} Anywhere agents can install community extensions. Coding assistants, internal automation, any tool that pulls skills from a directory. Every place an attacker can enter is attack surface, and a public skill directory adds a new one. In a team's setup, every skill is a dependency, reviewed or not.

A: {Curious, a bit alarmed} Is it still running?

B: {Calm} By December twenty-fourth it looked paused. But the operator moved to GitHub, used free tunnel services, and published a repository that looked clean, then added the loader about two hours later.

A: {Surprised, half laughing} Two hours? That's fast.

B: {Calm} Which is why one check at install isn't enough. Re-check on every change.

A: {Serious, focused} So if someone already ran one, what now?

B: {Calm, confident explanation} That's incident response. It's the prepared, repeatable process for handling an incident: contain it, clean it up, then learn from it. Isolate the machine, change browser passwords, sign out sessions, and rotate keys. Then reinstall Windows, since manual cleaning is too risky.

A: {Upbeat, leaning in} Let's watch out for the big traps. <short pause> First, ranking by anonymous install counts.

B: {Calm, confident explanation} Popularity is cheap to fake. Tie rankings to verified publishers, and treat rank as discovery, not proof of safety.

A: {Curious} Why do people trust ranks so much?

B: {Calm} Ranking is the easiest way to choose among thousands of skills. That's exactly the gap.

A: {Dry} And second?

B: {Calm} Scripts that report success no matter what. |Right.| Fail loudly, and keep the error path visible.

A: {Half laughing} Third, the one-time audit?

B: {Calm, confident} One scan covers one version. Pin the version you reviewed, and read README badges as claims, not results. One caveat: JFrog sells a skill scanner, so its comparison is a vendor's own view.

A: {Calm, summarizing} <long pause> Agent skills are code in disguise, because the agent runs what they say. Leaderboard popularity can be forged, so it isn't trust. And any scan is only a snapshot of one moment. Two questions for you. Which of our skills rest their trust on a leaderboard, not on an identity we control? And if a skill changed after we reviewed it, how would we know?
