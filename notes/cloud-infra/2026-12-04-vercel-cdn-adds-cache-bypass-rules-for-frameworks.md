---
type: Article Summary
title: Vercel CDN adds cache bypass rules for frameworks
description: Vercel lets frameworks emit declarative cache-bypass rules, and Next.js uses them to bypass only when bot-facing
  metadata is missing.
resource: https://vercel.com/changelog/vercel-cdn-adds-cache-bypass-rules-for-frameworks
tags:
- cloud-infra
- caching
- serverless
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-04T06:47:00-03:00'
sources:
- resource: https://vercel.com/changelog/vercel-cdn-adds-cache-bypass-rules-for-frameworks
  title: Vercel CDN adds cache bypass rules for frameworks
  author: Steven Salat
status: stable
source_url: https://vercel.com/changelog/vercel-cdn-adds-cache-bypass-rules-for-frameworks
source: Vercel
source_type: blog
published: '2026-12-03'
domain: cloud-infra
concepts:
- caching
- serverless
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/42cbaf74172d81dc8a18df911a7adf6c
---

## 🎯 Core thesis
Frameworks can now declare cache-bypass rules, and Next.js uses them to bypass the cache for HTML-limited bots only when a cached page is missing its head metadata.

## 🧭 Why the author wrote it
The article starts from a caching gap in partially prerendered pages. Next.js bypassed the cache for every request from HTML-limited bots, because those bots need complete `<head>` metadata and the framework could not tell whether a cached page included it. If the thesis holds, the framework can bypass only when the metadata is actually missing.

## What changed: cache bypass rules for frameworks
Frameworks can now add `afterCacheBypass` rules to their output. Each rule decides whether a cached page is served or bypassed, based on headers from the incoming request, from the cached response, or from both. The framework states the condition, and the platform applies it on every request.

### Cache bypass rule
A cache bypass rule is a declarative condition attached to a cached page. When a request arrives, the platform checks the condition. If it matches, the platform skips the stored copy and runs the function that produces a fresh response. If it does not match, the stored copy is served as usual. Because the condition can look at the cached response, the rule can ask a question about the cache itself, not only about the request.

### Caching
Caching keeps a copy of a response so that later requests can be answered without producing the response again. The benefit is lower latency and less load on the original source. The cost is that the copy can be stale or unsuitable for a particular requester. Bypass rules are a way to decide, request by request, when the stored copy is not acceptable, while keeping the cache for everything else.

## How frameworks declare the rules
Bypass rules are set through the Build Output API, which frameworks can use to produce a Vercel deployment with platform features such as Vercel Functions, routing and caching. The rules therefore belong to the framework's build output, not to a separate hand-written setting.

> 🔎 Added context: A deployment is the set of built files and configuration that the platform serves. In this article, the framework writes that configuration, so the rule travels with the framework version that emits it.

### Build Output API
The Build Output API is the interface through which a framework describes what it built so the platform can deploy it correctly. The article names three platform features that the output can drive: Vercel Functions, routing and caching. Because the bypass rules sit inside this output, a framework can ship them as part of its normal release. The application team does not need to write the rule in a separate caching configuration to get the behaviour.

### afterCacheBypass configuration
The article gives this example, which sets one rule:

```json
{  "version": 3,  "afterCacheBypass": [    {      "name": "HTML Limited Bots",      "hasAll": [        {          "type": "request.header",          "key": "user-agent",          "value": { "re": "Bingbot|Discordbot|Slackbot|Twitterbot|WhatsApp" }        },        {          "type": "cache.response.header",          "key": "x-has-head-metadata",          "value": { "eq": "0" }        }      ]    }  ]}
```

Bypass the cache for HTML-limited bots when the cached page is missing metadata

**What this does:**
- `"version": 3` sets the version of the configuration format. The article uses it without explaining the versioning scheme, so treat the number as the format the example requires.
- `"afterCacheBypass"` is the array that holds the rules. The example has one rule, named "HTML Limited Bots".
- `"hasAll"`, by its name, requires every condition in its list to match before the rule fires. Here that means both conditions must hold at once.
- The first condition reads the `user-agent` request header and matches it against a regular expression listing Bingbot, Discordbot, Slackbot, Twitterbot and WhatsApp. This is how the rule recognises the bots.
- The second condition reads the `x-has-head-metadata` header from the cached response and checks that it equals `"0"`. The rule's own caption says it applies when the cached page is missing metadata, so the `"0"` value is read as the missing case.
- Putting the two conditions together is the key design choice. The bypass is limited to bot traffic that would receive a cached page without the metadata it needs.

## How Vercel evaluates the rules
Vercel checks the rules in order. If a rule matches, Vercel bypasses the cache and invokes the function, and the response is served with `x-vercel-cache: BYPASS`. If no rule matches, Vercel serves the cached page. Rules apply only to prerendered pages, not to API routes or server-rendered pages.

### Ordered rule evaluation
Evaluation is sequential: the platform works through the list from the first rule onward. The article describes a match as the trigger for a bypass, and no match as the trigger for serving the cache. The default is therefore to serve the cache, and a rule exists only to name an exception. Each rule should be written as a precise exception, because the platform's default answer for any request that matches no rule is the cached page.

### Prerendered pages
> 🔎 Added context: Prerendering means generating a page's HTML ahead of time, at build or revalidation time, instead of at request time. A prerendered page therefore has a stored copy that can be bypassed.

The article limits the rules to prerendered pages, so they do not affect API routes or server-rendered pages. The boundary matters when you design a rule: a condition that depends on the cached response only makes sense where a cached response exists.

