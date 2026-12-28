---
type: Article Summary
title: 'You can''t leak an OIDC token your Worker never sees: OIDC bindings for Workers'
description: Cloudflare Workers bindings can authenticate to AWS, Google Cloud, Anthropic and OpenAI so Worker code never
  sees OIDC tokens or provider credentials.
resource: https://blog.cloudflare.com/oidc-workers-bindings/
tags:
- security
- iam
- oidc
- oauth2
- identity-access-management
- authentication-authorization
- least-privilege
- sandboxed-execution
- supply-chain-attack
- indirect-prompt-injection
- serverless
- capability-binding
- credential-injecting-egress-proxy
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-19T06:47:00-03:00'
sources:
- resource: https://blog.cloudflare.com/oidc-workers-bindings/
  title: 'You can''t leak an OIDC token your Worker never sees: OIDC bindings for Workers'
  author: Cloudflare
status: stable
source_url: https://blog.cloudflare.com/oidc-workers-bindings/
source: Cloudflare
source_type: blog
published: '2026-12-16'
domain: security
subdomain: iam
concepts:
- oidc
- oauth2
- identity-access-management
- authentication-authorization
- least-privilege
- sandboxed-execution
- supply-chain-attack
- indirect-prompt-injection
- serverless
- capability-binding
- credential-injecting-egress-proxy
- architecture-governance
- ai-agent
selected_by: theme
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/43bbaf74172d81958790c773db4f4581
---

## 🎯 Core thesis
Cloudflare Workers bindings can authenticate a Worker to external clouds and AI providers so that neither the OIDC token nor the provider credential ever enters the application's memory, which removes the leak path that remains with standard OIDC.

## 🧭 Why the author wrote it
Static API tokens stay valid after a leak until someone notices and revokes them, and OIDC shortens that window but still leaves two secrets in application or proxy memory. Teams building [AI agents](/concepts/ai-ml/ai-agent.md) and sandboxes are converging on credential-injecting egress proxies, which still hold long-lived keys. If the thesis holds, a Worker can call external providers without ever holding a credential that could leak.

## Opening: the problem and the answer

### Static API tokens and OIDC workload identity
The article starts from the observation that static API tokens are a liability: if one leaks, it stays valid until it is noticed and revoked. [OpenID Connect](/concepts/security/oidc.md) (OIDC) workload identity narrows that window by replacing static keys with short-lived tokens. The author's point is that OIDC still leaves two secrets in the application's hands: the OIDC token the platform signs, and the short-lived credential the external service returns. If either leaks, an attacker may use it before it expires.

> 🔎 Added context: An OIDC token is a signed JWT (a JSON document with claims such as issuer, subject and expiry) that a platform issues to identify a workload. An external provider can exchange that token for a temporary credential without a stored secret.

> ❌ **Anti-pattern — Long-lived static API keys:** A provider key sits in code, config or a secret store and is used for every request. **Why people do it:** the article does not say; it is the default way to call a provider API (🔎 added context). **Consequence:** a leaked key stays valid until someone notices and revokes it. **Fix:** replace the key with short-lived workload identity, and where possible remove the credential from the caller entirely.

### Credential-injecting egress proxies
The author notes that the industry has converged on a pattern for AI agents and sandboxes: keep API keys outside the sandbox and inject them only on outbound requests to allowlisted hosts. That keeps keys out of untrusted code. The weakness is that most such proxies still hold long-lived static keys, or raw OIDC tokens, in their own memory, so the boundary moves but does not disappear.

> 🔎 Added context: An egress proxy is a server that sits between the workload and the internet and can add headers, such as an API key, to requests before they leave.

### Capability bindings
The answer the author proposes is to enforce the boundary inside the Cloudflare Workers runtime, using capability bindings. Capability bindings already remove credential leaks for Cloudflare's own services: a Worker bound to a KV namespace or D1 database never sees an API key, and "you cannot leak an API key if there is no API key." Until now that guarantee stopped at the edge of the platform, the moment the Worker called an external cloud or inference provider.

> 🔎 Added context: A binding is a handle that the runtime gives a Worker through its `env` object. The Worker can call the resource through that handle, but the underlying credential is never placed in the Worker's code or memory.

### The two new bindings
The article introduces two bindings in open beta. `federated_credentials` extends capability bindings across cloud boundaries by exposing a scoped `fetch()` API, with built-in support for AWS, Google Cloud, Anthropic and OpenAI, and more providers promised. `oidc_tokens` returns a raw signed OIDC JWT through `getToken()` for custom providers and internal APIs. The first keeps all credentials hidden; the second hands the caller a raw token, so the article later explains how to contain it.

