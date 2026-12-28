---
type: Article Summary
title: 'Você não consegue vazar um token OIDC que seu Worker nunca vê: bindings OIDC para Workers'
description: Bindings de Cloudflare Workers podem autenticar em AWS, Google Cloud, Anthropic e OpenAI para que o código do Worker
  nunca veja tokens OIDC nem credenciais de provedores.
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
lang: pt-br
translation_of: /notes/security/2026-12-19-you-cant-leak-an-oidc-token-your-worker-never-sees-oidc-bind.md
notion_url: https://app.notion.com/p/43bbaf74172d81958790c773db4f4581
---

## 🎯 Tese central
Bindings de Cloudflare Workers podem autenticar um Worker em nuvens externas e provedores de IA de modo que nem o token OIDC nem a credencial do provedor entrem na memória da aplicação, o que elimina o caminho de vazamento que permanece com o OIDC padrão.

## 🧭 Por que o autor escreveu
Tokens de API estáticos continuam válidos depois de vazar, até que alguém perceba e os revogue. O OIDC reduz essa janela, mas ainda deixa dois segredos na memória da aplicação ou do proxy. Equipes que criam agentes de IA e sandboxes estão convergindo para proxies de saída que injetam credenciais, que ainda mantêm chaves de longa duração. Se a tese se sustentar, um Worker pode chamar provedores externos sem nunca manter uma credencial que possa vazar.

## Abertura: o problema e a resposta

### Tokens de API estáticos e identidade de workload OIDC
O artigo parte da constatação de que tokens de API estáticos são um risco: se um vaza, continua válido até ser percebido e revogado. A [OpenID Connect](/pt-br/concepts/security/oidc.md) (OIDC) identidade de workload reduz essa janela ao substituir chaves estáticas por tokens de curta duração. O argumento do autor é que o OIDC ainda deixa dois segredos nas mãos da aplicação: o token OIDC assinado pela plataforma e a credencial de curta duração devolvida pelo serviço externo. Se qualquer um dos dois vazar, um atacante pode usá-lo antes de expirar.

> 🔎 Contexto adicional: Um token OIDC é um JWT assinado (um documento JSON com claims como emissor, sujeito e expiração) que uma plataforma emite para identificar um workload. Um provedor externo pode trocar esse token por uma credencial temporária sem que exista um segredo armazenado.

> ❌ **Anti-padrão — Chaves de API estáticas de longa duração:** Uma chave de provedor fica no código, na configuração ou em um cofre de segredos e é usada em todas as requisições. **Por que as pessoas fazem isso:** o artigo não diz; é a forma padrão de chamar uma API de provedor (🔎 contexto adicional). **Consequência:** uma chave vazada continua válida até alguém perceber e revogá-la. **Correção:** substituir a chave por identidade de workload de curta duração e, quando possível, remover a credencial do chamador por completo.

### Proxies de saída que injetam credenciais
O autor observa que o setor convergiu para um padrão para agentes de IA e sandboxes: manter as chaves de API fora do sandbox e injetá-las apenas em requisições de saída para hosts em lista de permissões. Isso mantém as chaves fora do código não confiável. A fraqueza é que a maioria desses proxies ainda mantém chaves estáticas de longa duração, ou tokens OIDC brutos, na própria memória. A fronteira se move, mas não desaparece.

> 🔎 Contexto adicional: Um proxy de saída é um servidor que fica entre o workload e a internet e pode adicionar cabeçalhos, como uma chave de API, às requisições antes que elas saiam.

### Bindings de capacidade
A resposta proposta pelo autor é impor a fronteira dentro do runtime do Cloudflare Workers, usando capability bindings. Esses bindings já eliminam vazamentos de credenciais para os serviços da própria Cloudflare: um Worker vinculado a um namespace de KV ou a um banco D1 nunca vê uma chave de API, e "você não consegue vazar uma chave de API se não existe chave de API". Até agora essa garantia parava na borda da plataforma, no momento em que o Worker chamava uma nuvem externa ou um provedor de inferência.

