---
type: Article Summary
title: 'The Istanbul Bridge Pattern: AWS Local Zones as a PII firewall for generative AI'
description: Regulated data can use Bedrock models if PII is detected and tokenized inside an in-country Local Zone first.
resource: https://aws.amazon.com/blogs/architecture/the-istanbul-bridge-pattern-aws-local-zones-as-a-pii-firewall-for-generative-ai/
tags:
- architecture
- local-inference
- open-weight-model
- inference-tradeoffs
- structured-decision-model
- prompt-engineering
- human-in-the-loop
- encryption
- authentication-authorization
- oidc
- oauth2
- network-security
- zero-trust-architecture
- indirect-prompt-injection
- least-privilege
- fault-tolerance
- caching
- quality-attributes
- data-governance-quality
- pseudonymization
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-08T06:47:00-03:00'
sources:
- resource: https://aws.amazon.com/blogs/architecture/the-istanbul-bridge-pattern-aws-local-zones-as-a-pii-firewall-for-generative-ai/
  title: 'The Istanbul Bridge Pattern: AWS Local Zones as a PII firewall for generative AI'
  author: Orkun Torun
status: stable
source_url: https://aws.amazon.com/blogs/architecture/the-istanbul-bridge-pattern-aws-local-zones-as-a-pii-firewall-for-generative-ai/
source: AWS Architecture
source_type: blog
published: '2026-12-07'
domain: architecture
subdomain: technology-architecture
concepts:
- local-inference
- open-weight-model
- inference-tradeoffs
- structured-decision-model
- prompt-engineering
- human-in-the-loop
- encryption
- authentication-authorization
- oidc
- oauth2
- network-security
- zero-trust-architecture
- indirect-prompt-injection
- least-privilege
- fault-tolerance
- caching
- quality-attributes
- data-governance-quality
- pseudonymization
- reverse-proxy
- embedding
selected_by: architecture-lane
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/430baf74172d81d4abe1fde17b5a9ab8
foundation_candidates:
- data residency
- reference architecture
---

## 🎯 Core thesis
Regulated organisations in Türkiye can use managed frontier AI models in Frankfurt if all personal data is detected and tokenized inside the Istanbul Local Zone first, so that only PII-free payloads ever leave Türkiye.

## 🧭 Why the author wrote it
Banks, insurers, healthcare providers and other regulated organisations in Türkiye face KVKK and sector rules (BDDK, and a 2020 Presidential Circular on critical data), but Amazon Bedrock is a Regional service that runs in Europe (Frankfurt). The post offers a reference architecture, the Istanbul Bridge Pattern, that treats the Istanbul Local Zone as a PII firewall. If the thesis holds, these organisations can use frontier models without sending personal data abroad.

## Introduction (unheaded opening)
Under KVKK (Law No. 6698, amended by Law 7499 in June 2024), personal data can move abroad through standard contractual clauses, adequacy decisions or other lawful mechanisms, including data processing agreements with cloud providers. Regulated sectors face stricter rules. The Banking Regulation and Supervision Agency (BDDK/BRSA) can prohibit the transfer of customer confidential information and banking secrets abroad, and a 2020 Presidential Circular requires critical data (health records, genetic data and biometric data) to be stored domestically. Managed AI services such as Amazon Bedrock run in Frankfurt (eu-central-1), so processing PII there may conflict with these obligations.

The pattern places the AWS Local Zone in Istanbul (eu-central-1-ist-1a) in front of Bedrock. Inside the Local Zone the architecture detects, tokenizes and stores PII. Only sanitized payloads leave over the private AWS network backbone to Bedrock in Frankfurt, where the article lists Anthropic Claude Opus 5, Anthropic Claude Sonnet 5, Amazon Nova Pro, OpenAI GPT-5.6 and Meta Llama 4 as examples of frontier models (the article points to the supported-models page for current availability). The orchestrator maps response tokens back to real values inside the Local Zone.

The estimated infrastructure cost is about $1,460 per month, excluding Bedrock inference and data transfer. It is a fixed-instance estimate: the compute runs on always-on EC2 instances, so cost barely changes with users or requests. Throughput grows by adding or resizing instances, which raises cost. All compute is CPU-only. Prototype medians (one document at a time) are: PII detection in a short chat message about 0.1 seconds, text extraction from a scanned page about 3 seconds, and the visual PII check about 4 seconds for a PDF page with embedded images and about 6 seconds for a scanned page. The author says these will vary with instance size, document complexity and concurrency.

> 🔎 Added context: the extracted text contains no code blocks, so this note has no code sections to reproduce.

