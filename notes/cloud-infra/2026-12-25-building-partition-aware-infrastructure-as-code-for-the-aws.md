---
type: Article Summary
title: Building partition-aware infrastructure as code for the AWS European Sovereign Cloud
description: Partition-aware infrastructure code lets one CDK or Terraform codebase and pipeline deploy to both AWS partitions
  without hardcoded ARNs or long-lived keys.
resource: https://aws.amazon.com/blogs/architecture/building-partition-aware-infrastructure-as-code-for-the-aws-european-sovereign-cloud
tags:
- cloud-infra
- infrastructure-as-code
- ci-cd
- identity-access-management
- oidc
- least-privilege
- policy-as-code
- content-addressed-storage
- correlated-failure
- encryption
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-25T06:47:00-03:00'
sources:
- resource: https://aws.amazon.com/blogs/architecture/building-partition-aware-infrastructure-as-code-for-the-aws-european-sovereign-cloud
  title: Building partition-aware infrastructure as code for the AWS European Sovereign Cloud
  author: Jonas Buerkel and Ben Freiberg
status: stable
source_url: https://aws.amazon.com/blogs/architecture/building-partition-aware-infrastructure-as-code-for-the-aws-european-sovereign-cloud
source: AWS Architecture Blog
source_type: blog
published: '2026-12-23'
domain: cloud-infra
concepts:
- infrastructure-as-code
- ci-cd
- identity-access-management
- oidc
- least-privilege
- policy-as-code
- content-addressed-storage
- correlated-failure
- encryption
- ai-agent
- oauth2
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/441baf74172d812481d5e70f79c0b72b
---

## 🎯 Core thesis
One CDK or Terraform codebase and one pipeline can deploy the same workload to commercial AWS Regions and to the AWS European Sovereign Cloud, if the code resolves partition-specific values at deploy time, decides service availability before deployment, gives each partition its own identity, and promotes artifacts by digest in one direction only.

## 🧭 Why the author wrote it
The authors start from a landing zone that is already live in the AWS European Sovereign Cloud, with a first workload ready to move. Infrastructure code written for the commercial partition fails on its first run there. If the thesis is right, adding the new partition becomes a configuration change instead of a fork of the codebase.

## Introduction
> 🔎 Added context: The article's opening has no heading of its own, so it is labelled here for navigation.

The opening names three failures that a commercial-only pipeline hits in the new environment. The CDK app synthesizes ARNs that start with `arn:aws:`, the deployment role in the central account cannot assume a role in the new environment, and the stack references a container image in a registry that the new environment cannot pull from. The authors trace all three to one cause. The AWS European Sovereign Cloud is a separate partition, with partition ID `aws-eusc`, Region `eusc-de-east-1`, and endpoints under `amazonaws.eu`. It has its own accounts, its own AWS Organizations organization, its own IAM and its own billing. Infrastructure code that is not partition-aware fails there, even if it assumes the `aws` partition only implicitly.

The post describes how to build one CDK or Terraform codebase and one pipeline that deploy the same workload to both partitions, without hardcoded ARNs or long-lived access keys. It gives four principles with CDK and Terraform examples. It also introduces esc-preflight, a command-line tool that scans a CloudFormation template, a CDK cloud assembly or a Terraform plan against AWS European Sovereign Cloud capabilities before deployment.

### Infrastructure as code
> 🔎 Added context: Infrastructure as code (IaC) means describing cloud resources in version-controlled files that a pipeline applies, instead of configuring them by hand. The files are only correct for the account and Region they are applied to, so values they hardcode become properties of one target.

The article's pipeline deploys the workload from IaC. Each CDK app or Terraform configuration encodes assumptions about the partition, such as the ARN prefix or the registry host. Those assumptions are invisible in code review and only fail when the pipeline runs against the second partition.

### AWS CDK
> 🔎 Added context: The AWS Cloud Development Kit (CDK) writes infrastructure in a programming language. Running `cdk synth` turns the app into a cloud assembly, which the article scans later as a `cdk.out` directory.

The article's CDK app is the source of the first failure, because its generated ARNs carry the commercial prefix. The fix is to have the framework emit partition-neutral values, not to edit the output by hand. Later sections show the CDK helpers that do this.

### Landing zone
> 🔎 Added context: A landing zone is the baseline set of accounts, identity and guardrails that is built before workloads move in.

The article links the term to the Landing Zone Accelerator on AWS documentation. In the article's framing, the landing zone is the point of departure: it is already live in the new partition, so the remaining work is the workload's IaC and pipeline.

