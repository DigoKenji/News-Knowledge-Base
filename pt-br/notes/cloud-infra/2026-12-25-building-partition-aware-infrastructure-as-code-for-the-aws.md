---
type: Article Summary
title: Construindo infraestrutura como código ciente de partição para a AWS European Sovereign Cloud
description: Código de infraestrutura ciente de partição permite que uma única base de código CDK ou Terraform e um único pipeline façam deploy
  nas duas partições da AWS, sem ARNs fixos nem chaves de longa duração.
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
lang: pt-br
translation_of: /notes/cloud-infra/2026-12-25-building-partition-aware-infrastructure-as-code-for-the-aws.md
---

## 🎯 Tese central
Uma única base de código CDK ou Terraform e um único pipeline podem fazer deploy da mesma carga de trabalho nas Regiões comerciais da AWS e na AWS European Sovereign Cloud, desde que o código resolva valores específicos de partição no momento do deploy, decida a disponibilidade de serviços antes do deploy, dê a cada partição a sua própria identidade e promova artefatos por digest em uma única direção.

## 🧭 Por que o autor escreveu
Os autores partem de uma landing zone que já está ativa na AWS European Sovereign Cloud, com uma primeira carga de trabalho pronta para migrar. Código de infraestrutura escrito para a partição comercial falha na primeira execução ali. Se a tese estiver certa, adicionar a nova partição vira uma mudança de configuração, e não um fork da base de código.

## Introdução
> 🔎 Contexto adicionado: a abertura do artigo não tem título próprio, então ela é rotulada aqui para facilitar a navegação.

A abertura aponta três falhas que um pipeline só-comercial encontra no novo ambiente. O app do CDK sintetiza ARNs que começam com `arn:aws:`, o papel de deploy na conta central não consegue assumir um papel no novo ambiente, e a stack referencia uma imagem de contêiner em um registry do qual o novo ambiente não consegue fazer pull. Os autores atribuem as três a uma mesma causa. A AWS European Sovereign Cloud é uma partição separada, com ID de partição `aws-eusc`, Região `eusc-de-east-1` e endpoints sob `amazonaws.eu`. Ela tem contas próprias, uma organização própria no AWS Organizations, IAM próprio e cobrança própria. Código de infraestrutura que não é ciente de partição falha ali, mesmo que pressuponha a partição `aws` apenas de forma implícita.

O post descreve como construir uma única base de código CDK ou Terraform e um único pipeline que fazem deploy da mesma carga de trabalho nas duas partições, sem ARNs fixos nem chaves de acesso de longa duração. Ele apresenta quatro princípios com exemplos em CDK e Terraform. Também introduz o esc-preflight, uma ferramenta de linha de comando que escaneia um template do CloudFormation, um cloud assembly do CDK ou um plan do Terraform em relação às capacidades da AWS European Sovereign Cloud antes do deploy.

### Infraestrutura como código
> 🔎 Contexto adicionado: infraestrutura como código (IaC) significa descrever recursos de nuvem em arquivos versionados que um pipeline aplica, em vez de configurá-los à mão. Os arquivos só estão corretos para a conta e a Região em que são aplicados, então os valores que eles fixam viram propriedades de um único alvo.

O pipeline do artigo faz o deploy da carga de trabalho a partir de IaC. Cada app CDK ou configuração Terraform codifica premissas sobre a partição, como o prefixo do ARN ou o host do registry. Essas premissas são invisíveis na revisão de código e só falham quando o pipeline roda contra a segunda partição.

### AWS CDK
> 🔎 Contexto adicionado: o AWS Cloud Development Kit (CDK) escreve infraestrutura em uma linguagem de programação. Executar `cdk synth` transforma o app em um cloud assembly, que o artigo escaneia depois como um diretório `cdk.out`.

O app CDK do artigo é a origem da primeira falha, porque os ARNs gerados carregam o prefixo comercial. A correção é fazer o framework emitir valores neutros em relação à partição, e não editar a saída à mão. Seções posteriores mostram os helpers do CDK que fazem isso.

### Landing zone
> 🔎 Contexto adicionado: uma landing zone é o conjunto básico de contas, identidade e guardrails que é construído antes de as cargas de trabalho se mudarem para lá.

O artigo liga o termo à documentação da Landing Zone Accelerator na AWS. No enquadramento do artigo, a landing zone é o ponto de partida: ela já está ativa na nova partição, então o trabalho restante é o IaC e o pipeline da carga de trabalho.

### esc-preflight
O artigo apresenta o esc-preflight como uma CLI de código aberto. Ele escaneia um template do CloudFormation, um diretório `cdk.out` ou a saída de `terraform show -json`. Ele reporta cada partição literal, sufixo DNS, Região, Availability Zone, ID de conta e ID de recurso, como um AMI, uma subnet ou um ID de security group, encontrado nas propriedades e saídas dos recursos. Para cada achado, ele devolve uma substituição na linguagem da entrada. O scanner roda localmente, não faz chamadas a modelos de IA, lê apenas dados públicos via HTTPS e não envia nenhum do seu código ou templates. Para a mesma entrada e os mesmos dados upstream, ele produz o mesmo relatório.