### x-vercel-cache: BYPASS
The article states that a response served after a bypass carries the header `x-vercel-cache: BYPASS`. That gives a visible signal on the response that the cache was skipped for this request.

> 🔎 Added context: Using this header to verify a rule in production is a reasonable reading of the article, but the article itself does not describe a debugging workflow.

## First adopter: Next.js
Next.js is the first framework to use these rules. Previously, on partially prerendered pages, Next.js bypassed the cache for every request from HTML-limited bots such as Bingbot and Slackbot. These bots need complete `<head>` metadata, and Next.js could not tell whether the cached page included it. Next.js 16.5 bypasses only when the metadata is missing, with no configuration beyond upgrading. On nextjs.org, over 70% of those requests are now cache hits.

### HTML-limited bots
The article uses the term HTML-limited bots for crawlers and link-preview bots that read the server's HTML and need its metadata to be complete. It names Bingbot and Slackbot as examples, and the rule in the earlier example lists five bots.

> 🔎 Added context: The `<head>` of an HTML document holds the metadata that such bots read. The article does not list which tags count as required, so the exact requirements should be checked in the linked Next.js documentation.

> ❌ **Anti-pattern — bypass every request from a known bot:** Sending all requests from a known crawler past the cache, whatever the cached page contains. **Why people do it:** The cache cannot tell whether the cached page has the metadata the bot needs, so a blanket bypass is the only safe option. **Consequence:** Every bot request reaches the function, which is what the article describes Next.js doing before this change. **Fix:** Put the cached response's metadata state into the rule, as the Next.js rule does, so the bypass fires only when metadata is missing.

### Partially prerendered pages
> 🔎 Added context: A partially prerendered page mixes parts that were generated ahead of time with parts rendered per request. The article's problem sits in the static part, because that is the part with a stored copy to bypass or serve.

The article uses this case to show why the rule needed the cached response, not just the request. Only the stored copy can reveal whether the head metadata is present, so a rule that looks only at the request cannot make the correct decision.

### Cache hit
A cache hit occurs when a request is answered from a stored copy without running the function. The article's figure is that over 70% of HTML-limited bot requests on nextjs.org are now cache hits. Each hit avoids a function invocation, which is why narrowing the bypass matters. The figure applies to nextjs.org specifically, so it should be read as one site's result rather than a general rate.

## Where to configure it
The article points to the `afterCacheBypass` documentation for writing a first rule. For Next.js users, the behaviour change needs no configuration beyond upgrading to version 16.5. The rule syntax is only needed when a framework or application wants to define its own bypass condition.

## 🧠 Mental models
### Cache by default, bypass on evidence
**The model:** A cached response is served unless the request or the cached response carries evidence that it is not suitable for this caller. The rule names that evidence, so the default stays fast.
**How to apply:** When a decision depends on both the request and the stored response, write the condition on both sides, as the article's Next.js rule does.

### Narrow the bypass to the failing case
**The model:** Bypass only the subset of requests that the cache cannot serve correctly, not a whole class of traffic. The Next.js change moved from every bot request to only the bot requests whose cached page lacks metadata.
**How to apply:** Ask which property of the cached response makes it wrong for this caller, and put that property in the rule's condition.

## 🔑 Key takeaways
- Frameworks can declare cache-bypass rules through the Build Output API, so the rules ship as part of the framework's deployment output.
- A rule can match on request headers, cached-response headers, or both. The article's example combines a bot user-agent regex with a missing-metadata check.
- Vercel checks rules in order. A match bypasses the cache and invokes the function, and no match serves the cached page.
- Bypass rules apply only to prerendered pages, not to API routes or server-rendered pages.
- Next.js 16.5 bypasses the cache for HTML-limited bots only when the cached page is missing head metadata, with no configuration beyond upgrading.
- Before this change, Next.js bypassed the cache for every HTML-limited bot request on partially prerendered pages. On nextjs.org, over 70% of those requests are now cache hits.
- Bypassed responses carry the `x-vercel-cache: BYPASS` header.

## 🏛️ For Kenji
This is your interpretation, not the author's. In an architect's work, the pattern is moving a cross-cutting cache decision out of per-route code and into declarative configuration that the framework owns. The same shape could apply wherever a cache decision depends on who is asking, such as crawlers, link previews or other consumers with specific requirements. The question it raises: how would your team verify that a conditional bypass fires only when intended, when the signal is a header on a cached response that the requester never sees?

## 📚 Reading plan
### From the article
- [Build Output API](https://vercel.com/docs/build-output-api) — the mechanism that carries the bypass rules into a deployment.
- [Next.js](https://nextjs.org/) — the first framework to use these rules.
- [HTML-limited bots](https://nextjs.org/docs/app/api-reference/config/next-config-js/htmlLimitedBots) — the bot behaviour the change depends on.
- [Next.js 16.5](https://nextjs.org/blog/next-16-5) — the release that changed the behaviour.
- [`afterCacheBypass` documentation](https://vercel.com/docs/build-output-api/configuration#aftercachebypass) — the reference for writing a first rule.

### To go further
- HTTP caching headers and cache keys — how request and response headers decide what a cache may serve.
- Crawler and link-preview metadata — what bots read in the document head, and what happens when it is incomplete.
- Partial prerendering — how a single page mixes static and dynamic parts.

## Concepts
- [Caching](/concepts/backend-systems/caching.md)
- [Serverless](/concepts/cloud-infra/serverless.md)
