---
type: Narration
title: O que é uma “software factory”, afinal?
description: Episódio de áudio (cerca de 8 minutos) sobre a nota "O que é uma “software factory”, afinal?".
narrates: /notes/software-engineering/2026-12-13-whats-a-software-factory-anyway.md
notion_url: https://app.notion.com/p/435baf74172d81a28f63d64c7afc50c1
lang: pt-br
order: 2
est_minutes: 8
style: dialogue
translation_of: /audio/software-engineering/2026-12-13-whats-a-software-factory-anyway.md
---
A: {Upbeat, curious, leaning in} Hoje o papo é "What's a software factory anyway?", do Gergely Orosz, no Pragmatic Engineer. Por que um arquiteto deveria se importar? <short pause> Porque a expressão tá em todo lugar de repente.

B: {Calm, confident explanation with natural pauses} Pois é. Quase todo fornecedor parece estar vendendo uma agora. O argumento do texto é que a maior parte disso é ferramenta de desenvolvimento melhor, não um tipo novo de fábrica.

A: {Skeptical, half smiling} Então é só um rebranding?

B: {Measured, reassuring} Mais ou menos. O texto rastreia a expressão até 1968, e essa história é a parte útil.

A: {Serious, careful} Um aviso antes de tudo. As nossas notas dizem que a fonte só estava parcialmente disponível, então a seção sobre fornecedores não tá coberta. A gente fica com o que tá aqui.

A: {Accepting, nodding} Beleza. Vamos começar pela grande ideia.

B: {Calm, clear} A tese é simples. Software factories voltam desde 1968, e elas meio que fracassaram quando significavam produção centralizada e padronizada. A onda de 2026, na visão do texto, é basicamente ferramenta e automação melhores.

A: {Checking, nodding} Então, em uma frase: julgue esses produtos pelas ferramentas que eles acrescentam, não pelo nome?

B: {Confident} Exato. É esse o teste.

A: {Curious, leaning in} Beleza, me explica. Desvio rápido primeiro: o que exatamente é uma software factory?

B: {Calm, explanatory} É um sistema administrado de forma centralizada e padronizado para produzir software, com ferramentas, procedimentos e uma organização montada em volta dele. <short pause> A expressão remonta a Bob Bemer, em 1968, num artigo chamado "The economics of software production".

A: {Interested, leaning forward} E o que ele queria?

B: {Explaining, measured} Imaginava programas construídos, verificados e usados inteiramente com ferramentas dentro de um mesmo ambiente, com controles de produtividade e qualidade. Queria dados de eficiência para que gerentes estimassem custo e prazo. |Pois é.| A General Electric, para a qual a proposta foi feita, saiu do negócio de computadores em 1970, então a ideia nunca saiu do papel por lá.

A: {Curious} E o resto da história?

B: {Calm} Em meados da década de 1970, já tinham sido construídas fábricas no Japão e nos EUA. A da Hitachi foi a primeira, e funcionou surpreendentemente bem, porque o foco era prática de desenvolvimento, não automação. A Hitachi queria resolver três coisas: falta de programadores, reclamações de clientes sobre bugs e gerentes que queriam mais controle sobre custos.

A: {Impressed} E deu certo mesmo?

B: {Warm, explanatory} O treinamento compensou. Em 1974, só sete por cento dos projetos estavam atrasados, contra setenta e quatro por cento em 1970. <short pause> Isso é uma melhoria de uns dez vezes. |Ah.| Mas os projetos atrasados ficaram em torno de treze a dezenove por cento entre 1976 e 1985.

A: {Surprised} Então quase venceram aquele problema do "software sempre atrasa"?

B: {Calm} Quase, principalmente treinando as pessoas.

A: {Curious, leaning in} E o lado americano?

B: {Explaining} A SDC, System Development Corporation, construiu sua própria Software Factory entre 1976 e 1978. Ela combinava um conjunto integrado de ferramentas, procedimentos padronizados e uma organização matricial que separava o projeto do sistema, feito nos sites dos clientes, do desenvolvimento, feito na fábrica.

A: {Leaning in} Parece sólido. Então o que deu errado?

B: {Calm, slightly grim} Nove dos primeiros dez projetos terminaram no prazo. O décimo, um sistema da Polícia de Los Angeles, quebrou tudo. <short pause> A equipe pouco sabia de trabalho policial, o escopo foi crescendo, e só a análise de requisitos levou dois anos.

A: {Gasp, mock dismay} Dois anos só de requisitos? <gasp> Eita.

B: {Calm, matter-of-fact} Pois é. |Hum.| A lição é o conhecimento de domínio. Depois, a SDC voltou para equipes de projeto dedicadas.

A: {Curious, leaning in} Então o que fez a expressão ficar barulhenta de novo em 2026?

B: {Explaining, relaxed} Modelos de IA ficaram bons em escrever código, e os desenvolvedores passaram a rodar vários agentes ao mesmo tempo. Dá a sensação de gerenciar um time. O próximo passo é deixar os agentes conferindo o trabalho uns dos outros enquanto o engenheiro dorme.

