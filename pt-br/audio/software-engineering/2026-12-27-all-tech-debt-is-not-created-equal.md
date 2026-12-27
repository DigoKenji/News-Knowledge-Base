---
type: Narration
title: Nem toda dívida técnica é criada igual
description: Episódio de áudio (cerca de 7 minutos) sobre a nota "Nem toda dívida técnica é criada igual".
narrates: /notes/software-engineering/2026-12-27-all-tech-debt-is-not-created-equal.md
lang: pt-br
order: 2
est_minutes: 7
style: dialogue
notion_url: https://app.notion.com/p/443baf74172d812aae52e7e17539b32e
translation_of: /audio/software-engineering/2026-12-27-all-tech-debt-is-not-created-equal.md
---
A: {Upbeat, curious, leaning in} Hoje o episódio é "Nem toda dívida técnica é criada igual", uma palestra da InfoQ com Joy Ebertz. Por que um arquiteto deveria se importar? Porque todo sistema que você desenha carrega dívida, e alguém precisa decidir o que é pago primeiro.

B: {Calm, confident explanation with natural pauses} A tese da palestra é que você não deve ranquear a dívida pelo quanto ela irrita os engenheiros. Ranqueie traduzindo os custos dela em termos de negócio, pra que ela possa ser pesada contra as funcionalidades do produto.

A: {Skeptical, half smiling} Engenheiro não vai gostar disso. <short pause> Não é consertar o código a escolha responsável?

B: {Warm, patient} Geralmente parece que sim. Ebertz descreve uma trajetória de carreira que muitos de nós reconhecemos: entregar muita coisa cedo, e depois virar para o lado de querer tudo perfeito. |Uhum.| Mas o negócio precisa sobreviver primeiro.

A: {Curious} Então qual é a grande ideia?

B: {Calm, explaining slowly} Dívida técnica é o custo futuro de escolher uma solução rápida agora em vez de uma melhor. Como a dívida financeira, ela cobra juros, que é o esforço extra em cada mudança posterior, até alguém refatorar tudo. A tese: <short pause> precifique esses juros e depois compare com todo o resto.

A: {Checking, quietly} Então a dívida recebe o mesmo business case de uma funcionalidade.

B: {Brisk, agreeing} Isso. |Pois é.| Seis perguntas levam você até lá.

A: {Focused, leaning in} Me explica elas.

B: {Patient} Primeiro, o custo de não fazer nada, em três eixos. Amplitude: são alguns desenvolvedores, ou quase todo mundo? Profundidade: quão ruim é para cada pessoa? Efeito cascata: isso se espalha? Um cliente grande vai embora, e convence mais cinco a fazer o mesmo.

A: {Sharp, half laughing} <chuckles> Então um bug de login pode te custar cinco clientes. <short pause> E a segurança?

B: {Calm} Segurança é a bomba-relógio. A maioria dos patches é pequena, e a palestra diz "sim, você deveria simplesmente fazer". Os mais complicados exigem julgamento sobre a probabilidade do impacto e sobre quão grave ele seria. Isso faz parte da gestão de vulnerabilidades: o programa contínuo de encontrar falhas, ranqueá-las por severidade e exposição, corrigi-las e verificar o resultado.

A: {Thoughtful} Segunda pergunta: o custo de corrigir.

B: {Calm} As pessoas esquecem as partes maiores. Tem o custo de oportunidade, as funcionalidades que você não construiu. Tem o treinamento, quando todo mundo aprende um framework novo. E tem manter dois sistemas rodando ao mesmo tempo, que, segundo a palestra, significa pagar o dobro.

A: {Wincing} O dobro. Me fala que tem uma história.

B: {Wry, relaxed} Tem. Uma troca de autorização parecia pronta. Aí o time rodou shadow testing, que é mandar para o sistema novo uma cópia do tráfego real enquanto o antigo ainda controla os resultados de verdade. |Ah.| Descobriram uma funcionalidade que tinham esquecido por completo. O espelho pegou isso antes dos clientes.

A: {Skeptical, playful} Terceira: a gente precisa da correção certa? Não é a escolha profissional?

B: {Calm} Muitas vezes é a mais cara. A palestra diz "às vezes dá pra chegar a 80% do que você quer com uma correção bem pequena". Um job noturno poderia derrubar o banco de testes, em vez de limpar depois de cada teste. Uma funcionalidade de quatro semanas poderia ter sido uma hora de hardcoding, limitada a um espaço.