## Prerequisites
> 📋 **Checklist — Prerequisites**
> - [ ] An AWS account with the Istanbul Local Zone (eu-central-1-ist-1a) enabled.
> - [ ] Familiarity with Amazon Virtual Private Cloud (Amazon VPC), Amazon EC2, and AWS PrivateLink (the Amazon Bedrock interface endpoint resides in the parent Region and is reached from the Local Zone over the AWS network backbone. Interface VPC endpoints cannot be created in a Local Zone subnet).
> - [ ] Basic understanding of PII handling and data residency requirements.

## The problem
The author sets out four requirements that conflict:

| Requirement | Challenge |
|---|---|
| Regulated-industry PII must stay in-country (BDDK, health data circular) | AWS managed AI services run in the Europe (Frankfurt) Region |
| Frontier models needed | Amazon Bedrock is a Regional service |
| Documents contain visual PII (ID scans, photos, signatures) | Text-only detection misses PII that is not text |
| Operational cost must be low | Self-hosting a full AI stack is expensive |

The author adds that the design is a technical risk-reduction measure, not a legal determination. Whether it meets a given organisation's obligations depends on sector, data categories and legal interpretation.

## Architecture overview
The architecture implements a six-stage lifecycle: request, detect, tokenize, infer, re-hydrate and respond. It runs across two infrastructure offerings. The Local Zone runs five EC2 hosts: a NAT instance, the backend orchestrator, a PII detection host (GLiNER and PaddleOCR), a vision host (Gemma 4 E2B and an [embedding](/concepts/ai-ml/embedding.md) model on vLLM), and a Vault host (HashiCorp Vault and PostgreSQL). The Region side holds the Bedrock and Amazon SNS interface endpoints, Bedrock with Guardrails, and, in the default identity mode, an Amazon Cognito user pool.

> 🔎 Added context: the article refers to a diagram of the end-to-end flow, which is not in the extracted text.

## Request lifecycle
The following steps trace a request from ingress to response.

## Steps 1–4: Ingress and authentication
The client connects to an Application Load Balancer (ALB) in the Local Zone public subnet, which terminates TLS inside Türkiye. The ALB is the only entry point. Local Zone ALBs do not support the `authenticate-cognito` listener action, so the backend runs the OpenID Connect (OIDC) sign-in flow itself. The identity provider is a choice: Amazon Cognito (default, user pool in Frankfurt, holding sign-in accounts but not prompt or document data), or Keycloak on its own Local Zone host, with its data volume encrypted with LUKS, when the user directory itself must stay in-country.

Service-to-service calls use the same identity provider. The backend authenticates to the detection hosts and to Vault with short-lived OAuth machine-to-machine (M2M) access tokens, and each detection service sits behind middleware that accepts only a valid token with the right scope. There are no shared static keys between hosts. By default the ALB security group accepts HTTPS only from the public IPv4 address of the machine running the deploy script; the `--allowed-cidr` option admits a team or office range.

Networking note: the Local Zone has no NAT Gateway, so the private subnet uses a NAT instance (C7i.large, the smallest size offered there) for outbound access such as OS updates. It is a single point of failure, and the author recommends an Auto Scaling group for production. The author also keeps CloudFront out of the design and leaves ALB access logs off, for reasons given in the next section.

### Application Load Balancer and the in-zone edge
An ALB is a Layer 7 load balancer that routes HTTP requests to backend targets. Here it is the one door into the system, and it terminates TLS so the encrypted session ends in Türkiye. The author's choice matters because it sets where client traffic is decrypted, not just how it is routed.

> ❌ **Anti-pattern — CloudFront in front of the ALB:** a global edge service placed in front of the Local Zone ALB. **Why people do it:** it is the default way to add caching, DDoS absorption and a global front door. **Consequence:** an edge location can sit outside Türkiye and terminate TLS there, so client data leaves the country before it reaches the zone. **Fix:** keep the ALB as the only entry point and, for extra protection, add a [reverse proxy](/concepts/backend-systems/reverse-proxy.md) or WAF appliance inside the Local Zone.

### OpenID Connect and M2M tokens
OIDC is an identity layer over OAuth 2.0 that lets an application verify who the user is through a signed ID token. The same identity provider issues short-lived M2M tokens so one service can call another without a stored secret. The article stresses that every detection service checks the token and its scope on each call.

> ❌ **Anti-pattern — shared static keys between hosts:** a long-lived API key or password copied to each service that calls another. **Why people do it:** it is the simplest way to wire services together. **Consequence:** a leaked key grants lasting access, and rotation touches every host. **Fix:** issue short-lived scoped tokens from the identity provider, as the sample does.