A: {Puzzled, leaning in} É aí que entram os Ralph loops, né?

B: {Calm, explanatory} Isso. Desvio rápido: um Ralph loop é um laço ingênuo que repetidamente pede algo a um agente de código, a partir de um contexto limpo, até os critérios de sucesso do plano serem atingidos.

A: {Amused} Tirado do Simpsons? Escolha ousada.

B: {Calm, dry} Ha, pois é. Geoffrey Huntley descreveu a técnica em meados de 2025, e na sua forma mais pura é um loop em Bash. Huntley disse que a técnica "has defects, but these are identifiable and resolvable through various styles of prompts."

A: {Thoughtful, slightly rueful} E pegou?

B: {Calm} Mais ou menos. A engenharia de loops foi um termo da moda por alguns meses, e depois os harnesses embutiram o loop atrás de um comando simples. Desvio rápido: um agent harness é tudo o que existe em volta do modelo: monta o contexto, oferece as ferramentas e roda o loop.

A: {Thoughtful} Então a maioria de nós não precisa mais montar o próprio loop.

B: {Confident} A não ser que você construa um harness. A nota considera montar o seu próprio ambiente de loop um anti-padrão.

A: {Curious, leaning in} Agora a dark factory. Parece dramático.

B: {Explaining, measured} O nome vem de fábricas tocadas por robôs, sem luzes, porque não há humanos ali. Dex Horthy, que cunhou o termo context engineering, passou boa parte de um ano tentando montar uma. Funcionou por alguns meses, até a base de código ficar complexa demais para consertar. Então ele jogou tudo fora.

A: {Surprised, half laughing} Uau. E qual é o meio-termo?

B: {Calm, clear} A distinção principal do Horthy é que, no nível micro, você pode ter muitos dark loops. Se um agente de revisão aponta um problema, ele volta para o agente construtor para corrigir. Nenhum humano é necessário nesse loop. A dark factory completa, em que ninguém lê código nenhum, é a versão que deu errado para ele.

A: {Skeptical} E "slop in, slop out" é a regra dele?

B: {Calm, firm} É. Se você terceiriza o seu raciocínio, |Uhum.| você recebe lixo. Então mantenha a especificação e as decisões de design com um humano, e deixe o agente executar. Desvio rápido: human-in-the-loop significa que uma pessoa designada revisa ou aprova o resultado da IA antes de qualquer ação ser tomada.

A: {Upbeat, curious} As empresas construíram mesmo essas coisas?

B: {Calm, measured} Construíram. OpenAI, Ramp, Stripe, Uber e Monzo descrevem configurações parecidas, com harnesses de código em nuvem, AI code review e monitoramento de produção agentivo.

A: {Skeptical, leaning in} Então isso é um novo tipo de fábrica?

B: {Measured} O veredito do artigo: o que foi visto é melhoria de ferramentas de desenvolvimento, o que já é impressionante por si só. <short pause> Mas a IA escreve muito mais código, muito mais rápido. Isso significa muito mais código para humanos revisarem, o que faz a revisão humana parecer condenada.

A: {Thoughtful} E é aí que entra o verification tax, imagino.

B: {Calm, explanatory} Isso. O verification tax é o custo de checar um trabalho que você não escreveu. Escrever código ficou mais barato, mas cada linha ainda precisa ser entendida, revisada e testada.

A: {Curious, leaning in} Então onde isso aparece para um arquiteto?

B: {Explaining, calm} A nota lê uma fábrica como uma decisão de arquitetura sobre onde ficam os padrões, o conhecimento de domínio e a capacidade de revisão. Se o time tem capacidade de revisão, os dark loops podem ampliá-la. Se falta conhecimento de domínio, uma fábrica central tende a falhar, como na SDC.

A: {Thoughtful} Então é menos sobre ferramentas e mais sobre onde o conhecimento mora.

B: {Confident} Exato. |É.| As ferramentas são a parte fácil.

A: {Serious, leaning in} O que a gente deve observar com mais atenção?

B: {Calm} Quatro anti-padrões. Uma fábrica central cujo pessoal não tem conhecimento de domínio. Uma metodologia imposta a todo tipo de software. Montar o próprio ambiente de loop. E a dark factory completa, sem nenhum humano lendo o código.

A: {Amused, half laughing} A dark factory completa soa como discurso de vendedor.

B: {Amused, relaxed} <chuckles> Soa mesmo. A nota trata isso como a falha, não como o objetivo.

A: {Warm, summarizing} <long pause> As software factories são tentadas desde 1968, e quase sempre fracassaram quando significavam produção centralizada. A onda de 2026 é majoritariamente ferramenta melhor, e ela cria mais código para revisar. Julgue esses produtos pelo que acrescentam.

A: {Calm, reflective} Duas perguntas para pensar, e eu deixo as respostas com você. Primeira: quais partes da governança da sua arquitetura poderiam rodar com segurança como dark loops, e quais ainda precisam de um humano que consiga ler o código? Segunda: onde está o conhecimento de domínio nos seus sistemas, e ele está perto de quem constrói?
