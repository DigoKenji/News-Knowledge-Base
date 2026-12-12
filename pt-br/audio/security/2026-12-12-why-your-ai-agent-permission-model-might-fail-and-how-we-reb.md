---
type: Narration
title: Por que o modelo de permissões do seu agente de IA pode falhar, e como reconstruímos o nosso duas vezes
description: Episódio de áudio (cerca de 8 minutos) sobre a nota "Por que o modelo de permissões do seu agente de IA pode falhar, e como reconstruímos o nosso duas vezes".
narrates: /notes/security/2026-12-12-why-your-ai-agent-permission-model-might-fail-and-how-we-reb.md
lang: pt-br
order: 2
est_minutes: 8
style: dialogue
notion_url: https://app.notion.com/p/434baf74172d81c8b0bdeb8d42d5be0d
translation_of: /audio/security/2026-12-12-why-your-ai-agent-permission-model-might-fail-and-how-we-reb.md
---
A: {Upbeat, curious podcast opening with a bright smile} Hoje o assunto é agentes de inteligência artificial, agentes de IA, e o que eles podem ver. O artigo se chama "Por que o modelo de permissões do seu agente de IA pode falhar, e como reconstruímos o nosso duas vezes", de Andrew Filev, no CIO.com.

B: {Warm and knowing, leaning in to the hook} E esse "duas vezes" é o que importa, viu? O time por trás do artigo construiu três modelos de permissão pro próprio agente em menos de um ano. <short pause> A maioria dos times só conhece um.

A: {Playfully skeptical, pressing the point} Tá, mas por que um arquiteto deveria se importar com isso agora?

B: {Calm, confident explanation, like a friend who knows the subject} Porque a Microsoft mostrou no Ignite como quer que as empresas gerenciem agentes. Cada agente ganha uma identidade própria, alguns com contas de e-mail e de Teams. |Hum.| E isso é bem parecido com o segundo design do artigo. Aquele que o time deixou pra trás.

A: {Quick aside, conversational and light} Pera, um desvio rápido. O que conta como agente de IA aqui?

B: {Clear, patient definition with natural pauses} É um modelo de linguagem que decide, passo a passo, que ações tomar com ferramentas pra chegar num objetivo. E depois se ajusta conforme os resultados. <short pause> Quando ele pode agir, o alcance dele passa a importar.

A: {Eager, inviting the big reveal} Então qual é a grande ideia?

B: {Measured and emphatic, landing each point deliberately} Um agente que trabalha pra uma pessoa deve carregar o acesso dessa pessoa |Uhum.| e nada além disso. As regras que mantêm ele seguro ficam em código simples ao redor do modelo, não nas instruções dele. E jobs agendados, sem ninguém por trás, ganham uma identidade própria.

A: {Summarizing with satisfaction, a little playful} Ou seja: pega emprestado o acesso do usuário, aplica as regras em código e dá um crachá próprio pros jobs que rodam no relógio.

B: {Amused, quick agreement} Resumão perfeito.

A: {Shifting gears, curious and focused} Bora começar pelo design da Microsoft. O que é uma identidade de agente?

B: {Steady, explanatory tone} É uma conta que pertence ao próprio agente, separada de qualquer usuário humano, com permissões próprias. A tecnologia da informação, a TI, consegue gerenciar essa conta com as ferramentas que já usa pras pessoas.

A: {Checking understanding, thoughtful} Essas ferramentas são as de gestão de identidade e acesso?

B: {Confident and crisp, slightly teacherly} Isso. Gestão de identidade e acesso, o IAM, cuida das identidades ao longo do ciclo de vida e controla o que cada uma pode acessar. Autenticação verifica quem você é. Autorização decide o que você pode fazer. <short pause> E essa história é sobre autorização.

A: {Suspicious, sensing a catch} Hum. E qual é o porém?

B: {Matter-of-fact, slightly wry} O alcance do agente vira um conjunto fixo de permissões. E alguém precisa manter isso alinhado com o que ele deve saber e fazer.

A: {Relaxed storytelling invitation} Tá. Me conta a versão um.