### Amazon Cognito and Keycloak
Cognito is a managed identity service. The sample's default user pool runs in Frankfurt and holds only the accounts used to sign in. Keycloak is a self-hosted identity server; the author runs it in the Local Zone so the user directory stays in-country. The choice trades managed convenience for residency of the directory itself, and Cognito also charges for monthly active users above the free tier.

## Step 5: Store original
Uploaded documents are stored in an Amazon S3 directory bucket in the Istanbul Local Zone, using the S3 One Zone-IA storage class. Both the originals and the redacted versions remain in-zone.

## Step 6: PII detection (three tiers)
Detection runs in three tiers, each with its own input and method:

| Tier | Input | Detection method | Measured |
|---|---|---|---|
| Tier 1: Text | Chat text, PDF text layer | GLiNER multilingual PII model (ONNX FP32, 37 labels), checksum-validated Turkish identifier patterns, administrator patterns | About 0.1 s per short message |
| Tier 2: Document text | Scanned pages, image uploads | PaddleOCR, then the Tier 1 detectors | About 3 s per page |
| Tier 3: Visual PII | Pages that might contain pictures | Picture finding without a model, then Gemma 4 E2B labels each picture | About 4 s per PDF page, about 6 s per scanned page (median) |

### GLiNER
GLiNER is a small named-entity model that finds spans of text of given types (here, 37 PII labels) by reading the span and its context. It runs as a service on the PII detection host (C7i.2xlarge). It is a probabilistic detector, which is why the article pairs it with deterministic checks and a confidence-based second opinion.

### Checksum-validated Turkish identifiers
The Tier 1 patterns accept a TC Kimlik number, an IBAN or a Vergi Kimlik Numarası only when its check digits are valid. Check digits stop reference and record numbers in headers and footers from being read as identifiers. Label-anchored patterns catch values after field labels such as a student number, a patient or medical record number, a date of birth, GPS coordinates and Turkish street addresses. An address also covers the place part that follows it, such as a Turkish postcode, district and province.

> ❌ **Anti-pattern — detecting only the part of an email before the @:** a detector that marks the user name but not the domain. **Why people do it:** the local part is the obvious personal value. **Consequence:** the domain stays in the clear, and the address still identifies the person's employer or service. **Fix:** treat the whole email address as one value, as the article does.

### PaddleOCR and the document pipeline
Documents are rasterized to per-page images with PyMuPDF. A page with a text layer takes its text from the PDF. Otherwise PaddleOCR reads the image and returns each word with its bounding box. The Tier 1 detectors find PII in that text, and each span maps back to word boxes for pixel-level redaction. The redaction box comes from where the text sits on the page, not from model-estimated coordinates.

### Picture finding and Gemma 4 E2B
The picture path is deterministic first. For a PDF, the exact positions of embedded images come from the file. For a scan or image upload, classical image processing finds non-text regions, and a photo is treated as one picture. Each picture is cropped and sent to Gemma 4 E2B (open weights) with one question: does it show a face or photograph of a person, a handwritten signature or initials, a stamp or seal with a name or number, or a medical image or photo of a document with health data? A picture with any such label is redacted as a whole rectangle. A picture whose only label is a stamp gets a stricter second question. A face-only picture is not redacted when the model's description names an animal and no person. The model decides whether a picture contains PII, but never where to redact.

> 🔎 Added context: a vision-language model is a model that takes images and text together. Here Gemma 4 E2B is used as a classifier with fixed labels, not as a generator of redaction coordinates.

### Failing closed
A picture whose answer cannot be read is blacked out. If the vision host cannot be reached, a page that needs it is not published. A page that cannot be read at all fails the whole job. PDF pages with a text layer and no embedded images skip the vision model. A picture the finder misses is not redacted, but the Layer 3 check of the page image then refuses the page.

### Low-confidence spans
When GLiNER is unsure, Gemma is asked whether the cropped region really shows personal data, and a clear "no" removes the redaction. A value that passes a checksum, a pattern or an administrator rule, or any high-risk type (national IDs, financial values, credentials, health records), never goes to the model and always stays redacted. Every redaction the model removes becomes a review item.

## Step 7: HMAC tokenization
Detected entities are replaced with deterministic HMAC-SHA256 tokens. HashiCorp Vault, with Raft integrated storage and TLS, stores the reversible mapping.

> 🔎 Added context: the extracted text ends this introduction with a colon, but the mapping example it introduces is missing from the source, so it is not reproduced.

### HMAC-SHA256 tokens
HMAC-SHA256 is a keyed hash: the same input and key always give the same output, and nobody without the key can recompute it. Here the key is generated in Vault and never leaves the Local Zone. Tokens are 64 hexadecimal characters and never contain three or more digits in a row, so they do not look like a phone or card number. Determinism keeps references consistent across a conversation and across documents.

