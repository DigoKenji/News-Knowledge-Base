---
type: Article Summary
title: Retire your Kafka consumer loop with Amazon MSK and AWS Lambda
description: Moving a hand-built Kafka consumer to MSK and Lambda removes transport machinery, but idempotency, ordering and
  no-op logic stay yours.
resource: https://aws.amazon.com/blogs/architecture/retire-your-kafka-consumer-loop-with-amazon-msk-and-aws-lambda
tags:
- backend-systems
- event-driven-architecture
- message-queue
- dead-letter-queue
- idempotency
- serverless
- observability
- batch-stream-processing
- silent-failure
- replication-partitioning
- network-security
- encryption
- least-privilege
- identity-access-management
- infrastructure-as-code
- finops
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-09T06:47:00-03:00'
sources:
- resource: https://aws.amazon.com/blogs/architecture/retire-your-kafka-consumer-loop-with-amazon-msk-and-aws-lambda
  title: Retire your Kafka consumer loop with Amazon MSK and AWS Lambda
  author: AWS Architecture Blog
status: stable
source_url: https://aws.amazon.com/blogs/architecture/retire-your-kafka-consumer-loop-with-amazon-msk-and-aws-lambda
source: AWS Architecture
source_type: blog
published: '2026-12-07'
domain: backend-systems
concepts:
- event-driven-architecture
- message-queue
- dead-letter-queue
- idempotency
- serverless
- observability
- batch-stream-processing
- silent-failure
- replication-partitioning
- network-security
- encryption
- least-privilege
- identity-access-management
- infrastructure-as-code
- finops
selected_by: theme
content: open
complete: 'no'
notion_url: https://app.notion.com/p/431baf74172d8198ae86c336b457f051
---

## 🎯 Core thesis
Moving a hand-built Kafka consumer onto Amazon MSK and AWS Lambda turns polling, work claiming, retries, dead-lettering and housekeeping into configuration, while idempotency, ordering by business key and deciding whether an event changed anything remain your responsibility.

## 🧭 Why the author wrote it
A team that consumes Kafka into read models usually writes the same machinery each time: a poll loop, a staging table, claim workers, a status column, a sweeper, a cleanup job and lag monitoring. None of it is business logic, yet all of it must be written, deployed, operated and paged on. If the thesis holds, most of that code can be deleted, and the remaining effort goes to the correctness concerns that no managed service handles.

## Introduction
The opening paragraphs describe the machinery a hand-built consumer accumulates and the reason it is costly: none of it is business logic, but every piece still needs to be written, deployed, operated and monitored. The author says some of it disappears on a managed consumer and some does not. The article covers which pieces move to a purpose-built service, three Lambda event source mapping behaviors that are easy to get wrong (two of which fail without an error), and a networking misconfiguration that can stall consumption silently. The behaviors were measured against a live cluster, and an accompanying repository deploys the pattern.

The "What you'll learn" list promises five outcomes: how each hand-built piece maps to a managed building block; why filter criteria match the message value and never Kafka headers; why only an Amazon S3 on-failure destination carries the failed record; how to turn on per-record failure isolation and what a retry redelivers; and why the networking requirement changes with the scaling mode. The author assumes familiarity with Kafka consumer groups and offsets.

### Consumer lag
Consumer lag is how far a consumer group is behind the newest messages on a topic. The hand-built design has to measure this itself, because nothing else reports it. In the managed model it is exposed as a metric (OffsetLag in Amazon CloudWatch), so the team keeps the alarm thresholds but not the measuring code. The article treats lag as the signal that replaces the monitoring the team used to build.

> 🔎 Added context: Kafka consumer groups are sets of consumers that share a topic's partitions, and each group records how far it has read in each partition (its offset). The article assumes this background rather than explaining it.