> 🔎 Contexto adicional: Um binding é um handle que o runtime entrega a um Worker por meio do seu objeto `env`. O Worker pode chamar o recurso por esse handle, mas a credencial subjacente nunca é colocada no código ou na memória do Worker.

### Os dois novos bindings
O artigo apresenta dois bindings em beta aberto. `federated_credentials` estende os capability bindings além das fronteiras de nuvem, expondo uma API `fetch()` com escopo, com suporte integrado para AWS, Google Cloud, Anthropic e OpenAI, e mais provedores prometidos. `oidc_tokens` devolve um JWT OIDC assinado e bruto por meio de `getToken()`, para provedores personalizados e APIs internas. O primeiro mantém todas as credenciais ocultas; o segundo entrega ao chamador um token bruto, por isso o artigo explica depois como contê-lo.

## Seu código chama fetch(). O runtime do Workers cuida da autenticação
Com `federated_credentials`, o autor argumenta, um Worker obtém as garantias de segurança de um [proxy de saída que injeta credenciais](/pt-br/concepts/security/credential-injecting-egress-proxy.md) sem um container sidecar, sem uma autoridade certificadora para gerenciar e sem chaves estáticas. O passo a passo começa declarando o binding no arquivo de configuração do Worker e fazendo o deploy.

### Declarando um binding federated_credentials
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
**O que isso faz:**
- `entrypoint` importa o código-fonte do Worker com o atributo de importação `cf-worker`, para que as ferramentas saibam qual módulo é o Worker.
- `compatibilityDate` fixa o comportamento de runtime que o Worker espera.
- `bindings.federatedCredential` declara um binding chamado `ORDERS_AWS` que aparecerá em `env`; `provider` e `roleArn` informam ao runtime qual papel da AWS assumir.
- `region` define a região da AWS usada na assinatura das requisições.
- O código do Worker nunca recebe o ARN do papel como credencial, apenas o binding.

A Cloudflare atribui ao Worker um `<WORKER_ID>` permanente no primeiro deploy. O artigo observa que esse ID permanece o mesmo ao renomear e muda ao excluir e recriar, então "excluir e recriar um Worker com o mesmo nome nunca pode sequestrar um papel existente".

### Fixando o papel da AWS a um único Worker
Em seguida, o autor registra o emissor `/federated` da Cloudflare como um provedor de identidade OIDC do IAM na AWS e fixa a trust policy do papel ao sujeito desse Worker.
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
**O que isso faz:**
- `Principal.Federated` confia apenas no emissor `/federated` desta conta da Cloudflare, e não no outro emissor que a plataforma publica.
- `sts:AssumeRoleWithWebIdentity` é a ação do STS que troca um token de identidade web por credenciais temporárias.
- `StringEquals` em `:aud` exige que a audiência seja `sts.amazonaws.com`.
- `StringEquals` em `:sub` fixa o papel em `worker:<WORKER_ID>`, de modo que apenas este Worker possa assumi-lo.
- `sts:RoleAuthorizedByIdp` é uma condição booleana que o autor inclui como verificação adicional sobre o papel autorizado pelo IdP.

### Chamando a AWS com um fetch() simples
Com o papel configurado, o Worker recebe um método `fetch()` que assina as requisições com AWS SigV4 automaticamente.
```typescript
export default {
  async fetch(_request: Request, env: Env): Promise<Response> {
    const s3Response = await env.ORDERS_AWS.fetch("https://orders-bucket.s3.eu-west-1.amazonaws.com/latest.json");
    return Response.json({ s3Status: s3Response.status });
  },
} satisfies ExportedHandler<Env>;
```
**O que isso faz:**
- `env.ORDERS_AWS.fetch` é a única chamada com credenciais no Worker; o Worker passa uma URL e mais nada.
- A URL aponta para o host regional de S3 do bucket, correspondendo à `region` definida na configuração.
- Nenhum cabeçalho `Authorization` é definido no código, porque o binding adiciona a assinatura SigV4.
- `satisfies ExportedHandler<Env>` dá ao handler uma verificação de tipos contra o tipo de ambiente do Worker.
- A resposta é transformada em um pequeno resultado JSON que expõe apenas o código de status.

