---
type: Article Summary
title: Retire your Kafka consumer loop with Amazon MSK and AWS Lambda
description: Managed Kafka triggers remove consumer plumbing, but idempotency, ordering and no-op detection remain
  your responsibility.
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
complete: 'yes'
notion_url: https://app.notion.com/p/431baf74172d8198ae86c336b457f051
---
## 🎯 Core thesis
Moving a hand-built Kafka consumer onto Amazon MSK and AWS Lambda event source mapping removes the polling, claiming, retry, dead-lettering and housekeeping code you operate, but idempotency, ordering by business key and no-op detection stay yours.

## 🧭 Why the author wrote it
A team that consumes Kafka into read models usually writes the same machinery each time: a poll loop, a staging table, claim workers, attempt tracking, a sweeper, a cleanup job and lag monitoring. None of that is business logic, yet every piece must be written, deployed, operated and paged on. If the thesis is right, most of that machinery becomes configuration, and the remaining effort concentrates on the correctness decisions that no managed setting makes.

## Introduction
> 🔎 Added context: the article opens with these paragraphs before its first heading, so the title above is added for structure. The sections that follow keep the article's own order.

The article begins with the list of machinery a consumer tends to accumulate: a poll loop, a staging table events land in, worker threads that claim rows, a status column tracking attempts, a sweeper for abandoned rows, and a cleanup job. Lag monitoring is included because nothing else reports it. The author's point is that none of this is business logic, but each piece still costs deployment and operational effort.

The article then says that some of this disappears under a managed consumer and some does not. It promises three event source mapping behaviors that are easy to get wrong, two of which fail without an error. It also says that the filtering, failure-handling and replay behaviors were measured against a live cluster, and that an accompanying repository deploys the pattern.

### Amazon Managed Streaming for Apache Kafka (Amazon MSK)
Amazon MSK is AWS's managed Apache Kafka service, where AWS runs the brokers and you bring your topics, producers and consumers. In this pattern the topic itself is the durable landing point for events, which replaces the staging table of the hand-built design. Retention on the topic decides how far back you can replay. The article assumes you already understand consumer groups and offsets.

### Event source mapping
An event source mapping is the Lambda-managed poller that reads a stream or queue and invokes your function with batches of records. For Kafka it runs pollers per partition, up to the partition count. You configure batch size, starting position, scaling mode, filter criteria and failure handling, while AWS owns the polling loop. Each mapping is its own resource with a UUID, and that UUID is the dimension for several of its metrics, which matters later in the article.

### Consumer lag
> 🔎 Added context: consumer lag is the distance between the newest offset in a partition and the offset the consumer group has committed. A growing lag means the consumer is falling behind the producers.

The article says nothing else reports lag for a hand-built consumer, so you must build the monitoring yourself. With a managed mapping, lag is exposed as a CloudWatch metric, OffsetLag, and the article treats the alarm thresholds as the part that stays yours.

## The starting point
Before the migration, the same work runs as code you own. The article's Figure 1 shows a hardened version of that design, with one inbox table per topic and row claiming rather than the shared table that failed first. The figure caption reads: "A hand-built Kafka consumer, where one relational store holds queue, claim, retry, and intake state and the sweeper, retry job, and worker threads contend for the same rows."

An in-house service consumes the orders and shipments topics. A poll loop with per-partition worker threads reads events, an inbox writer persists each one, and a claim loop selects rows so that instances pull disjoint work. Scheduled sweeper, cleanup and retry jobs rescue abandoned rows, delete processed ones and re-drive failures. Only the projection handlers contain business logic. Every other piece is code you write, deploy, monitor and page on.

### Hand-built consumer state
The inbox and read-model tables share one relational store, so that store holds four kinds of state at once. The first is queue state, the events waiting to be processed. The second is claim state, which records which instance is working on which row. The third is retry state, the attempts and failures for each event. The fourth is intake state, a record of every event received, including those never processed. Mixing all four in one store is what makes the sweeper, retry job and workers contend for the same rows.