## The starting point
Before the migration, the same work runs as code the team owns. The article shows a hardened version of that design: one inbox table per topic with row claiming, instead of a shared table that failed first. An in-house service consumes two topics, orders and shipments. A poll loop with per-partition worker threads reads events, and an inbox writer persists each one. A claim loop selects rows with SELECT ... FOR UPDATE SKIP LOCKED so that instances pull disjoint work. Scheduled sweeper, cleanup and retry jobs rescue abandoned rows, delete processed ones and re-drive failures. Only the projection handlers carry business logic.

The inbox and read-model tables share one relational store, so that store holds four kinds of state at once: queue, claim, retry and intake (every event received, including those never processed). Every piece of the service is code the team writes, deploys, monitors and is paged for.

> 🔎 Added context: The diagram described here is an image and is not in the extracted text; the description above comes from the article's surrounding sentences.

### Row claiming
Row claiming lets several instances of a worker pull work from one table without handing the same row to two of them. SELECT ... FOR UPDATE SKIP LOCKED locks the rows one instance selects and skips rows another instance already holds, so the instances get disjoint work. The hand-built design needs this because it has no broker-level assignment. The managed model removes it entirely, which is what the table in the next section shows.

> ❌ **Anti-pattern — shared intake table:** one relational store holds the queue, claim, retry and intake state for every topic. **Why people do it:** not stated in the article. **Consequence:** the store must serve four kinds of state at once, and the article describes this shared table as the design that failed first. **Fix:** give each topic its own inbox table, as the hardened design does, or move the queue, claim and retry work to the broker and the event source mapping.

## Solution overview
The pattern is one Lambda event source mapping per Kafka topic, one function per topic, and one Amazon DynamoDB read model per topic. Failed records are captured whole in Amazon S3, and lag is alarmed through Amazon CloudWatch. The scope is stateless projection: each event is processed on its own, and durable state lives in the datastore. Stateful projection (aggregation, windowing, stream joins) belongs on Amazon Managed Service for Apache Flink and is out of scope. An accompanying repository on AWS Samples deploys the pattern so the results can be reproduced.

The article then gives a table that maps each hand-built concern to the managed service that replaces it, and to the part that remains the team's:

| Concern | Purpose-built service | What stays yours |
|---|---|---|
| Durable landing | Amazon MSK topic and retention | Retention versus archive policy |
| Claiming work | Event source mapping partition assignment | Aligning the business key with the partition key |
| Retry state and failure isolation | ReportBatchItemFailures plus an Amazon S3 on-failure destination | Classifying retryable versus poison |
| Intake filtering | Event source mapping filter criteria | Putting the discriminator in the payload |
| Housekeeping | DynamoDB Time to Live (TTL) and Amazon S3 lifecycle | Retention decisions, not cron jobs |
| Per-topic operational control | Event source mapping enable, disable, batch size, pollers | Runbook and throttling policy |
| Orphan sweeper | Nothing: the state it swept ceases to exist | Nothing |
| Consumer lag monitoring | Amazon CloudWatch OffsetLag | Alarm thresholds |
| Idempotency, ordering, no-op detection | Nothing | You own it |

The sweeper is the clearest example. It exists because a row can be claimed and then abandoned when a worker stops unexpectedly. In the managed model there is no claim state to abandon. If an invocation fails, the offset is not committed and the records are redelivered, so Kafka offset tracking does that job. The last three rows of the table are the point of the article: they do not move to a managed service, and the later sections explain why.

### Stateless projection
A stateless projection handles each event on its own and writes the result to a datastore, with no memory of earlier events held by the consumer. This is the scope the pattern supports. Its durable state lives in DynamoDB, which is what lets Lambda and the event source mapping be stateless too.

### Stateful projection
A stateful projection combines events over time, through aggregation, windows or joins across streams. The article places it on Amazon Managed Service for Apache Flink and excludes it from the pattern. The boundary matters because the pattern keeps no state between events beyond the datastore.

## Prerequisites
This pattern deploys against an existing Amazon MSK cluster and topics that you bring. The article lists these as requirements to meet before deploying:

