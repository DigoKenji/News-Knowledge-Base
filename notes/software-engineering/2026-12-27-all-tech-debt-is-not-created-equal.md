---
type: Article Summary
title: All Tech Debt is NOT Created Equal
description: Tech debt should be prioritized by translating its current and future costs into comparable business terms,
  not by engineering purity.
resource: https://www.infoq.com/presentations/prioritizing-technical-debt-business-case/
tags:
- software-engineering
- design
- technical-debt
- vulnerability-management
- identity-access-management
- shadow-testing
- vibe-coding
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-27T06:47:00-03:00'
sources:
- resource: https://www.infoq.com/presentations/prioritizing-technical-debt-business-case/
  title: All Tech Debt is NOT Created Equal
  author: Joy Ebertz
status: stable
source_url: https://www.infoq.com/presentations/prioritizing-technical-debt-business-case/
source: InfoQ
source_type: blog
published: '2026-12-25'
domain: software-engineering
subdomain: design
concepts:
- technical-debt
- vulnerability-management
- identity-access-management
- shadow-testing
- vibe-coding
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/443baf74172d812aae52e7e17539b32e
---

# All Tech Debt is NOT Created Equal

## 🎯 Core thesis
Tech debt should be prioritized by asking six questions and translating the current and future costs of each option into comparable business terms, so it can be weighed fairly against product features.

## 🧭 Why the author wrote it
Ebertz starts from a pattern many engineers recognize: early on they ship a lot, then swing into wanting everything perfect, even though the business has to survive first. AI now makes it faster to produce code, including more low-quality code, so debt builds faster than before. If the thesis is right, tech debt work can be argued for and against on the same terms as product work, instead of on how strongly an engineer feels about it.

## Transcript
The speaker introduces the background: a backend engineer who has worked on microservices, domain-driven design, authentication and authorization, REST API design, and configuration and feature-flagging systems, at companies ranging from a four-person startup to Microsoft. The speaker is currently at Imprint and also writes a blog on Medium covering running, careers, technical and diversity topics. This background explains where the later examples come from.

## Outline
The talk runs in four parts: why tech debt matters now, the six questions for prioritizing it, how to reframe those questions as a business case, and the speaker's current thinking on AI. The outline is the speaker's own plan, and the talk follows it closely.

## Why Do We Care (About Tech Debt Prioritization)?
The speaker describes a common career arc. Engineers start out writing a lot of code and getting it out, then hit a failure, and then sometimes become perfectionists who want everything exactly right. The speaker's point is that the company has to keep running, so the cost of perfection can be fatal: "It's useless to have the absolutely perfect codebase if your company goes under."

> ❌ **Anti-pattern — Perfectionism:** Insisting that every part of the codebase be cleaned up to an ideal standard. **Why people do it:** A painful failure pushes them to make sure it never happens again. **Consequence:** The business can run out of time and money before the code is ever good enough. **Fix:** Weigh each piece of debt against what it costs the business, and fix the expensive parts first.

The speaker then ties this to AI. A joke about a "spaghetti wizard" illustrates that AI can produce code faster than ever. The speaker says some of that code is decent, but "it's definitely also producing more slop faster than ever," so the rate of tech debt build-up is higher than before, and the speaker calls for thinking about it going forward.

## The Six Questions
The speaker presents six questions for deciding whether and how to pay down a piece of tech debt. Two cover the cost of doing nothing and the cost of fixing it, and the other four cover how to fix it, when, whether it can finish, and whether it will help. The speaker does not number the questions in the talk; they are given here in the order the talk presents them.

#### Technical debt
Within the talk, technical debt is any change that makes the code worse, which the speaker groups with "slop" in the AI discussion. It is treated as a cost that accumulates over time and can be prioritized against other work. The speaker does not give a formal definition; the framing used throughout is the cost of living with it.

### 1. What is the cost if we don't do anything?
The speaker starts with the cost of inaction, which people tend to remember first. Costs include pain for individual developers, annoyance for users, bottom-line costs (for example, storing data in something expensive that grows as data grows), and "ticking time bombs."

