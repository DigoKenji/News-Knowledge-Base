---
type: Article Summary
title: Incremental rewind with Spark Declarative Pipelines
description: Databricks argues that rewinding an entire declarative pipeline, tables and streaming state together, beats restoring
  tables and running ad hoc backfills.
resource: https://www.databricks.com/blog/incremental-rewind-spark-declarative-pipelines
tags:
- data
- data-engineering
- batch-stream-processing
- etl-elt-pipeline
- data-warehouse-lake-lakehouse
- idempotency
- time-travel
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-03T06:47:00-03:00'
sources:
- resource: https://www.databricks.com/blog/incremental-rewind-spark-declarative-pipelines
  title: Incremental rewind with Spark Declarative Pipelines
  author: Jose Torres
status: stable
source_url: https://www.databricks.com/blog/incremental-rewind-spark-declarative-pipelines
source: Databricks
source_type: blog
published: '2026-12-02'
domain: data
subdomain: data-engineering
concepts:
- batch-stream-processing
- etl-elt-pipeline
- data-warehouse-lake-lakehouse
- idempotency
- time-travel
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/42bbaf74172d81d98e83f6ac02b776a9
---

## 🎯 Core thesis
Recovering a streaming data pipeline is more reliable when you rewind the whole pipeline, its table data and its operational state together, to a saved snapshot and replay it with the fix, instead of restoring tables and running ad hoc backfills.

## 🧭 Why the author wrote it
Bad data gets into pipelines from source glitches, buggy transformations and upstream changes that land before the aggregates are updated, and the usual fix is a series of manual corrections and backfills. That approach gets harder as a pipeline grows to thousands of tables. If the thesis holds, a bad result becomes a rollback to a point before the problem, followed by a replay with the fix, so the pipeline resumes "as though nothing was ever wrong."

## Mistakes and the cost of ad hoc fixes
The article opens by stating that mistakes in data engineering are inevitable. They come from three kinds of causes: a source system emits some bad data, a change to a transformation introduces a subtle bug, or upstream changes arrive before the aggregate processing has been updated to handle them. The consequence is the same in every case: the pipeline has produced bad results that need a fix. The author's observation is that the strategy today usually means ad hoc corrections after the fact.

### Time travel
Open table formats such as Delta Lake support time travel, which lets you read a table as it was at an earlier point. The author uses it to inspect each table on its own, to find when the issue started and which data needs to be removed or corrected. This works well for a single table, so the difficulty begins when the problem spans many. Time travel gives you visibility into the past, but the article treats it as a per-table investigation tool, not a way to repair the whole pipeline.

> ❌ **Anti-pattern — Correcting one table at a time:** fixing each affected table with its own manual correction once a bad result is found. **Why people do it:** the problem often shows up in one table, and per-table tools like time travel make the fix look contained. **Consequence:** the article notes that corrections are often needed far beyond one table, and bad data may already have moved into operational state, so per-table fixes miss part of the damage. **Fix:** roll the whole pipeline back to a point before the problem, then replay with the correction applied.

### Backfill
A backfill reprocesses historical input to regenerate results after a correction. The article says the set of data to backfill is quite hard to compute, because it requires complex reasoning about the original offsets in the source streaming system and how those offsets propagated through each stage. A single bad row in one table can also spread to other tables, so the backfill scope can grow well beyond the first symptom.

### Watermark and operational state
A pipeline holds operational state as well as table data. The article gives two examples of bad data leaking into that state: a bad row can improperly advance a watermark, or flow into an intermediate aggregate buffer. Correcting the output tables does not automatically repair either of these.

> 🔎 Added context: In streaming, a watermark is a threshold on event time that tells the engine how long to wait for late records before it finalizes results. Once a watermark moves past a time range, the engine usually stops accepting data for that range.

## The rewind idea and rewind points
The author asks what would happen if you could rewind the entire data pipeline, table data and operational state alike, across the whole dataflow graph, back to a point in the past. You could then apply the easy fix and resume processing as though nothing had gone wrong. The team built this feature on Spark Declarative Pipelines (SDP). It lets you scroll back in time, inspect what the data used to look like, and replay a streaming pipeline from a chosen point with the required fixes.

### Rewind
Rewind is the pipeline-level operation: it returns every table and every flow to an earlier state at once. Because the rewound processes also go back, the pipeline does not treat the replayed data as already processed. The article describes the result as a pipeline that is "ready for execution once again, with no need for backfills or ad hoc coordination." Once fixes are applied to the incoming data or the transformation logic, the pipeline resumes from the rewound state.

### Rewind points
During execution the system periodically generates rewind points. Each one is a consistent metadata snapshot that holds information for every flow and dataset in the pipeline. When something goes wrong, you pick one of these snapshots and execute the rewind to bring the pipeline's state back to that moment.

