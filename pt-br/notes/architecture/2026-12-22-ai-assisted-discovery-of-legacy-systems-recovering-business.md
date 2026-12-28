---
type: Article Summary
title: 'Descoberta Assistida por IA de Sistemas Legados: Recuperando o Contexto de Negócio e a Estrutura do Sistema no Apache OFBiz'
description: Agentes de IA conseguem mapear sistemas legados rapidamente, mas pessoas precisam decidir as fronteiras, a propriedade dos dados e onde a extração começa.
resource: https://www.infoq.com/articles/ai-legacy-system-discovery-ofbiz
tags:
- architecture
- application-architecture
- integration-database
- ai-agent
- software-architecture
- coupling-cohesion
- event-driven-architecture
- shadow-testing
- differential-testing
- strangler-fig
- data-governance-quality
- microservices
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-22T06:47:00-03:00'
sources:
- resource: https://www.infoq.com/articles/ai-legacy-system-discovery-ofbiz
  title: 'AI-Assisted Discovery of Legacy Systems: Recovering Business Context and System Structure in Apache OFBiz'
  author: Ashok Patidar, David Gagne, Joshua Hoke, Leela Kumili
status: stable
source_url: https://www.infoq.com/articles/ai-legacy-system-discovery-ofbiz
source: InfoQ
source_type: blog
published: '2026-12-22'
domain: architecture
subdomain: application-architecture
concepts:
- integration-database
- ai-agent
- software-architecture
- coupling-cohesion
- event-driven-architecture
- shadow-testing
- differential-testing
- strangler-fig
- data-governance-quality
- microservices
- agent-harness
- data-model
selected_by: architecture
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/43ebaf74172d8121a8b5fb7c4fdeef72
lang: pt-br
translation_of: /notes/architecture/2026-12-22-ai-assisted-discovery-of-legacy-systems-recovering-business.md
---

## 🎯 Tese central
Agentes de IA podem acelerar a descoberta da estrutura e das regras de negócio de um sistema legado, mas os mapas que eles produzem são hipóteses, e são as pessoas que devem decidir as fronteiras dos módulos, a propriedade dos dados e o ponto de partida de qualquer modernização.

## 🧭 Por que o autor escreveu
A modernização de legados é lenta porque especialistas gastam meses reconstruindo o que o sistema faz antes que qualquer mudança possa começar. O artigo pergunta se ferramentas agênticas podem encurtar essa fase de descoberta no Apache OFBiz, um ERP de código aberto, desde que estejam ancoradas em um objetivo de negócio e que cada achado seja verificado contra o código. Se a tese se sustentar, a descoberta fica mais barata, e as decisões de julgamento continuam com a equipe.

## Principais conclusões
O artigo abre com um resumo de cinco pontos, que o restante do texto desenvolve. Expandidos:
- Objetivos de negócio claros para a modernização dizem aos agentes de IA quais fluxos mapear e quais detalhes ignorar. Sem essa âncora, um agente pode produzir uma grande quantidade de detalhes precisos, mas irrelevantes.
- No estudo de caso do OFBiz, o agente escreveu scanners para o código e a configuração do sistema, em vez de ler o código diretamente. Os scanners produziram mapas repetíveis de módulos e dependências que os engenheiros podem verificar.
- Fronteiras de módulos, propriedade dos dados e dependências ainda exigem julgamento humano. No OFBiz, nove componentes referenciam o cabeçalho do pedido, e o código sozinho não mostra qual deles deveria ser o dono.
- Começar com uma capacidade que, na maior parte, apenas lê dados compartilhados permite que a equipe aprenda a extrair, implantar e operar um novo serviço com menos risco.
- Manter o sistema legado como fonte da verdade enquanto o novo serviço roda lado a lado transforma uma troca arriscada em uma série de pequenos passos reversíveis.

Este artigo foi escrito por participantes do programa online QCon Certified Architect Program como trabalho final, e reflete o aprendizado compartilhado da turma sobre IA e arquitetura moderna.

## Por que a descoberta de legados é lenta e cara
O artigo começa com Frederick Brooks, que observou em *The Mythical Man-Month* (1975) que sistemas de software chegam ao fim de vida quando a entropia torna sua manutenção inviável. O autor observa que, nos últimos 50 anos, muitas organizações constataram isso e substituíram sistemas legados, muitas vezes a um custo alto.

Antes de o desenvolvimento começar, especialistas gastam meses reconstruindo o que o sistema faz, analisando requisitos de negócio, identificando dependências e planejando onde e como começar. O setor recorre a técnicas comprovadas: mudanças pequenas e incrementais sempre que possível, abordagens como o padrão Strangler Fig, testes extensivos e comparação com os resultados do sistema existente.

> 🔎 Contexto adicionado: O padrão Strangler Fig substitui um sistema legado gradualmente, direcionando funcionalidades uma a uma para uma nova implementação, até que o sistema antigo possa ser desligado.

