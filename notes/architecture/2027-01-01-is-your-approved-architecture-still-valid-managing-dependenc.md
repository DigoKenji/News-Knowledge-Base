---
type: Article Summary
title: Is Your Approved Architecture Still Valid? Managing Dependencies Beyond the Architecture Review
description: A shared API version cannot be retired on traffic alone; confirm every dependent owner, recovery procedure and
  unresolved payment first.
resource: https://www.architectureandgovernance.com/applications-technology/is-your-approved-architecture-still-valid-managing-dependencies-beyond-the-architecture-review
tags:
- architecture
- architecture-governance
- api-versioning
- architecture-options
- reconciliation
generated:
  by: claude-haiku (Project_News daily run)
  at: '2027-01-01T06:47:00-03:00'
sources:
- resource: https://www.architectureandgovernance.com/applications-technology/is-your-approved-architecture-still-valid-managing-dependencies-beyond-the-architecture-review
  title: Is Your Approved Architecture Still Valid? Managing Dependencies Beyond the Architecture Review
  author: Navid Esfahani
status: stable
source_url: https://www.architectureandgovernance.com/applications-technology/is-your-approved-architecture-still-valid-managing-dependencies-beyond-the-architecture-review
source: Architecture & Governance Magazine
source_type: blog
published: '2026-12-31'
domain: architecture
subdomain: architecture-governance
concepts:
- api-versioning
- architecture-governance
- architecture-options
- reconciliation
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/448baf74172d819097ecff1afcad45d0
---

## 🎯 Core thesis
An architecture approval covers the migration, not the retirement: the old API should stay up until every dependent application, approved recovery path and in-flight payment is confirmed to be clear of it.

## 🧭 Why the author wrote it
The article starts on a Friday morning, when a shared payments API owner wants to retire version 1 four days before the agreed date, even though the last application has moved and the gateway shows zero v1 calls. If the thesis is right, a retirement decision has to check the approved recovery plan as well as current traffic, and the approval record has to be usable by someone who was not in the review.

## The Friday proposal
The opening paragraphs set the scene. The API owner wants to retire v1 at noon on Friday. The last banking application moved to v2 on Thursday, every team on the migration list has confirmed, and the gateway has recorded no v1 calls since the cutover. The author asks the release manager to open the rollback plan first. Under the approved design, operations can start a rollback until 9 a.m. on Monday, and the previous release calls v1. The architecture review board approved the migration on the condition that the API team keeps v1 available until Tuesday at noon. The author recommends keeping the new release in production and declining the early shutdown, because the board approved the migration on the understanding that the team could reverse it, and the Friday proposal takes that option away.

### Rollback window and support commitment
The article separates two dates that are easy to merge. The rollback window closes at 9 a.m. on Monday, which is when operations can still start reverting to the previous release. The support commitment runs to Tuesday at noon, which is when the API team promised v1 would stay available. A retirement on Friday removes both, so the board's reversal option disappears before either date is reached.

### Zero calls is not the whole answer
The gateway count shows that the current release no longer calls v1. The article's point is that this signal covers only the running release. The previous release, which a rollback would restore, still calls v1, so the count is silent on that path.

> ❌ **Anti-pattern - retiring on traffic alone:** Treat zero recent calls in the gateway as proof that nothing needs the old API. **Why people do it:** the article does not say; the gateway count is the one figure available on Friday morning. **Consequence:** the rollback path the board approved stops working before its window closes. **Fix:** compare the approved design, the gateway logs and the rollback deployment configuration before agreeing to switch the version off.

## Which version does the application use?
The author has seen, in banking, how easily a consumer of a shared API is missed. One team uses the service name from the API catalogue, while another labels the same call on a diagram with a business term. Even when the names match, the catalogue's current version and the version a project chose can differ. The method is to match the API identifier and version across all designs, then put three pieces of evidence side by side. The approved design shows what the team agreed to use. The gateway logs show which version the application called on Thursday. The deployment configuration for the rollback shows what the application could call on Saturday. Even if the API owner keeps v1 running, the author asks one more question: can the previous release tell a customer what happened to a payment submitted through the new one?

### Matching identifiers across designs
A consumer is identified by both its API identifier and its version. A service name alone can hide a mismatch, because the catalogue may show the current version while a project built against an earlier one. Matching both fields across every design is the first step, before any evidence is examined.

### Three sources of evidence
Each source answers a different question. The approved design records the agreement, the gateway logs record actual calls, and the rollback configuration records what could be called if the release were restored.

> 🔎 Added context: An API gateway is the component that receives calls from applications and forwards them to APIs, so its logs record which version each caller used. Those logs are where the article looks for the Thursday call history.

