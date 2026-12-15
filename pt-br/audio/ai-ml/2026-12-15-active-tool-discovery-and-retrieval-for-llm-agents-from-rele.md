---
type: Narration
title: 'Descoberta e Recuperação Ativa de Ferramentas para Agentes de LLM: da Relevância à Execução'
description: 'Episódio de áudio (cerca de 7 minutos) sobre a nota "Descoberta e Recuperação Ativa de Ferramentas para Agentes de LLM: da Relevância à Execução".'
narrates: /notes/ai-ml/2026-12-15-active-tool-discovery-and-retrieval-for-llm-agents-from-rele.md
notion_url: https://app.notion.com/p/437baf74172d813380cfd9b57ed5470e
lang: pt-br
order: 3
est_minutes: 7
style: dialogue
translation_of: /audio/ai-ml/2026-12-15-active-tool-discovery-and-retrieval-for-llm-agents-from-rele.md
---
A: {Upbeat, curious, leaning in} A nota de hoje é sobre um artigo chamado Active Tool Discovery and Retrieval for LLM agents, ou seja, agentes de modelos de linguagem grandes, de Mohammad Asadolahi e mais quatro coautores, publicado em meados de dezembro. <short pause> Por que um arquiteto deveria se importar? Porque trata de como um agente encontra as ferramentas de que precisa, e o método usual tem um ponto cego.

B: {Calm, confident explanation with natural pauses} Aqui vai o cenário. Um agente que trabalha sobre um catálogo enorme de ferramentas, como servidores do Model Context Protocol, o MCP, para abreviar, só consegue usar as ferramentas que a recuperação trouxe até agora. |Uhum.| O método usual ranqueia as ferramentas pela semelhança entre as descrições e o texto da tarefa.

A: {Curious} E isso quebra como?

B: {Calm, confident explanation with natural pauses} Funciona quando a tarefa nomeia a capacidade. Falha quando o passo que termina a tarefa precisa de uma entrada de uma ferramenta que a tarefa nunca menciona. Uma ferramenta de status de reembolso pode precisar de um identificador de solicitação de devolução que só outra ferramenta consegue produzir. Nada no texto da tarefa aponta para essa outra ferramenta.

A: {Thoughtful} Então o agente está faltando um passo que nem consegue nomear. <short pause> Esse é um modo de falha complicado.

B: {Calm} Isso. A ideia do artigo é que a próxima ferramenta a buscar deve decorrer do que falta na execução, não de como o texto da tarefa soa.

A: {Engaged, checking} Então a tese é que a lacuna deve guiar a busca, não apenas ser exibida.

B: {Confident} Exato. Mostrar ao agente seus pré-requisitos não resolvidos não é o mesmo que deixar esses pré-requisitos decidirem o que ele recupera.

A: {Clear, summarising} Então ver a lacuna não basta. <short pause> A lacuna precisa dirigir a busca.

B: {Calm} Sim. Vamos ver como.

A: {Curious, leaning in} Como uma consulta de recuperação é montada?

B: {Calm, confident explanation with natural pauses} Ela é dividida em duas decisões. Uma parte, o seletor, escolhe o tipo de valor de que o agente precisa a seguir. Depois, um renderizador transforma esse tipo em texto de consulta. Como são separados, a equipe por trás do estudo pôde trocar só o seletor e manter fixo o motor de busca.

A: {Puzzled, half smiling} Espera, a busca roda sobre embeddings, né? <short pause> Só um lembrete, o que é um embedding?

B: {Friendly, patient} Um parêntese rápido: um embedding é uma lista de números que representa um item, de modo que significados parecidos ficam próximos. Isso permite comparar significado com uma simples distância. A busca semântica usa isso, casando o que a consulta significa e não suas palavras exatas. Aqui o recuperador traz os cinquenta resultados mais próximos por similaridade de cosseno, uma forma padrão de medir essa proximidade.

A: {Relieved} Entendi. Voltando ao mecanismo. O que acontece quando um passo trava?

B: {Calm, confident explanation with natural pauses} O controlador trabalha de trás para frente a partir do objetivo, pelas ferramentas que já conhece. Ele reúne os tipos de entrada que ainda faltam, o que o artigo chama de fronteira elegível. Depois busca um produtor do primeiro deles, sem saber ainda qual ferramenta será.

A: {Intrigued} Me dá o exemplo do reembolso.

B: {Calm} O agente tem um ID de pedido, um identificador de pedido, mas precisa de um ID de solicitação de devolução. Então a consulta vira: uma ferramenta que recebe o ID do pedido e devolve o ID da solicitação de devolução. A busca é pelo que a ferramenta produz, não por um nome.

A: {Amused} Ah, que legal. <short pause> Então a saída dirige a busca.