B: {Simple, easygoing description} Um agente por espaço, tipo um projeto, um canal ou uma sala. Ele vê tudo lá dentro e nada lá fora. As permissões seguem quem é membro da sala, o que o artigo chama de fácil de entender.

A: {Anticipating the flaw, knowing tone} E onde isso quebra?

B: {Thoughtful, giving a concrete example} Quando as pessoas fazem perguntas de verdade. Digamos que uma pergunta de produto precisa da decisão mais recente da engenharia. O agente não enxerga, porque o trabalho não fica numa sala só. Serve pra um problema pontual, mas fica devendo num trabalho aberto.

A: {Curious, guessing ahead} E a versão dois é o agente que parece um funcionário?

B: {Nodding along, a bit amused by the term} É. Agentes baseados em papéis, tipo um agente de gerente de produto, com nome e os espaços que esse papel costuma usar. O artigo chama isso de design "esqueuomórfico social".

A: {Genuinely surprised, half laughing} Pera, esqueuomórfico? <chuckles> Tipo aqueles ícones antigos de aplicativo?

B: {Enjoying the analogy, warm and vivid} Exatamente. Os primeiros ícones eram desenhados como caderno de couro e lixeira. Na mesma lógica, isso aqui é software desenhado como um colega. Todo mundo sabe trabalhar com um colega, e a TI sabe gerenciar uma identidade.

A: {Leaning in, waiting for the twist} Então o que dá errado?

B: {Slower and reflective, explaining a subtle problem} A atualização. As pessoas vão pegando informação no caminho, tipo uma decisão que ouviram no almoço. |Ah.| O agente de papel só recebe o que alguém lembrou de passar pra ele. <short pause> Então, um mês depois, o time não tinha como ter certeza de que não faltava uma peça crítica.

A: {Bringing up an example, conversational} E tem também um exemplo de recursos humanos, um agente de RH.

B: {Wry, slightly dramatic setup} Esse é bom. Dá pra ele os dados privados dos funcionários, e o Joe pode descobrir o salário da Mary. Sem esses dados, ele não serve pra muita tarefa de RH. Aí você monta dois agentes de RH e precisa lembrar qual usar.

A: {Realizing the scale, a little exasperated} Nossa. E isso se multiplica por todos os papéis.

B: {Knowing, with slightly tired humor} Até ficar mais fácil resolver o problema sozinho do que descobrir qual agente tá com acesso completo. <sigh> E nenhum catálogo resolve um agente de RH que me ajuda com a minha pergunta privada e você com a sua.

A: {Skeptical, probing the vendor promise} O artigo diz que esses ainda não são os "funcionários de IA" que os fornecedores prometem. Por quê?

B: {Serious and candid, lowering the energy slightly} Porque ainda não dá pra confiar que eles compartilham os dados certos e seguram os errados. Até os melhores modelos são vulneráveis a prompt injection e às vezes erram no julgamento.

A: {Quick, direct request} Define prompt injection.

B: {Clear, precise definition, unhurried} É quando um texto que o modelo lê, tipo um documento ou uma mensagem, traz instruções que o modelo segue no lugar das dele. É um dos riscos de segurança de IA, que protege sistemas de IA contra ataques aos dados, aos modelos e ao comportamento deles.

A: {Curious, moving toward the solution} Então onde ficam as proteções?

B: {Confident, emphasizing a key term} No harness. O harness do agente é tudo que não é o modelo. O código que monta o contexto, oferece as ferramentas, roda o loop, aplica as regras e guarda o estado. <short pause> As proteções vão ali, como código determinístico.

A: {Connecting the dots, lightly amused} Porque uma frase no prompt pode ser convencida a mudar de ideia.

B: {Emphatic agreement, with a vivid image} Exato. Se quem decide é o modelo, uma injeção ou um erro de julgamento pode passar por cima da regra. É a diferença entre uma tranca na porta |Pois é.| e uma plaquinha pedindo pras pessoas não entrarem.

A: {Energized, introducing the next chapter} Bora pra versão três, o omniagente.

B: {Enthusiastic but grounded} Um agente só pra empresa toda, que herda as permissões de quem tá usando. Quando o seu acesso muda, o do agente muda junto. O agente que você comanda não deve alcançar dados que você não alcança.