> 📋 **Checklist — Prerequisites**
> - [ ] An Amazon MSK cluster with AWS Identity and Access Management (IAM) authentication. We tested on Amazon MSK Provisioned; Amazon MSK Serverless is also a supported event source. The Lambda execution role is the Kafka client identity, so there is no secret to store or rotate.
> - [ ] One Kafka topic per projection, each created with two or more partitions. Event pollers are capped at the partition count, so a single-partition topic cannot process concurrently.
> - [ ] A cluster security group that allows port 9098 from itself. The event source mapping creates network interfaces in the cluster's subnets and security group, not the function's.
> - [ ] An Amazon S3 gateway endpoint in the cluster's virtual private cloud (VPC) for on-failure delivery. Gateway endpoints have no hourly or data charge.
> - [ ] Topic retention that covers your recovery window, for the reason in the replay section.

### Amazon MSK
Amazon MSK is AWS's managed Apache Kafka service. In this pattern it keeps the durable log of events, and retention on the topic defines how long the team can replay. The article tested on the Provisioned form and notes that Serverless is also a supported event source. The Lambda execution role acts as the Kafka client identity through IAM, which removes the need to store or rotate a Kafka secret.

### Event source mapping
An event source mapping is the Lambda resource that polls a stream or topic and invokes the function with batches of records. In this design it replaces the poll loop, the claim loop and the worker threads. Its settings, such as enable and disable, batch size and the number of pollers, are the operational controls the team keeps.

> 🔎 Added context: The article's only commands, the clone and variables-file steps, are not in the extracted text, so the deployment steps below are described rather than reproduced.

Partition count also limits concurrency: pollers are capped at the number of partitions, so a topic with one partition cannot process in parallel.

## Deploy the sample
The article's deploy steps clone the accompanying repository from AWS Samples, copy its example variables file from the repository root, and fill in six values from the cluster: the cluster Amazon Resource Name (ARN), the IAM bootstrap brokers, the VPC ID, the private subnet IDs, the cluster security group ID and the topic names. Then it deploys. The apply takes about 12 minutes. The event source mappings account for almost all of it, at roughly 11 minutes each, created in parallel. A mapping that reports Creating for ten minutes is behaving normally.

The test producer runs inside the VPC, so no bastion host or VPN is needed. Each scenario run prints what to expect and where to look. After a run, the article says to check three places: the ledger and read-model tables in DynamoDB; the FilteredOutEventCount metric in Amazon CloudWatch, dimensioned by EventSourceMappingUUID; and the failures bucket, whose name terraform output failure_bucket prints.

### Infrastructure as code
The sample is deployed with Terraform, and the same files define the tables, alarms, functions, roles, mappings and buckets. Keeping them in version-controlled files lets the stack be applied and destroyed in a repeatable way. The article's cleanup section depends on this, since terraform destroy removes the whole pattern stack.

### Observability
The article uses Amazon CloudWatch for two checks: lag through OffsetLag, and event-level counters such as FilteredOutEventCount. Both are signals the team reads after a run and the basis for its alarms. The article's table lists CloudWatch OffsetLag as the managed replacement for the team's hand-built lag monitoring.

## Filter on the message value, not Kafka headers
Many topics carry a mix of event types, and a projection handles only a subset. The intuitive move is to filter unwanted types at the mapping, so the function never runs for them. That works with one constraint the article says is often missed: filter criteria match the message value only. There is no header equivalent.

A team that stamps its event type into a Kafka header and writes a filter that expects it to match gets silence: no error, no warning and no lag. In the sample, a header-typed event produced no invocation, not even a START log line. The read model was unchanged, and FilteredOutEventCount was 1. The filtered record's offset was committed, so no backlog accumulates to reveal the problem later. The only trace is a metric the team may not be watching yet.

If the discriminator lives in a header, the article gives three options: have the producer also write it into the value, filter inside the handler, or use one topic per type. Filtering also applies only to UTF-8 JSON or plain-string values. Avro and Protobuf bodies need the schema registry path.

