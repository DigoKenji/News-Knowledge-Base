---
type: Article Summary
title: Petabyte-scale streaming copy from Amazon S3 to Hugging Face Buckets
description: Copying petabyte-scale S3 data works best with many parallel cloud copier jobs, bounded by bytes and file registration.
resource: https://huggingface.co/blog/hf-s3ream
tags:
- data
- content-addressed-storage
- scalability
- adaptive-concurrency-limit
- control-plane
- least-privilege
- idempotency
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-17T06:47:00-03:00'
sources:
- resource: https://huggingface.co/blog/hf-s3ream
  title: Petabyte-scale streaming copy from Amazon S3 to Hugging Face Buckets
  author: Hugging Face
status: stable
source_url: https://huggingface.co/blog/hf-s3ream
source: Hugging Face
source_type: blog
published: '2026-12-11'
domain: data
concepts:
- content-addressed-storage
- scalability
- adaptive-concurrency-limit
- control-plane
- least-privilege
- idempotency
- finops
- fault-tolerance
- latency-throughput
- object-storage
- dry-run
selected_by: theme
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/439baf74172d814b8c1ac00ebf5e43db
---

## 🎯 Core thesis
Copying petabyte-scale S3 data into a Hugging Face Bucket is fastest when many cloud copier jobs, planned and watched by one planner job, replace the single machine in the middle, so the copy is limited by the bytes and files the storage can absorb rather than by one network card.

## 🧭 Why the author wrote it
Moving tens of terabytes through a machine you run (a mount, rclone, or a script) means choosing that machine, keeping it up for hours or days, restarting the copy when something fails, and accepting that its network card caps the speed. The author argues that for very large S3 folders this machine should be removed, so each copier has its own path from S3 to the bucket and more copiers move more data at once. If that is right, the practical question becomes which limit stops the copy first.

## Introduction
hf-s3ream copies data from an AWS S3 bucket into a Hugging Face Storage Bucket. You start it from a terminal or from a web page, and the copy itself runs on HF Jobs, billed by the minute. Many jobs share the work, so data moves cloud to cloud and never passes through your laptop or network. The tool targets many terabytes and hundreds of thousands of files, is open source, and is the one the author suggests to partners who bring large datasets from S3.

To use it from a terminal, install it as an extension of the `hf` CLI and start a copy:

```bash
# if you don't have the hf CLI yet (version 2.4 or later):
curl -LsSf https://hf.co/cli/install.sh | bash
# add the hf-s3ream extension
hf extensions install glutamatt/hf-s3ream
# start the copy
hf s3ream s3://my-bucket/my/prefix/ hf://buckets/my-org/my-bucket
```

**What this does:**
- The `curl` line installs the `hf` CLI; the article requires version 2.4 or later, so skip it if you already have a newer one.
- `hf extensions install glutamatt/hf-s3ream` adds hf-s3ream as a subcommand, so the tool is invoked as `hf s3ream`.
- The source is an S3 prefix ending in `/`, and the destination is a `hf://buckets/...` path; the trailing slash matters for the IAM policy discussed later.
- The last line starts the copy directly, with no separate setup step.

The same copy can be started from the hf-s3ream Space, a web page on Hugging Face that needs nothing installed and shows a live graph of progress and cost. Closing the terminal or the browser tab does not stop the copy. You can follow it again later with `hf s3ream attach`, or by opening the Space at the same address, which names the copy. Before anything starts, both show a plan with estimated time and cost. Then many copy jobs run in parallel, and the tool checks the destination when they finish.

The author stresses that the destination is written with Xet, which stores data as chunks and uploads only those the storage does not yet have. So a failed and restarted part, or a second run of the copy, does not re-upload data already stored. In the largest test, hf-s3ream copied more than 1,000 TiB across 11.7 million files in less than 6 hours, for less than $1 of Jobs per TiB.

### HF Jobs
> 🔎 Added context: HF Jobs are Hugging Face's managed compute, where you submit a program that runs on a cloud machine. Billing is by the minute of machine time.

In hf-s3ream, the planner and every copier are Jobs, so no machine has to be provisioned or watched by the user. Because each job is billed by its minutes, the cost of a copy depends on how many copiers run and for how long. The plan shows this estimate before anything starts.

### Xet chunk storage
Xet is the storage system of the Hub. It cuts each file into chunks and stores each chunk once, so it sends only chunks the storage does not already have. The same mechanism explains why re-running a copy is cheap: the bytes already stored are not uploaded again.