### Chamando a Anthropic sem uma chave de API
Segundo o autor, o mesmo padrão funciona para provedores de inferência como Anthropic e OpenAI, de modo que as equipes deixam de precisar armazenar chaves de API de longa duração como segredos.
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
**O que isso faz:**
- O SDK recebe o `fetch` do binding como seu transporte, de modo que cada requisição passa pelo runtime e não vai diretamente ao provedor.
- `apiKey: "oidc-managed"` é um valor de marcação (placeholder) que satisfaz o campo obrigatório do SDK; o binding o remove antes do encaminhamento, como informa o comentário do código.
- A chamada ao SDK em si é comum: um nome de modelo, um limite de tokens e uma lista de mensagens.
- O Worker nunca mantém uma chave da Anthropic, então não há chave para rotacionar, armazenar ou vazar.
- O objeto de resposta, que contém a saída do modelo e os metadados de uso, é devolvido ao chamador como JSON.

> ❌ **Anti-padrão — Armazenar chaves de provedor de longa duração como segredos do Worker:** A chave do provedor é salva como segredo e lida no código em tempo de execução. **Por que as pessoas fazem isso:** é a forma padrão de passar uma chave para um SDK (🔎 contexto adicional). **Consequência:** a chave fica na memória do Worker em cada requisição e continua válida até ser rotacionada. **Correção:** usar um binding `federated_credentials` e passar o seu `fetch` ao SDK, como no exemplo acima.

## Por que tanto os proxies de saída quanto o OIDC padrão ainda deixam segredos em risco
O autor compara quatro abordagens. As duas alternativas comuns, um proxy de saída que injeta credenciais com chaves estáticas e o OIDC padrão executado dentro da aplicação ou do proxy, são descritas como avanços que ainda deixam credenciais sensíveis na memória do espaço do usuário.

### Dois segredos na memória sob OIDC padrão
Com o OIDC padrão, o código que realiza a troca mantém dois segredos na memória, esteja ele na aplicação ou em um proxy: o JWT OIDC assinado devolvido pelo provedor de identidade (IdP) e a credencial temporária devolvida pelo provedor externo, por exemplo OpenAI ou Google Cloud. O argumento do artigo é que ambos são sensíveis, mesmo sendo de curta duração.

### Três formas de vazamento de uma credencial de curta duração
O autor lista três caminhos de vazamento, todos na aplicação ou no proxy.
- **Log acidental:** logs de depuração, rastreamentos de erro ou pipelines de observabilidade capturam um cabeçalho Authorization ou o payload de um token.
- **SSRF e replay por redirecionamento:** a aplicação ou o proxy é induzido a seguir um redirecionamento 302 ou a ignorar uma lista de permissões de hosts, encaminhando uma credencial válida a um domínio controlado pelo atacante.
- **Exfiltração por ataque à cadeia de suprimentos e por injeção de prompt:** um pacote npm comprometido, uma ferramenta MCP maliciosa ou uma instrução injetada lê a credencial da memória e a envia para outro lugar.

> ❌ **Anti-padrão — Registrar o material de autorização em log:** Uma camada de depuração ou rastreamento grava cabeçalhos ou payloads de token. **Por que as pessoas fazem isso:** registrar requisições completas é o padrão para diagnosticar falhas. **Consequência:** a credencial de curta duração é copiada para logs e para o armazenamento de observabilidade, fora da fronteira em que deveria permanecer. **Correção:** manter a troca fora da aplicação, de modo que a aplicação não tenha nenhum segredo para registrar.

> ❌ **Anti-padrão — Seguir redirecionamentos com credenciais anexadas:** O cliente HTTP segue respostas 302 automaticamente e envia os mesmos cabeçalhos ao novo host. **Por que as pessoas fazem isso:** seguir redirecionamentos automaticamente é o padrão na maioria dos clientes. **Consequência:** uma credencial é reenviada a um domínio controlado pelo atacante, contornando a lista de permissões de hosts. **Correção:** definir `redirect: "manual"` e verificar o host de destino antes de encaminhar, como faz o gateway na seção posterior.

