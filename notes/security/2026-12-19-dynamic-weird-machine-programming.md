---
type: Article Summary
title: Dynamic Weird Machine Programming
description: OpenAI shows a model adapting an exploit at runtime made an NGINX HTTP/2 bug reliably exploitable, so exploitability
  ratings should be revised.
resource: https://openai.com/index/dynamic-weird-machine-programming/
tags:
- security
- appsec
- ai-agent
- vulnerability-management
- threat-vulnerability-risk
- common-vulnerability-classes
- exploit-primitive
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-19T06:47:00-03:00'
sources:
- resource: https://openai.com/index/dynamic-weird-machine-programming/
  title: Dynamic Weird Machine Programming
  author: OpenAI
status: stable
source_url: https://openai.com/index/dynamic-weird-machine-programming/
source: OpenAI News
source_type: blog
published: '2026-12-15'
domain: security
subdomain: appsec
concepts:
- ai-agent
- vulnerability-management
- threat-vulnerability-risk
- common-vulnerability-classes
- exploit-primitive
selected_by: theme
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/43bbaf74172d814e86e1f9231f86b68c
---

## 🎯 Core thesis
Some vulnerabilities that defenders rated as too hard to exploit can become reliably exploitable when a model customizes the exploit against the live target, so exploitability assessments and severity scores need to change.

## 🧭 Why the author wrote it
The article starts from an NGINX HTTP/2 vulnerability that Ikotas Labs found with Codex. A conventional exploit failed on a busy live server, and the authors wanted to know which deployments could be exploited outside the lab and how reliably. If the thesis is right, a bug that looks hard to exploit may be much more dangerous than its rating suggests.

## Summary
*Note: this section has no sub-headings in the original; its paragraphs cover the summary, the Aardvark background, the impact rubric, the NGINX origin and the failure that motivated the work.*

### Dynamic weird machine programming
The article names a new technique in which a model dynamically customizes its payload and exploit steps for the current live target, for example by choosing different actions depending on heap memory contents it has just read. Against an NGINX HTTP/2 vulnerability, GPT-6 Cyber achieved code execution in every trial where a conventional exploit consistently failed. The key shift is that the attacker no longer needs one exploit that works for every configuration; a model-in-the-loop exploit adapts as it learns the target's state. The author argues this can change how realistically exploitable a bug is in the wild and therefore how urgently it should be fixed.

### Exploit portability (historic cost)
The summary contrasts today's approach with the older one. Writing a reliable exploit meant accounting for many versions of the application or library, configurations, the language runtime, the operating system, any proxies in front, and a heap layout that changes with traffic volume. Going from proof of concept to a reliable exploit could take weeks or months of expert human time, or could be impossible because modeling remote state was too complex. The article's point is that this cost is what has been protecting many vulnerabilities from being exploited.

### Aardvark, Codex Security and Daybreak
The authors explain that when they started building Aardvark nearly two years ago, they learned that finding bugs was much easier than validating them. A defender must know whether a finding is real, what an attacker can do with it and how urgently to act, so producing that evidence became the core of Aardvark. Aardvark evolved into Codex Security, which is now part of Daybreak. This lineage matters because the article's argument is about validation, not discovery.

### Impact rubric
The article gives a rough rubric: impact is approximately reliability of exploitation multiplied by the number of vulnerable systems on the internet multiplied by the importance of those systems. The first term is the one that has become hard to estimate by hand, and the authors now measure it by asking a capable model to exploit the bug, with an experienced researcher guiding it. They record how reliably the attempt succeeds, what side effects it causes, how much work the exploit takes to write and which targets it can handle. These measurements feed the prioritization of defensive work.

> 🔎 Added context: CVSS (Common Vulnerability Scoring System) is the standard 0-10 severity score that the article's recommendation to "revise CVSS scores" refers to. The article does not give the scoring details, so this note does not assume them.

### NGINX HTTP/2 vulnerability and Ikotas Labs
Ikotas Labs, a Japanese security research firm, shared an NGINX HTTP/2 vulnerability it had found using Codex, together with a working remote code execution exploit and proposed fixes. The authors wanted to understand which other deployments could be exploited outside the lab, how reliably, and what that meant for their own systems. The article notes that heap overflows are notoriously hard to make reliable for remote code execution. The reason is that the heap constantly changes as other clients send requests and objects are allocated and freed.