### esc-preflight
The article introduces esc-preflight as an open source CLI. It scans a CloudFormation template, a `cdk.out` directory or `terraform show -json` output. It reports every literal partition, DNS suffix, Region, Availability Zone, account ID and resource ID, such as an AMI, subnet or security group ID, found in resource properties and outputs. For each finding it returns a replacement in the language of the input. The scanner runs locally, makes no AI model calls, reads only public data over HTTPS and sends none of your code or templates. For the same input and upstream data it produces the same report.

## Changes at a partition boundary
The article summarizes the differences that affect infrastructure code in Table 1.

### Partition
A partition is the top-level grouping of AWS Regions. Identities, resources and most service features stay inside their partition. The commercial partition is `aws` and the AWS European Sovereign Cloud is `aws-eusc`, so ARN prefixes, endpoint domains, IAM and STS endpoints, role assumption and ECR replication all differ between them.

| Item | AWS Regions | AWS European Sovereign Cloud |
| --- | --- | --- |
| Partition | `aws` | `aws-eusc` |
| ARN prefix | `arn:aws:` | `arn:aws-eusc:` |
| Endpoint domain | `amazonaws.com` | `amazonaws.eu` |
| IAM endpoint | global, `iam.amazonaws.com` | Regional, `iam.eusc-de-east-1.amazonaws.eu` |
| STS endpoints | global and Regional | Regional, `sts.eusc-de-east-1.amazonaws.eu` |
| Role assumption with `sts:AssumeRole` | within the `aws` partition only | within the `aws-eusc` partition only |
| ECR replication and pull-through cache | across Regions and accounts within the partition | within the partition only |

### Service availability
Service availability can also differ between partitions. The article's consequence is that a different partition must be treated as a deployment target that the existing CI/CD system reaches from outside, through a separate identity.

## Principle 1: Never write the partition
Every literal `arn:aws:` or `amazonaws.com` in your code is a defect that appears only in a second partition. CloudFormation resolves the partition itself, and CDK and Terraform expose the same information so that the code never needs to name it.

### CloudFormation pseudo parameters
> 🔎 Added context: Pseudo parameters are values that CloudFormation fills in at deploy time, not values you write in the template.

The article names `AWS::Partition` and `AWS::URLSuffix` as the pseudo parameters that resolve the partition and the DNS suffix. CDK and Terraform use these under the hood, so the source only needs to ask for the value.

### Partition-aware CDK helpers
In CDK, `Aws.PARTITION` gives the partition string where it is needed. `Stack.formatArn()` builds ARNs, and `ManagedPolicy.fromAwsManagedPolicyName()` references AWS managed policies. Each of these emits a value that CloudFormation resolves at deploy time. For trust policies, `ServicePrincipal` renders the `<service>.amazonaws.com` name, which the AWS European Sovereign Cloud uses as well.

```typescript
// Resolves to arn:aws:… or arn:aws-eusc:… at deploy time
const secretArn = Stack.of(this).formatArn({
  service: 'secretsmanager',
  resource: 'secret',
  resourceName: 'app/*',
  arnFormat: ArnFormat.COLON_RESOURCE_NAME,
});

executionRole.addManagedPolicy(
  ManagedPolicy.fromAwsManagedPolicyName('service-role/AmazonECSTaskExecutionRolePolicy'),
);
```

**What this does:**
- `formatArn()` takes service, resource and resource name, and leaves the partition to CloudFormation, so the same line works in both partitions.
- The comment states the outcome: the value resolves to `arn:aws:` or `arn:aws-eusc:` depending on the deploy target.
- `ArnFormat.COLON_RESOURCE_NAME` fixes the ARN shape that the secret needs, so only the partition varies.
- `fromAwsManagedPolicyName()` avoids typing the managed policy ARN, which carries the partition.

> ❌ **Anti-pattern — Literal partition in ARNs:** writing `arn:aws:` or an `amazonaws.com` host into code. **Why people do it:** the article does not give a reason; the literal works in the commercial partition, so it looks correct. **Consequence:** the defect appears only when a second partition is deployed. **Fix:** use `Aws.PARTITION`, `formatArn()` and `ServicePrincipal`, or the Terraform data sources below.

### Terraform partition data sources
In Terraform, the `aws_partition` data source returns the partition ID, DNS suffix and reverse DNS prefix for the Region that the provider targets. The `aws_service_principal` data source returns the service principal name for that Region.

```hcl
data "aws_partition" "current" {}

data "aws_service_principal" "ecs_tasks" {
  service_name = "ecs-tasks"
}

locals {
  exec_policy_arn = "arn:${data.aws_partition.current.partition}:iam::aws:policy/service-role/AmazonECSTaskExecutionRolePolicy"
}
```

