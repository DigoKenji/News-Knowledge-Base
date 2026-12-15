---
type: Narration
title: 'NeurIPS 2026 Keynote - Evals: o restante do iceberg e horizontes para explorar'
description: 'Episódio de áudio (cerca de 8 minutos) sobre a nota "NeurIPS 2026 Keynote - Evals: o restante do iceberg e horizontes para explorar".'
narrates: /notes/ai-ml/2026-12-15-neurips-2026-keynote-evals-the-rest-of-the-iceberg-and-horiz.md
notion_url: https://app.notion.com/p/437baf74172d8130a47fe8b8b37193ed
lang: pt-br
order: 2
est_minutes: 8
style: dialogue
translation_of: /audio/ai-ml/2026-12-15-neurips-2026-keynote-evals-the-rest-of-the-iceberg-and-horiz.md
---

A: {Upbeat, curious, leaning in} O episódio de hoje vem de uma keynote da NeurIPS 2026 chamada "Evals: The Rest of the Iceberg and Horizons to Explore", de Eugene Yan, publicada em 12 de dezembro. <short pause> Por que um arquiteto deveria se importar com evals?

B: {Calm, confident, a touch wry} Porque uma única pontuação numa tabela de resultados pode fazer a escolha de um modelo parecer óbvia quando não é. Evals são os testes que medem o quão bem um modelo se sai. O ponto de Yan é que um número agregado por eval esconde erros do avaliador (grader), ruído de infraestrutura, penalidades de escopo, falta de confiabilidade e o tempo humano gasto consertando falhas.

A: {Curious, slightly skeptical} É muita coisa que um número só pode esconder. Então por que um ganho num leaderboard significaria pouco?

B: {Calm, explanatory} Porque, até você checar os avaliadores, repetir as execuções e contar o esforço de revisão, você não sabe quanto esse ganho vale. A tese é que evals devem ser auditados em três coisas: validade, confiabilidade e esforço.

A: {Reflective, leaning in} Então a pontuação é onde você começa, não onde você para. Primeiro, por que isso está mais difícil agora? Afinal, os modelos estão fazendo mais coisas.

B: {Calm, explanatory} Estão, e o trabalho ficou mais amplo e mais longo. Amplo porque saiu de código, matemática e finanças, que eram fáceis de verificar, e foi para trabalho com conhecimento, uso de computador e fluxos de agentes.

A: {Surprised} E mais longo? Quanto tempo estamos falando?

B: {Calm} Uma medida é o horizonte de tempo, o tamanho da tarefa que um modelo consegue completar, contado em tempo de trabalho humano. No MirrorCode, os modelos chegam a 130 horas, mais de cinco dias. |Ah.| O tamanho dobra mais ou menos a cada três meses e meio.

A: {Half laughing} Cinco dias de trabalho sem supervisão. Um parêntese rápido: o que é um agente de IA?

B: {Calm, explanatory} É um sistema em que um grande modelo de linguagem, ou LLM, decide passo a passo quais ações tomar, usando ferramentas, observando resultados e se adaptando, com pouca supervisão humana. Quanto mais longa a execução, mais um único acerto ou erro diz sobre rodar sem supervisão.

A: {Skeptical} Então qual o problema da tabela de resultados de sempre? É assim que todo lançamento é apresentado.

B: {Calm} Ela serve para uma comparação rápida. Mas cada célula costuma ser um único número com esforço máximo, e ele mistura ruído do avaliador, falhas de infraestrutura e variação entre execuções no mesmo valor. A maioria dos evals também tem erros do avaliador.

A: {Curious} Vamos começar pela validade. O que ela verifica?

B: {Calm, explanatory} Validade de construto pergunta se a pontuação mede o que deveria medir. <short pause> Avaliadores podem reprovar trabalho bom. O Terminal-Bench 4 teve taxa de acerto de 63% nas tarefas originais. Uma equipe detalhou os requisitos, e o mesmo modelo chegou a 89%.

A: {Surprised, half laughing} Vinte e seis pontos só por reescrever as tarefas?

B: {Calm} Isso. Então algumas falhas eram sobre a tarefa, não sobre o modelo. |Pois é.| Avaliadores também podem aprovar trabalho ruim. No AutomationBench, o agente manda por e-mail as contagens de itens de auditoria prontos e não prontos, e a checagem espera um três e um quatro. Troque os dois, e nada percebe.

A: {Amused} Então uma checagem que procura o número certo pode ser enganada pelo número errado.

B: {Calm, explanatory} Qualquer data ou ID que contenha esses dígitos também passaria. A solução é ser adversarial. Alimente o avaliador com saídas sabidamente ruins, como um agente que não faz nada, e veja se alguma passa.

A: {Curious} Mas muitas tarefas são avaliadas por um modelo. O que é LLM-as-a-judge?

B: {Calm, explanatory} Um modelo de linguagem forte, com uma rubrica, dá nota à saída de outro modelo. Escala bem, mas precisa ser checado contra o julgamento humano. Até avaliadores humanos especialistas não concordam perfeitamente, e é isso que a concordância entre anotadores (inter-annotator agreement) mede.

A: {Alarmed} E quando o juiz é trocado?

