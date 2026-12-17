---
type: Narration
title: Petabyte-scale streaming copy from Amazon S3 to Hugging Face Buckets
description: Audio episode (about 7 minutes) on the note "Petabyte-scale streaming copy from Amazon S3 to Hugging Face Buckets".
narrates: /notes/data/2026-12-17-petabyte-scale-streaming-copy-from-amazon-s3-to-hugging-face.md
lang: en
order: 3
est_minutes: 7
style: dialogue
---
A: {Upbeat, curious, leaning in} Today's topic is a petabyte, which is a thousand terabytes, copied from Amazon Simple Storage Service, or S3, into a Hugging Face Bucket. The source is a blog post by Hugging Face, published on December eleventh. <short pause> Why should an architect care?

B: {Calm, confident} Because the post argues that the usual setup, one machine in the middle, is the real bottleneck. Remove it, and the copy is limited by what the storage can absorb, not by one network card.

A: {Intrigued, half smiling} So the real question becomes which limit stops you first.

B: {Warm, matter-of-fact} Exactly. |Right.| The tool is called hf-s3ream, it's open source, and it's built for many terabytes and hundreds of thousands of files.

A: {Curious} Give me the big idea in plain words.

B: {Calm, explanatory} Many cloud copier jobs, each with its own path from S3 to the bucket, do the moving. One planner job plans and watches them. <short pause> More copiers move more data at once, until something else runs out.

A: {Checking, leaning back} So in one line: many lanes, one traffic controller, and the bytes or the files decide when you finish. <short pause> Did I get that right?

B: {Quick, pleased} Yeah, that's it.

A: {Skeptical} Okay, but why is one machine in the middle such a problem?

B: {Calm, explanatory} Think about moving tens of terabytes through a mount or rclone on one host. You pick that machine, keep it up for days, watch it, and restart the copy when it fails. And its network card caps your speed.

A: {Wry, half laughing} That's a weekend I'd rather not have.

B: {Calm} Yeah. <short pause> For a few hundred gigabytes, though, keep what works. The author calls pushing tens of terabytes through a machine you manage an anti-pattern.

A: {Curious, leaning forward} Wait, what's the planner, exactly?

B: {Calm, explanatory} Quick detour: a control plane decides what should happen, while the data plane does the actual work. The planner is the control plane. It lists the source once, cuts the list into parts called ranges, starts one copier per range, and restarts any copier that fails.

A: {Thoughtful} So the copiers are the data plane.

B: {Calm} Right. Each copier owns one range end to end, so a lost copier costs only its own range. |Mm-hmm.| The planner never touches the data at all.

A: {Curious, leaning in} And the destination? The post keeps mentioning Xet.

B: {Calm, explanatory} Quick detour: content-addressed storage means data is stored under an identifier derived from its bytes, so identical content can be reused safely. Xet cuts each file into chunks and stores each chunk once. <short pause> So a restarted part, or a second run, uploads only the chunks the storage doesn't have yet.

A: {Surprised} So rerunning a copy is cheap, not a disaster.

B: {Calm, confident} That's idempotency at work. Repeating an operation has the same effect as doing it once, which makes retries safe.

A: {Practical} How does it decide how many copiers to run?

B: {Calm, explanatory} The planner measures all copiers every two minutes, and adds more only while the copy keeps getting faster. Quick detour: an adaptive concurrency limit adjusts itself from what it observes, instead of using a fixed, hand-tuned number. <short pause> In one copy of public satellite data, the count grew from sixteen to fifty-six, but speed stopped near forty-three gibibytes per second at about forty-two copiers. So it went back to forty-two.

A: {Amused} The planner knows when to stop pushing.

B: {Calm} Yeah. It's a hill-climb on measured throughput, with a back-off when the storage answers with errors.

A: {Focused} So what actually sets the finish time?

B: {Calm, explanatory} Two limits. Each copier sent about one point one gibibytes per second, so the bytes set the pace while more copiers help. The destination registers about a thousand files per second for each bucket. With small files, that's the flat line, and ten million files take around three hours.

A: {Surprised} Wait, so more copiers doesn't help with small files.

B: {Calm} Right. |Hmm.| The planner counts files, not only bytes, and the total time is roughly the longer of the two.

A: {Impressed} Did anyone actually run a real petabyte?

B: {Calm, confident} Yes. On December tenth, the author copied an S3 bucket of model checkpoints from past training runs. That's about eleven point seven million files and one thousand seventeen tebibytes, in five hours and forty minutes. Copiers ran between sixteen and sixty-four, averaging about fifty gibibytes per second, no range failed, and the result was verified against the source.

A: {Practical, leaning in} Where does this show up in a system an architect designs?

B: {Calm, explanatory} In any big migration, archive, or dataset move. Both ends are object storage, which means named objects in flat buckets, not a directory tree. Before you commit, run the dry run. Quick detour: a dry run executes only the planning phase, with no writes, so time and cost get estimated first.

A: {Serious, leaning in} Okay, what should we watch out for?

B: {Calm, explanatory} Credentials first. Least privilege means each program gets only the access its task needs. The author's example is a read-only key, limited to the source folder, with a short expiry.

A: {Wary} And the token side?

B: {Calm} Every copier gets the Hugging Face token, and that token can start jobs and write everything. Those secrets persist until it expires. <short pause> The fix is a token that can't start jobs, by running the tool locally.

A: {Half laughing} <chuckles> So a broad key is the anti-pattern. Got it.

B: {Calm} Yep. |Oh.| Also, the tool never deletes files in the destination, Requester Pays buckets don't work, and buckets that accept only a private network fail with 403 errors. The dry run shows that last one early.

A: {Reflective, slower} Quick recap. Many copier jobs replace the single machine in the middle, and a planner watches and restarts them. Xet keeps reruns cheap, and the copy is limited by whichever of bytes or files runs out first. So for a big move, measure both limits before you pick a design.

<long pause>

A: {Warm, challenging} Two questions for you, Kenji. <short pause> First, for your biggest data move, which limit would hit first, bytes or files? Second, what would the least-privilege credential look like for that job?
