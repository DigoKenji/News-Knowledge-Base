---
type: Article Summary
title: Uber Redesigns Ads Marketplace with Modular Architecture and Isolated Fleets
description: Uber split its ads marketplace into supply, orchestration and demand layers, isolating provider failures and
  running separate production fleets on one codebase.
resource: https://www.infoq.com/news/2026/12/uber-generalized-ads-marketplace/
tags:
- architecture
- software-architecture
- coupling-cohesion
- architectural-style
- fault-tolerance
- distributed-system
- observability
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-03T06:47:00-03:00'
sources:
- resource: https://www.infoq.com/news/2026/12/uber-generalized-ads-marketplace/
  title: Uber Redesigns Ads Marketplace with Modular Architecture and Isolated Fleets
  author: Leela Kumili
status: stable
source_url: https://www.infoq.com/news/2026/12/uber-generalized-ads-marketplace/
source: InfoQ
source_type: blog
published: '2026-12-02'
domain: architecture
subdomain: software-architecture
concepts:
- coupling-cohesion
- architectural-style
- fault-tolerance
- distributed-system
- observability
selected_by: architecture-lane
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/42bbaf74172d8170a58dd161ce7272c1
foundation_candidates:
- failure isolation
- fleet isolation
- open exchange
---

## 🎯 Core thesis
Uber can run one ads marketplace for many products by splitting it into supply, orchestration and demand layers joined by explicit contracts, isolating provider failures, and running separate production fleets on one shared codebase.

## 🧭 Why the author wrote it
Uber's ads began as Sponsored Listings in Uber Eats, then grew into more formats, surfaces and teams, and retrieval, ranking and bidding diverged for each one. The author argues that a platform must expose reusable capabilities that products can compose differently. If that is right, a new product workflow can be added without changing the core marketplace, and a failure or a deployment stays inside one part of the system.

## The redesign
Uber has redesigned its advertising marketplace to support multiple ad formats, supply sources and buying models across Eats, Rider and offsite advertising. The architecture separates supply, marketplace orchestration and demand providers. Product teams can add workflows without putting product-specific logic in the core marketplace.

### Ads marketplace
An ads marketplace is the system that takes a request to show an ad, finds the eligible candidates, runs a selection (an auction or a preferred deal) and returns the ads to show. The article treats it as a shared service that several product surfaces call. Its job is to make the selection decision, not to know how each product presents the result.

### Ad surfaces
A surface is a place in a product where an ad can appear. The article names three: Uber Eats, Rider and offsite advertising. Each surface has its own formats and rules, which is why a single marketplace has to accept different inputs without special-casing each one.

## Why the earlier platform strained
Uber first built its advertising platform around Sponsored Listings in Uber Eats. As it added Sponsored Items, Shoppable Display Ads, banners and video, retrieval, ranking and bidding workflows diverged across product surfaces. Yuriy Bondaruk, Senior Staff Software Engineer at Uber, describes rising deployment complexity and unclear ownership boundaries as products and teams grew. Uber also planned to consolidate Eats advertising with the ad server used for Rider and display-heavy experiences.

### Ad formats
A format is the shape of an ad: a listing, an item, a shoppable display unit, a banner or a video. Each format brings its own retrieval, ranking and bidding steps. The article's point is that every new format multiplied the paths that had to be maintained.

### Ownership boundaries and deployment complexity
When many teams change the same platform, it becomes unclear who owns which logic and which release is safe to ship. The article links this to rising deployment complexity. The problem is organizational as well as technical, and the later design answers both.

## Three layers: supply, orchestration, demand
The platform divides responsibilities into three layers. Supply converts product requests into normalized marketplace requests with placement metadata, candidate entities, formats and context. Marketplace orchestration selects auction or deal strategies, invokes eligible demand providers and selects the ads to return. Demand providers retrieve campaigns, calculate predicted click-through and checkout rates, and generate bids.

### Supply
Supply is the product-facing edge. Each surface's request is translated into one normalized form, so the marketplace never sees product details it does not need. This is the layer where product teams do their work.

### Marketplace orchestration
Orchestration is the decision layer. It picks the auction or deal strategy, decides which demand providers are eligible to be called, and chooses the winners. The article keeps this layer generic so that it can serve every surface.

### Demand providers
Demand providers are the sources of ads and bids. Each one searches its own campaigns, estimates how likely a user is to click or check out, and returns a bid. Because each provider sits behind the same interface, the orchestration layer can call them without knowing their internals.

### Predicted click-through and checkout rates
> 🔎 Added context: A predicted click-through rate is the model's estimate of the share of impressions that will be clicked; a checkout rate is the same idea for purchases after an ad click. Bids are often computed from these estimates multiplied by the value of the action.

> 🔎 Added context: The two architecture figures in the article are images, and the extracted text carries only their captions. The boxes and arrows in them are not described here, so read the original blog post to see the layout.

## AdSpec: the shared description of an ad request
A central component is AdSpec, which describes the formats, eligible providers, pricing and auction configuration for a placement. Supply fills in the AdSpec according to each surface's requirements. Marketplace decisions therefore depend only on the AdSpec, and product-specific serving details stay outside the marketplace.

