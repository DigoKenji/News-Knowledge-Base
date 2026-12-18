---
type: Article Summary
title: Patching the Linux kernel for 99% faster build cache initialization
description: A routine Linux kernel upgrade slowed Vercel's build-cache mounts, and a narrow flush fix restored speed and
  went upstream.
resource: https://vercel.com/blog/patching-the-linux-kernel-for-99-faster-build-cache-initialization
tags:
- cloud-infra
- performance-regression
- latency-throughput
- caching
- virtualization-containers
- observability
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-18T06:47:00-03:00'
sources:
- resource: https://vercel.com/blog/patching-the-linux-kernel-for-99-faster-build-cache-initialization
  title: Patching the Linux kernel for 99% faster build cache initialization
  author: Janos Szathmary, Eric Dodds
status: stable
source_url: https://vercel.com/blog/patching-the-linux-kernel-for-99-faster-build-cache-initialization
source: Vercel
source_type: blog
published: '2026-12-16'
domain: cloud-infra
concepts:
- performance-regression
- latency-throughput
- caching
- virtualization-containers
- observability
selected_by: theme
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/43abaf74172d8154ba8ee46c508faff8
---

## 🎯 Core thesis
A two-second slowdown in build-cache mounts came from a Linux kernel change that forced unneeded disk flushes, and a narrow patch that restores the earlier behavior fixed it and was applied upstream.

## 🧭 Why the author wrote it
Vercel has spent 18 months cutting build and deploy time, and after a routine kernel upgrade, build-cache restores began taking seconds instead of milliseconds. The article follows the investigation from symptom to kernel commit to upstream patch. If the thesis holds, anyone running a kernel that includes the fix gets the same speedup when attaching freshly written files.

## Opening: the speed goal and the regression
Vercel says it is "obsessed with speed," and artifact deployments from the Vercel CLI are measured in milliseconds. The argument is that the faster code becomes a live URL, the faster you and your agents can verify it and ship it. Over the last 18 months the team cut build initialization time by 45% and I/O wait for file writes by 75%. A further 30% came from splitting the build cache into parts and downloading them in parallel, and deployments became up to 7 seconds faster by moving work off the critical path. The latest win came from a regression in the Linux kernel: a routine kernel upgrade, applied to keep the VM infrastructure secure, made build-cache restores take seconds instead of milliseconds.

### Build cache restore
A build cache stores the results of earlier builds so a later build can restore them instead of recomputing them. At Vercel, the restore happens early in each build, before dependencies are installed and the build runs. Its speed therefore adds directly to the time before the user's code starts building. A slow restore is easy to miss because it looks like normal setup work. The article shows that it only became visible once the team measured each step of the build.

## How we found the kernel regression
Vercel's build pipeline runs six steps for each pushed commit: start an isolated build machine, fetch the source, restore the build cache, install dependencies, run the build, and deploy the output to a live URL. Fetching the source happens on every build, and for a large repo a fresh clone can take tens of seconds. The team wanted to fetch only the new commit, so it benchmarked the full run from commit to build command. The source step got much faster, which made the other steps stand out in the traces. Step 3, the cache restore, took over two seconds on every build.

### Build pipeline
The build pipeline is the ordered set of stages that turns a pushed commit into a live deployment. Each build runs on an isolated machine, so each stage's cost is paid again on every build. Per-stage timings in traces show where the time goes, and they reveal the next bottleneck once you speed up an earlier one. In this case, the faster source step exposed the slow restore step. Measuring stage by stage is what turned a vague "builds are slow" into a specific target.

### SquashFS build-cache image
A SquashFS image is a compressed, read-only file system packed into a single file. Unlike a tar archive, it does not have to be unpacked ahead of time, so mounting it normally takes only milliseconds. Vercel attaches the cache file as a loop device, mounts it, and reads files on demand. The team chose mounting over unpacking because a build cache can be up to 5 GB compressed, and unpacking would cost seconds on every build. The article also notes that streaming files from a tar archive and unpacking during download could give similar performance, so even a mount that costs seconds would defeat the purpose.

### Sampling production builds
The initial benchmark built the same project over and over, so the team sampled a wider set of production builds. Most mounts still finished in milliseconds, but a material number took a second or more. Two patterns separated the normal restores from the slow ones: mount time grew with the size of the cache image, and mounting was slow only right after the download finished. With enough time, large images mounted instantly. Together, these clues pointed at how the file gets written to disk, not at the download or the cache contents.