To size the cost of inaction, the speaker uses three axes. **Breadth** asks whether the problem affects a few developers or nearly everyone. **Depth** asks how severe it is for each affected person, for example, a user who cannot log in at all. **Cascading** asks whether the problem spreads further: a large customer who churns might lead them to persuade five other customers to leave. On the developer side, a frustrated engineer may quit, which adds the cost of hiring a replacement on top of the original problem.

Ticking time bombs are of two kinds. Capacity problems are usually visible in advance through a graph or warning, which gives time to clean up, but there is a period where the team questions how much buffer it really needs. Security problems usually mean patching systems. The speaker says most of these are small enough that "yes, you should just do it," but gnarly ones force a judgment about how likely the problem is to be hit in a path that matters and how bad it would be if it were.

#### Vulnerability management
The speaker's security example, given later in the business case section, applies this reasoning to a patch. The speaker notes that vulnerabilities are typically weighed by how likely they are to be hit and how severe the result would be, which is the same two-axis judgment as the time bomb above.

### 2. The cost of fixing it
The speaker says people forget this side more often. The first cost is **opportunity cost**: the product features you did not build because you were doing this, which PMs usually remind the team about. There is also opportunity cost between tech debt projects. A new framework or standard may need **training** for every engineer, and the speaker notes that some companies are now running AI courses for this reason. A switch to a new system often means **running both systems** for a period, which the speaker says means paying "twice as much" for that time.

The speaker shares a story of an authorization switchover. The new system was set up and the team believed it was ready. When they began mirroring traffic, they found they had completely forgotten a feature. It was caught because the traffic was mirrored, and nobody was actually seeing the problem yet, but the team then had extra work they had not planned for. The speaker says this is more likely when the old system is complex or gnarly, which is often exactly what teams want to rewrite.

> ❌ **Anti-pattern — Assuming the new system is perfect at launch:** Planning the switchover as if the replacement will work immediately. **Why people do it:** The new system is designed to be better and is expected to be complete. **Consequence:** Forgotten features and bugs surface late, and the old system must keep running. **Fix:** Mirror real traffic before cutover and budget time for the surprises an old, complex system is likely to hide.

### 3. Do we need to fix it the right way?
The speaker contrasts this with the instinct, typical of mid-career developers, to always fix things properly. The speaker says the right way is not always the best. Often you can get most of the value for a much smaller fix, and the work is to think creatively about shortcuts. Examples given: instead of making every integration test fully clean up after itself, a nightly cron job could drop the test database; instead of building a full tool, support staff could correct values by hand each time someone calls in; a small amount of hardcoding might be enough; or restarting the server at least once a month might be fine. The speaker says these do not work in every case, but sometimes they do. The speaker says "sometimes you can get 80% of what you want for a really small fix."

The speaker gives one concrete case. A product feature looked like about four weeks of work. The speaker realized a hardcoded version could be done in about an hour and would cover the same need, limited to one space, with about an hour of cleanup later. The team did not take the shortcut, because they expected to need this capability going forward, but the speaker says it was worth considering. The question to ask is whether a shortcut could fill the use case.

> ❌ **Anti-pattern — Always doing the full fix:** Assuming the proper solution is the only acceptable one. **Why people do it:** Engineers want to fix things properly, and a proper fix feels like the responsible choice. **Consequence:** A large, slow project is taken on where a small one would have met the need. **Fix:** Before committing, look for the shortcut that gives most of the result for a fraction of the cost, and compare it with the full fix.

### 4. Is now the right time?
Timing depends on several trends. First, is the system getting worse, or improving on its own? If others are already fixing it, or it will be better in a few months, waiting may be enough. Second, is working in the area getting harder or easier? The speaker's example is setting a new pattern: the longer you wait, the more instances of the bad pattern appear, so the switch gets harder. The reverse also holds: if people are already moving to the right approach, momentum makes cleanup easier later.

Third, is the pain going to grow, or to fade? The speaker gives the example of a legacy feature that will be the only one built in the system for five years. Even if the pain is high now, it may not be worth fixing if nobody will touch the code again. Last, the speaker suggests watching for new tools that make the work easier. AI is the example: some tasks the speaker now does with AI "would have been really hard and annoying" before, so waiting may be the better choice.

