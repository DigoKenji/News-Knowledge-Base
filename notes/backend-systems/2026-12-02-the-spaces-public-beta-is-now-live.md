---
type: Article Summary
title: The Spaces Public Beta is Now Live
description: AT Protocol spaces let apps share data with any chosen group instead of the whole public internet, and the public
  beta is live.
resource: https://atproto.com/blog/the-spaces-public-beta-is-now-live
tags:
- backend-systems
- api-design
- distributed-system
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-02T06:47:00-03:00'
sources:
- resource: https://atproto.com/blog/the-spaces-public-beta-is-now-live
  title: The Spaces Public Beta is Now Live
  author: AT Protocol team
status: stable
source_url: https://atproto.com/blog/the-spaces-public-beta-is-now-live
source: Hacker News (100+ pts)
source_type: blog
published: '2026-12-01'
domain: backend-systems
concepts:
- api-design
- distributed-system
- data-model
selected_by: theme
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/42abaf74172d81f088bae4c341eb1dba
---

## 🎯 Core thesis
AT Protocol spaces let apps share data with any chosen group of people instead of the whole public internet, and the public beta now lets developers ship them to people with existing accounts.

## 🧭 Why the author wrote it
The article starts from the observation that most online life happens in small, private groups such as families, local communities, friends and personal collections, yet large platforms have captured those experiences inside a few engagement-driven apps. It announces atproto spaces, published 2026-12-01, as the biggest expansion of atproto since its inception. If the thesis holds, a group's shared data sits inside a boundary around the group that defines who has access, and many apps can use it instead of it staying locked in one.

## Opening (no heading in the original article)

### AT Protocol
The article describes AT Protocol as built to solve many of the problems introduced by the dominant social media platforms. Its first protocol and apps aimed at social networks that give people control over their online experience at internet scale. Spaces are presented as an extension of this same protocol, not as a separate product.

> 🔎 Added context: AT Protocol is the open protocol underneath apps such as Bluesky, which the article names as a spaces supporter. The article uses "the Atmosphere" for the wider network of atproto apps and accounts; this is my reading of its usage.

### Platform lock-in
The author's diagnosis is that people's lives online are shared in families, local communities, friend groups and personal collections, but these experiences have been captured by the same big platforms. As a result, "our communities, relationships, shared histories, and online lives" are locked in a handful of social apps. The article ties this to platforms that prioritize engagement over everything, which it says constrain what is possible online.

> ❌ **Anti-pattern — Locking group life inside one app:** Building a community's data, history and relationships into a single platform run for engagement. **Why people do it:** the article gives no reason; it describes this as the norm of the largest platforms. **Consequence:** the group's shared life is locked in, and what is possible for it is constrained. **Fix:** store the group's data in a boundary its members can use across apps, which is what spaces are for.

### Atproto spaces
The article calls spaces the biggest expansion of atproto since its inception. A space is a way to build applications where anyone can share data with any group of people, not the entire public internet. The author says a space can be as personal as a journal or as large as a community of thousands or even millions of people. The stated goal is to bring atproto's ethos of choice and interoperability to this new class of apps, "prioritizing people, not platforms."

## Spaces Expands the Possibilities of the Open Social Internet

### Public beta
The public beta is now live, so developers can build, test and release spaces apps while millions of people across the Atmosphere sign in with their existing accounts. The article is candid that this is a brand-new protocol and that the team will keep finding and fixing rough edges with the ecosystem. The alpha shipped in August, and the author says the beta looks much different because of developer pushback and hard questions.

### Network-wide rollout
Spaces support is enabled across the atproto network, including Bluesky, Self Hosted Social, Eurosky, Blacksky, Northsky and other critical infrastructure providers. The article reports that over 1,300 PDS hosts had spaces support enabled within 24 hours of the release. The author frames this launch as the end of the design and initial development phase, and the start of building alongside the ecosystem.

### Developer resources
The article lists the release package:
- Docs, tutorials, and sample apps are now available at atproto.com
- The reference PDS has been updated with spaces support baked in
- SDKs in TypeScript and Go
- A Jetstream spaces utility

The tutorials cover working with spaces data, including the new sync mechanism. The article names that mechanism but does not explain how it works.

> 🔎 Added context: Jetstream is a streaming feed of atproto records. The article only names the spaces utility, so its behavior is not described in this post.

## What is a Space?

### Space as a miniature network
The author describes a space as a lightweight, low-overhead, miniature version of the global atproto network. Data is still stored in an individual's PDS, defined by lexicons, displayed by apps, and remixable across different modalities. Spaces are meant for social apps of any size, from personal data such as bookmarks to family and friend group chats, to applications that grow to the size of a metropolis. The article says spaces are built to scale.