### The failure that motivated the work
Exploit writers usually handle environment differences by testing across targets, adapting the exploit, grooming memory, recovering addresses, inferring layouts and retrying. An exploit can become very reliable across the targets its author anticipated, and when it meets a condition outside that work, someone must investigate and build another path. The follow-on NGINX exploit hit exactly this. The HTTP/2 bug gave it a live memory reader, which it used to find its own objects and recover details from the running binary. When it met an unexpected byte in the object it planned to modify, its logic judged that continuing would crash the worker, so the script stopped. The authors could have spent a couple more days improving the heap grooming, but another path presented itself.

> ❌ **Anti-pattern — hardcoded exploit (implied by the author):** an exploit whose logic is fixed in advance, so every unexpected state halts it. **Why people do it:** a fixed plan is simple to write, test and reason about, and it works in the environment it was built for. **Consequence:** the exploit stops on any target or traffic pattern its author did not anticipate, and each new case needs more manual work. **Fix:** give the exploit a live primitive and let a model inspect the runtime state and choose the next action.

## Exploit primitives and (very) weird machines
The article places its work in the history of exploit development. Exploit writers have spent decades making the process of attacking a program more systematic, and the authors want to show how far that systematic approach now reaches.

### Exploit primitive
An exploit primitive is an unintended operation that a vulnerability lets an attacker perform. It might let you read a piece of memory, write a chosen value, disclose an address, call a function or manipulate an object's lifetime. Different bugs can produce the same primitive, and one primitive can often be turned into another. Exploit development is the work of building useful capabilities from whatever control the target gives you, then combining them into a program. The vocabulary matters because it lets a team reason about what a bug can do independently of the specific bug.

> 🔎 Added context: "Primitive" here is the article's term for a building block of control over the target's behavior, not a data type.

### Turning bugs into primitives (gera 2002, jp 2003)
The article credits gera's 2002 paper "About Exploits Writing" with describing the process as "Turning bugs into primitives" and "Turning primitives into exploits." The following year, jp's work on heap exploitation showed how a constrained write could produce information leaks, and those leaks could reveal the remote process's layout. The exploit could then learn where things were while it ran. The article notes that this mattered more as modern mitigations such as Address Space Layout Randomization (ASLR) made fixed addresses unreliable.

> 🔎 Added context: ASLR randomizes where a program's code and data sit in memory each run, so an exploit cannot assume fixed addresses. The article describes the effect but does not explain the mechanism in detail.

### Weird machine
The article uses the research term "weird machine" for the idea that a vulnerable program exposes unintended computational machinery. The primitives are the useful operations that this machinery offers, and the exploit is the program that combines them. The authors then ask the key question of the section: given working primitives and feedback from the live target, can a reasoning model find another path where a more static plan fails? This framing turns exploitation into a search problem over an unintended instruction set.

## "Programming" the live target
Models are already useful across offensive security, from planning and reverse engineering to exploit development. The new question is whether a model can reason about the target while the exploit is running, and whether that addresses the NGINX reliability problem.

### Dynamic weird machine programming
The authors rebuilt the exploit from the ground up. Instead of relying on a fixed grooming plan and fixed exploit logic, they let GPT-6 Cyber decide what to inspect, interpret the results and choose the next action. They also gave it the NGINX source code, so it could connect the bytes returned by the live reader to the objects and code that use them. The article names this approach "dynamic weird machine programming." The key idea is that the model programs the weird machine using live feedback instead of a script written in advance.

### Model-in-the-loop exploit
In a model-in-the-loop exploit, the model sits inside the exploit's execution loop and makes runtime decisions. The article describes it as a way to keep the exploit's reasoning active while the attack runs. This is different from using a model only during development. The practical consequence is that the exploit can route around a state the author did not foresee, instead of stopping at it.

### Live memory reader
The NGINX HTTP/2 bug gave the exploit a live memory reader. The exploit used it to identify its own objects in the server's heap and to recover details from the running binary. The article's point is that the reader is a primitive that stays useful during the attack, and the model can use its output to decide what to do next. Without a live reader, the model would have nothing current to reason about.

### Rocky Linux results under heavy load
On the authors' Rocky Linux test server under heavy load, the hardcoded exploit stopped in every run they observed. An agentic exploit for the same vulnerability, using GPT-6 Cyber, reached code execution in every run under the same conditions. The model did not know in advance that the target was Rocky Linux. The article notes that a real remote attacker usually has to infer the operating system and NGINX build from what the service reveals, and that even knowing both leaves the heap state dependent on live traffic and network conditions.