## When to use hf-s3ream
Suppose your data is in S3 and should end up in a Hugging Face Bucket. The author lists three common ways to move it today:

- **Mount the S3 bucket with `mount-s3` and run `hf sync`.** This is the usual starting point. It needs no local disk, and because the data goes through the Xet client, only new chunks are uploaded.
- **Use rclone with the Hub's S3-compatible gateway.** It needs no local disk either, but it sends every byte.
- **Run a script in a job.** This works for a folder of moderate size if you do not want to manage a machine.

With a mount or with rclone, the data passes through a machine you run. That is fine for a few hundred gigabytes, but for tens of terabytes it becomes hard work: you must choose the machine, keep it running for hours or days, watch it, and restart the copy if something fails. The network card of that machine also limits speed.

For a very large S3 folder, hf-s3ream removes the machine. Each copier is a job with its own path from S3 to the bucket, so more copiers copy more data at the same time. This scales until another limit appears: one very large file, a very large number of small files, or the storage itself. Like `hf sync`, it writes with Xet, and with `--skip-existing` a second run skips files already in the bucket with the same size.

> ❌ **Anti-pattern — pushing tens of terabytes through a machine you manage:** a mount or rclone session on one host that must stay up for days. **Why people do it:** it is the simplest starting point and needs no job setup. **Consequence:** the host's network card caps throughput, and any failure means a manual restart. **Fix:** for very large folders, use hf-s3ream so each copier is its own job.

**If `hf sync` or rclone already works for you, keep it.** They are simpler, and hf-s3ream is for the cases where the machine in the middle is the problem.

## Two ways to start the same copy
The CLI and the Space start the same jobs, with the same plan and the same check at the end. Choose by preference:

| Aspect | The CLI (terminal) | The Space (browser) |
|---|---|---|
| To install | the `hf` CLI and one extension | nothing |
| AWS credentials | your environment, or your AWS CLI profile (SSO too) | keys typed into the Space |
| To follow the copy | live progress in the terminal; `attach` to follow again from any terminal | a live graph of all jobs, with each job's cost; reopen the same address |
| Good for | scripts and AI agents; `status` and `stop` from anywhere | no setup; watching a copy live |

Both follow the same three steps.

1. **The plan.** A small test job, the "dry-run", lists the source from the Hugging Face side, which also checks that the jobs can read it. It finds the bucket's AWS region, counts files and bytes, and proposes the copier machine type, how the work is cut into parts, how many copiers may run at once, a time limit, and the expected time and cost. On a very large bucket it lists for only two minutes, so the time and cost shown are a minimum. If the destination does not exist, the tool creates it as a private bucket: the CLI does this after you confirm, and the Space does it when you click **Analyze**.
2. **The copy.** Once you confirm, a single planner job starts and runs the whole copy. You see bytes and files copied, the number of copiers and the cost so far. You can close the terminal or tab, and you can stop the copy from the CLI, the Space, or the Jobs page.
3. **The check.** When all copiers finish, the planner lists the destination and compares it with the plan: first the file count and bytes per part, then names and sizes where they differ. It does not compare file contents, since there is no checksum. If files are missing, the log names up to ten, with the command that copies each incomplete part again.

Your Hugging Face account needs a positive credit balance. Pre-paid credits count, and so do the monthly credits of a PRO, Team or Enterprise plan. Most public sources need no AWS key, for example most buckets of the AWS Open Data registry.

## The hf-s3ream CLI
`hf s3ream` is an extension of the `hf` command line and uses your `hf auth login` token. It takes AWS credentials from your environment or AWS CLI profile (SSO included). For a public bucket, add `--no-sign-request`.

```bash
hf extensions install glutamatt/hf-s3ream
hf s3ream s3://my-bucket/my/prefix/ hf://buckets/my-org/my-bucket/some/path
```

**What this does:**
- The first line installs the extension, the same as in the introduction.
- The second line copies the folder `my/prefix/` into the bucket path `some/path`.
- Each file keeps its path below the source folder: `my/prefix/a/b.bin` becomes `some/path/a/b.bin` in the bucket.

Other options the author lists:
- `--dry-run` stops after the plan and copies and creates nothing.
- During the copy, press `d` to leave it while it continues. `hf s3ream attach <run>` follows it again later, from the same or another machine. `status` shows progress and `stop` ends the copy, including one started in the browser.
- For scripts and agents: `--json` prints one JSON event per line, `--yes` starts without a question, `--detach` returns once the copy has started, and `--max-cost` refuses to start if the cost would exceed your budget.
- `--namespace my-org` runs the jobs in an organization and bills them to it.

