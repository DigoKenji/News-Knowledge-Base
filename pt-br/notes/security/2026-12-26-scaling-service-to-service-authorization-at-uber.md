---
type: Article Summary
title: Escalando a autorização serviço-a-serviço na Uber
description: Na escala da Uber, o difícil na autorização é gerenciar o ciclo de vida das políticas, e não a decisão da política em si.
resource: https://www.uber.com/us/en/blog/service-to-service-authorization/
tags:
- security
- iam
- zero-trust-architecture
- authentication-authorization
- least-privilege
- shadow-testing
- canary-deploy
- blast-radius
- ci-cd
- policy-as-code
- identity-access-management
- observability
- service-mesh
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-26T06:47:00-03:00'
sources:
- resource: https://www.uber.com/us/en/blog/service-to-service-authorization/
  title: Scaling Service-to-Service Authorization at Uber
  author: Yangmin Zhu, Amogh Budhkar, Gustavo Ciotto Pinton, Matt Mathew
status: stable
source_url: https://www.uber.com/us/en/blog/service-to-service-authorization/
source: Uber Engineering
source_type: blog
published: '2026-12-18'
domain: security
subdomain: iam
concepts:
- zero-trust-architecture
- authentication-authorization
- least-privilege
- shadow-testing
- canary-deploy
- blast-radius
- ci-cd
- policy-as-code
- identity-access-management
- observability
- service-mesh
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/442baf74172d8184a44ceccbc32fc0f3
lang: pt-br
translation_of: /notes/security/2026-12-26-scaling-service-to-service-authorization-at-uber.md
---

# Escalando a autorização serviço-a-serviço na Uber

## 🎯 Tese central
Na escala da Uber, a parte difícil da autorização serviço-a-serviço é gerenciar o ciclo de vida da política (descobrir dependências reais, liberar políticas com segurança e mantê-las com o menor privilégio ao longo do tempo), e não a decisão da política em si.

## 🧭 Por que o autor escreveu
O post anterior da Uber nesta série transformou a identidade de workload em um serviço de plataforma, o que estabelece quem está fazendo a conexão, mas não se essa conexão deveria ser permitida. Impor autorização em milhares de workloads de longa duração, muitos dos quais tinham dependências que nunca foram totalmente documentadas, arrisca uma interrupção em produção a cada aresta ausente. Se a tese estiver certa, a autorização precisa ser projetada com o mesmo rigor de um pipeline de deploy em produção: telemetria primeiro, rollout em etapas e rollback.

## Introdução
Autenticação responde qual workload está se conectando. A autorização adiciona uma segunda camada de defesa em uma arquitetura Zero Trust, restringindo quais serviços de destino uma identidade de workload autenticada pode alcançar, segundo a política. O ponto do artigo é que avaliar uma política é a parte fácil. Determinar o que a política deve conter é difícil, porque milhares de workloads se comunicavam há anos, nem todas as dependências eram conhecidas por seus donos, e algumas só apareciam durante fluxos de negócio ou operacionais pouco frequentes. Deixar de fora uma relação legítima poderia transformar a imposição em uma interrupção. O artigo explica como a Uber descobriu relações a partir do comportamento de produção, introduziu e evoluiu políticas com segurança, tirou o peso das equipes de aplicação e escalou a imposição central para mais de 3 milhões de decisões de autorização por segundo.

#### Autorização Zero Trust
> 🔎 Contexto adicionado: Zero Trust significa nenhuma confiança implícita com base na localização na rede.

Aqui, um chamador que já foi autenticado ainda precisa de uma política explícita que permita alcançar um determinado destino. O artigo trata a autorização como um controle separado da autenticação, então uma identidade válida não é automaticamente uma identidade permitida.

### Arquitetura
O service mesh vincula uma identidade de workload a cada conexão de saída e configura mutual TLS (mTLS) entre o chamador e o destino. No host de destino, o Envoy recebe a conexão autenticada, extrai a identidade verificada do chamador e aplica a política do workload de destino com o filtro de rede RBAC dele.

> 🔎 Contexto adicionado: Envoy é um proxy que trata o tráfego de rede em nome dos workloads de um host. RBAC aqui significa controle de acesso baseado em papéis, aplicado às conexões de rede com base na identidade do chamador.

#### Criação e distribuição de políticas
As políticas de autorização são escritas no Charter, o sistema interno de gestão de políticas da Uber, para que os donos de serviços possam dizer quais workloads podem chamar seus serviços sem precisar aprender a configuração do Envoy. As políticas do Charter são distribuídas pelo sistema de distribuição de configurações da Uber aos Envoy Managers em toda a frota.