O artigo percorre quatro etapas de descoberta para migrar um sistema baseado em OFBiz: entender o contexto de negócio, mapear as fronteiras dos módulos e o modelo de dados, planejar uma estratégia de validação e decidir por onde começar. Em cada etapa, ele pergunta se ferramentas agênticas tornam a modernização mais barata e onde o julgamento humano e a colaboração continuam essenciais.

O OFBiz é um ERP de código aberto com módulos para gestão de estoque, contabilidade, atendimento de pedidos, expedição, manufatura e outros. Os autores analisaram o projeto público em novembro de 2026, de modo que cada achado pode ser verificado no código público. O cenário de negócio deles é um varejista de porte médio que usa o OFBiz praticamente como foi entregue. O varejista quer adicionar o atendimento ship-from-store (envio a partir da loja), mas cada mudança no tratamento de pedidos leva semanas, porque pedidos, estoque e pagamentos são construídos e liberados em conjunto.

## Entendendo o contexto de negócio
A primeira afirmação do autor é que a parte mais difícil da modernização é entender o sistema legado o suficiente para saber o que deve mudar, e que esse entendimento costuma estar enterrado em camadas de abstração. Apontar um LLM para uma base de código inteira revela muitos detalhes técnicos, mas a maioria deles pode não importar, e alguns poderiam ser simplificados se vistos com olhos novos. Sem objetivos claros, alerta o autor, um LLM pode levar a equipe por uma jornada longa e cara que não chega ao alvo. Por isso, o contexto de negócio vem primeiro.

#### Architecture Inception Canvas
O contexto de negócio é capturado por um conjunto de perguntas, melhor respondidas com forte envolvimento humano. As respostas se tornam princípios orientadores e uma linguagem comum para pessoas e LLMs. O artigo usa o Architecture Inception Canvas para registrá-las. As cinco perguntas são:

- Qual é o caso de negócio (para o software a ser modernizado)?
- Qual é o contexto de negócio (usuários, sistemas externos)?
- Qual é a visão funcional geral?
- Quais são os objetivos de qualidade que impulsionam a modernização?
- Quais são as restrições que limitam a liberdade de modernização (organizacionais e técnicas)?

A Figura 1 do artigo é um canvas preenchido para o OFBiz como produto de código aberto. A figura é uma imagem, então apenas sua legenda está disponível para esta nota. Para o varejista, o caso de negócio se restringe a adicionar o atendimento ship-from-store sem ciclos de liberação de semanas para o tratamento de pedidos.

#### Escopo da fase de modernização
O canvas não faz uma pergunta que o autor considera essencial: qual é o escopo desta fase da modernização? Responder exige um olhar mais atento ao sistema. Para o varejista, o escopo é o fluxo de pedido até o pagamento, porque é o fluxo que o ship-from-store mais altera.

> ❌ **Anti-padrão — Varredura de toda a base de código com instruções vagas:** entregar a um LLM a base de código inteira e pedir que explique o sistema. **Por que as pessoas fazem isso:** é o primeiro passo mais rápido, e o resultado parece completo. **Consequência:** um grande volume de detalhes técnicos difíceis de organizar, caro de produzir e sem relação com o que o negócio precisa mudar. **Correção:** definir primeiro o caso de negócio, o contexto e o escopo, e só então fazer ao agente perguntas sobre esse fluxo apenas.

## Mapeamento do sistema
Antes de modernizar, as equipes de engenharia precisam entender mais do que o código. Precisam saber como o negócio usa o sistema, como as capacidades estão organizadas, como os componentes dependem uns dos outros e como os dados fluem pela aplicação. Essas relações raramente são documentadas, especialmente em sistemas que evoluíram por anos. Uma funcionalidade simples voltada ao usuário pode depender de vários serviços e de uma lógica de negócio compartilhada.

Agentes de IA podem acelerar essa descoberta, mas os mapas que produzem são hipóteses, não fatos. A abordagem prática é começar com um fluxo de negócio e validar cada achado contra a implementação. No caso do OFBiz, os autores acompanharam o fluxo de pedido até o pagamento pelo código-fonte atual. A Figura 2 mostra, para cada camada do sistema, o arquivo que o agente leu e a pergunta que a camada responde. A figura é uma imagem; sua legenda diz que foi construída com Claude a partir da documentação do OFBiz.

### Como construímos o mapa
A equipe usou um único agente de IA (Claude) em uma conversa guiada, e não um pipeline multiagente. O agente resumiu a arquitetura do OFBiz a partir da documentação oficial, e a equipe associou cada camada à pergunta que ela responde. Em seguida, o agente escreveu dois pequenos scripts que analisam as definições de serviço, de evento-condição-ação (ECA) e de entidades. Os scripts produziram as contagens por trás das Figuras 3 e 5 e da Tabela 1. Os autores verificaram cada exemplo no arquivo e na linha correspondentes.

#### Scanner escrito pelo agente
Em vez de fazer o agente ser o scanner, a equipe pediu que ele escrevesse um. O scanner pode ser executado novamente e verificado pelos engenheiros, e é por isso que os autores afirmam que os resultados foram repetíveis. Este é o método central do artigo para manter a descoberta assistida por IA revisável.