### Row claiming with SELECT ... FOR UPDATE SKIP LOCKED
This is a relational-database technique for work queues. Each instance runs a select with `FOR UPDATE` to lock rows, and `SKIP LOCKED` makes it pass over rows another instance has already locked. The result is that several instances pull disjoint work without waiting on each other. The cost is that claimed rows need a status and an owner, and that state must be cleaned up when a worker disappears. The article's hardened version keeps this technique but moves each topic into its own inbox table.

### Orphan sweeper
A sweeper is a scheduled job that finds rows claimed by a worker that stopped unexpectedly and releases them. It exists only because claim state exists. If a worker dies while holding a claim, the row stays stuck until the sweeper resets it. The article returns to this component later, because it is the clearest example of machinery that disappears under a managed consumer.

> ❌ **Anti-pattern — shared store for queue, claim, retry and intake:** one relational store holds all four kinds of state, and the sweeper, retry job and worker threads contend for the same rows. **Why people do it:** the article does not say; a single store is the simplest starting point. **Consequence:** the hand-built design "failed first" in this shared form, and the article's hardened version moves to one inbox table per topic. **Fix:** give each topic its own inbox table with row claiming, and keep queue, claim, retry and intake state separated.

## Solution overview
The pattern is one Lambda event source mapping per Kafka topic, one function per topic, and one Amazon DynamoDB read model per topic. Failed records are captured whole in Amazon S3, and Amazon CloudWatch alarms on consumer lag. The scope is stateless projection, where each event is processed on its own and durable state lives in the datastore. Stateful projection, meaning aggregation, windowing and stream joins, belongs on Amazon Managed Service for Apache Flink and is out of scope.

Figure 2 in the article shows the pattern applied to two topics, orders and shipments. Its caption reads: "Reference architecture with one event source mapping, function, and read model per topic, where failed records land whole in Amazon S3 and Amazon CloudWatch alarms consumer lag."

### Concern-to-service mapping
The article's table maps each hand-built concern to the managed service that replaces it, and to the part that stays yours.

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

The three bottom rows are the point of the article: they do not move. The sweeper row is the cleanest illustration. A row can be claimed and then abandoned when a worker stops, but in the managed model there is no claim state to abandon. If an invocation fails, the offset is not committed and the records are redelivered, so Kafka offset tracking does that job.

### Stateless projection versus stateful processing
The article limits the pattern to stateless projection because each event is handled alone. Aggregation, windowing and joins across streams need state held by the processing layer, not only by the datastore. For those workloads the article points to Amazon Managed Service for Apache Flink, which it treats as a different tool.

## Prerequisites
This pattern deploys against an existing Amazon MSK cluster and topics that you bring. The prerequisites are:

- An Amazon MSK cluster with AWS Identity and Access Management (IAM) authentication. The article tested on Amazon MSK Provisioned and says Amazon MSK Serverless is also a supported event source. The Lambda execution role acts as the Kafka client identity, so there is no secret to store or rotate.
- One Kafka topic per projection, each with two or more partitions. Event pollers are capped at the partition count, so a single-partition topic cannot process concurrently.
- A cluster security group that allows port 9098 from itself. The event source mapping creates network interfaces in the cluster's subnets and security group, not in the function's.
- An Amazon S3 gateway endpoint in the cluster's virtual private cloud (VPC) for on-failure delivery. Gateway endpoints have no hourly or data charge.
- Topic retention that covers your recovery window, for the reason given in the replay section.

> ❌ **Anti-pattern — single-partition topic:** a topic with one partition for a projection. **Why people do it:** the article does not say. **Consequence:** pollers are capped at the partition count, so the topic cannot process concurrently. **Fix:** create each projection topic with two or more partitions.

### Deploy the sample
Clone the accompanying repository from AWS Samples and, from its root, copy the example variables file:

```bash
cp terraform/prereq.auto.tfvars.example terraform/prereq.auto.tfvars
```

**What this does:**
- Copies the example variables file so the real values live in a separate file.
- Runs from the repository root, because the path is relative to it.
- The file carries the six cluster-specific values that the next step asks you to fill in.