O autor acrescenta que cada equipe acaba reconstruindo a mesma infraestrutura: buscar um JWT, postar no endpoint de token do provedor, armazenar credenciais em cache com margem de renovação e tratar novas tentativas. As equipes adotam SDKs pesados que escondem isso ou escrevem tudo por conta própria.

## Como o federated_credentials mantém os tokens fora da memória do seu Worker
O isolate do Worker nunca compartilha memória com o código que assina JWTs OIDC ou troca credenciais de provedores. A Cloudflare cuida da assinatura, da troca de tokens, do cache e da autenticação das requisições fora do contexto de execução do Worker. A única coisa que a aplicação recebe é um binding `env.<BINDING>.fetch(request)`, que só pode chamar o provedor configurado.

Quando o Worker chama esse binding, quatro etapas acontecem:

1. **Validar o destino primeiro.** Antes de assinar um token ou chamar o endpoint de troca do provedor, o binding rejeita URLs que não sejam HTTPS, portas personalizadas, userinfo na URL e qualquer host fora da lista de permissões do provedor.
2. **Assinar e trocar em caso de cache miss.** Se não existir uma credencial válida no cache em memória do isolate do binding OIDC, a Cloudflare assina um JWT OIDC novo, com cinco minutos de validade, e o troca no endpoint de token do provedor.
3. **Remover credenciais do chamador e bloquear redirecionamentos.** O binding define `redirect: "manual"` em todas as requisições. Ele remove `Authorization` e cabeçalhos específicos de provedores, como `X-Amz-Security-Token` para a AWS e `x-api-key` para a Anthropic. Também remove assinaturas e tokens da query string. Uma resposta 302 do upstream nunca pode levar o runtime a reenviar um cabeçalho de autorização a um domínio do atacante.
4. **Autenticar e encaminhar a requisição.** Para a AWS, o binding assina a requisição com AWS Signature Version 4 (SigV4) usando as credenciais temporárias do STS e define `Authorization`, `X-Amz-Date` e `X-Amz-Security-Token`. Para APIs do Google, Anthropic e OpenAI, coloca o access token no cabeçalho `Authorization`. Para o Cloud Run, coloca o ID token assinado pelo Google em `X-[Serverless](/pt-br/concepts/cloud-infra/serverless.md)-Authorization`. O runtime envia a requisição e devolve a Response ao Worker, sem que o JWT OIDC ou a credencial do provedor jamais entrem na memória do Worker.

Cada JWT assinado identifica a conta da Cloudflare e o Worker específico que faz a requisição:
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
**O que isso faz:**
- `iss` nomeia o emissor `/federated` específico da conta, que é o que o provedor de identidade da AWS confia.
- `sub` é `worker:<WORKER_ID>`, o valor fixado na trust policy; um Worker diferente produz outro sujeito e é recusado.
- `aud` é `sts.amazonaws.com`, correspondendo à condição de audiência na trust policy.
- A claim de papel da AWS e o nome da sessão vinculam o token a um papel e a uma sessão, e `session_duration` de 900 segundos define a duração solicitada da sessão.
- `exp` menos `iat` é 300 segundos, que é o tempo de vida de cinco minutos descrito na etapa 2; `jti` é um ID único do token.

## Crie seu próprio binding para qualquer provedor, usando oidc_tokens e Workers RPC
O artigo pergunta o que fazer se você precisar de um provedor que não é integrado, de uma API interna ou do seu próprio proxy de saída para sandboxes. A resposta é o segundo binding, `oidc_tokens`. Em vez de `fetch()`, ele oferece `getToken()`, que assina e devolve um JWT novo. Como isso coloca um JWT bruto na memória do Worker, o autor recomenda não adicionar `oidc_tokens` a todos os Workers de aplicação. Em vez disso, crie um Worker gateway com o binding e faça os outros Workers chamá-lo por meio de um Service binding. Os Workers de aplicação passam a ter a mesma fronteira não extraível do `federated_credentials`, para qualquer provedor, e só o gateway manipula o JWT e o access token.

> 🔎 Contexto adicional: Um Service binding permite que um Worker chame diretamente outro Worker da mesma conta, sem uma URL pública.