## Mudanças em uma fronteira de partição
O artigo resume as diferenças que afetam o código de infraestrutura na Tabela 1.

### Partição
Uma partição é o agrupamento de nível mais alto das Regiões da AWS. Identidades, recursos e a maior parte das funcionalidades de serviço ficam dentro da sua partição. A partição comercial é `aws` e a AWS European Sovereign Cloud é `aws-eusc`, então prefixos de ARN, domínios de endpoint, endpoints de IAM e STS, assunção de papel e replicação do ECR diferem entre elas.

| Item | Regiões da AWS | AWS European Sovereign Cloud |
| --- | --- | --- |
| Partição | `aws` | `aws-eusc` |
| Prefixo de ARN | `arn:aws:` | `arn:aws-eusc:` |
| Domínio de endpoint | `amazonaws.com` | `amazonaws.eu` |
| Endpoint do IAM | global, `iam.amazonaws.com` | regional, `iam.eusc-de-east-1.amazonaws.eu` |
| Endpoints do STS | global e regional | regional, `sts.eusc-de-east-1.amazonaws.eu` |
| Assunção de papel com `sts:AssumeRole` | somente dentro da partição `aws` | somente dentro da partição `aws-eusc` |
| Replicação do ECR e pull-through cache | entre Regiões e contas dentro da partição | somente dentro da partição |

### Disponibilidade de serviços
A disponibilidade de serviços também pode diferir entre partições. A consequência apontada pelo artigo é que uma partição diferente deve ser tratada como um alvo de deploy que o sistema de CI/CD existente alcança de fora, por meio de uma identidade separada.

## Princípio 1: nunca escreva a partição
Todo `arn:aws:` ou `amazonaws.com` literal no seu código é um defeito que só aparece em uma segunda partição. O CloudFormation resolve a própria partição, e CDK e Terraform expõem a mesma informação para que o código nunca precise nomeá-la.

### Pseudo parâmetros do CloudFormation
> 🔎 Contexto adicionado: pseudo parâmetros são valores que o CloudFormation preenche no momento do deploy, e não valores que você escreve no template.

O artigo cita `AWS::Partition` e `AWS::URLSuffix` como os pseudo parâmetros que resolvem a partição e o sufixo DNS. CDK e Terraform usam esses valores por trás dos panos, então a fonte só precisa pedir o valor.

### Helpers do CDK cientes de partição
No CDK, `Aws.PARTITION` fornece a string da partição onde ela é necessária. `Stack.formatArn()` constrói ARNs, e `ManagedPolicy.fromAwsManagedPolicyName()` referencia políticas gerenciadas da AWS. Cada um deles emite um valor que o CloudFormation resolve no momento do deploy. Para políticas de confiança, `ServicePrincipal` renderiza o nome `<serviço>.amazonaws.com`, que a AWS European Sovereign Cloud também usa.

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

**O que isso faz:**
- `formatArn()` recebe serviço, recurso e nome do recurso, e deixa a partição para o CloudFormation, então a mesma linha funciona nas duas partições.
- O comentário declara o resultado: o valor resolve para `arn:aws:` ou `arn:aws-eusc:` dependendo do alvo do deploy.
- `ArnFormat.COLON_RESOURCE_NAME` fixa o formato de ARN que o segredo precisa, então só a partição varia.
- `fromAwsManagedPolicyName()` evita digitar o ARN da política gerenciada, que carrega a partição.

> ❌ **Anti-padrão — partição literal em ARNs:** escrever `arn:aws:` ou um host `amazonaws.com` no código. **Por que as pessoas fazem isso:** o artigo não dá um motivo; o literal funciona na partição comercial, então parece correto. **Consequência:** o defeito só aparece quando uma segunda partição recebe deploy. **Correção:** use `Aws.PARTITION`, `formatArn()` e `ServicePrincipal`, ou os data sources do Terraform abaixo.

### Data sources de partição do Terraform
No Terraform, o data source `aws_partition` retorna o ID da partição, o sufixo DNS e o prefixo DNS reverso para a Região que o provider aponta. O data source `aws_service_principal` retorna o nome do service principal para essa Região.

```hcl
data "aws_partition" "current" {}

data "aws_service_principal" "ecs_tasks" {
  service_name = "ecs-tasks"
}

locals {
  exec_policy_arn = "arn:${data.aws_partition.current.partition}:iam::aws:policy/service-role/AmazonECSTaskExecutionRolePolicy"
}
```

**O que isso faz:**
- `data "aws_partition" "current" {}` lê a partição da Região do provider, sem argumentos.
- `aws_service_principal` recebe um nome de serviço e retorna o principal para a Região atual, então a política de confiança não o fixa.
- O bloco `locals` constrói o ARN da política gerenciada a partir do valor da partição, e não de uma string literal `arn:aws:`.
- O resultado é uma única expressão que funciona nas duas partições.

