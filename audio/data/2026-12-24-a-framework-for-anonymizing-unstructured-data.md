---
type: Narration
title: A Framework for Anonymizing Unstructured Data
description: Audio episode (about 8 minutes) on the note "A Framework for Anonymizing Unstructured Data".
narrates: /notes/data/2026-12-24-a-framework-for-anonymizing-unstructured-data.md
lang: en
order: 3
est_minutes: 8
style: dialogue
notion_url: https://app.notion.com/p/440baf74172d815b984ad768342fafbb
---
A: {Upbeat, curious, leaning in} Today's topic is a privacy problem every team training on user text runs into. Engineering at Meta published A Framework for Anonymizing Unstructured Data last week. Why should an architect care?

B: {Calm, confident explanation with natural pauses} Because most text you train on is full of people. Names, phone numbers, where someone works. A model that learns from that can end up repeating it.

A: {Wary, thoughtful} Couldn't you just strip out the obvious stuff?

B: {Patient, slightly wry} That's the instinct, but free text can't be anonymized with perfect accuracy. <short pause> So the question changes. Not "did we remove everything?" but "could someone still work out who this is?" Then you measure the answer.

A: {Intrigued, slowing down} Measured how? Give me the core idea first.

B: {Calm, confident explanation with natural pauses} The thesis fits in one line. Meta transforms the text to lower how identifiable it is, then runs an attack test to show re-identification is very unlikely. |Right.|

A: {Nodding, checking it landed} So the proof is the test, not the cleanup.

B: {Brief, firm} Exactly. The cleanup alone is never trusted.

A: {Focused, ready to take notes} Walk me through it, in order.

B: {Calm, confident explanation with natural pauses} There are six steps. First, remove structured metadata: account names and IDs tied to a post get stripped, so nothing links the text back to the poster.

A: {Curious, leaning forward} Then step two is detection. <short pause> Quick detour: what counts as an identifier?

B: {Explaining, patient} Direct identifiers identify someone alone, like a full name, a phone number or an email. Indirect ones only identify in combination. <short pause> Partial names, rough locations, dates of birth, ages. |Mm-hmm.| That's what makes them tricky.

A: {Surprised, half laughing} An age counts? <chuckles> That's a lot to catch.

B: {Calm, explaining} Right, which is why detection needs context. The main in-house tool is Privacy Named Entity Recognition, PriNER. It's a fine-tuned GLiNER model that reads the surrounding text.

A: {Interested, checking} Quick detour: what's named entity recognition?

B: {Calm, confident explanation with natural pauses} It labels exact spans of text by type, like a name or a number. The context decides. A string of digits could be a phone number or an order ID. Regular expressions, which are fixed text patterns, can't tell the difference.

A: {Skeptical, wry} So pattern rules are useless?

B: {Patient, measured} Not useless, just not enough alone. Meta treats them as one signal among several.

A: {Curious, pushing on} Step three is where it gets interesting. Detections get verified, right?

B: {Calm, confident explanation with natural pauses} They do, because some hits are false positives. A common first name like John identifies nobody on its own. <short pause> So the rule is group size. If the details together could narrow someone to fewer than a hundred people, you remove or replace something.

A: {Curious, a little skeptical} Where does the hundred come from?

B: {Calm, explaining} Quick detour: k-anonymity is a privacy model where each record can't be told apart from at least k minus one others. The hundred aligns with it.

A: {Thoughtful} And some things stay untouched?

B: {Calm} Inherently public information does. Public figures in a public context, widely available media, and businesses are exempt. Home location and employment still count in combination, though a city or an age can stay. |Right.|

A: {Wry, half laughing} So redacting everything would be the safe move.

B: {Patient, measured} That's the trap. <short pause> Overcorrection replaces things that didn't need it, which hurts training quality. Apply the group-size test and the public exemption first.

A: {Curious, quick} Step four is replace, not delete, right?

