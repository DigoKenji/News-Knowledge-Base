---
type: Narration
title: 'You can''t leak an OIDC token your Worker never sees: OIDC bindings for Workers'
description: 'Audio episode (about 7 minutes) on the note "You can''t leak an OIDC token your Worker never sees: OIDC bindings for Workers".'
narrates: /notes/security/2026-12-19-you-cant-leak-an-oidc-token-your-worker-never-sees-oidc-bind.md
lang: en
order: 3
est_minutes: 7
style: dialogue
notion_url: https://app.notion.com/p/43bbaf74172d81958790c773db4f4581
---
A: {Upbeat, curious, leaning in} Today's pick is a Cloudflare blog post, "You can't leak an OIDC token your Worker never sees," from December sixteenth. <short pause> Why should an architect care?

B: {Calm, confident} Most of us still hand our code long-lived secrets: API keys, provider tokens. The post argues an application can call an outside cloud or AI provider without ever holding one.

A: {Skeptical, half laughing} Never holding them? How does that work?

B: {Calm, explanatory} Quick detour. Serverless means you deploy small functions, the platform runs and scales them, and you pay only for what runs. Cloudflare's Workers are one example, and the trick is what the post calls a binding.

A: {Curious} Give me the big idea first.

B: {Calm, measured} The thesis: a Worker can authenticate to outside clouds and AI providers so that neither the identity token nor the provider credential ever enters the app's memory. Remove the secret from the code, |Right.| and the code can't leak it.

A: {Thoughtful} So the test is: can the code leak what it never had?

B: {Confident} Exactly. Think of a binding as a handle the runtime gives the Worker. The code calls through it, and the credential stays with the platform. The post calls this a capability binding.

A: {Curious} So bindings already cover storage and databases?

B: {Calm} For Cloudflare's own services, yes. The gap was the platform's edge. The moment a Worker called an external cloud or an inference provider, meaning a company serving AI model calls, the credential came back into the code.

A: {Concerned, leaning in} And the usual workaround?

B: {Calm} Teams often use a credential-injecting egress proxy, a server between the workload and the internet that adds the key to outgoing requests. <short pause> Better, but most still store long-lived keys. The boundary moves; it doesn't disappear.

A: {Thoughtful} And the cloud-native alternative is OIDC, from the title.

B: {Calm, explanatory} OpenID Connect is an identity layer on top of OAuth 2.0, the framework for limited-lifetime access tokens. The platform signs a short-lived token saying who the workload is, and the provider exchanges it for a temporary credential. <short pause> No stored secret. But the author says two secrets still sit in memory.

A: {Skeptical} Two? Which ones?

B: {Calm} The signed token from the identity provider, |Hmm.| and the temporary credential the provider returns. Both are short-lived, but both are sensitive while they live.

A: {Half laughing} Short-lived sounds like a small problem.

B: {Dry} Until something logs it. The post lists three leak paths: accidental logging, redirect replay, and supply-chain or prompt-injection exfiltration.

A: {Concerned} Explain that last one. <short pause>

B: {Calm} Supply-chain attacks hit how software is built and shipped: one compromised package reaches every team that installs it. Indirect prompt injection plants instructions in data a model reads later, and the model can't reliably tell them from the developer's. Either way, a credential in memory is enough to send it out.

A: {Thoughtful} So keep the secret out of the application.

B: {Confident} That's the design. The binding, federated_credentials, gives the Worker a fetch call. The Worker passes a plain URL, |Mm-hmm.| and the runtime signs and sends it.

A: {Curious, leaning forward} Show me.

B: {Calm} The config declares a binding called ORDERS_AWS for an AWS role. The code calls it with a bucket URL and no authorization header. The runtime adds the AWS request signature, called SigV4, using temporary credentials. <short pause> The code sees the handle, never the role.

A: {Curious} What does it check before sending?

B: {Calm, explanatory} Plenty. It allows only HTTPS, no custom ports, and the provider's allowed hosts. It caches a five-minute token. |Oh.| Then it strips caller credentials and blocks redirects.

A: {Thoughtful} Why block redirects so hard?

B: {Calm} Most HTTP clients follow a redirect and resend the same headers to the new host. An upstream 302 could send a live credential to an attacker's domain. The fix is to set redirect to manual and check the destination.

A: {Curious} And who decides the AWS role accepts this token?

B: {Calm} The trust policy. The author registers only Cloudflare's federated issuer, the service that signs the token, and pins the role to one Worker's subject. Other Workers' tokens are refused.

A: {Skeptical} And the raw-token binding?

B: {Calm, measured} The second binding, oidc_tokens, returns a raw signed token, useful for custom providers. |Right.| So the post suggests a gateway Worker that holds it. Other Workers reach the gateway through a Service binding, a direct call to another Worker in the same account, with no public URL.

A: {Thoughtful} So the gateway is the one choke point for the allowlist, token handling and audit log.

B: {Confident} Right. Expose operations, like read invoice, not a general HTTP client.

A: {Upbeat} Where does this show up for an architect?

B: {Calm} Anywhere code calls providers on users' behalf. Take sandboxed execution: running generated or untrusted code in an isolated environment with limited access. Any sandbox should never hold a key. One gateway owns the credential, and everything else gets a narrow handle.

A: {Curious} So the real question is who holds the credential.

A: {Serious, leaning in} Okay, the watch-outs. What are the traps?

B: {Calm} First, long-lived static keys stored as secrets. They sit in memory on every request and stay valid until rotated. The fix is the binding, passing its fetch to the SDK.

A: {Skeptical} Second?

B: {Calm, measured} Sharing one issuer across both bindings. Then someone with a compromised deploy token, the key used to publish code, can add a raw token binding and pull out cloud credentials, even from production. Register only the federated issuer.

A: {Wry, half laughing} That's a quiet one. <short pause> Third?

B: {Calm} Preview deployments sharing the production role. Give previews their own role, and match the subject exactly in the production policy, so preview tokens are rejected.

B: {Wry, calm} Simple to say, and easy to skip.

A: {Reflective, quieter} <long pause> The post's central claim is that a Worker which never receives a token or provider credential can't leak one. Federated credentials bindings handle signing and token exchange for AWS, Google Cloud, Anthropic and OpenAI, so the code just makes fetch calls. Trust policies pinned to the federated issuer and the exact Worker subject make that boundary hold in the cloud, not just in the code.

A: {Quiet, deliberate} Two questions for you, Kenji. <short pause> Name the three ways a short-lived credential can leak. And why does registering only the federated issuer stop a raw token from working?