> ❌ **Anti-pattern — header-based filter criteria:** a filter expression that reads a Kafka header, expecting it to match the event type. **Why people do it:** the article describes teams that stamp the event type into a Kafka header. **Consequence:** the filter matches nothing; the function is never invoked, the read model stalls silently, and the only trace is FilteredOutEventCount. **Fix:** put the discriminator in the message value, filter in the handler, or give each type its own topic.

### Filter criteria
Filter criteria are rules on the event source mapping that decide which records reach the function. They are the managed replacement for an intake filter in the handler. The article's constraint is that they read the value of the message, and only for UTF-8 JSON or plain-string payloads. The practical consequence is that the producer must put the discriminator in the payload, which is why the responsibilities table lists it under "What stays yours".

## Turn on per-record failure isolation
Whole-batch retry is the default. If the function raises on one record, Lambda retries the entire batch until it succeeds or the records expire. Per-record isolation, where only the failing record is retried and the rest commit, needs two things: the mapping must be configured with ReportBatchItemFailures, and the function must return the offsets it could not process.

The article says the sample's handler collects failures rather than raising, so one bad record cannot fail its batch. The handler takes the parsed batch, uses a per-topic dedup table called the ledger, and calls a projection function that turns one record into a read-model update. The handler code is not in the extracted text, so its details are not reproduced here.

The response shape is where the setting is most often lost silently. For Kafka sources the identifier is an object, not the plain string used by Amazon Kinesis, Amazon DynamoDB Streams and Amazon SQS. An identifier that Lambda cannot match against the invoked event is treated as a failure, and the whole batch is retried, which is exactly the behavior the setting exists to prevent. An Amazon MSK event source mapping also caps the function timeout at 14 minutes rather than the usual 15.

The sample reports every exception as a failure, so a malformed record uses up its full retry budget before it reaches the Amazon S3 destination. In the team's own handler, the article recommends splitting permanent errors from transient ones. A permanent error is parked: a parked record is not retried and does not reach the on-failure destination. So if the payload is needed later, the handler must write it to a separate poison store before parking the record.

> ❌ **Anti-pattern — plain-string identifier for Kafka:** returning the identifier in the plain-string shape used by Kinesis, DynamoDB Streams or SQS. **Why people do it:** the shape is familiar from other event sources. **Consequence:** Lambda cannot match the identifier, treats it as a failure, and retries the whole batch, so per-record isolation is silently lost. **Fix:** return the object shape that Kafka sources require.

> ❌ **Anti-pattern — reporting every exception as a failure:** catching all exceptions and adding every failed record to the failure list. **Why people do it:** the sample does this, so it is the simplest handler to write. **Consequence:** a malformed record uses its full retry budget before it reaches the on-failure destination, which slows the topic for no gain. **Fix:** separate permanent errors (park them, after saving the payload) from transient ones (report them as failures and let them retry).

## Understand what a retry redelivers
Delivery is at-least-once. A retry is narrower than the documentation might suggest: it resumes from the lowest reported failed offset and redelivers to the end of that batch, not to the end of the partition. The article measured this with a 10-record run and a poison record in the middle of the batch. The measured results table is not in the extracted text, so the figures are not reproduced.

What the article does state is that offsets 14 and 15 waited until the poison record exhausted its retries. The scope of a poison record is bounded by batch_size. Head-of-line blocking is real, but it is bounded by the retry budget rather than indefinite. Turning on bisect_batch_on_function_error splits the failing batch, so a healthy record ends up in a batch of one that succeeds on its own instead of being grouped forever with a record that always fails. The article adds that this is why idempotency is load-bearing rather than advisory, which the responsibilities section returns to.

### At-least-once delivery
At-least-once delivery means every record is delivered one or more times, so duplicates are possible after a retry. The consumer must therefore tolerate seeing the same record twice. The article's retry behavior is an example: records that already succeeded in a batch can come back when a later record in that batch fails.

### Poison record
A poison record is one that always fails processing, however often it is retried. It blocks the records after it in the same batch until its retry budget runs out. Batch size limits how many good records it can hold up, and bisecting the batch lets the good ones proceed.