> ❌ **Anti-pattern — benchmarking one repeated case:** Measuring by building the same project over and over. **Why people do it:** It is simple to set up and gives stable, comparable numbers. **Consequence:** The result describes one project in one cache state and misses how often the slowdown happens in production. **Fix:** Sample a wide set of real production builds to see the actual distribution, as Vercel did.

> 🔎 Added context: The "why people do it" and "consequence" lines are my reading of the author's point, not statements the author made.

## Chasing down the source of the problem
The team first examined its own compute runtime and could not confirm a regression there. The next suspect was the layer below the runtime, where the cache images were written and mounted inside the build machine's operating system. The hypothesis was that the mount was waiting on writes to disk. A proof of concept that flushed the image to disk during download, and waited until dirty data cleared, dropped mount time from 2.58 seconds to 4 milliseconds. That confirmed the slowdown came from dirty data waiting in memory. The puzzle was that SquashFS is read-only and nothing writes to the image, so there was no reason for the mount to wait. Checking recent kernel upgrades resolved it: a few months earlier, the guest kernel in the build VMs had moved from Linux 6.12 to 6.18. Agents compared the loop-device code across the two versions and found the commit that made attaching a file always wait for its dirty data to reach disk. Because build machines attach and mount in a single call, the new requirement showed up as a slow mount.

### Page cache and dirty data
Linux keeps file data in memory, in the page cache, and writes it out to disk in the background. Data that has not yet reached disk is called "dirty." This lets a download finish without waiting on the disk, and lets a reader use the data straight from memory. The timing clue fits this model. A just-downloaded image is mostly dirty, while an image downloaded a few minutes earlier has already been written out, so the slowdown disappears.

## What changed in the kernel
A loop device lets Linux treat an ordinary file as if it were a disk. Once the SquashFS image is attached this way, the file system inside it can be mounted and read immediately, without unpacking anything.

### Loop device
A loop device exposes an ordinary file as a block device, so the kernel can mount a file system stored inside that file. Vercel uses it to read the compressed cache image on demand. Attaching and mounting are the setup steps, and the cost of setup is where the regression appeared. The device can read its backing file in one of two modes, and the difference between those modes is what the regression turns on.

### Direct I/O versus the page cache
By default, a loop device reads through the page cache, so it can see dirty data that has not yet reached disk. In direct I/O mode, it skips the page cache and reads straight from disk. Direct I/O therefore has to wait for dirty data to be written before it can read. Vercel's build machines use the default mode, so they never needed that wait.

### Flush at setup
A flush writes out dirty data to disk. Before Linux 6.15, the loop driver flushed at setup only when the device was going to use direct I/O. Starting with 6.15, it flushes every time a file is attached, in either mode. Every Vercel build then waited for its cache image to reach disk before mounting it, even though nothing needed that data on disk. The article adds that build machines are discarded after each build, so writing the data to disk gains nothing.

### Deadlock fix behind the change
The change was made for a real reason. The kernel's lock checker reported a possible deadlock when the file behind a loop device was swapped. To swap, the kernel pauses the device and flushes the new file, but that flush needed a lock, and a file system could hold that lock while waiting to send data to the paused device. The device needed the flush to finish before it could resume, which closed a cycle. Flushing before pausing removes the cycle. The cost is that the flush became unconditional, so it ran in both modes. A code comment, "We might switch to direct I/O mode," shows the choice was deliberate, but it did not account for default-mode devices that never needed the flush.

> ❌ **Anti-pattern — making a safety fix unconditional:** Applying a flush to every case to close one deadlock path, including cases that never reach that path. **Why people do it:** It is the simplest way to guarantee ordering for every caller. **Consequence:** Default-mode loop devices, which never needed the flush, pay for it on every attach, and large, freshly downloaded images mount slowly. **Fix:** Limit the new requirement to the callers that need it, as the Vercel patch does for the setup path.

> 🔎 Added context: The "fix" line describes what the article's patch does; it is not presented as a general rule by the author.

## Patching the kernel
The fix restores the pre-6.15 condition: the loop driver flushes at setup only when the device will use direct I/O mode. The patch touched one file, adding seven lines and removing five. Loop devices that switch to direct I/O after setup still get flushed, because that switch runs its own flush. The original deadlock cannot return, because at setup the device is not paused, so the flush has nothing to wait behind.

### Targeted setup flush
The setup flush is now conditional on the mode the device will use. Devices in the default mode skip the wait, and devices that need direct I/O keep the ordering they require. The mode change after setup is covered by its own flush, so no path loses protection. This is the same scoping idea as the original fix, applied to the case that needs it.

