---
type: Article Summary
title: Por que o seu modelo de permissões de agentes de IA pode falhar, e como reconstruímos o nosso duas vezes
description: Agentes que atuam em nome de uma pessoa devem herdar o acesso dessa pessoa, com as salvaguardas aplicadas em código de harness, enquanto
  tarefas agendadas precisam de identidades próprias.
resource: https://www.cio.com/article/4258618/why-your-ai-agent-permission-model-might-fail-and-how-we-rebuilt-ours-twice.html
tags:
- security
- iam
- ai-agent
- agent-harness
- identity-access-management
- authentication-authorization
- least-privilege
- human-in-the-loop
- ai-security
- agent-identity
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-12T06:47:00-03:00'
sources:
- resource: https://www.cio.com/article/4258618/why-your-ai-agent-permission-model-might-fail-and-how-we-rebuilt-ours-twice.html
  title: Why your AI agent permission model might fail, and how we rebuilt ours twice
  author: Andrew Filev
status: stable
source_url: https://www.cio.com/article/4258618/why-your-ai-agent-permission-model-might-fail-and-how-we-rebuilt-ours-twice.html
source: CIO.com
source_type: blog
published: '2026-12-10'
domain: security
subdomain: iam
concepts:
- ai-agent
- agent-harness
- identity-access-management
- authentication-authorization
- least-privilege
- human-in-the-loop
- ai-security
- agent-identity
selected_by: theme
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/434baf74172d81c8b0bdeb8d42d5be0d
lang: pt-br
translation_of: /notes/security/2026-12-12-why-your-ai-agent-permission-model-might-fail-and-how-we-reb.md
---

## 🎯 Tese central
Agentes que atuam em nome de uma pessoa devem herdar o acesso dessa pessoa e executar as suas salvaguardas em código determinístico do harness, enquanto as tarefas agendadas precisam de identidades próprias.

## 🧭 Por que o autor escreveu o artigo
A equipe do autor construiu três modelos de permissões para o próprio agente em menos de um ano, e a maioria das equipes conhece apenas um deles. O artigo parte da iniciativa da Microsoft de dar a cada agente a sua própria identidade, que se parece com o segundo desses modelos. Se a tese se sustentar, as empresas deveriam parar de gerenciar agentes como colegas com conjuntos de permissões separados e deixar que cada requisição carregue o acesso da pessoa que a faz.

## Enquanto a Microsoft defende que cada agente de IA tenha a sua própria identidade, eis o que aprendemos ao construir esse design, o anterior e o posterior.
A apresentação de abertura prepara a narrativa. A Microsoft mostrou na Ignite como quer que as empresas gerenciem agentes: cada agente tem uma identidade distinta, e alguns possuem contas de usuário com acesso a e-mail e Teams. O autor diz que conhece bem esse design porque a sua equipe o construiu, como o segundo de três modelos. Ele acrescenta que a maioria das equipes conhece apenas um dos três, por isso o artigo compara onde cada um funciona e onde fica aquém.

### Identidade de agente
Uma identidade de agente é uma conta que pertence ao próprio agente, separada de qualquer usuário humano, com as suas próprias concessões. Nesse modelo, um agente pode ter uma conta de usuário com acesso a e-mail e Teams, para que a TI o gerencie com as mesmas ferramentas usadas para pessoas. O atrativo é que a infraestrutura operacional já existe. O custo é que o alcance do agente se torna um conjunto fixo de concessões que alguém precisa manter alinhado com o que o agente deve saber e fazer. O restante do artigo testa esse custo.

> 🔎 Contexto adicional: Gestão de identidade e acesso (IAM) abrange a criação, a concessão e a revogação de identidades e de suas permissões. Privilégio mínimo significa que cada identidade recebe apenas o acesso que a sua tarefa exige.

## Versão 1: um agente por espaço
### Agente com escopo de espaço
O primeiro design vincula um agente a um espaço, como um projeto, canal ou sala, de modo que ele enxerga tudo dentro desse espaço e nada fora dele. As permissões seguem a participação na sala, o que o autor considera fácil de entender, e isso importa porque regras simples são mais fáceis de confiar quando as permissões são revisadas. Você conversa com o agente na sala, e ele responde com o material da sala. O modelo se rompe quando as pessoas fazem perguntas reais, porque o trabalho não fica restrito a um espaço. Uma pergunta de gestão de produto pode precisar da decisão mais recente de engenharia, e o agente não consegue vê-la. O veredito do autor é que esses agentes resolvem um problema pontual, mas ficam aquém em trabalhos complexos e de mundo aberto.