## Capture failed records where you can act on them
When a record exhausts its retries, the destination chosen decides whether the team keeps the record or only a pointer to it. An Amazon SQS or Amazon Simple Notification Service (Amazon SNS) destination receives metadata about the failed batch: topic, partition, offsets and timestamps. Only Amazon S3 receives the entire record, payload included.

The article shows the difference with an example. Metadata alone would tell you only that something between offsets 3 and 6 failed, and you would have to go back to Kafka to find out what, if it is still within retention. With Amazon S3 you also get the record, and the defect is visible in the payload: the failed record had no id field, which is why the handler raised. A runbook that says to redrive records from the dead-letter queue cannot work against Amazon SQS, because the records are not there. The article notes that a Kafka topic is also a valid destination.

> ❌ **Anti-pattern — assuming the queue holds the records:** routing failures to an Amazon SQS or SNS destination and writing a runbook that redrives the failed records from it. **Why people do it:** a dead-letter queue is the familiar pattern, and the runbook assumes it holds the payload. **Consequence:** the metadata cannot be redriven, and the cause must be found by going back to Kafka within retention. **Fix:** use an Amazon S3 on-failure destination for the whole record, or a Kafka topic.

### Dead-letter queue
A dead-letter queue is a separate queue where undeliverable or repeatedly failing messages are placed so they stop blocking the main flow. The article contrasts two forms: an SQS or SNS destination that keeps metadata only, and an Amazon S3 destination that keeps the full record. Only the second supports the redrive runbook the team needs.

## Secure the failed-record bucket
The Amazon S3 destination stores whole records, so the bucket is as sensitive as the topic itself, including any personally identifiable information (PII). The sample blocks public access, encrypts with server-side encryption using Amazon S3 managed keys (SSE-S3), denies requests that do not use TLS, and expires records after 30 days. For production data, the article recommends server-side encryption with AWS Key Management Service (AWS KMS) keys (SSE-KMS) and a customer managed key. The DynamoDB tables already use a customer managed AWS KMS key. Each topic has its own execution role, scoped to that topic and its consumer group. Port 9098 carries TLS with IAM authentication.

### Server-side encryption
Server-side encryption means Amazon S3 encrypts objects at rest, so the team does not have to encrypt them in the application. The article contrasts the sample's SSE-S3, where Amazon S3 manages the keys, with SSE-KMS using a customer managed key, where the team controls the key and its policy. For records that contain PII, the article's recommendation is the second.

### Least privilege per topic
Each topic gets its own execution role scoped to that topic and its consumer group. Under this design each role reaches only its own topic and consumer group. The article states the scope but gives no further rationale.

## Match the networking to the scaling mode
This is the section that can cost the most time, because nothing raises an error: the mapping can keep polling the cluster while the function is never invoked. The requirement changes with the scaling mode:
- **On-demand mode:** the mapping invokes the function over a path through the VPC. A private-subnet deployment needs a NAT gateway or AWS PrivateLink endpoints for Lambda and AWS Security Token Service (AWS STS).
- **Provisioned mode:** Lambda handles that connection itself, and neither a NAT gateway nor the endpoints is required.

Both intuitive workarounds fail. The function always runs in a Lambda-managed VPC, so keeping it out of your VPC changes nothing. A gateway endpoint serves the handler's own egress, not the invoke path. A gateway-only design in on-demand mode can poll the cluster but has no path to invoke the function. The sample uses provisioned mode for this reason. It costs one Event Poller Unit (about USD 0.185 per hour) in exchange for no NAT gateway to build, pay for or tear down.

> ❌ **Anti-pattern — gateway-only networking in on-demand mode:** designing the private subnets with only the S3 gateway endpoint and expecting the mapping to invoke the function. **Why people do it:** not stated in the article. The design already includes a gateway endpoint for on-failure delivery, and the article notes that gateway endpoints carry no charge. **Consequence:** the mapping polls the cluster, the function is never invoked, and no error is raised. **Fix:** use provisioned mode, or add NAT or PrivateLink endpoints for Lambda and AWS STS in on-demand mode.

