---
type: Article Summary
title: Como construímos uma camada de dados clínicos componível na Merck & Co., Inc.
description: Camadas de dados clínicos componíveis separam capacidades reutilizáveis de especificações, permitindo que a Merck automatize datasets SDTM e database lock.
resource: https://aws.amazon.com/blogs/architecture/how-we-built-a-composable-clinical-data-layer-at-merck-co-inc/
tags:
- architecture
- software-architecture
- software-architecture
- serverless
- coupling-cohesion
- metadata-catalog
- schema-evolution
- data-governance-quality
- least-privilege
- identity-access-management
- durable-execution
- human-in-the-loop
- semantic-search
- observability
- object-storage
- message-queue
- event-driven-architecture
- api-design
- composable-architecture
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-18T06:47:00-03:00'
sources:
- resource: https://aws.amazon.com/blogs/architecture/how-we-built-a-composable-clinical-data-layer-at-merck-co-inc/
  title: How we built a composable clinical data layer at Merck & Co., Inc.
  author: AWS Architecture Blog
status: stable
source_url: https://aws.amazon.com/blogs/architecture/how-we-built-a-composable-clinical-data-layer-at-merck-co-inc/
source: AWS Architecture
source_type: blog
published: '2026-12-17'
domain: architecture
subdomain: software-architecture
concepts:
- software-architecture
- serverless
- coupling-cohesion
- metadata-catalog
- schema-evolution
- data-governance-quality
- least-privilege
- identity-access-management
- durable-execution
- human-in-the-loop
- semantic-search
- observability
- object-storage
- message-queue
- event-driven-architecture
- api-design
- composable-architecture
selected_by: architecture
content: open
complete: 'yes'
lang: pt-br
translation_of: /notes/architecture/2026-12-18-how-we-built-a-composable-clinical-data-layer-at-merck-co-in.md
notion_url: https://app.notion.com/p/43abaf74172d818fa5c0f19d8e714392
---

## 🎯 Tese central
A reutilização no processamento de dados clínicos depende de separar o que uma capacidade faz de onde e como ela é usada, para que capacidades gerenciadas de forma independente possam ser compostas em fluxos de trabalho específicos de cada estudo, por meio de especificações versionadas e metadados.

## 🧭 Por que o texto foi escrito
Os pipelines de dados de estudos clínicos executam milhares de operações, e, quando são construídos como uma única aplicação, cada nova capacidade fica acoplada ao processo de release, e cada nova combinação de estudo se torna uma mudança de código. A Merck e os Professional Services da AWS construíram a Clinical Data Layer (CDL) para tornar cada capacidade uma unidade independente, com metadados próprios, composta por meio de especificações. Se a tese se sustentar, novos estudos são configurados em vez de engenheirados, e o texto mostra isso em produção por meio da integração do motor SDTM com o database lock.

## Caso de uso
Um pipeline de transformação de dados de estudos clínicos executa milhares de operações de dados, desde operações pontuais, como formatação de datas, até transformações de domínio, codificação médica, mascaramento e lógica específica de cada estudo. Tratado como uma única aplicação, o desenvolvimento de capacidades fica acoplado ao processo de release de software, e o reuso sofre porque os desenvolvedores não conseguem descobrir o que já existe nem confiar no contrato de cada item.

Cada estudo precisa de uma combinação diferente de capacidades. Codificar essas combinações de forma fixa torna cada novo fluxo de trabalho uma mudança de engenharia. Por isso, os autores projetaram a CDL em torno de um princípio: construir a lógica de processamento como capacidades gerenciadas de forma independente e, então, compô-las em fluxos de trabalho por meio de especificações.

> 🔎 Contexto adicionado: O artigo se refere às Figuras 1 a 3 e à Tabela 1, mas o texto extraído contém apenas as legendas delas, e não as imagens dos diagramas nem as linhas da tabela, então esta nota se baseia na prosa.

### Reuso e acoplamento de release
Quando cada operação vive dentro de uma mesma aplicação, uma correção ou adição em uma operação precisa seguir o mesmo trem de releases de tudo o resto. O ponto do artigo é que o custo não é apenas a fricção do deploy. Desenvolvedores que não conseguem descobrir operações existentes, ou que não conseguem confiar nos contratos delas, as reconstroem, e assim a mesma lógica passa a existir em vários lugares.

> ❌ **Antipadrão — Pacote de capacidades de aplicação única:** todas as operações clínicas são empacotadas e lançadas como uma única aplicação. **Por que as pessoas fazem isso:** o artigo não diz; uma única base de código é o ponto de partida mais simples. **Consequência:** o desenvolvimento de capacidades fica acoplado ao processo de release e o reuso sofre. **Correção:** empacotar cada operação reutilizável como uma capacidade implantada de forma independente, com um contrato estável.

