---
type: Article Summary
title: Large CSV imports in Datasette (Datasette Advent Day 1)
description: Datasette 1.0a46 lets users import CSV or TSV files of any size in the browser, streamed and sent in batches.
resource: https://simonwillison.net/2026/Dec/1/large-csv-imports-in-datasette-datasette-advent-day-1/
tags:
- data
- data-engineering
- batch-stream-processing
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-03T06:47:00-03:00'
sources:
- resource: https://simonwillison.net/2026/Dec/1/large-csv-imports-in-datasette-datasette-advent-day-1/
  title: Large CSV imports in Datasette (Datasette Advent Day 1)
  author: Simon Willison
status: stable
source_url: https://simonwillison.net/2026/Dec/1/large-csv-imports-in-datasette-datasette-advent-day-1/
source: Simon Willison
source_type: blog
published: '2026-12-01'
domain: data
subdomain: data-engineering
concepts:
- batch-stream-processing
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/42bbaf74172d818aa00fd8dad511c0bd
---

## 🎯 Core thesis
Datasette 1.0a46 lets you import CSV or TSV files of any size into a table through the browser upload tool, with the file streamed and parsed in the browser and sent to the insert API in batches.

## 🧭 Why the author wrote it
Datasette has gained many features this year that the author has not explained well. This December the author fixes that with a short video each day up to Christmas, and this post introduces the Day 1 video, which covers a feature released a few hours earlier.

## Link blog entry: the Day 1 video
The post is a link-blog entry dated 1st December 2026. It points to a YouTube video titled "Large CSV imports in Datasette (Datasette Advent Day 1)". The entry's description says the author has accumulated "a *lot* of new features" in Datasette this year and has not explained them well enough, so the fix is an advent calendar.

### Datasette
The article calls Datasette "my open source project" and says it has gained many new features this year. Those features are the subject of the series. The author's stated reason for the series is that the features have not been explained well so far.

> 🔎 Added context: Datasette is an open source tool for exploring and publishing data, mostly stored in SQLite databases, with a web interface for browsing and querying tables. The "plugin ecosystem" the article mentions refers to add-on packages that extend it.

### Advent calendar video series
The format is one short video per day, "every day up to Christmas". Each video demonstrates either a new feature of Datasette or a feature of the wider Datasette plugin ecosystem. Day 1 is the first in that sequence. The article does not give the total number of videos.

## Feature: large CSV imports in Datasette 1.0a46
Today's video covers a feature the author landed in Datasette 1.0a46 "a few hours ago" before the post. The feature is large CSV imports. You can now import CSV or TSV files of any size into a Datasette table using the browser upload tool. The files are streamed and parsed in your browser, then sent to the Datasette insert API in batches.

### CSV and TSV
CSV (comma-separated values) and TSV (tab-separated values) are plain-text formats for tables, with one record per line and fields separated by a comma or a tab. The feature covers both. The article's claim is about size: "any size", so the import is not limited to small files. The article states this as the feature's purpose and does not describe a size limit.

> 🔎 Added context: Plain-text tables like these are common exports from spreadsheets and databases, which is why importing them directly into a database is a frequent task.

### Streaming parse in the browser
The file is streamed and parsed in the browser, not uploaded as a whole and processed on the server. Streaming means the file is read incrementally, piece by piece, instead of being loaded in one go. The article does not say which browser APIs are used.

> 🔎 Added context: Streaming keeps the memory needed at any one time bounded by the size of a piece, not the size of the whole file. This is why it can make very large files practical to import.

### Batched inserts to the insert API
Parsed rows are sent to the Datasette insert API in batches, meaning groups of rows per request rather than one request per row. The article does not state the batch size or how failed batches are handled.

### Datasette 1.0a46 release
The feature is part of release 1.0a46, and the post links to its changelog entry. The changelog anchor is dated 2026-12-01, the same date as the post.

> 🔎 Added context: The "a" in a version label like 1.0a46 conventionally marks an alpha pre-release. The article does not say this itself.

