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
A: Hoje o assunto é agentes de inteligência artificial, agentes de IA, e o que eles podem ver. O artigo se chama "Por que o modelo de permissões do seu agente de IA pode falhar, e como reconstruímos o nosso duas vezes", de Andrew Filev, no CIO.com.

B: E esse "duas vezes" é o que importa. O time do autor construiu três modelos de permissão pro próprio agente em menos de um ano; a maioria dos times só conhece um.

A: Por que um arquiteto deveria se importar com isso agora?

B: A Microsoft mostrou no Ignite como quer que as empresas gerenciem agentes: cada agente ganha uma identidade própria, alguns com contas de e-mail e de Teams. Isso é bem parecido com o segundo design do autor, aquele que o time deixou pra trás.

A: Um desvio rápido. O que conta como agente de IA aqui?

B: É um modelo de linguagem que decide, passo a passo, que ações tomar com ferramentas pra chegar num objetivo, e depois se ajusta conforme os resultados. Quando ele pode agir, o alcance dele passa a importar.

A: Então qual é a grande ideia?

B: Um agente que trabalha pra uma pessoa deve carregar o acesso dessa pessoa, e nada além disso. As regras que mantêm ele seguro ficam em código simples ao redor do modelo, não nas instruções dele. E jobs agendados, sem ninguém por trás, ganham uma identidade própria.

A: Ou seja: pega emprestado o acesso do usuário, aplica as regras em código e dá um crachá próprio pros jobs que rodam no relógio.

A: Vamos começar pelo design da Microsoft. O que é uma identidade de agente?

B: É uma conta que pertence ao próprio agente, separada de qualquer usuário humano, com permissões próprias. A tecnologia da informação, a TI, consegue gerenciar essa conta com as ferramentas que já usa pras pessoas.

A: Essas ferramentas são as de gestão de identidade e acesso?

B: Isso. Gestão de identidade e acesso, o IAM, cuida das identidades ao longo do ciclo de vida e controla o que cada uma pode acessar. Autenticação verifica quem você é; autorização decide o que você pode fazer. Essa história é sobre autorização.

A: E qual é o porém?

B: O alcance do agente vira um conjunto fixo de permissões que alguém precisa manter alinhado com o que ele deve saber e fazer.

A: Me conta a versão um.

B: Um agente por espaço, tipo um projeto, um canal ou uma sala. Ele vê tudo lá dentro e nada lá fora. As permissões seguem quem é membro da sala, o que o autor chama de fácil de entender.

A: E onde isso quebra?

B: Quando as pessoas fazem perguntas de verdade. Digamos que uma pergunta de produto precisa da decisão mais recente da engenharia; o agente não enxerga, porque o trabalho não fica numa sala só. Serve pra um problema pontual, mas fica devendo num trabalho aberto.

A: A versão dois é o agente que parece um funcionário?

B: É, agentes baseados em papéis, tipo um agente de gerente de produto com nome e os espaços que esse papel costuma usar. O autor chama isso de design "esqueuomórfico social".

A: Peraí, esqueuomórfico? Tipo aqueles ícones antigos de aplicativo?

B: Os primeiros ícones eram desenhados como caderno de couro e lixeira; na mesma lógica, isso aqui é software desenhado como um colega. Todo mundo sabe trabalhar com um colega, e a TI sabe gerenciar uma identidade.

A: Então o que dá errado?

B: A atualização. As pessoas vão pegando informação no caminho, tipo uma decisão que ouviram no almoço. O agente de papel só recebe o que alguém lembrou de passar pra ele, então um mês depois o autor não tinha como ter certeza de que não faltava uma peça crítica.

A: Tem também um exemplo de recursos humanos, um agente de RH.

B: Dá pra ele os dados privados dos funcionários, e o Joe pode descobrir o salário da Mary. Sem esses dados, ele não serve pra muita tarefa de RH. Aí você monta dois agentes de RH e precisa lembrar qual usar.

A: E isso se multiplica por todos os papéis.

B: Até ficar mais fácil resolver o problema sozinho do que descobrir qual agente tá com acesso completo. E nenhum catálogo resolve um agente de RH que me ajuda com a minha pergunta privada e você com a sua.

A: O autor diz que esses ainda não são os "funcionários de IA" que os fornecedores prometem. Por quê?