#### Envoy Manager e o mapa serviço-porta
O Envoy Manager combina cada política com o conhecimento de quais workloads rodam em cada host e em quais portas escutam, e então traduz o resultado em configuração RBAC do Envoy. Para cada conexão de entrada, o Envoy identifica o workload de destino, avalia a política dele contra a identidade verificada do chamador e encaminha a conexão somente quando ela está autorizada. Figura 1: no host de destino, o mTLS de entrada chega ao Envoy, que roteia para o Workload C (portas 8000, 8001) ou D (portas 9000, 9001). O Envoy Manager configura o Envoy a partir das políticas de autorização mais um mapa serviço-porta.

> ❌ **Anti-padrão — exigir que os donos de serviços escrevam configuração do Envoy:** As equipes editariam regras de proxy diretamente. **Por que as pessoas fazem isso:** Não declarado no artigo. **Consequência:** Não declarado no artigo; o design do artigo evita isso ao colocar a política no Charter. **Correção:** Manter a linguagem de política no nível do dono do serviço e deixar um tradutor, como o Envoy Manager, produzir a configuração do proxy.

## Criando políticas de autorização em escala
Milhares de workloads da Uber já se comunicavam há anos. Algumas dependências eram bem conhecidas, mas muitos caminhos de chamada tinham se acumulado ao longo de mais de uma década de evolução na arquitetura orientada a serviços, e outros só apareciam sob condições específicas, como jobs agendados, fluxos operacionais ad hoc ou processos trimestrais. Pedir a cada dono que listasse todos os chamadores legítimos era impraticável, e deixar de fora uma dependência poderia causar uma interrupção assim que a imposição começasse. Então a equipe criou políticas candidatas a partir dos padrões de comunicação de produção existentes, em vez de escrevê-las à mão.

> ❌ **Anti-padrão — enumeração manual de chamadores:** Cada dono de serviço lista de memória todos os chamadores legítimos. **Por que as pessoas fazem isso:** Não declarado no artigo; é a primeira abordagem óbvia quando não existe inventário. **Consequência:** Dependências que aparecem só em condições raras são esquecidas, e uma omissão vira uma interrupção quando a regra é imposta. **Correção:** Derivar a lista de chamadores do tráfego de produção observado e depois pedir que os donos a revisem.

### Aprendendo com o tráfego de produção
A equipe primeiro ativou o RBAC do Envoy em modo sombra em todos os workloads e analisou os logs de conexão. No modo sombra, a política é avaliada e as negações são registradas, mas o tráfego não é bloqueado. Os logs por conexão, na escala da Uber, excediam o que a infraestrutura de logging conseguia ingerir de forma sustentável para análise em toda a frota, então a equipe passou a usar principalmente métricas agregadas no M3, a plataforma de métricas da Uber. Os agregados ainda capturam as relações de chamadores autenticados necessárias para gerar a política, ao mesmo tempo que reduzem bastante o volume de telemetria.

A janela de observação foi uma decisão de negócio, não um lookback arbitrário. Viagens e entregas geram tráfego continuamente, mas pagamentos mensais, relatórios trimestrais, jobs agendados e fluxos ad hoc seguem cadências muito diferentes. A equipe escolheu uma janela de vários meses para capturar tanto os processos contínuos quanto os infrequentes antes de gerar as políticas candidatas.

A análise em toda a frota também expôs padrões que nenhum dono de workload individual conseguia ver (Figura 2):
- Padrão A: um serviço de produto típico com menos de 20 chamadores.
- Padrão B: um HealthCheck do MySQL sondando mais de 2000 instâncias MySQL (fan-out). Alguns sistemas de infraestrutura fazem fan-out para muitos serviços para coletar informações operacionais ou atuam como proxies compartilhados.
- Padrão C: mais de 3000 workloads chamando um Config Service (fan-in). Alguns sistemas têm fan-in alto porque fornecem configuração, validação ou infraestrutura comum.

Essas relações podiam ser contínuas, periódicas ou totalmente sob demanda. A equipe trabalhou com os donos desses sistemas, mais de 15 equipes de plataforma que abrangem armazenamento, build e outras infraestruturas, para modelar explicitamente os padrões comuns. Relações como a replicação interna do MySQL ou o monitoramento de saúde de muitos clusters Apache Cassandra foram então codificadas uma única vez, em vez de serem redescobertas e mantidas para cada instância.

