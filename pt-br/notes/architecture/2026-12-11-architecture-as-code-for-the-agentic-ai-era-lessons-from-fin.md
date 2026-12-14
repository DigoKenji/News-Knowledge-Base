---
type: Article Summary
title: 'Arquitetura como código para a era da IA agêntica: lições do FINOS CALM'
description: Diagramas de arquitetura ficam desatualizados, então o CALM trata a arquitetura como JSON validado no CI, permitindo que agentes de código e revisores verifiquem mudanças contra controles.
resource: https://www.infoq.com/articles/architecture-as-code-finos-calm/
tags:
- architecture
- architecture-diagrams
- adr
- software-architecture
- design-pattern
- ai-agent
- context-engineering
- agent-harness
- model-context-protocol
- ci-cd
- human-in-the-loop
- infrastructure-as-code
- architecture-as-code
- policy-as-code
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-11T06:47:00-03:00'
sources:
- resource: https://www.infoq.com/articles/architecture-as-code-finos-calm/
  title: 'Architecture as Code for the Agentic AI Era: Lessons from FINOS CALM'
  author: Akshar Prabhu Desai
status: stable
source_url: https://www.infoq.com/articles/architecture-as-code-finos-calm/
source: InfoQ
source_type: blog
published: '2026-12-11'
domain: architecture
subdomain: architecture-governance
concepts:
- architecture-diagrams
- adr
- software-architecture
- design-pattern
- ai-agent
- context-engineering
- agent-harness
- model-context-protocol
- ci-cd
- human-in-the-loop
- infrastructure-as-code
- architecture-as-code
- policy-as-code
- caching
- encryption
- security-controls
selected_by: architecture-lane
content: open
complete: 'yes'
foundation_candidates:
- architecture governance
- architecture as code
- security control
lang: pt-br
translation_of: /notes/architecture/2026-12-11-architecture-as-code-for-the-agentic-ai-era-lessons-from-fin.md
notion_url: https://app.notion.com/p/433baf74172d8171a154d15c31c57c8c
---

## 🎯 Tese central
Arquitetura escrita como código versionado e validado por máquina (aqui, o JSON do FINOS CALM verificado por `calm validate`) pode impor padrões organizacionais e controles de segurança que diagramas desenhados à mão não conseguem, e oferece tanto aos revisores humanos quanto aos agentes de código de IA um mapa preciso das fronteiras do sistema.

## 🧭 Por que o autor escreveu o artigo
Empresas reguladas aprovam novos serviços por meio de diagramas que começam a ficar desatualizados logo após a implantação, e agentes de código com IA agora escrevem serviços mais rápido do que os revisores conseguem auditar o impacto arquitetural deles. Se a arquitetura é código que um pipeline pode verificar, a revisão deixa de ser uma reunião posterior aos fatos e passa a ser um portão automatizado que roda antes de a pull request ser aberta.

## Principais conclusões (conforme o artigo)
O artigo abre com cinco pontos de resumo:
- Diagramas de arquitetura desenhados à mão saem de sincronia com a produção quase imediatamente, deixando engenheiros humanos e agentes de código sem um mapa confiável das fronteiras do sistema.
- O FINOS Common Architecture Language Model (CALM) usa JSON Schema e linting com Spectral para transformar arquiteturas, padrões organizacionais e controles de segurança em código versionado e verificável por máquina.
- Escalar a Architecture as Code em uma empresa exige convenções consistentes de repositório e resolução de referências entre documentos, para que documentos separados de controle, plataforma e serviço sejam validados da mesma forma em fluxos Git locais e em registros centrais.
- O CALM não substitui catálogos de serviços como o Backstage nem ferramentas C4 como o Structurizr. Ele acrescenta herança de padrões em JSON Schema e validação de controles imposta por máquina no CI/CD.
- Em fluxos agênticos, modelos de arquitetura legíveis por máquina dão contexto a agentes de código usando muito menos tokens do que a leitura de código-fonte bruto, detectam violações de fronteiras e controles pela CLI antes de a pull request ser aberta, e oferecem aos revisores um diff compacto e auditável.

## Por que os diagramas se degradam, especialmente quando agentes de IA escrevem o código
A seção parte de uma rotina de empresas reguladas: antes que uma equipe implante um motor de pagamentos, um fluxo de onboarding de clientes ou um serviço de risco, arquitetos desenham caixas e setas para que revisores de cibersegurança, responsáveis pela privacidade de dados e comitês de revisão de arquitetura possam verificar se os dados sensíveis são criptografados e se os serviços de plataforma aprovados estão sendo usados. Em seguida, o argumento percorre as quatro formas como isso se degrada.

### Diagramas de arquitetura como fonte da verdade
O autor diz que o diagrama "começa a apodrecer no dia seguinte à aprovação". Depois que um sistema roda em produção, engenheiros acrescentam camadas de cache, conectam novos serviços downstream ou trocam fluxos de autenticação no código-fonte e nos templates de infraestrutura, enquanto o desenho aprovado permanece inalterado em uma wiki. Em poucos meses, um novo membro da equipe, um engenheiro de plantão durante uma interrupção ou um auditor regulatório precisa ignorar os diagramas e fazer engenharia reversa do sistema a partir do código, do histórico de commits e da memória institucional.