> ❌ **Anti-pattern — Waiting while the bad pattern spreads:** Leaving a new pattern for later when the old one is still being copied. **Why people do it:** The cost of changing it now is visible, while the cost of more instances later is not. **Consequence:** The switch covers more code and becomes harder. **Fix:** Decide whether the pattern is still spreading; if it is, change it early, and if it is fading, consider waiting.

### 5. Will we be able to get the project to the finish line?
The speaker asks whether a project can be completed and, if not, whether the codebase will be in a better place when it stops. The speaker tells two stories.

The first is a PHP codebase. It began with controllers, Smarty templates, and models, but the models grew to "thousands of lines long each" because logic was put into them. A team added actions, which were meant to solve this. A framework team then added "new actions" and later "new, new actions," and the speaker is "fairly confident" all three are still in the codebase, because the migrations never finished. Later the team planned commands, views, services, and resolvers, which the speaker describes as the same concepts with slightly different edges. The speaker does not say any version was worse than the last; the problem was that nothing was fully migrated. "The end state with five of these is a giant mess."

The second is a reseller feature that had to keep data in sync between Salesforce and an internal system. The speaker's team wanted to reverse the direction of the data flow and expected it to be better. The migration was done in incremental releases that kept the system working throughout, but when the team was about "three-quarters of the way done," all the developers on it were moved to other projects. The speaker believes the codebase still flows data in both directions and is more confusing than before. In hindsight, the speaker suggests the team should have kept the original direction and made a few small changes to strengthen it.

> ❌ **Anti-pattern — Layering a new framework on an unmigrated one:** Adding a new abstraction without moving existing code to it. **Why people do it:** The new approach looks better, and migrating everything is slow. **Consequence:** Old, new and newer versions all survive, and the codebase becomes a "giant mess." **Fix:** Commit to moving everything, or do not introduce the new layer.

> ❌ **Anti-pattern — Abandoning a half-finished migration:** Stopping a migration partway, so two directions coexist. **Why people do it:** Team members are reassigned, or the project loses priority. **Consequence:** The codebase becomes more confusing than before the project started. **Fix:** Plan for the migration to finish, or pick a smaller change that does not require a reversal.

### 6. Will a project actually make it better?
Even a finishable project may not improve things. The speaker says original decisions weighed pros and cons, but over time teams focus on the cons, and a new solution is sold as fixing all of them while forgetting the pros that justified the old design.

The speaker gives an organizational example. The company moved from vertical teams (frontend, backend, and infrastructure in one full-stack team) to horizontal teams, and the manager then considered switching back. The speaker questioned whether the team had thought it through, since "a year ago, we said the opposite thing, and switching back and forth is probably the worst solution here." The restructure was not carried out, though the speaker is unsure whether the comments changed the outcome.

The speaker's authentication example is more mixed. The team replaced its authentication with a third-party service. At the start the pros "outweighed the cons." Later the speaker was "not convinced it was worth the effort." The vendor had not fully tested some systems, because the company was "one of the biggest customers for that vendor at that point," so the team hit bugs more often than they would have liked. The vendor's model also required a separate tenant for each organization, which meant storing extra information locally, so less could be moved to the vendor. Some customers would not change their legacy single sign-on (SSO) setups, so the team still had to support its own SSO alongside the new provider. The speaker says the team should have stopped at several points to ask whether, given what they now knew, the project was still worth continuing or should be shut down. The speaker also notes that people are "always a little scared to shut down something we've been advocating for."

#### Identity and access management
This concept covers the processes and systems that manage identities, such as people and services, and control what each can access. Authentication, which verifies identity, and authorization, which decides what that identity may do, are separate steps. The speaker's example shows that replacing an identity system can be heavy: SSO and SAML integrations need constant patching, and each customer's legacy setup can require the old system to stay in use. 

> 🔎 Added context: SAML is an XML-based standard for single sign-on that the speaker calls "not fun" to work with.

> ❌ **Anti-pattern — Hyper-focusing on the cons:** Judging a current design only by its problems and not by the reasons it was chosen. **Why people do it:** Ongoing pain is vivid, and the pros are easy to forget. **Consequence:** A replacement is adopted that fixes some cons and loses the pros, and reversing course is costly. **Fix:** Recheck the original pros and cons before starting, and do not flip the decision back and forth.