*The figures of a copy of public NOAA data (30.2 TiB, 756,592 files, 17 min). The names are examples.*

## The hf-s3ream Space
The Space is a static page with no server of its own, so your browser talks directly to the Hugging Face API. Sign in with Hugging Face, enter source and destination, then AWS keys that can read the source. For a public source, switch on **Public bucket**, and the Space sends no keys at all.

- **Analyze** shows the plan. If the bucket exists, it also shows whether the bucket is public or private, so check this before copying private data.
- **Run copy** starts the planner and draws the whole copy on one live graph, with each job's cost read from your billing.
- At the end, the Space shows the check result and one total line: copier jobs, billed minutes, cost, and cost per TiB copied.
- **Stop copy** stops the copy while the tab is open. The address then names the copy; reopening it shows the copy again from its start, even after the tab is closed. `hf s3ream attach` or the Jobs page also work.

*The demo mode of the Space, which replays a copy of 32.9 TiB of public NOAA data. Its costs are not real.*

To stop a copy from anywhere, cancel the planner job on the Jobs page. The planner then cancels its copiers, and a copier also cancels itself when its planner has ended. Files already copied stay in the bucket. To finish later, run again with `--skip-existing` (**Skip existing** in the Space).

A source that grows during the copy does not make the copy fail. The planner lists the source once at the start, so files that arrive later are not copied. They are counted separately at the end, and the CLI prints the command to copy them with `--skip-existing`.

## One petabyte from S3
On 10 December 2026, the author copied one of their own S3 buckets, holding model checkpoints from past training runs, into a Hugging Face Bucket with default settings. The storage had never seen this data, so every byte was uploaded.

- 11.7 million files, 1,017 TiB, about 90 MiB per file
- 5 h 40 min from the start of the planner to its end
- 16 to 64 copiers: about 50 GiB/s on average, 70 GiB/s at peak
- no failed range: when one copier lost its machine, the planner started it again
- verified: the bucket has the same files and bytes as the source

Before this, the tool was tested on four folders of public NOAA GOES satellite images (8 to 33 TiB, files of 40 to 50 MiB). The graphs in the article come from these copies.

## What to expect for your bucket
*Two copies of NOAA data the storage had never seen (GOES-18, 2023 and 2024), every byte uploaded and checked. Speed was measured as the copier count grew: up to about 40 copiers, each new copier adds about 1.1 GiB/s; above about 45 copiers, speed stays near 43 GiB/s.*

Two limits decide the time of a copy.

### The bytes
Each copier sent about 1.1 GiB/s in these copies. A copy starts with 16 copiers, adds 4 each minute while throughput keeps growing, and stops growing at 64 at the same time.

### The files
The destination registers about 1,000 files per second for each bucket. This is the flat part of the graph: 43 GiB/s of files of about 42 MiB is about 1,000 files per second. With small files this is the limit even with more copiers; 10 million files, for example, take about three hours.

In the petabyte copy, files of about 90 MiB kept the rate below 1,000 files per second, so speed grew with the copiers up to the maximum of 64. The time of a copy is roughly the longer of the two times, and the dry-run computes this for your own bucket with an estimated cost. The actual run may differ, because shared storage load varies.

## How it works
One planner job lists the source once and cuts the list into parts of similar size, called "ranges". It starts one copier job per range and watches them: if a copier fails, the planner starts it again, and at the end it checks the result.

The planner never touches the data. Each copier reads its own range from S3 and writes it to the bucket. The data stays in memory, and no file is written to disk. The architecture page of the repository has a diagram of the jobs and each step.

### Planner, copier and range
The planner is the control side: it decides the partition, starts jobs, restarts failures and runs the check. Copiers are the data side: each one owns one range end to end. Ranges are the unit of retry, so a lost copier costs only its own range.

## How many copiers run at the same time
Too few copiers makes the copy slow, but each extra copier costs money and, past a point, only adds load on the shared storage. So the planner sets the copier count while the copy runs:

- **Each copier sends as fast as it can.** It slows only when the storage answers "slow down" (errors 429 and 5xx).
- **The planner adds copiers only while they help.** It measures all copiers every two minutes and adds more only while the copy gets faster.
- **The planner follows the storage.** When more copiers stop helping, it returns to the best count it measured. When the storage answers more slowly, it uses fewer copiers.