## Your code calls fetch(). The Workers runtime handles auth
With `federated_credentials`, the author argues, a Worker gets the security guarantees of a [credential-injecting egress proxy](/concepts/security/credential-injecting-egress-proxy.md) without a sidecar container, without a certificate authority to manage, and with zero static keys. The walk-through starts by declaring the binding in a Worker configuration file and deploying it.

### Declaring a federated_credentials binding
```typescript
// cloudflare.config.ts
import { bindings, defineConfig } from "cf/config";
import * as entrypoint from "./src/index.ts" with { type: "cf-worker" };
export default defineConfig({
  worker: {
    name: "orders-worker",
    entrypoint,
    compatibilityDate: "2026-12-07",
    env: {
      ORDERS_AWS: bindings.federatedCredential({
        provider: "aws",
        roleArn: "arn:aws:iam::123456789012:role/orders-worker",
        region: "eu-west-1",
      }),
    },
  },
});
```
**What this does:**
- `entrypoint` imports the Worker's source with the `cf-worker` import attribute, so the tooling knows which module is the Worker.
- `compatibilityDate` pins the runtime behaviour the Worker expects.
- `bindings.federatedCredential` declares a binding named `ORDERS_AWS` that will appear on `env`; the `provider` and `roleArn` tell the runtime which AWS role to assume.
- `region` sets the AWS region used for the request signing.
- The Worker code never receives the role ARN as a credential, only the binding.

Cloudflare assigns the Worker a permanent `<WORKER_ID>` on its first deploy. The article notes that this ID stays the same on rename and changes on delete-and-recreate, so "deleting and recreating a Worker with the same name can never hijack an existing role."

### Pinning the AWS role to one Worker
Next the author registers the Cloudflare `/federated` issuer as an IAM OIDC identity provider in AWS and pins the role's trust policy to that Worker's subject.
```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": {
        "Federated": "arn:aws:iam::123456789012:oidc-provider/oidc.cloudflare.com/accounts/<ACCOUNT_ID>/federated"
      },
      "Action": "sts:AssumeRoleWithWebIdentity",
      "Condition": {
        "Bool": { "sts:RoleAuthorizedByIdp": "true" },
        "StringEquals": {
          "oidc.cloudflare.com/accounts/<ACCOUNT_ID>/federated:aud": "sts.amazonaws.com",
          "oidc.cloudflare.com/accounts/<ACCOUNT_ID>/federated:sub": "worker:<WORKER_ID>"
        }
      }
    }
  ]
}
```
**What this does:**
- `Principal.Federated` trusts only the `/federated` issuer of this Cloudflare account, not the other issuer the platform publishes.
- `sts:AssumeRoleWithWebIdentity` is the STS action that exchanges a web identity token for temporary credentials.
- `StringEquals` on `:aud` requires the audience to be `sts.amazonaws.com`.
- `StringEquals` on `:sub` pins the role to `worker:<WORKER_ID>`, so only this Worker can assume it.
- `sts:RoleAuthorizedByIdp` is a boolean condition that the author includes as an additional check on the IdP-authorised role.

### Calling AWS with a plain fetch()
With the role in place, the Worker gets a `fetch()` method that signs requests with AWS SigV4 automatically.
```typescript
export default {
  async fetch(_request: Request, env: Env): Promise<Response> {
    const s3Response = await env.ORDERS_AWS.fetch("https://orders-bucket.s3.eu-west-1.amazonaws.com/latest.json");
    return Response.json({ s3Status: s3Response.status });
  },
} satisfies ExportedHandler<Env>;
```
**What this does:**
- `env.ORDERS_AWS.fetch` is the only credential-bearing call in the Worker; the Worker passes a URL and nothing else.
- The URL points to the bucket's regional S3 host, matching the `region` set in the configuration.
- No `Authorization` header is set in the code, because the binding adds the SigV4 signature.
- `satisfies ExportedHandler<Env>` gives the handler a type check against the Worker's environment type.
- The response is turned into a small JSON result that exposes only the status code.