> ❌ **Anti-pattern — Never reevaluating a long project:** Continuing a project without checkpoints. **Why people do it:** Teams are reluctant to stop something they have promoted. **Consequence:** The project continues even after the facts change. **Fix:** Set points during the project to ask whether it is still worth doing, and be ready to shut it down.

> 📋 **Checklist — The six questions**
> - [ ] What is the cost if we don't do anything?
> - [ ] What is the cost of fixing it?
> - [ ] Do we need to fix it the right way?
> - [ ] Is now the right time?
> - [ ] Will we be able to get the project to the finish line?
> - [ ] Will a project actually make it better?

> 🔎 Added context: The talk does not present this as a formal checklist. It is compiled from the six questions above, in the speaker's order.

## Reframing as a Business Case
The speaker describes how to turn the six questions into a business case. The speaker's last company asked for a business case each time tech debt was raised, and the speaker first thought this was unnecessary, since the speaker was senior and already knew the work was good. Another senior leader then explained the questions, and the speaker now sees that the business case mostly sets those questions out and makes them concrete.

The speaker is clear that this does not mean 10-page documents. The point is to translate each item into roughly dollars, so tech debt can be compared with other work and with product features. The steps are: start with a problem, such as customer churn or developer time; judge whether its cost is getting better or worse; then propose a few possible solutions and evaluate each one's cost, the likelihood of finishing, the cost of a partial solution, and so on.

#### Business case for tech debt
The speaker groups the costs into two halves. The first two steps (the problem, and whether it is getting better or worse) describe the current cost, which is the incremental cost of the problem over time. The last two (the possible solutions, and what each costs) describe the future cost of the solution, which is the fixed cost of the fix plus the incremental cost of maintaining it. The speaker says a project is "a non-starter if your incremental future cost is bigger than your incremental current cost." Whether a company can absorb a large fixed cost depends on its size and how stable its business is. A tiny startup racing to win customers has little room, while a large company with stable income can absorb a bigger one. The speaker notes that splitting or recombining a monolith is more likely to happen at a bigger company.

To illustrate, the speaker works through a security patch. The chance of exploitation is "very small, 5%." Doing nothing has no ongoing cost, but a hit could bring a big fixed cost, such as fines, and the risk grows as more people learn about the vulnerability. The option is a patch with no ongoing cost and a high chance of finishing. The speaker says the expected cost is the loss multiplied by the 5% chance, and that because the fix is small, it is "probably worth doing for most people."

The speaker then runs the authentication project through the same method. The ongoing cost of the old setup was that they were "patching SSO bugs pretty constantly," which the speaker estimates at "at least a couple weeks a year," and probably more. The chance of a serious breach from a mistake is small but the impact would be large. If the project does not finish, the cost may be higher than the current cost, so the team should judge the likelihood of finishing, which the speaker calls medium here, and the cost if it does finish, along with the fixed cost. The speaker summarizes: "That's how I think through business cases."

> 🔎 Added context: Expected cost here means the probability of a bad event multiplied by its impact, which is a standard way to compare a small chance of a big loss with a certain small cost.

> ❌ **Anti-pattern — Arguing from seniority:** Asking leadership to accept a tech debt project because the engineer is senior and "clearly" knows it is a good idea. **Why people do it:** The engineer is confident and wants to save time on the argument. **Consequence:** Leadership does not hear a business reason and the project is refused or delayed. **Fix:** Translate the problem and the options into comparable costs and state the expected cost and the finishing risk. The speaker admits this was their own past attitude.

## What About AI?
The speaker shares current thoughts. AI-generated slop is being added to many codebases. The speaker says that they vibe-coded the frontend of an internal configuration tool, and that they would not ask a frontend engineer to review its code. When the speaker asked a group of staff-plus engineers whether this slop matters, the first step was to define slop. The speaker's working definition was anything that makes the code worse, like tech debt, and the group found that definition too loose.

#### Vibe coding

> 🔎 Added context: Vibe coding, as used here, means prompting an AI, accepting its output, and judging success by whether it seems to work, without formal specs or tests. The speaker uses the term about their own internal tool.