> ❌ **Anti-pattern — moving the function out of the VPC to fix invocation:** keeping the function outside your VPC as the fix for the invoke path. **Why people do it:** not stated in the article.**Consequence:** nothing changes, because the function already runs in a Lambda-managed VPC. **Fix:** change the scaling mode or the endpoints, as above.

### Event Poller Unit
An Event Poller Unit is the capacity unit in provisioned mode that the event source mapping uses to poll the cluster and invoke the function. The article prices one unit at about USD 0.185 per hour, and the Cost section treats it as the pattern's only fixed charge beyond the usage-billed services.

> 🔎 Added context: The unit's exact internal role is not described in the article; this section relies only on the article's pricing and its use in the sample.

### Scaling mode
The scaling mode of the event source mapping decides how Lambda reaches the cluster and invokes the function. On-demand mode invokes through the team's VPC and so needs network paths; provisioned mode handles the connection itself. The choice changes the networking the team must build, which is why the article treats them together.

## What stays your responsibility
The pattern replaces polling, claiming, retrying, dead-lettering, housekeeping and lag monitoring. It does not replace the following, and no managed setting decides them for you.

### Idempotency
Because a retry redelivers records that already succeeded, the handler can see the same record more than once. The sample keeps a dedup and attempt ledger per topic, keyed on topic, partition and offset. The article asks the reader to scope that key precisely: it suppresses redelivery of the same record by the same consumer group. The guarantee holds within one incarnation of a topic, not as a universal identity. Offsets reset when a topic is rebuilt, compaction discards intermediate offsets, and a change in partition count moves an entity to a different partition. For correctness across a rebuild, dedup on a business key in the payload, with the offset as a tie-break.

> ❌ **Anti-pattern — dedup on offset alone:** using topic, partition and offset as the only identity of an event. **Why people do it:** not stated in the article. **Consequence:** after a topic rebuild, compaction or a partition-count change, the same business event can arrive under a new offset and be processed twice, or a different event can reuse an old offset and be skipped. **Fix:** dedup on a business key in the payload, using the offset as a tie-break.

### Ordering by business key
One poller per partition preserves order within a partition. Two invocations can touch the same entity only if that entity's events land on different partitions. Aligning the partition key with the business key therefore decides whether concurrent writes to one entity are possible. No service makes that choice for the team.

> ❌ **Anti-pattern — partition key unrelated to the business key:** partitioning events by a key that does not match the entity the read model is keyed on. **Why people do it:** not stated in the article. **Consequence:** two invocations can write the same entity concurrently, and the managed mapping cannot prevent it. **Fix:** align the partition key with the business key, as the table's "Claiming work" row requires.

### No-op detection and out-of-order protection
Precedence gating on a source timestamp is application logic. The sample implements it as a DynamoDB conditional write that applies only when the stored timestamp is older than the incoming one. This replaces SELECT ... FOR UPDATE without a lock. The article's code for this write is not in the extracted text.

A record rejected by that condition is a no-op and must not be reported as a batch item failure. If it were, the mapping would retry a record that is correctly being ignored.

> ❌ **Anti-pattern — reporting a rejected write as a failure:** returning the record's offset as a batch item failure when the conditional write rejects it as stale. **Why people do it:** a rejected write looks like an error in the handler. **Consequence:** the mapping retries a record that is correctly being ignored, which adds load and can delay the batch. **Fix:** treat the conditional-check rejection as a successful no-op and do not report it.

### Replay within the retention window
Kafka retention is the replay window, and that changes what recoverability means. With a staging table, recoverability was independent of Kafka because the events were already in the team's database. Without one, recoverability equals the retention window. Processing broken for 15 days against 14-day retention is an unrecoverable gap. The article lists the responses in order of preference: own a raw archive in Amazon S3, mirror the topic into one the team controls, or accept the window as a recovery-time budget enforced by the lag alarm.

