---
type: Narration
title: Patching the Linux kernel for 99% faster build cache initialization
description: Audio episode (about 7 minutes) on the note "Patching the Linux kernel for 99% faster build cache initialization".
narrates: /notes/cloud-infra/2026-12-18-patching-the-linux-kernel-for-99-faster-build-cache-initiali.md
lang: en
order: 2
est_minutes: 7
style: dialogue
---
A: {Upbeat, curious, leaning in} Today's story sounds like a niche kernel patch, but every architect should hear it. Vercel's build-cache restores went from milliseconds to seconds after a routine Linux kernel upgrade. <short pause> Why should we care?

B: {Calm, confident explanation with natural pauses} Because the operating system under your platform is part of its performance contract. Nobody touched application code, and build times still got worse.

A: {Thoughtful} So the kernel matters even when the app doesn't change.

B: {Calm} Exactly. The piece is "Patching the Linux kernel for 99% faster build cache initialization," published on the Vercel blog by Janos Szathmary and Eric Dodds.

A: {Curious} Give me the big idea in plain words.

B: {Calm, confident explanation with natural pauses} A two-second slowdown in build-cache mounts came from a kernel change that forced unneeded disk writes. <short pause> One narrow patch restores the earlier behavior, and it went upstream. |Right.| Small fix, hard diagnosis.

A: {Relaxed} That's the part I want to dig into. Start with the setup. What's a build cache?

B: {Calm} It stores the results of earlier builds, so a later build can restore them instead of recomputing. At Vercel, that restore runs early, before dependencies install. So its speed adds straight to the wait before your code starts building. <short pause> It's easy to miss, because it looks like normal setup work.

A: {Curious, leaning in} How did they find it?

B: {Calm, confident explanation with natural pauses} They measured the whole pipeline. Quick detour: a build pipeline is just the ordered stages that turn a pushed commit into a live deployment. Each push runs six stages, from starting an isolated machine to deploying the output. <short pause> Fetching source got much faster, which made the other stages stand out. The cache restore, step three, took over two seconds on every build.

A: {Puzzled} Wait, so the faster step exposed the slow one?

B: {Calm} |Mm-hmm.| Right. Measuring stage by stage turned "builds are slow" into a specific target.

A: {Curious} Why does the cache use a SquashFS image instead of an archive?

B: {Calm, confident explanation with natural pauses} SquashFS is a compressed, read-only file system packed into one file. You don't unpack it first, so mounting takes milliseconds. <short pause> Unpacking a cache of up to five gigabytes would cost seconds on every build.

A: {Skeptical} Did they benchmark just one project?

B: {Calm} At first, yes, the same project over and over. Then they sampled real production builds. Most mounts were instant, but a real share took a second or more. <short pause> Two patterns stood out. Mount time grew with image size, and it was slow only right after download.

A: {Curious} So what was the cause?

B: {Calm, confident explanation with natural pauses} Linux keeps file data in memory, in the page cache, and writes it to disk later. Data not yet on disk is called "dirty." A just-downloaded image is mostly dirty, which fits the timing clue. <short pause> A proof of concept flushed the image during download, and mount time dropped from 2.58 seconds to 4 milliseconds.

A: {Puzzled} But SquashFS is read-only. Why would a mount wait on writes?

B: {Calm} Good question. Checking kernel upgrades answered it. The build machines' guest kernel moved from Linux 6.12 to 6.18. Quick detour: a guest kernel is the operating system core inside a virtual machine, a VM, which shares a physical host with other VMs.

A: {Surprised} Oh, so a routine upgrade caused it.

B: {Calm} |Yeah.| Yes. Now, what's a loop device? It lets Linux treat an ordinary file as a disk, so the file system inside can be mounted and read right away.

A: {Curious} And direct I/O? That's the other mode in the note.

B: {Calm, confident explanation with natural pauses} I/O means input and output. By default, a loop device reads through the page cache, so it sees dirty data. Direct I/O skips the cache and reads straight from disk, so it has to wait for dirty data to be written first. <short pause> Build machines used the default, so they never needed that wait.

A: {Half laughing, exasperated} So the change made every attach wait, for nothing.

B: {Calm} Right. Before Linux 6.15, the flush happened only for direct I/O. From 6.15 on, it runs on every attach. Build machines are discarded after each build, so writing that data to disk gained nothing.

A: {Curious} Why would the kernel do that at all?

B: {Calm, confident explanation with natural pauses} There was a real reason. The kernel's lock checker flagged a possible deadlock when the file behind a loop device was swapped. <short pause> Flushing before pausing closed that cycle, but the flush became unconditional. That's the lesson: a safety fix can spread its cost to cases that never needed it.

A: {Thoughtful} Where does this show up in a system an architect designs?

B: {Calm} Anywhere a platform layer sits under your app. Caching, containers and virtual machines all rely on lower layers that can change without an application change. <short pause> The note's example is a routine patch moving tail latency.

A: {Serious} Okay, what should we watch out for?

B: {Calm, confident explanation with natural pauses} Two things. First, scope the fix. Limit the new requirement to the callers that need it. Second, measure the tail, not just the average. |Hmm.| The gain at P99, the 99th percentile, was fourteen seconds. The average gain was 2.3.

A: {Upbeat} Oh, so the slowest builds got the biggest win.

B: {Calm} Yes, and that's the group users feel most.

A: {Curious} What happened after the fix?

B: {Calm, confident explanation with natural pauses} They rolled it out on December third. Build initialization got 2.3 seconds faster on average. In a sandbox, a 512 mebibyte file attached in under 0.1 seconds, down from about 3.5. <short pause> The fix was applied to the block tree on December 9, queued for Linux 7.5, and tagged for stable backport.

A: {Calm, reflective} <long pause> Let's recap. A routine kernel upgrade slowed cache mounts. The cause was a flush that every attach now waits for, and the narrow fix restores the earlier behavior. Platform layers are part of your performance contract.

B: {Calm} |Right.| And that's the takeaway.

A: {Thoughtful} Two questions to think about. <short pause> Which platform upgrades in your system could move tail latency, and would you catch them before rollout? And when a safety fix adds cost, how would you limit it to the paths that need it?