> ❌ **Anti-pattern — Diagrama como fonte da verdade:** Tratar um desenho aprovado como a descrição do sistema em execução e atualizá-lo à mão, se é que é atualizado. **Por que as pessoas fazem isso:** Diagramas são rápidos de desenhar, fáceis de revisar em uma reunião e familiares para os conselhos de governança. **Consequência:** O desenho e a produção divergem em poucos meses, e todo leitor posterior precisa reconstruir a arquitetura real a partir do código. **Correção:** Tornar a arquitetura um arquivo versionado que fica junto do código e é validado a cada mudança.

### Pipelines de build não conseguem validar uma imagem
O segundo ponto do autor é que "um pipeline de build não consegue validar uma imagem". Uma ferramenta de desenho não consegue dizer se uma seta entre um gateway e um banco de dados é uma conexão não criptografada que transporta dados de clientes ou uma conexão TLS 1.3 com autenticação mútua que atende à política do banco. A seta não tem um significado verificável por máquina, por isso a verificação da política depende de uma pessoa interpretá-la corretamente.

### Agentes de código com IA e sua visão limitada
Agentes de código conseguem montar o esqueleto de um microsserviço, configurar um banco de dados ou adicionar chamadas entre serviços em minutos. Porém, a visão deles sobre a empresa se limita à janela de contexto e ao repositório aberto à frente. O autor diz que eles "otimizam localmente", duplicando serviços existentes ou introduzindo conexões não aprovadas, e produzem pull requests de milhares de linhas que revisores humanos têm dificuldade em auditar quanto ao impacto arquitetural.

> ❌ **Anti-pattern — Otimização local por agentes:** Um agente adiciona um serviço ou uma conexão que está correta para o seu repositório, mas quebra uma fronteira corporativa ou duplica um serviço existente. **Por que as pessoas fazem isso:** O agente vê apenas o código e o contexto que lhe foram dados, e a tarefa pede um resultado funcionando. **Consequência:** Serviços duplicados, conexões não aprovadas e pull requests muito grandes e difíceis de revisar. **Correção:** Dar ao agente o modelo de arquitetura como contexto e tornar a validação parte do ciclo dele.

### CALM e seu contexto de governança
A seção fecha situando o CALM no contexto. Ele é hospedado pela Fintech Open Source Foundation (FINOS), o guarda-chuva de serviços financeiros da Linux Foundation, cujos padrões são desenvolvidos em conjunto por bancos, reguladores e empresas de tecnologia sob governança neutra de propriedade intelectual. O CALM atende a essa lacuna ao "tratar a arquitetura de software como código verificável por máquina".

## Como o CALM modela e valida a arquitetura
O movimento central do artigo é substituir o desenho por um documento estruturado. O CALM define uma arquitetura como JSON verificado contra o JSON Schema (Draft 2020-12) e contra regras semânticas de lint escritas para o Spectral.

### Arquitetura como código
Arquitetura como código significa que a descrição da arquitetura é um arquivo de texto mantido no Git junto ao código da aplicação, revisado em pull requests e validado por ferramentas. A frase do artigo é "em vez de tratar um desenho como fonte da verdade". Portanto, o modelo não é uma imagem do sistema; é uma entrada que testes e portões podem ler. As mudanças na arquitetura aparecem como diffs comuns, com histórico e um responsável.

### CALM (FINOS Common Architecture Language Model)
O CALM é a especificação e o conjunto de ferramentas de código aberto que implementam essa ideia. Um documento de arquitetura CALM modela cinco elementos centrais: nós, relacionamentos, fluxos, controles e metadados/ADRs. Nós são serviços, bancos de dados, atores e redes, junto com suas interfaces expostas. Relacionamentos são conexões explícitas, como `connects`, `interacts`, `deployed-in` e `composed-of`. Fluxos são sequências ordenadas de transições de negócio ao longo de relacionamentos. Controles são requisitos de segurança e de conformidade vinculados à arquitetura como um todo ou a nós individuais.

### Nós, relacionamentos, fluxos, controles e ADRs
Os cinco elementos dão uma forma legível por máquina àquilo que um diagrama apenas mostra. Nós e suas interfaces descrevem o que existe e onde escuta. Relacionamentos descrevem como os componentes se comunicam, e o tipo de relacionamento, como `connects`, indica se um vínculo é uma chamada de rede, uma implantação ou uma composição. Fluxos acrescentam a ordem de negócio desses vínculos, e controles associam o requisito de conformidade ao ponto em que ele se aplica. Metadados e ADRs registram por que a estrutura é como é, o que o artigo lista como o quinto elemento.

### Meta-schema, Pattern, Architecture e a CLI
Para escalar a governança, o CALM separa três níveis. A tabela do artigo é reproduzida aqui.

| Conceito no CALM | O que é | Analogia |
|---|---|---|
| CALM Meta-Schema | As regras centrais de JSON Schema que definem como são um nó, um relacionamento, um fluxo, uma interface e um controle | A gramática de uma linguagem de programação |
| Pattern ( .pattern.json) | Um JSON Schema mais rígido, escrito por uma equipe central de arquitetura, que restringe nós, relacionamentos e controles obrigatórios | Uma interface TypeScript ou um blueprint |
| Architecture ( .architecture.json) | A descrição concreta do sistema da aplicação de uma equipe específica, listando seus nós, conexões, portas e configurações de controle reais | Uma classe que implementa essa interface |
| calm validate (CLI) | Valida se uma Architecture obedece tanto ao schema central do CALM quanto ao Pattern da organização e às regras de lint do Spectral no CI/CD | O compilador e o linter (tsc + eslint) |
| CALM Hub | API REST central e registro web (calm-hub / calm-hub-ui) que armazena Patterns, Architectures, Controls e Standards versionados, apoiado por MongoDB, NitriteDB ou um repositório GitHub | npm ou Maven Central, mas para arquiteturas |