### Identificando as fronteiras dos módulos
A primeira pergunta é onde uma capacidade de negócio termina e outra começa. O artigo usa duas ideias para enquadrá-la. A primeira é o princípio de ocultação de informação de David Parnas, segundo o qual módulos devem encapsular decisões de projeto que tendem a mudar de forma independente. A segunda é que as fronteiras de micro-frontends, traçadas em torno de responsabilidades de negócio, duram mais do que fronteiras traçadas em torno do layout de páginas.

#### Ocultação de informação
A ocultação de informação diz que a fronteira de um módulo deve englobar as decisões que tendem a mudar juntas. O exemplo do artigo é uma equipe que faz testes A/B nas etapas do checkout, move o formulário de pagamento ou une páginas. Em um desenho de micro-frontends, essas mudanças ficariam dentro de um micro-frontend de pedidos e não afetariam as telas de estoque ou contabilidade. A questão em aberto para o OFBiz é se os componentes mudam da mesma forma, ou se uma alteração em pedidos se propaga para produtos e contabilidade.

#### Fronteiras de componentes versus capacidades de negócio
No OFBiz, as fronteiras dos componentes não coincidem automaticamente com as capacidades de negócio. Só o componente de produtos contém 21 arquivos de definição de serviço. Agrupados por nome, eles sugerem pelo menos seis capacidades candidatas, incluindo precificação, estoque, expedição e gestão de fornecedores (Figura 3).

Relações técnicas não resolvem sozinhas as fronteiras. Duas capacidades podem se comunicar com frequência e ainda ter donos diferentes e motivos diferentes para mudar. Essa decisão cabe aos especialistas de domínio e à equipe de engenharia. O artigo sugere o Event Storming como método prático de oficina para isso.

#### Event Storming
Event Storming é uma técnica de oficina em que as pessoas mapeiam juntas os eventos de negócio de um processo. O artigo a usa com as regras ECA que o agente encontrou, que já nomeiam muitos eventos de negócio, para dar à oficina um ponto de partida. A Figura 4 é um resultado ilustrativo para o fluxo de pedido até o pagamento, alimentado com eventos das regras ECA verificadas. A figura é uma imagem.

O agrupamento do agente difere dos componentes do próprio OFBiz em dois pontos. Pagamentos e contabilidade compartilham um mesmo componente do OFBiz, enquanto estoque e expedição ficam dentro de produtos. Se cada par é uma fronteira ou duas, cabe à oficina decidir.

### Dependências entre módulos e violações de encapsulamento
A segunda pergunta é como os módulos interagem e se essas interações respeitam suas fronteiras. A preocupação é quanto um componente precisa conhecer os detalhes internos de outro.

#### Acoplamento e encapsulamento
O artigo se baseia no trabalho de Vlad Khononov sobre acoplamento. Dependências de contratos explícitos preservam o encapsulamento, enquanto dependências dos dados internos de outro componente o corroem. Uma dependência não é automaticamente uma violação, e o artigo oferece um modo de decidir que tipo de dependência é cada uma.

#### Regras de evento-condição-ação (ECA)
> 🔎 Contexto adicionado: No OFBiz, uma regra ECA é uma configuração que diz qual serviço executar quando um determinado serviço é invocado e uma condição é satisfeita. O código que chama não invoca diretamente o serviço disparado.

As dependências mais difíceis de enxergar vêm das regras ECA, porque elas disparam serviços que o código chamador nunca invoca. Quando um pedido é cancelado, uma regra no arquivo `secas.xml` do componente de pedidos executa o serviço de contabilidade `releaseOrderPayments`. Em todo o código atual, 100 das 363 ações de regras ECA de serviços disparam um serviço de outro componente. A Figura 5 mostra 39 dessas 100 no fluxo de pedido até o pagamento. Cada número conta regras declaradas em configuração, não chamadas em tempo de execução.

A Figura 5 é uma imagem; sua legenda confirma a contagem de 39 regras no fluxo de pedido até o pagamento.

Para a regra de cancelamento que libera os pagamentos, o artigo lista três opções:

- **Mantê-la.** Enquanto pedido e pagamentos são implantados juntos, uma regra em processo é barata e confiável.
- **Torná-la explícita.** Publicar um evento "pedido cancelado" que o módulo de pagamentos assina, o que transforma o acoplamento oculto em um contrato.
- **Movê-la.** Se liberar pagamentos é uma política de pagamentos, a regra pertence à fronteira de pagamentos.

O teste de volatilidade de Khononov ajuda a escolher entre elas. Acoplamento em código que raramente muda pode permanecer. Acoplamento onde o negócio está prestes a mudar deve ser tornado explícito primeiro.