### Electronic data capture (EDC)
Os sistemas EDC são onde os dados clínicos se originam durante um estudo. O artigo os usa como fonte a montante: os dados fluem do EDC para a plataforma de dados clínicos, onde os serviços da CDL assumem. Cada etapa desse fluxo é um serviço CDL implantado de forma independente, de modo que o sistema de origem fica desacoplado das transformações que vêm depois.

### Codificação médica (medical coding)
Termos verbatim, como "Tylenol" ou "headache", são codificados com base em dicionários como MedDRA e WHODrug. As correspondências de alta confiança são codificadas automaticamente, e as demais vão para revisão humana. Esta é a primeira etapa de padronização do fluxo, e é o caso de uso com o qual a CDL foi construída primeiro.

> 🔎 Contexto adicionado: MedDRA e WHODrug são dicionários médicos padrão que atribuem a cada termo relatado um único código padrão, para que dados de estudos diferentes possam ser comparados.

### Study Data Tabulation Model (SDTM)
SDTM é o formato de tabulação que os reguladores exigem para dados clínicos submetidos. Os dados codificados são transformados em domínios SDTM, que são as tabelas padrão que uma submissão contém. Na CDL, essa transformação é o motor SDTM, que resolve uma especificação contra o registro de capacidades e a executa.

### Database lock
A cada marco de análise, o database lock congela um snapshot verificado dos dados para análise. Uma vez travados, os dados são a base da análise, por isso o processo que produz o lock deve ser controlado, sequenciado e auditável.

> 🔎 Contexto adicionado: O database lock é o ponto em que os dados de um estudo são declarados finais para análise; depois disso, as mudanças passam por controle formal, e não por edição rotineira.

### Políticas de mascaramento
Políticas de mascaramento regulam quais papéis podem ver dados sensíveis, como as atribuições de tratamento. Em um estudo cego, mostrar a atribuição de tratamento ao papel errado exporia o cegamento, então o mascaramento é um controle que precisa se sustentar em cada etapa em que os dados estão visíveis.

## Visão geral da solução
A CDL separa implementação de capacidades, descoberta, composição de fluxos de trabalho e runtime em quatro serviços, cada um descrito na Tabela 1. Cada serviço vive em sua própria conta AWS e se apoia em fundações compartilhadas: um plano de identidade no Amazon Cognito, bibliotecas comuns de trilha de auditoria e de acesso a dados, e um único portal web. A separação de responsabilidades é a arquitetura; cada preocupação pode mudar sem as outras.

Cargas de trabalho clínicas são irregulares e orientadas por estudo, então a equipe escolheu uma camada de orquestração serverless. Serviços gerenciados permitem que a equipe foque na lógica clínica em vez da infraestrutura. O artigo apresenta os papéis dos serviços nas frases abaixo.

### Orquestração serverless
Serverless significa que o provedor executa e escala os servidores, e a equipe apenas implanta código e configura serviços. O artigo usa o termo porque as cargas de trabalho dos estudos chegam em rajadas ligadas a marcos, e não como uma carga constante.

### AWS Lambda como fronteira de capacidade
O Lambda executa cada capacidade. Quando o volume de dados excede os limites do Lambda, o mesmo código empacotado roda no AWS Fargate, de modo que o código da capacidade não muda quando o runtime muda.

> 🔎 Contexto adicionado: O AWS Fargate executa contêineres sem que a equipe gerencie os servidores subjacentes. É um runtime alternativo para o mesmo código quando os limites do Lambda são restritivos demais.

### AWS Step Functions para orquestração
O Step Functions é um serviço gerenciado de workflows que executa máquinas de estado. O artigo diz que a composição é seu modelo nativo: máquinas de estado são compostas a partir de especificações e podem ser aninhadas para paralelismo. O padrão de callback com task token permite que um workflow pause até que um ator externo responda.

> 🔎 Contexto adicionado: Com um task token, um workflow do Step Functions entrega um token a um sistema externo e se suspende. O sistema externo depois devolve o token para retomar o workflow, e é assim que os checkpoints humanos do artigo funcionam.

### Serviços de dados: DynamoDB, S3, EventBridge, SQS e OpenSearch
O Amazon DynamoDB guarda os metadados que dirigem o comportamento da solução: rascunhos de especificação, templates de workflow, estado de tarefas e registros de auditoria. O Amazon S3 é a superfície de contrato para especificações versionadas e metadados de capacidades, replicado entre contas para promoção. O Amazon EventBridge transforma eventos de objetos em ações, o Amazon SQS armazena em buffer os fluxos de rastreabilidade, e o Amazon OpenSearch Service atende consultas de descoberta e rastreabilidade.