B: {Calm} |Pois é.| E o modelo de linguagem só lê e interpreta as interfaces recuperadas. A escolha do alvo e a consulta são montadas em código. Cada tipo faltante recebe no máximo duas consultas de produtor.

A: {Surprised} Só duas? Isso é apertado. Como eles medem se funcionou?

B: {Calm} Dois números. A lacuna conta com que frequência o alvo escolhido por um modelo cai fora da fronteira. O ganho de rota pergunta quanto uma recuperação reduz o número de ferramentas ainda faltando até a rota oficial mais próxima. As duas são médias dentro de cada tarefa primeiro, então cada tarefa conta igual.

A: {Upbeat} Me dá os resultados que importam.

B: {Calm} Comece com um redator que viu a fronteira, mas ficou livre para escolher. Ele escolheu um alvo fora da fronteira em 257 de 321 decisões, ou seja, 80.1%. <short pause> Quando foi instruído explicitamente a usar a fronteira, chegou a cerca de setenta e sete por cento dentro dela.

A: {Skeptical} Então uma instrução resolve boa parte. O problema está resolvido?

B: {Calm, confident explanation with natural pauses} Não bem. Na seleção sozinha, quase sim. Mas quando o controlador pega o alvo direto da fronteira, o ganho de rota dele foi 0.69, contra 0.28 do redator exposto à fronteira. Escolher bem e executar bem são coisas diferentes.

A: {Genuinely curious} Então qual é o teste mais forte?

B: {Calm} Uma intervenção pré-especificada de sessenta tarefas. O único elemento mudado foi quem escolheu o alvo. A conclusão foi de cinco em sessenta para trinta e quatro em sessenta, de cerca de 8% para cerca de 57%.

A: {Surprised, impressed} Com uma única mudança?

B: {Calm} Uma só. No conjunto completo do PlanBench-XL, um benchmark de varejo de horizonte longo com mais de mil e seiscentas ferramentas, o método resolveu cerca de 70% das 146 tarefas. A recuperação baseada no texto da tarefa não encontrou nenhuma rota completa em nenhuma delas.

A: {Practical, thinking aloud} Onde isso fica num sistema real?

B: {Calm} Na camada entre o loop do agente e o registro de ferramentas. Essa camada pertence ao harness do agente, o software em torno do modelo que roda o loop, expõe as ferramentas e mantém o estado entre os passos. Um controlador ali decidiria qual ferramenta buscar sempre que um passo travasse.

A: {Curious} E o MCP entra onde?

B: {Friendly, patient} Um parêntese rápido: o Model Context Protocol é um padrão aberto que permite que aplicações de IA se conectem a ferramentas e fontes de dados externas, de modo que qualquer cliente compatível possa usar qualquer servidor compatível. O controlador precisaria de um modelo de dependências, construído a partir dos tipos de entrada e saída de cada ferramenta.

A: {Serious, wary} O que deveria me preocupar?

B: {Calm} Primeiro, o custo. O método faz mais chamadas de modelo por tarefa tentada, cerca de trinta e oito contra cerca de vinte e cinco do baseline BRIA. Mas menos por tarefa bem-sucedida, cerca de cinquenta e quatro contra cerca de cento e quarenta e dois.

A: {Amused} Então sai mais caro quando tenta, e mais barato quando ganha. <chuckles>

B: {Calm} |Pois é.| Segundo, ele depende de tipos de saída declarados. Um catálogo MCP só com descrições em texto livre precisaria de uma etapa de rotulagem antes, e isso já é um custo.

A: {Thoughtful} E os testes rodaram num ambiente simulado, certo? <short pause> Sem autenticação real, limites de taxa ou quedas.

B: {Calm} Correto. Um parêntese rápido sobre avaliação: avaliação de modelo significa medir o desempenho de um modelo em dados que ele não viu. Os resultados do MCP-Atlas usam juízes baseados em modelo, e eles vêm da mesma família de modelos do agente. O segundo juiz só resolve isso em parte.

A: {Skeptical} Então trate os números como forte apoio, não como resultado geral.

B: {Calm} |É.| Uma família de benchmark, um backbone principal.

A: {Reflective, slowing down} <long pause> Recapitulando. Mostrar ao agente seus pré-requisitos faltantes não basta, porque a escolha livre caiu fora da fronteira na maior parte das vezes. Deixar um modelo de dependências escolher o próximo alvo de recuperação elevou muito a conclusão num benchmark simulado. O preço são mais chamadas de modelo por tentativa, e o método precisa de tipos declarados.

A: {Warm, inviting} Duas perguntas para pensar, Kenji. Primeiro, se o seu próprio catálogo de ferramentas usa descrições em texto livre, quanto custaria rotular os tipos de saída antes que um controlador como esse pudesse funcionar? <short pause> Segundo, como você registraria cada decisão de recuperação para que um alvo errado pudesse ser rastreado depois?