A: {Relieved, piecing it together} Ah, entendi. Então nada de um segundo conjunto de permissões, e nada de adivinhar qual agente usar.

B: {Affirming, adding detail smoothly} Isso. O artigo chama de "polimórfico". Tem também a "identidade dupla": as ações feitas a mando de um usuário ficam claramente marcadas, levando tanto a pessoa que pediu quanto o agente que executou.

A: {Hopeful, half expecting a no} Essa é a linha de chegada?

B: {Gently correcting, then setting up a scenario} Ainda não. Permissão pra ler não é permissão pra compartilhar. <short pause> Quem chefia o RH pergunta, num canal com quarenta gestores: "Qual foi o nosso aumento médio este ano?" E o agente consegue abrir tudo que essa pessoa consegue abrir.

A: {Wincing, seeing the problem coming} Ih. E um agente prestativo fala demais.

B: {Half laughing, describing the overshare} <laugh> Total. Ele dá o percentual e depois acrescenta os três maiores aumentos, com nomes. A primeira parte responde a pergunta. A segunda é o problema.

A: {Curious, problem-solving tone} E como eles resolveram?

B: {Methodical, walking through the steps with natural pauses} Com uma checagem de audiência. Antes de postar num espaço compartilhado, o harness compara as fontes que usou com as pessoas que vão ver a resposta. Se todo mundo podia ter aberto aquelas fontes, ele responde. Se não, uma checagem de IA separada lê a resposta procurando a intenção e a sensibilidade |Uhum.| e pede aprovação do usuário quando precisa.

A: {Recognizing the pattern, pleased} Isso é human-in-the-loop.

B: {Brief, confirming, precise} É. Uma pessoa designada aprova uma saída antes de ela valer. E aqui só quando a checagem sinaliza uma resposta.

A: {Practical, from an architect's perspective} Faz sentido. E onde cada versão se encaixa num sistema que eu desenharia?

B: {Structured and confident, sorting things out} O omniagente serve pro trabalho puxado por pessoas, que é a maior parte do que um agente geral faz o dia todo. O agente de espaço serve pra um problema pontual que vive num espaço só. E o segundo design o artigo liga ao trabalho agendado, automatizado.

A: {Inviting a concrete example} Me dá o caso agendado.

B: {Grounded, vivid, cautionary} Pensa numa carga noturna no data warehouse, ou num relatório de segunda-feira. Isso roda em nome da empresa. Se roda como uma pessoa da equipe, quebra ou muda de escopo quando essa pessoa troca de função ou sai. <short pause> E enxerga tudo que ela enxerga.

A: {Concluding, quick and sure} Então ganha uma identidade própria.

B: {Firm and precise, defining a principle} Com exatamente o acesso que o job precisa. Isso é privilégio mínimo: todo usuário, serviço e programa recebe só o acesso que a tarefa dele precisa.

A: {Brisk, rapid-fire segment energy} Armadilhas rápidas. A primeira?

B: {Quick, direct warning} Dividir o catálogo por conjunto de permissões. Tem pergunta que cai entre os agentes, e alguém precisa manter os conjuntos em sincronia na mão.

A: {Keeping the pace up} A segunda?

B: {Short, punchy advice} Proteções só no prompt. Aplica elas no código do harness.

A: {Teasing, quick follow-up} E responder com tudo que você consegue ler?

B: {Firm, wrapping up the tips} Compara as fontes com a audiência antes de postar. |Isso.| E nunca roda um job agendado na conta de alguém.

A: {Reflective, slowing down for the recap} <long pause> Recapitulando: o time de Filev saiu de agentes por sala, passou por agentes no estilo colega e chegou num omniagente que herda o acesso do usuário.

B: {Calm, summarizing confidently} As regras ficam em código determinístico no harness, e uma checagem de audiência controla o que é dito pra quem. E jobs sem uma pessoa por trás ganham identidade própria, com privilégio mínimo.

A: {Thoughtful, inviting the listener to reflect} Duas perguntas pra pensar. Por que o contexto de um agente de papel fica desatualizado mesmo quando as permissões dele parecem certas? <short pause> E por que acesso de leitura não basta pra decidir o que um omniagente pode postar num canal compartilhado?