> 🔎 Contexto adicionado: DynamoDB é um banco NoSQL gerenciado, S3 é armazenamento de objetos, EventBridge é um barramento de eventos, SQS é uma fila de mensagens gerenciada, e OpenSearch é um mecanismo de busca e análise.

### Contrato de API: AWS AppSync e IAM
O AWS AppSync fornece um contrato GraphQL tipado em cada fronteira. Os usuários são autorizados pelo Amazon Cognito, e os chamadores de serviços entre contas são autorizados pelo AWS Identity and Access Management (IAM). O resultado é que cada fronteira tem um contrato explícito e tipado em que os dois lados podem confiar.

A Figura 2 mostra a solução como um fluxo numerado único. Os usuários criam e publicam especificações (etapas 1 e 2). A promoção dispara o motor, que executa capacidades e registra a rastreabilidade (etapas 3 e 4). O database lock integra entre contas, registra estágios para mascaramento e os libera para a plataforma de dados clínicos (etapas 5 a 7).

## Princípios de design
Cinco princípios de design moldaram a CDL, cada um abordando uma das preocupações da Tabela 1.

## 1. Empacotar transformações clínicas como capacidades independentes
Cada capacidade é implementada como uma função AWS Lambda. No artigo, uma capacidade é uma operação clínica reutilizável, e uma função é a função Lambda que a implementa. Cada capacidade é responsável por uma responsabilidade de processamento definida, e não por um fluxo de trabalho inteiro, de modo que as equipes desenvolvem, testam e lançam de forma independente.

### Versões retrocompatíveis
Dois detalhes de empacotamento se mostraram importantes. Novas versões são projetadas para não invalidar as anteriores: um workflow configurado com a versão 1 de uma função deve continuar produzindo os mesmos resultados depois que a versão 2 for lançada. O contrato da capacidade, ou seja, seus metadados, permanece estável entre execuções de workflow e instâncias de infraestrutura.

## 2. Tornar capacidades descobríveis por meio de metadados
Uma função reutilizável só tem valor se as equipes de estudo conseguirem descobri-la e entendê-la. Por isso, cada capacidade carrega metadados que descrevem seu contrato e sua implantação.

### Metadados estáticos e dinâmicos
Metadados estáticos descrevem o que a capacidade faz: suas entradas e saídas, domínios de origem e destino válidos, dados de referência e limites de permissão específicos de cada estudo. Metadados dinâmicos identificam o recurso AWS implantado, como o ARN da função Lambda para cada ambiente. O upload dos metadados de uma capacidade para o S3 a indexa automaticamente no OpenSearch.

### Extensão self-service
O mesmo modelo oferece suporte a funções personalizadas. Uma equipe de estudo escreve uma derivação conforme o mesmo contrato, empacota como uma Lambda layer e a registra no catálogo, limitada aos seus próprios estudos. A equipe do estudo é dona da lógica, e a solução é dona da implantação, do runtime e da rastreabilidade.

## 3. Separar a definição do workflow da implementação da capacidade
Uma capacidade descreve como uma operação é implementada. Uma especificação de workflow descreve a sequência e as entradas sobre as quais as operações são executadas. A especificação é um registro declarativo e versionado de intenção: ela captura o que deve acontecer, não como. As especificações são armazenadas como JSON versionado no S3 para auditabilidade de longo prazo, e uma capacidade pode atender a muitos workflows sem carregar lógica de orquestração.

### Especificações como dados
Como as especificações são dados, o sistema pode compará-las, pontuá-las e reutilizá-las programaticamente. Um processo agendado compara as variáveis de origem de um estudo com especificações de produção de outros estudos, pontua a similaridade e exibe as correspondências mais próximas na interface de autoria. Os usuários importam mapeamentos já validados e ajustam as diferenças.

## 4. Compor a especificação em um workflow executável
O compositor transforma uma especificação em um workflow executável. Ele valida a especificação, resolve as capacidades referenciadas contra o registro de capacidades e compila a intenção do workflow em máquinas de estado do Step Functions. O artigo estrutura isso em três camadas: a ferramenta de autoria e a especificação formam a camada de intenção, o compositor e o registro formam a camada de composição, e as capacidades Lambda formam a camada de processamento (Figura 3).

### Camadas de intenção, composição e processamento
Separar essas camadas significa que uma mudança no que um estudo precisa é uma mudança de intenção, uma mudança em como uma operação funciona é uma mudança de processamento, e nenhuma das duas exige editar a outra. O compositor é o único lugar que as une.