**What this does:**
- `data "aws_partition" "current" {}` reads the partition for the provider's Region, with no arguments.
- `aws_service_principal` takes a service name and returns the principal for the current Region, so the trust policy does not hardcode it.
- The `locals` block builds the managed policy ARN from the partition value rather than from a literal `arn:aws:` string.
- The result is a single expression that works for both partitions.

### Scanning output, not only source
Conventions erode over time, so the article says to enforce them in CI. A grep over your own source catches regressions cheaply, but it misses literals that do not appear in your code, such as those from construct libraries and third-party Terraform modules. The article therefore checks the synthesized or planned output instead.

```bash
AWS_REGION=eusc-de-east-1 cdk synth && esc-preflight scan
```

**What this does:**
- `AWS_REGION=eusc-de-east-1` sets the target Region for the synthesis, so the output is generated for the AWS European Sovereign Cloud.
- `cdk synth` produces the cloud assembly that the scanner reads.
- The `&&` means the scan runs only if synthesis succeeds.
- `esc-preflight scan` runs on the output; the article's example passes no input path.

> ❌ **Anti-pattern — Grep-only checking:** relying on a search of the source for partition literals. **Why people do it:** the article does not say; a grep is cheap and familiar. **Consequence:** literals that come from construct libraries or third-party modules pass unnoticed. **Fix:** scan the synthesized or planned output with esc-preflight.

## Principle 2: Decide service availability at synth or plan time
Because availability differs, some resources exist in only one partition. The article says to resolve these differences at synth or plan time, not when CloudFormation or Terraform applies the change. When deployment fails on an unsupported resource, the pipeline has already done most of its work.

### Target configuration object
Each target is modelled as a configuration object that lists its account, its Region and the features it supports. The stack reads the object and generates only the resources that the target supports.

```typescript
export interface TargetConfig {
  readonly name: 'commercial' | 'esc';
  readonly env: { account: string; region: string };
  readonly functionUrl: boolean;
}

export const targets: TargetConfig[] = [
  { name: 'commercial', env: { account: '111111111111', region: 'eu-central-1' },
    functionUrl: true },
  { name: 'esc', env: { account: '222222222222', region: 'eusc-de-east-1' },
    functionUrl: false },
];
```

**What this does:**
- `name` is a union of two literal values, so the compiler rejects any third target.
- `env` carries the account and Region, which are the only values that differ at the deployment level.
- `functionUrl` is a per-target feature flag, set to `true` for commercial and `false` for the AWS European Sovereign Cloud.
- The two entries show that the difference is data, not a second copy of the stack.

### Conditional resources: plain `if` over `CfnCondition`
In the stack, a plain `if (config.functionUrl) { fn.addFunctionUrl({ authType: FunctionUrlAuthType.AWS_IAM }); }` decides whether the Lambda function URL exists. The other target gets a different entry point, for example an Application Load Balancer with the function as a target. In Terraform, the same flags are passed as variables and used with `count` or `for_each`.

```hcl
variable "enable_function_url" {
  type = bool
}

resource "aws_lambda_function_url" "this" {
  count              = var.enable_function_url ? 1 : 0
  function_name      = aws_lambda_function.this.function_name
  authorization_type = "AWS_IAM"
}
```

**What this does:**
- `variable "enable_function_url"` is the per-target flag, supplied by each target's configuration.
- `count = var.enable_function_url ? 1 : 0` creates the resource only for targets that support it.
- `authorization_type = "AWS_IAM"` sets IAM authorization explicitly, so the function URL is not left open.
- The resource is absent from the other target's plan, so reviewers see exactly what each target deploys.

> ❌ **Anti-pattern — CloudFormation condition for target differences:** using `CfnCondition` to switch resources per target. **Why people do it:** the article does not say; it is a built-in mechanism. **Consequence:** the resource stays in the template for both targets, so the template no longer shows what each target deploys, and reviewers must evaluate conditions in their heads. **Fix:** use a plain `if` in CDK, or `count` or `for_each` in Terraform.

### Explicit security defaults
The article says to set security-relevant defaults explicitly instead of relying on partition defaults. For example, S3 Block Public Access should be configured on every bucket in both partitions. With explicit settings, the templates for the two targets differ only where the configuration object says they should.

> ❌ **Anti-pattern — Relying on partition defaults:** leaving security settings to whatever the partition provides. **Why people do it:** the article does not say; defaults require no code. **Consequence:** the two partitions can behave differently without any visible change in code. **Fix:** set the value explicitly, such as S3 Block Public Access on every bucket, in both partitions.