## Follow one payment through a rollback
The author proposes a rehearsal in a test environment. A payment starts in the new release of the banking app, which saves a unique reference before it sends the instruction, and includes that reference in the request to the payment hub. The hub accepts the payment through v2, but the response is interrupted, so the app times out. The hub holds a record of the payment, and the customer has no confirmation. The team then restores the previous application release and leaves the payment records in place. The author checks the timestamp of the test data. A team that restores yesterday's database snapshot could run a fresh payment through the old release and report a successful rollback, but the transaction under test would have disappeared from the app's records.

> ❌ **Anti-pattern - rehearsing on a restored snapshot:** Restore yesterday's database snapshot, run a fresh payment through the old release and report a successful rollback. **Why people do it:** the article does not say; a snapshot is a common clean starting point for a test. **Consequence:** the test passes but proves nothing about the transaction that failed, because that transaction is gone. **Fix:** restore only the release, keep the payment records created by the rehearsal, and check the timestamps of the test data.

### Reference-based status lookup
The restored release must find the payment using the reference it saved before sending. If the v1 lookup can use that reference to ask for the status, the app can resolve the outcome without guessing. The article lists what each team should be able to show.

| **Who I'd ask** | **What I'd want to see** |
|---|---|
| **Application team** | The restored release can read the original reference and use it to request the payment status through v1. |
| **Payment hub team** | The v1 lookup finds the payment sent through v2. The hub shows one accepted instruction for that reference. |
| **Payment operations** | The app blocks automatic retries while the status is unknown. An operator receives the case for reconciliation. |

## What would change my recommendation?
Suppose v1 expects a reference generated by the hub and returned in the acknowledgement. If that acknowledgement never arrived, the app holds only its own reference. Both API versions can be healthy, and the restored release still has no way to find the payment. The author would ask an operator to start from the reference the app has and locate the instruction in the hub. If manual reconciliation is the fallback, the team must also ask how many unresolved payments could build up during a rollback, and how many it could reconcile within the agreed recovery time. If neither route works, the recovery decision must be reopened immediately, because even with v1 online the payment cannot be recovered safely.

### Reconciliation as the fallback
Reconciliation means matching records held by two systems to settle a transaction whose outcome is unknown. Here an operator compares the app's reference with the hub's record. The article treats it as a capacity question: the number of open cases must fit inside the recovery time the team has agreed.

## When does the dependency actually end?
Assume the rehearsal succeeds. The team still has to decide when v1 can safely be switched off. Move the clock to Monday morning. At 8:55 a.m. operations starts a rollback, five minutes before the window closes. The 9 a.m. deadline governs when a rollback can begin, but the previous release could still be serving customers on Tuesday. The author therefore puts a condition on the retirement request. The person scheduling the shutdown may never have attended the architecture review, so the condition has to be written into the request itself.

### Retirement condition
The condition is that v1 is retired only after every affected application owner confirms that no running release, approved recovery procedure or unresolved payment still requires it. The retirement request should link the approved design revision, the rollback procedure and the rehearsal result. If a team still needs v1, the release manager and the API owner must agree an extension or escalate the conflict before Tuesday's support commitment expires.

> ❌ **Anti-pattern - treating the rollback cut-off as the end of support:** Read the 9 a.m. Monday rollback deadline as the date v1 can be switched off. **Why people do it:** the article does not say; the deadline is the nearest date in the plan. **Consequence:** v1 is switched off while the previous release may still be serving customers on Tuesday. **Fix:** gate the retirement on owner confirmation and on the Tuesday noon commitment, not on the rollback deadline.

## A question for the next review
An approval record is most useful when someone outside the original meeting can act on it. The author suggests picking one dependency the team relies on, asking who could change it, and then finding the place where that person would actually make the change. For this case the question belongs on the API retirement request: which approved recovery plan would fail if we switched this off today?

### Approval record as an operational tool
The article treats the approval not as a closed decision but as a live instrument. Its dates, conditions and reversal rights only matter if they are attached to the request that actually switches the version off.

## 🧠 Mental models
### Three-source check
**The model:** A consumer is confirmed only when the approved design, the traffic record and the rollback configuration agree. Each answers a different question: what was agreed, what was called, and what could be called.
**How to apply it:** Put the three side by side for each consumer before accepting a retirement, and treat any disagreement as an open question.

### Deadline governs the start
**The model:** A rollback deadline limits when a rollback may begin. It does not say how long the old version must remain available to customers.
**How to apply it:** Read each date in an approval as a separate commitment: rollback start, support end, and any customer traffic that may still depend on the old version.