### Escanear a saída, não só a fonte
Convenções se desgastam com o tempo, então o artigo diz para impô-las no CI. Um grep sobre o seu próprio código-fonte pega regressões de forma barata, mas deixa passar literais que não aparecem no seu código, como os vindos de bibliotecas de constructs e de módulos Terraform de terceiros. O artigo, portanto, verifica a saída sintetizada ou planejada.

```bash
AWS_REGION=eusc-de-east-1 cdk synth && esc-preflight scan
```

**O que isso faz:**
- `AWS_REGION=eusc-de-east-1` define a Região alvo para a síntese, então a saída é gerada para a AWS European Sovereign Cloud.
- `cdk synth` produz o cloud assembly que o scanner lê.
- O `&&` significa que o scan só roda se a síntese tiver sucesso.
- `esc-preflight scan` roda sobre a saída; o exemplo do artigo não passa caminho de entrada.

> ❌ **Anti-padrão — verificação apenas com grep:** depender de uma busca no código-fonte por literais de partição. **Por que as pessoas fazem isso:** o artigo não diz; o grep é barato e familiar. **Consequência:** literais vindos de construct libraries ou de módulos de terceiros passam despercebidos. **Correção:** escanear a saída sintetizada ou planejada com o esc-preflight.

## Princípio 2: decida a disponibilidade de serviços na síntese ou no plan
Como a disponibilidade difere, alguns recursos existem em apenas uma partição. O artigo diz para resolver essas diferenças na síntese ou no plan, e não quando o CloudFormation ou o Terraform aplicam a mudança. Quando o deploy falha em um recurso sem suporte, o pipeline já fez a maior parte do trabalho.

### Objeto de configuração do alvo
Cada alvo é modelado como um objeto de configuração que lista sua conta, sua Região e as funcionalidades que ele suporta. A stack lê o objeto e gera apenas os recursos que o alvo suporta.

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

**O que isso faz:**
- `name` é uma união de dois valores literais, então o compilador rejeita um terceiro alvo.
- `env` carrega a conta e a Região, que são os únicos valores que diferem no nível de deploy.
- `functionUrl` é uma feature flag por alvo, definida como `true` para o comercial e `false` para a AWS European Sovereign Cloud.
- As duas entradas mostram que a diferença é dado, e não uma segunda cópia da stack.

### Recursos condicionais: `if` simples em vez de `CfnCondition`
Na stack, um `if (config.functionUrl) { fn.addFunctionUrl({ authType: FunctionUrlAuthType.AWS_IAM }); }` simples decide se a function URL do Lambda existe. O outro alvo recebe um ponto de entrada diferente, por exemplo um Application Load Balancer com a função como alvo. No Terraform, as mesmas flags são passadas como variáveis e usadas com `count` ou `for_each`.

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

**O que isso faz:**
- `variable "enable_function_url"` é a flag por alvo, fornecida pela configuração de cada alvo.
- `count = var.enable_function_url ? 1 : 0` cria o recurso apenas para os alvos que o suportam.
- `authorization_type = "AWS_IAM"` define a autorização IAM explicitamente, então a function URL não fica aberta.
- O recurso fica ausente do plan do outro alvo, então os revisores veem exatamente o que cada alvo faz deploy.

> ❌ **Anti-padrão — condição do CloudFormation para diferenças entre alvos:** usar `CfnCondition` para alternar recursos por alvo. **Por que as pessoas fazem isso:** o artigo não diz; é um mecanismo embutido. **Consequência:** o recurso permanece no template para os dois alvos, então o template deixa de mostrar o que cada alvo faz deploy, e os revisores precisam avaliar as condições de cabeça. **Correção:** use `if` simples no CDK, ou `count` ou `for_each` no Terraform.

### Padrões de segurança explícitos
O artigo diz para definir padrões relevantes para segurança de forma explícita, em vez de confiar nos padrões da partição. Por exemplo, o S3 Block Public Access deve ser configurado em todo bucket nas duas partições. Com configurações explícitas, os templates dos dois alvos diferem apenas onde o objeto de configuração diz que devem diferir.

> ❌ **Anti-padrão — confiar nos padrões da partição:** deixar as configurações de segurança a cargo do que a partição oferecer. **Por que as pessoas fazem isso:** o artigo não diz; padrões não exigem código. **Consequência:** as duas partições podem se comportar de forma diferente sem nenhuma mudança visível no código. **Correção:** definir o valor explicitamente, como o S3 Block Public Access em todo bucket, nas duas partições.

### Derivando as feature flags de um scan
Não mantenha a lista de funcionalidades à mão. O método do artigo é escanear a saída sintetizada do alvo comercial atual com o esc-preflight. No Terraform, crie o plan contra `eusc-de-east-1`, porque um plan comercial já resolveu ARNs para `arn:aws:` e geraria falsos positivos. Cada diferença de serviço que o scan reportar vira uma flag no objeto de configuração.
O relatório também cita e linka o AWS European Sovereign Cloud User Guide, e mostra o estado no roadmap de cada serviço, como um trimestre planejado ou "not expanding" (sem expansão prevista).

