---
type: Article Summary
title: How much water and electricity does AI use?
description: Measured per query, ChatGPT and Codex use small amounts of water and electricity, but figures vary widely by
  query, scope and site.
resource: https://openai.com/index/how-much-water-and-electricity-does-ai-use
tags:
- cloud-infra
- training-vs-inference
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-11T06:47:00-03:00'
sources:
- resource: https://openai.com/index/how-much-water-and-electricity-does-ai-use
  title: How much water and electricity does AI use?
status: stable
source_url: https://openai.com/index/how-much-water-and-electricity-does-ai-use
source: OpenAI News
source_type: blog
published: '2026-12-09'
domain: cloud-infra
concepts:
- training-vs-inference
selected_by: theme
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/433baf74172d81d18597ec810dd98c88
---

## 🎯 Core thesis
The water and electricity used to answer one ChatGPT or Codex query are very small, but any single figure only means something once its scope, its spread across queries and its location are stated.

## 🧭 Why the author wrote it
Public estimates of AI's water and power use have ranged from a bottle of water per 100-word email to five drops of water per typical prompt, and the article starts from that disagreement. If the measured figures are right, users, communities and policymakers can judge AI's footprint from one consistent, data-based baseline instead of from estimates that measure different things.

## The conflicting estimates
Early estimates suggested that generating a single 100-word email used the equivalent of a bottle of water, and that creating a five-second AI video used as much electricity as running a microwave for more than an hour. More recent figures from AI companies are much smaller, such as five drops of water for a typical prompt. The author's answer to "which is it?" is that different studies measure different things, and every study uses different assumptions, locations and energy sources.

### Direct versus indirect use
Direct use is the water and electricity needed to run and cool a data center. Indirect use also includes the water that power plants consume to generate the electricity. A study that counts only direct use and one that counts both will report different totals for the same query, so their figures are not comparable as they stand. The article's study reports both kinds.

> 🔎 Added context: the article does not say why people compare these figures; the anti-pattern below describes the common mistake it is warning about.

> ❌ **Anti-pattern — comparing headline figures across studies:** lining up a "bottle of water" estimate against a "five drops" estimate as if both measured the same thing. **Why people do it:** headline numbers are easy to quote without their method. **Consequence:** the gap looks like disagreement about AI's footprint when part of it is a difference in scope. **Fix:** before comparing, check whether each figure is direct or indirect, and which locations and energy sources it assumes.

## How OpenAI measured it
The company estimated how much water and electricity it took to answer a query in ChatGPT and Codex in July 2026, using real requests and records from the data centers that handled them. It says this is the first industry study to report both the water consumed at data centers and the water consumed to generate the electricity used to answer AI queries.

### Query as the unit of measure
In this study a query counts as one request and everything it takes to answer it, including multiple steps, web searches, images and audio, plus the cooling and spare equipment needed to serve it. The unit matters because overhauling code uses far more resources than asking for recipe advice. The figures describe a query as the study defined it, so they are not a universal property of any one model.

## Reading the per-query numbers
The article reports three numbers for each measure: the median, which is a typical query (half used less, half used more); the average; and the 90th percentile, which includes some of the biggest queries. Each median is a separate figure, not a piece of the same query, so the medians should not be added together.

> 🔎 Added context: the 90th percentile is the value that 90% of queries fall below.

> ❌ **Anti-pattern — summing the medians:** adding the median electricity, water and emissions values to describe one query. **Why people do it:** the three columns can look like parts of one total. **Consequence:** the sum describes no real query, which is why the article says the medians should not be added. **Fix:** report each measure with its own median, average and 90th percentile.

## Headline figures for one query
| Measure | Median | Average | 90th percentile |
|---|---|---|---|
| Electricity | 0.33 watt-hours (about 15 seconds of a TV) | 2.9 watt-hours (a little over two minutes of TV) | 2.7 watt-hours (about two minutes of TV) |
| Water consumed at the data center | 0.002 milliliters (a drop about the size of a sesame seed) | 0.97 milliliters (about a fifth of a teaspoon) | 1.0 milliliter (about a fifth of a teaspoon) |
| Water consumed to generate electricity (U.S. sites only) | 0.91 milliliters (about a fifth of a teaspoon) | 11 milliliters (a little over two teaspoons) | 11 milliliters (a little over two teaspoons) |
| Emissions (U.S. sites only) | 0.15 grams of CO₂ equivalent (about a gas-powered car driving two feet) | 1.5 grams (about 20 feet of driving) | 1.5 grams (about 20 feet of driving) |

### Why the averages and medians diverge
The median and average electricity figures are far apart because a small share of long, demanding jobs use much more power than the typical query. The article's example is asking Codex to select a leading drug candidate based on lab data. These jobs pull the average up, in this case above the 90th percentile: 2.9 watt-hours on average against 2.7 watt-hours at the 90th percentile.

### Evaporative and closed-loop cooling
Water use varies even more, partly because the data centers in the study use different cooling systems. Closed-loop cooling recirculates the same water with very little ongoing water consumption. Evaporative cooling consumes water but can use less electricity. The reported figures reflect that mix of designs.

## Making the numbers tangible
The author converts the figures into familiar amounts. These comparisons are by volume and do not include the water used to generate electricity.

- A half-liter bottle of water: about 250,000 median queries, or 500 at the 90th percentile.
- A shower (about 60 liters): 30 million median queries, or 60,000 at the 90th percentile.
- A day of water use at home for the average American (about 310 liters): 155 million median queries, or 310,000 at the 90th percentile.
- Running a microwave for one minute: 51 median queries, or about 6 average ones.
- Brewing a pot of coffee: 364 median queries, or about 40 average ones.
- Drying a load of laundry in an electric dryer: 9,700 median queries, or about 1,100 average ones.

