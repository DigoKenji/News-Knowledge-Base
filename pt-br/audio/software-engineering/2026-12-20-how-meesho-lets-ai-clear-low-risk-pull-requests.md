---
type: Narration
title: Como a Meesho deixa a IA aprovar pull requests de baixo risco
description: Episódio de áudio (cerca de 8 minutos) sobre a nota "Como a Meesho deixa a IA aprovar pull requests de baixo risco".
narrates: /notes/software-engineering/2026-12-20-how-meesho-lets-ai-clear-low-risk-pull-requests.md
lang: pt-br
order: 2
est_minutes: 8
style: dialogue
translation_of: /audio/software-engineering/2026-12-20-how-meesho-lets-ai-clear-low-risk-pull-requests.md
---
A: {Upbeat, curious, leaning in} Hoje o papo é sobre como a Meesho deixa a inteligência artificial, a IA, aprovar pull requests de baixo risco. A Meesho é um marketplace indiano de e-commerce, e o artigo é da OpenAI News, publicado em 15 de dezembro. Por que um arquiteto deveria se importar?

B: {Calm, confident explanation with natural pauses} Porque a pergunta de verdade é quem pode aprovar uma mudança. Conforme a IA escreve mais código, uma mudança pode parecer correta em um serviço e, mesmo assim, quebrar os serviços que dependem dele. Revisar só o diff deixa isso passar.

A: {Thoughtful, slowing down} Então o revisor precisa olhar além das linhas que mudaram. Entendi. O que a Meesho construiu, afinal?

B: {Warm, matter-of-fact} É uma ferramenta chamada mReview. A parte interessante é como eles medem isso. |Isso.| Eles não contam comentários. Eles contam quantos desses comentários os desenvolvedores resolvem. Vibin Reddy, principal engineer, resume de forma direta: "a gente sabe que os devs só confiam na ferramenta quando eles estão resolvendo os comentários."

A: {Surprised, half laughing} Espera, então comentário que ninguém resolve é basicamente ruído?

B: {Calm, confident explanation} Mais ou menos. Comentário só ajuda se alguém age sobre ele, então a resolução é um sinal de confiança melhor do que o volume.

A: {Curious, leaning in} Beleza, qual é a ideia central?

B: {Calm, confident explanation with natural pauses} A tese é que um revisor de IA só ganha confiança se verificar os próprios achados contra o código, e se mandar as mudanças mais arriscadas para humanos. <short pause> Então a aprovação automática só vale para mudanças de baixo risco, com todos os comentários resolvidos.

A: {Warm, checking the landing} Ou seja, a máquina confere o próprio trabalho, e as decisões arriscadas continuam com gente.

B: {Calm} Exato, e os detalhes são onde fica interessante.

A: {Curious, leaning in} Beleza, vamos por partes. Por que o mReview lê o código em volta de uma mudança?

B: {Calm, confident explanation with natural pauses} Porque os bugs mais difíceis ficam fora das linhas que a pessoa alterou. É aí que entra o blast radius. Um desvio rápido: o blast radius é o conjunto de consumidores, repositórios ou serviços afetados quando a interface de um componente muda. Ele mostra o quanto uma mudança é arriscada e quem precisa participar. |Hum.| O mReview é construído justamente em cima desse risco.

A: {Puzzled, playful} Beleza, e sobre o que ele roda? Vi o GPT-6.1 Sol e algo chamado Codex SDK.

B: {Calm, confident explanation} O GPT-6.1 Sol é um large language model, o tipo de IA que lê e escreve texto. A Meesho escolheu porque ele consegue raciocinar sobre problemas que atravessam uma quantidade enorme de código. O Codex SDK é a ferramenta usada para guiar esse modelo. Um desvio rápido: um SDK, o software development kit, é uma biblioteca que deixa o seu programa chamar as funções de um produto pelo código, em vez de pela interface. O artigo não diz quais chamadas o mReview faz.

A: {Curious} Então "multi-agent" quer dizer vários desses rodando ao mesmo tempo?

B: {Calm, confident explanation} Isso. É o que se chama de multi-agent orchestration. Um desvio rápido: um AI agent é um modelo de linguagem que decide os próprios passos, usa ferramentas e se ajusta ao que observa, com pouca supervisão humana. O mReview roda três especialistas lado a lado. Um procura erros em como o código funciona, outro procura problemas de segurança, e outro procura mudanças que possam deixar a aplicação mais lenta. Cada um aponta possíveis problemas mesmo quando não tem certeza, porque um bug perdido custa mais do que um alarme falso.

