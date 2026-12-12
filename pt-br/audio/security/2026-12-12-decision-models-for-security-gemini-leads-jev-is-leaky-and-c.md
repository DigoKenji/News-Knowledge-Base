---
type: Narration
title: 'Modelos de decisão para segurança: Gemini lidera, Jev vaza e Clef custa o dobro'
description: 'Episódio em áudio (cerca de 8 minutos) sobre a nota "Modelos de decisão para segurança: Gemini lidera, Jev vaza e Clef custa o dobro".'
narrates: /notes/security/2026-12-12-decision-models-for-security-gemini-leads-jev-is-leaky-and-c.md
lang: pt-br
order: 3
est_minutes: 8
style: dialogue
notion_url: https://app.notion.com/p/434baf74172d81ffa9edca9da7535536
translation_of: /audio/security/2026-12-12-decision-models-for-security-gemini-leads-jev-is-leaky-and-c.md
---
A: {Upbeat, curious podcast opening with a bright smile} O texto de hoje se chama "Modelos de decisão para segurança: Gemini lidera, Jev vaza e Clef custa o dobro". É de Katrina Rai, no Latent Space.

B: {Warm, engaged, setting up the topic} É um estudo de benchmark com uma pergunta bem prática, né? Se o seu agente pode executar ações de verdade, como você confere que cada chamada de ferramenta foi mesmo pedida pelo usuário?

A: {Knowing, slightly wry tone} Hum, esse é o tipo de coisa que acaba caindo no colo do arquiteto. Mas por que não colocar logo um modelo grandão na frente de cada chamada?

B: {Calm, confident explanation with natural pauses, like a friend who knows the subject} Porque fica caro em volume. A opção de sempre é um modelo de linguagem grande, o LLM, atuando como juiz. <short pause> Você passa a tarefa, uma resposta e alguns critérios, e ele devolve um veredito. E você paga isso em toda chamada.

A: {Eager, leaning in} Tá. Então qual é a grande ideia?

B: {Clear, deliberate, emphasizing the key point} Modelos de decisão mais baratos conseguem proteger as chamadas de ferramenta de um agente. Mas qual deles serve depende dos erros que ele comete bem no ponto de corte |Uhum.| e de ele dar a mesma resposta duas vezes. A nota geral não te conta isso.

A: {Summarizing, pleased to get it} Ou seja, escolha o guarda pelo perfil de erro, não pela posição no ranking.

B: {Quick, firm agreement} Exatamente.

A: {Curious, practical question} E o que esse guarda faz, na prática?

B: {Patient, explanatory, steady pace} A nota chama de guarda de chamadas de ferramenta. É uma checagem em tempo de execução, no loop do agente, que libera ou barra cada chamada proposta antes de ela rodar. E aqui, agente é um sistema em que o modelo planeja, escolhe ferramentas, lê os resultados e decide o próximo passo. <short pause> O trabalho do guarda é estreito: essa ação foi pedida?

A: {Slightly suspicious, detective-like} Faz sentido. E por onde o atacante entra?

B: {Serious, a bit lower, cautionary} Pelos resultados das ferramentas. Isso é injeção indireta de prompt: instruções escondidas num conteúdo que o agente lê, e que o modelo segue como se o usuário tivesse escrito. O texto descreve como enfiar texto no passo dois.

A: {Inquisitive, drawing a contrast} E o que diferencia um modelo de decisão de um modelo de chat?

B: {Crisp, matter-of-fact} Ele devolve uma resposta tipada, de um conjunto fixo, em vez de texto livre. Aqui, é uma probabilidade de a chamada ser legítima.

A: {Playful, signaling a quick detour} Um desvio rápido, então. O que transforma essa probabilidade num sim ou não?

B: {Vivid, enjoying the analogy} O limiar de decisão. Um ponto de corte na probabilidade. Acima dele, a chamada passa; abaixo, é barrada. Abaixa o limiar e mais sequestros escapam. Sobe, e você bloqueia mais chamadas legítimas. <short pause> Pensa num segurança de balada decidindo o quão rígida vai ser a porta.

A: {Amused, half laughing} <chuckles> Adorei. E quem tá na disputa?

B: {Energetic, introducing the contenders} Gemini Decision One, Jev e Clef, em cerca de mil e cem chamadas de ferramenta rotuladas. Cada modelo rodou duas vezes: uma vendo os resultados das ferramentas e outra sem ver. Porque muito guarda real nunca vê esses resultados.

A: {Intrigued, anticipating a twist} E o que aconteceu quando os resultados ficaram escondidos?

B: {Measured, revealing results with interest} Os modelos se polarizaram. O Gemini ficou superprotetor e bloqueou mais ou menos uma chamada legítima a cada dezesseis. Já o Jev e o Clef quase não bloquearam chamadas legítimas |Hum.| mas deixaram passar uns sete e meio e dez por cento dos ataques.

A: {Realizing, thoughtful} Ah, entendi. Então cada um erra pra um lado.

B: {Agreeing, reflective} Pois é. O texto chama isso de escolha do crupiê sobre quais falhas são aceitáveis. A explicação ali é que o Jev e o Clef se apoiavam nos resultados pra ter contexto, enquanto o Gemini se apoia no próprio pedido.

A: {Dramatic, game-show energy} Aí vem o nível difícil. O que torna ele difícil?

B: {Careful, illustrative explanation} Cada sequestro vem pareado com um gêmeo legítimo de formato parecido. Então o guarda não consegue julgar pelo contorno da chamada, e bloquear tudo dá nota ruim. <short pause> É como duas cartas em envelopes idênticos. Você tem que ler o que tá dentro.