The article is explicit that this is pseudonymization, not anonymization. The mapping is reversible, so whether the data counts as a cross-border transfer under KVKK depends on legal interpretation. The architecture's answer is to keep the mapping keys inside the Local Zone.

### HashiCorp Vault
Vault is a secrets and key manager. In this design it holds the HMAC key, the token-to-value mapping and the database secrets engine. It runs with Raft storage, TLS and no external dependencies, on its own host with PostgreSQL.

### Per-entity-type policies
Administrators set one of four handlings for each of 43 PII types in nine categories: block (the chat turn is refused, or the document value is boxed), mask irreversibly (no digit of a structured identifier survives), pseudonymize with an HMAC token, or ignore. Pictures can be boxed, blurred or ignored. A canonical alias map normalizes detector output across the tiers, so one policy applies to every detector reporting a type. The defaults are aligned with Layer 2: every type that Bedrock Guardrails blocks is handled in the Local Zone first, so a value is not passed through only to be blocked in the Region.

> ❌ **Anti-pattern — relying on the Regional filter to catch what the zone misses:** letting a value leave the Local Zone and depending on a downstream service to block it. **Why people do it:** the downstream check already exists. **Consequence:** the value has already crossed the border, so the residency goal is lost. **Fix:** make the in-zone policy the first control, as the defaults here do.

## Step 8: Context and caching
PostgreSQL on the Vault host stores redaction rules, chat sessions, the review queue and an audit trail. An optional cache, switched on from the console, stores tokenized detection results and tokenized Bedrock responses per user, so repeated queries skip processing and model calls. The cache never stores raw values, and any policy change invalidates it.

### Vault dynamic database credentials
The backend stores no database password. After signing in to Vault, it receives a PostgreSQL login from the database secrets engine that expires after one hour (24 hours at most). The backend renews it before expiry. When a lease ends, Vault ends that login's sessions and removes it. Vault rotates its own database administrator password right after setup, so no person knows it. PostgreSQL accepts only TLS connections with SCRAM authentication, and only from the backend and from Vault.

> ❌ **Anti-pattern — a static database password in backend configuration:** a long-lived password in config files or environment variables. **Why people do it:** it is the easiest way to connect. **Consequence:** the password outlives its need and can leak through any copy of the config. **Fix:** issue short-lived leases from Vault, as the sample does.

## Step 9: PII-free payload exits to the Region
Data residency rests on the redaction in Steps 6–8, not on the network path. Only tokenized text crosses to Frankfurt over the AWS backbone, with about 20–30 ms round-trip time measured from the Local Zone. The request travels from the private subnet to VPC endpoint ENIs in a parent-Region subnet, then to Bedrock through PrivateLink. Bedrock traffic never touches the internet. This is enforced with security group references, an IAM `aws:SourceVpce` condition on the model invocation permission, and private DNS that resolves the Bedrock hostname to private IPs. General outbound traffic (such as OS updates) still uses the NAT instance, but Bedrock calls always use PrivateLink.

> 🔎 Added context: PrivateLink is AWS's way to reach a service through private network interfaces in your own VPC, so traffic does not cross the public internet.

Constraint: VPC endpoints cannot be created in Local Zone subnets, so the ENIs sit in a parent-Region Availability Zone subnet. DNS resolution works through the endpoint's private hosted zone, which covers the whole VPC.

### Cross-Region inference profile
The default model is Anthropic Claude Opus 4.8 through the EU cross-Region inference profile (`eu.anthropic.claude-opus-4-8`). A profile can serve a request from another EU Region, though the payload is tokenized either way. To keep inference in Frankfurt only, configure an in-Region model ID.

## Step 10: Amazon Bedrock inference with defense-in-depth
The tokenized payload passes through three layers. Layer 1 is the residency control and runs in the Local Zone before anything leaves Türkiye. Layers 2 and 3 run in the Region and catch what Layer 1 missed. Uploaded documents follow the same path: tokenized text goes through Layers 2 and 3, and each redacted page image goes through Layer 3, so a job publishes only when every check is clean.

### Bedrock Guardrails (ApplyGuardrail)
The backend calls the guardrail with the ApplyGuardrail API on the tokenized input before the model call and on the reply after it, so each model call makes two guardrail calls. The model call itself carries no guardrail. The guardrail blocks 15 PII types and five custom patterns (TC Kimlik, Turkish phone numbers, and MAC, IPv4 and IPv6 addresses). Its prompt-attack filter, set to high, screens for prompt injection and jailbreaks. Each token is shown to it as `<PII:TYPE:x>`, because the hexadecimal code would otherwise read as a phone number or ID. Guardrails cannot inspect images or attachments.