### The approved option
**The model:** The board approved the migration on the understanding that the team could reverse it, so an early shutdown removes the option the approval depended on.
**How to apply it:** When a proposal closes a fallback before the agreed date, ask whether the approval still holds with that fallback gone.

## 🔑 Key takeaways
- Zero gateway calls to v1 since the cutover do not settle the question, because the previous release in the approved rollback still calls v1.
- The rollback window runs to 9 a.m. Monday and the API team agreed to keep v1 until Tuesday at noon, so a Friday shutdown at noon removes the reversal option the board relied on.
- Match the API identifier and version across the approved design, the gateway logs and the rollback configuration before accepting a consumer as migrated.
- A rollback rehearsal must keep the payment records it created, because restoring an older snapshot removes the transaction under test.
- The restored release has to find a payment using a reference it actually holds. If the hub reference never arrived, operator reconciliation becomes the fallback and must fit the agreed recovery time.
- Retire v1 only after every affected application owner confirms that no running release, approved recovery procedure or unresolved payment still needs it.
- Link the retirement request to the approved design revision, the rollback procedure and the rehearsal result, so the person scheduling the shutdown can see the conditions.

## 🏗️ Architecture lens
| Aspect | In this article |
|---|---|
| TOGAF domains | Application (the shared payments API, its versions, the banking app and payment hub releases, rollback); Technology (gateway logs and the rollback deployment configuration); Data (payment records and the restored database snapshot); Business only lightly (payment operations handling cases and the support commitment) |
| Scope | Segment or capability: one shared payments API and the applications that consume it. The article discusses the consumers of one API, not an enterprise-wide change. |
| Stakeholders and concerns | API owner (retirement date, support commitment); release manager (rollback plan); application teams (rollback ability, customer outcomes); payment hub team (one accepted instruction per reference); payment operations (blocked retries, reconciliation); architecture review board (approval conditions); the person scheduling the shutdown (may not have attended the review) |
| Frameworks and notations | none named |

### Decisions and trade-offs
- **Early retirement of v1 on Friday versus keeping v1 to the approved date:** The Friday proposal retires v1 four days early. The author recommends declining it and keeping the new release in production. The cost is that v1 stays in service longer and the API team keeps its support commitment until Tuesday at noon.
- **Rollback window to Monday 9 a.m.:** The approved design lets operations start a rollback until then. The cost is that v1 must stay available through that window, and the previous release may still serve customers on Tuesday.
- **Rehearsal on preserved data versus a restored snapshot:** The author would test with payment records kept in place. The cost is that the team must protect the test data and check its timestamps.
- **Reference-based status lookup versus manual reconciliation:** The preferred route is a status lookup through v1 using the app's reference. The fallback is operator reconciliation, which blocks automatic retries while status is unknown. The cost is that unresolved payments can accumulate during a rollback and must be cleared within the recovery time; if neither route works, the recovery decision is reopened.
- **Retirement by owner confirmation versus by date:** The author retires v1 only after every affected owner confirms. The cost is coordination effort, and possibly an extension or an escalation before Tuesday's commitment expires.

### Foundations it rests on
- [Solution Architecture](/foundations/solution-architecture.md) - the article's unit is one migration and its retirement, which fits this definition's single project or release scope closely.
- [Application Architecture](/foundations/application-architecture.md) - the interaction between the banking app, the payment hub and the shared API is the structure at issue.
- [Technology Architecture](/foundations/technology-architecture.md) - the gateway and the rollback deployment configuration are the technology services the evidence comes from.
- [Data Architecture](/foundations/data-architecture.md) - payment records and the database snapshot are the data assets the rehearsal must preserve.
- [Architecture](/foundations/architecture.md) - the article uses "approved architecture" for an approval record and its reversal conditions, a wider use than the structure-and-design definition.

## 🏛️ For Kenji
_This is an interpretation, not the author's._ In a governance role, the useful move is to turn an approval's reversal conditions into a gate on the retirement request, which is the same logic behind architecture governance in the MBA. The question it raises for you: which current approval names a fallback whose end date nobody is accountable for?

## 📚 Reading plan
### From the article
- The article cites no links.
### To go further
- Blast radius - the set of consumers affected when a shared interface changes, which is the question this article asks before retirement.
- API versioning - keeping versions side by side until clients move, which is the situation behind the v1 retirement.
- Architecture governance - how review boards attach conditions to approvals and handle exceptions.
- Architecture options - treating a reversal path as an option with a known cost and a limited time.

## 🔗 Concepts
- [API versioning](/concepts/backend-systems/api-versioning.md)
- [Architecture governance](/concepts/architecture/architecture-governance.md)
- [Architecture as options](/concepts/architecture/architecture-options.md)
- [Reconciliation](/concepts/backend-systems/reconciliation.md)