A starting position of AT_TIMESTAMP lets a new mapping replay from a point in time within retention. It needs a consumer group that has never consumed, because Lambda ignores the starting position when the group already has committed offsets. A blue-green replay also needs its own dedup ledger. Sharing the live one makes every record the live path already processed look like a duplicate, so the rebuild produces almost nothing.

The article flags one alarm detail that costs time. OffsetLag is dimensioned by FunctionName. Every opt-in event source mapping metric, including FilteredOutEventCount and OnFailureDestinationDeliveredEventCount, is dimensioned by EventSourceMappingUUID instead. An alarm written by analogy with the lag alarm matches nothing and sits in INSUFFICIENT_DATA permanently, which looks exactly like a system that never fails.

> ❌ **Anti-pattern — replay sharing the live dedup ledger:** running a blue-green rebuild against the ledger the live consumer uses. **Why people do it:** not stated in the article. **Consequence:** records the live path already processed are treated as duplicates, and the rebuild produces almost nothing. **Fix:** give the replay its own dedup ledger.

> ❌ **Anti-pattern — alarm dimensioned by the wrong key:** writing an alarm for an opt-in mapping metric with the FunctionName dimension, copied from the lag alarm. **Why people do it:** the lag alarm is the first one written, and the dimension looks the same. **Consequence:** the alarm matches no data and stays in INSUFFICIENT_DATA, which looks like a healthy system. **Fix:** dimension opt-in mapping metrics by EventSourceMappingUUID.

## Cost
The pattern's own resources cost almost nothing when idle. Lambda and DynamoDB are usage-billed, Amazon S3 holds only failed records, and provisioned mode adds one Event Poller Unit at about USD 0.185 per hour (USD 4.44 per day). The cluster is the expensive part, and the pattern does not create it: two kafka.t3.small brokers cost about USD 2 per day. The rates are for the US East (N. Virginia) Region. The article tells the reader to check the AWS Lambda and Amazon MSK pricing pages before relying on these figures.

## Clean up
Destroy the pattern stack before the cluster, because its network interfaces block subnet deletion and linger for a few minutes. terraform destroy removes the tables, alarms, functions and roles, and schedules the AWS KMS key for deletion (7 days). It also deletes the failures bucket, and the failed records in it are lost permanently, so the reader should copy out what they need first.

> ❌ **Anti-pattern — destroying the cluster first:** deleting the Amazon MSK cluster before the pattern stack. **Why people do it:** not stated in the article. **Consequence:** the network interfaces that the mapping created remain in the subnets, block subnet deletion and linger for a few minutes. **Fix:** destroy the pattern stack first, then the cluster.

> 📋 **Checklist — before running terraform destroy**
> - [ ] Copy out any failed records you need from the failures bucket, because the destroy deletes them permanently.
> - [ ] Destroy the pattern stack before the cluster.

## Conclusion
The transport half of a hand-built consumer, which is the poll loop, the claim protocol, the sweeper and the cleanup job, becomes configuration. The correctness half, which is idempotency, ordering by business key and deciding whether an event changed anything, stays with the team, exactly as hard as it was. The article also covers three event source mapping behaviors that are easy to get wrong: filtering reads the value and never a header; only Amazon S3 preserves the failed record; and per-record isolation is off until it is turned on and the right identifier shape is returned. The article's suggested next step is to deploy the repository against a non-production topic, run the test producer scenarios and read the ledger table to watch each behavior happen.

## 🧠 Mental models
### The transport and correctness split
**The model:** a consumer pipeline has two halves. The transport half (polling, claiming, retrying, dead-lettering, housekeeping and lag monitoring) can move to configuration. The correctness half (idempotency, ordering and deciding whether an event changed anything) cannot.
**How to apply it:** for each piece of consumer code, ask whether a managed setting does the job. If none does, it is yours to own, test and document.

### Recoverability equals retention
**The model:** when the staging table is gone, the topic's retention window is the only replay window the team has. An outage longer than retention cannot be recovered from Kafka.
**How to apply it:** set retention against the longest outage you must recover from, or archive the raw events in Amazon S3 or a mirrored topic. Treat the lag alarm as the enforcement of that recovery-time budget.