O exemplo trabalhado lê arquivos JSON de faturas do Azure Blob Storage sem armazenar segredos de cliente do Azure e sem expor tokens aos Workers chamadores.

### Configuração do Worker gateway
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
**O que isso faz:**
- `AZURE_TENANT_ID`, `AZURE_CLIENT_ID` e `AZURE_STORAGE_ACCOUNT` são bindings de texto simples, que são configuração, e não segredos.
- `AZURE_OIDC` é um binding `oidcToken` com a audiência do Entra `api://AzureADTokenExchange`; este é o token que será apresentado à Microsoft.
- `alg: "RS256"` é definido porque o Microsoft Entra ID exige assinaturas RSA, enquanto `oidc_tokens` usa `ES256` por padrão.
- `workersDev: false` remove a URL pública, de modo que o gateway só pode ser acessado por Workers da conta por meio de um Service binding.
- Após o deploy, a CLI imprime o emissor (`https://oidc.cloudflare.com/accounts/<ACCOUNT_ID>`) e o sujeito (`worker:<WORKER_ID>`), que são registrados como credencial de identidade federada no registro de aplicativo do Entra.

### O Worker gateway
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
**O que isso faz:**
- `getAzureStorageToken` chama `env.AZURE_OIDC.getToken()` para obter um JWT novo e o envia ao endpoint de token do Entra como `client_assertion` no fluxo client-credentials, de modo que nenhum segredo de cliente é necessário.
- O cache mantém o access token até um ponto de renovação. A margem é o menor valor entre cinco minutos e um terço do tempo de vida do token, de modo que tokens de curta duração são renovados proporcionalmente mais cedo.
- O handler `fetch` verifica protocolo, hostname, porta e userinfo em relação ao hostname da conta de armazenamento e devolve 403 para qualquer outro caso; o chamador não pode escolher o destino.
- O handler sobrescreve qualquer cabeçalho `Authorization` fornecido pelo chamador com o bearer token do próprio gateway e define `redirect: "manual"`, para que um redirecionamento do upstream não possa reenviar o token.
- Em uma resposta 401, a entrada de cache é removida, mas somente se tiver pelo menos 60 segundos de idade, o que evita descartar um token que acabou de ser emitido.

O autor resume que o gateway aplica a lista de permissões de hosts, sobrescreve a autorização do chamador, bloqueia redirecionamentos e remove tokens em respostas 401. Ele nunca devolve o binding `env.AZURE_OIDC` nem um token bruto ao chamador.

### Chamando o gateway a partir de um Worker de aplicação
A equipe de aplicação faz binding ao gateway como um binding de Worker:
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
**O que isso faz:**
- `bindings.worker` cria um Service binding chamado `AZURE_STORAGE` que aponta para o Worker gateway pelo nome.
- A configuração da aplicação não tem configurações da Azure nem binding OIDC, então a aplicação não consegue obter um token mesmo que quisesse.
- A URL pública do gateway está desativada, de modo que este Service binding é a única rota até ele.
- O binding é declarado da mesma forma que um binding `federated_credentials`, então as equipes usam um único modelo mental.

A aplicação então chama o gateway com um identificador validado:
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
**O que isso faz:**
- O parâmetro de query `id` é validado contra um padrão estrito de até 64 letras, dígitos, sublinhados e hífens antes de ser usado em uma URL, o que impede manipulação de caminho.
- A aplicação monta a URL completa do Blob Storage, que o gateway então verifica contra a sua lista de permissões.
- `env.AZURE_STORAGE.fetch` é usado no lugar de uma chamada direta à Azure, de modo que a aplicação nunca vê um token.
- O corpo da resposta é transmitido em stream, e o status e o tipo de conteúdo são copiados, com `application/octet-stream` como fallback.
- O autor afirma que as equipes de aplicação recebem um binding `fetch()` pronto para uso, com zero sobrecarga de rede entre Workers, e que a equipe de plataforma aplica em um único lugar a lista de permissões, a troca de tokens e o log de auditoria.

O autor acrescenta duas opções: restringir os chamadores a operações específicas expondo métodos por Workers RPC em vez de requisições HTTP, e restringir quem pode ver ou editar o gateway com controles de acesso no nível do Worker.

