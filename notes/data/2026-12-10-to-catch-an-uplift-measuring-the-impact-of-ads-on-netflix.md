---
type: Article Summary
title: 'To Catch an Uplift: Measuring the Impact of Ads on Netflix'
description: Netflix's ghost ads run experiments that compare exposed viewers to the viewers who would have seen the ad, measuring
  real ad impact.
resource: https://netflixtechblog.com/to-catch-an-uplift-measuring-the-impact-of-ads-on-netflix-b5f3e838b56d
tags:
- data
- observability
- silent-failure
- ghost-ads
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-10T06:47:00-03:00'
sources:
- resource: https://netflixtechblog.com/to-catch-an-uplift-measuring-the-impact-of-ads-on-netflix-b5f3e838b56d
  title: 'To Catch an Uplift: Measuring the Impact of Ads on Netflix'
  author: Netflix Technology Blog
status: stable
source_url: https://netflixtechblog.com/to-catch-an-uplift-measuring-the-impact-of-ads-on-netflix-b5f3e838b56d
source: Netflix Tech Blog
source_type: medium
published: '2026-12-07'
domain: data
concepts:
- observability
- silent-failure
- ghost-ads
selected_by: theme
content: open (free story, full text in feed)
complete: 'yes'
notion_url: https://app.notion.com/p/432baf74172d81b9a061c93e43d7f586
---

# To Catch an Uplift: Measuring the Impact of Ads on Netflix

## 🎯 Core thesis
Ads are only worth measuring against a control group that would have seen the ad had the experiment not existed, and Netflix builds that group by running "ghost ads" inside the live auction.

## 🧭 Why the author wrote it
Netflix's ads tier reaches over 250 million monthly active viewers worldwide as of mid-2026, and advertisers want to know the incremental effect of their ads, not just their reach. Existing non-experimental methods are unreliable and geo-based methods are slow, so advertisers need quick, precise, fine-grained results. If the ghost ads framework works, Netflix can deliver that per campaign and use each result to improve future campaigns.

## Opening Scene
The article opens with the scale of the platform: over 250 million monthly active viewers worldwide as of mid-2026. Advertisers want more than reach. They want the incremental impact of ads on outcomes such as brand awareness, purchase intent, online engagement and conversion.

The author states that measuring ad effectiveness is a long-standing industry problem. State-of-the-art non-experimental methods are unreliable, and geo-based methods are slow. The post sets out three things: how the ghost ads method works, how Netflix uses it to build measurement products, and how scaling the system benefits advertising partners.

> 🔎 Added context: "Lift" in this article means the difference in an outcome between exposed members and a comparable control group, not a raw rate among exposed members.

> 🔎 Added context: The article has five figures (Figures 1 to 5). Their images are not in the extracted text, so this note refers to them only by their captions.

## Ghost Ads (Not Too Scary)

### Why use ghost ads?
The article starts with a thought experiment. You run an experimentation platform and want to measure a new focal ad campaign. You randomly split the eligible audience into treatment and control. Treated members go through the usual ad auction. Control members are kept out of the auction for the focal ad. After the campaign, you compare outcomes between the two groups.

The problem is that ad slots are limited and other advertisers compete for them, so many treated members never see the ad. The experiment then measures the effect of ad **eligibility**, not ad **exposure**. Advertisers pay per exposure, so they usually want the exposure number. The gap is large: when 20% of treated members see the ad, the eligibility number is 5x too small.

The next idea is to compare only the treated members who actually saw the ad with the control group. The article explains why this breaks the experiment. Randomization only guarantees a fair comparison if the groups differ solely by the treatment. Filtering only the treatment group adds a difference. In the article's example, if the focal ad is for hats, it may be targeted at people who wear hats. The exposed group is then mostly hat-wearers, while the full control group is not, and the comparison is biased.

> ❌ **Anti-pattern — filtering the treatment group down to the exposed members:** keep the randomized groups, then compare only treated members who saw the ad against the full control group. **Why people do it:** it is the first fix the article's narrator proposes, and it looks like the obvious way to measure exposure. **Consequence:** the groups no longer differ only by exposure, so the result is biased toward whatever the targeting selects, such as hat-wearers. **Fix:** build a control group that would have been exposed if the experiment had not existed.