## What the video demonstrates
In the video the author imports 26,000 rows of iNaturalist observation data "in just a few seconds". The video then shows faceting to analyse the data, and a new UI for selecting and reordering the columns in a table. These are the three things the video shows, as the article describes them.

### iNaturalist observation data
The example data set is observation data from iNaturalist, which is the dataset the import is demonstrated on. The article gives the row count, 26,000, and the time, "just a few seconds". It does not describe the columns of the data set.

> 🔎 Added context: iNaturalist is an online platform where people record observations of plants, animals and other living things, and the observation records are often published as data.

### Faceting
The video shows faceting to analyse the imported data. The article does not explain how faceting works in Datasette.

> 🔎 Added context: Faceting usually means filtering a table by the distinct values of one or more columns and showing how many rows fall under each value.

### Column selection and reordering UI
The video shows "a new UI for selecting and reordering the columns in a table". The article does not give further details of the interface.

## Recent articles
The post's sidebar lists four earlier posts on the blog. They are navigation rather than part of the Day 1 argument, so they are not expanded. Their titles and dates are kept here:

- [Lenny's Podcast: Coding is solved—now what do we do?](https://simonwillison.net/2026/Nov/29/lennys-podcast/) - 29th November 2026
- [Code-driven AI illustrations are more useful than images from dedicated image models](https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations/) - 28th November 2026
- [Three LLM inflection points in twelve months](https://simonwillison.net/2026/Nov/24/llm-inflection-points/) - 24th November 2026
- [Ladybird's first alpha release](https://simonwillison.net/2026/Nov/23/ladybird/) - 23rd November 2026

## 🔑 Key takeaways
- Datasette 1.0a46 imports CSV or TSV files of any size through the browser upload tool.
- The file is streamed and parsed in the browser, and the rows are sent to the insert API in batches.
- The author imported 26,000 rows of iNaturalist observation data in just a few seconds in the video.
- The feature was released in Datasette 1.0a46 a few hours before the post, dated 1st December 2026.
- The same video shows faceting for analysis and a new UI for selecting and reordering table columns.
- The post opens a daily advent calendar of short videos, each demonstrating one Datasette feature or plugin feature, running up to Christmas.

## 🏛️ For Kenji
This is your interpretation, not the author's. The design moves parsing into the client and turns one large transfer into many bounded requests, which is a bulk-ingestion pattern that fits architecture work on data loading and API design. The article does not cover failure, so one question it raises is: if a batched import fails halfway, how does the system know which batches were already applied, and would idempotent inserts make safe retries possible?

## 📚 Reading plan
### From the article
- [Large CSV imports in Datasette (Datasette Advent Day 1)](https://www.youtube.com/watch?v=_M0VqicJWqA) - the video demonstration itself, which the written entry does not reproduce.
- [Datasette 1.0a46](https://docs.datasette.io/en/latest/changelog.html#a46-2026-12-01) - the release notes for the version that added the feature.
- [iNaturalist](https://www.inaturalist.org/home) - the source of the observation data used in the demo.
- [Lenny's Podcast: Coding is solved—now what do we do?](https://simonwillison.net/2026/Nov/29/lennys-podcast/) - an earlier post from the same blog, listed in the sidebar.
- [Code-driven AI illustrations are more useful than images from dedicated image models](https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations/) - an earlier post from the same blog, listed in the sidebar.
- [Three LLM inflection points in twelve months](https://simonwillison.net/2026/Nov/24/llm-inflection-points/) - an earlier post from the same blog, listed in the sidebar.
- [Ladybird's first alpha release](https://simonwillison.net/2026/Nov/23/ladybird/) - an earlier post from the same blog, listed in the sidebar.

### To go further
- Datasette documentation and changelog - to see how the import and insert features fit into the wider tool.
- CSV and TSV file formats - to understand quoting, delimiters and encoding before importing large files.
- Browser file streaming APIs - to see how a page can read a large file piece by piece.
- Batched bulk-loading in databases - to compare batch sizes and retry strategies for large inserts.

## Concepts
- [batch-stream-processing](/concepts/data/batch-stream-processing.md)