O meta-schema é a gramática, o pattern é um conjunto central de regras que a arquitetura de uma equipe precisa satisfazer, a architecture é a descrição concreta da equipe, e `calm validate` é o compilador e o linter que verifica a architecture contra ambos. O CALM Hub armazena as versões desses arquivos para compartilhamento entre equipes.

> 🔎 Contexto adicional: JSON Schema é um padrão para descrever e verificar a forma de documentos JSON, como chaves obrigatórias e tipos de valor. Spectral é um linter que aplica regras personalizadas a arquivos JSON e YAML.

### Diagramas visuais se tornam visões geradas
O artigo ressalta que os diagramas não desaparecem. Ferramentas do monorepo `finos/architecture-as-code`, incluindo a extensão para VS Code, o gerador de documentação `calm docify` e o CalmStudio (um editor visual experimental em SvelteKit voltado para o CALM 1.2), renderizam diagramas interativos a partir do modelo JSON. O diagrama passa a ser uma visão gerada do código, em vez de um desenho mantido à mão.

## Percorrendo um fluxo agêntico concreto com calm validate
O autor percorre um exemplo para mostrar o CALM atuando tanto como contexto quanto como salvaguarda para um agente de código com IA. O exemplo usa o schema do CALM 1.2. O autor observa que o CALM 1.3 é a versão mais recente do schema na CLI, mas o 1.2 é usado "por compatibilidade com as ferramentas visuais do monorepo".

O cenário: a equipe de arquitetura de plataforma de um banco publica um pattern que exige que toda arquitetura de serviço de pagamentos declare seus nós, seus relacionamentos e um controle obrigatório `tls-encryption`. O artigo diz que o pattern "é deliberadamente simplificado para facilitar a leitura". Patterns de produção normalmente usam regras `prefixItems`, `contains` e `const` para fixar tipos de nó específicos e schemas de interface, como se vê no arquivo de fixture `conference-signup.pattern.json` do repositório.

### Pattern (.pattern.json)
O pattern é um JSON Schema mais rígido, de propriedade da equipe central. Ele exige pelo menos dois nós, pelo menos um relacionamento e um objeto `controls` que contenha a chave `tls-encryption`. Qualquer arquivo de arquitetura que falhe nessas regras falha na validação, independentemente de quem o escreveu.

```json
{
  "$schema": "https://calm.finos.org/release/1.2/meta/calm.json",
  "$id": "https://calm.bank.example/patterns/payment-service.pattern.json",
  "type": "object",
  "properties": {
    "nodes": { "type": "array", "minItems": 2 },
    "relationships": { "type": "array", "minItems": 1 },
    "controls": {
      "type": "object",
      "required": ["tls-encryption"]
    }
  },
  "required": ["nodes", "relationships", "controls"]
}
```

**O que isso faz:**
- `$schema` indica o meta-schema do CALM 1.2 que este pattern estende, de modo que ele herda as regras centrais do CALM.
- `$id` dá ao pattern uma identidade absoluta e estável que outros documentos podem referenciar.
- `minItems` em `nodes` (2) e em `relationships` (1) define a menor forma que um serviço de pagamentos pode ter.
- `controls.required` exige uma chave `tls-encryption`, que é como a regra organizacional chega a cada serviço.
- A lista `required` de nível superior torna as três seções obrigatórias, de modo que uma seção ausente é detectada na raiz.

### Requisito de controle (tls-requirement.json)
A equipe de cibersegurança escreve o requisito de controle, que também é um JSON Schema. Ele nomeia o controle e define regras exatas para qualquer configuração associada a ele.

```json
{
  "$schema": "https://calm.finos.org/release/1.2/meta/control-requirement.json",
  "$id": "https://calm.bank.example/controls/tls-requirement.json",
  "control-id": "tls-encryption",
  "name": "Transport Layer Security Policy",
  "description": "Requires TLS 1.3 with mutual authentication for database connections",
  "type": "object",
  "properties": {
    "min-tls-version": { "const": "1.3" },
    "mutual-tls": { "const": true }
  },
  "required": ["min-tls-version", "mutual-tls"]
}
```

**O que isso faz:**
- `$schema` aponta para o meta-schema de requisito de controle do CALM, de modo que este arquivo é reconhecido como um controle, e não como um schema genérico.
- `control-id`, `name` e `description` dão ao controle sua identidade e uma justificativa legível para humanos.
- `min-tls-version` e `mutual-tls` usam `const`, o que significa que apenas os valores exatos `"1.3"` e `true` são permitidos.
- `required` obriga que as duas configurações estejam presentes, de modo que uma configuração não pode omiti-las.

### A arquitetura proposta pelo agente
Um engenheiro pede a um agente de código com IA que adicione um banco de dados PostgreSQL de razão atrás do gateway da API de pagamentos. O agente usa a configuração CALM do repositório, inicializada com `calm init-ai` ou exposta pelo servidor MCP do CALM Hub. Ele lê o modelo da arquitetura usando "uma pequena fração dos tokens necessários para varrer arquivos-fonte brutos". Em seguida, atualiza o código do serviço e propõe a arquitetura a seguir. O artigo observa que o agente liga o gateway ao novo banco de dados via JDBC, mas omite o bloco `controls` obrigatório.

