---
type: Article Summary
title: How Pinterest Built LLM-Powered Search in 20 Languages With Minimal Training
description: Pinterest distilled an LLM relevance judge into a fast student model, and online testing improved live search
  ranking quality.
resource: https://blog.bytebytego.com/p/how-pinterest-built-llm-powered-search
tags:
- backend-systems
- distillation
- fine-tuning
- embedding
- large-language-model
- model-evaluation
- supervised-learning
- lora
- training-vs-inference
- inference-tradeoffs
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-02T06:47:00-03:00'
sources:
- resource: https://blog.bytebytego.com/p/how-pinterest-built-llm-powered-search
  title: How Pinterest Built LLM-Powered Search in 20 Languages With Minimal Training
  author: ByteByteGo
status: stable
source_url: https://blog.bytebytego.com/p/how-pinterest-built-llm-powered-search
source: ByteByteGo
source_type: blog
published: '2026-12-01'
domain: backend-systems
concepts:
- distillation
- fine-tuning
- embedding
- large-language-model
- model-evaluation
- supervised-learning
- lora
- training-vs-inference
- inference-tradeoffs
- cross-encoder
selected_by: theme
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/42abaf74172d81ba9f39f6c5141255d0
---

## 🎯 Core thesis
Pinterest used a large language model as an offline relevance judge and distilled its judgments into a small, fast student model that ranks live search results, and online testing showed better search quality.

## 🧭 Why the author wrote it
Search has to find and order Pins from a few words of intent, and an LLM judging every candidate at live-search speed is too expensive and too slow. If the approach works, the quality of a large model's judgment can be reused at the cost of a small model, which is what the article's experiments are meant to show.

## Introduction
A query such as "small balcony garden ideas" expresses an intention in a few words. Pinterest has to find the useful Pins that might satisfy that query and decide how to order them. A Pin is a piece of content that contains an image or video and sometimes links to an external webpage. Search relevance measures how well a Pin satisfies the intention behind the query.

Pinterest uses a powerful language model to judge relevance, but running that model again and again during live searches would be expensive. So the model is used to produce training data for a smaller model that can answer quickly. The article's roadmap covers five parts:
- How Pinterest defines relevance
- How a language model gets enough information to judge a Pin
- How Pinterest trained its model to make the right judgements
- How it transfers those judgements into a live production search system
- How the cost of training was reduced

The article says it is based on publicly shared details from various sources, and it asks readers to point out inaccuracies.

## How Pinterest Defines Relevance
### Search intent
Search relevance starts with understanding the request, not with matching the words the user typed. For the "balcony" query, a Pin showing a compact arrangement of plants on a balcony is highly relevant. A photograph of an enormous landscaped garden might look attractive and popular, but it is less useful when space is limited. The point is that popularity and usefulness can diverge, so relevance has to be measured against the intent.

### Engagement versus relevance
Pinterest wants an explicit relevance objective alongside its engagement predictions. Engagement estimates whether people are likely to interact with something. Relevance estimates whether it addresses what they searched for. The article says these measurements can complement each other, but they answer different questions, so a Pin that gets many interactions is not automatically a good answer to the query.

> ❌ **Anti-pattern — engagement used as relevance:** ranking Pins by how often they are clicked or saved and treating that as how well they answer the query. **Why people do it:** engagement is an easily logged signal, and the article notes that search logs record engagements. **Consequence:** popular but less useful results, like the enormous landscaped garden in the example, can rise in the ranking. **Fix:** keep a separate relevance judgment and combine it with engagement predictions, rather than substituting one for the other.

### Five relevance levels (L1 to L5)
Relevance comes in degrees, so Pinterest uses five levels:
- L5 stands for highly relevant. It directly matches the query or closely corresponds to it.
- L4 stands for relevant. It is a close match or a useful substitute, though there might be minor differences.
- L3 is for marginally relevant. The result might relate to the query but satisfies only part of the intention.
- L2 stands for irrelevant. It belongs to the broad category but does not satisfy the query.
- L1 is for highly irrelevant. The result has no relationship to the search.