### Callbacks com task token para julgamento humano
A equipe usa o padrão de callback com task token para compor, nas mesmas máquinas de estado, etapas que exigem julgamento humano, como confirmar dados pré-requisitos ou revisar resultados de qualidade de dados. O workflow se suspende até que o papel responsável atue na interface web, e então retoma.

> 🔎 Contexto adicionado: O padrão de task token é descrito na seção do Step Functions acima. É o que faz uma revisão humana parecer qualquer outra etapa na definição do workflow.

## 5. Conectar a execução ao contexto clínico
Cada ARN de execução do Step Functions ancora um registro de processamento que carrega o ID do estudo, o ID da especificação, timestamps e status. Um decorador de rastreabilidade registra cada invocação de capacidade: a função, sua versão e suas entradas e saídas carimbadas com a versão. Esses registros fluem pelo SQS para o OpenSearch, onde um único ID de execução correlaciona cada invocação com sua execução de workflow. Decisões humanas gravam na mesma trilha de auditoria, de modo que a pergunta de um auditor, "o que produziu este valor, a partir de quais entradas, aprovado por quem?", vira uma consulta programática.

## Composição na prática
Veja como esses princípios se desdobraram em escala.

## Datasets padronizados dentro do database lock
A ilustração mais clara é a integração do motor SDTM com o serviço de database lock. Antes da CDL, os datasets SDTM eram produzidos por dupla programação, e o database lock era coordenado por passagens manuais.

> 🔎 Contexto adicionado: Dupla programação significa que dois programadores escrevem independentemente a mesma saída e os resultados são comparados, uma forma comum de verificar datasets de submissão.

> ❌ **Antipadrão — Coordenação por passagem manual:** etapas de lock são repassadas entre pessoas à mão, fora de qualquer sistema. **Por que as pessoas fazem isso:** o artigo não diz; é assim que esses processos costumam ser executados pela primeira vez. **Consequência:** o processo de lock é lento, difícil de repetir e não tem uma trilha de auditoria única. **Correção:** modelar as etapas humanas como etapas de workflow de primeira classe, que são suspensas, atribuídas a papéis e auditadas como qualquer invocação de função.

### Autoria e promoção de especificações
Um programador SDTM cria uma especificação de mapeamento na ferramenta de autoria web, selecionando capacidades do registro, como movimentos diretos, consultas de terminologia controlada ou derivações de dia de estudo. O serviço de pontuação de similaridade sugere mapeamentos já validados como ponto de partida. A especificação final é promovida à produção como um artefato JSON versionado e imutável.

### Workflows de lock definidos por metadados
Em um marco de lock, o gerente de dados do estudo inicia um workflow de database lock. O workflow é definido por registros de metadados, de modo que uma nova variante de lock é configuração, e não código. Ele sequencia etapas automatizadas e humanas: importar arquivos de referência, gerar snapshot dos dados codificados do estudo, confirmar dados de desvio de protocolo e executar verificações de qualidade de dados.

### Integração entre serviços sob papéis restritos
Na etapa SDTM, o serviço de lock chama o serviço de transformação SDTM. Os dois serviços rodam de forma independente e se integram por meio de operações GraphQL do AWS AppSync, sob papéis IAM entre contas, com privilégio mínimo e escopo restrito. O workflow de lock recupera as especificações promovidas do estudo e permite que o programador selecione uma. Em seguida, invoca o motor com um task token do Step Functions. O motor resolve a especificação contra o registro, executa as transformações com rastreabilidade completa e grava os datasets de volta. Então chama de volta com o token, retomando o workflow suspenso.

> 🔎 Contexto adicionado: Privilégio mínimo significa que cada identidade tem apenas o acesso de que sua tarefa precisa. Um papel entre contas com escopo concede esse acesso por contas AWS, limitado às operações específicas.

### Mascaramento antes do acesso e a verificação de desmascaramento
Os datasets são registrados na camada de governança de dados para que as políticas de mascaramento se apliquem antes que alguém possa acessá-los. Uma verificação de desmascaramento então checa se há qualquer exposição de dados cegados, e o gerente de dados do estudo libera o estágio. Transformações e decisões são registradas em uma única trilha de auditoria.

## Crescimento da solução
A CDL começou como uma prova de conceito em um problema delimitado: a codificação médica. O artigo explica que esse caso de uso era bem definido e mensurável, e que exercitava todos os ingredientes de que a solução precisaria depois, incluindo um fluxo de trabalho humano para casos que a automação não consegue resolver. A prova de conceito usou capacidades de machine learning no Amazon Bedrock para associar termos verbatim a entradas de dicionário por similaridade semântica.