### AdSpec
AdSpec is the contract between supply and the marketplace. It is the single description that says what kind of ad is wanted, who may fill it, and how it is priced and auctioned. Keeping it as a separate object lets the marketplace change its auction logic without changing each surface.

### Cost-per-click pricing
Cost-per-click (CPC) pricing charges the advertiser when a user clicks an ad, rather than when the ad is shown. The article uses it for home feed ads, paired with a second-price auction. Other surfaces can use other pricing through the same AdSpec.

## Request extensions and page-level APIs
The platform uses request extensions to carry product-specific context. Supply services attach extensions containing search candidates, trip signals or storefront metadata. Providers validate that required context is present. Demand providers consume the extensions that matter to them and decline requests when required information is unavailable. Page-level APIs resolve multiple placements in one request while keeping observability and fallback behavior.

### Request extensions
An extension is a typed bag of product context attached to a request. The marketplace core carries it without interpreting product rules. A provider that needs a trip signal reads it, and a provider that lacks the context it needs declines instead of guessing.

### Page-level APIs
A page-level API asks for several placements on one page in a single call, instead of one call per placement. The article says it keeps observability and fallback behavior, so each placement can still be traced and can still fall back if it fails.

> ❌ **Anti-pattern — product-specific logic in the core marketplace:** product rules are written into the shared marketplace code path. **Why people do it:** the article does not give a reason. 🔎 Added context: a new surface often needs one special case, and the shared path is the quickest place to add it. **Consequence:** the core accumulates branches for each product, the growth the author ties to rising deployment complexity. **Fix:** keep product context in extensions that supply attaches and providers validate.

## Deal orchestration and bid generation
> Platforms, however, must expose reusable capabilities that can be composed differently across products and traffic types.

The marketplace separates deal orchestration from bid generation. It supports first- and second-price auctions and preferred deals that prioritize configured demand sources, with auction fallback when eligible candidates are unavailable. Shared capabilities include campaign hydration, pacing, ranking, bid calculation, validation and filtering.

### Deal orchestration
Deal orchestration decides which path a request takes: a preferred deal with configured demand sources, or an open auction. Keeping this apart from bid generation means the rules for deals can change without changing how bids are calculated.

### Bid generation
Bid generation is the work done by demand providers: retrieving candidate campaigns and calculating what to bid for each. The article lists bid calculation as a shared capability, so providers reuse the same calculation logic.

### First- and second-price auctions
In a first-price auction the winner pays its own bid. In a second-price auction the winner pays the next-highest bid. The article supports both, so the platform can choose the rule per placement.

### Preferred deals
A preferred deal gives priority to configured demand sources. If none of the eligible candidates can serve the request, the marketplace falls back to an auction. The fallback keeps the placement filled without making the deal mandatory.

### Campaign hydration and pacing
> 🔎 Added context: Campaign hydration means loading the full campaign data a provider needs to score a request. Pacing spreads an advertiser's budget over time so it is not spent in the first minutes of a day.

> ❌ **Anti-pattern — runtime isolation alone:** the author says it is not enough once a shared platform serves different traffic classes and teams (see the last section). **Why people do it:** the article does not say. **Consequence:** one traffic class or team can still affect others through shared paths. **Fix:** isolate at the level of failures, deployments and ownership, not only at runtime.

## Contrast with the open exchange (OpenRTB)
The design differs from the open exchange model standardized by the IAB Tech Lab's OpenRTB specification. OpenRTB defines bid requests and responses between exchanges and external bidders. Uber's marketplace coordinates its own supply surfaces and demand providers, which lets internal components share richer context.

### Open exchange model
In an open exchange, the exchange sends a bid request to outside bidders and receives bids back through a standard message format. The standard is what makes many independent bidders interoperable. The price of that generality is that the message carries only what the standard defines.

### OpenRTB
OpenRTB is the IAB Tech Lab specification for those messages. The article cites it as the reference point for an exchange. Uber's design is not an exchange of this kind, because its supply and demand are both internal.

## Failure isolation and separate fleets
> Runtime isolation alone was insufficient once the exchange became a shared platform serving heterogeneous traffic classes and multiple engineering teams.

The marketplace controller isolates demand-provider failures. When a provider returns errors, times out or produces invalid responses, the request continues with the remaining eligible providers. Uber also introduced separate production fleets for Eats, Rider and offsite advertising, each with independent deployments, rollouts, alerts and dashboards. The fleets run the same marketplace codebase, which reduces deployment coupling and lets teams roll out changes independently.

### Provider failure isolation
A failing provider is dropped from the current request, not allowed to stop it. The marketplace continues with whichever eligible providers still respond. The article does not discuss how this changes auction quality when a provider is missing.

### Separate production fleets
Each surface gets its own fleet with its own deployments, rollouts, alerts and dashboards. A bad release on one surface does not have to be rolled back on the others. This is isolation by operational boundary.

### Shared codebase
All fleets run the same code. Teams get independent release timing without forking the platform. The article credits this with reducing deployment coupling, and it does not describe the cost of running several fleets.