### Deriving the feature flags from a scan
Do not maintain the list of features by hand. The article's method is to scan the synthesized output of the current commercial target with esc-preflight. For Terraform, create the plan against `eusc-de-east-1`, because a commercial plan has already resolved ARNs to `arn:aws:` and would produce false positives. Each service difference that the scan reports becomes a flag in the configuration object.
The report also quotes and links to the AWS European Sovereign Cloud User Guide, and shows each service's roadmap state, such as a planned quarter or "not expanding".

By default the scanner runs in public mode and reads only public data. For checks against your own account, run it in live mode against an account you own in the AWS European Sovereign Cloud, with `esc-preflight scan --profile <esc-profile>` or `--live` in a pipeline. Live mode adds checks for Availability Zones, Amazon Bedrock model inference, Amazon RDS DB instance classes and resource properties. It also checks Region opt-in, quotas, service control policies and public AWS SSM parameters. It needs only read-only List, Describe and Get access.

> ❌ **Anti-pattern — Hand-maintained feature list:** keeping the list of supported features in the team's own notes. **Why people do it:** the article does not say; a list is simple to start with. **Consequence:** the list drifts from what the partition actually offers. **Fix:** derive the flags from a scan of the output.

## Principle 3: One pipeline, two independent identities
Each partition has its own IAM, so a credential issued in one partition is not valid in the other. A role in an `aws` account cannot call `sts:AssumeRole` on a role in an `aws-eusc` account, and resource policies cannot name principals from the other partition. The common hub-and-spoke model, in which a central deployment account assumes roles in workload accounts, therefore stops at the partition boundary.

### Cross-partition federation
> 🔎 Added context: A JWT (JSON Web Token) is a signed token that carries claims about its holder. Here AWS signs it, and the other partition checks the signature before issuing credentials.

IAM outbound identity federation supports cross-partition access, including the AWS European Sovereign Cloud. A workload calls `sts:GetWebIdentityToken` in its own partition to get a short-lived JWT, then exchanges it for temporary credentials in the other partition with `sts:AssumeRoleWithWebIdentity`. The article advises against using it to deploy from a central commercial account into the AWS European Sovereign Cloud, for two reasons:

1. Initiate cross-partition access from the more restrictive partition toward the less restrictive one. A deployment from the commercial partition runs the opposite way.
2. A separate identity per partition also keeps every account in the commercial partition out of the trust chain of your accounts in the AWS European Sovereign Cloud.

Federation fits a workload in the AWS European Sovereign Cloud that must read from the commercial partition, such as a promotion job that pulls images from Amazon ECR. It is off until enabled on the source account. Once enabled, a resource control policy on the `aws:FederatedProvider` condition key can restrict which issuers in the destination organization may federate into an account.

> ❌ **Anti-pattern — Central commercial account deploys into the AWS European Sovereign Cloud by federation:** one commercial deployment account federates into ESC accounts. **Why people do it:** the article does not say; it reuses the hub-and-spoke model. **Consequence:** the commercial partition enters the trust chain of the ESC accounts, and the request runs in the less restrictive direction. **Fix:** give the pipeline a separate identity in each partition.

### Separate OIDC identity per partition
> 🔎 Added context: OpenID Connect (OIDC) is an identity layer on top of [OAuth 2.0](/concepts/security/oauth2.md). Here the CI system issues a token that the cloud provider verifies before it issues credentials.

The article's alternative is to give the pipeline a separate identity in each partition. With GitHub Actions or GitLab CI, create an IAM OIDC identity provider for the CI system in each partition, and one deployment role per partition that trusts it. Each deployment job requests a short-lived OIDC token from the CI system and exchanges it for temporary credentials in its own partition. The CI system stores no IAM access keys, and no role in one partition depends on an identity in the other.

### Where the pipeline runs
The article says to decide first where the pipeline itself runs. If workloads in the AWS European Sovereign Cloud must keep deploying when the commercial partition is unreachable, run the pipeline, or a standby pipeline that can take over, inside the AWS European Sovereign Cloud.

Data residency also determines where the deployment job for the AWS European Sovereign Cloud runs. Runners that GitHub or GitLab host run on infrastructure they operate, outside the AWS European Sovereign Cloud. For that job, the article recommends self-hosted runners inside the partition, for example on Amazon EC2 or Amazon ECS. If the whole CI system must stay there, run GitHub Enterprise Server or a self-managed GitLab instance in the partition.

> ❌ **Anti-pattern — Hosted runners for the partition job:** running the AWS European Sovereign Cloud deployment on runners that GitHub or GitLab operate. **Why people do it:** the article does not say; hosted runners need no setup. **Consequence:** the job runs outside the partition, which conflicts with data residency. **Fix:** run self-hosted runners inside the AWS European Sovereign Cloud.