## Versão 2: um agente que se parece com um funcionário
### Agente baseado em papéis
O segundo design constrói agentes em torno de papéis, como um agente de gestão de produto com um nome, um papel e acesso aos espaços que esse papel normalmente usa. As permissões são atribuídas para corresponder a uma função, e não a uma sala. O autor afirma que isso se encaixa na forma como as organizações já pensam sobre as pessoas, e por isso o design tem um apelo real. A fraqueza que o artigo identifica é a atualidade: o agente sabe apenas o que alguém se lembrou de conceder ou repassar.

### Design skeuomórfico social
Este é o rótulo do autor para software feito para parecer um colega, por analogia aos primeiros ícones de aplicativos desenhados como cadernos de couro e lixeiras. As novas contas de usuário de agentes da Microsoft seguem amplamente esse modelo. Seu apelo é que todos já sabem trabalhar com um colega, e a TI já sabe gerenciar uma identidade. O artigo credita ao modelo esse apelo e depois testa as suas fraquezas nas seções seguintes.

### Contexto mantido manualmente
Funcionários absorvem informações ao longo do caminho: pedem acesso, são incluídos em uma conversa ou ouvem sobre uma decisão no almoço. Um agente de papel recebe apenas o que alguém se lembrou de lhe dar. O autor, portanto, nunca poderia ter certeza, ao fazer uma pergunta complexa e consequente um mês depois, de que o agente tinha todo o contexto ou de que não lhe faltava uma peça crítica nova. Neste design, o conhecimento depende da memória de uma pessoa sobre o que repassar.

### Compensações de permissão em um agente de RH
O exemplo do artigo é um agente de RH. Com acesso aos dados privados dos funcionários, o Joe poderia acidentalmente descobrir o salário da Mary. Sem esse acesso, o agente é inútil para muitas tarefas de RH, então é preciso projetar dois agentes de RH e lembrar qual usar. Repita isso em todos os papéis e o catálogo cresce até que um funcionário ache mais fácil resolver o problema sozinho do que descobrir qual agente está totalmente habilitado. O autor acrescenta um dilema que nenhum catálogo resolve: um agente de RH que me ajuda com a minha pergunta privada e a você com a sua.

> ❌ **Anti-padrão — catálogo de agentes dividido por conjunto de permissões:** um agente com escopo muito restrito para cada nível de permissão, como um agente de RH com dados dos funcionários e outro de RH sem eles. **Por que as pessoas fazem isso:** o artigo não diz, mas cada divisão responde sozinha a uma pergunta de acesso. **Consequência:** os funcionários precisam escolher o agente certo, algumas perguntas ficam entre agentes e os conjuntos de permissões precisam ser mantidos em sincronia manualmente. **Correção:** um agente que herda o acesso do usuário solicitante, como na versão 3.

### Harness do agente
O autor diz que os agentes da versão 2 ainda não são os "funcionários de IA" que os fornecedores prometem, porque ainda não se pode confiar neles para compartilhar os dados certos e reter os dados errados. Mesmo os modelos mais avançados são vulneráveis a prompt injection e às vezes julgam mal, por isso as salvaguardas devem ficar no harness, que é o software ao redor do modelo. A formulação do artigo é que elas devem ser código determinístico, e não parte das instruções do próprio agente.

> 🔎 Contexto adicional: Prompt injection é um ataque em que um texto que o modelo lê, como um documento ou uma mensagem, contém instruções que o modelo segue no lugar das suas próprias.

> ❌ **Anti-padrão — salvaguardas nas instruções do agente:** uma regra como "nunca compartilhe dados privados" escrita apenas no prompt do agente. **Por que as pessoas fazem isso:** o artigo não diz, mas um prompt é o lugar mais direto para enunciar uma regra. **Consequência:** uma prompt injection ou um julgamento errado ocasional podem anular a regra, porque o modelo é o componente que decide. **Correção:** impor a regra em código determinístico do harness, que a saída do modelo não consegue contornar com argumentos.

## Versão 3: o omni-agente
### Permissões herdadas
O terceiro design usa um único agente para toda a empresa que herda as permissões de quem o está usando. A requisição de um funcionário roda com o acesso desse funcionário, e quando o acesso dele muda, o do agente muda junto. A premissa que orienta o design é que o agente que você dirige não deve alcançar dados que você mesmo não alcança. Isso elimina o segundo conjunto de permissões a manter e o enigma de qual agente usar. O autor chama isso de design "polimórfico", ou de omni-agente quando ele está disponível em todos os espaços.