> ❌ **Anti-padrão — redescobrir relações comuns por instância:** Cada banco de dados ou cluster ganha sua própria regra mantida à mão para o mesmo tráfego compartilhado. **Por que as pessoas fazem isso:** Não declarado no artigo. **Consequência:** As regras divergem e precisam ser mantidas muitas vezes. **Correção:** Modelar o padrão compartilhado uma vez, com a equipe de plataforma dona dele, e reutilizá-lo entre as instâncias.

### Encontrando uma linha de base de política gerenciável
A granularidade foi uma decisão de design importante. A autorização no nível de cada API de serviço foi considerada primeiro, mas, com mais de 100.000 APIs, isso criaria um overhead significativo de gestão de políticas. O limite padrão passou a ser o serviço e o ambiente, com políticas mais granulares adicionadas somente quando a restrição extra justificava o custo operacional.

> ❌ **Anti-padrão — granularidade de política por API como padrão:** Cada API recebe sua própria regra de acesso. **Por que as pessoas fazem isso:** Não declarado no artigo; parece a opção mais precisa. **Consequência:** Com mais de 100.000 APIs, há uma grande carga de gestão de políticas com pouco ganho para a maioria delas. **Correção:** Usar o serviço e o ambiente como limite de referência e apertar apenas onde a criticidade do ativo ou o risco de negócio justificar.

A Figura 3 mostra o fluxo de geração: observar o tráfego de produção no modo sombra do Envoy, agregar as relações de acesso no M3, gerar uma política de referência para o workload alvo (ALLOW chamadores 1..N) e, então, executar a validação em modo sombra antes do deploy em produção. Fluxos automatizados aplicaram as mesmas decisões a todos os sistemas, de modo que a telemetria se transformou em políticas de referência candidatas de forma consistente em toda a frota. À medida que a cobertura cresceu e as políticas foram refinadas, as métricas de negações em modo sombra convergiram para zero.

A lição principal é que a autorização não pode depender de milhares de equipes refazendo à mão anos de dependências. A plataforma precisa transformar o comportamento de produção em uma linha de base de menor privilégio gerenciável, automaticamente.

## Liberando políticas de acesso com segurança
Uma política logicamente correta ainda pode causar uma interrupção ao ser implantada em um ecossistema em evolução. Uma dependência pouco usada ou um padrão de tráfego inesperado poderia fazer chamadas legítimas serem negadas. Na escala da Uber, transformar uma política em decisão de bloqueio virou um problema de confiabilidade tanto quanto de segurança.

### Estabelecendo prontidão antes da imposição
Antes de um workload passar do modo sombra para a imposição, a equipe introduziu verificações de prontidão. A geração de políticas era pausada, e a equipe verificava se as negações em modo sombra tinham convergido para zero e se nenhuma negação havia aparecido durante um período de lookback definido. No início do rollout, uma pessoa revisava a política gerada e a telemetria dela antes da imposição. A adoção foi feita em etapas, por nível de criticidade de negócio e por organização, para que sistemas de menor risco ensinassem a equipe antes que os mais críticos fossem alterados.

> ❌ **Anti-padrão — impor antes de verificar a prontidão:** Trocar um workload do modo sombra para bloqueio assim que a política é gerada. **Por que as pessoas fazem isso:** Não declarado no artigo. **Consequência:** A própria leitura do artigo é que uma única relação legítima ausente pode transformar a imposição em uma interrupção de produção. **Correção:** Exigir zero negações em modo sombra durante um período de lookback definido, mais revisão humana, antes da imposição.

### Tratando mudanças de política como deploys
A imposição seguiu os mesmos princípios de um deploy de produção de alto risco. A Uber opera em várias zonas em várias regiões, então as mudanças foram liberadas de forma incremental: primeiro uma zona canário e depois uma zona por vez pelo sistema de distribuição de configurações (Figura 4: a Política v1 e a v2 entram em um Policy Simulator, um Policy Deployer leva a v2 para a zona canário e depois para a Região 1 Zona 1, Zona 2, até a Região N Zona M; o delta da v2 contra a v1 na métrica de negações é monitorado, e novas negações disparam o rollback).

Cada rollout era monitorado quanto a novas negações de autorização. Se uma mudança introduzisse negações, o rollout parava e fazia rollback automaticamente enquanto o dono do serviço era notificado. Os tempos de bake entre as zonas dependiam da criticidade de negócio, com validação mais longa para sistemas mais críticos.