### Calling Anthropic without an API key
The same pattern, the author says, works for inference providers such as Anthropic and OpenAI, so teams no longer need to store long-lived API keys as secrets.
```typescript
import Anthropic from "@anthropic-ai/sdk";
export default {
  async fetch(_request: Request, env: Env): Promise<Response> {
    const anthropic = new Anthropic({
      // The binding strips the placeholder value before forwarding.
      apiKey: "oidc-managed",
      fetch: (url, init) => env.ANTHROPIC.fetch(url, init),
    });
    const message = await anthropic.messages.create({
      model: "claude-sonnet-5-5",
      max_tokens: 256,
      messages: [{ role: "user", content: "Summarize today's order volume." }],
    });
    return Response.json(message);
  },
} satisfies ExportedHandler<Env>;
```
**What this does:**
- The SDK is given the binding's `fetch` as its transport, so every request goes through the runtime and not directly to the provider.
- `apiKey: "oidc-managed"` is a placeholder that satisfies the SDK's required field; the binding removes it before forwarding, as the code comment states.
- The SDK call itself is ordinary: a model name, a token cap and a message list.
- The Worker never holds an Anthropic key, so there is no key to rotate, store or leak.
- The response object, which contains the model output and usage metadata, is returned to the caller as JSON.

> ❌ **Anti-pattern — Storing long-lived provider keys as Worker secrets:** The provider key is saved as a secret and read into code at runtime. **Why people do it:** it is the standard way to pass a key to an SDK (🔎 added context). **Consequence:** the key is in the Worker's memory on every request and stays valid until rotated. **Fix:** use a `federated_credentials` binding and pass its `fetch` to the SDK, as in the example above.

## Why both egress proxies and standard OIDC still leave secrets at risk
The author compares four approaches. Both common alternatives, a credential-injecting egress proxy with static keys and standard OIDC run inside the app or proxy, are called steps forward that still leave sensitive credentials in userland memory.

| Approach | Static API keys stored? | Secrets in app / sandbox memory? | Secrets in egress proxy memory? | Handles token exchange & SigV4? | Cloud-enforced non-extractability? |
|---|---|---|---|---|---|
| Static keys in app or sandbox | Yes | Yes | N/A | Manual / SDK | No |
| DIY egress proxy with static keys | Yes (in proxy / vault) | No | Yes (long-lived static keys) | Usually only static headers | No |
| Standard OIDC in app or proxy | No | Yes (if run in app) | Yes (if run in proxy) | Manual / heavyweight SDK | No |
| `federated_credentials` binding | No | No | No | Built in | Yes ( `/federated` issuer) |

### Two secrets in memory under standard OIDC
With standard OIDC, the code that performs the exchange holds two secrets in memory, whether it runs in the app or in a proxy: the signed OIDC JWT returned by the identity provider (IdP), and the temporary credential returned by the external provider, for example OpenAI or Google Cloud. The article's point is that both are sensitive even though both are short-lived.

### Three ways a short-lived credential leaks
The author lists three leak paths, each in the application or proxy.
- **Accidental logging:** debug logs, error traces or observability pipelines capture an Authorization header or token payload.
- **SSRF and redirect replay:** the application or proxy is tricked into following a 302 redirect or mismatching a host allowlist, forwarding a live credential to an attacker-controlled domain.
- **Supply chain and prompt-injection exfiltration:** a compromised npm package, a malicious MCP tool or an injected instruction reads the credential from memory and sends it elsewhere.

> ❌ **Anti-pattern — Logging the authorization material:** A debug or tracing layer records headers or token payloads. **Why people do it:** logging full requests is the default for diagnosing failures. **Consequence:** the short-lived credential is copied into logs and observability storage, outside the boundary the credential was meant to stay within. **Fix:** keep the exchange outside the application, so the application has nothing secret to log.

> ❌ **Anti-pattern — Following redirects with credentials attached:** The HTTP client follows 302 responses automatically and sends the same headers to the new host. **Why people do it:** automatic redirect following is the default in most clients. **Consequence:** a credential is replayed to an attacker-controlled domain, bypassing the host allowlist. **Fix:** set `redirect: "manual"` and check the destination host before forwarding, as the gateway in the later section does.

The author adds that every team ends up rebuilding the same plumbing: fetching a JWT, posting to a provider token endpoint, caching credentials with a refresh margin, and handling retries. Teams either adopt heavyweight SDKs that hide this or write it themselves.

## How federated_credentials keeps tokens out of your Worker's memory
The Worker's isolate never shares memory with the code that signs OIDC JWTs or exchanges provider credentials. Cloudflare handles signing, token exchange, caching and request authentication outside the Worker's execution context. The only thing the application receives is an `env.<BINDING>.fetch(request)` binding, which can call only the configured provider.