```json
{
  "$schema": "https://calm.bank.example/patterns/payment-service.pattern.json",
  "nodes": [
    {
      "unique-id": "api-gateway",
      "node-type": "service",
      "name": "API Gateway",
      "description": "Ingress gateway for payment requests",
      "interfaces": [
        { "unique-id": "gateway-https", "host": "api.bank.internal", "port": 443 }
      ]
    },
    {
      "unique-id": "ledger-db",
      "node-type": "database",
      "name": "Ledger Database",
      "description": "Stores payment settlement records",
      "interfaces": [
        { "unique-id": "ledger-jdbc", "host": "db.bank.internal", "port": 5432 }
      ]
    }
  ],
  "relationships": [
    {
      "unique-id": "gateway-to-ledger",
      "description": "Gateway writes settlement records to Ledger DB",
      "protocol": "JDBC",
      "relationship-type": {
        "connects": {
          "source": { "node": "api-gateway" },
          "destination": { "node": "ledger-db", "interfaces": ["ledger-jdbc"] }
        }
      }
    }
  ]
}
```

**O que isso faz:**
- Dois nós, um gateway de API (serviço) e um banco de dados de razão (database), cada um com uma interface nomeada, com host e porta.
- A interface `ledger-jdbc` na porta 5432 é o endpoint do banco de dados, e a interface HTTPS do gateway escuta na porta 443.
- O relacionamento `connects` nomeia o nó de origem, o nó de destino e a interface, o que torna explícita a nova topologia.
- Não há chave `controls`, então este arquivo viola a regra do pattern, mesmo que a ligação pareça razoável.

### Executando calm validate antes da pull request
O agente executa `calm validate -p patterns/payment-service.pattern.json -a architectures/payment-service.architecture.json -f pretty`. O artigo diz que a regra de criptografia ausente é detectada imediatamente, sem que um revisor humano precise encontrá-la no código. A saída foi cortada para remover caminhos absolutos e trechos de código.

```text
Summary
- Errors: yes (1)
- Warnings: no (0)
- Info/Hints: 0
ERROR issues:
- In payment-service.architecture.json:
  ERROR json-schema: must have required property 'controls'
    path: /
    schema: #/required
```

**O que isso faz:**
- `-p` indica o pattern e `-a` indica a arquitetura, de modo que o comando verifica uma contra a outra.
- O único erro é uma falha de JSON Schema na raiz, apontando para a palavra-chave `required`.
- `-f pretty` produz um resumo legível, que é o que o agente ou o log do CI mostra.
- Como a verificação roda localmente antes de a PR ser aberta, o revisor nunca vê o defeito.

### Uma configuração de controle mais fraca também é rejeitada
O artigo então muda o cenário. O agente adiciona o bloco `tls-encryption`, apontando para `../controls/tls-requirement.json`, mas define `"min-tls-version": "1.2"` e `"mutual-tls": false`. O CALM "compila o requirement-url schema de cada controle com AJV e valida a configuração inline (ou o config-url externo) contra ele". O artigo mostra o resultado como dois erros, um para cada configuração. A saída abaixo é o segundo resultado da CLI apresentado pelo artigo, cortado da mesma forma.

```text
Summary
- Errors: yes (2)
- Warnings: no (0)
- Info/Hints: 0
ERROR issues:
- In payment-service.architecture.json:
  ERROR control-requirement-validation: must be equal to constant
    path: /controls/tls-encryption/requirements/0/min-tls-version
    schema: #/properties/min-tls-version/const
  ERROR control-requirement-validation: must be equal to constant
    path: /controls/tls-encryption/requirements/0/mutual-tls
    schema: #/properties/mutual-tls/const
```

**O que isso faz:**
- A contagem muda de um erro para dois, porque a configuração do controle agora falha em duas regras `const` separadas.
- Cada erro nomeia o caminho JSON exato dentro do array `requirements`, o que torna a correção mecânica.
- O ponteiro de schema mostra qual regra de controle foi violada, para que o autor possa rastrear o requisito.
- A verificação roda contra o arquivo de requisito que a equipe de segurança é dona, e não contra uma cópia dentro do repositório do serviço.

O artigo então mostra a forma em conformidade. O `calm validate` passa somente quando o agente vincula o requisito e fornece `"min-tls-version": "1.3"` e `"mutual-tls": true`.

```json
"controls": {
    "tls-encryption": {
      "description": "Enforce TLS 1.3 with mutual authentication for payment database connections",
      "requirements": [
        {
          "requirement-url": "../controls/tls-requirement.json",
          "config": { "min-tls-version": "1.3", "mutual-tls": true }
        }
      ]
    }
  }
```

**O que isso faz:**
- `controls` é indexado pelo id do controle, de modo que este bloco atende à regra `required` do pattern.
- `requirement-url` aponta para o arquivo de requisito da equipe de segurança, que contém a política.
- `config` contém os valores que o serviço de fato usa, e eles devem coincidir com os valores `const` do requisito.
- A `description` explica ao leitor o que o controle significa para este serviço específico.

> 🔎 Contexto adicional: a palavra-chave `const` do JSON Schema aceita apenas um valor exato, de modo que uma regra `const` funciona como uma configuração de política fixa. AJV é um validador JavaScript muito usado que implementa o JSON Schema.

A conclusão do autor a partir deste percurso: quando a pull request chega à revisão humana, o arquiteto não precisa adivinhar se o código do banco de dados alterou a topologia. O diff em `payment-service.architecture.json` torna explícitos e auditáveis o novo nó, a conexão JDBC e o controle TLS 1.3.

## Mantendo modelos e código sincronizados: de cima para baixo e de baixo para cima
O artigo descreve duas formas como as equipes mantêm modelos e implementação alinhados.

