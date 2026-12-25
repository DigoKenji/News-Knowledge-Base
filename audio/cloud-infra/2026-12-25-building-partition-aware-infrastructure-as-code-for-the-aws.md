---
type: Narration
title: Building partition-aware infrastructure as code for the AWS European Sovereign Cloud
description: Audio episode (about 8 minutes) on the note "Building partition-aware infrastructure as code for the AWS European Sovereign Cloud".
narrates: /notes/cloud-infra/2026-12-25-building-partition-aware-infrastructure-as-code-for-the-aws.md
lang: en
order: 3
est_minutes: 8
style: dialogue
notion_url: https://app.notion.com/p/441baf74172d812481d5e70f79c0b72b
---
A: {Upbeat, curious, leaning in} Let's talk about a problem most architects haven't hit yet. Your whole cloud setup is code, and suddenly it has to run somewhere that looks like AWS but isn't quite the same. What breaks? <short pause> Today's note is "Building partition-aware infrastructure as code for the AWS European Sovereign Cloud," from the AWS Architecture Blog, by Jonas Buerkel and Ben Freiberg.

B: {Calm, confident explanation with natural pauses} Right. Infrastructure as code means describing servers, networks and databases in version-controlled files, which a tool applies for you. The catch is that those files quietly assume where they run.

A: {Curious, a little skeptical} Why does that matter to an architect? Isn't it just another region? <short pause>

B: {Serious, measured} That's the trap. The sovereign cloud is a separate partition, with its own accounts, organization, identity system and billing. A commercial-only pipeline breaks on its first run there: commercial-prefixed names, a role that can't cross the boundary, and an image it can't pull.

A: {Half laughing} So the code was fine, until it wasn't. <short pause> Quick detour: what's a partition?

B: {Calm, explanatory} It's the top-level grouping of AWS Regions. Identities and most resources stay inside their partition. The commercial one is aws, the sovereign one is aws-eusc, and they don't trust each other's identities. |Right.| That's why hardcoded values break.

A: {Thoughtful, pulling it together} Okay. So what's the big idea?

B: {Calm, confident explanation with natural pauses} One codebase and one pipeline can deploy the same workload to both partitions. The code resolves partition values at deploy time, decides which services exist before deployment, gives each partition its own identity, and promotes artifacts in one direction only.

A: {Brisk, checking} So four moves. Got it?

B: {Amused, relaxed} |Mm-hmm.| Let's take them in order, starting with the partition itself.

A: {Upbeat, leaning in} First principle: never write the partition. What does that look like in code?

B: {Calm} Any literal arn:aws: string is a defect that only shows up in a second partition. An ARN, an Amazon Resource Name, is the unique ID AWS gives each resource, and its prefix carries the partition. In the Cloud Development Kit, CDK, a helper called formatArn fills in the partition at deploy time. The same line works in both places.

A: {Surprised, half laughing} So you just stop typing the prefix. <chuckles> Nice.

B: {Amused, relaxed} Pretty much. Terraform does it with data sources. The aws_partition data source returns the partition for your target region, and you build the policy ARN from that value.

A: {Thoughtful} But a grep over your source would catch those literals, right? <short pause>

B: {Calm, explanatory} Only the ones you typed. Library constructs and third-party modules can carry literals you never wrote. So the article scans the synthesized output with a tool called esc-preflight. It runs locally and sends none of your code anywhere.

A: {Upbeat} Second principle: decide service availability at synth or plan time. Why not wait for deployment to fail?

B: {Calm, confident explanation with natural pauses} Because a failed deployment is expensive. Each target becomes a configuration object listing its account, region and features. The commercial target has a Lambda function URL, and the sovereign one doesn't. The stack builds only what its target supports. |Yeah.| The difference is data, not a second copy of the stack.

A: {Curious} And not CloudFormation conditions? <short pause>

B: {Calm} The article warns against them. The resource stays in the template for both targets, so reviewers must work out the result in their heads. A plain if in CDK, or count in Terraform, shows exactly what each target gets.

A: {Thoughtful} Where do the flags come from?

B: {Calm} Not a hand-kept list, which drifts. Scan the commercial output with esc-preflight, and each reported difference becomes a flag. For Terraform, plan against the sovereign region, since a commercial plan already holds commercial ARNs.

A: {Upbeat, leaning in} Third principle is identity. I'd expect the hub-and-spoke model to break here. <short pause>

B: {Serious} It does. Each partition has its own identity and access management, IAM. A role in one can't assume a role in the other, so a central commercial deployment account can't reach into sovereign accounts. |Hmm.|

A: {Curious} Couldn't you just federate across?

B: {Calm, confident explanation with natural pauses} The authors advise against it for deployments. Federation exchanges a signed token for temporary credentials in the other partition. Cross-partition access should start from the more restrictive side, and commercial-into-sovereign runs the opposite way. Separate identities also keep commercial accounts out of your sovereign trust chain.

A: {Thoughtful} So what do they do instead?

B: {Calm} A separate OpenID Connect identity in each partition. OpenID Connect is an identity layer on top of OAuth 2.0. Quick detour: the continuous integration system, CI, presents a token, the cloud verifies it, and short-lived credentials come back. No stored access keys.

A: {Surprised} No stored keys? <gasp> Huh.

B: {Amused, relaxed} |Right.| And where the pipeline runs matters too. Hosted runners from GitHub or GitLab operate outside the sovereign partition, which conflicts with data residency. The article recommends self-hosted runners inside it.

A: {Curious} Fourth principle: promote images by digest, in one direction. Why digest, not tag?

B: {Calm, confident explanation with natural pauses} A digest is a hash of the image's bytes, so the same digest always means the same content. A tag, like a Git commit ID, can be moved to point at different bytes. So after copying, the destination digest must equal the source digest, or the job fails.

A: {Thoughtful} And signatures? I'd assume they come along for the ride. <short pause>

B: {Serious} That's the anti-pattern. Keys and trust stores belong to a partition. So verify at the source, re-sign in the sovereign partition, and encrypt with a key that lives there.

A: {Curious, leaning in} Where would this show up in a real system? <short pause>

B: {Calm, explanatory} A promotion job on a sovereign runner pulls commercial images with a pull-only role and no stored keys. A deployment job scans its own target and keeps the JSON report as evidence. When you retrofit existing code, the scan's findings sort into three tiers: fixes you apply, proposals you decide, and flags someone must own.

A: {Serious} What goes wrong most often?

B: {Calm} Three things. Literal partition strings look right until the second partition. Hosted runners break residency. And partition drift: if the sovereign side must run alone, merge its changes back into the source repository, not as images. Otherwise the next promotion won't include them.

A: {Half laughing} So images flow one way, but the changes still have to flow back.

B: {Calm} |Yeah.| Exactly. Enforce it with a pull role on one repository, no commercial trust in the target, and a resource control policy that denies reverse federation.

A: {Warm, slower} <long pause> Let's wrap up. Sovereign partitions are separate worlds, so resolve the partition instead of writing it. Decide service availability before deployment, and give each partition its own identity. Promote images by digest, one way, and re-sign them where they land.

B: {Warm, direct} Kenji, two questions to think about. Why does the article copy images by digest rather than by tag? And what does one-way promotion actually stop?