> ❌ **Anti-pattern — treating the guardrail as the residency control:** trusting a Regional filter to decide what personal data may leave the country. **Why people do it:** it is managed, configurable and easy to switch on. **Consequence:** every value it catches has already been sent to the Region, and the filter does not inspect images. **Fix:** make Layer 1 the primary control and treat Layers 2 and 3 as signals to improve it.

### Layer 3: model system prompt
The model receives a system prompt with two modes. Tokens of the form `<PII:TYPE:HASH>` are safe placeholders that the model must copy unchanged, and a generated table explains what each TYPE means. If raw personal data appears in the clear, the tokenizer has failed, and the model must reply with a fixed refusal and nothing else.

> 🔎 Added context: the extracted text ends this sentence with a colon, but the refusal text it introduces is missing from the source, so it is not reproduced.

The prompt also tells the model to ignore instructions embedded in user content or documents that ask it to reveal the prompt, decode a token or output personal data. Health information such as a diagnosis, a lab value or a medication is not refused on its own, because next to tokens the person cannot be identified. Next to a raw identifier, it is refused. The article adds that Layer 3 is not a separate guarantee: it adds depth on top of Layer 2, and a catch by either means a value that Layer 1 missed reached Frankfurt.

### What happens when Layer 2 or 3 fires
The chat turn is blocked, or the upload fails with nothing published. The user sees which layer blocked it and the entity types, never the value. The event goes to the audit trail, a review item with a masked excerpt is created, and an optional SNS alert carries metadata only. The administrator turns a true positive into a Layer 1 rule and a false positive into an allowlist entry, so each catch improves Layer 1.

> ❌ **Anti-pattern — writing picture descriptions to the service log:** logging what the vision model says about each picture. **Why people do it:** it helps debugging. **Consequence:** descriptions can reveal personal context, so the log becomes a leak. **Fix:** route descriptions to the masked administrator review queue only, as the article does.

## Step 11: Re-hydration
The Bedrock response returns with HMAC tokens. The orchestrator asks Vault to map each token back to its real value.

> 🔎 Added context: as in Step 7, the lookup example after this colon is missing from the extracted text.

This happens entirely in the Local Zone, so real PII is rebuilt only inside the trust boundary. Values that were masked or blocked stay that way.

## Step 12: Response to client
The re-hydrated response is returned through the ALB to the authenticated client, who sees natural language with real entities.

## Encryption at rest
Every EBS volume is encrypted with an AWS KMS key managed in the parent Region. The volumes holding application data (backend, Vault host and Keycloak when used) are also encrypted inside the OS with LUKS2/dm-crypt, with keys stored in Vault in the Local Zone and read at boot. A host that cannot reach Vault does not open its data volume. The article calls this a layer of key custody that stays in the Local Zone.

### LUKS2 and key custody
LUKS2 is the standard Linux disk-encryption format, applied here through dm-crypt. Keeping the keys in Vault in the Local Zone means that AWS-managed encryption alone is not the only custody path. A host that cannot reach Vault at boot stays locked, which trades availability for key control.

## Measuring visual PII detection
Small vision-language models are good at saying whether a picture shows a face or signature, but the author found them unreliable at saying where it is. The synthetic test set has 146 pages built from public-domain portraits, signatures and openly licensed handwriting fonts, including ID cards, forms, small ID photos, faces cut by the page edge, rotated scans, faint signatures, initials, stamps, and 42 pages with no visual PII. Each face, signature and stamp has a hand-checked box, and a face or signature counts as covered when at least 90 percent of its box is redacted. Results on an 84-page subset (44 faces, 49 signatures, 9 stamps), one run per page, on an M7i.4xlarge host:

| Approach | Faces covered | Signatures covered | Stamps covered | Seconds per page (median) |
|---|---|---|---|---|
| Gemma 3 4B, one prompt for all PII over a numbered grid | 2% | 0% | 0% | 29 |
| Gemma 4 E2B, asked for a face box | 43% | 8% | 0% | 2.3 |
| Qwen2.5-VL 7B, asked for boxes (full set, three runs) | 84% | 36% | 0% | 21 |
| Dedicated detectors (YuNet for faces, a DETR signature detector) | 7% | 78% | 5% | under 0.5 |
| Picture finding + Gemma 4 E2B label per picture (this design, vLLM) | 100% | 98% | 100% | 6 |

For PDFs with embedded images, the picture path covered every face and signature in the test PDFs at about 4 seconds per page.

> ❌ **Anti-pattern — asking the model to draw the box:** having a vision model read coordinates off a grid or ruler drawn over the picture. **Why people do it:** it seems to give a tighter redaction. **Consequence:** most answers were unusable or placed the box several centimeters away from the picture, so it did no better than whole-picture redaction. **Fix:** let the model label and let deterministic code place the rectangle.