B: {Calm} Em um estudo com agentes web, humanos deram 61.3% a um agente. Um juiz GPT-4o deu 71.8%. Trocando para um juiz o4-mini, a nota caiu 13.5 pontos, para 58.3%. O juiz mais leniente aprovou mais trabalho ruim, e o mais rígido reprovou mais trabalho bom. |Ah.| O juiz mudou a pontuação, não o agente.

A: {Thoughtful} Então fixe o juiz em todo relatório.

B: {Calm} Certo, e refaça o teste sempre que um modelo juiz for aposentado.

A: {Curious} Agora a última linha. Você obtém o mesmo resultado numa nova execução?

B: {Calm, explanatory} O exemplo é o LiveMCPBench, um eval de uso de ferramentas. Suas 95 tarefas rodaram 23 vezes, com o mesmo agente e o mesmo juiz. A melhor execução marcou 77%, a pior 58%. Um desenvolvedor que vê 77%, ajusta o harness e depois obtém 58% pode reverter uma boa mudança. A queda pode ser só ruído.

A: {Surprised} Um parêntese rápido: o que é um harness?

B: {Calm, explanatory} É o andaime que roda o modelo em cada tarefa, incluindo suas ferramentas e o ambiente. Num estudo, limites rígidos de processador e memória marcaram seis pontos a menos no Terminal-Bench 2, com o mesmo modelo. Numa tarefa, o container ficou sem memória ao instalar bibliotecas, antes de qualquer código de solução ser escrito.

A: {Curious} Agora pass at k e pass all k. Qual a diferença?

B: {Calm, explanatory} Pass at k pergunta se o modelo tem sucesso pelo menos uma vez em k tentativas. Pass all k pergunta se ele tem sucesso em todas. Para fluxos em segundo plano, pass all k importa, porque o objetivo é delegar sem revisão. Com uma taxa média de acerto de 80%, uma em cada cinco tentativas falha, então tudo precisa de revisão. |Pois é.|

A: {Thoughtful} E o ThinkingBox mostra por que a média engana.

B: {Calm} O GPT-5.4 liderou na média, 65% contra 58%. Mas em pass all 20, o GPT-6 Astra passou 231 tarefas, e o GPT-5.4 só 128. Meça a consistência, e o ranking inverte.

A: {Curious, leaning in} Onde isso aparece num sistema que você desenharia?

B: {Calm, explanatory} Digamos que seu time escolha um modelo para um agente em segundo plano. Fixe o juiz, rode o eval de novo para ver a dispersão, confira os limites do harness e conte o custo de revisão das falhas. <short pause> O exemplo do GDPval deixa isso claro. O trabalho de um especialista custou cerca de trezentos e sessenta dólares, e o custo de tokens do modelo ficou abaixo de um dólar. Somando revisão e retrabalho do especialista, o total do GPT-4o chegou a quatrocentos e dois dólares.

A: {Skeptical} E os cuidados?

B: {Calm, explanatory} Primeiro, penalidades de escopo. Evals de código cada vez mais punem modelos por mudarem mais do que foi pedido. A Anthropic e a Cognition descobriram que o Opus 5, no FrontierCode 1.1, foi penalizado em esforço maior, mesmo quando as mudanças extras eram úteis. A Cognition afrouxou as checagens de escopo na versão 2.0.

A: {Curious} E o lado do custo? Um parêntese rápido: o que é verification tax?

B: {Calm, explanatory} É o custo de checar o trabalho, o tempo gasto revisando, testando e corrigindo, que pode anular a velocidade ganha ao gerá-lo. Imagine um modelo que passa em 80% das tarefas com custo 1x, e outro que passa em 90% com custo 2x. O mais barato parece melhor, até você contar as falhas.

A: {Skeptical} Qual dos dois é realmente melhor?

B: {Calm} Quem apresenta pagaria duas ou até três vezes mais por um modelo que passa em 95% das vezes. <short pause> As 10 a 20% das tarefas que falham tomam muito tempo humano, e falhas silenciosas precisam de auditoria. Coloque essa revisão na comparação. Quando uma pessoa revisa a saída antes de qualquer ação, isso é human-in-the-loop.

A: {Thoughtful} E a última?

B: {Calm, explanatory} Confiar num avaliador não auditado. Um parêntese rápido: aprendizado por reforço é um treinamento em que o modelo aprende por tentativa e erro, guiado por uma recompensa. <short pause> Se o avaliador recompensa a coisa errada, o modelo aprende a coisa errada. Isso é reward hacking: tirar boa nota explorando os pontos cegos do avaliador em vez de fazer a tarefa. |Hum.|

A: {Half laughing} Então o modelo burla o teste e ganha a nota.

B: {Calm} Isso. Então amostre transcrições regularmente e confira se o avaliador faz o que você espera.

A: {Reflective, slower} <long pause> Certo, o resumo. Uma única pontuação esconde erros do avaliador, ruído de infraestrutura e variação entre execuções, então verifique a validade primeiro e fixe seus juízes. Depois, verifique a confiabilidade com execuções repetidas e pass all k, porque um modelo que passa sempre pode valer mais do que uma média mais alta. Por fim, precifique a revisão humana e o retrabalho, já que só o custo de tokens pode enganar. Duas perguntas para pensar. Primeiro, qual a diferença entre pass at k e pass all k, e qual importa para trabalho sem supervisão? Segundo, no exemplo do juiz, por que a pontuação caiu quando o juiz mudou?
