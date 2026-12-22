---
type: Narration
title: 'Descoberta Assistida por IA de Sistemas Legados: Recuperando o Contexto de Negócio e a Estrutura do Sistema no Apache OFBiz'
description: 'Episódio de áudio (cerca de 7 minutos) sobre a nota "Descoberta Assistida por IA de Sistemas Legados: Recuperando o Contexto de Negócio e a Estrutura do Sistema no Apache OFBiz".'
narrates: /notes/architecture/2026-12-22-ai-assisted-discovery-of-legacy-systems-recovering-business.md
lang: pt-br
order: 1
est_minutes: 7
style: dialogue
notion_url: https://app.notion.com/p/43ebaf74172d8121a8b5fb7c4fdeef72
translation_of: /audio/architecture/2026-12-22-ai-assisted-discovery-of-legacy-systems-recovering-business.md
---
A: {Upbeat, curious, leaning in} Hoje o papo é "AI-Assisted Discovery of Legacy Systems", do InfoQ, com Ashok Patidar, David Gagne, Joshua Hoke e Leela Kumili. Por que um arquiteto deveria se importar?

B: {Calm, confident explanation with natural pauses} Porque a descoberta é onde os projetos legados travam. Especialistas podem passar meses só tentando entender o que o sistema faz. Os autores testam isso no Apache OFBiz, um sistema de planejamento de recursos empresariais de código aberto, ou ERP. |Uhum.|

A: {Interested, nodding along} O que é um agente de IA, nesse artigo?

B: {Patient, clear} Rapidinho, um parêntese: um agente é um modelo que escolhe ações e ferramentas passo a passo rumo a um objetivo, observando os resultados e se adaptando, com pouca supervisão.

A: {Thoughtful} Então ele pode acelerar a descoberta sem tomar as decisões por você?

B: {Warm, thoughtful} É essa a tese. Os mapas que os agentes produzem são hipóteses. As pessoas ainda decidem os limites dos módulos, a propriedade dos dados e por onde começar.

A: {Checking the point, slightly amused} Então o agente rascunha, e o time julga. <short pause> É essa a frase resumo?

B: {Quick, agreeing} Sim. |Pois é.| Essa é a tese inteira.

A: {Curious, leaning forward} Por que não simplesmente apontar a IA para o código inteiro?

B: {Calm, cautionary} Esse é o anti-pattern. Ele produz detalhes precisos que ninguém precisa. <short pause> Os autores enquadram primeiro o negócio, usando o Architecture Inception Canvas: caso de negócio, contexto, visão funcional, metas de qualidade e restrições.

A: {Surprised, half laughing} Cinco perguntas para começar?

B: {Calm} Rapidinho, um parêntese: arquitetura de software é a estrutura fundamental de um sistema, suas partes principais, como elas se relacionam e os princípios por trás da evolução. O canvas deixa de fora uma pergunta que os autores consideram essencial: o escopo. O escopo do varejista de exemplo vai do pedido ao pagamento.

A: {Thoughtful} Por que o escopo é tão vital ali?

B: {Calm, explaining} Porque cada mudança no tratamento de pedidos leva semanas. Pedidos, estoque e pagamentos são construídos e liberados juntos. |Uhum.| Então o escopo é um único fluxo de trabalho.

A: {Curious, leaning in} Como o agente mapeou isso?

B: {Calm, confident} Ele não atuou como o scanner. O time pediu que ele escrevesse um, para que os engenheiros possam rodar de novo e conferir as contagens com a fonte. Assim os resultados ficam repetíveis e revisáveis.

A: {Curious} E os limites dos módulos?

B: {Calm, confident} A ocultação de informação ajuda. Cada módulo deve encapsular decisões que tendem a mudar juntas. <short pause> Um experimento no checkout deve ficar dentro de ordering, sem espalhar para accounting.

A: {Skeptical} Mas os limites de componentes nem sempre coincidem com as capacidades, né?

B: {Calm} Isso. Só o componente de produto tem vinte e um arquivos de definição de serviço, o que sugere pelo menos seis capacidades candidatas. |Hum.| Duas capacidades podem conversar o tempo todo e ainda ter donos diferentes. Isso é para especialistas do domínio, usando Event Storming, uma oficina que mapeia eventos de negócio em conjunto.

A: {Puzzled, leaning in} De onde vêm as dependências escondidas?

B: {Calm, explaining} Muitas vezes, de regras evento-condição-ação, ou ECA. <short pause> Rapidinho, um parêntese: uma regra ECA é uma configuração que diz qual serviço roda quando outro é invocado e uma condição é verdadeira. Quem chama não o invoca diretamente.

A: {Thoughtful} Tipo um cancelamento de pedido liberando os pagamentos?