### Dados compartilhados e quem é o dono
A terceira pergunta é onde os dados residem, quais componentes os acessam e quem é responsável pela sua integridade. Dados compartilhados criam dependências que nunca aparecem nos diagramas de nível de serviço. No OFBiz, todos os componentes usam um único mecanismo de entidades compartilhado, e as entidades são definidas em um componente separado de modelo de dados. O artigo diz que isso é próximo do que Martin Fowler chama de banco de dados de integração.

#### Banco de dados de integração
> 🔎 Contexto adicionado: Um banco de dados de integração é um único banco que várias aplicações leem e escrevem diretamente, de modo que as aplicações se integram por meio de tabelas compartilhadas, e não por interfaces publicadas.

O cabeçalho do pedido é referenciado por código em nove componentes. A Tabela 1 mostra os quatro que importam para este fluxo. Três entidades são criadas por mais de um componente.

| **Entidade** | **Pedido** | **Produto** | **Contabilidade** | **Fabricação** |
|---|---|---|---|---|
| `OrderHeader` o próprio pedido | **cria** | lê\* | lê | lê |
| `OrderItemShipGrpInvRes` estoque reservado para um pedido | **cria** | **cria** | – | lê |
| `OrderPaymentPreference` dinheiro recebido ou devolvido | **cria** | – | **cria** | – |
| `Payment` dinheiro recebido ou devolvido | **cria** | – | **cria** | – |
| `InventoryItem` estoque disponível | lê | **cria** | lê | lê |

**cria: código que cria registros, verificado manualmente. lê: entidade referenciada no código. –: sem referência. \* A varredura inicialmente marcou isto como escrita; após inspeção, era uma chave de consulta. As cinco entidades são definidas em um componente separado de modelo de dados, e não nos componentes que as usam.**

***Tabela 1: Quais componentes criam e leem as entidades do fluxo de pedido até o pagamento. Fonte: criada pelo autor com Claude (Anthropic) a partir de apache/ofbiz-framework, commit 4f19231.***

A ideia do artigo é que múltiplos leitores podem ser intencionais, mas múltiplos escritores exigem uma análise mais cuidadosa. Quando vários componentes criam os mesmos dados de negócio, a equipe precisa entender como a consistência e a validação são mantidas. O artigo compara isso com a federação em GraphQL. A federação torna explícita a responsabilidade pela API, mas ser dono de uma API não estabelece a propriedade dos dados de negócio subjacentes.

#### Preferências de pagamento do pedido
As preferências de pagamento do pedido mostram por que o acesso não resolve a questão da propriedade. O componente de pedidos cria uma no checkout. O componente de contabilidade cria outra em `processCaptureSplitPayment` quando um pagamento é capturado em partes. Se os pagamentos fossem extraídos, um dos lados teria de ser dono da entidade, e o outro solicitaria mudanças por meio de um contrato. Decidir qual lado é o dono exige contexto de negócio, e essa decisão define por onde a modernização pode começar.

> ❌ **Anti-padrão — Vários escritores sem um dono nomeado:** muitos componentes criam os mesmos registros de negócio, e ninguém é explicitamente responsável pela integridade deles. **Por que as pessoas fazem isso:** tabelas compartilhadas tornam cada funcionalidade fácil de adicionar localmente. **Consequência:** a dependência fica invisível nos diagramas de serviço, e extrair um componente quebra os outros. **Correção:** nomear um dono por entidade, e fazer com que os outros componentes solicitem mudanças por meio de um contrato. O próprio enquadramento do artigo sustenta essa leitura, embora ele não use a expressão "dono nomeado".

## Validação: decidindo como testar o sistema substituto
Como uma empresa pode ter confiança no sistema que vai substituir o atual? O artigo recomenda reduzir o risco planejando cedo a abordagem geral de validação e descobrindo os casos de borda importantes. Sistemas legados costumam guardar conhecimento de domínio sobre casos de borda que são raros, mas importam quando ocorrem. O exemplo dado é um cliente que pede mais unidades do que as que há em estoque. O pedido deve ser rejeitado, ficar em backorder, ou ser atendido parcialmente, com o restante em backorder? Deve ser enviado em várias remessas a partir de locais diferentes?

O artigo lista cinco abordagens para responder a essas perguntas:

- **Leitura de código.** Ler o código legado, se estiver disponível. Pode levar muito tempo, depende de especialistas que conheçam as tecnologias legadas e pode ser avassalador.
- **Análise agêntica.** Fazer perguntas específicas aos agentes sobre regras de negócio. Eles podem produzir tabelas-verdade, diagramas de sequência e outros visuais de casos de borda a partir do código-fonte, da configuração e da documentação. Um analista deve verificar esses resultados e decidir quais regras são importantes e quais são acidentais, porque sistemas legados também têm bugs.
- **Teste de caixa-preta.** Extrair casos de teste das entradas e saídas do sistema legado e, em seguida, comparar os resultados do substituto com as mesmas entradas.
- **Execuções em paralelo.** Rodar os sistemas legado e moderno lado a lado, e registrar um bug sempre que seus resultados divergirem de forma inesperada.
- **Testes orientados à especificação.** Pensar nas regras a partir da perspectiva do negócio, codificá-las como cenários Gherkin/Cucumber e deixar que agentes rascunhem cenários a partir de uma especificação escrita por humanos. O artigo cita a transmissão ao vivo de Bob Martin de 2026 sobre o tema, e alerta que não se deve contar com agentes para compreender completamente os requisitos de negócio.