### Identidade dupla
Como o agente age em nome do usuário, o artigo introduz a "identidade dupla": ações executadas sob comando de um usuário são claramente marcadas como tal. Cada ação, portanto, carrega tanto a pessoa que pediu quanto o agente que a executou. O artigo apresenta essa marcação como parte do design, e não como um adendo.

### Acesso de leitura não é acesso de compartilhamento
Permissão para ler um documento não significa permissão para compartilhar o seu conteúdo. O exemplo é o chefe de RH perguntando, em um canal com quarenta gerentes: "Qual foi nosso aumento médio este ano?" O agente pode abrir tudo o que o chefe de RH pode abrir. Uma resposta útil daria o percentual e acrescentaria os três maiores aumentos, com nomes. A primeira parte atende à pergunta, enquanto a segunda cria o problema, e o autor afirma que isso exigiu um novo conjunto de salvaguardas.

> ❌ **Anti-padrão — responder com tudo o que você consegue ler:** devolver a resposta completa mais útil a partir de todas as fontes que o usuário pode abrir, independentemente de quem está na sala. **Por que as pessoas fazem isso:** o artigo não diz, mas uma resposta completa é o que o usuário pede. **Consequência:** detalhes sensíveis chegam a um público que não poderia abrir as fontes. **Correção:** comparar as fontes usadas com o público antes de publicar, e revisar a resposta quando eles forem diferentes.

### Verificação de audiência
Antes de o omni-agente publicar em um espaço compartilhado, o harness compara as fontes que usou com as pessoas que verão a resposta. Se todas elas poderiam ter aberto essas fontes, o agente responde. Se algumas não poderiam, uma verificação de IA separada lê a resposta quanto à intenção e à sensibilidade do que ela revela, e pede aprovação do usuário quando necessário.

> 🔎 Contexto adicional: Human-in-the-loop significa que uma pessoa designada aprova um resultado antes que ele produza efeito. Aqui, a aprovação só é solicitada quando a verificação de audiência sinaliza uma resposta.

## Onde cada versão se encaixa
### A identidade acompanha o trabalho
O terceiro design se encaixa em trabalho conduzido por pessoas, em que a pessoa pergunta e o agente age em nome dela, o que o artigo diz ser a maior parte do que um agente geral faz o dia inteiro. O primeiro design ainda se encaixa em um problema pontual em que tudo o que o agente precisa está em um único espaço. O segundo design é o que o artigo associa a trabalho agendado e automatizado.