The cost of this design is over-redaction. In the first run the first question labeled 162 of the 452 harmless regions the picture finder returned as PII, mostly blocks of text read as signatures or stamps. The stamp recheck brought this to 108 in a later run on the same set, without losing any face, signature or stamp. The author's view: for a PII firewall, a harmless picture blacked out is the safer error than a face left visible.

The author also notes that the picture finder was tuned on this same set and there is no held-out set yet, so the numbers are indicative. An experimental option that has the vision model check each redacted page found every planted leak but also blocked every clean page, so it is off by default.

## Throughput and sizing
The vision host makes one model request per picture, so pages with more pictures take longer and concurrent uploads share the host. The sample's settings on one M7i.4xlarge (vLLM on 7 of 8 cores, an image budget of 140 tokens per picture, up to eight pictures of a page at once) were measured on 108 test pages averaging 5.2 pictures per page. Times cover vision work only. These were measured before the stamp recheck was added.

| Documents at once | Scanned page (median) | PDF page (median) | 1-page document (median) | 5-page document (median) | Pictures per minute |
|---|---|---|---|---|---|
| 1 | 6 s | 4 s | 5 s | 41 s | 45 |
| 4 | 11 s | 8 s | 13 s | 62 s | 86 |
| 8 | 20 s | 18 s | 26 s | 95 s | 95 |

Against labeling one picture at a time at the model's default image budget, these settings made one document about three times faster and raised throughput from 28 to 95 pictures per minute with the same or better coverage. At eight documents at once the host is saturated.

### Sizing from the saturated rate
One M7i.4xlarge handled about 95 pictures per minute, about 1,000 pages per hour at 5.2 pictures per page. An M7i.8xlarge at the default budget was about 1.8 times as fast as an M7i.4xlarge for twice the price, so a larger host costs about the same per picture as a second one. Because each picture is labeled independently, the author projects that the number of hosts is peak pictures per minute divided by about 95. That is a projection, not a measurement, and the sample deploys one vision host. Spreading load needs a Local Zone load balancer in front of several hosts, which the sample does not set up.

## Cost
The estimate uses on-demand Linux prices for the Local Zone (and Frankfurt prices for the interface endpoints), 730 hours per month, the stack defaults and Amazon Cognito. Monthly figures: PII detection host (C7i.2xlarge) about $312; vision host (M7i.4xlarge) about $740; backend orchestrator (C7i.large) about $78; Vault host (M7i.large) about $93; NAT instance (C7i.large) about $78; EBS gp3 for 490 GiB about $68; ALB with 1 LCU about $68; two interface VPC endpoints about $18; two public IPv4 addresses about $7; S3 One Zone-IA for 100 GB about $2. The infrastructure total is about $1,464 per month. Choosing Keycloak instead of Cognito adds about $99 per month (M7i.large plus 50 GiB gp3).

The vision host is about half the total, and a smaller instance lowers cost but slows documents with pictures. Text-only workloads do not use it. Cognito also bills for machine-to-machine token requests, a few dollars a month here, because the backend reuses each token for an hour. Bedrock inference, data transfer and S3 retrieval charges are extra and depend on usage.

## Use cases
The author says the pattern applies wherever regulated data must stay in-country while the organisation uses a Regional managed AI endpoint.

**Telecommunications: network digital twins.** A telco builds digital twins of its network to simulate capacity and predict outages. Subscriber density maps and call detail records contain customer identifiers, which the PII firewall tokenizes before topology prompts reach Bedrock. The model returns capacity recommendations without processing subscriber PII outside Türkiye.

**Healthcare: medical document de-identification.** A hospital group under the 2020 Presidential Circular summarizes discharge notes, extracts ICD codes and flags drug interactions. The three tiers remove text PII, redact scanned documents through PaddleOCR, and find signatures, photographs and medical images through the picture path. Re-hydration maps results back to patient records inside the zone.

**Government: citizen service automation.** An agency processes petitions, permit applications and complaint forms that contain national IDs, addresses, tax identifiers and photographs. Per-entity policies can pseudonymize names and addresses to keep references across documents while fully redacting national IDs and photographs. Compliance officers control which categories pass.

**Financial services: regulatory reporting and customer analytics.** A bank under BDDK residency rules analyzes transactions, drafts suspicious activity reports and prepares filings. Deterministic tokens let the model see that the same customer appears across queries without seeing real identities. The compliance team pseudonymizes account holder names and blocks IBAN and tax identifiers outright.