Fill in six values from your cluster: the cluster Amazon Resource Name (ARN), the IAM bootstrap brokers, the VPC ID, the private subnet IDs, the cluster security group ID, and your topic names. Then deploy:

```bash
cd terraform
terraform init
terraform apply
```

**What this does:**
- Moves into the Terraform directory, where the sample's infrastructure definition lives.
- Initializes the Terraform working directory, downloading providers and modules.
- Applies the configuration, creating the tables, functions, mappings, alarms and roles.

> 🔎 Added context: Terraform is an infrastructure-as-code tool that declares cloud resources in files and applies them. The sample uses it so every resource is reproducible.

The apply takes about 12 minutes. The event source mappings account for nearly all of that, at roughly 11 minutes each, and they are created in parallel. A mapping that reports Creating for ten minutes is behaving normally.

The test producer runs inside the VPC, so you need no bastion host or VPN. Each scenario run prints what to expect and where to look:

```bash
./scripts/run_demo.sh matching # one event, one read-model item
./scripts/run_demo.sh header_only # filtered out; the function is never invoked
./scripts/run_demo.sh isolation # 5 processable records and 1 poison record, mid-batch
```

**What this does:**
- Runs the `matching` scenario, which sends one event that should produce one read-model item.
- Runs the `header_only` scenario, where the event is filtered out and the function is never invoked.
- Runs the `isolation` scenario, which sends five processable records and one poison record in the middle of a batch.

After a run, check three places: the ledger and read-model tables in DynamoDB, the FilteredOutEventCount metric in Amazon CloudWatch (dimensioned by EventSourceMappingUUID), and the failures bucket, whose name the Terraform output `failure_bucket` prints.

## Filter on the message value, not Kafka headers
Many topics carry a mix of event types, and a projection handles only a subset of them. The intuitive move is to filter unwanted types at the mapping, so the function never runs for them. That works, with one constraint that is often missed: filter criteria match the message value only.

```json
{ "value": { "eventType": ["OrderPlaced"] } }
```

**What this does:**
- The pattern is matched against the record's `value`, so the discriminator must live in the message body.
- The `eventType` key is the field the filter tests, here matched against the one allowed value `OrderPlaced`.
- Nothing in the pattern refers to Kafka headers, because there is no header equivalent.
- The article's point is that the same intent written against a header matches nothing.

There is no header equivalent. A team that stamps its event type into a Kafka header and writes a filter expecting it to match gets silence: no error, no warning, no lag. In the sample, a header-typed event produced no invocation, not even a START log line, the read model was unchanged, and FilteredOutEventCount was 1. The filtered record's offset was committed, so no backlog builds up to reveal the problem later. The only trace is a metric you may not be watching yet.

If your discriminator lives in a header, the article gives three options: have the producer also write it into the value, filter inside the handler, or use one topic per type. Filtering also applies only to UTF-8 JSON or plain-string values. Avro and Protobuf bodies need the schema registry path.

> ❌ **Anti-pattern — header-based filter criteria:** a filter that expects a Kafka header field to match. **Why people do it:** the event type is already in the header, and the filter looks like the natural place to use it. **Consequence:** no error, no warning and no lag; the event is silently filtered out, and the only trace is FilteredOutEventCount. **Fix:** write the discriminator into the message value, filter in the handler, or use one topic per event type.

## Turn on per-record failure isolation
Whole-batch retry is the default. If your function raises on one record, Lambda retries the entire batch until it succeeds or the records expire. Per-record isolation, where only the failing record is retried and the rest commit, needs two things: the mapping must be configured with ReportBatchItemFailures, and the function must return the offsets it could not process.

### Collect failures instead of raising
The sample's handler in `src/projection/handler.py` collects failures rather than raising, so one bad record cannot fail its batch. In the code below, `records` is the parsed batch, `ledger` is the per-topic dedup table, and `project` turns a record into a read-model update.