### Tarefas agendadas precisam de identidade própria
Um job que carrega dados no data warehouse toda noite, ou um relatório enviado toda segunda-feira, roda em nome da empresa. Ele não deve rodar sob a identidade de um funcionário, porque esse funcionário pode mudar de função ou sair, e o job não tem motivo para herdar tudo o que essa pessoa consegue ver. Esse trabalho deve ter uma identidade própria com [exatamente o acesso que o job precisa](https://csrc.nist.gov/glossary/term/least_privilege).

> ❌ **Anti-padrão — executar jobs como se fossem uma pessoa:** tarefas agendadas que rodam sob a conta de um funcionário. **Por que as pessoas fazem isso:** o artigo não diz, mas a conta da pessoa já está disponível para uso. **Consequência:** o job quebra ou muda de escopo quando essa pessoa muda de função ou sai, e pode ver tudo o que ela consegue ver. **Correção:** dar ao job uma identidade própria com apenas o acesso de que ele precisa.

### Privilégio mínimo
Privilégio mínimo significa conceder a cada usuário, serviço e programa apenas o acesso necessário para a sua tarefa. O artigo aplica isso a tarefas agendadas e, por extensão, a qualquer identidade de agente. Para um agente, ele pede a concessão menor que ainda permita ao agente fazer o seu trabalho.

## 🧠 Modelos mentais
### Herde, não duplique
**O modelo:** um agente que atua em nome de uma pessoa deve carregar exatamente o acesso dessa pessoa, para que não haja um segundo conjunto de permissões a manter em sincronia. Quando o acesso da pessoa muda, o do agente muda junto.
**Como aplicar:** antes de criar um novo agente, pergunte se ele poderia rodar sob o acesso do usuário solicitante, e crie uma identidade separada apenas para trabalho que roda sem uma pessoa.

### Harness acima de instruções
**O modelo:** regras que importam devem viver em código determinístico ao redor do modelo, porque o modelo pode sofrer injeção ou julgar mal.
**Como aplicar:** liste cada regra que o agente nunca pode violar e implemente cada uma como uma verificação que o harness executa, em vez de uma frase no prompt.

### Acesso de leitura não é acesso de compartilhamento
**O modelo:** poder ver uma fonte não torna o seu conteúdo compartilhável com todos que podem ver a resposta.
**Como aplicar:** compare a audiência de cada resposta com a audiência de suas fontes antes de publicar, e encaminhe para aprovação quando forem diferentes.

### A identidade acompanha o trabalho
**O modelo:** quem pede e quem age decide qual identidade deve executar uma tarefa. A requisição de uma pessoa usa o acesso da pessoa, e um job agendado usa uma identidade própria.
**Como aplicar:** classifique cada tarefa do agente como conduzida por pessoa ou automatizada, e então atribua a ela uma identidade e um conjunto de concessões que correspondam.

## 🔑 Principais conclusões
- Nenhum design de permissões único serve a todo tipo de trabalho: o autor associa agentes com escopo de espaço a problemas pontuais, agentes de papel ao uso no estilo colega, e o omni-agente a requisições conduzidas por pessoas.
- Agentes com escopo de espaço são simples de raciocinar, mas se rompem quando uma pergunta exige conhecimento de outro espaço.
- Agentes baseados em papéis dependem de pessoas lembrarem o que conceder e repassar, então o contexto deles pode estar incompleto.
- Salvaguardas devem ficar em código determinístico do harness, porque até os modelos mais avançados são vulneráveis a prompt injection e às vezes julgam mal.
- Herdar o acesso do usuário solicitante elimina um segundo conjunto de permissões, mas a resposta ainda precisa ser verificada contra a audiência que alcança.
- Tarefas agendadas devem rodar sob identidade própria, com apenas o acesso de que precisam, e não sob a conta de um funcionário.

## 🏛️ Para o Kenji
Esta é a minha interpretação, não a do autor. No trabalho de governança de IA, a questão é menos se um agente pode ver os dados e mais o que ele pode dizer, e para quem, em cada contexto compartilhado. A verificação de audiência é um padrão concreto que você poderia propor em uma revisão de governança, e é o tipo de controle que um programa de governança no estilo watsonx precisaria comprovar. Uma pergunta que ela levanta: quando um omni-agente está corretamente escopado a um usuário, mas a audiência da conversa muda no meio do caminho, qual identidade e qual aprovação devem reger a próxima resposta?

## 📚 Plano de leitura
### Do artigo
- [mostrou no mês passado na Ignite](https://devblogs.microsoft.com/foundry/whats-new-in-microsoft-foundry-ignite-2026/) — o design do fornecedor que o autor descreve como próximo do seu segundo modelo, que é o contexto de todo o texto.
- [vulnerável a prompt injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) — a entrada da OWASP sobre prompt injection, o risco por trás do argumento a favor de salvaguardas no nível do harness.
- [exatamente o acesso que o job precisa](https://csrc.nist.gov/glossary/term/least_privilege) — a definição do glossário do NIST para privilégio mínimo, o princípio por trás do argumento sobre identidade de jobs agendados.
### Para aprofundar
- Gestão de identidade e acesso — como identidades, concessões e o seu ciclo de vida são projetados e revisados.
- Defesas contra prompt injection para agentes — como impor regras em código fora do modelo.
- Controle de fluxo de informação — rotular dados e rastrear para onde podem ir, a ideia por trás da verificação de audiência.
- Identidades gerenciadas e contas de serviço em plataformas de nuvem — como identidades não humanas são provisionadas para jobs automatizados.

## 🔗 Conceitos
- [Agente de IA](/pt-br/concepts/ai-ml/ai-agent.md)
- [Harness de agente](/pt-br/concepts/ai-ml/agent-harness.md)
- [Gestão de identidade e acesso (IAM)](/pt-br/concepts/security/identity-access-management.md)
- [Autenticação vs. autorização](/pt-br/concepts/security/authentication-authorization.md)
- [Privilégio mínimo e defesa em profundidade](/pt-br/concepts/security/least-privilege.md)
- [Human-in-the-loop](/pt-br/concepts/ai-ml/human-in-the-loop.md)
- [Segurança de IA e aprendizado de máquina adversarial](/pt-br/concepts/security/ai-security.md)
- [Identidade de agente](/pt-br/concepts/security/agent-identity.md)
