---
type: Narration
title: Dynamic Weird Machine Programming
description: Audio episode (about 7 minutes) on the note "Dynamic Weird Machine Programming".
narrates: /notes/security/2026-12-19-dynamic-weird-machine-programming.md
lang: en
order: 2
est_minutes: 7
style: dialogue
notion_url: https://app.notion.com/p/43bbaf74172d814e86e1f9231f86b68c
---
A: {Upbeat, curious, leaning in} Today's topic is from OpenAI, titled "Dynamic Weird Machine Programming," published on December fifteenth. Why should an architect care? <short pause> Because it argues that a bug you rated as hard to exploit might be much easier to exploit than you think.

B: {Calm, confident explanation with natural pauses} That's the core claim. Some vulnerabilities were rated too hard to exploit. The article shows that a model customizing an exploit against the live target can make one of them reliably exploitable. So the way we score exploitability and severity may need to change.

A: {Skeptical, half smiling} Isn't that mostly an attacker's story? <short pause>

B: {Serious, measured} Partly. But exploitability is an input to your priorities. |Mm-hmm.| If that input is wrong, your whole queue is wrong.

A: {Thoughtful} Okay. Give me the thesis in plain words.

B: {Calm, confident explanation with natural pauses} For years, building a reliable exploit took serious expert work. You had to account for many versions, configurations, the language runtime, the operating system, any proxies in front, and a heap layout that shifts with traffic. That could take weeks or months, or be impossible. That cost has quietly protected many bugs. The article's point is that models are shrinking it.

A: {Restating, checking it landed} So the expense was the shield, and models are wearing it down. <short pause> Right?

B: {Confident} Right. That's the whole argument.

A: {Curious, leaning in} Okay, walk me through it, starting with the bug itself.

B: {Calm} The work builds on an NGINX HTTP/2 vulnerability that Ikotas Labs, a Japanese security firm, found using Codex. They shared a working remote code execution exploit. But a conventional exploit failed on a busy live server. <short pause> Heap overflows are notoriously hard to make reliable remotely, because the heap keeps changing as other clients send requests and objects get allocated and freed.

A: {Puzzled} Quick detour: what's a heap? <short pause>

B: {Calm, confident explanation with natural pauses} It's the memory a program uses for objects whose size and lifetime are decided at runtime. Many clients share it, so its layout is never fixed. A heap overflow writes past one object into its neighbors. Getting that right remotely is like aiming at a target that keeps moving.

A: {Interested} The note calls the failed attempt a hardcoded exploit. What was hardcoded?

B: {Serious} Its logic was fixed in advance. The follow-on exploit used a live memory reader to find its own objects. Then it hit an unexpected byte in the object it planned to modify. Its logic judged that continuing would crash the worker, so the script stopped. |Oh.| That's the anti-pattern: every unexpected state halts it.

A: {Half laughing} So it was a perfectly good plan that just couldn't adapt. <laugh>

B: {Calm} Exactly. Every surprise becomes a dead end.

A: {Curious} Now, two terms I'd want defined. Exploit primitive, and weird machine.

B: {Calm, confident explanation with natural pauses} An exploit primitive is an unintended operation a bug gives an attacker. Read memory, write a value, disclose an address, call a function. Different bugs can produce the same primitive. A weird machine is the idea that a vulnerable program exposes unintended computing machinery. The primitives are the useful operations that machinery offers, and the exploit is the program that combines them.

A: {Thoughtful} So exploitation becomes a search problem.

B: {Confident} That's the framing. Given working primitives and live feedback, can a reasoning model find another path where a static plan fails? The article also notes that address randomization, ASLR, makes fixed addresses unreliable, so leaking an address mid-attack became more valuable. |Right.|

A: {Upbeat, leaning in} So what did they actually change?

B: {Calm, confident explanation with natural pauses} They rebuilt the exploit. Instead of a fixed plan, the model decides what to inspect, interprets the results and picks the next action. They also gave it the NGINX source code, so it could connect the bytes from the live reader to the objects that use them. The article calls this dynamic weird machine programming. The model programs the weird machine from live feedback, instead of from a script written in advance.

A: {Surprised} And the live reader is what makes that possible.

B: {Calm} Yes. Without a live reader, the model has nothing current to reason about.

A: {Curious} Did it hold up under pressure? <short pause>

B: {Calm, confident explanation with natural pauses} On the authors' Rocky Linux test server under heavy load, the hardcoded exploit stopped in every run they observed. The agentic exploit, using GPT-6 Cyber, reached code execution in every run under the same conditions. The model didn't know in advance that the target was Rocky Linux. A real attacker usually has to infer the operating system and NGINX build from what the service reveals, and the heap still depends on live traffic.

A: {Genuinely impressed} Every run. <short pause> That's a strong result, though it's one test environment.

B: {Calm} Fair. The article reports it, and doesn't generalize it further.

A: {Thoughtful} The article also argues this pattern shows up in web apps. How?

B: {Calm, confident explanation with natural pauses} Imagine anyone can register an ordinary account. A reporting feature has a SQL injection bug, which means user input gets treated as part of a database query, and it gives logged-in users a limited read of the database. Separately, password reset tokens sit in that same database. A model can chain them: register, request a reset for an administrator, read that token through the reporting bug, and redeem it. Neither flaw is critical alone, which is exactly why per-bug review misses the chain.

A: {Hmm, reflective} So composition beats isolated severity.

B: {Confident} That's the mental model in one line.

A: {Calm, leaning back} Let's get practical. Where does this show up in a system you design?

B: {Calm, confident explanation with natural pauses} Mostly in triage. Exploitability should be a measured input, not a fixed property assigned once when a bug is rated. The article's rough rubric is that impact is about reliability of exploitation, times the number of vulnerable systems, times their importance. The first term used to be hard to estimate by hand. The authors now measure it by asking a capable model to exploit the bug, with an experienced researcher guiding it, and recording the success rate, side effects, effort and which targets it can handle.

A: {Skeptical} And the defenses? Patching is the obvious answer.

B: {Calm} It is the fix. The NGINX issue is tracked as CVE-2026-123007, and F5 released fixes in versions one point three one point nine and one point three zero point seven. For a patch that takes time to roll out, Shirudo, an open-source runtime released with Cisco, can test whether a temporary safeguard blocks the exploit without disrupting legitimate traffic. |Yeah.|

A: {Half laughing} So a stopgap buys time.

B: {Serious} Right. The structural fix is having fewer heap overflows. The article says full-scale rewriting of risky legacy code in a memory-safe language is often the best solution.

A: {Thoughtful} Watch out for treating the stopgap as the fix. <short pause> And, the scoring. The article recommends revising CVSS scores, the standard zero-to-ten severity rating, where the evidence supports higher exploitability.

B: {Calm} Yes. The article doesn't give the scoring details, so don't assume them. But the direction is clear.

<long pause>

A: {Calm, summing up} Here's the recap. A model that adapts an exploit to the live target can turn a bug that looked hard into a reliable one. Exploitability has been protecting many vulnerabilities, and that cost is shrinking. So measure exploitability with the same capabilities attackers can use, and record reliability and exposure, not just the score.

A: {Reflective} Two questions to think about. <short pause> Which of your highest-impact systems would be hit hardest if exploitation became cheap? And do your triage records capture the reliability and exposure evidence you'd need to reprioritize them quickly?