```python
def process_records(records, ledger, read_model):
    failures = []
    for record in records:
        try:
            attempts, already_processed = ledger.begin_attempt(record.dedup_key)
            if already_processed:
                continue # at-least-once delivery made this a duplicate, not an error
            decision = project(record, record.payload())
            read_model.upsert(**decision)
            ledger.mark_processed(record.dedup_key)
        except Exception:
            failures.append({"itemIdentifier": record.failure_identifier})
    return {"batchItemFailures": failures}
```

**What this does:**
- Keeps a list of failed identifiers and returns it, so the batch can commit everything else.
- Checks the ledger before projecting, and treats an already processed record as a duplicate rather than an error.
- Marks the record processed only after the read-model upsert succeeds, so a crash in between leaves it retryable.
- Catches exceptions per record, so one failure does not abort the loop or fail the batch.

### The identifier is an object for Kafka
The response shape is where this setting is most easily lost. For Kafka sources the identifier is an object, not the plain string used by Amazon Kinesis, Amazon DynamoDB Streams and Amazon SQS.

```python
@property
def failure_identifier(self) -> dict:
    # Kinesis/DynamoDB/SQS use a plain string here. Kafka wants an object.
    return {"partition": f"{self.topic}-{self.partition}", "offset": self.offset}
```

**What this does:**
- Returns a dictionary with the partition and offset, the shape Kafka sources require.
- Builds the partition string from topic and partition number, so the identifier matches the invoked event.
- The comment records the difference from the other sources, which is the detail people copy wrongly.

An identifier that Lambda cannot match against the invoked event is treated as a failure, and the whole batch is retried, which is exactly the behavior the setting exists to prevent. An Amazon MSK event source mapping also caps the function timeout at 14 minutes rather than the usual 15.

> ❌ **Anti-pattern — copying the Kinesis or SQS identifier shape:** returning a plain string as `itemIdentifier` for a Kafka mapping. **Why people do it:** the string shape is the common one across other event sources. **Consequence:** the identifier does not match, and the whole batch is retried. **Fix:** return the object with partition and offset for Kafka.

### Split permanent and transient errors
The sample reports every exception as a failure, so a malformed record uses up its full retry budget before it reaches the Amazon S3 destination. In your own handler, the article suggests splitting permanent errors from transient ones.

```python
except (ValueError, KeyError):
    # Malformed payload: no retry can fix it. Record it and let the batch commit.
    ledger.park(record.dedup_key, "malformed payload")
except Exception:
    # Transient (throttling, timeout): report it so the mapping retries this record.
    failures.append({"itemIdentifier": record.failure_identifier})
```

**What this does:**
- Catches malformed-payload errors separately, since no retry can change their outcome.
- Parks malformed records in the ledger, so the batch commits and the record is not retried.
- Reports every other exception as a failure, so transient problems such as throttling or timeouts get retried.
- The two branches encode the classification the article lists as yours: retryable versus poison.

A parked record is not retried and does not reach the on-failure destination. If you need the payload later, write it to your own poison store before parking it.

> ❌ **Anti-pattern — catch-all failure reporting:** reporting every exception as a batch item failure, including malformed payloads. **Why people do it:** it is the simplest handler, and the sample uses it. **Consequence:** a malformed record uses its full retry budget before it reaches the on-failure destination, and it blocks its batch while doing so. **Fix:** catch permanent errors separately, park them, and report only transient errors as failures.

## Understand what a retry redelivers
Delivery is at-least-once, and a retry is narrower than the documentation lets you infer. The article says a retry resumes from the lowest reported failed offset and redelivers to the end of that batch, not to the end of the partition. The article measured this with a 10-record run and a poison record in the middle of the batch.

```text
offsets 9, 10, 11 attempts=1 before the failure
offset 12 attempts=4 the poison record
offset 13 attempts=4 after the failure, same batch -> redelivered
offsets 14, 15 attempts=1 after the failure, later batch -> NOT redelivered
```

**What this does:**
- Shows offsets 9 to 11 succeeding on the first attempt, before the failure.
- Shows offset 12 as the poison record, which used four attempts before the batch moved on.
- Shows offset 13 redelivered within the same batch, because it sat after the failure in that batch.
- Shows offsets 14 and 15 processed once, in a later batch, so they were not redelivered.