*A copy of NOAA data: 839,981 files, 32.8 TiB. The copier count grew from 16 to 56, but speed stopped near 40 to 44 GiB/s at about 42 copiers. The planner went back to 42, the best measured number, and the last copiers ended once no range was left.*

### Adaptive concurrency rule
This is a hill-climb on measured throughput with back-off on storage errors. The full rule and its reasons are on the repository's adaptive concurrency page.

## Your keys and tokens
AWS keys go from your terminal or browser to the Hugging Face API, which stores them as encrypted job secrets. The Space has no server, so the keys go nowhere else. The planner passes the keys to each copier, also as encrypted secrets, so you must trust the code in these jobs. The CLI, Space and container image are open source, and every copy runs a pinned release (`hf s3ream --version` shows which).

Give the copy the smallest key you can: read-only, for the source folder only (`s3:ListBucket` and `s3:GetObject`), expiring soon but not before the copy ends. Here is a minimal IAM policy for the folder `my/prefix/` of `my-bucket`:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": "s3:ListBucket",
      "Resource": "arn:aws:s3:::my-bucket",
      "Condition": { "StringLike": { "s3:prefix": ["my/prefix/*"] } }
    },
    {
      "Effect": "Allow",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::my-bucket/my/prefix/*"
    }
  ]
}
```

**What this does:**
- `ListBucket` is allowed only for keys matching `my/prefix/*`, so the listing cannot read outside the folder.
- `GetObject` is allowed only on objects under `my/prefix/`, which is all the copy reads.
- Both statements are scoped to one bucket ARN, so no other bucket is reachable.
- The policy is useful with the trailing `/` in the source, as the next paragraph explains.

With this policy, write the source with a trailing `/`: `s3://my-bucket/my/prefix/`. Without it, the listing asks for a prefix the policy does not allow, and the copy stops with `AccessDenied`.

The jobs also need a Hugging Face token: your `hf auth login` token, or the token of your Space sign-in. Both can do more than the copy needs: they can start jobs and create and write repositories and buckets. The Space token can also read your billing, and it stays in the job secrets until it expires, 60 hours after sign-in. The planner needs to start jobs and write, while copiers get the same token but only need to write. For a token with fewer rights, run one program, with a token that cannot start jobs: `hf s3ream --local` on your machine, or the container in one job.

> ❌ **Anti-pattern — reusing a broad credential for the copy:** the Hugging Face token or a long-lived AWS key with more rights than the source folder needs. **Why people do it:** it is already configured for other work. **Consequence:** every copier job holds those rights, and the secrets persist until the token expires. **Fix:** use a read-only key scoped to the folder with a short expiry, and a token that cannot start jobs when you can run `--local`.

## Limits, and when to use something else
- **Small copies.** For a few hundred gigabytes, `hf sync` with a mount, or rclone, is simpler.
- **What is copied.** Only names and bytes. S3 versions, metadata, tags and original dates are not copied. The tool adds and replaces files but never deletes a file in the destination.
- **Some file names.** Buckets do not accept every S3 name; names with an empty part, such as `a//b`, are skipped and counted in the planner log. Other refused names make their range fail, and the end of the copy says so.
- **Buckets that accept only a private network (VPC).** HF Jobs run outside your AWS network, so they get `403` errors even with valid keys. The dry-run shows this before the copy starts. Run `hf s3ream --local` or the container from a machine inside the private network instead.
- **A source that changes during the copy.** The plan does not follow changes after the listing. The tool fits migrations, archives and sources that only grow, not buckets where files are overwritten.
- **Very long copies.** The planner has a time limit of 48 hours at most, and a Space sign-in lasts 60 hours, so sign in just before clicking **Run copy**. A stopped planner does not resume where it was; run again with `--skip-existing`.
- **Requester Pays and KMS.** Requester Pays buckets do not work. Files encrypted with a KMS key also need the `kms:Decrypt` permission.
- **S3 only, for now.** Google Cloud Storage has an S3-like API, and a first test copied files from a public bucket there when run as one program. The planner does not support it yet.

> 🔎 Added context: "Requester Pays" means the requester, not the bucket owner, pays for the data transfer and requests.

## What it costs
- **HF Jobs**, billed to your Hugging Face account by the minute at the published prices. The plan gives an estimate before you start, and during the copy the CLI and Space show what the jobs have cost so far. With `--namespace`, the organization's billing does not give per-job cost, so the shown cost is an estimate: minutes of each job times its price.
- **AWS data transfer and requests**, billed to the owner of the source bucket. The article notes that data leaving AWS can be the largest cost of a migration, and that many small files add request costs. For a public dataset, read the dataset's page.
- **Bucket storage** on Hugging Face, at the published storage prices.

## Use case: Common Crawl
Common Crawl gives a free, open copy of the web, called a crawl, and its main copy is in S3. Its S3 bucket is public but needs AWS credentials from any AWS account, so `--no-sign-request` does not work there. Since April 2026, some crawls are also in a public Hugging Face Bucket, commoncrawl/commoncrawl. Common Crawl uses hf-s3ream to copy its recent crawls there, one crawl each month of about half a million files.

Malte Ostendorff, at Common Crawl, does not use the planner. He runs the container as one program in one HF job, for hours. He chose this because it is simple, the speed is enough for one crawl a month, and he did not want to give the job a token that can start other jobs. He also added `--skip-existing`, so a stopped copy can restart and skip what is already there. The article's conclusion is that the planner is for when time matters, and when it does not, one container is enough.

## What I learned when I built it
1. **Buckets are very different.** One bucket may have millions of files of a few kilobytes, another a few files of 200 GiB. For small files, the fixed cost per file dominates, while a huge file is limited by one copier's speed. Two ranges with equal bytes can take very different times, so the planner looks at the share of small files in each range when it sets each copier.
2. **Reads and uploads must run at the same time.** A copier reads the next part of a file while uploading the current one, so one large file is not slow. The reader runs separately, and a crash could look like a normal end of file. So a copier finishes a file only when it has received exactly the expected number of bytes.
3. **Memory is shared, so share it fairly.** At start, a copier reads its memory limit, builds one pool from it, and gives each large file a fair share.
4. **Each file must be registered.** The storage registers about a thousand files per second for one bucket, so with many small files more copiers do not finish sooner. Copiers register small groups of files while uploading, and the plan counts files, not only bytes.
5. **Job speed varies.** On smaller job types the speed changes a lot from one job to the next, so for big copies the plan proposes the larger `cpu-performance` type. It also gives each copier a few minutes of work, because each new copier waits for a machine and pays for every minute it starts.

## Try it
- A first test without AWS keys: pick a public bucket from the AWS Open Data registry and run only the dry-run, which runs one short job on the smallest machine.
  - From the browser: open the Space, switch on **Public bucket**, and click **Analyze**. If the destination does not exist, **Analyze** creates it as a private bucket.
  - From a terminal:

```bash
hf extensions install glutamatt/hf-s3ream
hf s3ream s3://<public-bucket>/<prefix>/ hf://buckets/<namespace>/<bucket> \
  --no-sign-request --dry-run
```

**What this does:**
- The first line installs the extension, as before.
- The second line sends the planner's dry-run to a public source, with `<public-bucket>` and `<prefix>` as placeholders.
- `--no-sign-request` tells the tool to read without AWS keys, which works only for public buckets.
- `--dry-run` produces the plan and stops, so nothing is copied or created.

- Then copy a small folder of your own bucket with `--max-cost` before attempting the whole bucket.
- The code and documentation are under the Apache-2.0 license. Start with the user guide in the repository. Bugs, questions and ideas go to the GitHub issues.

Thanks to Daniel van Strien, Lucain Pouget and Malte Ostendorff, who each added a needed feature (public sources, destination paths, `--skip-existing`), and to Rajat Arya of the Xet team for the storage-side work and feedback that shaped the fleet rule.

## 🔗 Concepts
- [Content-addressed storage](/concepts/data/content-addressed-storage.md)
- [Scalability (vertical and horizontal)](/concepts/backend-systems/scalability.md)
- [Adaptive concurrency limit](/concepts/backend-systems/adaptive-concurrency-limit.md)
- [Control plane](/concepts/cloud-infra/control-plane.md)
- [Least privilege and defense in depth](/concepts/security/least-privilege.md)
- [Idempotency](/concepts/backend-systems/idempotency.md)
- [FinOps and cloud cost](/concepts/cloud-infra/finops.md)
- [Fault tolerance and redundancy](/concepts/backend-systems/fault-tolerance.md)
- [Latency, throughput and tail latency](/concepts/backend-systems/latency-throughput.md)
- [Object storage](/concepts/cloud-infra/object-storage.md)
- [Dry run](/concepts/software-engineering/dry-run.md)