When the Worker calls that binding, four steps happen:

1. **Validate the destination first.** Before signing a token or calling a provider exchange endpoint, the binding rejects non-HTTPS URLs, custom ports, URL userinfo and any host outside the provider's allowlist.
2. **Sign and exchange on a cache miss.** If no fresh credential exists in the OIDC binding isolate's in-memory cache, Cloudflare signs a fresh five-minute OIDC JWT and exchanges it with the provider's token endpoint.
3. **Strip caller credentials and block redirects.** The binding sets `redirect: "manual"` on every request. It strips `Authorization` and provider-specific headers such as `X-Amz-Security-Token` for AWS and `x-api-key` for Anthropic. It also removes signatures and tokens from the query string. An upstream 302 response can never trick the runtime into replaying an authorization header against an attacker's domain.
4. **Authenticate and forward the request.** For AWS, the binding signs the request with AWS Signature Version 4 (SigV4) using the temporary STS credentials and sets `Authorization`, `X-Amz-Date` and `X-Amz-Security-Token`. For Google APIs, Anthropic and OpenAI, it puts the access token in the `Authorization` header. For Cloud Run, it puts the Google-signed ID token in `X-[Serverless](/concepts/cloud-infra/serverless.md)-Authorization`. The runtime sends the request and returns the Response to the Worker, without the OIDC JWT or the provider credential ever entering the Worker's memory.

Each signed JWT identifies the Cloudflare account and the specific Worker making the request:
```json
{
  "iss": "https://oidc.cloudflare.com/accounts/<ACCOUNT_ID>/federated",
  "sub": "worker:<WORKER_ID>",
  "aud": "sts.amazonaws.com",
  "https://aws.amazon.com/roles": ["arn:aws:iam::123456789012:role/orders-worker"],
  "https://aws.amazon.com/role_session_name": "worker-<WORKER_ID>",
  "https://aws.amazon.com/session_duration": 900,
  "iat": 1796500000,
  "exp": 1796500300,
  "jti": "9b1deb4d-3b7d-4bad-9bdd-2b0d7b3dcb6d"
}
```
**What this does:**
- `iss` names the account-specific `/federated` issuer, which is the one the AWS identity provider trusts.
- `sub` is `worker:<WORKER_ID>`, the value the trust policy pins; a different Worker produces a different subject and is refused.
- `aud` is `sts.amazonaws.com`, matching the audience condition in the trust policy.
- The AWS role claim and session name bind the token to one role and one session, and `session_duration` of 900 seconds sets the requested session length.
- `exp` minus `iat` is 300 seconds, which is the five-minute lifetime described in step 2; `jti` is a unique token ID.

## Build your own binding to any provider, using oidc_tokens and Workers RPC
The article asks what happens if you need a provider that is not built in, an internal API, or your own egress proxy for sandboxes. The answer is the second binding, `oidc_tokens`. Instead of `fetch()` it provides `getToken()`, which signs and returns a fresh JWT. Because that puts a raw JWT into Worker memory, the author recommends not adding `oidc_tokens` to every application Worker. Instead, create one gateway Worker with the binding and have other Workers call it through a Service binding. Application Workers then get the same non-extractable boundary as `federated_credentials`, for any provider, and only the gateway handles the JWT and the access token.

> 🔎 Added context: A Service binding lets one Worker call another Worker in the same account directly, without a public URL.

The worked example reads invoice JSON files from Azure Blob Storage without storing Azure client secrets or exposing tokens to calling Workers.