Por padrão, o scanner roda em modo público e lê apenas dados públicos. Para verificações na sua própria conta, rode-o em modo live contra uma conta sua na AWS European Sovereign Cloud, com `esc-preflight scan --profile <esc-profile>` ou `--live` em um pipeline. O modo live adiciona verificações de Availability Zones, inferência de modelos do Amazon Bedrock, classes de instância de banco do Amazon RDS e propriedades de recursos. Ele também verifica o opt-in de Região, cotas, service control policies e parâmetros públicos do AWS SSM. Ele precisa apenas de acesso somente leitura de List, Describe e Get.

> ❌ **Anti-padrão — lista de funcionalidades mantida à mão:** manter a lista de funcionalidades suportadas nas notas do próprio time. **Por que as pessoas fazem isso:** o artigo não diz; uma lista é simples de começar. **Consequência:** a lista se afasta do que a partição de fato oferece. **Correção:** derivar as flags de um scan da saída.

## Princípio 3: um pipeline, duas identidades independentes
Cada partição tem seu próprio IAM, então uma credencial emitida em uma partição não é válida na outra. Um papel em uma conta `aws` não consegue chamar `sts:AssumeRole` em um papel de uma conta `aws-eusc`, e políticas de recurso não conseguem nomear principais da outra partição. O modelo hub-and-spoke comum, em que uma conta central de deploy assume papéis em contas de carga de trabalho, portanto para na fronteira da partição.

### Federação entre partições
> 🔎 Contexto adicionado: um JWT (JSON Web Token) é um token assinado que carrega claims sobre o seu portador. Aqui, a AWS assina o token, e a outra partição verifica a assinatura antes de emitir credenciais.

A federação de identidade de saída do IAM oferece suporte a acesso entre partições, incluindo a AWS European Sovereign Cloud. Uma carga de trabalho chama `sts:GetWebIdentityToken` na sua própria partição para obter um JWT de curta duração, e depois troca o token por credenciais temporárias na outra partição com `sts:AssumeRoleWithWebIdentity`. O artigo desaconselha usá-la para fazer deploy de uma conta comercial central na AWS European Sovereign Cloud, por dois motivos:

1. Iniciar o acesso entre partições a partir da partição mais restritiva em direção à menos restritiva. Um deploy a partir da partição comercial vai no sentido oposto.
2. Uma identidade separada por partição também mantém todas as contas da partição comercial fora da cadeia de confiança das suas contas na AWS European Sovereign Cloud.

A federação serve a uma carga de trabalho na AWS European Sovereign Cloud que precisa ler da partição comercial, como um job de promoção que puxa imagens do Amazon ECR. Ela fica desligada até ser habilitada na conta de origem. Depois de habilitada, uma resource control policy sobre a chave de condição `aws:FederatedProvider` pode restringir quais emissores na organização de destino podem federar para uma conta.

> ❌ **Anti-padrão — conta comercial central faz deploy na AWS European Sovereign Cloud por federação:** uma conta de deploy comercial federa para contas da ESC. **Por que as pessoas fazem isso:** o artigo não diz; reaproveita o modelo hub-and-spoke. **Consequência:** a partição comercial entra na cadeia de confiança das contas da ESC, e a requisição roda no sentido menos restritivo. **Correção:** dar ao pipeline uma identidade separada em cada partição.

### Identidade OIDC separada por partição
> 🔎 Contexto adicionado: OpenID Connect (OIDC) é uma camada de identidade sobre o OAuth 2.0. Aqui, o sistema de CI emite um token que o provedor de nuvem verifica antes de emitir credenciais.

A alternativa do artigo é dar ao pipeline uma identidade separada em cada partição. Com GitHub Actions ou GitLab CI, crie um provedor de identidade OIDC do IAM para o sistema de CI em cada partição, e um papel de deploy por partição que confie nele. Cada job de deploy solicita um token OIDC de curta duração ao sistema de CI e o troca por credenciais temporárias na sua própria partição. O sistema de CI não armazena chaves de acesso do IAM, e nenhum papel em uma partição depende de uma identidade na outra.

### Onde o pipeline roda
O artigo diz para decidir primeiro onde o próprio pipeline roda. Se as cargas de trabalho na AWS European Sovereign Cloud precisam continuar fazendo deploy quando a partição comercial estiver inacessível, rode o pipeline, ou um pipeline de standby que possa assumir, dentro da AWS European Sovereign Cloud.

A residência de dados também determina onde o job de deploy da AWS European Sovereign Cloud roda. Runners hospedados pelo GitHub ou pelo GitLab rodam em infraestrutura que eles operam, fora da AWS European Sovereign Cloud. Para esse job, o artigo recomenda runners self-hosted dentro da partição, por exemplo no Amazon EC2 ou no Amazon ECS. Se o sistema de CI inteiro precisar permanecer ali, rode o GitHub Enterprise Server ou uma instância self-managed do GitLab na partição.