Para mudanças em políticas impostas, especialmente remoções de chamadores, a equipe acrescentou uma fase de simulação. A política proposta era avaliada contra o tráfego histórico, e os chamadores potencialmente impactados eram apresentados antes do rollout para que pudessem ser reconhecidos explicitamente. Também foi mantido um mecanismo de emergência para desativar a autorização rapidamente. A etapa de simulação é descrita em um post separado da Uber sobre determinismo e segurança nas mudanças de políticas de IAM.

> 🔎 Contexto adicionado: Bake time é uma pausa em cada etapa de um rollout, durante a qual a mudança é observada antes de ser estendida. Monitoramento de negações significa contar as requisições que a nova política rejeita e comparar essa contagem com a versão anterior.

### Aprendendo com cicatrizes de produção
Os controles não conseguiam prever todos os comportamentos. Um serviço teve mais de três meses de observação limpa, mas uma campanha publicitária disparada manualmente introduziu um caminho de chamada que nunca tinha aparecido naquela janela. A lição é que o histórico é uma forte evidência para uma política, mas não pode garantir que toda a atividade de negócio futura já foi vista.

> ❌ **Anti-padrão — tratar uma janela de observação limpa como prova completa:** Concluir que uma política é definitiva porque meses de tráfego não mostraram negações. **Por que as pessoas fazem isso:** Não declarado no artigo; a janela limpa era a evidência que a equipe tinha. **Consequência:** Uma campanha ou outro fluxo raro atinge um caminho que a política nunca permitiu. **Correção:** Usar o tráfego histórico como evidência, manter o monitoramento e o caminho de rollback, e esperar falhas ocasionais.

A equipe também encontrou um modo de falha no nível da plataforma. Atualizar a configuração do RBAC do Envoy podia drenar conexões de longa duração na filter chain afetada. Uma mudança de política ampla poderia, portanto, causar churn de conexões em milhares de hosts em segundos, com picos de latência para sistemas com estado.

A correção teve três partes:
- Manter múltiplas versões da política para que as conexões existentes possam continuar com a configuração anterior.
- Tornar a tradução da política determinística. Se a mesma entrada produzisse uma ordenação diferente dos chamadores, o Envoy poderia tratá-la como uma nova versão, mesmo sem mudança na intenção de autorização. A ordenação estável eliminou essas atualizações espúrias e suas drenagens de conexão.
- Tratar remoções de forma diferente de adições. Atualizações aditivas podem esperar a propagação normal, enquanto remoções de chamadores ignoram o agrupamento de versões para que o acesso seja revogado prontamente.

A lição mais ampla: o rollout de políticas de acesso precisa, no mínimo, do mesmo rigor de engenharia que o deploy de software.

## Mantendo as políticas de autorização relevantes
Criar e impor com segurança uma política inicial não é o fim. Workloads, dependências e prioridades de negócio continuam mudando, então o menor privilégio precisa ser mantido ao longo do tempo, e não tratado como uma migração pontual.

À medida que os sistemas de geração e rollout amadureceram, as equipes de serviço passaram a depender cada vez mais de automação para suas políticas de referência iniciais. A revisão humana passou a confirmar sobretudo que os chamadores esperados estavam presentes, usando boa parte dos mesmos dados de tráfego que a automação usava. Com a validação em modo sombra, limiares de zero negações e rollout em etapas criando confiança, a equipe passou para o deploy totalmente automatizado das políticas de referência iniciais. A revisão humana continua para mudanças incrementais posteriores, como novas integrações de serviços, em que o escopo é mais restrito e o acesso pretendido é mais claro.

> ❌ **Anti-padrão — identidades curinga que concedem uma classe inteira de serviços:** Escrever uma identidade como `spiffe://…/services/*` para que uma única regra cubra muitos chamadores. **Por que as pessoas fazem isso:** Não declarado no artigo. **Consequência:** A linha de base é enfraquecida silenciosamente, porque uma regra admite serviços que ninguém revisou. **Correção:** Rejeitar concessões no estilo curinga no sistema de políticas, como o Charter faz aqui.

Os guardrails do Charter impedem que mudanças enfraqueçam a linha de base. Eles rejeitam identidades SPIFFE malformadas e bloqueiam permissões excessivamente amplas, como concessões no estilo curinga para uma classe inteira de serviços. Os donos de serviço ainda podem gerenciar as próprias políticas, mas cada mudança permanece dentro de um modelo de segurança definido.