> 🔎 Added context: The original post includes diagrams at the rewind-point and snapshot-selection steps. The extracted text does not contain them, so this note relies on the prose around them.

## Delta Lake storage layers and why RESTORE is not enough
The author says the harder question is how this works underneath, and the rest of the post covers the technologies, the steps needed to make it work, and future goals. The first part is Delta Lake's storage structure.

Delta Lake has a multi-level storage system. The core of a table is the Delta log, a sequence of transaction entries that follows the Delta Lake protocol. Each entry records a change to the table, such as files 101, 102 and 103 being added, files 4, 5 and 6 being replaced with files 104 and 105, or file 7 being removed with no replacement. Each file entry points to a blob storage path, and that path is where the table's data actually lives.

### The Delta transaction log
The extra layer of indirection adds complexity, but it enables features such as deletion vectors and liquid clustering, which the author says deliver large gains in performance and maintainability by using the transaction log structure. The article's key point for this topic is that the log can also serve as a historical view. Because the table history is just another dataset in blob storage, any user can query it to see which operations happened, when, and who ran them.

### Table history and RESTORE
Time travel and RESTORE both depend on that history. Time travel shows what a table's contents were at a specific past point. RESTORE goes further and brings the contents back to that earlier state.

### RESTORE rolls back results only
The author's warning is that RESTORE rolls back the results of a write, but the processes that performed the write are unaffected. From their point of view the data has already been processed. Recovering from a RESTORE therefore usually means ad hoc backfills to correct the table state, and depending on the size of the pipeline, that can range from annoying to infeasible.

> ❌ **Anti-pattern — Restoring the table without rewinding its writers:** rolling a table back with RESTORE while the processes that wrote it keep their progress. **Why people do it:** RESTORE is the built-in rollback for a table, and it is the obvious first step. **Consequence:** the writers still consider the data processed, so the correct rows are never re-ingested and recovery turns into a backfill project. **Fix:** rewind the writers and their state with the tables, as pipeline-level rewind does.

## Declarative pipelines, flows and the RESTORE gap
The article notes that, in declarative pipelines, imperative execution management is exactly what the framework aims to avoid. The framework's [flows](https://docs.databricks.com/aws/en/ldp/concepts/#flows) represent the ingestion processes, and [datasets](https://docs.databricks.com/aws/en/ldp/concepts/#datasets) are where they write. A RESTORE applied to flows as well as datasets would solve the problem. Instead of finding the source data that was cleared from a dataset and re-ingesting it through a separate process, you would undo the whole ingestion and redo it as though it were happening for the first time.