Em um dicionário de 274,215 termos MedDRA, a prova de conceito melhorou a acurácia de codificação de 76.7 por cento para 99.5 por cento durante execuções internas de teste em um ambiente não produtivo.

A adoção em escala então ensinou à equipe lições próprias. Quatro ajustes se destacaram.

### Controles de acesso por grupos de diretório
Grupos de diretório foram criados por estudo, estágio e público (mascarado e não mascarado). Eles se multiplicaram a cada estágio de lock e se aproximaram dos limites de design de diretório em escala de centenas de estudos. A equipe rearquitetou o processo de entitlement para que ele deixasse de crescer linearmente.

> ❌ **Antipadrão — Crescimento linear de grupos de acesso:** um grupo de diretório para cada combinação de estudo, estágio e público. **Por que as pessoas fazem isso:** o artigo não diz; é a extensão natural do modelo existente. **Consequência:** a contagem de grupos se aproxima dos limites do diretório com centenas de estudos. **Correção:** rearquitetar o entitlement para que o acesso não cresça linearmente com cada combinação.

### Mascaramento baseado em políticas sobre esquemas gerados dinamicamente
Políticas de mascaramento funcionam bem sobre esquemas duráveis. Workflows de lock, porém, geram continuamente snapshots iniciados pelo usuário cujas políticas e esquemas mudam durante todo o ciclo de vida. A equipe agora reconcilia o estado de política desejado com o estado de política aplicado, e trata "política aplicada" como um estado a ser verificado continuamente antes que um workflow prossiga.

### Mantenha workflows feitos sob medida, mesmo quando compartilham um template
Variantes de lock desacopladas permitem à equipe adicionar tarefas, como verificações de conformidade de dados, ou executar workflows paralelos para o mesmo estudo sem fazer regressão em todo o resto. O artigo reconhece que generalizar em um único workflow configurável é tentador em escala, mas diz que workflows feitos sob medida se mostraram mais resilientes.

> ❌ **Antipadrão — Um workflow configurável para cada variante:** todas as variantes de lock são reunidas em um único workflow parametrizado. **Por que as pessoas fazem isso:** parece haver menos duplicação em escala. **Consequência:** uma mudança para uma variante arrisca regressão nas outras. **Correção:** manter variantes como workflows separados, feitos sob medida, que compartilham componentes, mas são testados de forma independente.

### Observabilidade do pipeline de dados em escala
Inconsistências de tipo de dados, perda de precisão numérica em conversões e lacunas de teste no fluxo EDC-para-lock apareceram somente em volume. Surgiram durante a validação de dados, quando os marcos do estudo pressionaram a remediação. A equipe estendeu a validação, o monitoramento e os testes de dados em nível de pipeline como capacidades compartilhadas da solução.

## Lições de design
As lições mais importantes tratavam de disciplina nas fronteiras de componentes. As capacidades só se tornaram reutilizáveis quando a equipe as tratou como produtos com contratos, metadados, versionamento e ciclo de vida. Por isso o registro é arquitetura, e não documentação.

> ❌ **Antipadrão — Registro como documentação:** o catálogo de capacidades é mantido como uma lista de referência que descreve operações depois do fato. **Por que as pessoas fazem isso:** o catálogo é fácil de começar como uma wiki ou lista. **Consequência:** as capacidades não são confiavelmente reutilizáveis, porque nada impõe seus contratos. **Correção:** fazer o registro dirigir a resolução e a validação, com contratos, versionamento e ciclo de vida embutidos.

### Granularidade de fronteiras
As fronteiras que se sustentaram foram operações clínicas granulares com significado bem compreendido, como movimento direto ou obter a primeira ou a última dose. O artigo faz um alerta nos dois sentidos: se o escopo for cortado grande demais, você recria o acoplamento dentro do registro; se for cortado pequeno demais, empurra a complexidade para a orquestração.

### Metadados como plano de controle
Os metadados se tornaram o plano de controle, e não algo pensado depois. Descoberta, resolução de capacidades e as definições de workflow de database lock rodam todos sobre eles, de modo que uma nova variante de lock é uma mudança de dados, e não uma implantação. Como a rastreabilidade fazia parte do contrato da capacidade desde o primeiro dia, vincular a telemetria de execução da AWS a estudo, versão da especificação e ID de execução nunca precisou ser retrofitada. O contrato de metadados também ficou mais expressivo, porque validar especificações funciona melhor quando os metadados carregam contexto sobre o que a capacidade faz.