> 🔎 Contexto adicional: Workers RPC permite que um Worker chame métodos nomeados de outro Worker diretamente, de modo que os chamadores podem receber operações como "ler fatura" em vez de um cliente HTTP de uso geral.

### Por que federated_credentials e oidc_tokens são bindings separados com emissores separados
A Cloudflare implementa os dois bindings com emissores separados de propósito. `federated_credentials` expõe `fetch()` e assina tokens com `https://oidc.cloudflare.com/accounts/<ACCOUNT_ID>/federated`. `oidc_tokens` expõe `getToken()` e assina tokens com `https://oidc.cloudflare.com/accounts/<ACCOUNT_ID>`. Ambos os emissores publicam seu próprio documento `/.well-known/openid-configuration`, que aponta `jwks_uri` para o JWKS da conta.

O autor argumenta que essa separação é o que permite que uma trust policy de nuvem imponha a não extração. Na AWS, o operador registra apenas o emissor `/federated` e o referencia na trust policy do papel. Isso exige que `federated_credentials` seja usado e bloqueia a rota bruta de `oidc_tokens` para chamadas da AWS feitas por um Worker. A trust policy pode casar um único Worker pela claim `sub`, ou todos os Workers da conta, e os desenvolvedores que fazem deploy na conta nunca veem ou vazam o token OIDC nem as credenciais STS de curta duração.

> ❌ **Anti-padrão — Um emissor compartilhado para os dois bindings:** O papel da nuvem confia em um único emissor que ambos os bindings podem usar. **Por que as pessoas fazem isso:** uma única entrada de IdP é mais simples de configurar (🔎 contexto adicional; o artigo sugere esse compromisso). **Consequência:** nem mesmo um Worker de produção que usa `federated_credentials` fica protegido. Um atacante com um token de deploy comprometido pode adicionar um binding `oidc_tokens`, chamar `getToken()`, trocar o JWT por credenciais STS brutas e exfiltrá-las, contornando listas de permissões de hosts, bloqueios de redirecionamento e restrições de encadeamento de papéis. **Correção:** registrar na nuvem apenas o emissor `/federated`, para que tokens brutos sejam recusados.

### Teste em Worker Previews sem arriscar credenciais de produção
Ao iterar em uma branch, o autor não quer que o código de preview assuma papéis de IAM de produção. Os Worker Previews dão a cada branch um deploy isolado e semelhante à produção, sob o mesmo Worker, e ambos os bindings preservam essa fronteira na camada de identidade. Os Previews não herdam os bindings `federated_credentials` ou `oidc_tokens` de produção. Em `wrangler.jsonc`, os bindings de Preview são configurados em `previews.federated_credentials` ou `previews.oidc_tokens`. Em `cloudflare.config.ts`, `isPreview` seleciona o papel de staging para os Previews e o papel de produção nos demais casos:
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
**O que isso faz:**
- A configuração é uma função de `isPreview`, então um único arquivo descreve os dois ambientes.
- Os deploys de Preview apontam para `orders-worker-staging`, um papel separado com permissões separadas.
- A produção mantém o ARN do papel de produção, então um preview não consegue alcançá-la apenas pela configuração.
- As demais configurações, como região e provedor, são compartilhadas, de modo que os caminhos de staging e produção diferem apenas no papel.

Os deploys de Preview também recebem uma identidade distinta em cada JWT assinado. O `sub` passa a ser `worker:<WORKER_ID>:preview:<PREVIEW_ID>`, `execution` é definido como `"preview"`, e `preview_id` identifica o Preview. A trust policy do papel de produção deve usar `StringEquals` em `sub` com `worker:<WORKER_ID>`, o que exclui os tokens de Preview.

> ❌ **Anti-padrão — Previews compartilhando o papel de produção:** O código da branch executa com a confiança e as permissões do papel de produção. **Por que as pessoas fazem isso:** um único papel é mais simples de configurar (🔎 contexto adicional). **Consequência:** código de branch não revisado pode agir sobre recursos de produção. **Correção:** configurar os bindings de Preview separadamente e casar `sub` exatamente na trust policy de produção, para que tokens de Preview sejam rejeitados.