## 🧠 Mental models
### Composable platform capabilities
**The model:** a platform exposes reusable capabilities (ranking, pacing, validation, bid calculation) that each product composes differently, instead of building a separate pipeline for each product.
**How to apply:** list the capabilities shared across surfaces first, and keep each product's choices in the requests that call them.

### Isolate by failure path and ownership, not only by process
**The model:** the article says runtime isolation alone is insufficient for a shared platform. Failures, deployments and ownership must also be separated.
**How to apply:** for each shared component, ask which failure should stop one traffic class from harming another, then give that class its own fleet, alerts and owner.

## 🔑 Key takeaways
- Uber splits its ads marketplace into supply, marketplace orchestration and demand providers, so product logic stays out of the core.
- AdSpec describes formats, eligible providers, pricing and auction configuration, and keeps marketplace decisions separate from product serving details.
- Request extensions carry product context; demand providers validate it and decline requests when it is missing.
- Deal orchestration is separate from bid generation, and preferred deals fall back to an auction when no eligible candidate is available.
- When a provider returns errors, times out or produces invalid responses, the request continues with the remaining eligible providers.
- Uber runs separate production fleets for Eats, Rider and offsite advertising, each with its own deployments, rollouts, alerts and dashboards, on one codebase.
- Unlike an OpenRTB exchange, Uber's marketplace coordinates internal supply and demand, which allows richer context between its components.

## 🏗️ Architecture lens
| Aspect | In this article |
|---|---|
| TOGAF domains | Application (primary: the three layers, AdSpec, request extensions, page-level APIs). Technology (separate production fleets, deployments, rollouts, alerts, dashboards). Business (light: buying models and product surfaces). Data: not covered beyond request payloads. |
| Scope | Segment or capability: one shared ads capability serving three product surfaces, larger than one solution but not the whole enterprise. |
| Stakeholders and concerns | Product teams (adding workflows without touching the core); platform and engineering owners (deployment complexity, unclear ownership); demand providers (valid context, clean failure handling). |
| Frameworks and notations | None named. OpenRTB is cited only as a contrast. |

### Decisions and trade-offs
- **Three-layer split (supply, orchestration, demand):** the article describes it as the platform's division of responsibility. The article does not state its costs. Inferred cost: layers need stable contracts such as AdSpec that every team must keep in step.
- **Product context through request extensions, not core logic:** supply attaches the context and providers validate it. The cost is that providers must handle missing context by declining requests.
- **Internal marketplace instead of the OpenRTB open exchange:** the article chooses richer context between internal components. Inferred cost: the design does not serve as an open exchange for outside bidders.
- **Continue the auction after a provider fails:** the request proceeds with remaining providers. The article does not discuss the effect on auction quality.
- **Separate fleets on one codebase:** independent deployments and rollouts, with less deployment coupling. Inferred cost: several fleets must be run, monitored and kept on the same code version.
- **Deal orchestration separate from bid generation:** deal rules can change without touching bid logic. The article describes no cost.

### Foundations it rests on
- [Application Architecture](/foundations/application-architecture.md) — the three layers, AdSpec and extensions are the article's structure of applications and their shared capabilities, used as defined.
- [Architecture Domain](/foundations/architecture-domain.md) — the article touches the application and technology domains most; it covers business only lightly and data hardly at all.
- [Technology Architecture](/foundations/technology-architecture.md) — separate fleets, deployments, rollouts and dashboards are the technology services the article describes.
- [Solution Architecture](/foundations/solution-architecture.md) — the article stretches this definition: the platform is shared across several surfaces rather than scoped to one project.

## 🏛️ For Kenji
This is your interpretation, not the author's. The transferable lesson is the split between shared capabilities and product-specific context, which comes up whenever an AI or governance platform serves several business units. For your MBA architecture work, it is a concrete case of scoping a capability across surfaces. Question it raises: in a platform you govern, where would you draw the line between a shared capability and a product rule, and who signs off on that line?

## 📚 Reading plan
### From the article
- [Uber blog post on designing the ads marketplace](https://www.uber.com/us/en/blog/designing-ads-marketplace/) — the primary source; it holds the figures that this article only captions.
- [IAB Tech Lab OpenRTB specification](https://iabtechlab.com/standards/openrtb/) — the open exchange model the article contrasts with.
- [Yuriy Bondaruk's LinkedIn profile](https://www.linkedin.com/in/yuriybondaruk/) — the author of both quoted passages.
### To go further
- Bulkhead isolation — the pattern behind separate fleets for separate traffic classes.
- Second-price auctions — the auction rule behind the article's home feed pricing example.
- Architecture Decision Records — a way to record the layer, fleet and contract decisions discussed above.

## Concepts
- [coupling-cohesion](/concepts/architecture/coupling-cohesion.md)
- [architectural-style](/concepts/architecture/architectural-style.md)
- [fault-tolerance](/concepts/backend-systems/fault-tolerance.md)
- [distributed-system](/concepts/backend-systems/distributed-system.md)
- [observability](/concepts/cloud-infra/observability.md)