### Julgamento humano como etapas de workflow de primeira classe
Modelar o julgamento humano como etapas de workflow de primeira classe, suspensas em task tokens, atribuídas a papéis e auditadas como qualquer invocação de função, evitou um processo manual paralelo.

### Contratos explícitos em cada fronteira
Operações GraphQL, schemas de eventos e papéis IAM entre contas com escopo são contratos explícitos. Eles permitem que as equipes façam deploy de forma independente, ainda que se integrem de forma estreita em runtime.

## Resultados
A CDL está em produção. A codificação e o mascaramento entraram no ar em dezembro de 2024. O motor SDTM, arquitetado para centenas de estudos concorrentes, veio em abril de 2025. O database lock completou a família alguns meses depois.

### Marcos previsíveis
O primeiro pacote de dados SDTM agora chega de forma consistente 7 dias após a primeira infusão em um paciente, o que transformou um marco que costumava escorregar em um marco previsível. O trabalho de especificação é concluído assim que o primeiro centro clínico está pronto para recrutar pacientes. A produção SDTM, antes impossível de ser feita de forma recorrente, agora roda automaticamente todos os dias, sempre que houver qualquer mudança nos dados de origem.

### Execução de prova de conceito do motor
Em uma prova de conceito técnica sobre uma amostra representativa de estudo, o motor executou cerca de 2,300 transformações. Ele converteu 49 datasets de origem (cerca de 392,000 pontos de dados) em 48 datasets SDTM (cerca de 859,000 pontos de dados), com cada transformação rastreável de ponta a ponta.

### Biblioteca compartilhada e self-service
A biblioteca de funções compartilhada cobre a maioria das etapas de transformação de que um estudo típico precisa. Para o restante, as equipes de estudo adicionam derivações personalizadas por meio de um caminho self-service, sem esperar por um lançamento da solução.

### Acurácia da codificação médica
A estratégia de correspondência em níveis para codificação médica (correspondência exata, depois sinônimos, depois busca por similaridade) alcança 99.43 por cento de acurácia de codificação contra o MedDRA e 86.5 por cento contra o WHODrug. São benchmarks internos medidos em dados reais de estudos no limiar de auto-codificação de produção. Cerca de 70 por cento dos termos verbatim são codificados automaticamente, e o restante vai para revisão humana.

## Conclusão
A lição arquitetural mais profunda da CDL é que o reuso depende de separar o que uma capacidade faz de onde e como ela é usada. O AWS Lambda dá às capacidades uma fronteira de implantação independente. O OpenSearch as torna descobríveis. O S3 guarda a especificação do workflow. O Step Functions compõe e orquestra a execução, incluindo as etapas de revisão humana no processo da Merck. Os metadados clínicos amarram cada execução de volta ao seu estudo e à versão da especificação. Juntos, esses blocos de construção permitem que a Merck passe de pipelines montados individualmente para um ambiente de processamento clínico componível.

## Sobre os autores
O texto foi escrito por cinco arquitetos e engenheiros do AWS Professional Services e um líder técnico da Merck. As biografias descrevem o trabalho deles em IA generativa, arquiteturas serverless e em contêineres, e sistemas componíveis. Elas não acrescentam afirmações técnicas ao argumento, então esta nota não as expande.

## 🧠 Modelos mentais
### Especificações como dados
**O modelo:** Uma especificação de workflow é um registro declarativo e versionado do que deve acontecer, armazenado como dados e não como código.
**Como aplicar:** Armazene a intenção do workflow como registros versionados, para que ela possa ser comparada, pontuada e reutilizada entre estudos sem alterar as capacidades.

### Camadas de intenção, composição e processamento
**O modelo:** Intenção (do que um estudo precisa), composição (resolver a intenção contra o registro) e processamento (as capacidades que fazem o trabalho) são três camadas separadas.
**Como aplicar:** Quando for preciso uma mudança, decida a qual camada ela pertence. Um novo estudo deve mudar a intenção; uma implementação mais rápida deve mudar o processamento; nenhuma das duas deve forçar uma mudança na outra.

### Granularidade entre grande demais e pequena demais
**O modelo:** Uma fronteira de capacidade grande demais recria o acoplamento dentro do registro; uma pequena demais empurra a complexidade para a orquestração.
**Como aplicar:** Escolha fronteiras de capacidade em operações clínicas bem compreendidas, como um movimento direto ou um cálculo de primeira ou última dose.