The levels are an ordered scale. A result that is an L4 is clearly better than an L3, which is why the article later evaluates accuracy and separation at several cutoffs.

### Labels as multiclass classification
Human annotators use these guidelines to label examples, each consisting of a query and a Pin. The labeled examples give the baseline that the model learns from. Because each example belongs to one of the five levels, the task is multiclass classification: given a query and information about a Pin, predict its relevance across the categories. The labels come from trained people, which the article later identifies as the expensive part.

## How to Give Information to the Language Model About a Pin
Before a model can judge relevance, it needs a useful representation of the content. This is hard at Pinterest because much of the content is visual. An image can communicate information that the title leaves out. A Pin called "my favorite room" might show a particular furniture style, colour scheme and room layout without mentioning any of them in the title. Pinterest therefore brings in text from several sources, and each source gives a different view of the Pin.

### Pin titles and descriptions
These are written by the user who created the Pin. They describe what the creator intended, but they are usually short and can omit details that the image shows.

### Titles and descriptions from linked webpages
When a Pin links to a webpage, that page's title and description add information about the content behind the Pin. The article's example is a recipe Pin. The linked page might make the dish and its ingredients much clearer than the short description the user wrote on Pinterest.

### Synthetic image captions
To get information from the image itself, Pinterest generates synthetic captions with BLIP, an existing image-captioning model. A caption might mention a wooden dining table, hanging lights and white walls, which gives the relevance model textual evidence about visual content.

> 🔎 Added context: BLIP is a pretrained model that takes an image as input and generates a text description of it. The caption is plain text, so it can be fed to the same language model as the other text sources.

### Board titles
Users save Pins to boards, which are collections they curate. If a user saves an image to boards about compact kitchens, those board titles add context about how the user might interpret and use the image.

### High-engagement query tokens
These are tokens drawn from historical searches that led to strong engagement with a Pin over the last few years. They help the model understand the kinds of searches for which people found the Pin useful, which is information that the Pin's own text does not contain.

### Complementary views of one Pin
The article stresses that these sources complement one another. A caption describes the visible objects, a webpage describes the linked content, and board titles capture context written by users. Together they give the teacher model a richer understanding than a title alone could provide. The quality of the relevance judgment therefore depends partly on the quality of this description, and a capable LLM still needs information about what the Pin contains.

> ❌ **Anti-pattern — judging a Pin by its title alone:** using the title as the only text the model sees. **Why people do it:** the title is the most obvious text to feed a model. **Consequence:** visual or context-dependent content, like the "my favorite room" Pin, is judged on almost nothing. **Fix:** gather text from the other sources the article lists (captions, linked pages, board titles, query tokens) and give the model all of them.

## How Pinterest Trained the Teacher Model
Once Pinterest has assembled a Pin's text, it combines that text with the search query and passes both through an LLM.

### Cross-encoder
The architecture is a cross-encoder. Its main feature is that it processes the query and the candidate's text together, so it can model the relationship between the request and the content. Take the search "egg-free birthday cake". A candidate may contain many matching words while describing a cake that requires eggs. When the request is processed together with the recipe information, the model can recognise that the ingredients matter. The alternative is to turn the query and the Pin into separate compact representations and compare them, which is cheaper per comparison but gives less room for detailed interaction. Joint processing gives more detailed interaction, but it costs more computation for each pair.

The LLM produces a representation of the combined input. That representation goes through a small multilayer perceptron (MLP), which converts it into scores for the five relevance levels.

### Fine-tuning the teacher
Pinterest starts from pretrained language models and adapts them with its human-annotated examples. This is [fine-tuning](/concepts/ai-ml/fine-tuning.md). The model starts with knowledge from pretraining and then learns to apply that knowledge to Pinterest's particular relevance guidelines. The result is a model that is specialised to the relevance task, which is why it can serve as the teacher.

### Cross-entropy loss
Training uses cross-entropy loss, which measures how poorly the predicted scores match the training labels. If a human judged a Pin as highly relevant but the model gave that category very little probability, training adjusts the model to reduce that disagreement. Over many examples the model learns Pinterest's relevance task, and its predictions later become the supervision for a second model.

