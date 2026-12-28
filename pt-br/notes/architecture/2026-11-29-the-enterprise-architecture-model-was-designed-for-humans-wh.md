---
type: Article Summary
title: O Modelo de Arquitetura Empresarial Foi Projetado para Humanos. O Que Acontece Quando Seus Principais Consumidores São Agentes?
description: A arquitetura empresarial deve migrar da modelagem abrangente para um contexto conectado, provisionado por tarefa, tanto para pessoas quanto para agentes de IA.
resource: https://www.architectureandgovernance.com/uncategorized/the-enterprise-architecture-model-was-designed-for-humans-what-happens-when-its-primary-consumers-are-agents
tags:
- architecture
- enterprise-architecture
- ai-agent
- context-engineering
- adr
- architecture-diagrams
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-11-29T06:47:00-03:00'
sources:
- resource: https://www.architectureandgovernance.com/uncategorized/the-enterprise-architecture-model-was-designed-for-humans-what-happens-when-its-primary-consumers-are-agents
  title: The Enterprise Architecture Model Was Designed for Humans. What Happens When Its Primary Consumers Are Agents?
  author: Holt Hackney
status: stable
source_url: https://www.architectureandgovernance.com/uncategorized/the-enterprise-architecture-model-was-designed-for-humans-what-happens-when-its-primary-consumers-are-agents
source: Architecture & Governance Magazine
source_type: blog
published: '2026-11-27'
domain: architecture
subdomain: enterprise-architecture
concepts:
- ai-agent
- context-engineering
- adr
- architecture-diagrams
- ontology
- architecture-governance
selected_by: architecture-lane
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/427baf74172d81669598c74a5f5096ed
lang: pt-br
translation_of: /notes/architecture/2026-11-29-the-enterprise-architecture-model-was-designed-for-humans-wh.md
---

## 🎯 Tese central
A arquitetura empresarial deve migrar da modelagem abrangente para um contexto conectado, provisionado para cada tarefa, tanto para pessoas quanto para agentes de IA.

## 🧭 Por que o autor escreveu
A arquitetura empresarial tem se organizado em torno de modelos que humanos conseguem navegar, o que deixa grande parte do conhecimento arquitetural em documentos, discussões e registros de decisão fora do repositório. O autor, Renjith Madathum Padikkal, Principal Enterprise Architect na AstraZeneca, diz que as opiniões expressas são exclusivamente suas, e argumenta que agentes de IA conseguem seguir conexões entre esse conhecimento disperso. Se ele estiver certo, um repositório deve ser avaliado menos pelo quão completamente modela a empresa e mais pelo quão bem conecta e provisiona contexto para quem, ou o que, estiver fazendo o trabalho.

## Abertura: o equilíbrio entre abrangência e simplicidade
O artigo enquadra a arquitetura empresarial como um trade-off: uma representação precisa ser abrangente o bastante para apoiar decisões, mas simples o bastante para ser compreendida. A profissão respondeu com modelos, pontos de vista, abstrações, metamodelos e visualizações, o que faz sentido enquanto humanos são os principais consumidores, segundo o autor. As pessoas têm atenção finita, então um modelo que contivesse todos os detalhes raramente seria útil como uma única visão. O conhecimento que ficou fora dos modelos era, nas palavras do autor, uma restrição prática, e não uma falha da disciplina.

### Modelos de arquitetura empresarial
Os modelos representam aplicações, capacidades, integrações, plataformas tecnológicas e processos de negócio, para que arquitetos consigam navegar pela complexidade e comunicar intenções. Os pontos de vista selecionam o que cada leitor vê, e a abstração oculta detalhes que o leitor não precisa. O ponto do artigo é que essas ferramentas são moldadas pelos limites cognitivos humanos.
> 🔎 Contexto adicionado: um metamodelo é o esquema que define quais tipos de elemento e de relacionamento um modelo pode conter.

### Repositório de arquitetura
Repositórios tradicionalmente se concentram em representações estruturadas da empresa. É ali que os modelos acima são guardados, e eles dão suporte à governança e à análise. A crítica do artigo diz respeito ao escopo, não à finalidade: o repositório guarda a estrutura, mas não o conjunto mais amplo do conhecimento arquitetural.
> 🔎 Contexto adicionado: "repositório", aqui, significa um armazenamento de modelos de arquitetura, e não um repositório de código-fonte.

## Agentes têm uma relação diferente com o contexto
Modelos de IA conseguem pesquisar, sintetizar, interpretar e raciocinar sobre múltiplas fontes. Conectados a ferramentas e informações, eles recuperam evidências, seguem relacionamentos e montam o que uma tarefa precisa, o que o autor contrasta com um humano navegando por um repositório. O exemplo trabalhado é um agente projetando uma integração entre duas aplicações corporativas. Ele precisa do panorama de aplicações, dos padrões de integração, dos padrões tecnológicos, das restrições de segurança, das decisões passadas, dos contratos de interface e dos desenhos de solução, que podem estar espalhados por dezenas de artefatos.