A: {Curious} Quarta: agora é a hora certa?

B: {Patient} Confira as tendências. O sistema está melhorando sozinho? Se um padrão ruim está se espalhando, quanto mais você espera, mais cópias aparecem, e a troca fica mais difícil. Mas se a dor vai passar, esperar pode ser a melhor jogada. As ferramentas também importam. Ebertz agora faz algumas tarefas com inteligência artificial, IA, que antes eram "muito difíceis e chatas". |Isso.|

A: {Wry} Quinta: vamos chegar à linha de chegada?

B: {Amused, weary} Uma base de código PHP tinha modelos com milhares de linhas. O time adicionou actions, depois um time de framework adicionou "novas actions", depois "novas, novas actions". As migrações nunca terminaram, então as três sobrevivem. O veredito de Ebertz: várias gerações lado a lado é uma bagunça gigante.

A: {Incredulous} Três versões da mesma ideia, todas vivas?

B: {Calm} Isso. Uma funcionalidade de revendedor que sincronizava dados entre Salesforce e um sistema interno inverteu o sentido, depois travou três quartos do caminho, quando os desenvolvedores foram realocados. O código ainda faz os dados fluírem nos dois sentidos. O conselho: mantenha o sentido original e faça mudanças pequenas.

A: {Skeptical} Sexta: vai realmente melhorar as coisas?

B: {Patient} As decisões originais pesaram prós e contras. Com o tempo, os times ficam obcecados com os contras, e a substituição resolve alguns deles, mas esquece os prós. Pegue gestão de identidade e acesso, IAM, os sistemas que gerenciam identidades e controlam o que cada uma pode acessar. Um time trocou por um serviço de autenticação de terceiros. No começo, os prós superavam os contras. Aí os bugs do fornecedor se acumularam, e alguns clientes mantiveram o single sign-on, SSO, legado, então o time continuou rodando o próprio. |Uhum.|

A: {Thoughtful} Então os checkpoints importam.

B: {Calm} Isso. Pergunte se o projeto ainda vale a pena continuar, ou se deveria ser encerrado. As pessoas sempre ficam um pouco com medo de desligar algo que defenderam.

A: {Curious, leaning in} Como você faz a liderança financiar isso?

B: {Calm, confident} Divida os custos em dois. O custo atual é o custo contínuo do problema. O custo futuro é o custo fixo da correção, mais a manutenção dela. Ebertz diz que um projeto é "inviável se o seu custo futuro incremental for maior que o seu custo atual incremental".

A: {Amused} Me dá um número.

B: {Calm} Um patch de segurança: a chance de exploração é "muito pequena, 5%". O custo esperado é probabilidade vezes impacto. A correção é pequena, então "provavelmente vale a pena pra maioria das pessoas".

A: {Curious} E a IA? Ela não só faz a bagunça mais rápido?

B: {Calm, explaining} A palestra diz que a IA está amplificando problemas que já existiam. Vibe coding, que é pedir algo para uma IA, aceitar o resultado e julgar o sucesso pelo fato de parecer funcionar, sem specs ou testes formais, tudo bem para uma ferramenta interna isolada. <short pause> É arriscado para migrações, segurança e mudanças difíceis de reverter.

A: {Skeptical} Então a gente precisa se preocupar?

B: {Calm} A resposta dEbertz: "depende. A gente se preocupa se ela está criando bagunça nesses grandes sentidos". Bagunça pequena e fácil de limpar tá tranquila.

A: {Blunt} Qual é a armadilha a evitar?

B: {Patient} Argumentar com base em senioridade. A liderança ouve "sou sênior, confia em mim", e o projeto é recusado. Traduza o problema em custos comparáveis.

A: {Warm, summarizing} Então: dívida importa, e deve ser precificada em termos de negócio, como qualquer funcionalidade. Seis perguntas dão a estrutura, desde o custo de não fazer nada até se o projeto realmente vai ajudar. E a IA amplifica a dívida existente, então concentre sua preocupação nas áreas de alto risco.

A: {Warm, inviting} <long pause> Duas perguntas para ruminar. <short pause> Qual migração inacabada nos seus sistemas você pararia, terminaria ou reduziria? E onde você aceitaria a bagunça da IA, e onde não aceitaria?