The speaker's follow-up is that AI also makes convoluted code easier to understand, so perhaps it does not matter. The answer the speaker received was that AI "is just magnifying the problems that we had before." Problems that were always easy and unimportant stay easy and unimportant. Hard and important problems become more serious. Examples include migrating data to another place, which stays hard, and security, where a bug is a big problem. Hard-to-reverse changes should not be left to vibe-coding, and performance-critical code is an area where AI may not understand the language well enough.

Some areas can tolerate slop. A walled-in component with clear boundaries can be replaced later, so a little tech debt there may be acceptable. The speaker's internal tool is an example: if someone sees something they should not or a button is 10 pixels off, the speaker says the worst result is a complaint, and no customers are lost. The speaker also says AI is good at mundane, small fixes spread across a codebase. The speaker's answer to "AI is creating slop, do we care?" is: "It depends. We care if it's creating slop in those big ways. We don't care if it's creating slop in these small ways that are going to be easy to clean up later."

## Recap
The speaker summarizes the talk: why tech debt matters, the six questions, a way to build a business case, and a short view on AI.

## Questions and Answers
**Participant 1** asked what to do when there is no political will to fix tech debt. The speaker says the business case helps because it sets out how the work improves things and lets leadership compare it with product features, which usually have revenue and cost cases too. The speaker thinks this is the strongest argument for leadership, though less so for junior people, and says helping people see how the change will benefit them long term matters, and that the approach depends on the situation.

**Participant 2** asked how to account for change management, such as users frustrated by a changed interface or engineers having to learn a new system. The speaker says the cost of teaching engineers the new system is part of the cost of the solution and is closer to a fixed cost, since people learn it once. The speaker also says some users may be lost during the change, but people will eventually know the new system. The speaker agrees it is worth considering.

## 🔑 Key takeaways
- Rank tech debt with three cost axes: breadth (how many people), depth (how badly each is hit), and cascade (whether the problem spreads to customers or hiring).
- Compare options by expected cost, meaning probability times impact, as the speaker does with a 5% exploitation chance in the security patch example.
- Treat the future incremental cost of a fix against the current incremental cost. The speaker calls a project a "non-starter" if the future cost is larger.
- Look for an 80% solution before committing to the full fix. The talk's examples include a nightly database drop, a support-side workaround, and a one-hour hardcode against a four-week feature.
- Migrating only partway, or layering a new framework on an unmigrated one, can leave a codebase worse than before; the talk's examples include five coexisting architecture generations and a reseller migration stopped at three-quarters.
- Recheck the original pros of a design before replacing it, and stop at checkpoints to ask whether a long project is still worth finishing.
- AI amplifies existing debt. Accept slop in walled-in, low-impact areas and treat security, data migration, hard-to-reverse changes, and performance-critical code as high-stakes.

## 🏛️ For Kenji
_Interpretation, not the author's._ In architecture work, the speaker's business-case method is a way to bring a debt proposal into the same comparison as product work, which matters for a Staff Architect who needs to justify decisions to leadership. The question it raises for you: which unfinished or partly reversed migration in your current systems would you now stop, finish, or pick a smaller fix for, using the six questions?

## 📚 Reading plan
### From the article
- [InfoQ presentations with transcripts](https://www.infoq.com/transcripts/presentations/) — the index the article links to for other talks with transcripts.
### To go further
- Cost-benefit and expected-value analysis for engineering investments — useful for the expected-cost and future-versus-current reasoning used in the business case.
- Strangler fig migration — a way to move a legacy system incrementally, relevant to the speaker's migration stories.
- Architecture Tradeoff Analysis Method (ATAM) — a structured way to weigh a design's pros and cons against its quality attributes.

## 🔗 Concepts
- [Technical debt](/concepts/software-engineering/technical-debt.md)
- [Vulnerability management](/concepts/security/vulnerability-management.md)
- [Identity and access management (IAM)](/concepts/security/identity-access-management.md)
- [Shadow testing](/concepts/software-engineering/shadow-testing.md)
- [Vibe coding](/concepts/software-engineering/vibe-coding.md)