The article's answer is a control group that would have been exposed without the experiment. This is hard to find, because exposure depends on a complex interaction between audience attributes, the campaign and the ad auction. The ghost ads infrastructure is built to find it. Figures 1 and 2 illustrate this with the captions "Treatment vs Control Allocations" and "Finding a Comparable Control Group".

### Flavors of ghost ads
Researchers have used several approaches to find a control group that resembles the exposed treated members.

### Placebo ads
For control members, you could swap in a real but unrelated ad, such as a charity public service announcement. The article says this is not ideal. It does not replicate the situation treated members would have been in without the campaign. It gives the control group a different exposure, which could shift their mood, behavior or perception of the ads around it.

> ❌ **Anti-pattern — placebo ad as the control:** show control members an unrelated ad in place of the focal ad. **Why people do it (inferred, not stated by the author):** it avoids changing the auction, which is the hard part. **Consequence:** the control group receives a different exposure, so the comparison measures the effect of the focal ad against a distraction. **Fix:** use a ghost ad, which withholds the focal ad and serves the next-best ad, so control members get the counterfactual exposure.

### Ghost ads in a simulated auction
The original ghost ads implementation removes the focal campaign from control members' auction entirely. It also simulates a fake auction that includes the focal campaign, and logs what would have happened there. The cost is that comparisons are only as good as the simulation. Even a well-calibrated simulation can drift away from reality over time.

### Ghost ads in a live auction
This approach avoids the simulation. Control members are included in the real auction. When a control member has an opportunity to see an ad, the system follows the usual targeting, ranking and bid evaluation. If the focal ad wins the impression, the system withholds it, serves the runner-up and logs a ghost impression. This captures the true counterfactual without a model. The price is a heavier engineering lift and careful monitoring, because the method touches real delivery decisions in the live auction.

> 🔎 Added context: A "runner-up" is the ad with the next-highest score after the winner. Withholding the winner and serving the runner-up is what makes the control group look as if the focal ad never entered the auction.

## Netflix Implementation
Netflix embeds ghost ads in the live auction. Ad opportunities for control members enter the auction and follow the same production steps as treatment members, and are withheld only at the last step. The implementation has three stages: randomization, enforcement and logging.

### Randomization
Instead of pre-computing assignments for the eligible population, Netflix assigns treatment or control as members arrive. An allocation service hashes the campaign ID and member ID with MurmurHash3 and maps the result to treatment or control.

This design has three effects. New members can be allocated at any time. No single member is systematically in treatment or control across different focal campaigns. Each campaign-member pair keeps the same assignment over time.

> 🔎 Added context: MurmurHash3 is a fast, non-cryptographic hash function. It spreads inputs evenly across outputs, which suits random-looking assignment, but it is not meant for security.

### Enforcement
Netflix concentrates the ghosting logic in one place: after bids are evaluated, but before ads are served. For each focal campaign, the system generates a dedicated targeting rule that flags the campaign's control members. When the flag matches, the system removes the focal ad, falls back to the next-best bid and serves as if the focal ad never existed. Doing this in one stage avoids touching the auction pipeline in several places.

> Figure 3 caption: "Ghost Ads Enforcement and Logging."

### Logging
The ghost impression is logged at the moment the system would normally log a real impression. This means ghost impressions for the control group accumulate in parallel with actual impressions for the treatment group. The result is two comparable member populations that can be read side by side.

## Quality Monitoring
Engineering systems fail, and in this case the failures are bugs or misconfigurations that stop ghosting or logging from working correctly. For each experiment, Netflix monitors three cumulative metrics over the whole experiment period. An alert fires if any metric falls outside a tight range, which lets the team fix problems before they threaten the results. Each metric should converge to about 0% as the experiment ramps up.

These metrics establish two conditions for accurate lift estimates. First, the ghost ads mechanism effectively blocks the focal ad from the control group. Second, the treatment and control groups look very similar. Since ghost ads launched in Q4 2025, the large majority of lift experiments run to date have met the quality bar on all three metrics.

