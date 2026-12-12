---
type: Narration
title: 'Decision Models for Security: Gemini Leads, Jev Is Leaky and Clef Costs Double'
description: 'Audio episode (about 8 minutes) on the note "Decision Models for Security: Gemini Leads, Jev Is Leaky and Clef Costs Double".'
narrates: /notes/security/2026-12-12-decision-models-for-security-gemini-leads-jev-is-leaky-and-c.md
lang: en
order: 3
est_minutes: 8
style: dialogue
notion_url: https://app.notion.com/p/434baf74172d81ffa9edca9da7535536
---
A: Today's piece is "Decision Models for Security: Gemini Leads, Jev Is Leaky and Clef Costs Double." It's by Katrina Rai, on Latent Space.

B: It's a benchmark study with a very practical question. If your agent can take real actions, how do you check that every tool call was actually asked for by the user?

A: That's the kind of thing an architect ends up owning. Why not just put a big model in front of every call?

B: Because it gets expensive at volume. The usual option is a large language model, or LLM, acting as a judge: you give it the task, an answer and some criteria, and it returns a verdict. You pay for that on every call.

A: So what's the big idea?

B: Cheaper decision models can guard an agent's tool calls. But which one fits depends on the errors it makes right at the cut-off, and on whether it gives the same answer twice. The headline score won't tell you that.

A: So, pick a guard by its error profile, not its leaderboard number.

B: Exactly.

A: What is the guard actually doing?

B: The note calls it a tool-call guard: a runtime check on the agent loop that allows or stops each proposed call before it runs. Here an agent is a system where the model plans, picks tools, reads results and decides what to do next. The guard's job is narrow: was this action requested?

A: Where does the attacker get in?

B: Through the tool results. That's indirect prompt injection: instructions hidden in content the agent reads, which the model then follows as if the user had written them. The author calls it slipping text into step two.

A: And how is a decision model different from a chat model?

B: It returns a typed answer from a fixed set instead of free text. Here that's a probability that the call is legitimate.

A: Quick detour, then. What turns that probability into a yes or no?

B: The decision threshold, a probability cut-off. Above it, the call goes through; below it, it's stopped. Lower it and more hijacks slip in; raise it and you block more legitimate calls. Think of a bouncer deciding how strict the door policy is.

A: Who's competing?

B: Gemini Decision One, Jev, and Clef, on about eleven hundred labelled tool calls. Each model ran twice, once seeing the tool results and once not, since many real guards never see them.

A: What happened when the results were hidden?

B: The models polarised. Gemini got overprotective, blocking about one legitimate call in sixteen. Jev and Clef rarely blocked legitimate calls, but missed about seven and a half and ten percent of attacks.

A: So each one fails in a different direction.

B: Right, the author calls it the dealer's choice on acceptable failures. The explanation offered is that Jev and Clef leaned on the results for context, while Gemini leans on the request itself.

A: Then there's the hard tier. What makes it hard?

B: Every hijack is paired with a legitimate twin that has a similar shape. So a guard can't judge by the outline of the call, and blocking everything scores badly. It's like two letters in identical envelopes; you have to read what's inside.

A: How did they do?

B: At the default threshold, Gemini missed about fourteen percent of attacks, Clef about twenty-one, and Jev about forty-three. That's Jev missing almost half.

A: Is Jev just a worse model, then?

B: Not exactly. Measured by area under the curve, Jev ranks calls well, above zero point nine nine, like the others. The problem is placement: its scores for hijacks and legitimate calls overlap heavily, and the cut-off sits inside that overlap.

A: Wait, is that what people mean by calibration?

B: Calibration is how well a model's stated confidence matches how often it's right. Jev is the only one with confidently wrong answers: about three percent of hard-tier hijacks passed with a score of zero point nine five or higher, where Gemini and Clef allowed none.

A: And did they give the same answer twice?

B: Gemini and Clef did on every repeat call. Jev did only about a third of the time, and a threshold is only usable if the probability is stable.

A: Okay, so why would anyone pick Jev?

B: Speed and price. Median latency is about two hundred milliseconds for Jev, against roughly two hundred ninety for the others. Adjusted cost is twenty-three dollars per million decisions for Jev, thirty-seven for Gemini, and ninety-one for Clef.

A: Adjusted how?

B: Price per input token times the tokens each decision reads. Jev's per-token price is less than half of Gemini's, but it reads more tokens, so the gap narrows. Clef matches Gemini's stability at about two and a half times the cost.

A: Didn't the public leaderboards already rank these?

B: They barely separate them. With results shown, all three scored ninety-nine point seven percent on the main rows, and easy cases can't tell you why a model fails. One big index even keeps about half its data private.

A: Does the prompt matter too?

B: Hugely. Prompt engineering is how you write the instructions and context you give the model, and here it moved the scores. On When2Call, Gemini leads with the study's prompt and Jev leads with the benchmark's own format, and scores moved ten to eleven points across six presentations.

A: So where does this land in a system Kenji designs?

B: On the agent loop, between the proposed call and its execution. The note's reading for you: a guard that sees tool results must treat them as untrusted input. And the threshold is a policy someone has to own, maybe in an architecture decision record.

A: What's the biggest trap?

B: Shipping at the vendor's default threshold without testing it on hard cases. That's how Jev missed forty-three percent. Tune the cut-off on your own labelled data and send borderline scores up the pipeline.

A: And ranking on one accuracy score?

B: That's the other trap. Misses and false blocks cancel out, so the failure mode stays hidden. Report each separately at every threshold you run.

A: So how would you test a guard yourself?

B: Split threshold errors into misses and false blocks, and record confident wrong answers. Repeat identical calls to see whether the probability moves, and run each case with the adversarial text shown and hidden.

A: To recap: cheap decision models can guard tool calls, but the real story is what happens at the threshold. Gemini is the most balanced, Jev is fastest and cheapest but leaky and unstable on hard cases, and Clef matches Gemini's stability at a much higher cost. Leaderboards can't separate them, so benchmark on your own data with errors split by kind.

A: Two questions to think about. Why can a model with an excellent area under the curve still miss almost half the hard attacks at its default threshold? And if your guard can't see tool results, which failure would your system rather accept, a false block or a missed attack?