### IAM Roles Anywhere
For build agents outside AWS that cannot use OIDC, [IAM Roles Anywhere](https://aws.amazon.com/iam/roles-anywhere/) is available in the AWS European Sovereign Cloud. It issues temporary credentials against X.509 certificates from your own certificate authority.
> 🔎 Added context: An X.509 certificate is a standard format for a public-key certificate; here your own certificate authority signs it.

```yaml
permissions:
  id-token: write
  contents: read

jobs:
  deploy-esc:
    runs-on: [self-hosted, esc]
    steps:
      - uses: aws-actions/configure-aws-credentials@v6
        with:
          role-to-assume: ${{ vars.ESC_DEPLOY_ROLE_ARN }}
          aws-region: eusc-de-east-1
      - run: npx cdk deploy --all -c target=esc --require-approval never
```

**What this does:**
- `id-token: write` lets the job request the OIDC token that the cloud trusts, with no stored keys.
- `contents: read` limits the job's token to reading the repository.
- `runs-on: [self-hosted, esc]` pins the job to runners inside the partition.
- `role-to-assume` takes the partition's own deployment role from a variable, and `aws-region: eusc-de-east-1` sets the target Region.

The commercial job has the same structure, with its own role and Region. Keep the resources a deployment needs in each partition as well, so a deployment to one partition never depends on the other. Run `cdk bootstrap` in each target account.

### Separate Terraform state per partition
For Terraform, give each partition its own root module and its own Amazon S3 state bucket in that partition, with native S3 locking through `use_lockfile`.

> ❌ **Anti-pattern — One state for both partitions:** a single Terraform state that spans both partitions. **Why people do it:** the article does not say; one state is the default layout. **Consequence:** one process needs credentials for both partitions, and their failure domains are coupled. **Fix:** one root module and one state bucket per partition.

### Scan gate in the deployment job
Each deployment job scans its own target before it deploys. The job for the AWS European Sovereign Cloud already holds credentials for its target account, so it can run esc-preflight in live mode at no extra setup cost. The deployment role needs read access for the scan, and the esc-preflight repository contains a minimal read-only policy. A plan stores resolved values, so the scan must read a plan created against `eusc-de-east-1`.

```yaml
      - run: |
          terraform -chdir=terraform/envs/esc plan -out=tfplan
          terraform -chdir=terraform/envs/esc show -json tfplan \
            | esc-preflight scan --live --fail-on blocker,hazard -q --out esc-report.json
      - uses: actions/upload-artifact@v7
        with:
          name: esc-preflight-report
          path: esc-report.json
```

**What this does:**
- The plan is written to `tfplan` and then converted to JSON with `show -json`, which is the input the scanner reads.
- `--live` makes the scan read the target account directly, using the credentials the job already holds.
- `--fail-on blocker,hazard` makes the job fail on the findings listed below.
- `--out esc-report.json` writes a JSON report, which the next step uploads as an artifact.

With `--fail-on blocker,hazard`, the job exits with code 2 when the scan finds any of the following:

> 📋 **Checklist — Findings that fail the job**
> - [ ] A hardcoded value, such as `arn:aws:`, an environment literal, or a dependency on a resource in another partition.
> - [ ] A resource that the AWS European Sovereign Cloud does not offer.
> - [ ] A value or property that the Region does not offer.
> - [ ] A feature that the AWS European Sovereign Cloud User Guide documents as unavailable.
> - [ ] In live mode, a failed account check.

Disputed findings, findings the scan cannot assess, and guide conflicts do not fail the job. `--fail-on disputed` makes them fail too. The JSON report stays with the build as evidence of what the scan checked and which data versions it used.

## Principle 4: Promote images by digest, in one direction
ECR replication and pull-through cache work only within a partition. An image built and pushed in a commercial Region does not reach the AWS European Sovereign Cloud unless the pipeline copies it. The article copies by digest, not by tag. A digest identifies exactly the bytes that were tested, and copying the manifest list by digest preserves every architecture of a multi-architecture image. Tools such as crane and regctl copy manifests and layers between registries without a local Docker daemon.

### Digests and content addressing
> 🔎 Added context: A digest is a hash of an image's bytes, so the same digest always means the same content. Content addressing names data by that hash rather than by a mutable label.

A tag such as a Git SHA can be moved to point to different bytes, so copying by tag can silently change what is deployed. The article's check makes this explicit: after copying, the digest of the destination must equal the source digest.

> ❌ **Anti-pattern — Copying by tag:** promoting an image by its tag name. **Why people do it:** the article does not say; tags are what people read. **Consequence:** the copied bytes need not be the bytes that were tested. **Fix:** copy by digest and verify the destination digest matches.

### Least-privilege pull role
The promotion job runs on the self-hosted runner in the AWS European Sovereign Cloud and needs read access to Amazon ECR in the commercial partition. It uses outbound federation instead of stored access keys. The job calls `sts:GetWebIdentityToken` in the AWS European Sovereign Cloud and exchanges the JWT for temporary credentials of a pull-only role in the commercial partition. The request starts in the more restrictive partition and reads from the less restrictive one, which is the recommended direction.

The setup has two parts. In the AWS European Sovereign Cloud account, run `aws iam enable-outbound-web-identity-federation` once and note the issuer URL from the output. Allow the promotion role to call `sts:GetWebIdentityToken` only for your audience and for at most 300 seconds. In the commercial account, register that issuer URL as an IAM OIDC identity provider with the same audience. Create a pull role whose trust policy checks four claims from the token: `sub` (the promotion role ARN), `aud`, `source_region` (`eusc-de-east-1`) and `org_id`. The condition keys use the issuer host as a prefix, such as `<issuer-host>:sub`. Grant the pull role `ecr:GetAuthorizationToken`, and grant `ecr:BatchGetImage` and `ecr:GetDownloadUrlForLayer` on the source repository only. AWS CloudTrail records both sides of the exchange with the same `webIdentityTokenId`, so each pull can be traced back to the promotion job that requested it.

```bash
# Runs on the self-hosted runner in the AWS European Sovereign Cloud as the
# promotion role. That role also holds the push permissions for the target repository.

# 1. Get a short-lived JWT from AWS STS in the AWS European Sovereign Cloud
TOKEN=$(aws sts get-web-identity-token \
  --audience ecr-promotion --signing-algorithm ES384 --duration-seconds 300 \
  --region eusc-de-east-1 --query WebIdentityToken --output text)

# 2. Exchange it for pull-only credentials in the commercial partition
SRC=$(aws sts assume-role-with-web-identity \
  --role-arn "${SRC_PULL_ROLE_ARN}" --role-session-name "promote-${GIT_SHA}" \
  --web-identity-token "${TOKEN}" --region eu-central-1 \
  --query Credentials --output json)

# 3. Log in to both registries
AWS_ACCESS_KEY_ID=$(jq -r .AccessKeyId <<<"${SRC}") \
AWS_SECRET_ACCESS_KEY=$(jq -r .SecretAccessKey <<<"${SRC}") \
AWS_SESSION_TOKEN=$(jq -r .SessionToken <<<"${SRC}") \
aws ecr get-login-password --region eu-central-1 \
  | crane auth login "${SRC_REPO%%/*}" -u AWS --password-stdin
aws ecr get-login-password --region eusc-de-east-1 \
  | crane auth login "${DST_REPO%%/*}" -u AWS --password-stdin

# 4. Copy by digest and check that the digest is unchanged
DIGEST=$(crane digest "${SRC_REPO}:${GIT_SHA}")
crane copy "${SRC_REPO}@${DIGEST}" "${DST_REPO}:${GIT_SHA}"
test "$(crane digest "${DST_REPO}:${GIT_SHA}")" = "${DIGEST}"
```

**What this does:**
- Step 1 gets a JWT from the partition's own STS, limited to 300 seconds and to the `ecr-promotion` audience.
- Step 2 trades that JWT for pull-only credentials in the commercial partition, so no long-lived key is stored.
- Step 3 logs in to both registries, each with credentials valid for that registry's partition.
- Step 4 copies by digest and fails the job if the destination digest differs from the source digest, which proves the bytes are unchanged.

### Re-signing in the target partition
Signatures and encryption do not carry over, because keys and trust stores are partition resources. During promotion, verify the source signature, then sign the image again in the AWS European Sovereign Cloud. The article offers two ways: AWS Signer and Notation, or cosign with an AWS Key Management Service (AWS KMS) key in that partition.
> 🔎 Added context: An SBOM (software bill of materials) lists the components inside an image, and provenance records how it was built.

AWS Signer uses a root certificate that is specific to the partition. Verifiers therefore need that root certificate and a Notation trust policy that sets `signingAuthority` to `aws-eusc-signer-ts`. The target repository should be encrypted with a KMS key in the same partition, and the SBOM and provenance attestations should be copied with the image. Admission control then verifies against local keys only, so at runtime nothing in the AWS European Sovereign Cloud depends on keys, registries or identities in the commercial partition.

> ❌ **Anti-pattern — Assuming signatures carry over:** copying an image and trusting its original signature in the new partition. **Why people do it:** the article does not say; the image bytes are identical after a digest copy. **Consequence:** verifiers in the target partition do not hold the key or root certificate they need. **Fix:** verify at the source, then re-sign with a key and root certificate in the target partition.

### One-way promotion
Promote in one direction only, from the commercial partition into the AWS European Sovereign Cloud, as an explicit pipeline gate, and let nothing flow back. Three controls enforce that direction.

> 📋 **Checklist — One-way promotion controls**
> - [ ] The pull role reads one repository.
> - [ ] No role in the target partition trusts a commercial identity.
> - [ ] A resource control policy in the commercial organization uses the `aws:FederatedProvider` condition key to deny `sts:AssumeRoleWithWebIdentity` for every outbound federation issuer except your own account in the AWS European Sovereign Cloud.

One-way promotion covers normal operation. If the AWS European Sovereign Cloud has to operate on its own, for example when the commercial partition is unreachable, build and deploy there directly with the Principle 3 pipeline. When the connection returns, merge those changes back into the source repository, not as images. The next promotion from the commercial partition then includes them, and the two partitions do not drift apart.

> ❌ **Anti-pattern — Partition drift:** running the target partition separately and sending its changes back as images. **Why people do it:** the article does not say; images are the unit being promoted. **Consequence:** the two partitions drift apart, because the next promotion does not include the changes. **Fix:** merge the changes into the source repository so the next promotion includes them.

### CDK image assets
When `cdk deploy` runs with credentials for the target account, `cdk-assets` publishes Docker image assets, including those for container-image Lambda functions, to that account's bootstrap repository. Each deployment job therefore publishes its own assets, following the same rule as the promoted images.

## Retrofitting an existing codebase
Most teams start from code that already runs in a commercial Region, so the article begins with an esc-preflight scan. Its output comes from esc-preflight 0.3.1 in public mode, run against a CloudFormation template for the sample workload as a team might write it for `eu-central-1`. The template has hardcoded ARNs, an ECR image URI, a Lambda function URL, active AWS X-Ray tracing and an AWS AppSync GraphQL API.

[Figure 1: esc-preflight 0.3.1 scan of the sample template for eusc-de-east-1](https://d2908q01vomqb2.cloudfront.net/fc074d501302eb2b93e2554793fcaf50b3bf7291/2026/12/21/ARCHBLOG-1777-1.png) reports findings for 9 of 11 resources before deployment.

### Three tiers of required changes
Every entry in the report's `required_changes` list has one of three tiers, and each tier shows who decides.

- **fix:** apply the change as stated. The value stays the same in the Region you deploy to today. In the example, three `arn:aws:` literals become the partition, and the `amazonaws.com` in the image URI becomes the URL suffix.
- **propose:** one documented change with a stated precondition and consequence, which you accept or decline. In the example, the scanner proposes the deployment Region instead of `eu-central-1` in a Lambda environment variable, and the deployment Region and account instead of the literal values in the ECR image URI.
- **flag:** a decision the code cannot make for you. In the example, the AWS AppSync API, the Lambda function URL, X-Ray tracing and the key policy principal are flagged as of the day of the scan. The principal is an account in the commercial partition, so you must choose which identity in the AWS European Sovereign Cloud replaces it. These flags become entries in the configuration object from Principle 2.

For services the scanner marks as "not expanding", plan a lasting replacement instead of waiting. Where one is documented, the report names a known mitigation, such as another AWS service.

Apply the fixes, decide the proposals, synthesize or plan again, and re-scan until only flags remain. A fixed image URI still points to the commercial registry, so Principle 4 applies: the target needs its own copy of the container image. The scanner repository includes an [AI agent](/concepts/ai-ml/ai-agent.md) skill in the Agent Skills format that runs this loop with a coding agent. The skill edits the source, not the synthesized output, asks before each proposal, writes the flags to a `PREFLIGHT-GAPS.md` register for the owner, and never deploys or commits.

## Conclusion
Partition-aware infrastructure code costs little when adopted early and more when retrofitted. Most of the effort comes down to four principles: resolve the partition instead of writing it, decide service availability before deployment, give the pipeline an independent identity in each partition, and promote artifacts by digest in one direction only. A scan with esc-preflight in every pipeline run checks the first two principles on every change. With these in place, adding the AWS European Sovereign Cloud as a target becomes a configuration change instead of a fork of the codebase.

## 🧠 Mental models
### Resolve, do not write
**The model:** values that differ by partition should be resolved by the tooling at deploy time, so the code states intent rather than a partition.
**How to apply it:** use pseudo parameters, `Aws.PARTITION`, `formatArn()` and the `aws_partition` data source, then scan the output for literals that remain.

### Decide at synth or plan time
**The model:** availability differences should be settled before the pipeline touches the target, so a mismatch fails while the pipeline is still cheap to stop.
**How to apply it:** keep one configuration object per target, derive its flags from a scan of the output, and plan for `eusc-de-east-1` when scanning Terraform.

### One identity per partition, one direction of promotion
**The model:** trust does not cross the partition boundary, and cross-partition access starts from the more restrictive partition toward the less restrictive one.
**How to apply it:** give each partition its own OIDC identity and deployment role, promote images with a pull-only role, and deny reverse federation with a resource control policy.

## 🔑 Key takeaways
- The AWS European Sovereign Cloud is a separate partition (`aws-eusc`, `eusc-de-east-1`, `amazonaws.eu`) with its own accounts, Organizations, IAM and billing, so commercial-only IaC fails there.
- Literal partition strings are defects that surface only in a second partition; the article resolves them with pseudo parameters and the CDK and Terraform helpers, and checks the synthesized or planned output rather than the source alone.
- Service availability is decided at synth or plan time by scanning the output with esc-preflight, and each difference becomes a flag in a per-target configuration object.
- Deploying from the commercial partition into the AWS European Sovereign Cloud uses a separate OIDC identity and deployment role per partition, not cross-partition federation, which the article reserves for the opposite direction.
- Images are promoted by digest with a pull-only role, re-signed in the target partition and encrypted with a partition-local KMS key, because signatures and encryption do not carry over.
- Promotion runs in one direction, enforced by a single-repository pull role, no commercial trust in the target partition and a resource control policy on `aws:FederatedProvider`.
- Retrofitting starts with a scan: fixes are applied, proposals are decided, and what remains becomes flags that someone must own.

## 🏛️ For Kenji
**Interpretation, not the author's:** the same pattern applies to any architecture where a sovereign or isolated environment must receive artifacts from a commercial one, such as where AI governance tooling and model artifacts can be promoted. The useful questions are the boundary's identity model and its one-way rule. A question it raises for your own estate: which of your current architectures assume one identity and one artifact registry span every environment, and what breaks first if a second partition becomes a requirement?

## 📚 Reading plan
### From the article
- [Simplify cross-partition access with AWS IAM outbound identity federation](https://aws.amazon.com/blogs/security/simplify-cross-partition-access-with-aws-iam-outbound-identity-federation/) — the federation mechanism that the promotion job relies on.
- [esc-preflight](https://github.com/aws-samples/sample-esc-preflight) — the open source scanner to run in your own pipeline.
- [IAM Roles Anywhere](https://aws.amazon.com/iam/roles-anywhere/) — temporary credentials for build agents outside AWS that cannot use OIDC.
- [AWS Signer and Notation](https://docs.aws.eu/esc/latest/userguide/signer.html) — how to re-sign images in the target partition.
- [crane](https://github.com/google/go-containerregistry/tree/main/cmd/crane) — copies manifests and layers between registries without a Docker daemon.
- [landing zone](https://docs.aws.amazon.com/solutions/landing-zone-accelerator-on-aws/) — the baseline the article assumes is already live.
- [Architecting a secure landing zone in the AWS European Sovereign Cloud](https://aws.amazon.com/blogs/security/architecting-a-secure-landing-zone-in-the-aws-european-sovereign-cloud/) — the security design of the landing zone the article starts from.
- [connectivity patterns between AWS European Sovereign Cloud and AWS commercial partition](https://builder.aws.com/content/39IQ7P5k9lFISRIcglYzdSbSHJU/connectivity-patterns-between-aws-european-sovereign-cloud-and-aws-commercial-partition) — how workloads reach across the partition boundary.

### To go further
- Cross-partition connectivity — how network paths between partitions are designed and secured.
- Supply-chain attestations — signing, SBOMs and provenance for images that move between registries.
- Policy as code for cloud guardrails — using resource control policies and pipeline gates to enforce boundaries.

## 🔗 Concepts
- [Infrastructure as code](/concepts/cloud-infra/infrastructure-as-code.md)
- [Continuous integration and continuous delivery (CI/CD)](/concepts/software-engineering/ci-cd.md)
- [Identity and access management (IAM)](/concepts/security/identity-access-management.md)
- [OpenID Connect](/concepts/security/oidc.md)
- [Least privilege and defense in depth](/concepts/security/least-privilege.md)
- [Policy as code](/concepts/cloud-infra/policy-as-code.md)
- [Content-addressed storage](/concepts/data/content-addressed-storage.md)
- [Correlated failure](/concepts/backend-systems/correlated-failure.md)
- [Encryption](/concepts/security/encryption.md)
- [AI agent](/concepts/ai-ml/ai-agent.md)
- [OAuth 2.0](/concepts/security/oauth2.md)