## Why the Teacher Needs a Smaller Student
A cross-encoder can make useful judgments, but every query-Pin pair needs its own joint pass through the model.

### Relevance depends on the pair
The same Pin can deserve very different ratings for different searches. A photograph of a red sofa is great for "red living room furniture" and unhelpful for "blue bedroom furniture". Relevance therefore depends on the combination of the query and the content, not on the content alone.

> ❌ **Anti-pattern — scoring a Pin without the query:** assigning each Pin one relevance score that is reused for every search. **Why people do it:** a per-item score can be computed once and stored. **Consequence:** the red sofa gets the same score for both the living-room and bedroom searches, so one of them is wrong. **Fix:** score query-Pin pairs, which is why the teacher is a cross-encoder and the student takes query-Pin relationship features.

### Online cost and latency pressure
At Pinterest Search's scale, running an LLM over candidate pairs creates a lot of computational cost and response-time pressure. Users want results quickly, and relevance scoring is only one part of producing them. Using the strongest model directly on every candidate at serving time is the simplest design, but the article's numbers show why it does not fit live search.

> ❌ **Anti-pattern — running the LLM on every candidate at serving time:** calling the large model inside the live request path for each query-candidate pair. **Why people do it:** it is the most direct way to use the best model. **Consequence:** high computational cost and slow responses for every search. **Fix:** distill the model's judgments into a smaller student that runs online, and keep the teacher offline.

### Knowledge distillation
Pinterest handles this with knowledge [distillation](/concepts/ai-ml/distillation.md). A capable teacher model generates predictions, and a smaller student model learns to reproduce them. Distillation transfers useful behaviour through training examples rather than through shared weights. The student can have a different architecture and different inputs, because its objective is to learn the teacher's relevance judgments.

### Cost-reduction techniques for training the teacher
Other techniques make it easier to train larger teacher models. QLoRA combines compressed model weights with small trainable adapters. Mixed precision reduces the numerical precision used in parts of the computation. Gradient checkpointing trades additional computation for lower memory use. The article says these techniques help bring down training costs.

> 🔎 Added context: QLoRA is a fine-tuning method that keeps the base model in a compressed (quantized) form and trains small LoRA adapters on top of it. It lets a large model be fine-tuned with much less memory than full fine-tuning would need.

### Offline teacher, online student
The teacher runs offline, outside the path that must respond to a user's search. Its predictions become training material. The student runs online, where it must calculate relevance scores fast enough for live search. The teacher-and-student split is what lets the team use the teacher's quality without paying its serving cost.

## Turning Search Logs Into Training Set
Human labels are a valuable starting point, but collecting them is expensive, because trained people must examine query-Pin pairs against the guidelines.

### Impressions and engagements in search logs
Pinterest already has a much larger source of examples in its search logs. The logs contain impressions, which record content shown during searches, and engagements, which record interactions with that content. The source dataset has billions of rows. However, knowing that a Pin was shown or clicked does not automatically give a five-level relevance judgment. That missing judgment is what the teacher provides.

### Soft labels
In the training flow, the teacher generates soft labels that score each pair across all five relevance levels. A pair might get substantial probability in both L4 and L5. Compared with a single hard label, this gives the student more context about the teacher's uncertainty as well as the category the teacher prefers.

### Knowledge distillation meets semi-supervised learning
The article notes that this process combines two ideas. Knowledge distillation transfers information from the teacher to the student. Semi-[supervised learning](/concepts/ai-ml/supervised-learning.md) uses a set of human-labeled examples together with a much larger collection that has no relevance labels. The teacher gives labels to the unlabeled collection, so the student learns from both.

### Coverage of countries, languages and trends
Search logs broaden the coverage of the training data. They contain queries from different countries and languages, along with changing interests and seasonal concepts that may be missing from the human-labeled set. The article adds that a multilingual teacher can apply its language capabilities to these examples, which gives the student a more varied collection of query-Pin pairs.

## How the Student Model Scores Live Search Results
The student is a lightweight feed-forward neural network. Its inputs are features the search system already has, organised into three groups.