#### Usando a descoberta como base para os testes
A equipe deve registrar como cada módulo do substituto será testado e quais são as regras de negócio pretendidas. Essas especificações podem servir de contexto para um harness de agentes que produz e executa casos de teste. Elas também podem ser revisadas com especialistas de negócio, para que a gestão de produto e os programadores concordem com os requisitos. Nesta etapa, os agentes reduzem o trabalho repetitivo e destacam áreas que merecem exame mais detalhado, liberando as pessoas para avaliar os requisitos. Eles não substituem o julgamento humano.

## Identificação do problema central: escolhendo por onde começar
Quando o contexto de negócio, as fronteiras dos módulos e os fluxos de dados estiverem compreendidos, a próxima pergunta é por onde começar. A resposta raramente é óbvia, porque muitos módulos parecem importantes e quase todo módulo depende de algo mais.

Este é um bom lugar para usar agentes de IA. A equipe pode direcioná-los ao histórico de controle de versão para descobrir quais códigos mudam com mais frequência e quais arquivos mudam juntos. Depois, os mapas de dependências e de dados e o histórico de defeitos podem ser sobrepostos. Juntos, esses sinais mostram as partes do sistema mais difíceis e mais caras de manter.

Agentes podem produzir um mapa de pontos críticos. Decidir qual ponto crítico enfrentar é onde o julgamento humano é essencial, porque o agente não consegue dizer quais melhorias importam mais para o negócio nem quanto risco a organização aceita.

> ❌ **Anti-padrão — Começar pelo ponto crítico mais complexo:** escolher a parte mais difícil e mais emaranhada do sistema primeiro. **Por que as pessoas fazem isso:** é a dor mais visível e o lugar mais óbvio para mostrar progresso. **Consequência:** a equipe enfrenta o problema mais difícil antes de aprender a extrair uma capacidade, lidar com integrações, configurar implantações e operar novos serviços por conta própria. **Correção:** avaliar os candidatos pelo valor da mudança e pelo risco de extração, e começar por uma capacidade de menor risco.

### Valor da mudança e risco de extração
O artigo avalia cada candidato sob dois ângulos:

- **Valor da mudança.** Quão importante é a capacidade para o negócio? Com que frequência ela precisa mudar? O sistema atual está atrasando essa mudança?
- **Risco de extração.** Quão fortemente ela está acoplada a outros módulos? Ela compartilha entidades com outras partes do sistema? Quão bem a equipe a comprende?

Os achados do mapeamento do sistema concretizam o risco de extração. No OFBiz, o cabeçalho do pedido é referenciado em nove componentes, e as reservas de estoque são criadas por mais de um componente. Uma capacidade que escreve nessas entidades carrega alto risco. Uma capacidade que, na maior parte, apenas lê dados compartilhados e toma uma decisão é um primeiro passo mais seguro. O objetivo do artigo não é uma lista ranqueada produzida por um agente. É uma escolha que a equipe consegue explicar: qual capacidade, quais dependências, quais riscos e qual valor.

## Extraindo a primeira capacidade: decisão de atendimento
A decisão de atendimento, que define qual unidade atenderá um pedido, fica no caminho do fluxo de pedido até o pagamento. O artigo a considera um bom primeiro candidato. O ship-from-store a altera diretamente, e ela pode ser separada das escritas de estoque que vêm depois. O artigo descreve cinco etapas para extraí-la.

1. **Entender a lógica atual.** Agentes rastreiam a lógica de decisão espalhada entre código, configuração e regras ECA disparadas implicitamente, e a reúnem em um único quadro.
2. **Validar os achados.** Algumas regras são requisitos, outras são contornos e algumas são bugs. O sistema legado nem sempre está certo. O agente levanta as questões, e os especialistas de domínio decidem o que manter.
3. **Executar lado a lado.** O novo serviço recebe as mesmas entradas enquanto o sistema legado ainda toma as decisões reais. Os agentes agrupam as diferenças para revisão humana, e o tráfego é transferido gradualmente quando a equipe estiver confiante.
4. **Manter o rollback simples.** Reservas e outras escritas permanecem no sistema legado, de modo que o rollback significa redirecionar o tráfego de volta.
5. **Aposentar o código antigo.** Quando o novo serviço for confiável, a lógica legada é removida. Transferir a propriedade dos dados é uma etapa separada.

#### Execução lado a lado
> 🔎 Contexto adicionado: Executar um novo serviço com as mesmas entradas enquanto o sistema antigo sozinho controla os resultados é próximo de shadow testing. A etapa 3 do artigo é a mesma ideia aplicada a uma capacidade em produção.