> ❌ **Anti-padrão — runners hospedados para o job da partição:** rodar o deploy da AWS European Sovereign Cloud em runners que o GitHub ou o GitLab operam. **Por que as pessoas fazem isso:** o artigo não diz; runners hospedados não exigem configuração. **Consequência:** o job roda fora da partição, o que conflita com a residência de dados. **Correção:** rodar runners self-hosted dentro da AWS European Sovereign Cloud.

### IAM Roles Anywhere
Para agentes de build fora da AWS que não conseguem usar OIDC, o [IAM Roles Anywhere](https://aws.amazon.com/iam/roles-anywhere/) está disponível na AWS European Sovereign Cloud. Ele emite credenciais temporárias com base em certificados X.509 da sua própria autoridade certificadora.
> 🔎 Contexto adicionado: um certificado X.509 é um formato padrão para certificado de chave pública; aqui, a sua própria autoridade certificadora o assina.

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

**O que isso faz:**
- `id-token: write` permite que o job solicite o token OIDC que a nuvem confia, sem chaves armazenadas.
- `contents: read` limita o token do job a ler o repositório.
- `runs-on: [self-hosted, esc]` fixa o job em runners dentro da partição.
- `role-to-assume` recebe o papel de deploy próprio da partição a partir de uma variável, e `aws-region: eusc-de-east-1` define a Região alvo.

O job comercial tem a mesma estrutura, com o próprio papel e a própria Região. Mantenha os recursos necessários para um deploy em cada partição também, para que um deploy em uma partição nunca dependa da outra. Execute `cdk bootstrap` em cada conta alvo.

### State do Terraform separado por partição
No Terraform, dê a cada partição o seu próprio root module e o seu próprio bucket de state no Amazon S3 naquela partição, com locking nativo do S3 via `use_lockfile`.

> ❌ **Anti-padrão — um único state para as duas partições:** um único state do Terraform que abrange as duas partições. **Por que as pessoas fazem isso:** o artigo não diz; um único state é o layout padrão. **Consequência:** um processo precisa de credenciais para as duas partições, e os domínios de falha ficam acoplados. **Correção:** um root module e um bucket de state por partição.

### Gate de scan no job de deploy
Cada job de deploy escaneia o seu próprio alvo antes de fazer o deploy. O job da AWS European Sovereign Cloud já tem credenciais para a conta alvo, então pode rodar o esc-preflight em modo live sem custo extra de configuração. O papel de deploy precisa de acesso de leitura para o scan, e o repositório do esc-preflight contém uma política mínima somente leitura. Um plan guarda valores resolvidos, então o scan precisa ler um plan criado contra `eusc-de-east-1`.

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

**O que isso faz:**
- O plan é gravado em `tfplan` e depois convertido em JSON com `show -json`, que é a entrada que o scanner lê.
- `--live` faz o scan ler a conta alvo diretamente, usando as credenciais que o job já tem.
- `--fail-on blocker,hazard` faz o job falhar nos achados listados abaixo.
- `--out esc-report.json` grava um relatório JSON, que o próximo passo envia como artefato.

Com `--fail-on blocker,hazard`, o job sai com código 2 quando o scan encontra qualquer um dos itens a seguir:

> 📋 **Checklist — achados que fazem o job falhar**
> - [ ] Um valor fixo, como `arn:aws:`, um literal de ambiente ou uma dependência de um recurso em outra partição.
> - [ ] Um recurso que a AWS European Sovereign Cloud não oferece.
> - [ ] Um valor ou propriedade que a Região não oferece.
> - [ ] Uma funcionalidade que o AWS European Sovereign Cloud User Guide documenta como indisponível.
> - [ ] No modo live, uma verificação de conta que falhou.

Achados contestados, achados que o scan não consegue avaliar e conflitos com o guia não fazem o job falhar. `--fail-on disputed` faz esses também falharem. O relatório JSON permanece com o build como evidência do que o scan verificou e de quais versões de dados usou.

## Princípio 4: promova imagens por digest, em uma única direção
A replicação do ECR e o pull-through cache funcionam apenas dentro de uma partição. Uma imagem construída e publicada em uma Região comercial não chega à AWS European Sovereign Cloud a menos que o pipeline a copie. O artigo copia por digest, não por tag. Um digest identifica exatamente os bytes que foram testados, e copiar a manifest list por digest preserva todas as arquiteturas de uma imagem multi-arquitetura. Ferramentas como crane e regctl copiam manifests e layers entre registries sem um daemon Docker local.

### Digests e endereçamento por conteúdo
> 🔎 Contexto adicionado: um digest é um hash dos bytes de uma imagem, então o mesmo digest sempre significa o mesmo conteúdo. O endereçamento por conteúdo nomeia os dados por esse hash, e não por um rótulo mutável.

Uma tag como um SHA do Git pode ser movida para apontar para outros bytes, então copiar por tag pode mudar silenciosamente o que é implantado. A verificação do artigo deixa isso explícito: depois da cópia, o digest do destino precisa ser igual ao digest da origem.

> ❌ **Anti-padrão — copiar por tag:** promover uma imagem pelo nome da sua tag. **Por que as pessoas fazem isso:** o artigo não diz; tags são o que as pessoas leem. **Consequência:** os bytes copiados podem não ser os bytes que foram testados. **Correção:** copiar por digest e verificar se o digest do destino é igual.

### Papel de pull com privilégio mínimo
O job de promoção roda no runner self-hosted da AWS European Sovereign Cloud e precisa de acesso de leitura ao Amazon ECR na partição comercial. Ele usa federação de saída em vez de chaves de acesso armazenadas. O job chama `sts:GetWebIdentityToken` na AWS European Sovereign Cloud e troca o JWT por credenciais temporárias de um papel somente de pull na partição comercial. A requisição começa na partição mais restritiva e lê da menos restritiva, que é a direção recomendada.

A configuração tem duas partes. Na conta da AWS European Sovereign Cloud, execute `aws iam enable-outbound-web-identity-federation` uma vez e anote a URL do emissor na saída. Permita que o papel de promoção chame `sts:GetWebIdentityToken` apenas para a sua audience e por no máximo 300 segundos. Na conta comercial, registre essa URL do emissor como provedor de identidade OIDC do IAM com a mesma audience. Crie um papel de pull cuja política de confiança verifique quatro claims do token: `sub` (o ARN do papel de promoção), `aud`, `source_region` (`eusc-de-east-1`) e `org_id`. As chaves de condição usam o host do emissor como prefixo, como `<issuer-host>:sub`. Conceda ao papel de pull `ecr:GetAuthorizationToken`, e conceda `ecr:BatchGetImage` e `ecr:GetDownloadUrlForLayer` apenas no repositório de origem. O AWS CloudTrail registra os dois lados da troca com o mesmo `webIdentityTokenId`, então cada pull pode ser rastreado até o job de promoção que o solicitou.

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

**O que isso faz:**
- O passo 1 obtém um JWT do STS da própria partição, limitado a 300 segundos e à audience `ecr-promotion`.
- O passo 2 troca esse JWT por credenciais somente de pull na partição comercial, então nenhuma chave de longa duração é armazenada.
- O passo 3 faz login nos dois registries, cada um com credenciais válidas para a partição daquele registry.
- O passo 4 copia por digest e falha o job se o digest do destino for diferente do digest da origem, o que comprova que os bytes não mudaram.

### Reassinatura na partição de destino
Assinaturas e criptografia não são transportadas, porque chaves e trust stores são recursos da partição. Durante a promoção, verifique a assinatura da origem e depois assine a imagem novamente na AWS European Sovereign Cloud. O artigo oferece duas formas: AWS Signer e Notation, ou cosign com uma chave do AWS Key Management Service (AWS KMS) naquela partição.
> 🔎 Contexto adicionado: um SBOM (software bill of materials) lista os componentes dentro de uma imagem, e a proveniência registra como ela foi construída.

O AWS Signer usa um certificado raiz específico da partição. Por isso, os verificadores precisam desse certificado raiz e de uma trust policy do Notation que defina `signingAuthority` como `aws-eusc-signer-ts`. O repositório de destino deve ser criptografado com uma chave KMS da mesma partição, e as atestações de SBOM e de proveniência devem ser copiadas junto com a imagem. O controle de admissão então verifica apenas contra chaves locais, de modo que, em tempo de execução, nada na AWS European Sovereign Cloud depende de chaves, registries ou identidades da partição comercial.

> ❌ **Anti-padrão — presumir que as assinaturas são transportadas:** copiar uma imagem e confiar na sua assinatura original na nova partição. **Por que as pessoas fazem isso:** o artigo não diz; os bytes da imagem são idênticos depois de uma cópia por digest. **Consequência:** os verificadores na partição de destino não têm a chave nem o certificado raiz de que precisam. **Correção:** verificar na origem e depois reassinar com uma chave e um certificado raiz da partição de destino.

### Promoção em uma direção
Promova em uma única direção, da partição comercial para a AWS European Sovereign Cloud, como um gate explícito do pipeline, e não deixe nada fluir de volta. Três controles impõem essa direção.

> 📋 **Checklist — controles de promoção em uma direção**
> - [ ] O papel de pull lê um repositório.
> - [ ] Nenhum papel na partição de destino confia em uma identidade comercial.
> - [ ] Uma resource control policy na organização comercial usa a chave de condição `aws:FederatedProvider` para negar `sts:AssumeRoleWithWebIdentity` para todo emissor de federação de saída, exceto a sua própria conta na AWS European Sovereign Cloud.

A promoção em uma direção cobre a operação normal. Se a AWS European Sovereign Cloud precisar operar por conta própria, por exemplo quando a partição comercial está inacessível, faça o build e o deploy ali diretamente com o pipeline do Princípio 3. Quando a conexão voltar, faça merge dessas mudanças de volta no repositório de origem, e não como imagens. A próxima promoção a partir da partição comercial então as inclui, e as duas partições não divergem.

> ❌ **Anti-padrão — divergência de partição:** rodar a partição de destino separadamente e enviar as suas mudanças de volta como imagens. **Por que as pessoas fazem isso:** o artigo não diz; imagens são a unidade que é promovida. **Consequência:** as duas partições divergem, porque a próxima promoção não inclui as mudanças. **Correção:** fazer merge das mudanças no repositório de origem para que a próxima promoção as inclua.

### Assets de imagem do CDK
Quando o `cdk deploy` roda com credenciais da conta alvo, o `cdk-assets` publica os assets de imagem Docker, incluindo os de funções Lambda baseadas em imagem de contêiner, no repositório de bootstrap daquela conta. Cada job de deploy, portanto, publica os próprios assets, seguindo a mesma regra das imagens promovidas.

## Adaptando uma base de código existente
A maioria das equipes parte de um código que já roda em uma Região comercial, então o artigo começa com um scan do esc-preflight. Sua saída vem do esc-preflight 0.3.1 em modo público, executado contra um template do CloudFormation da carga de trabalho de exemplo como uma equipe poderia escrevê-lo para `eu-central-1`. O template tem ARNs fixos, uma URI de imagem do ECR, uma function URL do Lambda, rastreamento ativo do AWS X-Ray e uma API GraphQL do AWS AppSync.

[Figura 1: varredura do esc-preflight 0.3.1 do template de exemplo para eusc-de-east-1](https://d2908q01vomqb2.cloudfront.net/fc074d501302eb2b93e2554793fcaf50b3bf7291/2026/12/21/ARCHBLOG-1777-1.png) reporta achados para 9 de 11 recursos antes do deploy.

### Três níveis de mudanças obrigatórias
Cada entrada da lista `required_changes` do relatório tem um de três níveis, e cada nível mostra quem decide.

- **fix:** aplique a mudança conforme indicada. O valor permanece o mesmo na Região em que você faz deploy hoje. No exemplo, três literais `arn:aws:` viram a partição, e o `amazonaws.com` na URI da imagem vira o sufixo de URL.
- **propose:** uma mudança documentada com uma pré-condição e uma consequência declaradas, que você aceita ou recusa. No exemplo, o scanner propõe a Região de deploy no lugar de `eu-central-1` em uma variável de ambiente do Lambda, e a Região e a conta de deploy no lugar dos valores literais na URI da imagem do ECR.
- **flag:** uma decisão que o código não consegue tomar por você. No exemplo, a API do AWS AppSync, a function URL do Lambda, o X-Ray tracing e o principal da política de chave são sinalizados na data do scan. O principal é uma conta da partição comercial, então você precisa escolher qual identidade na AWS European Sovereign Cloud o substitui. Essas flags viram entradas no objeto de configuração do Princípio 2.

Para serviços que o scanner marca como "not expanding" (sem expansão prevista), planeje uma substituição duradoura em vez de esperar. Quando uma está documentada, o relatório cita uma mitigação conhecida, como outro serviço da AWS.

Aplique as correções, decida as propostas, sintetize ou planeje de novo, e escaneie de novo até que sobrem apenas as flags. Uma URI de imagem corrigida ainda aponta para o registry comercial, então o Princípio 4 se aplica: o destino precisa da sua própria cópia da imagem de contêiner. O repositório do scanner inclui uma skill de agente de IA no formato Agent Skills que executa esse loop com um agente de programação. A skill edita a fonte, e não a saída sintetizada, pergunta antes de cada proposta, grava as flags em um registro `PREFLIGHT-GAPS.md` para o responsável, e nunca faz deploy nem commit.

## Conclusão
Código de infraestrutura ciente de partição custa pouco quando adotado cedo e mais quando é adaptado depois. A maior parte do esforço se resume a quatro princípios: resolver a partição em vez de escrevê-la, decidir a disponibilidade de serviços antes do deploy, dar ao pipeline uma identidade independente em cada partição e promover artefatos por digest em uma única direção. Um scan com o esc-preflight em todo run do pipeline verifica os dois primeiros princípios a cada mudança. Com isso no lugar, adicionar a AWS European Sovereign Cloud como alvo vira uma mudança de configuração, e não um fork da base de código.

## 🧠 Modelos mentais
### Resolver, não escrever
**O modelo:** valores que diferem por partição devem ser resolvidos pelas ferramentas no momento do deploy, para que o código declare a intenção e não a partição.
**Como aplicar:** use pseudo parâmetros, `Aws.PARTITION`, `formatArn()` e o data source `aws_partition`, depois escaneie a saída em busca de literais que restarem.

### Decidir na síntese ou no plan
**O modelo:** as diferenças de disponibilidade devem ser resolvidas antes que o pipeline toque no alvo, para que uma incompatibilidade falhe enquanto o pipeline ainda é barato de parar.
**Como aplicar:** mantenha um objeto de configuração por alvo, derive as suas flags de um scan da saída e planeje para `eusc-de-east-1` ao escanear Terraform.

### Uma identidade por partição, uma direção de promoção
**O modelo:** a confiança não atravessa a fronteira da partição, e o acesso entre partições parte da partição mais restritiva em direção à menos restritiva.
**Como aplicar:** dê a cada partição a sua própria identidade OIDC e papel de deploy, promova imagens com um papel somente de pull e negue a federação reversa com uma resource control policy.

## 🔑 Principais conclusões
- A AWS European Sovereign Cloud é uma partição separada (`aws-eusc`, `eusc-de-east-1`, `amazonaws.eu`) com contas, Organizations, IAM e cobrança próprios, então IaC só-comercial falha ali.
- Strings de partição literais são defeitos que só aparecem em uma segunda partição; o artigo as resolve com pseudo parâmetros e os helpers do CDK e do Terraform, e verifica a saída sintetizada ou planejada, não apenas a fonte.
- A disponibilidade de serviços é decidida na síntese ou no plan escaneando a saída com o esc-preflight, e cada diferença vira uma flag em um objeto de configuração por alvo.
- Fazer deploy da partição comercial para a AWS European Sovereign Cloud usa uma identidade OIDC e um papel de deploy separados por partição, e não federação entre partições, que o artigo reserva para a direção oposta.
- Imagens são promovidas por digest com um papel somente de pull, reassinadas na partição de destino e criptografadas com uma chave KMS local à partição, porque assinaturas e criptografia não são transportadas.
- A promoção acontece em uma direção, imposta por um papel de pull de um único repositório, nenhuma confiança comercial na partição de destino e uma resource control policy sobre `aws:FederatedProvider`.
- A adaptação começa com um scan: as correções são aplicadas, as propostas são decididas, e o que sobra vira flags que alguém precisa assumir.

## 🏛️ Para o Kenji
**Interpretação, não do autor:** o mesmo padrão se aplica a qualquer arquitetura em que um ambiente soberano ou isolado precisa receber artefatos de um ambiente comercial, como quando ferramentas de governança de IA e artefatos de modelos podem ser promovidos. As perguntas úteis são o modelo de identidade da fronteira e a sua regra de uma única direção. Uma pergunta que isso levanta para o seu próprio parque: quais das suas arquiteturas atuais assumem que uma identidade e um registry de artefatos abrangem todos os ambientes, e o que quebra primeiro se uma segunda partição virar um requisito?

## 📚 Plano de leitura
### Do artigo
- [Simplifique o acesso entre partições com a federação de identidade de saída do AWS IAM](https://aws.amazon.com/blogs/security/simplify-cross-partition-access-with-aws-iam-outbound-identity-federation/) — o mecanismo de federação do qual o job de promoção depende.
- [esc-preflight](https://github.com/aws-samples/sample-esc-preflight) — o scanner de código aberto para rodar no seu próprio pipeline.
- [IAM Roles Anywhere](https://aws.amazon.com/iam/roles-anywhere/) — credenciais temporárias para agentes de build fora da AWS que não conseguem usar OIDC.
- [AWS Signer e Notation](https://docs.aws.eu/esc/latest/userguide/signer.html) — como reassinar imagens na partição de destino.
- [crane](https://github.com/google/go-containerregistry/tree/main/cmd/crane) — copia manifests e layers entre registries sem um daemon Docker.
- [landing zone](https://docs.aws.amazon.com/solutions/landing-zone-accelerator-on-aws/) — a base que o artigo assume já estar ativa.
- [Arquitetando uma landing zone segura na AWS European Sovereign Cloud](https://aws.amazon.com/blogs/security/architecting-a-secure-landing-zone-in-the-aws-european-sovereign-cloud/) — o desenho de segurança da landing zone da qual o artigo parte.
- [padrões de conectividade entre a AWS European Sovereign Cloud e a partição comercial da AWS](https://builder.aws.com/content/39IQ7P5k9lFISRIcglYzdSbSHJU/connectivity-patterns-between-aws-european-sovereign-cloud-and-aws-commercial-partition) — como as cargas de trabalho alcançam a fronteira entre partições.

### Para ir além
- Conectividade entre partições — como os caminhos de rede entre partições são projetados e protegidos.
- Atestações da cadeia de suprimentos — assinatura, SBOMs e proveniência para imagens que se movem entre registries.
- Policy as code para guardrails de nuvem — usar resource control policies e gates de pipeline para impor fronteiras.

## 🔗 Conceitos
- [Infraestrutura como código](/pt-br/concepts/cloud-infra/infrastructure-as-code.md)
- [Integração contínua e entrega contínua (CI/CD)](/pt-br/concepts/software-engineering/ci-cd.md)
- [Gerenciamento de identidade e acesso (IAM)](/pt-br/concepts/security/identity-access-management.md)
- [OpenID Connect](/pt-br/concepts/security/oidc.md)
- [Privilégio mínimo e defesa em profundidade](/pt-br/concepts/security/least-privilege.md)
- [Policy as code](/pt-br/concepts/cloud-infra/policy-as-code.md)
- [Armazenamento endereçado por conteúdo](/pt-br/concepts/data/content-addressed-storage.md)
- [Falha correlacionada](/pt-br/concepts/backend-systems/correlated-failure.md)
- [Criptografia](/pt-br/concepts/security/encryption.md)
- [Agente de IA](/pt-br/concepts/ai-ml/ai-agent.md)
- [OAuth 2.0](/pt-br/concepts/security/oauth2.md)