### Declarative pipelines
The [declarative pipelines](https://docs.databricks.com/aws/en/ldp/) framework lets you describe what the pipeline should produce, and the engine runs it. The author's point is that operators should not have to manage the execution steps by hand. That is why the lack of a flow-level rollback is especially painful in this model.

### Flows and datasets
A flow is the piece that reads a source and writes into a dataset. A dataset is the table-like target. Rewinding a pipeline means rewinding both sides of each flow-to-dataset pair together. The article states that this creates two further requirements, which the next sections address.

## Choosing rewind points for triggered and continuous execution
To rewind the pipeline, the system has to identify which version to rewind to for each dataset and each flow. For triggered runs this is relatively simple, because snapshots can be taken between updates. For continuous runs, flows and datasets that depend on each other can run in parallel and out of step, so a single cut point is harder to find.

The author's approach has two parts. When a rewind point is computed, the system maintains a set of graph invariants. These ensure that a naive reprocessing produces a superset of the data that was rewound from the flow's destination. To avoid duplicating data, extra streaming logic on replay tells each flow to skip the range it already consumed from its source.

### Graph invariants
The invariants are the rule set that keeps the rewind points consistent across the whole dataflow graph. The article says the aim is that replay always covers the rolled-back data, which is why replay can produce a superset rather than a gap. The author does not describe the invariants in detail, so this note does not add more than that.

### Replay with skip logic
Skipping consumed ranges on replay is what prevents duplicates. Without it, the rewound sources would feed the same records into a flow twice. The skip logic is the mechanism that lets replay be generous about what it covers, without that generosity causing double counts.

> 🔎 Added context: A superset here means the replay may re-read a little more than the rolled-back data, and the skip logic keeps the extra from being written twice.

## Rewinding Structured Streaming checkpoints
The author explains that Spark's Structured Streaming already has a log structure. It was built for failure recovery: storing offsets, stateful operation data and similar information in a metadata log with incrementing versions lets Spark stay idempotent and produce repeatable batches when a microbatch fails before commit. The metadata log is structurally similar to the Delta log, and recent work added a [read_state_metadata](https://docs.databricks.com/aws/en/sql/language-manual/functions/read_state_metadata) lookup, analogous to DESCRIBE HISTORY in Delta Lake.

The team extended the Structured Streaming checkpoint layer with two capabilities for rewind workloads.

- The streaming protocol can run forward from any earlier batch that is still retained. This needed two changes: source and sink metadata were added to the offset and commit logs, and a new batch type was created.
- On Databricks Lakeflow, a concept called pinning marks a streaming version to be kept for up to 7 days, even when the normal retention of 100 batches has been exceeded. A pinned batch keeps everything needed to rewind to it, including the metadata logs, source state, state store state and stateful metadata.

### Control batches
A normal streaming batch is a data batch. The new control batch is different: it records an operation that changes the stream's properties, such as a rewind, a repartition or a protocol upgrade. Control batches also perform the skipping described in the previous section, which is how rewind cascades without duplicating data.

### Pinning
Pinning is a retention decision. It keeps a chosen batch rewindable for a bounded time, here up to 7 days, beyond the normal 100-batch window. The article does not give a storage cost figure for pinning, so any capacity planning needs to come from the beta documentation.

> ❌ **Anti-pattern — Assuming checkpoints are always rewindable:** relying on a streaming checkpoint to roll back to an arbitrary past point, when only retained batches can be used. **Why people do it:** the checkpoint looks like a complete history of the stream. **Consequence:** once a batch leaves the normal retention window and is not pinned, there is nothing to rewind to. **Fix:** pin the batches you may need to return to, and choose rewind points inside the retention window.

## Auto Loader and the rewind log
The article uses [Auto Loader](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/) as its main example of the problem. In the standard setup, Auto Loader consumes transient file notifications from the cloud provider and processes files as they arrive in the source bucket. A rewind cannot restore the original source state, because the notifications have already been consumed and cannot be recovered.

To handle this without raising storage costs too much, the team added incrementality to the Auto Loader source. A new component, the rewind log, holds metadata about archived checkpoint files, so the system can quickly find the checkpoint files that contain the replay information. The same log supports on-demand loading of Auto Loader's checkpoint during normal execution, which limits the disk-usage cost of longer retention. Together, these let Auto Loader rewind integrate with pinning without slowing normal execution.

### File notifications and the rewind log
File notifications are transient, so they are the state that cannot be rebuilt directly. The rewind log is the index that replaces them for replay. It points to the archived checkpoint files that hold what was ingested at each rewind point, which is what makes replay fast.

## Rewinding the pipeline definition, the next step
The article says the team also intends to support rewinding the pipeline's definition, not only its execution state. That would give a one-step fix for problems such as a code change that produced invalid data. The author breaks the definition into several components, which are still being investigated for how to represent them in a rewind:

- The code that defines the pipeline.
- The results of metaprogramming within that code.
- Pipeline parameters that control the code or the metaprogramming.
- SQL configurations that may change engine behavior.
- Table controls and administrative policies applied to the pipeline or its datasets out-of-band.

> 🔎 Added context: Metaprogramming here means code that generates pipeline definitions when it runs, so the definition that executes may differ from the source files that a reviewer reads.

## Downstream consumers
The results of a pipeline are themselves consumed by other automated processes. Today those consumers cannot easily tell a rewind apart from other kinds of updates. The author hopes to establish a protocol that lets platform-wide consumers recognize that a rewind happened and react accordingly.

## Rewind compared with time travel and RESTORE
The article contrasts the two. Delta time travel and RESTORE work on a single table. SDP rewind rolls back every table and flow in a pipeline together. RESTORE reverts a table's contents, but the processes that wrote the data still treat it as processed, so recovery usually needs ad hoc backfills. Rewind resets those processes as well, so the pipeline reprocesses the affected data as though it were the first time.

> 🔎 Added context: The extracted text omits the questions that the next four sections answer, so each one is titled by its topic rather than by its question.

## Whether a backfill is still needed
The answer is no, not in the usual case. In the next update after a rewind completes, the pipeline replays the rewound data. Issues that come from the transformation logic can be handled by correcting the logic before the replay. If some data needs an out-of-band correction, the transformation can be adjusted to filter out the bad data and ingest the rest, while the bad data waits for its backfill.

## Triggered and continuous pipelines
The answer is yes, rewind works with both. In triggered pipelines, rewind points are taken between updates. In continuous pipelines, dependent flows can run in parallel and out of step, so SDP chooses rewind points that guarantee the replay covers all of the rolled-back data. On replay, a control batch skips the data each flow already consumed, so nothing is duplicated.

## Auto Loader support
The answer is yes, rewind works with Auto Loader. The file notifications that detect new files are gone once consumed and cannot be restored directly. Auto Loader instead keeps a rewind log with metadata about what was ingested at each rewind point, so it can find what it needs to replay quickly.

## Choosing a rewind point
Pick a rewind point from before the problem started. You can explore the historical state of each dataset in the pipeline with the data preview in the rewind interface, or with Delta time travel. This ties the earlier inspection step to the recovery step: you look at the past first, then rewind to the point where the data was still correct.

## Beta and links
The author invites readers to try the beta. The [feature introduction](https://community.databricks.com/t5/technical-blog/meet-sdp-rewind-an-undo-button-for-your-etl-pipelines/ba-p/166459) is the overview, and the [beta documentation](https://docs.databricks.com/aws/en/ldp/rewind) covers the details.

_The page ends with a blog newsletter subscription prompt, which is omitted here._

## 🧠 Mental models
### Restore the actors, not only the data
**The model:** Rolling back a dataset does not roll back the processes that wrote it. A recovery works only when the writers and their progress are reset together with the data.
**How to apply it:** Before a recovery, list the flows and their state that touched the bad data, and check whether your rollback resets them too.

### Roll back to a consistent cut
**The model:** A rollback target has to be a point where every flow and dataset state is captured together. Otherwise the pieces do not line up when the pipeline replays.
**How to apply it:** Prefer snapshots taken across the whole graph, or between updates in triggered runs. Check that the retention window covers the points you may need.

### Skip what was already consumed
**The model:** Replaying rewound sources is safe when the engine knows which ranges were already consumed and skips them. Duplicates are prevented by the replay logic, not cleaned up afterward.
**How to apply it:** When you design a replay path, make sure the offsets consumed are recorded so the replay can skip them, and test for duplicates explicitly.

## 🔑 Key takeaways
- Restoring a table rolls back its results only. The processes that wrote the data still treat it as processed, which forces ad hoc backfills.
- SDP rewind rolls back every table and flow in a pipeline together, so the affected data is reprocessed as though for the first time.
- Rewind points are consistent metadata snapshots of every flow and dataset. Triggered pipelines take them between updates, and continuous pipelines choose them using graph invariants.
- Control batches skip the data each flow already consumed on replay, which prevents duplicates.
- Pinning keeps a streaming batch rewindable for up to 7 days, beyond the normal 100-batch retention.
- Auto Loader can be rewound because its rewind log indexes archived checkpoint files, since the file notifications it consumed cannot be restored.
- The next step is rewinding the pipeline definition, which includes code, metaprogramming results, parameters, SQL configurations and out-of-band controls.

## 🏛️ For Kenji
> This is your interpretation, not the author's. In architecture work, this sits where data recovery meets operational design: any stateful pipeline whose offsets, watermarks and aggregates must agree after a fix. The article also points to a governance gap, since downstream consumers cannot yet tell a rewind from an ordinary update. Which of your pipelines could you roll back as one unit, and what retention would that require?

## 📚 Reading plan
### From the article
- [Spark Declarative Pipelines rewind beta documentation](https://docs.databricks.com/aws/en/ldp/rewind) — the official reference for the feature you would actually run.
- [Meet SDP rewind feature introduction](https://community.databricks.com/t5/technical-blog/meet-sdp-rewind-an-undo-button-for-your-etl-pipelines/ba-p/166459) — the overview the author points to for a quick first look.
- [Declarative pipelines](https://docs.databricks.com/aws/en/ldp/) — the framework that flows and datasets belong to, needed before the rest makes sense.
- [Auto Loader](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/) — the source the article uses to show why rewinding a stream is hard.
- [Delta Lake protocol](https://github.com/delta-io/delta/blob/master/PROTOCOL.md) — the specification for the transaction log that the whole design builds on.
- [Table history](https://docs.databricks.com/aws/en/tables/history) — the history view and the RESTORE and time travel behavior the article compares against.
- [read_state_metadata](https://docs.databricks.com/aws/en/sql/language-manual/functions/read_state_metadata) — the lookup that lets you inspect streaming checkpoint metadata, analogous to DESCRIBE HISTORY.
### To go further
- Event sourcing and log replay — the same idea of rebuilding state from an append-only log, useful for seeing where replay-based recovery is common.
- Consistent global snapshots (the Chandy-Lamport algorithm) — the classic problem of capturing a consistent cut across many communicating processes, which is what rewind points require.
- Exactly-once processing in streaming systems — the guarantees that skip logic and idempotent batches are meant to protect during replay.

## Concepts
- [batch-stream-processing](/concepts/data/batch-stream-processing.md)
- [etl-elt-pipeline](/concepts/data/etl-elt-pipeline.md)
- [data-warehouse-lake-lakehouse](/concepts/data/data-warehouse-lake-lakehouse.md)
- [idempotency](/concepts/backend-systems/idempotency.md)
- [time-travel](/concepts/data/time-travel.md)