O artigo também anuncia o desenvolvimento local com bindings remotos. Depois que o Worker é implantado uma vez, o código local roda enquanto a Cloudflare assina tokens com o sujeito `worker:<WORKER_ID>:dev`. O desenvolvedor aponta o binding para um papel de teste que confia exatamente nesse sujeito e define `dev: { remote: true }` em `cloudflare.config.ts` ou `remote: true` em `wrangler.jsonc`. As políticas de Preview e de produção rejeitam esses tokens, e apenas a política de teste os aceita.

## Preparado para a transição pós-quântica
A Cloudflare acelerou seu plano de ser totalmente pós-quântica até o fim de 2027, no âmbito do Project Quantum Leap, incluindo suporte a JWT pós-quântico em suas interfaces até o fim do segundo trimestre de 2027. Hoje, os bindings OIDC assinam e publicam tokens com assinaturas clássicas `ES256` ou `RS256`. Se um computador quântico ou um avanço criptográfico comprometesse esses algoritmos, um atacante poderia forjar tokens válidos e assumir papéis na nuvem. O autor aponta para a migração para assinaturas pós-quânticas, como ML-DSA, descritas na RFC 9964.

O argumento do autor a favor dos bindings aqui é operacional: atualizar a identidade de workloads em uma frota normalmente significa mudar o código de assinatura, a gestão de chaves e as bibliotecas de autenticação em cada repositório. Com os bindings de credenciais federadas, a Cloudflare gerencia assinatura, rotação de chaves, publicação do JWKS e troca de tokens com provedores, então pode implantar assinatura pós-quântica sem mudanças no código das aplicações. O artigo é franco ao dizer que a Cloudflare ainda precisa adicionar emissão pós-quântica e descoberta de chaves ao OIDC dos Workers, e que os principais provedores de nuvem e de IA ainda não verificam tokens OIDC com ML-DSA.

## Primeiros passos
Os bindings `federated_credentials` e `oidc_tokens` estão em beta aberto. A documentação para desenvolvedores da Cloudflare inclui guias passo a passo para AWS IAM, Google Cloud, Anthropic e OpenAI, com exemplos de trust policy e configuração de SDK. O artigo termina perguntando quais provedores os leitores querem integrados em seguida e reafirma o objetivo de permitir que desenvolvedores substituam chaves de API estáticas.

## 🧠 Modelos mentais
### Capacidade, não credencial
**O modelo:** se um Worker nunca recebe uma credencial, ele não consegue vazar uma. Um binding é um handle que executa a ação em nome do Worker, então a pergunta muda de "como proteger esta chave?" para "este código precisa da chave?".
**Como aplicar:** ao desenhar uma chamada a um provedor externo, pergunte se o chamador precisa do segredo ou apenas da capacidade de fazer a chamada, e entregue apenas esta última.

### A trust policy como ponto de aplicação
**O modelo:** a trust policy do provedor de nuvem decide quais tipos de token podem agir. Registrar apenas um emissor significa que apenas um tipo de binding pode alcançar o recurso, então um token de deploy vazado não consegue migrar para um caminho de credencial mais poderoso.
**Como aplicar:** registre o emissor mais restrito de que você precisa e case o sujeito exatamente, para que um novo tipo de binding ou um preview não herde acesso silenciosamente.

### Worker gateway como ponto único de controle
**O modelo:** um Worker é dono da troca de tokens, da lista de permissões de hosts, da política de redirecionamento e do log de auditoria. Todos os demais alcançam o sistema externo por um binding para esse Worker, e ninguém mais detém o token.
**Como aplicar:** coloque a fronteira onde a equipe de plataforma pode alterá-la uma vez só, e exponha operações de domínio em vez de um cliente HTTP de uso geral quando o chamador não deveria ter alcance total.

