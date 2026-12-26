---
type: Narration
title: 'Dependência de fornecedor de IA: por que o modelo é a camada errada em que confiar'
description: 'Episódio de áudio (cerca de 7 minutos) sobre a nota "Dependência de fornecedor de IA: por que o modelo é a camada errada em que confiar".'
narrates: /notes/architecture/2026-12-26-ai-vendor-dependence-why-the-model-is-the-wrong-layer-to-rel.md
lang: pt-br
order: 1
est_minutes: 7
style: dialogue
notion_url: https://app.notion.com/p/442baf74172d813797abfb7494f222a6
translation_of: /audio/architecture/2026-12-26-ai-vendor-dependence-why-the-model-is-the-wrong-layer-to-rel.md
---
A: {Upbeat, curious, leaning in} O tema de hoje é um que muita equipe faz de trás pra frente. Eles passam semanas comparando modelos de IA, sistemas de inteligência artificial, né, e depois escolhem um vencedor. <short pause> A fonte é "AI vendor dependence: Why the model is the wrong layer to rely on", de Francis Brero, publicado no CIO.com.

B: {Calm, confident, with a hint of warning} Isso importa pro arquiteto porque muda o que você avalia. Vendor lock-in é o tempo, o custo e o retrabalho necessários pra sair de um fornecedor. Com IA, essa armadilha costuma estar no fluxo de trabalho construído em volta de um modelo, mais do que no próprio modelo.

A: {Surprised, half laughing} Então o que a gente ficaria preso não é o que a gente está comprando? <short pause> Que lugar esquisito pra colocar o risco.

B: {Calm, confident explanation with natural pauses} Mais ou menos isso. A grande ideia é que o modelo é a camada menos defensável pra apostar. Os modelos ficam parecidos e são trocados quase todo trimestre. |Pois é.| Então a avaliação de verdade é: quais fluxos de trabalho você constrói em volta do modelo, e se você escolheu essa dependência de propósito.

A: {Thoughtful, checking} Então, em uma frase: o modelo é fácil de trocar, e o trabalho em volta dele é difícil.

B: {Warm, quick} Isso. Escolhe a dependência com intenção, porque o modelo é a parte fácil.

A: {Upbeat, curious} Por onde o artigo começa? Parece que tem um teste.

B: {Calm, confident} Tem, o teste dos dezoito meses. Pergunte o que a sua empresa não vai conseguir tirar do lugar em dezoito meses. <short pause> Essa resposta mostra quanta dependência você está aceitando, e se você escolheu isso. Ela tira a conversa das funcionalidades do modelo e leva pro custo de saída. Um parêntese rápido: arquitetura como opções significa tratar um design como a compra do direito, e não da obrigação, de mudar depois, a um custo conhecido. Opções valem mais quando a incerteza é alta, que é exatamente quando os modelos mudam a cada trimestre.

A: {Curious, leaning in} Custo de saída quer dizer o preço de ir embora? Por que o fluxo de trabalho é o lock-in, e não o modelo?

B: {Calm, confident explanation with natural pauses} Trocar o modelo deixa o fluxo de trabalho intacto. Perder o fluxo de trabalho significa começar do zero. |Uhum.| Então o custo de troca mora na configuração em volta do modelo. Um parêntese rápido: um agente de IA é um sistema em que um modelo de linguagem decide, passo a passo, quais ações tomar com ferramentas, confere os resultados e se adapta. Guarda isso, porque os agentes internos de Francis aparecem mais pra frente.

A: {Curious, leaning in} Beleza, a primeira ideia principal. Painel mostra o custo, não a causa, né?

B: {Calm, confident explanation with natural pauses} Isso. Francis auditou os gastos com IA, esperando que as pessoas usassem modelos caros pra trabalho simples. Os painéis de uso pareciam confirmar isso. Mas os logs de conversa contaram outra história. A escolha do modelo explicava menos de um quarto do desperdício. Um fluxo de trabalho lia o mesmo arquivo seiscentas e dez vezes numa única execução.

A: {Surprised, half laughing} Seiscentas e dez vezes? Isso não é problema de modelo.

B: {Calm, confident} Exato. Contador de uso mede atividade. |É.| Só o trabalho em si mostra o que está acontecendo.

A: {Serious, leaning in} E é aí que entra a falha silenciosa?

B: {Calm, confident explanation with natural pauses} Um parêntese rápido: falha silenciosa significa que um sistema não produz erro nenhum, mas a saída parece normal e está errada, incompleta ou desatualizada. Monitoramento que observa erros e uptime deixa passar. Num caso, um fluxo de conteúdo fez mais de onze mil requisições web, e mais de onze mil eram idênticas. <short pause> Uma skill reutilizável ficou quebrada por semanas, porque nada sinaliza um post de blog que custa mil e quinhentas chamadas de ferramenta. A conta só cresce.