### Sandbox reproduction
To test the patch, the team used AI to build a sandbox VM with a throttled disk and a freshly written file, recreating the conditions that caused the slowdown. With the fix, a freshly written 512 MiB file attached to a loop device in under 0.1 seconds, down from about 3.5 seconds. The block layer's test suite, blktests, gave the same results as before the patch.

The team shipped the patch in its own kernel build and rolled it out to build machines on December 3. Build initialization is now 2.3 seconds faster on average, 6.5 seconds faster at P90, and 14 seconds faster at P99. For a small Python backend, the cache mount went from 1.3 seconds to 3 milliseconds. For one of the largest Next.js docs sites, it went from 8.6 seconds to 8 milliseconds.

> 🔎 Added context: P99 is the 99th-percentile time, the duration that 99 out of 100 builds beat. A 14-second gain at P99 therefore affects the slowest builds most.

## Upstreaming the fix
The team sent the patch to the Linux block maintainers shortly after finding the root cause. Christoph Hellwig, who had also reviewed the original commit, reviewed the fix on November 30. Jens Axboe applied it to the block tree on December 9, queued for Linux 7.5. Once it lands, anyone running a kernel with the fix who attaches a freshly written file gets the same speedup. The article closes with an invitation to talk to the team about hiring.

### Upstream review
Kernel changes go to the maintainers of the affected subsystem, here the block layer. The reviewer of the original change was also the reviewer of the fix, which is useful because he knows why the flush was added in the first place. The fix had to satisfy the deadlock concern as well as the performance regression, so the review covered both.

### Backport tagging
The fix is tagged for backport to stable kernels, which asks for it to be carried into the maintained stable branches as well as the next mainline release.

> 🔎 Added context: Backporting is useful because teams running older stable kernels can receive the fix without moving to the next major kernel version.

## 🧠 Mental models
### Two clues to narrow the layer
**The model:** When a symptom grows with one variable (image size) and fades with time since an event (the download), the cause is often a shared state that both depend on, here dirty data waiting in memory.
**How to apply it:** Plot the symptom against size and time since the event before choosing a layer to inspect, so the search narrows to the layer that holds that state.

### Prove the cause cheaply
**The model:** A short experiment that forces the suspected condition to clear can confirm a cause before the root cause is fully understood.
**How to apply it:** Build a proof of concept that removes the suspect condition, such as flushing during download, and check whether the symptom disappears. Here, mount time dropped from 2.58 seconds to 4 milliseconds.

### Scope a fix to the case that needs it
**The model:** A fix that closes one hazard path can impose cost on every path, so the new behavior should be limited to the cases where the hazard exists.
**How to apply it:** Identify which callers can reach the original hazard, such as devices paused during a file swap, and gate the new work on that condition, as the setup-only flush does.

## 🔑 Key takeaways
- Mounts that grew with image size and were slow only right after download pointed at dirty data waiting in memory.
- Linux 6.15 made the loop driver flush on every attach, so default-mode devices waited on disk for no benefit.
- The build VMs' guest kernel moved from Linux 6.12 to 6.18, which brought in the change and turned a routine upgrade into a slow mount.
- A proof of concept that flushed during download cut mount time from 2.58 seconds to 4 milliseconds, confirming the cause.
- A seven-line, one-file patch that flushes at setup only for direct I/O cut a 512 MiB attach from about 3.5 seconds to under 0.1 seconds.
- After rollout on December 3, build initialization was 2.3 seconds faster on average and 14 seconds faster at P99.
- The fix was applied to the block tree on December 9, queued for Linux 7.5, and tagged for stable backport.

## 🏛️ For Kenji
This is your interpretation, not the author's. For an architect, the case shows that OS and kernel versions are part of a platform's performance contract, and a routine patch upgrade can move tail latency without anyone changing application code. The question it raises: which platform-layer upgrades does your team measure against P99 before rollout, and who owns that check?

## 📚 Reading plan
### From the article
- No links are cited in the article.
### To go further
- Linux loop driver source and its setup and flush logic: to see the 6.15 change and its direct I/O branch firsthand.
- Linux page cache and dirty page writeback: to understand when written data actually reaches disk.
- blktests, the Linux block layer test suite: to see how kernel block changes are validated.

## 🔗 Concepts
- [Performance regression](/concepts/software-engineering/performance-regression.md)
- [Latency, throughput and tail latency](/concepts/backend-systems/latency-throughput.md)
- [Caching](/concepts/backend-systems/caching.md)
- [Virtualisation and containers](/concepts/cloud-infra/virtualization-containers.md)
- [Observability (logs, metrics, traces)](/concepts/cloud-infra/observability.md)