### Geração de cima para baixo
As equipes partem do pattern ou da arquitetura e geram os artefatos derivados. `calm generate -p pattern.json -o arch.json` cria um esqueleto de arquitetura em conformidade. A partir daí, `calm template` (usando pacotes de templates Handlebars em `template-bundles/`) e `calm docify generate` produzem configuração de infraestrutura e sites de documentação. O CALMGuard, uma plataforma experimental de conformidade contínua em Next.js no monorepo, lê as definições do CALM para gerar configurações de pipelines DevSecOps e relatórios de conformidade. O artigo observa que ele foi construído para o AI Hackathon Innovate.DTCC da DTCC/FINOS, em fevereiro de 2026.

### GitOps de baixo para cima e portões de pull request
Aqui, os arquivos `.architecture.json` ficam no Git junto ao código do serviço, gerenciados com `calm workspace` ou apoiados pelo modo de armazenamento GitHub do CALM Hub, e o `calm validate` roda em toda pull request. O artigo chama o portão mínimo do GitHub Actions de "menos de quinze linhas de YAML".

```yaml
name: CALM Architecture Gate
on: [pull_request]
jobs:
  validate-architecture:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: '24'
      - run: npx --yes @finos/calm-cli validate \
          -p patterns/payment-service.pattern.json \
          -a architectures/payment-service.architecture.json \
          -f pretty
```

**O que isso faz:**
- O workflow roda em toda `pull_request`, de modo que a verificação da arquitetura acontece antes do merge.
- `actions/checkout@v4` disponibiliza os arquivos de pattern e de arquitetura para o job.
- `setup-node` fixa o Node.js 24, que é o runtime da CLI.
- `npx --yes @finos/calm-cli validate` executa a CLI sem uma etapa de instalação separada, e os caminhos `-p` e `-a` apontam para os arquivos de pattern e de arquitetura.

> 🔎 Contexto adicional: um job do GitHub Actions falha quando qualquer etapa termina com erro, de modo que um `calm validate` com falha bloqueia o merge quando a verificação é exigida pela proteção de branch. O artigo não descreve as configurações de proteção de branch.

## Onde as abstrações vazam: lições de validação em múltiplos repositórios
O autor diz que a validação de um único arquivo é simples, mas, ao escalar em uma empresa, surgem "tensões reais de design". Equipes de cibersegurança, plataforma e aplicações mantêm artefatos em repositórios Git separados e em registros centrais. As contribuições do autor para verificações de workspace e para a resolução de referências entre documentos em `finos/architecture-as-code` revelaram duas lições que se aplicam a qualquer pipeline de governança com múltiplos repositórios.

### Validação pela CLI local versus convenções de diretório do registro
O backend de armazenamento GitHub do CALM Hub lê recursos do CALM diretamente de um repositório Git e não precisa de um banco de dados MongoDB ou NitriteDB separado. Para classificar arquivos, o backend reconhece nove segmentos canônicos de diretório: `architectures/`, `patterns/`, `standards/` (mais o alias `standard-nodes/`), `flows/`, `interfaces/`, `controls/`, `adrs/`, `timelines/` e `decorators/`. Para `architectures/`, `patterns/` e `standards/`, o backend depende diretamente do nome do diretório pai. Para `flows`, `interfaces`, `controls` e `decorators`, ele usa principalmente a URI `$schema`.