### The gateway Worker configuration
```typescript
// cloudflare.config.ts
import { bindings, defineConfig } from "cf/config";
import * as entrypoint from "./src/index.ts" with { type: "cf-worker" };
export default defineConfig({
  worker: {
    name: "azure-storage-gateway",
    entrypoint,
    compatibilityDate: "2026-12-07",
    workersDev: false,
    env: {
      AZURE_TENANT_ID: bindings.text("00000000-0000-0000-0000-000000000000"),
      AZURE_CLIENT_ID: bindings.text("11111111-1111-1111-1111-111111111111"),
      AZURE_STORAGE_ACCOUNT: bindings.text("acmeinvoices"),
      AZURE_OIDC: bindings.oidcToken({
        audience: "api://AzureADTokenExchange",
        alg: "RS256",
      }),
    },
  },
});
```
**What this does:**
- `AZURE_TENANT_ID`, `AZURE_CLIENT_ID` and `AZURE_STORAGE_ACCOUNT` are plain text bindings, which are configuration, not secrets.
- `AZURE_OIDC` is an `oidcToken` binding with the Entra audience `api://AzureADTokenExchange`; this is the token that will be presented to Microsoft.
- `alg: "RS256"` is set because Microsoft Entra ID requires RSA signatures, whereas `oidc_tokens` defaults to `ES256`.
- `workersDev: false` removes the public URL, so the gateway can be reached only by Workers in the account through a Service binding.
- After deploy, the CLI prints the issuer (`https://oidc.cloudflare.com/accounts/<ACCOUNT_ID>`) and subject (`worker:<WORKER_ID>`), which are registered as a federated identity credential on the Entra app registration.