### Agente de IA
O agente do artigo é um modelo conectado a ferramentas que explora um problema, recupera evidências e monta as informações para a tarefa em mãos. Seu uso de contexto é fundamentalmente diferente do de uma pessoa navegando por visões. O exemplo de integração mostra por quê: a tarefa precisa de muitos artefatos ao mesmo tempo, e não de um único documento.
> 🔎 Contexto adicionado: veja o conceito ai-agent; um agente é um sistema no qual um modelo escolhe, passo a passo, ações com ferramentas em direção a um objetivo.

### Contexto conectado
O autor observa que um diagrama de arquitetura convencional é um bom ponto de partida, mas dificilmente contém tudo. O contexto relevante pode ser um registro de decisão, um HLD (um documento de design de alto nível para uma solução), uma especificação de API, um repositório, uma discussão técnica ou uma observação operacional. A oportunidade está em permitir que o agente acesse, navegue e sintetize o contexto conectado em torno das entidades relevantes.

> ❌ **Anti-padrão — contexto apenas com diagrama:** dar a um agente um diagrama ou um inventário de aplicações e tratar isso como a arquitetura. **Por que as pessoas fazem isso:** o artigo não diz; um diagrama ou inventário costuma ser o artefato que um repositório já guarda (minha leitura). **Consequência:** o agente perde decisões, restrições e contratos mantidos em outros lugares, de que o artigo diz que ele precisaria. **Correção:** conecte cada entidade aos documentos, decisões e evidências que a explicam.

## O modelo já não é toda a representação do conhecimento
Modelos estruturados continuam essenciais. Eles dão a base para identificar entidades, estabelecer relacionamentos, navegar por dependências, dar suporte à governança e viabilizar análises. Sem estrutura, o conhecimento empresarial vira uma coleção ingerenciável de documentos. Mas a estrutura não precisa ser a única representação: uma aplicação pode ser uma entidade estruturada e, ao mesmo tempo, estar ligada aos documentos, decisões, evidências, premissas, restrições e observações que a explicam.

### Modelo estruturado e conhecimento conectado
Parte do conhecimento pode ser modelada formalmente, e o restante pode permanecer em sua forma original, com conexões significativas às entidades relevantes. O autor diz que a distinção importa porque o objetivo não é converter cada documento em um elemento de modelagem. O objetivo é um corpo conectado de contexto empresarial que preserve o que os modelos estruturados fazem bem, ao mesmo tempo que torna acessível o conhecimento mais amplo. Ele acrescenta que a IA pode criar essas conexões em uma escala que abordagens predominantemente manuais têm dificuldade de alcançar.

> ❌ **Anti-padrão — converter cada documento em um elemento de modelo:** transformar cada decisão, documento e observação em elementos formais de modelagem. **Por que as pessoas fazem isso:** o artigo não diz; uma representação uniforme parece organizada (minha leitura). **Consequência:** o artigo não afirma nenhuma; o custo implícito é o esforço de modelagem para cada artefato, o que deixa de qualquer forma muito conhecimento fora do modelo. **Correção:** modele as entidades que precisam de estrutura e conecte o restante em sua forma original.

## Forneça contexto para a tarefa, não apenas para quem visualiza
Se humanos e agentes consomem o conhecimento de formas diferentes, pergunta o autor, os repositórios devem repensar como provisionam a informação. Um humano explorando um panorama pode precisar de um mapa de capacidades, de um panorama de aplicações, de um diagrama de dependências e de um resumo de direção. Um agente que executa uma revisão de arquitetura pode precisar de padrões aprovados, decisões relevantes, restrições de design, padrões tecnológicos, evidências, dependências e questões não resolvidas. O contexto pode ser compartilhado, mas sua montagem deve refletir o consumidor e a tarefa. O princípio de design é enunciado em negrito: **Forneça contexto para a tarefa, não apenas para quem visualiza.** Isso exige mais do que recuperação de documentos, porque o contexto precisa ser conectado, governado, consciente de permissões, sustentado por evidências e montado dinamicamente. O autor conclui que o provisionamento de contexto se torna uma capacidade arquitetural por si só.

### Provisionamento de contexto
Provisionamento de contexto é montar, para um consumidor e uma tarefa, o conhecimento conectado de que esse consumidor precisa, em uma forma que ele consiga usar. O contraste é com uma visão fixa construída para cada espectador. Como a montagem depende de permissões e de governança, o autor a trata como algo que a arquitetura deve projetar, e não apenas como um recurso de recuperação.
> 🔎 Contexto adicionado: isso se aproxima da engenharia de contexto (context engineering), a disciplina de escolher o que um modelo vê em cada chamada. O artigo não usa esse termo.