Isso cria uma lacuna entre o local e o remoto. Um desenvolvedor pode colocar uma arquitetura em uma pasta não reconhecida, como `arch/payment.json`, ou um standard em `rules/base.json`, e toda execução local de `calm validate` passará, porque a CLI valida o conteúdo diretamente. Quando o repositório é conectado ao CALM Hub no modo GitHub, esses arquivos são ignorados silenciosamente. Uma arquitetura colocada dentro de `patterns/` é classificada incorretamente (Issue #3208). A correção do autor é compartilhar as definições canônicas de diretório em `@finos/calm-shared`, para que o `calm workspace check` avise os desenvolvedores localmente antes de o código ser enviado.

> ❌ **Anti-pattern — Layout livre de artefatos:** Guardar arquivos do CALM em pastas que o CALM Hub não reconhece, ou guardar uma arquitetura dentro de `patterns/`. **Por que as pessoas fazem isso:** A CLI local funciona com qualquer caminho, então nada parece errado. **Consequência:** Arquivos desaparecem silenciosamente ou são classificados incorretamente quando o repositório é conectado ao CALM Hub. **Correção:** Usar os nove nomes de diretório reconhecidos desde o início e executar `calm workspace check` no CI.

> 📋 **Checklist — Conclusão do adotante sobre o layout**
> - [ ] Colocar os artefatos do CALM dentro dos nove nomes de diretório reconhecidos, especialmente `architectures/`, `patterns/` e `standards/`, desde o primeiro dia.
> - [ ] Executar `calm workspace check` no CI, para que os arquivos nunca desapareçam quando o backend de armazenamento GitHub do CALM Hub for conectado depois.

### Projetando referências entre documentos em workspaces locais e registros centrais
Arquiteturas frequentemente apontam para outros documentos: schemas externos por meio de `$ref`, patterns por meio de `$schema`, requisitos de controle por meio de `requirement-url`, configurações de controle por meio de `config-url`, interfaces e sub-arquiteturas. Escrever nomes de host HTTP diretamente em cada arquivo JSON é frágil, então o CALM oferece identificadores compactos e versionados (CURIEs), como `acme:controls:pci-dss@1.0.0`, com resolução de assets locais por meio de `--assets-path` (Issue #3396). Mapear esses identificadores entre workspaces locais e a API REST do CALM Hub traz três desafios de design.

### Identificadores planos versus recursos aninhados de registro
Um identificador de três partes na forma `{namespace}:{type}:{slug}@{version}` se mapeia bem para endpoints planos por namespace e para um requisito de controle com escopo de domínio, `/calm/domains/{domain}/controls/{control}/requirement/versions/{version}`. Já as configurações de controle vivem em uma hierarquia de quatro variáveis: `/calm/domains/{domain}/controls/{control}/configurations/{config}/versions/{version}`. Um identificador de três partes não consegue endereçar uma configuração aninhada de quatro partes sem perder o id do controle pai ou o id da configuração.

### Colisões no caminho do cache local
Sob `--assets-path`, a resolução local de CURIEs mapeia um identificador para `{assets-path}/{namespace}/{type}/{slug}/{version}.json`. Requisitos de controle e configurações de controle usam ambos o segmento de tipo `controls`. Um requisito e uma configuração com o mesmo slug e versão, portanto, resolvem para o mesmo arquivo no disco.

### Fronteiras de esquema com URNs padrão
Tratar qualquer string de três segmentos separados por dois-pontos como um CURIE faz com que URNs padrão de três partes, como `urn:acme:pci`, pareçam CURIEs. A menos que o prefixo `urn:` seja reservado explicitamente, elas são classificadas incorretamente.

Essas situações-limite motivaram uma proposta aberta (Issue #3624) para uma especificação unificada de Cross-Document Reference and Resolution entre `@finos/calm-shared`, a CLI, a extensão para VS Code, o CalmStudio e o CALM Hub.

> ❌ **Anti-pattern — Slug compartilhado entre requisito e configuração:** Dar a um requisito de controle e à sua configuração de controle o mesmo slug e versão. **Por que as pessoas fazem isso:** Os dois arquivos descrevem o mesmo controle, então o mesmo nome parece natural. **Consequência:** Com `--assets-path`, ambos mapeiam para um único arquivo de cache, e um sobrescreve o outro. **Correção:** Usar slugs distintos, ou mapear URLs completas explicitamente com `--url-to-local-file-mapping` no CI.

> ❌ **Anti-pattern — URN de três partes em um campo CURIE:** Escrever identificadores `urn:...` em campos onde a resolução de CURIE está ativa. **Por que as pessoas fazem isso:** URNs são uma forma padrão de identificador. **Consequência:** Eles são lidos como CURIEs e resolvidos de forma incorreta. **Correção:** Evitar identificadores `urn:` de três partes nesses campos até que a especificação de referência (#3624) seja publicada.

## Compromissos, limitações e como o CALM se encaixa com as ferramentas existentes
O autor afirma que adotar o CALM "traz custos reais de engenharia" e que ele raramente substitui por completo um portal de arquitetura ou de desenvolvedores existente. O artigo compara o CALM com três ferramentas.

| Ferramenta / Padrão | Principal força | Como o CALM se compara e complementa |
|---|---|---|
| Structurizr / C4 DSL | DSL leve de texto para diagrama; rápida para arquitetos humanos escreverem e renderizarem visões C4 | O C4 se destaca na comunicação humana e na hierarquia visual; o CALM acrescenta herança de padrões em JSON Schema e validação de configuração de controle imposta por máquina no CI. Equipes podem gerar visões C4 a partir de modelos CALM. |
| ArchiMate | Notação abrangente de arquitetura empresarial, com formato de troca XML do Open Group e ferramentas de script como o Archi (jArchi) | O ArchiMate cobre uma ampla taxonomia que vai do negócio à tecnologia; o CALM restringe o foco a JSON Schema (Draft 2020-12) nativo para desenvolvedores e regras Spectral que rodam diretamente em pipelines padrão de Git/npm/Maven. |
| Backstage Software Catalog | Cataloga propriedade de serviços, metadados de ciclo de vida, scorecards operacionais e relações grosseiras entre entidades (dependsOn, providesApi) | O Backstage é o portal de desenvolvedores e o inventário; o CALM modela o contrato estrutural mais profundo dentro de cada sistema, incluindo interfaces em nível de protocolo, fluxos de transição passo a passo, restrições de pattern e controles de segurança verificáveis. |

### Limitações citadas pelo autor
- **Custo inicial de escrita de schemas:** Escrever arquivos `.pattern.json` de produção exige familiaridade com palavras-chave avançadas do JSON Schema Draft 2020-12, como `prefixItems`, `contains` e `$ref`. Sem ferramentas visuais como o CalmStudio ou scaffolding assistido por IA, a curva de aprendizado é íngreme.
- **Detecção de desvio entre código e modelo ainda é imatura:** O `calm validate` verifica de forma determinística se um `.architecture.json` obedece ao seu `.pattern.json`. Confirmar que o código da aplicação não abriu uma conexão com banco de dados não declarada ainda depende de scripts de CI, templates de infraestrutura ou verificações de diff assistidas por IA, e não de hooks nativos do compilador.
- **Maturidade do ecossistema:** O CalmStudio e o CALMGuard estão marcados como experimentais no monorepo, e as convenções entre os pacotes TypeScript da CLI e da IDE e o backend Java do CALM Hub ainda estão sendo ajustadas.

### Quando não vale a pena
Para uma startup pequena ou um protótipo inicial com três serviços em um único repositório, padrões formais em JSON Schema e configurações de controle acrescentam "cerimônia desnecessária" em comparação com um diagrama C4 leve ou um README. O autor diz que o CALM compensa quando várias equipes, controles regulatórios rígidos ou agentes de código com IA em rápida evolução trabalham em fronteiras compartilhadas.

> ❌ **Anti-pattern — Governança formal para um sistema pequeno:** Escrever patterns, requisitos de controle e portões para um protótipo com três serviços em um único repositório. **Por que as pessoas fazem isso:** As ferramentas estão disponíveis e a disciplina parece boa. **Consequência:** Cerimônia que desacelera uma equipe pequena sem acrescentar proteção. **Correção:** Usar um diagrama C4 ou um README até que múltiplas equipes ou controles rígidos tornem a fronteira real.

## Próximos passos práticos para arquitetos
O artigo oferece um caminho que evita "tentar resolver tudo de uma vez". Os três passos são apresentados como uma checklist.

> 📋 **Checklist — Avalie em um sistema**
> - [ ] Modele primeiro uma fronteira de serviço crítica: instale `@finos/calm-cli`, coloque seus arquivos nos diretórios reconhecidos pelo CALM Hub (`architectures/`, `patterns/`, `controls/`) e modele uma única fronteira de alto risco (como um serviço de pagamentos ou de onboarding e seus armazenamentos de dados).
> - [ ] Extraia uma regra organizacional para um Pattern e um Requisito de Controle: transforme uma verificação recorrente de comitê de revisão, como exigir TLS 1.3 com autenticação mútua em conexões de banco de dados, em um `.pattern.json` e em um `control-requirement.json` com schema, e então imponha o `calm validate` em um portão de pull request do GitHub Actions.
> - [ ] Conecte o modelo ao ciclo do seu agente de código: execute `calm init-ai` para gerar instruções para o assistente do seu IDE ou da sua harness de agente, e exija que o agente rode `calm validate` e `calm workspace check` sempre que adicionar uma dependência, um armazenamento de dados ou um endpoint de serviço.

## Conclusão
O argumento final do autor é que agentes de código com IA aceleram o scaffolding de serviços, a ligação de armazenamentos de dados e as pull requests, de modo que diagramas estáticos "não conseguem mais acompanhar" a produção. Tratar a arquitetura como código versionado e verificável por máquina dá aos agentes um mapa estruturado das fronteiras antes de escreverem código, e transforma políticas organizacionais de segurança em verificações determinísticas que falham no CI em vez de passar despercebidas na revisão. O CALM é apresentado como complementar ao Structurizr, ao ArchiMate e ao Backstage. O autor admite que a escalabilidade em múltiplos repositórios ainda exige cuidado com convenções de diretório, resolução de referências e escrita de schemas. O conselho final é começar por uma fronteira de alto risco, codificar uma verificação de comitê de revisão e conectar o `calm validate` tanto ao CI quanto ao fluxo do agente.

O artigo termina com este aviso: "Este artigo é escrito a título pessoal e não reflete as opiniões de seu empregador."

## 🏗️ Lente de arquitetura
| Aspecto | Neste artigo |
|---|---|
| Domínios TOGAF | Aplicação (forte: nós, relacionamentos, interfaces e estrutura de serviços). Tecnologia (média: bancos de dados, portas, JDBC, configurações de TLS). Dados (leve: um banco de dados de razão de pagamentos e a criptografia de dados sensíveis). Negócio (não modelado além das verificações de política do comitê de revisão). |
| Escopo | Solução: uma fronteira de serviço de pagamentos é o exemplo trabalhado. Governança em escala empresarial entre repositórios e registros é discutida como o próximo passo. |
| Partes interessadas e preocupações | Revisores de cibersegurança e responsáveis pela privacidade de dados (criptografia, serviços aprovados). Comitês de revisão de arquitetura (política). Equipes de plataforma e de aplicações (patterns e arquiteturas). Engenheiros de plantão e auditores (um mapa preciso do sistema). Agentes de código com IA (contexto e salvaguardas). Revisores humanos (auditoria de pull requests grandes). |
| Frameworks e notações | Nenhum nomeado como método. ArchiMate, C4 (Structurizr) e Backstage são citados como ferramentas com as quais o CALM é comparado. |

### Decisões e compromissos
- **Arquitetura como JSON versionado em vez de diagramas:** A escolha do artigo é código verificável por máquina. Ganha verificações automáticas e contexto para agentes, e custa o esforço inicial de escrever schemas e uma curva de aprendizado, como o autor observa.
- **Pattern e requisito de controle centrais, separados da arquitetura da equipe:** A política é de responsabilidade da equipe central e é imposta ao arquivo de cada equipe. Isso dá reuso e controles consistentes, e acrescenta uma dependência dos schemas da equipe central.
- **Validação no portão de pull request em vez de revisão humana:** O artigo antecipa a verificação, de modo que o revisor vê um diff compacto. O custo é uma etapa de CI e a necessidade de manter as regras atualizadas.
- **Configuração inline ou config-url externa:** O artigo mostra as duas opções. Arquivos externos permitem que a equipe de segurança seja dona da regra, e valores inline mantêm a configuração em um único arquivo. O artigo não declara preferência.
- **Geração de cima para baixo ou GitOps de baixo para cima:** As equipes podem partir do pattern e gerar artefatos derivados, ou manter os arquivos junto ao código e controlar cada mudança. O artigo apresenta as duas como formas de se manter sincronizado e não as ranqueia.
- **Layout de diretórios reconhecido versus layout livre:** Os nove nomes de diretório do CALM Hub fazem o armazenamento GitHub funcionar. O artigo recomenda usá-los mesmo para uso apenas local, o que significa aceitar um layout fixo.
- **URLs completas versus identificadores CURIE:** CURIEs evitam nomes de host frágeis, mas acrescentam regras de resolução, e o autor observa casos-limite não resolvidos (Issue #3624).
- **Complementar ou substituir ferramentas existentes:** O artigo recomenda complementar o Structurizr, o ArchiMate e o Backstage em vez de substituí-los.
- **Cerimônia formal versus diagramas leves:** O artigo diz que sistemas pequenos não precisam do CALM, então a adoção depende de escala e pressão regulatória.

### Fundamentos em que se apoia
- [Arquitetura](/pt-br/foundations/architecture.md) — a ideia de "elementos, relacionamentos e princípios de design" do CALM corresponde a esta definição, aplicada como JSON verificado por máquina.
- [Domínio de arquitetura](/pt-br/foundations/architecture-domain.md) — a lente do artigo usa os quatro domínios do TOGAF, mas não nomeia o TOGAF em si.
- [Arquitetura Empresarial](/pt-br/foundations/enterprise-architecture.md) — a discussão de governança em múltiplos repositórios usa o escopo empresarial para alinhar controles e estrutura entre equipes.
- [Arquitetura de Aplicações](/pt-br/foundations/application-architecture.md) — nós, relacionamentos e interfaces descrevem a estrutura dos serviços; o artigo estende a definição até um nível de detalhe de protocolo, validado por máquina.
- [Arquitetura de Tecnologia](/pt-br/foundations/technology-architecture.md) — portas de banco de dados, JDBC e configurações de TLS são detalhes de serviços de tecnologia que o controle impõe.
- [Arquitetura de Solução](/pt-br/foundations/solution-architecture.md) — o exemplo trabalhado do serviço de pagamentos é uma solução única com escopo de projeto, o que corresponde a esta definição.

## 🏛️ Para o Kenji
Quando um banco regulado aprova serviços por meio de comitês de revisão, essa abordagem transforma as regras da revisão em schemas e portões de CI, o que é uma decisão direta de governança para um Staff Architect. Ela também se conecta ao seu histórico em governança de IA, já que os controles e as salvaguardas dos agentes são os mesmos mecanismos de política em outra forma, e aos temas de governança de arquitetura e de risco do MBA. Esta é a sua interpretação, não a do autor. A pergunta que ela levanta: qual verificação de comitê de revisão na sua organização poderia virar um pattern e um requisito de controle, e quem deveria ser o dono do schema quando ele mudar?

## 📚 Plano de leitura
### Do artigo
- [Architecture as Code for the Agentic AI Era: Lessons from FINOS CALM](https://www.infoq.com/articles/architecture-as-code-finos-calm/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=global) — o próprio artigo. O corpo do texto não cita outros hiperlinks; as ferramentas que ele menciona (CALM Hub, Structurizr, ArchiMate, Backstage) aparecem sem links.
### Para ir além
- Monorepo FINOS architecture-as-code (CLI do CALM, CALM Hub, CalmStudio) — a fonte das ferramentas usadas pelo artigo, para ver os schemas na prática.
- JSON Schema Draft 2020-12 (palavras-chave `prefixItems`, `contains`, `const`, `$ref`) — necessário para escrever patterns e requisitos de controle.
- Registros de Decisão de Arquitetura (ADRs) — o CALM armazena ADRs como um elemento, de modo que o registro de decisões pode ficar junto ao modelo.
- Structurizr e o modelo C4 — a abordagem de diagrama como código que o CALM complementa.
- ArchiMate e Backstage Software Catalog — a notação de arquitetura empresarial e o inventário de portal de desenvolvedores com os quais o artigo compara.
- Domínios do TOGAF 9.2 e ISO/IEC/IEEE 42010 — as definições por trás da lente de arquitetura e da entrada de fundamento sobre arquitetura.

## 🔗 Conceitos
- [Diagramas de arquitetura e design orientado por diagramas](/pt-br/concepts/architecture/architecture-diagrams.md)
- [Registro de decisão de arquitetura (ADR)](/pt-br/concepts/architecture/adr.md)
- [Arquitetura de software](/pt-br/concepts/architecture/software-architecture.md)
- [Padrão de projeto](/pt-br/concepts/software-engineering/design-pattern.md)
- [Agente de IA](/pt-br/concepts/ai-ml/ai-agent.md)
- [Engenharia de contexto](/pt-br/concepts/ai-ml/context-engineering.md)
- [Harness de agente](/pt-br/concepts/ai-ml/agent-harness.md)
- [Model Context Protocol (MCP)](/pt-br/concepts/ai-ml/model-context-protocol.md)
- [Integração contínua e entrega contínua (CI/CD)](/pt-br/concepts/software-engineering/ci-cd.md)
- [Human-in-the-loop](/pt-br/concepts/ai-ml/human-in-the-loop.md)
- [Infraestrutura como código](/pt-br/concepts/cloud-infra/infrastructure-as-code.md)
- [Arquitetura como código](/pt-br/concepts/architecture/architecture-as-code.md)
- [Política como código](/pt-br/concepts/cloud-infra/policy-as-code.md)
- [Cache (caching)](/pt-br/concepts/backend-systems/caching.md)
- [Criptografia](/pt-br/concepts/security/encryption.md)
- [Controles de segurança](/pt-br/concepts/security/security-controls.md)