A: {Skeptical, leaning in} Espera, se todo detector aponta alguma coisa, os revisores não vão se afogar em ruído?

B: {Calm, explanatory} Essa é a decisão de design principal. <short pause> Outro agente confere cada achado. Ele rastreia a mudança pelo código que a chama e pelos serviços com que ela interage. Se ele não consegue apontar código que sustente o achado, o achado é descartado. Um desvio rápido: isso é o adversarial review. O trabalho do segundo agente é achar a falha na afirmação do primeiro, não repeti-la.

A: {Impressed} Então o ruído é aceito na detecção e removido depois.

B: {Warm, matter-of-fact} Exato. Outro agente junta os duplicados, e só blockers e warnings chegam ao pull request. O artigo não define esses dois níveis em detalhe, então tome-os como termos do próprio texto. |É.|

A: {Playful, leaning in} O artigo tem um exemplo ótimo de um teste que não consegue falhar.

B: {Calm, explanatory} Uma pull request adicionou preços de produto a um relatório de analytics, junto com um teste para checar se cada preço continuava ligado ao item certo. Só que o teste deu o mesmo preço para todos os itens. Trocar dois itens não mudaria nada, então o teste passaria mesmo com a ordem errada. <short pause> O mReview marcou isso como blocker, e a correção entrou antes do merge. Um desvio rápido: um tautological test é um teste cuja verificação não consegue falhar, então ele passa estando o código certo ou errado.

A: {Thoughtful} E isso piora conforme os agentes de programação escrevem mais dos próprios testes.

B: {Calm, explanatory} Isso. Aí entra o verification tax, a parcela crescente do tempo de engenharia gasta checando código gerado por IA, que pode anular a velocidade ganha ao gerá-lo. É um termo recente e informal. O ponto do artigo é que testes escritos por agentes precisam do mesmo escrutínio que o código que eles cobrem.

A: {Serious, leaning in} E quando ele aprova sem um humano?

B: {Calm, confident explanation with natural pauses} Só quando a pull request é de baixo risco e todos os comentários dela estão resolvidos. As duas condições precisam valer. Se o mReview tem dúvida sobre o risco, ele atribui o nível mais alto. Isso é o human-in-the-loop: uma pessoa designada revisa ou aprova a saída antes de qualquer ação, e continua responsável pela decisão.

A: {Upbeat, curious} Então onde isso aparece em um sistema que um arquiteto desenha?

B: {Calm, confident explanation} Em qualquer lugar onde rode um revisor ou scanner automático. Os exemplos do próprio artigo são o impacto entre serviços, em que uma mudança está certa localmente mas quebra um serviço dependente, e o teste com o mesmo preço para todos os itens. O mesmo padrão vale para a governança de arquitetura: um controle de revisão que verifica o blast radius e manda as mudanças incertas para pessoas é um mecanismo de governança, não só uma escolha de ferramenta.

A: {Serious, leaning in} E o que a gente precisa vigiar?

B: {Calm} Três coisas. Primeiro, mandar cada saída de detector direto para o pull request. Esses comentários não apontam código real, e as pessoas param de confiar na ferramenta. A correção é uma etapa de verificação antes de qualquer postagem.

A: {Quick} Segundo?

B: {Calm} Dados de teste em que todos os valores são iguais, então a asserção passa para qualquer saída. <short pause> Dê dados distintos a cada caso, e confira se uma versão deliberadamente errada faz o teste falhar.

A: {Thoughtful} E terceiro?

B: {Calm, explanatory} Aprovar com base em uma condição só. Baixo risco sozinho não basta, e comentários resolvidos sozinhos também não. Mudanças ambíguas vão para revisão humana por padrão. |Uhum.|

A: {Warm, summarizing} <long pause> O revisor da Meesho ganha confiança ao checar os próprios achados contra o código e ao medir se os desenvolvedores agem sobre os comentários. Ele lê além do diff, porque o blast radius mora nos serviços dependentes. E só aprova automaticamente mudanças de baixo risco com todos os comentários resolvidos.

A: {Curious, inviting} Duas perguntas para você pensar, Kenji. <short pause> Que evidência um achado automatizado precisaria ter na sua organização para contar? E quais dos seus serviços estariam dentro do blast radius da próxima mudança que você publicar?