## 🔑 Principais conclusões
- Um Worker que nunca recebe um token OIDC ou uma credencial de provedor não consegue vazá-los por logs, dependências ou injeção de prompt, que é a afirmação central do artigo.
- O binding `federated_credentials` oferece um `fetch()` que assina requisições à AWS com SigV4 e anexa tokens de provedores como Google, Anthropic e OpenAI, sem chaves estáticas no Worker.
- O runtime valida o destino, armazena em cache um JWT OIDC de cinco minutos, remove credenciais do chamador e bloqueia redirecionamentos antes de encaminhar cada requisição.
- Trust policies de nuvem fixadas no emissor `/federated` e no sujeito `worker:<WORKER_ID>` impõem a não extração, e rejeitam chamadas brutas de `oidc_tokens` e tokens de Preview.
- Para provedores não integrados, um único Worker gateway com `oidc_tokens` e um Service binding dá a todos os Workers de aplicação a mesma fronteira, enquanto o gateway aplica a lista de permissões e remove tokens em respostas 401.
- Previews precisam de bindings e papéis separados, porque não herdam a identidade de produção, e casar `sub` na política de produção exclui os tokens de Preview.

## 🏛️ Para o Kenji
*Esta é a sua interpretação, não a do autor.* A decisão aqui é sobre onde fica a custódia das credenciais: ela move o tratamento de tokens de cada equipe de aplicação para a plataforma, que é o tipo de controle que uma revisão de governança de arquitetura costuma exigir. A pergunta que isso levanta para o seu trabalho é quais das integrações que você revisa ainda mantêm chaves de provedor de longa duração ou tokens brutos no código, e se um binding gerenciado pela plataforma, ou um gateway único com lista de permissões aplicada, eliminaria essas credenciais sem atrasar as equipes que as usam.

## 📚 Plano de leitura
### Do artigo
- [You can't leak an OIDC token your Worker never sees: OIDC bindings for Workers](https://blog.cloudflare.com/oidc-workers-bindings/) — a fonte primária, com a configuração completa, a trust policy e o código do gateway. Os links inline do artigo não foram preservados no texto extraído, então os recursos que ele cita estão listados pelo nome abaixo.

### Para aprofundar
- Worker Previews (documentação da Cloudflare) — como os deploys de Preview são isolados dos bindings de produção.
- Documentação de credenciais federadas (Cloudflare) — guias passo a passo para AWS IAM, Google Cloud, Anthropic e OpenAI.
- Bindings remotos (Cloudflare) — como o desenvolvimento local assina tokens com um sujeito de teste.
- Workers RPC e Service bindings (Cloudflare) — como o padrão gateway expõe métodos a outros Workers.
- Credenciais de identidade federada do Microsoft Entra ID — como um registro de aplicativo do Entra confia em um emissor de token externo.
- Provedores de identidade OIDC do AWS IAM e STS AssumeRoleWithWebIdentity — a mecânica de trust policy por trás do exemplo da AWS.
- RFC 9964 (ML-DSA em JOSE e COSE, conforme citado pelo artigo) — a direção de assinaturas pós-quânticas descrita no artigo.
- Project Quantum Leap (Cloudflare) — o cronograma da empresa para a migração pós-quântica.

## 🔗 Conceitos
- [OpenID Connect](/pt-br/concepts/security/oidc.md)
- [OAuth 2.0](/pt-br/concepts/security/oauth2.md)
- [Identidade e gerenciamento de acesso (IAM)](/pt-br/concepts/security/identity-access-management.md)
- [Autenticação vs autorização](/pt-br/concepts/security/authentication-authorization.md)
- [Privilégio mínimo e defesa em profundidade](/pt-br/concepts/security/least-privilege.md)
- [Execução em sandbox](/pt-br/concepts/security/sandboxed-execution.md)
- [Ataque à cadeia de suprimentos](/pt-br/concepts/security/supply-chain-attack.md)
- [Injeção indireta de prompt](/pt-br/concepts/security/indirect-prompt-injection.md)
- [Serverless](/pt-br/concepts/cloud-infra/serverless.md)
- [Binding de capacidade](/pt-br/concepts/security/capability-binding.md)
- [Proxy de saída que injeta credenciais](/pt-br/concepts/security/credential-injecting-egress-proxy.md)
- [Governança de arquitetura](/pt-br/concepts/architecture/architecture-governance.md)
- [Agente de IA](/pt-br/concepts/ai-ml/ai-agent.md)