### Lightweight feed-forward network
A feed-forward network passes its inputs through layers of weighted sums and nonlinear functions to produce outputs. Here the outputs are scores for the five relevance levels. Because it is small, it can be evaluated quickly for each candidate during live search. During training it learns to match the teacher's predictions, and during live search it computes its own predictions from its features. The teacher's judgments are then built into its parameters.

### Query features
The first group describes the query. It includes information about the query's interests and shopping intent, and a SearchSAGE query [embedding](/concepts/ai-ml/embedding.md).

### Embeddings
The article defines an embedding as a collection of numbers that represents the characteristics of a data point, such as a query or an image. A trained model learns these representations, and other models can then use them as inputs. Pinterest uses several of them here.

### Pin features
The second group describes the Pin. It uses PinSAGE embeddings, visual embeddings of the image, and SearchSAGE Pin embeddings. Together they give several numerical views of the candidate content.

### Query-Pin relationship features
The third group describes how the query and the Pin relate. It includes text-matching scores, BM25 scores across text fields, and historical engagement rates for the pair. BM25 is a traditional search scoring method that matches the query's terms against a document's text and accounts for how informative a term is and how long the text is. These features give the student direct evidence of word matching alongside the learned representations.

### Combining with engagement in the final ranking
The student's relevance score is one input to the final ranking, alongside other engagement predictions. The article presents this as connecting the new model back to the product goal: show content that handles the search, and make sure people will find it worth interacting with.

## The Evaluation of the Approach
Pinterest evaluates several parts of the approach to see which decisions produced the improvement.

### 5-level accuracy
This measure checks whether the predicted category matches the evaluation label. It is strict. If the model predicts L4 when the label is L5, that counts as an error, even though both levels describe useful content.

### AUROC at relevance cutoffs
The team also reports AUROC, which measures how well model scores separate groups of examples. They use cutoffs at levels 3, 4 and 5. For example, a cutoff at L4 asks how well the model separates L4 and L5 examples from lower-relevance examples. The article says this matters because the ranking needs to find the strongest candidates.

> 🔎 Added context: AUROC is the area under the ROC curve. It equals the probability that a randomly chosen positive example gets a higher score than a randomly chosen negative one, so 1.0 is perfect separation and 0.5 is chance.

### Experiment 1: choice of language model
This experiment compares language models while keeping the Pin text features and the maximum input length fixed. The SearchSAGE-only baseline reaches 50.3% accuracy. The strongest tested model, Llama-3-8B, reaches 60.2%. The article concludes that the tested language model extracts relevance information beyond what the embedding-based baseline provides.

### Experiment 2: text supplied to the teacher
This experiment holds the model and the maximum text length fixed and varies the text. Accuracy rises from 45.7% using synthetic captions alone to 58% using the full set of text features, which adds titles, descriptions, linked-page information, board titles and historical query information. The article concludes that better Pin representations improve judgments even when the underlying model is unchanged.

### Experiment 3: amount of student training data
A student trained on roughly 300K human labels reaches 48.4% accuracy. Training with 30 million teacher-generated labels raises this to 54.8%. The article presents this as the practical value of distillation: a large collection of teacher judgments can train a stronger production model than the available human labels alone.

## Conclusion
Offline experiments show that a model predicts better on an evaluation dataset. The question left is whether those predictions improve the search experience, so Pinterest ran an online A/B experiment comparing search feeds produced with and without the new relevance model.

### nDCG@20
One online measure is nDCG@20, which measures relevance across the first 20 results and gives more weight to results nearer the top. A highly relevant Pin in position one contributes more than the same Pin far down the list. The article says this is a good indicator of the user experience, because users see the first few results before deciding whether to keep checking. Pinterest reports a 2.18% improvement in nDCG@20. The article does not say whether this is a relative or an absolute change.

> 🔎 Added context: nDCG is normalised discounted cumulative gain. The "@20" means only the top 20 positions are scored, with each position's gain discounted by its rank and normalised against the ideal ordering.

### Human relevance evaluations
The team also ran human relevance evaluations across countries. The article reports improvements for the United States, Germany, France and the United Kingdom, but does not give figures for them.