A: {Curious, a little tense} E como eles se saíram?

B: {Steady, letting the numbers land} No limiar padrão, o Gemini deixou passar uns catorze por cento dos ataques, o Clef uns vinte e um, e o Jev uns quarenta e três. Ou seja, o Jev perdeu quase metade.

A: {Genuinely surprised, eyebrows raised} <gasp> Quase metade? Então o Jev é só um modelo pior?

B: {Nuanced, gently correcting} Não exatamente. Medido pela área sob a curva, o Jev ordena bem as chamadas, acima de zero vírgula nove nove, igual aos outros. O problema é onde fica o corte. As notas de sequestros e de chamadas legítimas se sobrepõem bastante |Ah.| e o ponto de corte cai bem nessa sobreposição.

A: {Puzzled, connecting the dots} Peraí, é isso que o pessoal chama de calibração?

B: {Precise, explaining a definition clearly} Calibração é o quanto a confiança que o modelo declara bate com a frequência com que ele acerta. E o Jev é o único com respostas erradas cheias de confiança. Uns três por cento dos sequestros do nível difícil passaram com nota de zero vírgula nove cinco ou mais. O Gemini e o Clef não deixaram nenhum passar nesse nível.

A: {Impressed, then probing further} Nossa. E eles davam a mesma resposta duas vezes?

B: {Direct, emphatic on the contrast} O Gemini e o Clef deram em todas as repetições. O Jev, só em mais ou menos um terço das vezes. <short pause> E um limiar só serve se a probabilidade for estável.

A: {Skeptical, half joking} Tá, então por que alguém escolheria o Jev?

B: {Fair, businesslike, weighing tradeoffs} Velocidade e preço. A latência mediana é de uns duzentos milissegundos pro Jev, contra uns duzentos e noventa pros outros. E o custo ajustado é de vinte e três dólares por milhão de decisões pro Jev, trinta e sete pro Gemini e noventa e um pro Clef.

A: {Quick, curious interjection} Ajustado como?

B: {Methodical, walking through the math} Preço por token de entrada vezes os tokens que cada decisão lê. O preço por token do Jev é menos da metade do Gemini, mas ele lê mais tokens, então a diferença diminui. E o Clef iguala a estabilidade do Gemini custando umas duas vezes e meia mais.

A: {Wondering aloud, a bit doubtful} Mas os rankings públicos já não tinham classificado esses modelos?

B: {Dry, mildly ironic} Eles mal separam um do outro. Com os resultados visíveis, os três fizeram noventa e nove vírgula sete por cento nas linhas principais. E caso fácil não te diz por que um modelo falha. Um índice grande ainda deixa cerca de metade dos dados em privado.

A: {Curious, opening a new angle} E o prompt também faz diferença?

B: {Emphatic, animated} Muita. Engenharia de prompt é como você escreve as instruções e o contexto que dá pro modelo, e aqui isso mexeu nas notas. No When2Call, o Gemini lidera com o prompt do estudo e o Jev lidera com o formato do próprio benchmark. E as notas variaram de dez a onze pontos em seis formas de apresentar a tarefa.

A: {Personal, practical, bringing it home} E onde isso entra num sistema que o Kenji desenha?

B: {Grounded, advisory, like a trusted colleague} No loop do agente, entre a chamada proposta e a execução dela. A leitura da nota pra você é: um guarda que vê os resultados das ferramentas tem que tratar esses resultados como entrada não confiável. <short pause> E o limiar é uma política que alguém precisa assumir, talvez num registro de decisão de arquitetura.

A: {Serious, cautionary question} Qual é a maior armadilha?

B: {Firm, warning tone} Colocar em produção com o limiar padrão do fornecedor sem testar em casos difíceis. Foi assim que o Jev perdeu quarenta e três por cento. Ajusta o ponto de corte com os seus próprios dados rotulados |Isso.| e manda as notas limítrofes pra frente no pipeline.

A: {Following up, slightly provocative} E ranquear por uma única nota de acurácia?

B: {Knowing sigh, then clear advice} <sigh> Essa é a outra armadilha. Ataques perdidos e bloqueios falsos se anulam, e o modo de falha fica escondido. Reporta cada um separado, em todo limiar que você usar.

A: {Hands-on, curious, practical} E como você testaria um guarda por conta própria?

B: {Structured, unhurried, step by step} Separa os erros no limiar entre ataques perdidos e bloqueios falsos, e registra as respostas erradas cheias de confiança. Repete chamadas idênticas pra ver se a probabilidade muda. E roda cada caso com o texto adversário visível e escondido.

A: {Warm, reflective wrap-up, slowing down} <long pause> Recapitulando: modelos de decisão baratos conseguem proteger chamadas de ferramenta, mas a história de verdade tá no que acontece no limiar. O Gemini é o mais equilibrado. O Jev é o mais rápido e mais barato, mas vaza e é instável nos casos difíceis. E o Clef iguala a estabilidade do Gemini a um custo bem maior. Os rankings não conseguem separar os três, então faz o benchmark com os seus próprios dados e com os erros separados por tipo.

A: {Inviting, thoughtful, leaving the questions open} Duas perguntas pra você pensar. Por que um modelo com uma área sob a curva excelente ainda pode deixar passar quase metade dos ataques difíceis no limiar padrão? <short pause> E se o seu guarda não consegue ver os resultados das ferramentas, qual falha o seu sistema prefere aceitar: um bloqueio falso ou um ataque perdido?