A: {Thoughtful} Então a próxima ideia é sobre leitores, e não sobre registros?

B: {Calm, confident} Isso. Seis pessoas construíram, de forma independente, triagem de e-mail e Slack, em três modelos diferentes, sem saber umas das outras. O artigo conclui que o custo de IA escala com o número de leitores, e não com o número de registros. Três pessoas lendo a mesma transcrição de chamada em sessões separadas pagam três vezes. Isso é problema de plataforma, não de política.

A: {Upbeat} Então a solução é processar uma vez só, numa plataforma compartilhada?

B: {Calm, confident} Isso. Próxima ideia: profundidade e custo de saída. Qualquer ferramenta que fica fundo num fluxo crítico para a receita é dependência real, e deveria ser uma escolha deliberada. Wrappers finos são funcionalidades que você substitui numa tarde.

A: {Curious, leaning in} E o fluxo de proposta é o exemplo de profundidade?

B: {Calm, confident explanation with natural pauses} Isso. Os representantes tinham dificuldade de transformar chamadas em propostas que refletissem o que os clientes disseram. A automação puxa cada chamada e thread de e-mail, aplica o framework interno e rascunha um diagnóstico. <short pause> O artigo relata que a taxa de vitória subiu uns trinta por cento, e sustenta a relação causal com dois sinais: os representantes produziram propostas com mais frequência, e a qualidade do diagnóstico melhorou primeiro. |Hum.| Agora o fluxo fica no meio de como a empresa vende.

A: {Skeptical, half smiling} Trinta por cento é uma afirmação e tanto.

B: {Calm, confident} É, por isso esses dois sinais importam. Agora, as três formas que o artigo propõe pra lidar com a dependência.

A: {Upbeat, curious} Então como é que você faz isso, na prática?

B: {Calm, confident explanation with natural pauses} Primeiro, mantenha a orquestração separada da escolha do modelo. Orquestração multiagente significa coordenar vários agentes de IA com papéis ou ferramentas diferentes, decidindo quem age quando e como passam o trabalho adiante. A empresa manda trabalho de busca pra um modelo pequeno, implementação pra um modelo intermediário e raciocínio pesado pro modelo de fronteira. <short pause> Como o roteamento fica na camada da própria empresa, |Isso.| trocar um modelo significa mudar um elo só.

A: {Curious} E a segunda forma?

B: {Calm, confident} Governança. A empresa escolheu ditado de voz no próprio dispositivo em vez de opções na nuvem, e Francis diz que preço e qualidade não foram o motivo. Um parêntese rápido: inferência local significa rodar um modelo em hardware que você controla, então os dados ficam nessa máquina. Voz capta coisas que as pessoas nunca escreveriam. Então a regra é: quando o dado é tão sensível, escolha a arquitetura antes que o custo decida.

A: {Thoughtful, leaning in} E a terceira?

B: {Calm, confident} Ser dono dos fluxos de trabalho que são sua propriedade intelectual. Se você terceiriza como opera, terceiriza sua vantagem. Francis cofundou a MadKudu, que codificou o processo de marketing em agentes. Cada correção era realimentada, então os agentes acumulavam julgamento. Quando a HG Insights comprou a MadKudu, esses agentes faziam parte do que o comprador queria. Templates genéricos não teriam deixado nada pra comprar.

A: {Serious, leaning in} Agora, do que a gente deve tomar cuidado?

B: {Calm, confident} Duas armadilhas são as mais importantes. Primeiro, confiar em contadores de uso pra achar a causa. Segundo, tratar dependência profunda como wrapper fino. A empresa descobre quanto depende de uma ferramenta só quando precisa sair dela.

A: {Wry, half laughing} Então uma ferramenta de receita é um wrapper fino até a hora em que a gente tenta sair.

B: {Calm, confident} Exato. Decida a dependência com intenção, e conheça o custo de saída de antemão. Opcionalidade também custa dinheiro e atenção, então nem tudo merece isso.

A: {Hushed, reflective} <long pause> Beleza, o fechamento. O modelo é a parte fácil de trocar, e o fluxo de trabalho em volta dele é onde mora o lock-in. Decida cada dependência com intenção, e conheça o custo de saída antes de precisar. Dependência não é o risco; dependência não examinada é.

A: {Curious, direct} Duas perguntas pra você, Kenji. <short pause> Qual das suas dependências atuais de IA você classificaria como profunda? E quanto custaria, de fato, sair de uma delas?