### Poison records and head-of-line blocking
A poison record's scope is bounded by `batch_size`. Head-of-line blocking is real, because offsets 14 and 15 waited until the poison record exhausted its retries. The article says that wait is bounded by the retry budget rather than indefinite. Turning on `bisect_batch_on_function_error` splits the failing batch, so a healthy record ends up in a batch of one that succeeds on its own merits, instead of being grouped forever with a record that always fails. The article adds that this is why idempotency is load-bearing rather than advisory.

## Capture failed records where you can act on them
When a record exhausts its retries, the destination you choose decides whether you keep the record or only a pointer to it. An Amazon SQS or Amazon Simple Notification Service (Amazon SNS) destination receives metadata about the failed batch: topic, partition, offsets and timestamps. Only Amazon S3 receives the entire record, payload included.

### Metadata-only destinations
Metadata alone looks like this:

```json
{ "batchSize": 4, "recordsInfo": { "orders-1": {
  "topic": "orders", "partition": 1,
  "firstRecordOffset": 3, "lastRecordOffset": 6 } } }
```

**What this does:**
- Reports the batch size, which here was four records.
- Groups the failure by a key that names the topic and partition, `orders-1`.
- Gives only the first and last offsets of the failed range, offsets 3 through 6.
- Carries no payload, so it cannot show what was wrong with any record in that range.

### Whole records in Amazon S3
With Amazon S3 you also get the record, and the defect is visible in the payload: the failed record had no id field, which is why the handler raised. From the metadata alone you would know only that something between offsets 3 and 6 failed. You would then go back to Kafka to find out what, if the record is still within retention. A runbook that says "redrive the records from the dead-letter queue" therefore cannot work against Amazon SQS, because the records are not there. A Kafka topic is also a valid destination.

> ❌ **Anti-pattern — SQS dead-letter redrive runbook:** a runbook step that redrives records from an SQS on-failure destination. **Why people do it:** SQS dead-letter queues are the familiar pattern, and the runbook assumes they hold the records. **Consequence:** the records are not there, only metadata about them, so the redrive cannot work. **Fix:** use an Amazon S3 on-failure destination, which keeps the whole record, or use a Kafka topic as the destination.

## Secure the failed-record bucket
The Amazon S3 destination stores whole records, so the bucket is as sensitive as the topic itself, including any personally identifiable information (PII) in the payloads. The sample blocks public access, encrypts with server-side encryption using Amazon S3 managed keys (SSE-S3), denies requests that do not use TLS, and expires records after 30 days. For production data, the article recommends server-side encryption with AWS Key Management Service (AWS KMS) keys (SSE-KMS) and a customer managed key. The Amazon DynamoDB tables already use a customer managed AWS KMS key.

### Server-side encryption choices
> 🔎 Added context: server-side encryption means the storage service encrypts data at rest for you. SSE-S3 uses keys that Amazon S3 manages, while SSE-KMS uses keys held in AWS KMS that you control through key policies.

The sample uses SSE-S3, and the article says production data should use SSE-KMS with a customer managed key. The choice matters because the failed-record bucket holds full payloads, not summaries.

### Per-topic execution roles
Each topic has its own execution role, scoped to that topic and its consumer group. Port 9098 carries TLS with IAM authentication, so there is no secret to manage. Together these keep one topic's consumer from reading or writing another topic's resources.

> ❌ **Anti-pattern — treating the failure bucket as operational scratch:** storing failed records with weaker controls than the source topic. **Why people do it:** the bucket feels temporary, and the article does not say that it is not. **Consequence:** payloads with PII are exposed in a place with weaker protection than the topic. **Fix:** apply controls at least equal to the topic, use SSE-KMS with a customer managed key, and keep the expiry short.

## Match the networking to the scaling mode
This is the part that can cost the most time, because nothing raises an error. The mapping can keep polling the cluster while your function is never invoked. The networking requirement depends on the scaling mode:

- On-demand mode: the mapping invokes your function over a path through your VPC. A private-subnet deployment needs a NAT gateway or AWS PrivateLink endpoints for Lambda and AWS Security Token Service (AWS STS).
- Provisioned mode: Lambda handles that connection itself, and neither a NAT gateway nor PrivateLink endpoints are required.

Both intuitive workarounds fail. The function always runs in a Lambda-managed VPC, so keeping it out of your own VPC changes nothing. A gateway endpoint serves the handler's own egress, not the invoke path. A gateway-only design on on-demand mode can poll the cluster but has no path to invoke your function. The sample uses provisioned mode for this reason, at one Event Poller Unit (about USD 0.185 per hour) in exchange for no NAT gateway to build, pay for or tear down.

> ❌ **Anti-pattern — gateway-only networking on on-demand mode:** a private design with only an S3 gateway endpoint, expecting the function to be invoked. **Why people do it:** the gateway endpoint is free, and it is the endpoint the deployment already needs for on-failure delivery. **Consequence:** the mapping polls the cluster, but it has no path to invoke the function, and nothing raises an error. **Fix:** use provisioned mode, or add NAT gateway or PrivateLink endpoints for Lambda and AWS STS in on-demand mode.

## What stays your responsibility
The pattern replaces polling, claiming, retrying, dead-lettering, housekeeping and lag monitoring. It does not replace the following, and no managed setting decides them for you.

### Idempotency
Because retry redelivers records that already succeeded, your handler can see the same record more than once. The sample keeps a dedup and attempt ledger per topic, keyed on topic, partition and offset. That key must be scoped precisely: it suppresses redelivery of the same record by the same consumer group. The guarantee holds within one incarnation of a topic, not as a universal identity. Offsets reset when a topic is rebuilt, compaction discards intermediate offsets, and a change in partition count moves an entity to a different partition. For correctness across a rebuild, dedup on a business key in the payload, with the offset as a tie-break.

> ❌ **Anti-pattern — dedup keyed only on topic, partition and offset:** using Kafka coordinates as the sole identity of an event. **Why people do it:** the coordinates are available on every record without extra work. **Consequence:** after a topic rebuild, compaction or a partition-count change, the same logical event can be processed again or a different event can look like a duplicate. **Fix:** dedup on a business key from the payload, using the offset only as a tie-break.

### Ordering by business key
One poller per partition preserves order within a partition. Two invocations can touch the same entity only if its events land on different partitions. Aligning the partition key with the business key therefore decides whether concurrent writes to one entity are possible. No service makes that choice for you.

### No-op detection and out-of-order protection
Precedence gating on a source timestamp is application logic. The sample implements it as a DynamoDB conditional write that applies only when the stored timestamp is older than the incoming one. This replaces `SELECT ... FOR UPDATE` without needing a lock.

```python
self._table.update_item(
    Key={"pk": business_key},
    UpdateExpression="SET #source_ts = :ts, #attrs = :attrs",
    ConditionExpression="attribute_not_exists(#source_ts) OR #source_ts < :ts",
    ExpressionAttributeNames={"#source_ts": "source_ts", "#attrs": "attrs"},
    ExpressionAttributeValues={":ts": source_timestamp, ":attrs": attributes},
)
```

**What this does:**
- Keys the update on the business key, so the write targets one entity.
- Sets the source timestamp and attributes together, so the stored timestamp always matches the stored attributes.
- The condition allows the write when no timestamp exists yet, or when the stored timestamp is older than the incoming one.
- A stale or repeated event fails the condition instead of overwriting newer data, which is the out-of-order protection.

A record rejected by that condition is a no-op and must not be reported as a batch item failure. Otherwise the mapping retries a record that is correctly being ignored.

> ❌ **Anti-pattern — reporting a rejected no-op as a failure:** returning a condition-check rejection in `batchItemFailures`. **Why people do it:** a failed write looks like an error. **Consequence:** the mapping retries a record that was correctly ignored, and the retries and any head-of-line blocking follow. **Fix:** treat the rejected condition as a successful no-op and commit the offset.