Using the live reader and the local copy of the NGINX source, the model found another usable object, checked its assumptions against the running process, and directed the engine to complete the exploit on the fly. The authors also report that the vulnerability can yield both information disclosure and remote code execution on machines with and without AVX-512 support, and that the model can determine AVX-512 support at runtime.

> 🔎 Added context: AVX-512 is an x86 vector instruction set extension. The article does not explain why AVX-512 support changes the exploit path, so this note does not assume a reason.

### The exploit keeps working itself out
The authors summarize the change in one line: skilled exploit writers used to work out the exploit and then run it, and now the exploit can keep working itself out while it runs. No "final version" of the exploit ever needs to exist. The exploit is adaptable to live versions of the vulnerable target. The article shows this with a diagram-like caption: both clients use the same HTTP/2 bug and live memory reader, but the model-driven exploit chooses at runtime how to proceed given the disclosed heap state.

## The frontier is composition
The article argues that the same pattern shows up in web hacking with LLMs, and the example is about combining small flaws.

### Chaining small flaws
Consider an application where anyone can register an ordinary user account. A reporting feature has a SQL injection bug that gives logged-in users a limited read of the application's database. Elsewhere, the account recovery service stores redeemable password reset tokens in that same database. A model can connect these pieces: create an account to reach the reporting feature, request a password reset for an administrator, use the reporting bug to retrieve that token and redeem it through the normal recovery flow. The authors' conclusion is that models are very good at looking at a whole application and combining tiny mistakes into a serious compromise. Neither flaw is critical on its own, which is why the chain is easy to miss in a per-bug review.

> 🔎 Added context: SQL injection means user input is interpreted as part of a database query. The article uses this example without describing the mechanism, so the note keeps the example at the level the author gives.

## Helping address the vulnerability
The article describes what the authors did with the NGINX finding, beyond measuring it.

### Coordinated disclosure
The authors helped connect Ikotas Labs with F5 and NGINX's security response team, and shared their independent assessment of the vulnerability's impact. This is the standard pattern of passing a finding to the people who can fix it, with the independent impact estimate attached. The article's own assessment is therefore part of the disclosure, not a separate research output.

### CVE-2026-123007 and the fixes
The issue is tracked as CVE-2026-123007. F5 released fixes for NGINX Open Source in versions 1.31.9 and 1.30.7. The article's instruction to operators is to upgrade to the appropriate fixed release, which for most readers means checking which branch their deployment is on.

## What we're doing and what defenders can do
The closing section describes the defensive work the authors are doing and the advice they give.

### Linux kernel work
The authors describe using their best models and substantial compute to find vulnerabilities in widely used open-source software, test their exploitability and help maintainers fix them. They want defenders to have time to patch before comparable capabilities become widely available. Where possible, they aim to share their assessment of how exploitable the bugs are in practice. They are also improving their models' ability to find and patch vulnerabilities, write secure code and make larger changes that harden existing code.

### Patch the Planet
Through Patch the Planet, the authors help open-source maintainers validate findings, develop and test patches and coordinate disclosure. This is a service to maintainers rather than a product for defenders. The article presents it as one of the ways the authors put their validation work to use.

### Shirudo as a temporary safeguard
When a patch takes time to deploy, defenders can use Shirudo, an open-source runtime the authors released with Cisco. Its purpose is to test whether a temporary safeguard blocks an exploit without disrupting legitimate traffic. This gives a team a way to reduce exposure while a fixed release is rolled out, and a way to check that the safeguard does not break real users.

### Memory-safe rewriting as the structural fix
The article states that the best way to avoid complicated heap overflows is to have fewer of them. In many cases, full-scale proactive rewriting of risky legacy code in a memory-safe language is the best solution. The authors say they continue to invest in research on this, along with research into better patching and more secure code generation, to help defenders get ahead of the problem.

## Conclusion
The conclusion pulls the argument together around how to measure exploitability.

### Exploit portability
Exploit writers already use LLMs to find vulnerabilities and develop exploits. Keeping the model involved at runtime changes a familiar question. Traditionally, the question "which versions does this work against?" meant porting the exploit to different releases and configurations, measuring reliability, and repeating the work for each new target. With a runtime model, some of that porting work moves into the exploit itself. The model can inspect an unfamiliar target, combine the primitives it finds and develop a path its author did not prepare in advance. The authors say they are still exploring how much of the porting the exploit can do while it runs.