B: {Calm, confident explanation} Mostly. Risky details get swapped for synthetic data, meaning realistic made-up values. Replacement is preferred, because any real detail that slips through hides among the fakes. Then the mapping back to the original is deleted, so the change can't be reversed.

A: {Thoughtful} Replacing names must be tricky.

B: {Explaining, a little energy} It is, so the article scores replacements on four axes. Context: a Lagos address stays Lagos-shaped. Semantic consistency: one person's name, nickname and pronouns move together. Factuality: dates and ages stay coherent. And coherence: grammar and tone survive.

A: {Nodding} So replacing each span separately breaks everything.

B: {Calm} Yes, that's the span-by-span anti-pattern. Group every reference to the same person and replace them together.

A: {Serious, leaning in} Step five is what makes this a certification. What's the measure?

B: {Calm, confident explanation with natural pauses} Residual Identifiability Risk, RIDR. The test assumes a motivated intruder who holds the whole anonymized dataset, reads records at random with a frontier large language model, or LLM, and wants as many real people as possible. They know some content is fake, just not which.

A: {Surprised} That's a strong attacker.

B: {Calm} It's strong on purpose. Every verification costs time or money, and the intruder gives up if most records turn out fake.

A: {Curious} And what number do they report?

B: {Calm, confident explanation} Roughly, the share of records the intruder can actually break before running out of patience. The dataset passes only if that's at most one percent.

A: {Surprised} One percent? That's strict.

B: {Calm, confident} It is. <short pause> It demands high recall, the share of real identifiers the detector catches. At twenty percent identifiable content, you need about ninety-six percent recall. At fifty percent, about ninety-eight. |Hmm.|

A: {Wary} So the detectors have to be really good.

B: {Calm} That's the lever. Detection quality drives everything else.

A: {Pushing on} Step six is ring-fencing. What's that protecting?

B: {Calm, confident explanation} Anonymized data can still be undone by someone who reaches the originals. So training data passes a compliance platform that admits only certified data, lineage checks look for joins back to originals, and table access needs a documented business purpose and approval.

A: {Serious} So originals beside the anonymized copy is the anti-pattern.

B: {Firm} Yes. Irreversible output isn't enough alone. Separate access to originals, check lineage, and gate admission on the measured bar.

A: {Curious} Where does this show up in a system an architect designs?

B: {Calm, explaining} Anywhere you train on user text. Meta's example is Facebook Group posts, which can mention the poster's friends and families. The same gate logic applies: data is admitted only after it's certified.

A: {Thoughtful, slowing down} Let's talk trade-offs. Which matters most?

B: {Calm} Quality versus privacy. Direct identifier removal costs least. The full framework costs more and usually shows a quality dip, because replacements are harder to keep consistent. Synthetic data generation is the most private and most expensive, and its data only loosely resembles the originals.

A: {Skeptical} So you pick by harm.

B: {Calm} Right. Meta applies the framework or a variant depending on the likelihood of harm. The article also calls its own risk estimate conservative, on four counts.

A: {Curious} Name them quickly?

B: {Brief} The intruder is assumed to spot fakes with seventy-five percent accuracy, which the author thinks overstates them, especially for names. Perfect recall of leftovers is assumed. Instances are treated as yes or no. And harm isn't weighted, so a real name with no private context reveals little. |Mm-hmm.|

A: {Reflective, warm} <long pause> Quick recap. Free text can't be anonymized perfectly, so Meta removes and replaces identifiers, then measures what leaks. Data enters training only after it certifies under a one percent bar. The lesson is to measure residual risk, not to trust detector accuracy.

B: {Calm, reflective} Yeah. The proof matters more than the promise.

A: {Curious, handing it over} Kenji, two questions to chew on, no answers needed. What would the equivalent residual-risk bar be for an agent's memory store, where retrieved content gets reused later? And how would you separate access to originals in a system you're designing right now?