A orientação do artigo é que a primeira migração deve mover a capacidade, na maior parte, como ela está, corrigindo apenas os anti-padrões que prejudicariam o novo serviço. Perseguir o desenho-alvo ideal durante a mudança aumenta o risco e dificulta distinguir um bug de migração de uma mudança intencional. Essas melhorias ficam para um acompanhamento rápido.

> ❌ **Anti-padrão — Redesenhar durante a primeira mudança:** alterar o desenho-alvo enquanto a capacidade é migrada. **Por que as pessoas fazem isso:** o desenho legado parece ruim, e o novo desenho-alvo já é conhecido. **Consequência:** mais risco, e bugs de migração se misturam com mudanças intencionais. **Correção:** migrar como está, corrigir apenas o que prejudicaria o novo serviço e agendar o redesenho como um acompanhamento.

## Ancorando a descoberta no contexto de negócio
Ao iniciar qualquer modernização, o artigo alerta que o caminho dificilmente será fácil, rápido ou barato. Agentes de IA mudam isso? Para a descoberta, os autores dizem que sim. Na análise que fizeram do OFBiz, os agentes rastrearam o fluxo de pedido até o pagamento, expuseram dependências ocultas nas regras ECA e revelaram dados compartilhados entre componentes muito mais rápido do que a leitura manual do código faria. Os agentes não conseguiram decidir se uma dependência era um acoplamento indesejado, quem era o dono dos dados compartilhados ou onde deveria estar uma fronteira.

As recomendações do artigo são ancorar a descoberta nos objetivos de negócio, assim como o objetivo de ship-from-store do varejista restringiu o escopo a um único fluxo. Peça aos agentes que escrevam scanners em vez de ler código, como a equipe fez para mapear dependências ECA e entidades compartilhadas, e trate cada resultado como uma hipótese. Escolha a primeira capacidade pelo valor e pelo risco de extração, como na decisão de atendimento, e execute-a com o sistema legado como fonte da verdade. Acima de tudo, construa um plano que as pessoas presentes na sala apoiem.

## 🧠 Modelos mentais
### O agente escreve o scanner
**O modelo:** Use um agente para escrever um programa repetível que inspeciona o código, em vez de usar o agente como inspetor.
**Como aplicar:** Peça um parser ou scanner para uma pergunta específica, execute-o e faça os engenheiros verificarem suas contagens contra o código-fonte, no arquivo e na linha.

### O resultado da descoberta é uma hipótese
**O modelo:** Um mapa gerado por um agente descreve o que o código sugere, não o que é verdade sobre o negócio.
**Como aplicar:** Antes que um mapa influencie uma decisão, valide cada achado contra a implementação e contra especialistas de domínio.

### Manter, tornar explícito ou mover
**O modelo:** Toda dependência entre módulos pode ser mantida como está, transformada em um contrato explícito ou movida para o módulo que é dono da política.
**Como aplicar:** Comece pela volatilidade da dependência. Onde o negócio está prestes a mudar, torne a dependência explícita primeiro. Onde a política pertence a outro módulo, mova-a.

### Valor da mudança versus risco de extração
**O modelo:** A primeira capacidade a extrair deve ser escolhida pelo quanto o negócio precisa que ela mude e pelo quão difícil é separá-la do restante.
**Como aplicar:** Avalie cada candidato nos dois eixos. Prefira uma capacidade valiosa que, na maior parte, apenas lê dados compartilhados a um ponto crítico mais emaranhado.

### Manter o legado como fonte da verdade
**O modelo:** Enquanto um novo serviço roda ao lado do sistema legado, o sistema antigo mantém a autoridade sobre os resultados reais e sobre as escritas.
**Como aplicar:** Direcione o tráfego para o novo serviço gradualmente, compare os resultados e faça do rollback uma mudança de roteamento.

### Mover primeiro, melhorar depois
**O modelo:** Uma migração deve preservar o comportamento e corrigir apenas o que quebraria o novo serviço. As melhorias de desenho vêm depois que a mudança estiver estável.
**Como aplicar:** Mantenha uma lista separada de melhorias pretendidas e não as misture ao conjunto de mudanças da migração.

## 🔑 Principais conclusões
- Objetivos de negócio definem o escopo da descoberta: o objetivo de ship-from-store do varejista restringiu o trabalho ao fluxo de pedido até o pagamento, em vez de todo o sistema OFBiz.
- Scanners escritos por agentes produziram mapas repetíveis. No OFBiz, 100 das 363 ações de regras ECA de serviços cruzam fronteiras de componentes, e 39 delas estão no fluxo de pedido até o pagamento.
- Essas contagens vêm de regras declaradas em configuração, não de chamadas observadas em tempo de execução, portanto descrevem dependências possíveis, e não medidas.
- Nove componentes referenciam o cabeçalho do pedido, e três entidades são criadas por mais de um componente. O código não consegue dizer qual componente deveria ser o dono delas.
- A primeira extração deve favorecer uma capacidade que, na maior parte, apenas lê dados compartilhados. A decisão de atendimento se qualifica, e suas escritas de reserva permanecem no sistema legado.
- Executar o novo serviço lado a lado, com o sistema legado ainda tomando as decisões reais, faz do rollback uma questão de redirecionar o tráfego de volta.
- A primeira migração deve mover a capacidade, na maior parte, como ela está, e o redesenho vem depois, como um acompanhamento separado.