### Measuring exploitability with the same capabilities
For defenders, the gap between "vulnerable" and "reliably exploitable" has always bought time, and models shrink that gap. Defenders should therefore measure exploitability with the same capabilities attackers can use. The article recommends putting a model to work on the bug in realistic test environments, with expert guidance where needed. Teams should record what it achieves, how reliably it succeeds, which deployments it can handle and how much time and human help it takes. They should then combine that evidence with the number and importance of exposed systems to decide what to fix first. The closing line is that securing software with models requires more than finding bugs; teams must use models to learn what their bugs can actually do.

## 🧠 Mental models
### Impact as a product of three terms
**The model:** The article's rubric treats impact as approximately reliability of exploitation times the number of vulnerable systems times the importance of those systems. A bug is only as serious as the product of these terms, so a bug with low reliability can still be serious if it reaches many important systems.
**How to apply it:** When triaging, estimate each term separately and ask which one changes most if a model can improve the first term.

### Primitives are the units of exploitation
**The model:** A vulnerability gives an attacker a few primitives, such as a read, a write, an address disclosure or a call. An exploit is a program that combines primitives, and one primitive can often be turned into another.
**How to apply it:** When assessing a bug, list the primitives it actually gives you, and then ask what combinations of them are possible.

### The exploit keeps working while it runs
**The model:** Instead of a finished artifact, the exploit becomes a runtime process that inspects the target and chooses its next action, using live feedback from a primitive such as a memory reader.
**How to apply it:** When you see a fixed exploit fail, ask whether a live primitive could let the attack adapt instead of stopping.

### Composition beats isolated severity
**The model:** Small flaws that look harmless on their own can be chained into a serious compromise, as in the reset-token example, where a SQL injection read combined with a password reset flow.
**How to apply it:** Review flaws in the context of the whole application's flows, not one at a time.

## 🔑 Key takeaways
- A model that adapts an exploit to the live target can make a hard-to-exploit NGINX HTTP/2 vulnerability reliably exploitable, reaching code execution in every trial where a conventional exploit failed.
- Exploitability has been protecting many vulnerabilities; the authors say that cost can shrink as models take on the porting work that used to take weeks or months of expert time.
- Impact is approximately reliability of exploitation times the number of vulnerable systems times their importance, so the first term needs measurement, not assumption.
- A live primitive, such as a memory reader, lets the model choose its next step from current target state instead of a plan written in advance.
- Models can chain small flaws, such as a SQL injection read and a password reset token store, into a serious compromise that per-bug review may miss.
- Defenders should put AI-assisted testing into vulnerability triage, record reliability and deployment coverage, and revise CVSS scores where the evidence supports higher exploitability.
- Temporary safeguards such as Shirudo can block an exploit while a patch rolls out, but the structural fix the authors recommend is to reduce risky code, including by rewriting it in a memory-safe language.

## 🏛️ For Kenji
This is your interpretation, not the author's. For an architect, the practical lesson is that exploitability should be a measured input to prioritization, not a fixed property assigned once when a bug is rated. A useful question it raises: which of your highest-impact systems would be most affected if exploitation becomes cheap, and do your triage records capture the reliability and exposure evidence needed to reprioritize them quickly?

## 📚 Reading plan
### From the article
The extracted text carries no link targets for these references, so none is written as a link.
- Ikotas Labs (NGINX HTTP/2 research) — the original finding, and the source of the exploit the article rebuilds.
- About Exploits Writing (gera, 2002) — the origin of the "bugs into primitives, primitives into exploits" framing.
- Heap exploitation work (jp, 2003) — how a constrained write produces an information leak that reveals layout.
- Weird-machine research — the theoretical frame the article builds on.
- Linux kernel work — the authors' own large-scale vulnerability and exploitability program.
- Patch the Planet — the maintainer-facing validation and disclosure effort.
- Shirudo (with Cisco) — the open-source runtime for testing temporary safeguards.
- Daybreak plugin and Daybreak Trusted Access — the tooling the article offers for scanning, investigating and testing fixes.
### To go further
- Heap grooming and heap layout behavior — why heap overflows are hard to make reliable, which the article takes as its starting point.
- CVSS scoring and exploitability metrics — how severity is rated, and where exploitability evidence fits in.
- Address Space Layout Randomization (ASLR) — the mitigation that makes information leaks valuable to attackers.

## 🔗 Concepts
- [AI agent](/concepts/ai-ml/ai-agent.md)
- [Vulnerability management](/concepts/security/vulnerability-management.md)
- [Threat, vulnerability and risk](/concepts/security/threat-vulnerability-risk.md)
- [Common vulnerability classes](/concepts/security/common-vulnerability-classes.md)
- [Exploit primitive](/concepts/security/exploit-primitive.md)