B: Ainda não dá pra confiar que eles compartilham os dados certos e seguram os errados. Até os melhores modelos são vulneráveis a prompt injection e às vezes erram no julgamento.

A: Define prompt injection.

B: Um texto que o modelo lê, tipo um documento ou uma mensagem, traz instruções que o modelo segue no lugar das dele. É um dos riscos de segurança de IA, que protege sistemas de IA contra ataques aos dados, aos modelos e ao comportamento deles.

A: Então onde ficam as proteções?

B: No harness. O harness do agente é tudo que não é o modelo: o código que monta o contexto, oferece as ferramentas, roda o loop, aplica as regras e guarda o estado. As proteções vão ali, como código determinístico.

A: Porque uma frase no prompt pode ser convencida a mudar de ideia.

B: Exato. Se quem decide é o modelo, uma injeção ou um erro de julgamento pode passar por cima da regra. É a diferença entre uma tranca na porta e uma plaquinha pedindo pras pessoas não entrarem.

A: Vamos pra versão três, o omniagente.

B: Um agente só pra empresa toda, que herda as permissões de quem tá usando. Quando o seu acesso muda, o do agente muda junto. O agente que você comanda não deve alcançar dados que você não alcança.

A: Então nada de um segundo conjunto de permissões, e nada de adivinhar qual agente usar.

B: Isso. O autor chama de "polimórfico". Tem também a "identidade dupla": as ações feitas a mando de um usuário ficam claramente marcadas, levando tanto a pessoa que pediu quanto o agente que executou.

A: Essa é a linha de chegada?

B: Ainda não. Permissão pra ler não é permissão pra compartilhar. Quem chefia o RH pergunta, num canal com quarenta gestores: "Qual foi o nosso aumento médio este ano?" O agente consegue abrir tudo que essa pessoa consegue abrir.

A: E um agente prestativo fala demais.

B: Ele dá o percentual e depois acrescenta os três maiores aumentos, com nomes. A primeira parte responde a pergunta; a segunda é o problema.

A: Como eles resolveram?

B: Com uma checagem de audiência. Antes de postar num espaço compartilhado, o harness compara as fontes que usou com as pessoas que vão ver a resposta. Se todo mundo podia ter aberto aquelas fontes, ele responde; se não, uma checagem de IA separada lê a resposta procurando a intenção e a sensibilidade, e pede aprovação do usuário quando precisa.

A: Isso é human-in-the-loop.

B: É, uma pessoa designada aprova uma saída antes de ela valer, e aqui só quando a checagem sinaliza uma resposta.

A: Onde cada versão se encaixa num sistema que eu desenharia?

B: O omniagente serve pro trabalho puxado por pessoas, que é a maior parte do que um agente geral faz o dia todo. O agente de espaço serve pra um problema pontual que vive num espaço só. E o segundo design o autor liga ao trabalho agendado, automatizado.

A: Me dá o caso agendado.

B: Pensa numa carga noturna no data warehouse, ou num relatório de segunda-feira. Isso roda em nome da empresa. Se roda como uma pessoa da equipe, quebra ou muda de escopo quando essa pessoa troca de função ou sai, e enxerga tudo que ela enxerga.

A: Então ganha uma identidade própria.

B: Com exatamente o acesso que o job precisa. Isso é privilégio mínimo: todo usuário, serviço e programa recebe só o acesso que a tarefa dele precisa.

A: Armadilhas rápidas. A primeira?

B: Dividir o catálogo por conjunto de permissões. Tem pergunta que cai entre os agentes, e alguém precisa manter os conjuntos em sincronia na mão.

A: A segunda?

B: Proteções só no prompt. Aplica elas no código do harness.

A: E responder com tudo que você consegue ler?

B: Compara as fontes com a audiência antes de postar. E nunca roda um job agendado na conta de alguém.

A: Recapitulando: o time de Filev saiu de agentes por sala, passou por agentes no estilo colega e chegou num omniagente que herda o acesso do usuário. As regras ficam em código determinístico no harness, e uma checagem de audiência controla o que é dito pra quem. Jobs sem uma pessoa por trás ganham identidade própria, com privilégio mínimo.

A: Duas perguntas pra pensar. Por que o contexto de um agente de papel fica desatualizado mesmo quando as permissões dele parecem certas? E por que acesso de leitura não basta pra decidir o que um omniagente pode postar num canal compartilhado?