### The gateway Worker
```typescript
// src/index.ts
interface CachedToken {
  accessToken: string;
  fetchedAtMs: number;
  refreshAtMs: number;
}
let cachedToken: CachedToken | undefined;
async function getAzureStorageToken(env: Env): Promise<string> {
  const now = Date.now();
  if (cachedToken && now < cachedToken.refreshAtMs) {
    return cachedToken.accessToken;
  }
  const assertion = await env.AZURE_OIDC.getToken();
  const tokenUrl = `https://login.microsoftonline.com/${env.AZURE_TENANT_ID}/oauth2/v2.0/token`;
  const response = await fetch(tokenUrl, {
    method: "POST",
    body: new URLSearchParams({
      client_id: env.AZURE_CLIENT_ID,
      scope: "https://storage.azure.com/.default",
      grant_type: "client_credentials",
      client_assertion_type:
        "urn:ietf:params:oauth:client-assertion-type:jwt-bearer",
      client_assertion: assertion,
    }),
    redirect: "manual",
  });
  if (!response.ok) {
    cachedToken = undefined;
    throw new Error(
      `Microsoft Entra ID token exchange failed (${response.status})`,
    );
  }
  const data = (await response.json()) as {
    access_token?: unknown;
    expires_in?: unknown;
  };
  if (
    typeof data.access_token !== "string" ||
    !data.access_token ||
    typeof data.expires_in !== "number" ||
    !Number.isFinite(data.expires_in) ||
    data.expires_in <= 0
  ) {
    cachedToken = undefined;
    throw new Error("Invalid Microsoft Entra ID token response");
  }
  const lifetimeMs = data.expires_in * 1000;
  const refreshMarginMs = Math.min(5 * 60_000, Math.max(0, lifetimeMs / 3));
  cachedToken = {
    accessToken: data.access_token,
    fetchedAtMs: now,
    refreshAtMs: now + lifetimeMs - refreshMarginMs,
  };
  return cachedToken.accessToken;
}
export default {
  async fetch(request: Request, env: Env): Promise<Response> {
    const url = new URL(request.url);
    const allowedHost = `${env.AZURE_STORAGE_ACCOUNT}.blob.core.windows.net`;
    if (
      url.protocol !== "https:" ||
      url.hostname !== allowedHost ||
      url.port !== "" ||
      url.username !== "" ||
      url.password !== ""
    ) {
      return new Response("Destination host not allowed", { status: 403 });
    }
    const accessToken = await getAzureStorageToken(env);
    const headers = new Headers(request.headers);
    headers.set("Authorization", `Bearer ${accessToken}`);
    headers.set("x-ms-version", "2024-11-04");
    const response = await fetch(url, {
      method: request.method,
      headers,
      body:
        request.method === "GET" || request.method === "HEAD"
          ? undefined
          : request.body,
      redirect: "manual",
    });
    if (
      response.status === 401 &&
      cachedToken &&
      Date.now() - cachedToken.fetchedAtMs >= 60_000
    ) {
      cachedToken = undefined;
    }
    return response;
  },
} satisfies ExportedHandler<Env>;
```
**What this does:**
- `getAzureStorageToken` calls `env.AZURE_OIDC.getToken()` to get a fresh JWT, then posts it to the Entra token endpoint as a `client_assertion` in the client-credentials grant, so no client secret is needed.
- The cache keeps the access token until a refresh point. The margin is the smaller of five minutes and one third of the token lifetime, so short-lived tokens are refreshed proportionally earlier.
- The `fetch` handler checks protocol, hostname, port and userinfo against the storage account's hostname, and returns 403 for anything else; the caller cannot choose the destination.
- The handler overwrites any caller-supplied `Authorization` header with the gateway's own bearer token, and sets `redirect: "manual"` so an upstream redirect cannot replay the token.
- On a 401 response, the cache entry is evicted, but only if it is at least 60 seconds old, which avoids discarding a token that was just issued.

The author summarises that the gateway enforces the host allowlist, overwrites caller authorization, blocks redirects and evicts tokens on 401. It never returns the `env.AZURE_OIDC` binding or a raw token to the caller.

### Calling the gateway from an application Worker
The application team binds to the gateway as a Worker binding:
```typescript
// cloudflare.config.ts
import { bindings, defineConfig } from "cf/config";
import * as entrypoint from "./src/index.ts" with { type: "cf-worker" };
export default defineConfig({
  worker: {
    name: "billing-app",
    entrypoint,
    compatibilityDate: "2026-12-07",
    env: {
      AZURE_STORAGE: bindings.worker({
        worker: "azure-storage-gateway",
      }),
    },
  },
});
```
**What this does:**
- `bindings.worker` creates a Service binding named `AZURE_STORAGE` that points at the gateway Worker by name.
- The application config has no Azure settings and no OIDC binding, so the application cannot obtain a token even if it wanted one.
- The gateway's public URL is disabled, so this Service binding is the only route to it.
- The binding is declared the same way as a `federated_credentials` binding, so teams use one mental model.

The application then calls the gateway with a validated identifier:
```typescript
// src/index.ts
export default {
  async fetch(request: Request, env: Env): Promise<Response> {
    const invoiceId = new URL(request.url).searchParams.get("id");
    if (!invoiceId || !/^[a-z0-9_-]{1,64}$/i.test(invoiceId)) {
      return new Response("Invalid id parameter", { status: 400 });
    }
    const blobResponse = await env.AZURE_STORAGE.fetch(
      `https://acmeinvoices.blob.core.windows.net/invoices/${invoiceId}.json`,
    );
    return new Response(blobResponse.body, {
      status: blobResponse.status,
      headers: { "Content-Type": blobResponse.headers.get("Content-Type") ?? "application/octet-stream" },
    });
  },
} satisfies ExportedHandler<Env>;
```
**What this does:**
- The `id` query parameter is validated against a strict pattern of up to 64 letters, digits, underscores and hyphens before it is used in a URL, which prevents path manipulation.
- The application builds the full Blob Storage URL, which the gateway then checks against its allowlist.
- `env.AZURE_STORAGE.fetch` is used in place of a direct Azure call, so the application never sees a token.
- The response body is streamed through, and the status and content type are copied, with `application/octet-stream` as the fallback.
- The author says application teams get a drop-in `fetch()` binding with zero network overhead between Workers, and the platform team enforces the allowlist, token exchange and audit logging in one place.

The author adds two options: restrict callers to specific operations by exposing methods over Workers RPC instead of HTTP requests, and restrict who can view or edit the gateway with Worker-level access controls.

> 🔎 Added context: Workers RPC lets one Worker call named methods on another Worker directly, so callers can be given operations such as "read invoice" rather than a general-purpose HTTP client.

### Why federated_credentials and oidc_tokens are separate bindings with separate issuers
Cloudflare implements the two bindings with separate issuers on purpose. `federated_credentials` exposes `fetch()` and signs tokens with `https://oidc.cloudflare.com/accounts/<ACCOUNT_ID>/federated`. `oidc_tokens` exposes `getToken()` and signs tokens with `https://oidc.cloudflare.com/accounts/<ACCOUNT_ID>`. Both issuers publish their own `/.well-known/openid-configuration` document that points `jwks_uri` at the account's JWKS.

The author argues this separation is what lets a cloud trust policy enforce non-extractability. On AWS, the operator registers only the `/federated` issuer and references it in the role's trust policy. That requires `federated_credentials` to be used and blocks the raw `oidc_tokens` route for AWS calls from a Worker. The trust policy can match a single Worker by its `sub` claim, or every Worker in the account, and developers deploying to the account never see or leak the OIDC token or the short-lived STS credentials.