Dicas voltadas ao desenvolvedor ajudam as equipes a perceber mudanças de autorização mais cedo. Linters detectam mudanças de código que acrescentam novos caminhos de chamada serviço-a-serviço e avisam o desenvolvedor de que a política de autorização talvez precise ser atualizada. Isso ajuda durante a code review e reduz a chance de uma nova integração ir para produção sem a respectiva política de acesso.

> ❌ **Anti-padrão — permissões obsoletas que nunca são removidas:** Chamadores que deixaram de existir ou de chamar continuam permitidos indefinidamente. **Por que as pessoas fazem isso:** Não declarado no artigo. **Consequência:** As políticas se afastam das dependências reais e mantêm um acesso que já não é necessário. **Correção:** Identificar chamadores inativos por um período definido e recomendar a remoção deles. O artigo diz que esse fluxo de trabalho está sendo ampliado.

A Figura 5 mostra o volume de solicitações de revisão de políticas de 25 de outubro a 7 de novembro. Os picos diários ficaram em torno de 30 a 90 solicitações, e o maior, acima de 90, ocorreu por volta de 4 de novembro. A equipe acompanha o volume de revisões e a latência de aprovação junto com os benefícios de segurança para avaliar onde uma autorização mais restrita vale o custo operacional. Todo workload atende à mesma linha de base, e granularidade extra e rigor de revisão são adicionados onde a criticidade do ativo e o risco de negócio justificarem.

## Conclusão
A conclusão do artigo é que a decisão da política foi a parte fácil. O trabalho mais difícil foi construir os sistemas ao redor dela, para que a autorização serviço-a-serviço permanecesse segura, escalável e sustentável.

Três lições se destacam:
- **A parte difícil da autorização é gerenciar o seu ciclo de vida.** Descobrir relações legítimas, traduzi-las em políticas gerenciáveis e apertar o menor privilégio conforme os sistemas mudam precisam acontecer sem que milhares de equipes mantenham tudo à mão.
- **A autorização precisa de infraestrutura confiável quando avalia cada conexão.** Geração, tradução, distribuição e imposição podem perturbar o tráfego ao vivo, então as mudanças precisam de um rigor de CI/CD pelo menos tão forte quanto o dos deploys de aplicações, com simulação, rollout incremental, monitoramento, rollback e controles de blast radius.
- **Segurança em escala precisa de automação central com envolvimento humano seletivo.** Automatize as partes repetitivas e de alta confiança, ofereça guardrails fortes e feedback ao desenvolvedor, e reserve a revisão humana para mudanças em que intenção ou risco exijam julgamento.

A Figura 6 é um dashboard que mostra um máximo de 3.55M decisões de autorização por segundo e 255.9k chamadores em políticas. O texto dá a mesma escala como mais de 3.5 milhões de decisões por segundo e mais de 255.000 chamadores, após quatro anos de trabalho. Em seguida, a equipe está estendendo a base em direção à delegação verificável (qual agente está atuando, em nome de quem e com que autoridade), ao contexto de execução e à autorização dinâmica para fluxos de trabalho agênticos.

## 🧠 Modelos mentais

### Ciclo de vida acima da decisão
**O modelo:** Na autorização serviço-a-serviço, avaliar uma regra é barato. As partes caras são encontrar as regras certas, mudá-las com segurança e mantê-las atualizadas.
**Como aplicar:** Ao estimar um projeto de autorização, concentre a maior parte do esforço em descoberta, rollout e manutenção, e não em escrever o motor de políticas.

### Mudanças de política são deploys de produção
**O modelo:** Uma política de acesso que pode bloquear tráfego ao vivo merece o mesmo staging, canário, monitoramento e rollback do código de aplicação. O artigo observa que o rollout de uma política de acesso precisa de pelo menos o mesmo rigor de um deploy de software.
**Como aplicar:** Simule a mudança contra o histórico, libere uma zona por vez com tempos de bake e acompanhe a métrica de negações em cada etapa. Mantenha uma desativação de emergência.

### Evidência, não garantias
**O modelo:** O tráfego histórico é uma forte evidência para uma política, mas não pode provar que atividades de negócio futuras já foram observadas.
**Como aplicar:** Mantenha a janela de observação ligada ao ritmo real do negócio, e mantenha monitoramento e rollback ativos após a imposição.