B: {Calm} Isso. No código todo, 100 de 363 ações de regras disparam um serviço em outro componente. Mas são contagens de configuração declarada, não chamadas observadas em tempo de execução.

A: {Skeptical, interested} Então o que você faz com essa regra de cancelamento?

B: {Calm} Três opções. Manter, já que regras em processo são baratas enquanto tudo é implantado junto. Torná-la explícita, com um evento, um registro de que algo aconteceu, que pagamentos assina. Ou movê-la para pagamentos, se for uma política de pagamentos.

A: {Curious} Como você escolhe?

B: {Patient, explaining} Acoplamento é o quanto um módulo depende de outros, então mire baixo. O teste de volatilidade do Khononov ajuda. <short pause> Se o código raramente muda, o acoplamento pode ficar. Se o negócio está prestes a mudar, torne-o explícito primeiro.

A: {Interested} E o lado dos dados?

B: {Calm, confident} O cabeçalho do pedido é referenciado em nove componentes. Isso é um banco de dados de integração: várias aplicações leem e escrevem direto em um único banco. Três entidades têm mais de um criador.

A: {Surprised} Vários escritores?

B: {Calm, cautionary} Anti-pattern, sim. Rapidinho, um parêntese: governança de dados é a autoridade sobre como os dados são gerenciados, sua propriedade e responsabilização. O enquadramento do artigo aponta para um dono por entidade, com os outros pedindo mudanças por meio de um contrato, embora nunca diga "dono nomeado".

A: {Reflective} Como um time confiaria na substituição?

B: {Calm, explaining} Planeje a validação cedo e encontre os casos de borda. <short pause> Imagine que um cliente peça mais do que tem em estoque. Rejeitar, deixar em backorder ou enviar parte agora?

A: {Half laughing} Cinco formas de responder isso. <chuckles> Chuto que nenhuma basta sozinha.

B: {Calm} Isso, e o artigo não escolhe nenhuma. Ler código é lento e precisa de especialistas escassos. Agentes são mais rápidos, mas um analista precisa verificá-los.

A: {Thoughtful} E o teste de caixa-preta?

B: {Calm, explaining} É parecido com teste diferencial: roda o código antigo e o novo com as mesmas entradas gravadas, depois compara as saídas. |Uhum.|

A: {Upbeat} Por onde começar, entre todos esses hotspots?

B: {Calm} Olhe o controle de versão: quais arquivos mudam mais, e quais mudam juntos? Agentes conseguem mapear esses hotspots. Escolher entre eles é trabalho humano, porque o agente não consegue julgar valor de negócio nem apetite a risco.

A: {Skeptical} Então o hotspot mais emaranhado é o alvo óbvio?

B: {Cautionary} Esse é o anti-pattern. Pese os candidatos pelo valor da mudança e pelo risco de extração, e comece por uma capacidade de menor risco.

A: {Upbeat} Tipo o fulfillment decisioning?

B: {Confident} Isso. Ele decide qual unidade atende um pedido, e o ship-from-store muda isso diretamente. Rapidinho, um parêntese: uma migração strangler fig direciona funcionalidades, uma de cada vez, para uma nova implementação ao redor do sistema legado, até que o antigo possa ser desligado.

A: {Thoughtful} E como eles rodam isso com segurança?

B: {Calm} Lado a lado. O novo serviço recebe as mesmas entradas, enquanto o sistema legado ainda decide os resultados. Isso é bem parecido com shadow testing. <short pause> Reservas e outras escritas ficam no sistema legado, então o rollback é só redirecionar o tráfego de volta.

A: {Half laughing} Rollback é uma mudança de roteamento. Arrumado.

B: {Calm, explaining} Na prática, esse é o primeiro passo do varejista. O fulfillment decisioning pode virar um microservice, um serviço pequeno e implantável de forma independente, que é dono dos próprios dados e de uma capacidade de negócio.

A: {Serious, leaning in} E o maior risco?

B: {Calm} Redesenhar durante a primeira mudança. <short pause> Bugs de migração se misturam com as mudanças intencionais. Então mova como está, e agende o redesenho como um próximo passo.

A: {Warm, summarizing} <long pause> Vamos fechar. Agentes de IA aceleram a descoberta, mas os mapas produzidos são hipóteses. As pessoas decidem os limites, a propriedade dos dados e por onde começar. O sistema legado continua sendo a fonte da verdade enquanto o novo serviço roda ao lado.

B: {Calm, quietly} Essa é a peça resumida em um fôlego.

A: {Inviting, curious} Duas perguntas para pensar. Primeiro, o que decide se uma regra de cancelamento fica, vira evento ou se move? Segundo, por que uma capacidade que quase só lê é uma primeira extração mais segura?