### Confiança em artefatos recuperados
Agentes precisam distinguir arquitetura aprovada de propostas, observações de premissas e informação atual de conhecimento potencialmente desatualizado. Não devem tratar todo artefato recuperado como autoritativo. Por isso, status e atualidade precisam acompanhar o artefato, e não ser adivinhados pelo leitor.

> ❌ **Anti-padrão — tratar todo artefato recuperado como autoritativo:** um agente que cita uma proposta ou um design antigo como a arquitetura atual. **Por que as pessoas fazem isso:** o artigo não diz; a recuperação devolve texto relevante, e é fácil confundir relevância com aprovação (minha leitura). **Consequência:** o artigo não afirma nenhuma; o risco implícito é a tomada de decisões apoiada em material não aprovado ou desatualizado. **Correção:** registre status, origem e atualidade de cada artefato para que o consumidor possa ponderá-lo.

## Rumo a uma infraestrutura de contexto voltada a agentes
O autor diz que uma abordagem agent-first não significa arquitetura com os humanos em segundo plano, nem abandonar a modelagem consolidada. Significa projetar o contexto empresarial com o consumo por agentes como uma consideração de primeira classe. Repositórios poderiam evoluir de representações mantidas manualmente para infraestruturas de contexto conectado que apoiem tanto a compreensão humana quanto o trabalho agêntico. As implicações atingem design de solução, revisões de arquitetura, desenvolvimento de software, avaliações tecnológicas e análise de impacto. O argumento final é que o papel da Arquitetura Empresarial vai além de manter modelos e inclui estabelecer as estruturas, conexões, governança e provisionamento pelos quais pessoas e agentes usam o conhecimento. A última frase pergunta "quão efetivamente podemos tornar seu conhecimento disponível para as pessoas e os agentes responsáveis por compreendê-lo, projetá-lo e evoluí-lo."

### Design voltado a agentes
O conceito é projetar o contexto pensando, desde o início, no consumo por agentes, sem deixar de lado a compreensão humana. O artigo é explícito ao dizer que isso não rejeita a modelagem. O teste que ele sugere é se um agente consegue encontrar o conhecimento conectado de que uma tarefa precisa.

> ❌ **Anti-padrão — arquitetura com humanos em segundo plano:** projetar o repositório apenas para agentes e descartar os modelos que as pessoas usam. **Por que as pessoas fazem isso:** o artigo não diz. **Consequência:** o artigo não afirma nenhuma; ele rejeita explicitamente essa direção. **Correção:** mantenha os modelos consolidados e construa o contexto conectado ao lado deles.

### Ciclo contínuo de evidências
O trabalho feito por agentes e equipes pode gerar novas evidências e conhecimento arquitetural. Essa produção pode ser avaliada e incorporada ao contexto em evolução, o que o autor descreve como uma possível relação contínua entre o contexto empresarial e o trabalho que muda a empresa. Ele apresenta isso como uma possibilidade, não como um mecanismo estabelecido.

## 🧠 Modelos mentais
### Provisionar para a tarefa
**O modelo:** o mesmo conhecimento empresarial deve ser montado de forma diferente para cada consumidor e tarefa, em vez de ser mostrado uma única vez a todos os espectadores.
**Como aplicar:** antes de construir uma visão ou um caminho de recuperação, nomeie o consumidor e a decisão que ele precisa apoiar, depois selecione os artefatos conectados que essa decisão exige.

### Núcleo estruturado, periferia conectada
**O modelo:** modelos formais guardam as entidades e os relacionamentos que precisam de governança, enquanto o restante do conhecimento permanece em sua forma original, ligado a eles.
**Como aplicar:** modele as entidades que dirigem governança e análise, e conecte decisões, documentos e evidências a essas entidades em vez de convertê-los.

### O status acompanha o artefato
**O modelo:** cada item recuperado deve mostrar se é aprovado, uma proposta, uma observação ou uma premissa, e quão atual ele é.
**Como aplicar:** marque cada artefato com status, origem e data no momento da criação, para que os consumidores possam filtrar e ponderar.

## 🔑 Principais conclusões
- O conhecimento de que um arquiteto precisa para uma decisão pode estar fora do modelo, em registros de decisão, HLDs, especificações de API, repositórios e discussões.
- Modelos estruturados continuam essenciais para identificar entidades, relacionamentos, dependências e governança; o autor não propõe substituí-los.
- Documentos não precisam se tornar elementos de modelagem; o autor prefere conexões significativas com sua forma original.
- O contexto deve ser provisionado para o consumidor e a tarefa, por exemplo, padrões aprovados, decisões, restrições e evidências para a revisão de arquitetura de um agente.
- O contexto deve ser conectado, governado, consciente de permissões, sustentado por evidências e montado dinamicamente, de modo que a recuperação sozinha não basta.
- Agentes devem separar arquitetura aprovada de propostas, observações de premissas e conhecimento atual de potencialmente desatualizado.
- O trabalho feito por agentes pode alimentar o contexto empresarial com novas evidências, o que o autor apresenta como um possível ciclo contínuo.