> ❌ **Anti-pattern — One shared issuer for both bindings:** The cloud role trusts a single issuer that both bindings can use. **Why people do it:** one IdP entry is simpler to configure (🔎 added context, the article implies this trade-off). **Consequence:** even a production Worker that uses `federated_credentials` is not protected. An attacker with a compromised deploy token can add an `oidc_tokens` binding, call `getToken()`, exchange the JWT for raw STS credentials and exfiltrate them, bypassing host allowlists, redirect blocks and role-chaining restrictions. **Fix:** register only the `/federated` issuer with the cloud provider, so raw tokens are refused.

### Test in Worker Previews without risking production credentials
When iterating on a branch, the author does not want preview code to assume production IAM roles. Worker Previews give each branch an isolated, production-like deployment under the same Worker, and both bindings preserve that boundary at the identity layer. Previews do not inherit production `federated_credentials` or `oidc_tokens` bindings. In `wrangler.jsonc`, Preview bindings are configured under `previews.federated_credentials` or `previews.oidc_tokens`. In `cloudflare.config.ts`, `isPreview` selects the staging role for Previews and the production role otherwise:
```typescript
// cloudflare.config.ts
import { bindings, defineConfig } from "cf/config";
import * as entrypoint from "./src/index.ts" with { type: "cf-worker" };
export default defineConfig(({ isPreview }) => ({
  worker: {
    name: "orders-worker",
    entrypoint,
    compatibilityDate: "2026-12-07",
    env: {
      ORDERS_AWS: bindings.federatedCredential({
        provider: "aws",
        roleArn: isPreview
          ? "arn:aws:iam::123456789012:role/orders-worker-staging"
          : "arn:aws:iam::123456789012:role/orders-worker",
        region: "eu-west-1",
      }),
    },
  },
}));
```
**What this does:**
- The configuration is a function of `isPreview`, so one file describes both environments.
- Preview deployments are pointed at `orders-worker-staging`, a separate role with separate permissions.
- Production keeps the production role ARN, so a preview cannot reach it through configuration alone.
- The other settings, such as region and provider, are shared, so the staging and production paths differ only in the role.

Preview deployments also receive a distinct identity in every signed JWT. The `sub` becomes `worker:<WORKER_ID>:preview:<PREVIEW_ID>`, `execution` is set to `"preview"`, and `preview_id` identifies the Preview. The production role's trust policy should use `StringEquals` on `sub` with `worker:<WORKER_ID>`, which excludes Preview tokens.

> ❌ **Anti-pattern — Previews sharing the production role:** Branch code runs with the production role's trust and permissions. **Why people do it:** a single role is simpler to set up (🔎 added context). **Consequence:** unreviewed branch code can act on production resources. **Fix:** configure Preview bindings separately, and match `sub` exactly in the production trust policy so Preview tokens are rejected.

The article also announces local development through remote bindings. After the Worker is deployed once, local code runs while Cloudflare signs tokens with the subject `worker:<WORKER_ID>:dev`. The developer points the binding at a test role that trusts that exact subject and sets `dev: { remote: true }` in `cloudflare.config.ts` or `remote: true` in `wrangler.jsonc`. The Preview and production policies reject these tokens, and only the test policy accepts them.

## Built for the post-quantum transition
Cloudflare has accelerated its plan to be fully post-quantum by the end of 2027 under Project Quantum Leap, including post-quantum JWT support across its interfaces by the end of Q2 2027. Today OIDC bindings sign and advertise tokens with classical `ES256` or `RS256` signatures. If a quantum computer or a cryptographic advance compromised those algorithms, an attacker could forge valid tokens and assume cloud roles. The author points to moving to post-quantum signatures such as ML-DSA, described in RFC 9964.

The author's argument for bindings here is operational: upgrading workload identity across a fleet usually means changing signing code, key management and auth libraries in every repository. With federated credential bindings, Cloudflare manages signing, key rotation, JWKS publication and provider token exchange, so it can roll out post-quantum signing without application code changes. The article is candid that Cloudflare still needs to add post-quantum issuance and key discovery to Workers OIDC, and that major cloud and AI providers do not yet verify ML-DSA OIDC tokens.

## Get started
The `federated_credentials` and `oidc_tokens` bindings are in open beta. The Cloudflare developer docs include step-by-step guides for AWS IAM, Google Cloud, Anthropic and OpenAI, with trust policy examples and SDK setup. The article closes by asking which providers readers want built in next, and by stating the goal of letting developers replace static API keys.

## 🧠 Mental models
### Capability, not credential
**The model:** If a Worker is never given a credential, it cannot leak one. A binding is a handle that performs the action on the Worker's behalf, so the question shifts from "how do I protect this key?" to "does this code need the key at all?"
**How to apply it:** When designing a call to an external provider, ask whether the caller needs the secret or only the ability to make the call, and hand it only the latter.

