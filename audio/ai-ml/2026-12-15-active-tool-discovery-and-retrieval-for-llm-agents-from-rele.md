---
type: Narration
title: 'Active Tool Discovery and Retrieval for LLM Agents: From Relevance to Execution'
description: 'Audio episode (about 7 minutes) on the note "Active Tool Discovery and Retrieval for LLM Agents: From Relevance to Execution".'
narrates: /notes/ai-ml/2026-12-15-active-tool-discovery-and-retrieval-for-llm-agents-from-rele.md
notion_url: https://app.notion.com/p/437baf74172d813380cfd9b57ed5470e
lang: en
order: 3
est_minutes: 7
style: dialogue
---
A: {Upbeat, curious, leaning in} Today's note is a paper called Active Tool Discovery and Retrieval for LLM agents, large language model agents, by Mohammad Asadolahi and four co-authors, published in mid-December. <short pause> Why should an architect care? Because it's about how an agent finds the tools it needs, and the usual method has a blind spot.

B: {Calm, confident explanation with natural pauses} Here's the setup. An agent working over a huge tool catalog, like Model Context Protocol servers, MCP for short, can only use the tools that retrieval has surfaced so far. |Mm-hmm.| The usual method ranks tools by how similar their descriptions are to the task text.

A: {Curious} And that breaks how?

B: {Calm, confident explanation with natural pauses} It works when the task names the capability. It fails when the step that finishes the task needs an input from a tool the task never mentions. A refund-status tool might need a return-request identifier that only some other tool can produce. Nothing in the task text points to that other tool.

A: {Thoughtful} So the agent is missing a step it can't even name. <short pause> That's a nasty failure mode.

B: {Calm} Right. The paper's point is that the next tool to fetch should follow from what execution is missing, not from how the task text sounds.

A: {Engaged, checking} So the thesis is that the gap should steer the search, not just be displayed.

B: {Confident} Exactly. Showing the agent its unmet prerequisites is not the same as letting those prerequisites decide what it retrieves.

A: {Clear, summarising} So seeing the gap isn't enough. <short pause> The gap has to drive the search.

B: {Calm} Yes. Let's walk through how.

A: {Curious, leaning in} How is a retrieval query built?

B: {Calm, confident explanation with natural pauses} It's split into two decisions. One part, the selector, picks the kind of value the agent needs next. Then a renderer turns that kind into query text. Because they're separate, the researchers could swap only the selector and keep the search engine fixed.

A: {Puzzled, half smiling} Wait, the search runs on embeddings, right? <short pause> Quick reminder, what's an embedding?

B: {Friendly, patient} Quick detour: an embedding is a list of numbers that represents an item, so that similar meanings end up close together. That lets software compare meaning with simple distance. Semantic search uses this, matching what a query means rather than its exact words. Here the retriever pulls the closest fifty results by cosine similarity, a standard way of measuring that closeness.

A: {Relieved} Got it. Back to the mechanism. What happens when a step stalls?

B: {Calm, confident explanation with natural pauses} The controller works backward from the goal, through the tools it already knows. It collects the input kinds that are still missing, which the paper calls the eligible frontier. Then it searches for a producer of the first one, without yet knowing which tool that will be.

A: {Intrigued} Give me the refund example.

B: {Calm} The agent holds an order ID, an order identifier, but it needs a return-request ID. So the query becomes: a tool that takes the order ID and returns the return-request ID. The search is for what the tool produces, not for a name.

A: {Amused} Oh, that's neat. <short pause> So the output drives the search.

B: {Calm} |Right.| And the language model only reads and interprets the retrieved interfaces. The choice of target and the query are built in code. Each missing kind gets at most two producer queries.

A: {Surprised} Only two? That's tight. How do they measure whether it worked?

B: {Calm} Two numbers. The gap counts how often the target a model picks falls outside the frontier. Route gain asks how much one retrieval shrinks the number of tools still missing from the closest official route. Both are averaged within each task first, so every task counts equally.

A: {Upbeat} Give me the results that matter.

B: {Calm} Start with a writer that was shown the frontier but left free to choose. It picked an off-frontier target in 257 of 321 decisions, that's 80.1 percent. <short pause> When explicitly told to use the frontier, it reached about seventy-seven percent on-frontier.

A: {Skeptical} So an instruction gets most of the way there. Is the problem solved?

B: {Calm, confident explanation with natural pauses} Not quite. On selection alone, mostly. But when the controller takes the target straight from the frontier, its route gain was 0.69, against 0.28 for the frontier-exposed writer. Choosing well and executing well are different things.

A: {Genuinely curious} What's the strongest test, then?

B: {Calm} A prespecified sixty-task intervention. The only changed element was who picked the target. Completion went from five of sixty to thirty-four of sixty, about eight percent to about fifty-seven.

A: {Surprised, impressed} From one change?

B: {Calm} One change. Across the full PlanBench-XL set, a long-horizon retail benchmark with more than sixteen hundred tools, the method solved about seventy percent of 146 tasks. Task-text retrieval found no complete route in any of them.

A: {Practical, thinking aloud} Where does this sit in a real system?

B: {Calm} In the layer between the agent loop and the tool registry. That layer belongs to the agent harness, the software around the model that runs the loop, exposes tools and keeps state between steps. A controller there would decide which tool to fetch whenever a step stalls.

A: {Curious} And how does MCP fit in?

B: {Friendly, patient} Quick detour: the Model Context Protocol is an open standard that lets AI applications connect to external tools and data sources, so any compatible client can use any compatible server. The controller would need a dependency model, built from each tool's input and output types.

A: {Serious, wary} What should worry me?

B: {Calm} Cost first. The method makes more model calls per attempted task, about thirty-eight against about twenty-five for the BRIA baseline. But fewer per successful task, about fifty-four against about one hundred and forty-two.

A: {Amused} So it's pricier when it tries, and cheaper when it wins. <chuckles>

B: {Calm} |Right.| Second, it depends on declared output types. An MCP catalog with only free-text descriptions would need a labelling pass first, and that's a cost in itself.

A: {Thoughtful} And the testing ran in a simulated environment, right? <short pause> No real authentication, rate limits or outages.

B: {Calm} Correct. Quick detour on evaluation: model evaluation means measuring how a model performs on data it hasn't seen. The MCP-Atlas results use model judges, and they come from the same model family as the agent. The second judge only partly addresses that.

A: {Skeptical} So treat the numbers as strong support, not a general result.

B: {Calm} |Yeah.| One benchmark family, one main backbone.

A: {Reflective, slowing down} <long pause> Quick recap. Showing an agent its missing prerequisites isn't enough, because free choice landed off the frontier most of the time. Letting a dependency model pick the next retrieval target lifted completion sharply on a simulated benchmark. The price is more model calls per attempt, and the method needs declared types.

A: {Warm, inviting} Two questions to think about, Kenji. First, if your own tool catalog uses free-text descriptions, what would labelling output types cost before a controller like this could work? <short pause> Second, how would you log each retrieval decision so a wrong target could be traced later?