## Replay within the retention window
Kafka retention is your replay window, and that reframes recoverability. With a staging table, recoverability was independent of Kafka because the events were in your own database. Without one, recoverability equals the retention window. Processing that stays broken for 15 days against 14-day retention is an unrecoverable gap. The article lists the responses in order of preference: own a raw archive in Amazon S3, mirror the topic into one you control, or accept the window as a recovery-time budget enforced by the lag alarm.

> ❌ **Anti-pattern — treating retention as an afterthought:** assuming the topic can always be replayed. **Why people do it:** the staging table used to hold the events, so the question did not arise. **Consequence:** an outage longer than retention is permanently unrecoverable. **Fix:** archive raw events, mirror the topic, or set a recovery-time budget that the lag alarm enforces.

### Replaying from a timestamp
A starting position of `AT_TIMESTAMP` lets a new mapping replay from a point in time within retention. It needs a consumer group that has never consumed, because Lambda ignores the starting position when the group already has committed offsets. A blue-green replay also needs its own dedup ledger.

> ❌ **Anti-pattern — sharing the live dedup ledger in a blue-green replay:** pointing the rebuild at the live ledger. **Why people do it:** the ledger already exists and holds the correct per-topic state. **Consequence:** every record the live path already processed looks like a duplicate, so the rebuild produces almost nothing. **Fix:** give the replay its own ledger.

### Alarm dimensions
One alarm detail will otherwise cost you an afternoon. OffsetLag is dimensioned by FunctionName. Every opt-in event source mapping metric, including FilteredOutEventCount and OnFailureDestinationDeliveredEventCount, is dimensioned by EventSourceMappingUUID instead. An alarm written by analogy with the lag alarm matches nothing and sits in INSUFFICIENT_DATA permanently. That looks exactly like a system that never fails.

> ❌ **Anti-pattern — copying the lag alarm's dimension:** using FunctionName as the dimension for FilteredOutEventCount or OnFailureDestinationDeliveredEventCount. **Why people do it:** the lag alarm is the one they already wrote, and it uses FunctionName. **Consequence:** the alarm matches no data and stays in INSUFFICIENT_DATA, which looks like health. **Fix:** dimension mapping-level metrics by EventSourceMappingUUID.

## Cost
The pattern's own resources cost almost nothing when idle. Lambda and DynamoDB are billed on usage, and Amazon S3 holds only failed records. Provisioned mode adds one Event Poller Unit at about USD 0.185 per hour, which is USD 4.44 per day. The cluster is the expensive part, and this pattern does not create it. The article puts two kafka.t3.small brokers at about USD 2 per day. Rates are for the US East (N. Virginia) Region, and the article tells you to check the AWS Lambda pricing and Amazon MSK pricing pages before relying on them.

### Event Poller Unit
An Event Poller Unit is the provisioned-mode capacity unit that Lambda uses for polling and invoking. In the article's sample it is the cost of removing the NAT gateway from the design. The cost is fixed per hour, so it applies while the mapping exists, whether or not records arrive.

## Clean up
Destroy the pattern stack before the cluster. Its network interfaces block subnet deletion and linger for a few minutes. `terraform destroy` removes the tables, alarms, functions and roles, and schedules the AWS KMS key for deletion after 7 days. It also deletes the failures bucket, and the failed records in it are lost permanently, so copy out what you need first.

> ❌ **Anti-pattern — destroying the stack before copying failed records:** running teardown while failure records still matter. **Why people do it:** teardown is the last step of a demo, and the bucket looks disposable. **Consequence:** the failed records are deleted permanently. **Fix:** copy out the records you need from the failures bucket before running `terraform destroy`.

## Conclusion
The article maps a hand-built Kafka consumer onto Amazon MSK and AWS Lambda and separates the responsibilities that become configuration from those that stay yours. The transport half, meaning the poll loop, the claim protocol, the sweeper and the cleanup job, becomes configuration. The correctness half, meaning idempotency, ordering by business key and deciding whether an event changed anything, stays yours and is as hard as it was. The article also covers the three event source mapping behaviors that are easy to get wrong. Filtering reads the value and never a header. Only Amazon S3 preserves the failed record. Per-record isolation is off until you turn it on and return the right identifier shape.