## 🏗️ Lente de arquitetura
| Aspecto | Neste artigo |
|---|---|
| Domínios TOGAF | Negócio: o caso de negócio, o objetivo de ship-from-store do varejista, o fluxo de pedido até o pagamento e a questão do escopo. Dados: entidades compartilhadas, seus criadores e leitores, e quem é o dono delas. Aplicação: fronteiras de módulos e componentes, dependências de serviços disparadas por ECA e a extração da decisão de atendimento. Tecnologia: não coberta. O artigo menciona a implantação e a operação de um novo serviço apenas como uma habilidade a ser aprendida, e não descreve nenhuma arquitetura de tecnologia. |
| Escopo | Segmento ou capacidade. O trabalho cobre um fluxo (pedido até o pagamento) dentro de um ERP, e uma capacidade a ser extraída primeiro. Não é uma análise em toda a empresa, e o artigo afirma que o escopo de cada fase é uma escolha deliberada. |
| Stakeholders e preocupações | Líderes de negócio e gestão de produto, que querem liberações mais rápidas do ship-from-store. Especialistas de domínio, que decidem quais regras são requisitos e quais são bugs. A equipe de engenharia, que precisa manter o comportamento de pedidos, estoque e pagamentos corretos e aprender a operar um novo serviço. Analistas, que verificam a saída dos agentes. Especialistas em tecnologias legadas, cujo conhecimento é escasso. |
| Frameworks e notações | Nenhum entre TOGAF, ArchiMate ou BPMN é citado no artigo. Citados: o Architecture Inception Canvas (arc42), Event Storming, Gherkin/Cucumber, o padrão Strangler Fig, ocultação de informação e as ideias de acoplamento e volatilidade de Khononov. |

### Decisões e trade-offs
- **O que fazer com uma regra de cancelamento entre componentes (liberar pagamentos ao cancelar o pedido):** manter a regra ECA em processo, torná-la um evento explícito "pedido cancelado" que o módulo de pagamentos assina, ou mover a regra para a fronteira de pagamentos. O artigo não escolhe uma. Ele sugere mantê-la enquanto os componentes são implantados juntos, torná-la explícita onde o negócio está prestes a mudar e movê-la se a regra for uma política de pagamentos. Custo: eventos explícitos adicionam um contrato a manter, e mover a regra muda onde seu comportamento vive.
- **Onde fica a fronteira entre pagamentos e contabilidade, e entre estoque e expedição:** o agrupamento do OFBiz coloca pagamentos e contabilidade em um componente, e estoque e expedição dentro de produtos. O agrupamento do agente difere nos dois pontos. O artigo deixa a escolha para a oficina. Custo: a oficina consome tempo, e as fronteiras podem precisar ser revistas quando a equipe conhecer melhor o sistema.
- **Quem é o dono da preferência de pagamento do pedido e de entidades compartilhadas semelhantes:** o componente de pedidos e o componente de contabilidade criam ambos essas entidades. O artigo descreve uma opção em que um lado é dono da entidade e o outro solicita mudanças por meio de um contrato. Diz que decidir isso exige contexto de negócio. Custo: a propriedade precisa de um contrato explícito e de responsabilidade clara, que devem ser acordados antes da extração.
- **Como validar o substituto:** o artigo lista cinco abordagens, da leitura de código ao teste orientado à especificação. Recomenda planejar cedo a abordagem geral e a descoberta de casos de borda, e não escolhe um único método. Trade-off: a leitura de código é lenta e exige especialistas escassos, enquanto a análise agêntica é mais rápida, mas pode deixar passar a intenção de negócio e precisa ser verificada.
- **Qual capacidade extrair primeiro:** o artigo favorece a decisão de atendimento, uma capacidade que, na maior parte, apenas lê dados no caminho do fluxo de pedido até o pagamento, em vez do ponto crítico mais complexo. Custo: as escritas de estoque que vêm depois permanecem no sistema legado por ora, de modo que a propriedade dos dados é transferida depois, como uma etapa separada.
- **Migrar como está ou redesenhar durante a mudança:** o artigo recomenda migrar como está e corrigir apenas os anti-padrões que prejudicariam o novo serviço. Custo: a equipe mantém algumas fraquezas de desenho conhecidas por um tempo, em troca de um diagnóstico mais fácil dos bugs de migração.
- **Onde os agentes ajudam e onde as pessoas decidem:** agentes mapeiam, escaneiam e rascunham; pessoas validam, definem fronteiras, decidem a propriedade e escolhem o ponto de partida. Custo: a equipe gasta tempo humano em verificação, que o artigo apresenta como o preço de confiar nos mapas.