### Metadados como plano de controle
**O modelo:** Quando descoberta, resolução e definições de workflow rodam todas sobre metadados, mudanças de comportamento são mudanças de dados, e não implantações.
**Como aplicar:** Coloque o contrato e os campos de rastreabilidade nos metadados desde o início, para que perguntas posteriores sobre versões, entradas e aprovações possam ser respondidas por consulta.

## 🔑 Principais conclusões
- Empacotar cada operação clínica como uma capacidade Lambda independente permite que as equipes façam release sem coordenar com todo o pipeline.
- Capacidades só se tornam reutilizáveis quando têm contratos, metadados, versionamento e ciclo de vida; o artigo chama o registro de arquitetura, e não de documentação.
- Separar especificações de workflow da implementação de capacidades significa que uma capacidade atende a muitos workflows, e um novo estudo é uma especificação, e não uma mudança de engenharia.
- O database lock e a produção SDTM agora rodam na plataforma, com o primeiro pacote SDTM chegando 7 dias após a primeira infusão em um paciente.
- O julgamento humano é modelado como etapas de workflow suspensas, atribuídas a papéis e auditadas, o que evitou um processo manual paralelo.
- Em escala, controle de acesso, mascaramento e observabilidade precisaram cada um de uma rearquitetura, não apenas de ajustes.
- Workflows feitos sob medida que compartilham componentes foram mais resilientes do que um workflow configurável para cada variante de lock.

## 🏗️ Lente de arquitetura
| Aspecto | Neste artigo |
|---|---|
| Domínios TOGAF | Aplicação (capacidades, o compositor, o registro, workflows); Dados (especificações, metadados, registros de rastreabilidade, datasets SDTM, políticas de mascaramento); Tecnologia (serviços AWS serverless, identidade, IAM entre contas); Negócio (o processo de database lock e seus papéis de revisão humana, descritos em nível de processo) |
| Escopo | Solução: uma plataforma de dados clínicos para um único domínio de dados, implantada sobre fundações compartilhadas e usada em centenas de estudos. Não é descrita como corporativa em toda a empresa. |
| Stakeholders e preocupações (concerns) | Programadores SDTM (autoria e reuso), gerentes de dados de estudo (marcos de lock e liberação), equipes de estudo (derivações self-service), auditores (rastreabilidade: o que produziu um valor, a partir de quais entradas, aprovado por quem), governança de dados (mascaramento e acesso) e reguladores (o formato de submissão SDTM). As preocupações incluem reuso, independência de release, escala, prazos e auditabilidade. |
| Frameworks e notações | Nenhum citado. O artigo cita dicionários clínicos (MedDRA, WHODrug) e o padrão de dados SDTM, mas nenhum framework de arquitetura nem notação de modelagem. |

### Decisões e trade-offs
- **Capacidades independentes em Lambda, com Fargate para grandes volumes:** a opção era uma aplicação única ou unidades de capacidade independentes. Os autores escolheram unidades independentes, o que dá release e reuso independentes. O custo são mais serviços, mais contratos e mais metadados para manter. O Fargate mantém o mesmo código rodando quando os limites do Lambda são excedidos.
- **Composição orientada por especificações no Step Functions:** a opção era combinações fixas por estudo, ou workflows compostos a partir de especificações. Os autores escolheram especificações. O custo é um compositor, um registro e uma camada de validação que precisam existir antes que um estudo possa ser configurado.
- **Granularidade das capacidades:** a opção era capacidades grossas ou granulares. Os autores escolheram operações clínicas granulares. O custo é que a fronteira precisa ser julgada com cuidado, já que fronteiras grossas ou finas demais criam os problemas que o artigo descreve.
- **Etapas humanas como etapas de workflow de primeira classe:** a opção era um processo manual paralelo, ou etapas humanas dentro do motor de workflow. Os autores escolheram a última, com task tokens e atribuição baseada em papéis. O custo é que o workflow precisa conseguir suspender e retomar de forma confiável.
- **Workflows de lock feitos sob medida em vez de um workflow configurável único:** a opção era um único workflow generalizado, ou workflows separados que compartilham componentes. Os autores escolheram workflows separados, o que evita regressão entre variantes. O custo é alguma duplicação de definições de workflow.
- **Design de entitlement:** a opção era um grupo de diretório por estudo, estágio e público, ou um modelo rearquitetado. Os autores rearquitetaram para evitar crescimento linear. O artigo não informa o custo do novo modelo.
- **Escopo da prova de conceito:** a opção era uma plataforma ampla primeiro, ou um problema delimitado primeiro. Os autores começaram com codificação médica porque era mensurável e exercitava todos os ingredientes necessários. O custo é que a plataforma cresceu em etapas.