The article recommends deploying the accompanying repository against a non-production topic, running the test producer scenarios, and reading the ledger table to watch each behavior happen.

## About the authors
Shashwat Priyadarshy is an Associate Delivery Consultant at AWS ProServe based in Hyderabad, India, focused on application development and cloud-native solutions. Naman Tyagi is an Application Developer at AWS ProServe based in Hyderabad, India, focused on application modernization and cloud-native backend development, with a focus on generative AI and agentic software development.

## 🧠 Mental models
### Transport versus correctness
**The model:** Managed services take over how events move, meaning polling, claiming, retrying and dead-lettering. They do not take over what the events mean for your data, meaning idempotency, ordering and whether an event changed anything.
**How to apply it:** For each piece of a consumer, ask whether it moves bytes or decides a business outcome. Delete the first kind, and budget for the second kind as the work that remains.

### Silence is not success
**The model:** Several of the behaviors in the article fail without an error. A header filter matches nothing, a mismatched identifier retries a whole batch, and a mis-dimensioned alarm sits in INSUFFICIENT_DATA. Each looks like a healthy system from the outside.
**How to apply it:** For every managed setting, verify with a known test event that the expected effect happens, and check the metric that proves it. Do not infer health from the absence of errors.

### Retention is the recovery window
**The model:** With Kafka as the only copy of events, the longest outage you can recover from equals the topic retention. Anything beyond it is a permanent gap.
**How to apply it:** Set retention from the recovery-time budget, and add an archive or mirror when the budget is longer than retention.

### The dedup key lives as long as the identity it names
**The model:** A Kafka coordinate of topic, partition and offset identifies a record only within one incarnation of a topic. Rebuilds, compaction and partition changes break that identity, so the dedup key must match the lifetime of the thing it protects.
**How to apply it:** Dedup on a business key from the payload, and use the offset only as a tie-break within one topic.

## 🔑 Key takeaways
- Event source mapping replaces the poll loop, claim protocol, sweeper and cleanup job, but idempotency, ordering by business key and no-op detection remain yours.
- Filter criteria match the message value only, and a header-based filter fails silently with no error, no warning and no lag.
- Per-record failure isolation needs ReportBatchItemFailures and a Kafka-shaped object identifier. Returning the Kinesis or SQS string shape makes the whole batch retry.
- A retry resumes from the lowest failed offset and redelivers to the end of that batch. Poison records are bounded by batch size and by the retry budget, and `bisect_batch_on_function_error` splits failing batches.
- Only an Amazon S3 on-failure destination keeps the whole failed record. An SQS destination keeps metadata only, so a redrive runbook fails against it.
- Provisioned mode avoids the NAT gateway or PrivateLink requirement that on-demand mode has. A gateway-only design on on-demand mode polls the cluster but never invokes the function.
- Retention is the replay window, and an alarm for mapping-level metrics must use EventSourceMappingUUID as its dimension, not FunctionName.

## 🏛️ For Kenji
Any event consumer you own is a candidate for this split. Under the article's split, the machinery goes to configuration and the correctness work stays with the team, so the review effort belongs on dedup keys, partition-key choice and the no-op rules, not on the poll loop. This is your interpretation, not the author's. Which of your current consumers would still be wrong after the transport layer became managed, and what test would prove it?

## 📚 Reading plan
### From the article
- AWS Samples repository for this pattern (named in the article, no URL cited) — deploy it against a non-production topic and read the ledger table to watch each behavior.
- "Using Lambda with Amazon MSK" (named in the article, no URL cited) — the service behaviors the pattern depends on.
### To go further
- Kafka consumer groups and offsets — the article assumes this knowledge, and the replay and redelivery behavior depends on it.
- Idempotent consumers and deduplication in event-driven systems — the correctness work the article leaves with the team.
- Amazon Managed Service for Apache Flink — where the article says stateful processing belongs, outside this pattern.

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