### Access boundary
Global atproto is meant for public access, with affordances for verification and rebroadcasting data. A space instead defines a social context and a boundary around that context, and the boundary defines who has access. If a person or app is granted access to a space, it can access all of the data within that space. Access is therefore described at the level of the whole space, not per item.

### Personal Data Server (PDS)
Space data is still stored in an individual's PDS, so the PDS remains the place where data lives. The article uses PDS hosts as the infrastructure that carries spaces, and it reports more than 1,300 of them enabled spaces support within a day. The article does not say how space data is replicated beyond the new sync mechanism it mentions.

> 🔎 Added context: A PDS (Personal Data Server) is the server that holds an atproto user's account data. A lexicon is a shared schema that names the record types and API methods apps use, so every app reads the same shape.

## Atmosphere Groups are Spaces in Action

### Atmosphere Groups
Ecosystem developers came together to create a new spec for defining open social groups on the spaces protocol, called Atmosphere Groups. The author says groups are social by default, can include all types of data, are interoperable across the network and between apps, and let each app define how its data behaves. The article points readers to the spec for detail, and to the Grain photo sharing app, which has Atmosphere Groups built in.

### Cross-app group portability
The author's key point is that online groups are no longer confined to a single application. A group will show up together in different apps across the Atmosphere. The comparison is to account portability: just as a user can sign into different services with one account or migrate to entirely different infrastructure, groups will appear across apps.

## The Work Ahead

### Open design process
The author says the team has been working on spaces for most of this year and tried to run the design as openly as possible. The article admits this was messy at times, but it allowed unprecedented involvement from the developer ecosystem. The author credits developers' feedback, questions, discussion and contributions for the final result.

### Next phase: ecosystem apps
The author calls the public beta "the starting gun, not the finish line" of a long race toward a stronger, more resilient, weirder and more wonderful social internet. The team has ideas for the kinds of apps that can be built, but says the apps nobody can yet imagine are what it finds most thrilling. The plan is to work with everyone to make them real.

## 🧠 Mental models
### A space is a miniature network
**The model:** A space is a lightweight, low-overhead, miniature version of the global atproto network. It keeps the same storage, lexicons and app model, but serves a bounded social context.
**How to apply:** For a feature that serves a bounded group, reuse the network's conventions for storage and schemas instead of inventing a private [data model](/concepts/data/data-model.md).

### The boundary is the access rule
**The model:** The boundary around a space's social context decides who can access it, and a grant of access covers all of the data inside the space.
**How to apply:** Decide the group and its membership first, then check whether any data inside needs a narrower boundary, since the article's default is all-or-nothing within a space.

## 🔑 Key takeaways
- Spaces let apps share data with any chosen group of people, not the whole public internet.
- The public beta is live, so developers can ship spaces apps to millions of people using existing accounts.
- Space data stays in individuals' PDS hosts and is defined by lexicons, so the protocol's storage model carries over.
- A space's boundary defines access, and a person or app granted access can reach all of the data inside it.
- Atmosphere Groups is a shared spec for social groups that apps can display across the network, with the Grain photo app as its example.
- Over 1,300 PDS hosts enabled spaces support within 24 hours of release, and the author calls the beta the start of a long race.
- The design ran openly with the developer ecosystem, which the author credits for the changes between alpha and beta.

## 🏛️ For Kenji
This is your interpretation, not the author's. For an architect, the article makes the group's boundary the primary design unit: the group, not the platform, decides who can reach shared data, which parallels bounded contexts and access governance in enterprise systems. The open question is whether an all-or-nothing grant per space is enough for groups that need finer per-item permissions, or whether a second boundary has to exist inside the space.

## 📚 Reading plan
### From the article
- [The Spaces Public Beta is Now Live](https://atproto.com/blog/the-spaces-public-beta-is-now-live) — the source post, with the launch details and the resource list.
### To go further
- Atmosphere Groups spec — the open spec for social groups on spaces, which the article links readers to.
- Atproto spaces guide and tutorials — how the new sync mechanism works for spaces data.
- Grain photo sharing app — a live example of Atmosphere Groups built in.
- Jetstream spaces utility and the TypeScript and Go SDKs — the tooling the article lists for building spaces apps.

## 🔗 Concepts
- [API and API design](/concepts/architecture/api-design.md)
- [Distributed system](/concepts/backend-systems/distributed-system.md)
- [Data model (relational, document, graph)](/concepts/data/data-model.md)