### Automatize o que é confiável, mantenha humanos no julgamento
**O modelo:** A automação central cuida do trabalho repetitivo e de alta confiança, enquanto a revisão humana fica reservada para mudanças em que intenção ou risco exigem julgamento.
**Como aplicar:** Automatize a geração e o deploy de linhas de base assim que as negações em modo sombra forem zero, e mantenha a revisão humana para mudanças incrementais posteriores, como novas integrações.

## 🔑 Principais conclusões
- Descobrir dependências reais a partir do tráfego de produção, por meio do modo sombra e das métricas agregadas do M3, foi a base das políticas candidatas, em vez de uma enumeração manual pelos donos.
- A granularidade foi definida por padrão no nível de serviço e ambiente, porque políticas por API em mais de 100.000 APIs geravam sobrecarga de gestão demais.
- A imposição esperou por verificações de prontidão: as negações em modo sombra convergiram para zero e permaneceram assim por um período de lookback definido, com revisão humana no início.
- Mudanças de política foram liberadas como deploys, começando por uma zona canário, com simulação, monitoramento de negações e rollback automático.
- Mudanças de configuração do Envoy podem drenar conexões de longa duração, então a equipe manteve múltiplas versões da política, tornou a tradução determinística e deixou as remoções ignorarem o agrupamento.
- O menor privilégio é um processo contínuo: os guardrails do Charter bloqueiam identidades curinga, linters sinalizam novos caminhos de chamada e chamadores inativos são marcados para remoção.

## 🏛️ Para o Kenji
*Esta é uma interpretação, não a do autor.* Isso se aplica diretamente a trabalhos de arquitetura que introduzem imposição em um parque existente, em que o mapa de dependências está incompleto. O artigo sugere tratar o rollout de autorização como um ciclo de vida com telemetria, staging e rollback próprios, e isso vale ser levado para qualquer roadmap de Zero Trust. Como você definiria o limite de um serviço de plataforma compartilhado do qual muitos consumidores dependem, de modo que a política dele continue revisável sem se tornar um gargalo para as equipes que o possuem?

## 📚 Plano de leitura

### Do artigo
- [primeiro blog desta série](https://www.uber.com/us/en/blog/scaling-workload-authentication/) — o lado da autenticação: como a identidade de workload virou uma solução de plataforma.
- [Charter](https://www.uber.com/us/en/blog/attribute-based-access-control-at-uber/) — como os donos de serviço expressam políticas e como funciona o controle de acesso baseado em atributos da Uber.
- [sistema de distribuição de configurações](https://www.uber.com/se/en/blog/how-we-unified-configuration-distribution-across-systems-at-uber/) — como as mudanças de política chegam aos Envoy Managers em toda a frota.
- [M3](https://www.uber.com/us/en/blog/m3/) — a plataforma de métricas que carregou as relações agregadas de chamadores.
- [adicionando determinismo e segurança às mudanças de políticas de IAM da Uber](https://www.uber.com/us/en/blog/adding-determinism-and-safety-to-uber-iam-policy-changes/) — a fase de simulação para mudanças em políticas impostas.

### Para ir além
- RBAC do Envoy e o modelo de service mesh: o mecanismo no nível do proxy por trás da imposição descrita aqui.
- Modo sombra e deploy canário como técnicas de release: o padrão geral por trás da sequência de rollout.
- Menor privilégio e policy as code: os princípios por trás da linha de base e dos guardrails.

## 🔗 Conceitos
- [Arquitetura zero-trust](/pt-br/concepts/security/zero-trust-architecture.md)
- [Autenticação vs autorização](/pt-br/concepts/security/authentication-authorization.md)
- [Menor privilégio e defesa em profundidade](/pt-br/concepts/security/least-privilege.md)
- [Teste sombra (shadow testing)](/pt-br/concepts/software-engineering/shadow-testing.md)
- [Deploy canário / blue-green](/pt-br/concepts/software-engineering/canary-deploy.md)
- [Blast radius](/pt-br/concepts/software-engineering/blast-radius.md)
- [Integração contínua e entrega contínua (CI/CD)](/pt-br/concepts/software-engineering/ci-cd.md)
- [Policy as code](/pt-br/concepts/cloud-infra/policy-as-code.md)
- [Gestão de identidade e acesso (IAM)](/pt-br/concepts/security/identity-access-management.md)
- [Observabilidade (logs, métricas, traces)](/pt-br/concepts/cloud-infra/observability.md)
- [Service mesh](/pt-br/concepts/cloud-infra/service-mesh.md)