### Silent configurations need their own signal
**The model:** several of the article's failures raise no error. A header filter, a plain-string identifier and a networking gap each leave the mapping running with nothing invoked, and the only evidence is a metric or a stalled read model.
**How to apply it:** for every configuration that can fail silently, decide which metric or alarm will show it, and dimension that alarm by the key the metric actually uses.

## 🔑 Key takeaways
- Event source mappings replace the poll loop, claim protocol, retries, dead-lettering and sweeper, but idempotency, ordering and no-op detection stay with the team.
- Filter criteria read only the message value. A filter that reads a Kafka header matches nothing and fails silently, and FilteredOutEventCount was the only trace in the article's test.
- Only an Amazon S3 on-failure destination keeps the whole failed record. An SQS or SNS destination keeps metadata, so a redrive runbook needs S3 or a Kafka topic.
- Per-record failure isolation needs both ReportBatchItemFailures and the object-shaped identifier that Kafka sources require. A wrong shape makes the whole batch retry.
- In on-demand mode the mapping needs a path through the VPC to invoke the function, and a gateway endpoint does not provide it. Provisioned mode avoids that requirement at about USD 0.185 per hour.
- Dedup on the offset alone breaks across topic rebuilds, compaction and partition-count changes. Dedup on a payload business key, using the offset as a tie-break.
- Retention is the replay window. Without a staging table, an outage longer than retention is unrecoverable unless the raw events are archived or mirrored.

## 🏛️ For Kenji
This is your interpretation, not the author's. In an architect's work, the useful split is between the transport half, which a managed service can own, and the correctness half, which the architecture must assign to a team and a test. When you review a Kafka-to-read-model design, check who owns idempotency, the business-key partition alignment and the archive decision, since the article shows that none of them move automatically. The question it raises: if your topic retention is 14 days, what recovery-time budget have you agreed, and who owns the raw-event archive that would extend it?

## 📚 Reading plan
### From the article
- No links survived in the extracted text. The article names "Using Lambda with Amazon MSK" and the AWS Samples repository, and these are listed below without URLs.

### To go further
- Using Lambda with Amazon MSK (AWS documentation) — the service behaviors that the pattern depends on, which the article points to at the end.
- AWS Samples repository for this pattern — deploys the pattern so each result can be reproduced against a non-production topic.
- AWS Lambda and Amazon MSK pricing pages — the rates in the Cost section, which the article says to check before relying on them.
- Amazon Managed Service for Apache Flink — the service the article assigns to stateful projection, which is out of scope for this pattern.
- Kafka consumer groups and offsets — the prerequisite the article assumes, needed to follow the replay and dedup sections.

## 🔗 Concepts
- [Event-driven architecture](/concepts/architecture/event-driven-architecture.md)
- [Message queue and asynchronous messaging](/concepts/backend-systems/message-queue.md)
- [Dead-letter queue](/concepts/backend-systems/dead-letter-queue.md)
- [Idempotency](/concepts/backend-systems/idempotency.md)
- [Serverless](/concepts/cloud-infra/serverless.md)
- [Observability (logs, metrics, traces)](/concepts/cloud-infra/observability.md)
- [Batch vs stream processing](/concepts/data/batch-stream-processing.md)
- [Silent failure](/concepts/backend-systems/silent-failure.md)
- [Replication and partitioning (sharding)](/concepts/backend-systems/replication-partitioning.md)
- [Network security controls (firewalls, segmentation, IDS/IPS)](/concepts/security/network-security.md)
- [Encryption](/concepts/security/encryption.md)
- [Least privilege and defense in depth](/concepts/security/least-privilege.md)
- [Identity and access management (IAM)](/concepts/security/identity-access-management.md)
- [Infrastructure as code](/concepts/cloud-infra/infrastructure-as-code.md)
- [FinOps and cloud cost](/concepts/cloud-infra/finops.md)