### Fundamentos em que se apoia
- [Domínio de arquitetura](/pt-br/foundations/architecture-domain.md) — o artigo cobre os domínios de aplicação, dados e tecnologia, e toca em processos de negócio, o que se encaixa na divisão em quatro domínios.
- [Arquitetura de Aplicações](/pt-br/foundations/application-architecture.md) — as capacidades, o compositor, o registro e os serviços de workflow são a estrutura de aplicação do artigo.
- [Arquitetura de Dados](/pt-br/foundations/data-architecture.md) — as especificações, os metadados, os registros de rastreabilidade e a camada de governança são os ativos de dados do artigo e a gestão deles.
- [Arquitetura de Tecnologia](/pt-br/foundations/technology-architecture.md) — as escolhas de serviços AWS, o plano de identidade e os papéis entre contas são os serviços tecnológicos do artigo.
- [Capacidade de negócio](/pt-br/foundations/business-capability.md) — o artigo usa "capacidade" para uma operação clínica reutilizável, que é mais estreita do que o sentido amplo do fundamento sobre o que um negócio pode fazer.
- [Arquitetura de Solução](/pt-br/foundations/solution-architecture.md) — a plataforma do artigo abrange muitos estudos, o que estica o escopo de projeto único do fundamento.

## 🏛️ Para o Kenji
> 🔎 Contexto adicionado: Esta é a minha interpretação, não a dos autores do artigo. No trabalho de um arquiteto, o padrão se aplica sempre que uma plataforma compartilhada precisa atender a muitas variantes de um processo regulado, como uma plataforma de dados para uma linha de produtos ou um workflow reutilizável para revisões de conformidade. Para o seu MBA, é um caso claro de como governança, rastreabilidade e propriedade de capacidades se tornam decisões de arquitetura. Uma pergunta que ele levanta: quais partes dos processos da sua própria organização estão acopladas a um ciclo de release do qual não precisam?

## 📚 Plano de leitura
### Do artigo
- Composição orientada por especificações para fluxos de dados flexíveis (AWS Architecture Blog) — o post complementar do próprio artigo sobre o padrão de composição. O texto extraído não traz alvo de link, então encontre-o no post original.
- Paper do PharmaSUG 2026 sobre implantação do motor SDTM em produção — o detalhe de produção por trás da seção SDTM. O texto extraído não traz alvo de link.
- Paper do PHUSE US Connect 2026 sobre desenvolvimento de funções assistido por IA e governado pelo negócio — como os autores estendem a biblioteca de funções. O texto extraído não traz alvo de link.
- AWS for Healthcare & Life Sciences — a visão geral da AWS para este setor. O texto extraído não traz alvo de link.
### Para ir além
- Padrão de callback com task token do AWS Step Functions — como um workflow se suspende aguardando uma resposta externa e retoma.
- MedDRA e WHODrug — como esses dicionários de codificação são estruturados e por que a correspondência automatizada é difícil.
- Registros de capacidades e catálogos de serviços em platform engineering — como descoberta e contratos se mantêm precisos ao longo do tempo.

## 🔗 Conceitos
- [Arquitetura de software](/pt-br/concepts/architecture/software-architecture.md)
- [Serverless](/pt-br/concepts/cloud-infra/serverless.md)
- [Acoplamento e coesão](/pt-br/concepts/architecture/coupling-cohesion.md)
- [Metadados e catálogo de dados](/pt-br/concepts/data/metadata-catalog.md)
- [Evolução de esquema e compatibilidade de dados](/pt-br/concepts/data/schema-evolution.md)
- [Governança e qualidade de dados](/pt-br/concepts/data/data-governance-quality.md)
- [Menor privilégio e defesa em profundidade](/pt-br/concepts/security/least-privilege.md)
- [Gestão de identidade e acesso (IAM)](/pt-br/concepts/security/identity-access-management.md)
- [Durable Execution](/pt-br/concepts/backend-systems/durable-execution.md)
- [Human-in-the-loop](/pt-br/concepts/ai-ml/human-in-the-loop.md)
- [Busca semântica](/pt-br/concepts/ai-ml/semantic-search.md)
- [Observabilidade (logs, métricas, traces)](/pt-br/concepts/cloud-infra/observability.md)
- [Armazenamento de objetos](/pt-br/concepts/cloud-infra/object-storage.md)
- [Fila de mensagens e mensageria assíncrona](/pt-br/concepts/backend-systems/message-queue.md)
- [Arquitetura orientada a eventos](/pt-br/concepts/architecture/event-driven-architecture.md)
- [API e design de API](/pt-br/concepts/architecture/api-design.md)
- [Arquitetura composável](/pt-br/concepts/architecture/composable-architecture.md)