### Trust policy as the enforcement point
**The model:** The cloud provider's trust policy decides which kinds of token may act. Registering only one issuer means only one binding type can reach the resource, so a leaked deploy token cannot switch to a more powerful credential path.
**How to apply it:** Register the narrowest issuer you need and match the subject exactly, so that a new binding type or a preview cannot quietly inherit access.

### Gateway Worker as the single choke point
**The model:** One Worker owns the token exchange, the host allowlist, the redirect policy and the audit log. Everyone else reaches the external system through a binding to that Worker, and nobody else holds the token.
**How to apply it:** Put the boundary where the platform team can change it once, and expose domain operations rather than a general HTTP client where the caller should not have full reach.

## 🔑 Key takeaways
- A Worker that never receives an OIDC token or provider credential cannot leak it through logs, dependencies or prompt injection, which is the article's central claim.
- The `federated_credentials` binding gives a `fetch()` that signs AWS requests with SigV4 and attaches provider tokens for Google, Anthropic and OpenAI, with no static keys in the Worker.
- The runtime validates the destination, caches a five-minute OIDC JWT, strips caller credentials and blocks redirects before forwarding each request.
- Cloud trust policies pinned to the `/federated` issuer and the `worker:<WORKER_ID>` subject enforce non-extractability, and they reject raw `oidc_tokens` calls and Preview tokens.
- For providers not built in, a single gateway Worker with `oidc_tokens` and a Service binding gives every application Worker the same boundary, while the gateway enforces the allowlist and evicts tokens on 401.
- Previews need separate bindings and roles, because they do not inherit production identity, and a `sub` match in the production policy excludes Preview tokens.

## 🏛️ For Kenji
*This is your interpretation, not the author's.* The decision here is about where credential custody sits: it moves token handling from each application team to the platform, which is the kind of control an [architecture-governance](/concepts/architecture/architecture-governance.md) review tends to ask for. The question it raises for your work is which of the integrations you review still keep long-lived provider keys or raw tokens in code, and whether a platform-held binding, or a single gateway with an enforced allowlist, would remove those credentials without slowing the teams that use them.

## 📚 Reading plan
### From the article
- [You can't leak an OIDC token your Worker never sees: OIDC bindings for Workers](https://blog.cloudflare.com/oidc-workers-bindings/) — the primary source, with the full configuration, trust policy and gateway code. The article's inline links were not preserved in the extracted text, so the resources it cites are listed by name below.

### To go further
- Worker Previews (Cloudflare documentation) — how Preview deployments are isolated from production bindings.
- Federated credentials documentation (Cloudflare) — step-by-step guides for AWS IAM, Google Cloud, Anthropic and OpenAI.
- Remote bindings (Cloudflare) — how local development signs tokens with a test subject.
- Workers RPC and Service bindings (Cloudflare) — how the gateway pattern exposes methods to other Workers.
- Microsoft Entra ID federated identity credentials — how an Entra app registration trusts an external token issuer.
- AWS IAM OIDC identity providers and STS AssumeRoleWithWebIdentity — the trust-policy mechanics behind the AWS example.
- RFC 9964 (ML-DSA in JOSE and COSE, as cited by the article) — the post-quantum signature direction the article describes.
- Project Quantum Leap (Cloudflare) — the company's timeline for post-quantum migration.

## 🔗 Concepts
- [OpenID Connect](/concepts/security/oidc.md)
- [OAuth 2.0](/concepts/security/oauth2.md)
- [Identity and access management (IAM)](/concepts/security/identity-access-management.md)
- [Authentication vs authorization](/concepts/security/authentication-authorization.md)
- [Least privilege and defense in depth](/concepts/security/least-privilege.md)
- [Sandboxed Execution](/concepts/security/sandboxed-execution.md)
- [Supply-chain attack](/concepts/security/supply-chain-attack.md)
- [Indirect prompt injection](/concepts/security/indirect-prompt-injection.md)
- [Serverless](/concepts/cloud-infra/serverless.md)
- [Capability binding](/concepts/security/capability-binding.md)
- [Credential-injecting egress proxy](/concepts/security/credential-injecting-egress-proxy.md)
- [Architecture governance](/concepts/architecture/architecture-governance.md)
- [AI agent](/concepts/ai-ml/ai-agent.md)