### Fundamentos em que se apoia
- [Arquitetura de Negócio](/pt-br/foundations/business-architecture.md) — o artigo trata o caso de negócio, o fluxo e as perguntas sobre stakeholders como ponto de partida, embora nunca use o termo em si.
- [Capacidade de negócio](/pt-br/foundations/business-capability.md) — o artigo estica este conceito: suas capacidades candidatas são agrupamentos inferidos a partir de arquivos de serviço, que são derivados do código, enquanto ele insiste que especialistas de domínio devem confirmar as fronteiras.
- [Arquitetura de Aplicações](/pt-br/foundations/application-architecture.md) — os componentes, serviços e regras ECA que formam a estrutura do OFBiz como aplicação.
- [Arquitetura de Dados](/pt-br/foundations/data-architecture.md) — entidades compartilhadas, seus criadores e leitores, e a questão de quem é o dono delas.
- [Arquitetura de Solução](/pt-br/foundations/solution-architecture.md) — a primeira extração e a fase limitada a um fluxo, que o artigo trata como um único passo do tamanho de um projeto.

## 🏛️ Para o Kenji
Esta é uma interpretação, não dos autores. O método do artigo se encaixa no trabalho de um arquiteto com legados, especialmente quando um papel de nível Staff significa decidir a propriedade entre equipes. Sua distinção entre uma hipótese vinda de um agente e uma decisão tomada por uma pessoa também se mapeia para as questões de governança em programas de IA, e para as disciplinas do MBA de tomada de decisão e risco. A pergunta que ele levanta para você: quando dois componentes escrevem o mesmo registro de negócio, que evidências convenceriam sua organização a nomear um único dono, e quem deveria ter a autoridade para decidir?

## 📚 Plano de leitura
### Do próprio artigo
- [Mythical Man-Month](https://en.wikipedia.org/wiki/The_Mythical_Man-Month) — a origem da afirmação de que sistemas chegam ao fim de vida pela entropia.
- [Strangler Fig Application](https://martinfowler.com/bliki/StranglerFigApplication.html) — o padrão de migração incremental sobre o qual o artigo se baseia.
- [On the criteria to be used in decomposing systems into modules](https://blog.acolyer.org/2016/09/05/on-the-criteria-to-be-used-in-decomposing-systems-into-modules/) — o princípio de ocultação de informação de Parnas, por trás da discussão sobre fronteiras.
- [Micro-frontends](https://martinfowler.com/articles/micro-frontends.html) — como fronteiras baseadas em negócio duram mais do que as baseadas em layout.
- [Event Storming](https://www.eventstorming.com/) — o método de oficina para chegar a um acordo sobre fronteiras com especialistas de domínio.
- [Balancing coupling in software design](https://www.infoq.com/podcasts/balancing-coupling-software-design) — as ideias de acoplamento e volatilidade de Khononov.
- [Integration database](https://www.martinfowler.com/bliki/IntegrationDatabase.html) — o estilo de banco compartilhado que torna a propriedade dos dados difícil.
- [Architecture Inception Canvas](https://canvas.arc42.org/architecture-inception-canvas) — o template para capturar o contexto de negócio e o escopo.
- [Gherkin/Cucumber docs](https://cucumber.io/docs) — o formato para cenários de teste orientados à especificação.
- [Apache OFBiz framework](https://github.com/apache/ofbiz-framework) — o sistema de código aberto analisado no estudo de caso.
### Para aprofundar
- Integração baseada em contratos entre módulos, comparada com tabelas compartilhadas — a alternativa prática ao banco de dados de integração descrito no artigo.
- Modelos de dados com dono único em migrações — como decidir qual componente é dono de uma entidade compartilhada e como os outros solicitam mudanças.
- Camadas anticorrupção durante migrações strangler — como um novo serviço pode se proteger das estruturas de dados legadas.

## 🔗 Conceitos
- [Banco de dados de integração](/pt-br/concepts/architecture/integration-database.md)
- [Agente de IA](/pt-br/concepts/ai-ml/ai-agent.md)
- [Arquitetura de software](/pt-br/concepts/architecture/software-architecture.md)
- [Acoplamento e coesão](/pt-br/concepts/architecture/coupling-cohesion.md)
- [Arquitetura orientada a eventos](/pt-br/concepts/architecture/event-driven-architecture.md)
- [Shadow testing](/pt-br/concepts/software-engineering/shadow-testing.md)
- [Differential testing](/pt-br/concepts/software-engineering/differential-testing.md)
- [Migração strangler fig](/pt-br/concepts/architecture/strangler-fig.md)
- [Governança de dados e qualidade de dados](/pt-br/concepts/data/data-governance-quality.md)
- [Microservices](/pt-br/concepts/architecture/microservices.md)
- [Harness de agente](/pt-br/concepts/ai-ml/agent-harness.md)
- [Modelo de dados (relacional, documento, grafo)](/pt-br/concepts/data/data-model.md)