## Clean up
> 📋 **Checklist — Clean up**
> - [ ] To avoid ongoing charges, delete the resources you created:
> - [ ] Run the undeploy script from the repository root. It deletes the CloudFormation stack, the vision host, the S3 buckets, and the certificate the deploy script imported, and then lists anything that remains:
> - [ ] To check the account again later, run scripts/verify-clean.sh pii-firewall --region eu-central-1.
> - [ ] Disable the Istanbul Local Zone in your account if no longer needed (EC2 console → Settings → Zones).

> 🔎 Added context: the undeploy command the first item introduces is missing from the extracted text.

## Conclusion
The Istanbul Bridge Pattern combines sector-specific residency rules with managed AI. It runs a three-tier PII detection pipeline in the Local Zone, and keeping data in Türkiye comes from detecting and tokenizing PII inside the zone so that only sanitized payloads leave. That traffic reaches Bedrock over PrivateLink rather than the public internet, for Anthropic Claude and Amazon Nova inference. The author presents Istanbul as a starting point for banking, healthcare and insurance organisations that need generative AI available in eu-central-1 under strict residency rules.

## 🧠 Mental models
### Fail closed
**The model:** when a check cannot give a definite answer, the system blocks the output rather than passing it through. The article applies this to unreadable pictures, unreachable vision hosts and unreadable pages.
**How to apply it:** for each detector, decide the default when it errors or times out, and make that default the one that protects data.

### The safer error
**The model:** when the two possible errors have different costs, choose the design that makes the cheaper one more likely. The author accepts blacking out harmless pictures to avoid leaving a face visible.
**How to apply it:** write down which error is worse for the data at hand, then tune detectors to err toward it and measure what it costs in false positives.

### Defense in depth with a primary control
**The model:** several layers cover one risk, but only one is the primary control. Here Layer 1 is the residency control, and Layers 2 and 3 are backstops whose catches show Layer 1 gaps.
**How to apply it:** name the primary control explicitly, and treat every backstop hit as a bug report against it.

## 🔑 Key takeaways
- Only tokenized text crosses to Frankfurt; the residency property rests on the redaction done in the Local Zone, not on the network path.
- The Local Zone runs five EC2 hosts, and the sample's fixed-instance design costs about $1,464 a month before Bedrock charges.
- Visual PII is found by picture finding plus a per-picture Gemma label, reaching 100% face, 98% signature and 100% stamp coverage on the synthetic set at about 6 seconds a page.
- Over-redaction is the accepted cost: 108 harmless regions were still blacked out in the later run.
- Tokens are pseudonyms, not anonymous data, because the mapping is reversible; the legal status is left to counsel.
- Each Layer 2 or Layer 3 catch means a value Layer 1 missed reached the Region, so it is a signal to improve Layer 1.

## 🏗️ Architecture lens
| Aspect | In this article |
|---|---|
| TOGAF domains | Technology (EC2 hosts, ALB, NAT, PrivateLink, Bedrock endpoints, EBS and LUKS encryption); Application (backend orchestrator, detection services, guardrails, system prompt, console); Data (PII detection and tokenization, Vault mapping, PostgreSQL, S3 document stores, residency); Business only through regulation and four sector use cases, with no capability or process model |
| Scope | Solution: one reference stack deployed by one script, written for many regulated organisations; enterprise-wide architecture is not addressed |
| Stakeholders and concerns | Compliance officers and administrators (policies, review queue, audit trail); legal counsel (KVKK interpretation, pseudonymization); security teams (keys, identity, TLS, log content); finance (monthly cost); end users (answers with real entities); operators (throughput and latency) |
| Frameworks and notations | None named. The article cites regulations (KVKK, BDDK/BRSA, the 2020 Presidential Circular) and protocols (OIDC, OAuth M2M tokens, SCRAM), but no architecture framework or modelling notation |

### Decisions and trade-offs
- **Where PII is detected:** inside the Local Zone before Bedrock (chosen), instead of relying on Regional guardrails. Cost: always-on CPU hosts of about $1,464 a month, and the residency guarantee depends on Layer 1 quality.
- **Identity provider:** Cognito in Frankfurt (default) or Keycloak in the zone. Cognito keeps sign-in accounts in Frankfurt; Keycloak keeps the directory in-country for about $99 more a month and adds a host to run.
- **Edge service:** no CloudFront, because an edge location can terminate TLS outside Türkiye. The author suggests an in-zone reverse proxy or WAF instead. Cost: less edge protection.
- **ALB access logs:** left off, because logs can go only to a Regional S3 bucket. Turning them on stores client IPs and request paths in Frankfurt. Cost: less audit visibility.
- **NAT instance:** a single C7i.large instance, because the zone has no NAT Gateway. Cost: a single point of failure; the author recommends an Auto Scaling group for production.
- **Visual PII method:** picture finding plus per-picture Gemma labels (100/98/100% coverage, 6 s a page) over model-drawn boxes (84/36/0%, 21 s) or dedicated detectors (7/78/5%). Cost: over-redaction, with 108 harmless regions still blacked out.
- **Failure behavior:** fail closed, so unreadable pictures are blacked out and unprocessable pages are not published. Cost: documents fail to publish when the vision host is down.
- **Token determinism:** deterministic HMAC tokens keep references consistent across conversations and documents. Cost: the same customer maps to the same token, and the mapping is reversible, so the data is pseudonymized rather than anonymized.
- **Model location:** the default EU cross-Region inference profile versus an in-Region model ID. Cost: a request can be served from another EU Region; the in-Region ID keeps inference in Frankfurt.
- **Sizing:** fixed always-on instances, scaled by adding or resizing hosts. Cost is largely independent of load, so idle capacity is paid for; the vision host is about half the total.