The average U.S. driver travels about 22 miles a day, and that drive produces about as much CO₂e as generating the electricity for 58,000 median queries, or about 5,800 average ones. A hypothetical one billion queries with the same mix would use less than 3% of the electricity that TVs in U.S. homes use on an average day.

## What the study does not cover
The article lists its limits:

- **Sample:** the data covers just over a quarter of inference capacity. The data centers studied match the rest of the fleet on the measures checked, but there may be differences elsewhere.
- **Geography:** grid water and emissions are U.S.-only, because comparable grid data was not available elsewhere.
- **Snapshot:** the figures come from a single month, and models, chips and usage all change.
- **Incompleteness:** the headline numbers exclude training, API traffic, building data centers and manufacturing chips.
- **Queries, not communities:** the study does not show the company's total footprint or how any data center affects a community's water supply or grid. Because the company rents capacity rather than building its own, it does not have that data.

### Training versus inference
Training is when a model's parameters are learned from data, and inference is when the trained model answers queries. The headline figures count inference only. The article gives one exception to show the excluded share is not zero: for one recent flagship model, pretraining works out to about 2.43 watt-hours per query so far, a figure that falls as the model serves more queries.

### Grid emissions versus clean-energy purchases
The emissions figures reflect the local grid, not clean-energy purchases. For Google sites, the article says, counting the renewable energy the providers buy lowers emissions by 89%.

## Efficiency is moving
From March to July, average electricity per query fell 27% and average water at the data center fell 49%, even though the average query used more tokens. The article says most of that came from improvements to its software. Total use can still grow as more people use the products and ask more of them.

> 🔎 Added context: a token is a piece of text, such as a word or part of one, that a model reads and writes.

## Design choices and tradeoffs
For each data center, the company's approach to water reflects local conditions, including closed-loop or low-water cooling where it makes sense. The article notes a tradeoff: cooling without water can take more electricity, which consumes water somewhere else. That is why it measures both direct and indirect use. On energy, the company says it pays for the grid upgrades and electrical service its projects need, and works with utilities so that local ratepayers do not pay for them.

## Commitments for future data centers
Under the National Community Compact, every future data center the company owns and operates will have a custom water plan, and the company will publicly report the actual water it uses. Some campuses aim to replenish more water than they consume. In Milam County, Texas, OpenAI and SB Energy aim to become water positive within the first five years of operations by supporting local water conservation and restoration. At Project Lighthouse in Port Washington, Wisconsin, Oracle and Vantage are trying to do the same.

### Water positive
A water-positive campus replenishes more water than it consumes. The article's two examples both set this as a goal in the first years of operation. The article does not give a measure of how it will be verified beyond the public reporting described above.

## Closing argument
The article argues that people are right to ask what it takes to run AI. By measuring what it uses and emits, the company expects to make better decisions and to give users, communities and policymakers the information they need to do the same.

## 🔑 Key takeaways
- The median electricity per query is 0.33 watt-hours and the median water at the data center is 0.002 milliliters, while the averages are 2.9 watt-hours and 0.97 milliliters.
- In this study, average electricity per query sits above the 90th percentile, because a few long, demanding jobs pull the average up.
- Headline comparisons depend on scope: whether water is direct or indirect, and which cooling design the data centers use.
- Water-for-electricity and emissions figures cover U.S. sites only, because comparable grid data was not available elsewhere.
- The headline numbers exclude training and API traffic, and the sample covers just over a quarter of inference capacity.
- From March to July, average electricity per query fell 27% and average data center water fell 49%, mostly from software changes.

## 🧠 Mental models
### Report the spread, not one number
**The model:** A per-query figure hides a wide range, because most queries are small and a few are very large. The article reports the median, average and 90th percentile for every measure.
**How to apply it:** Ask for all three values before comparing two systems or two time periods.

### Fix the boundary before comparing
**The model:** A figure depends on what it counts: the query with its cooling and spare equipment, direct or indirect water, and the local grid.
**How to apply it:** Write the boundary next to each number before you quote it or set a target against it.

### Translate into everyday units
**The model:** Watt-hours and milliliters are hard to picture, so the article converts them into seconds of TV, teaspoons and miles of driving.
**How to apply it:** Convert your own figures into a familiar unit, and say whether it excludes indirect water, as the article does for its volume comparisons.

## 🏛️ For Kenji
Your interpretation, not the author's: a per-request resource figure should state its boundary, its distribution and its unit before it goes into a capacity plan or a sustainability report. Here the average sits above the 90th percentile, so a budget built on typical requests would undercount the heavy ones. The question it raises: for your AI workloads, should the budget be set from the median, the average or the 90th percentile?

## 📚 Reading plan
### From the article
- [How much water and electricity does AI use?](https://openai.com/index/how-much-water-and-electricity-does-ai-use) — the original post; it links to a full technical report, which the extracted text does not include.
### To go further
- Direct versus indirect water use in electricity generation — to check the indirect figures the article reports for U.S. sites.
- Data center cooling: closed-loop versus evaporative designs — to see what drives the wide spread in water use.
- Life-cycle assessment for computing energy and emissions — to compare studies that draw their boundaries differently.

## 🔗 Concepts
- [Training vs inference](/concepts/ai-ml/training-vs-inference.md)