### Search fulfillment
Search fulfillment tracks the search sessions that end in a high-significance user action. Pinterest reports improvements of 0.7% for US traffic and 2.0% for non-US traffic. The article presents this as the link between the relevance gains and changes in user behaviour.

## 🧠 Mental models
### Relevance belongs to the pair
**The model:** A result's relevance is a property of a query and a candidate together, not of the candidate alone. The red sofa is right for one search and wrong for another.
**How to apply it:** When you evaluate a ranker, judge query-item pairs and avoid storing one fixed quality score per item when the query changes its meaning.

### Keep engagement and relevance separate
**The model:** Engagement says that people interacted with something. Relevance says that it answered the question. The article treats them as complementary signals that answer different questions.
**How to apply it:** Measure each signal on its own, then combine them deliberately in the final ranking.

### Teacher offline, student online
**The model:** Use the most capable judge where cost and latency do not matter, then transfer its judgments into a small model that runs in the request path.
**How to apply it:** Ask which part of a system must answer in milliseconds, and put only the cheap, distilled model there. Generate training labels from the expensive model in batch.

### Complementary views of one item
**The model:** No single text source describes an item completely. Captions describe what is visible, linked pages describe the destination, and user-written labels describe intent and context.
**How to apply it:** Before judging an item with a model, list the sources that describe it, and check which of them the model actually sees.

## 🔑 Key takeaways
- Pinterest used an LLM as a teacher that labels query-Pin pairs on five relevance levels (L1 to L5), and a small student model reproduces those labels for live search.
- Relevance and engagement are separate measures. The article treats relevance as the question of whether a Pin addresses the query.
- Pin text was enriched from several sources, including BLIP captions, linked-page text, board titles and query tokens, because a visual Pin's title can leave out what the Pin shows.
- Search logs with billions of rows supply far more training examples than human labels, and the teacher fills in the missing relevance judgments as soft labels.
- Adding 30 million teacher-generated labels raised student accuracy to 54.8%, compared with 48.4% from roughly 300K human labels.
- In the online A/B test, nDCG@20 improved by 2.18%, and search fulfillment rose 0.7% for US traffic and 2.0% for non-US traffic.
- Accuracy is a strict measure, so the team also reports AUROC at the L3, L4 and L5 cutoffs.

## 🏛️ For Kenji
Your interpretation, not the author's: the teacher-student split is a general architecture decision. It separates the cost of judgment, which can be paid offline in batches, from the latency of the live path, which must stay small. Your architecture work on AI-assisted decisions could use the same split when a stronger model is too costly to call at runtime. One question it raises: how would you detect that the student has drifted from the teacher, and how often would the teacher need to relabel the data?

## 📚 Reading plan
### From the article
- The article has no links in the extracted text. It says references are at the end, but they are not included in the extract, so no reading-list links can be given from it.

### To go further
- SearchSAGE and PinSAGE embeddings (Pinterest's embedding work) — the source of the query and Pin features the student depends on.
- Knowledge distillation, from the Hinton, Vinyals and Dean paper "Distilling the Knowledge in a Neural Network" (2015) — the original framing of teacher-student training.
- QLoRA — the parameter-efficient fine-tuning method the article uses for training large teachers.
- BM25 and nDCG — the traditional lexical scoring method and the ranking metric the article relies on, both worth understanding in depth for search evaluation.

## 🔗 Concepts
- [Distillation](/concepts/ai-ml/distillation.md)
- [Fine-tuning](/concepts/ai-ml/fine-tuning.md)
- [Embedding](/concepts/ai-ml/embedding.md)
- [Large language model and foundation model](/concepts/ai-ml/large-language-model.md)
- [Model evaluation and metrics](/concepts/ai-ml/model-evaluation.md)
- [Supervised learning](/concepts/ai-ml/supervised-learning.md)
- [Low-rank adaptation (LoRA)](/concepts/ai-ml/lora.md)
- [Training vs inference](/concepts/ai-ml/training-vs-inference.md)
- [Inference throughput/latency/cost](/concepts/ai-ml/inference-tradeoffs.md)
- [Cross-encoder](/concepts/ai-ml/cross-encoder.md)