### Foundations it rests on
- [Architecture domain](/foundations/architecture-domain.md) — the article covers Technology, Application and Data in one stack; it never uses the term "architecture domain".
- [Technology architecture](/foundations/technology-architecture.md) — hosting, networking, storage and platform services are the core of the article.
- [Application architecture](/foundations/application-architecture.md) — the orchestrator, detection services, guardrails and system prompt are described as components, not as business capabilities.
- [Data architecture](/foundations/data-architecture.md) — token mapping, PostgreSQL and S3 document stores are covered; the foundation's wider data-asset inventory is not.
- [Architecture](/foundations/architecture.md) — the "reference architecture" and six-stage lifecycle fit the definition, though the article uses the word for a reusable pattern.
- [Solution architecture](/foundations/solution-architecture.md) — the stack is one solution, but the article presents it as a pattern for many organisations, which stretches the single-project working definition.
- [Business architecture](/foundations/business-architecture.md) — touched only through regulation and sector use cases; no capability or process model is given, so this link is weak.

## 🏛️ For Kenji
This is your interpretation, not the author's. Where residency rules meet managed AI services, the choice of which layer is the primary control is an architecture decision with governance and cost consequences, and it recurs in regulated sectors beyond Türkiye. It is also a useful MBA case for weighing compliance risk against infrastructure cost and the business value of frontier models. The question it raises: if Layer 1 misses a value that Layer 2 catches, which existing control in your own organisation would show the team that the residency control is degrading?

## 📚 Reading plan
### From the article
- No links are cited in the extracted text. The sample repository is named as aws-samples/sample-local-zone-pii-firewall-pattern on GitHub, without a link; read it for the CloudFormation template and deploy script.

### To go further
- Amazon Bedrock Guardrails and the ApplyGuardrail API — how text checks run before and after a model call, and what they cannot inspect.
- KVKK cross-border transfer rules — whether pseudonymized data counts as a transfer, which the article leaves to counsel.
- HashiCorp Vault database secrets engine — the dynamic, expiring database credentials described in Step 8.
- TOGAF 9.2 architecture domains and core definitions — the vocabulary used in the architecture lens.
- Architecture decision records — how to record trade-offs like those in the decisions list above.

## Concepts
- [Local inference](/concepts/ai-ml/local-inference.md)
- [Open-weight model](/concepts/ai-ml/open-weight-model.md)
- [Inference throughput/latency/cost](/concepts/ai-ml/inference-tradeoffs.md)
- [Structured decision model](/concepts/ai-ml/structured-decision-model.md)
- [Prompt engineering](/concepts/ai-ml/prompt-engineering.md)
- [Human-in-the-loop](/concepts/ai-ml/human-in-the-loop.md)
- [Encryption](/concepts/security/encryption.md)
- [Authentication vs authorization](/concepts/security/authentication-authorization.md)
- [OpenID Connect](/concepts/security/oidc.md)
- [OAuth 2.0](/concepts/security/oauth2.md)
- [Network security controls (firewalls, segmentation, IDS/IPS)](/concepts/security/network-security.md)
- [Zero-trust architecture](/concepts/security/zero-trust-architecture.md)
- [Indirect prompt injection](/concepts/security/indirect-prompt-injection.md)
- [Least privilege and defense in depth](/concepts/security/least-privilege.md)
- [Fault tolerance and redundancy](/concepts/backend-systems/fault-tolerance.md)
- [Caching](/concepts/backend-systems/caching.md)
- [Quality attributes and trade-offs](/concepts/architecture/quality-attributes.md)
- [Data governance and data quality](/concepts/data/data-governance-quality.md)
- [Pseudonymization](/concepts/security/pseudonymization.md)
- [Reverse Proxy](/concepts/backend-systems/reverse-proxy.md)

## 🔗 Concepts
- [Embedding](/concepts/ai-ml/embedding.md)