> 🔎 Added context: SRM means sample ratio mismatch, the gap between the observed split of members into treatment and control and the intended split. A large gap suggests the assignment or logging is broken. The article does not name its three metrics in the text. Figure 4's caption refers to "SRM components."

> Figure 4 caption: "Example of Monitoring SRM Components."

## Ecosystem Monitoring
Experiment-level metrics show whether each advertiser's lift result can be trusted. The overall infrastructure also depends on an auction ecosystem that changes often, as Netflix launches new ad products and system improvements. A second class of metrics detects changes in that ecosystem that could affect measurement. The aim is to alert partner teams quickly.

The rolling podding SRM (rpSRM) follows the same idea as the experiment-level SRM, but over a rolling lookback window of a few hours instead of the whole experiment. Netflix takes the median rpSRM across active experiments. A shared, high-frequency movement across many experiments points to a relevant change introduced upstream in the auction. The team can then alert partner teams and fix the issue before it harms any single experiment.

## Embedding Ghost Ads into Measurement Products
With ghost ads in place, Netflix can identify a comparable treatment group (exposed to the focal ad) and control group (not exposed, but would have been). Netflix turns these into two products: Brand Lift, which measures perception, and Conversion Lift, which measures downstream actions. Together they show the funnel from awareness to purchase.

### Measuring Brand Lift
Netflix rolled out Brand Lift experiments in 2025 to measure whether a campaign changed what people think or feel about a brand. A subset of ads tier members receive a brief in-product survey. It asks whether they remember seeing the ad, whether they are aware of the brand, whether they are considering or intending to buy, and how favorable their opinion of the brand is. These outcomes sit in the upper and middle parts of the marketing funnel.

The goal is incremental lift: how much the ad improved perception of the brand, not what share of exposed viewers already like the brand. Ghost ads supply a valid comparison group. The new problem is that survey respondents may not represent everyone who saw the ad. Lift among respondents may differ from lift among all exposed members. This is non-response bias.

Netflix corrects this by reweighting the treatment and control groups before estimating lift. It builds survey weights so that respondents in each arm represent all ad-exposed treatment members on observable characteristics. It uses an inverse propensity score model that produces a composite weight w(x).

The article's formula for w(x) is an image and is not in the extracted text. It defines the variables as follows:

- T=1: saw the ad
- S=1: was sent the survey
- R=1: responded to the survey
- X=x: covariates
- A=1: ad eligible (saw the ad, or would have seen it)

Comparing weighted responses between treatment and control with w(x) gives an estimate of whether the ad improved brand perception across the whole ad-exposed population, not only among members who answered.

> 🔎 Added context: An inverse propensity weight gives more weight to respondents who looked unlikely to respond, given their covariates. Groups that answer less often then count for more, so the respondents better reflect the exposed population.

> ❌ **Anti-pattern — comparing raw survey responses:** compare the average survey answers of treated and control respondents without reweighting. **Why people do it:** it is the default comparison for survey data. **Consequence:** the lift describes the people who chose to respond, which may not match the true lift for everyone who saw the ad. **Fix:** reweight the responses with w(x) before comparing the arms.

### Measuring Conversion Lift
A Conversion Lift experiment measures whether a campaign caused a downstream action, such as subscribing, downloading an app or making an in-app purchase. It does not need an in-product survey, because the outcomes can be measured directly. It still needs an extra step, because conversions often happen on the advertiser's own site or app, outside Netflix.

Netflix provides the Netflix Conversions API (CAPI) and the Netflix Pixel so advertisers can send these events for measurement. Netflix's identity resolution matches each event to a Netflix profile using the identifiers the advertiser provides. Results are reported in aggregate under strict privacy controls.

## Generating Actionable Insights
The first priority is timely, precise and granular results, so partners can make data-driven spend decisions. The article says that scaling the automated systems also serves partners over the long run. Netflix is building capabilities in three categories.

### Pre-Flight Planning
Netflix works with advertisers, through hands-on collaboration and automated systems, to plan campaigns that meet their goals. The data ecosystem lets Netflix learn patterns from an advertiser's past experiments and use them to guide future campaigns. Over time, this builds a clearer picture of full-funnel incrementality.