## 🏗️ Lente de arquitetura
| Aspecto | No artigo |
|---|---|
| Domínios de arquitetura do TOGAF | Negócio (capacidades e processos de negócio citados como elementos modelados), Aplicação (aplicações e integrações), Tecnologia (plataformas tecnológicas). Dados não são tratados como domínio; conhecimento e artefatos são discutidos, mas não ativos de dados. |
| Escopo | Empresarial: o argumento diz respeito a como a empresa como um todo é representada e provisionada. O exemplo de integração é um caso em nível de solução dentro desse escopo. |
| Stakeholders e preocupações (concerns) | Arquitetos empresariais que mantêm repositórios (mantendo os modelos úteis sem perder o conhecimento mais amplo); arquitetos de solução que projetam uma integração; agentes de IA como consumidores (precisam de contexto relevante e confiável); revisores de arquitetura e governança (precisam de status aprovado versus proposto, atualidade e permissões). |
| Frameworks e notações | Nenhum citado. O artigo usa "modelos", "pontos de vista", "metamodelos" e "visualizações" de forma genérica e não cita TOGAF, ArchiMate nem BPMN. |

### Decisões e trade-offs
- **Modelo estruturado isolado versus conhecimento conectado:** o autor escolhe manter modelos estruturados e conectar o conhecimento mais amplo a eles, em vez de modelar tudo ou deixar documentos sem vínculos. Custo: as conexões precisam de governança, e o autor diz que a IA pode ajudar a construí-las em escala; o artigo não traz estimativa de esforço.
- **Visões orientadas ao espectador versus contexto provisionado por tarefa:** o autor recomenda montar o contexto por consumidor e tarefa. Custo: a montagem dinâmica precisa respeitar permissões, governança e evidências, o que torna o provisionamento uma capacidade a projetar e operar.
- **Design centrado no humano versus design centrado no agente:** o autor torna o consumo por agentes uma consideração de primeira classe, mas mantém explicitamente a compreensão humana e a modelagem consolidada. Custo: um único repositório precisa atender dois tipos de consumidor com necessidades diferentes.

### Fundamentos em que se apoia
- [Arquitetura Empresarial](/pt-br/foundations/enterprise-architecture.md) — o artigo trata o repositório de modelos estruturados mais uma camada de contexto conectado como tarefa da EA, esticando a definição de trabalho (direcionar a mudança) em direção ao provisionamento de conhecimento a pessoas e agentes.
- [Empresa](/pt-br/foundations/enterprise.md) — o artigo trata a empresa inteira como o escopo que o contexto deve cobrir, em consonância com a definição de trabalho.

## 🏛️ Para o Kenji
Esta é a sua interpretação, não a do autor. A distinção do artigo entre arquitetura aprovada e propostas se parece com as questões de status e proveniência que a governança de IA enfrenta quando um agente lê documentos internos, o que se relaciona com a governança de arquitetura no seu MBA e com a sua experiência em governança de IA. A pergunta que ela levanta: quem é responsável por marcar um artefato como aprovado, e como esse status chega a um agente antes de ele agir?

## 📚 Plano de leitura
### Do artigo
- O artigo não cita links externos, então não há nada a seguir a partir do seu texto.
### Para aprofundar
- Repositório de arquitetura do TOGAF — o relato da baseline do curso sobre onde os artefatos de arquitetura são mantidos, para comparar com a visão do artigo sobre um repositório.
- Engenharia de contexto para agentes de LLM — como escolher o que um agente vê em cada chamada, o mecanismo por trás do provisionamento baseado em tarefas.
- Registros de decisão de arquitetura — os documentos curtos por trás dos "registros de decisão" que o artigo menciona; o conceito de ADR nesta ontologia dá a base.
- Grafos de conhecimento e ontologias — uma forma, do lado dos dados, de representar entidades e vínculos tipados, e uma rota de implementação para contexto conectado.

## Conceitos
- [Agente de IA](/pt-br/concepts/ai-ml/ai-agent.md)
- [Engenharia de contexto](/pt-br/concepts/ai-ml/context-engineering.md)
- [Registro de decisão de arquitetura](/pt-br/concepts/architecture/adr.md)
- [Diagramas de arquitetura e design orientado por diagramas](/pt-br/concepts/architecture/architecture-diagrams.md)
- [Ontologia](/pt-br/concepts/data/ontology.md)
- [Governança de arquitetura](/pt-br/concepts/architecture/architecture-governance.md)