### Mid-Flight Optimization
Most campaigns need two or more weeks to establish performance definitively. Data often gives early signals sooner. If some member segments show incremental lift after a few days of experimentation, Netflix can suggest adjustments to improve performance. The same idea applies to creative. Netflix is building infrastructure to vary the creatives it shows, learn which creative works best with which segments, and eventually adjust delivery in real time.

### Post-Flight Reporting
Over time, Netflix can report more than the result. It can show how a campaign performed relative to an aggregated set of peers, where it outperformed, and the team's best understanding of why. Strict privacy guardrails stop one partner from inferring another partner's performance.

The article's closing point is that reliable, granular lift for one campaign produces learnings for future campaigns. Over time, this builds a body of evidence for each advertiser that helps them get more value from Netflix.

## 🧠 Mental models

### The counterfactual control group
**The model:** An effect is the difference between what happened and what would have happened without the intervention. The control group must therefore be the members who would have been exposed without the experiment, not just members who were not exposed.
**How to apply it:** Before you trust a control group, ask whether its members would have received the treatment if the experiment did not exist. If not, the comparison is only a guess.

### Filters after assignment break randomization
**The model:** Randomization protects comparisons only while the groups differ solely by the treatment. Any filter applied to one arm after assignment, such as keeping only exposed members, adds a difference between the arms.
**How to apply it:** When a treatment is delivered unevenly, measure exposure against a counterfactual group instead of filtering one arm. Check whether any post-assignment filter touches only one arm.

### Two conditions for trusting a lift estimate
**The model:** An accurate lift estimate needs two things: the mechanism must actually withhold the treatment from the control group, and the two groups must otherwise look alike.
**How to apply it:** Monitor both for every experiment. Track blocking and balance (SRM) per experiment, and track shared shifts across active experiments to catch upstream system changes.

## 🔑 Key takeaways
- Eligibility-based experiments understate exposure effects when delivery is partial. At 20% exposure, the eligibility figure is 5x too small.
- Comparing only exposed treated members with the full control group biases results whenever targeting correlates with the outcome, as with the hat example.
- Ghost ads in the live auction capture the true counterfactual without a model of the auction, at the cost of heavier engineering and careful monitoring.
- Assigning treatment by hashing campaign and member IDs with MurmurHash3 keeps each campaign-member assignment consistent over time and prevents a member from always landing in one arm.
- Ghosting happens in one stage, after bids are evaluated and before serving. Ghost impressions are logged where real impressions are logged, so the two populations can be compared directly.
- Survey-based Brand Lift needs inverse propensity reweighting, because respondents may not represent everyone who saw the ad.
- Quality monitoring covers both the experiment and the ecosystem. Since ghost ads launched in Q4 2025, most lift experiments run to date have met the quality bar on all three metrics.

## 🏛️ For Kenji
This is your interpretation, not the author's. Any platform that runs experiments on live decisions, such as recommendations, pricing or feature flags, faces the same question: where is the counterfactual captured? Architecturally, the choice is where the logging point sits relative to the decision, because that determines whether control and treatment are logged the same way. Which decision point in your own systems would give a control group the same counterfactual treatment, without a simulation to maintain?

## 📚 Reading plan
### From the article
The article's extracted text cites no external references.
- [To Catch an Uplift: Measuring the Impact of Ads on Netflix](https://netflixtechblog.com/to-catch-an-uplift-measuring-the-impact-of-ads-on-netflix-b5f3e838b56d) — the original post, for the five figures and the exact wording of the method.

### To go further
- Counterfactual exposure measurement in advertising experiments — the broader approach behind ghost ads, and how it compares with placebo and simulated controls.
- Non-response bias and inverse propensity weighting — the method behind the Brand Lift survey weights.
- Sample ratio mismatch (SRM) checks — the balance test that underpins the article's quality monitoring.

## 🔗 Concepts
- [Observability (logs, metrics, traces)](/concepts/cloud-infra/observability.md)
- [Silent failure](/concepts/backend-systems/silent-failure.md)
- [Ghost ads](/concepts/data/ghost-ads.md)
