---
type: Article Summary
title: Nem toda dívida técnica é criada igual
description: A dívida técnica deve ser priorizada traduzindo seus custos atuais e futuros em termos de negócio comparáveis, e não por pureza de engenharia.
resource: https://www.infoq.com/presentations/prioritizing-technical-debt-business-case/
tags:
- software-engineering
- design
- technical-debt
- vulnerability-management
- identity-access-management
- shadow-testing
- vibe-coding
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-27T06:47:00-03:00'
sources:
- resource: https://www.infoq.com/presentations/prioritizing-technical-debt-business-case/
  title: All Tech Debt is NOT Created Equal
  author: Joy Ebertz
status: stable
source_url: https://www.infoq.com/presentations/prioritizing-technical-debt-business-case/
source: InfoQ
source_type: blog
published: '2026-12-25'
domain: software-engineering
subdomain: design
concepts:
- technical-debt
- vulnerability-management
- identity-access-management
- shadow-testing
- vibe-coding
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/443baf74172d812aae52e7e17539b32e
lang: pt-br
translation_of: /notes/software-engineering/2026-12-27-all-tech-debt-is-not-created-equal.md
---

# Nem toda dívida técnica é criada igual

## 🎯 Tese central
A dívida técnica deve ser priorizada fazendo seis perguntas e traduzindo os custos atuais e futuros de cada opção em termos de negócio comparáveis, para que ela possa ser pesada de forma justa contra as funcionalidades do produto.

## 🧭 Por que o autor escreveu
Ebertz parte de um padrão que muitos engenheiros reconhecem: no começo entregam muito, depois passam a querer tudo perfeito, mesmo sabendo que o negócio precisa sobreviver primeiro. A IA agora torna mais rápida a produção de código, inclusive de código de baixa qualidade, então a dívida se acumula mais depressa do que antes. Se a tese estiver certa, o trabalho de dívida técnica pode ser defendido ou questionado com os mesmos critérios do trabalho de produto, em vez de com base em quanto um engenheiro se sente forte sobre o assunto.

## Transcrição
Quem apresenta começa pelo contexto: um engenheiro de backend que trabalhou com microsserviços, domain-driven design, autenticação e autorização, design de APIs REST e sistemas de configuração e feature flags, em empresas que vão de uma startup de quatro pessoas à Microsoft. Atualmente trabalha na Imprint e também escreve um blog no Medium sobre corrida, carreira, temas técnicos e diversidade. Esse contexto explica de onde vêm os exemplos posteriores.

## Estrutura
A palestra tem quatro partes: por que a dívida técnica importa agora, as seis perguntas para priorizá-la, como reformular essas perguntas como um caso de negócio, e o pensamento atual de quem apresenta sobre IA. A estrutura é o plano da própria palestra, e a apresentação a segue de perto.

## Por que nos importamos (com a priorização da dívida técnica)?
Quem apresenta descreve uma trajetória profissional comum. Engenheiros começam escrevendo muito código e colocando-o em produção, depois sofrem uma falha e, às vezes, viram perfeccionistas que querem tudo exatamente certo. O ponto é que a empresa precisa continuar funcionando, então o custo da perfeição pode ser fatal: "De nada adianta ter uma base de código absolutamente perfeita se a sua empresa quebrar."

> ❌ **Anti-padrão — Perfeccionismo:** Insistir em que cada parte da base de código seja limpa até um padrão ideal. **Por que as pessoas fazem isso:** Uma falha dolorosa leva a garantir que ela nunca mais aconteça. **Consequência:** O negócio pode ficar sem tempo e sem dinheiro antes que o código esteja bom o bastante. **Correção:** Pesar cada dívida pelo custo que ela impõe ao negócio e corrigir primeiro as partes mais caras.

Em seguida, quem apresenta conecta isso à IA. Uma piada sobre o "mago do espaguete" ilustra que a IA pode produzir código mais rápido do que nunca. Quem apresenta diz que parte desse código é boa, mas que "com certeza também está produzindo mais slop, mais rápido do que nunca", então a velocidade de acúmulo de dívida técnica é maior do que antes, e defende que se pense nisso daqui para frente.

## As seis perguntas
Quem apresenta propõe seis perguntas para decidir se e como pagar um pedaço de dívida técnica. Duas tratam do custo de não fazer nada e do custo de corrigir; as outras quatro tratam de como corrigir, quando, se é possível terminar e se vai ajudar. Quem apresenta não numera as perguntas na palestra; aqui elas aparecem na ordem em que a palestra as apresenta.

#### Dívida técnica
Dentro da palestra, dívida técnica é qualquer mudança que piora o código, algo que quem apresenta agrupa com o "slop" na discussão sobre IA. Ela é tratada como um custo que se acumula ao longo do tempo e pode ser priorizado frente a outros trabalhos. Quem apresenta não dá uma definição formal; o enquadramento usado do começo ao fim é o custo de conviver com ela.

### 1. Qual é o custo se não fizermos nada?
Quem apresenta começa pelo custo da inação, que as pessoas costumam lembrar primeiro. Os custos incluem a dor de desenvolvedores individuais, a irritação dos usuários, custos que afetam o resultado financeiro (por exemplo, armazenar dados em algo caro que cresce conforme os dados crescem) e "bombas-relógio".

Para dimensionar o custo da inação, quem apresenta usa três eixos. **Abrangência** pergunta se o problema afeta poucos desenvolvedores ou quase todo mundo. **Profundidade** pergunta quão grave ele é para cada pessoa afetada, por exemplo, um usuário que não consegue fazer login de jeito nenhum. **Efeito cascata** pergunta se o problema se espalha além: um grande cliente que cancela pode convencer outros cinco clientes a sair. Do lado dos desenvolvedores, um engenheiro frustrado pode pedir demissão, o que soma ao problema original o custo de contratar um substituto.

As bombas-relógio são de dois tipos. Problemas de capacidade costumam ser visíveis com antecedência em um gráfico ou alerta, o que dá tempo para limpar, mas há um período em que a equipe questiona de quanta folga ela realmente precisa. Problemas de segurança geralmente significam aplicar patches nos sistemas. Quem apresenta diz que a maioria é pequena o bastante para que "sim, você deve simplesmente fazer", mas os casos complicados exigem um julgamento sobre a probabilidade de o problema ser atingido em um caminho que importa e o quão ruim seria se acontecesse.

#### Gestão de vulnerabilidades
O exemplo de segurança de quem apresenta, dado mais adiante na seção de caso de negócio, aplica esse raciocínio a um patch. Quem apresenta observa que vulnerabilidades costumam ser avaliadas pela probabilidade de serem exploradas e pela gravidade do resultado, que é o mesmo julgamento de dois eixos da bomba-relógio acima.

### 2. O custo de corrigir
Quem apresenta diz que as pessoas esquecem esse lado com mais frequência. O primeiro custo é o **custo de oportunidade**: as funcionalidades de produto que você deixou de construir porque estava fazendo isso, algo que os PMs costumam lembrar ao time. Também há custo de oportunidade entre projetos de dívida técnica. Um novo framework ou padrão pode exigir **treinamento** de cada engenheiro, e quem apresenta observa que algumas empresas estão hoje oferecendo cursos de IA por esse motivo. A troca para um novo sistema costuma significar **rodar os dois sistemas** por um período, o que, segundo quem apresenta, significa pagar "o dobro" nesse tempo.

Quem apresenta conta a história de uma troca de sistema de autorização. O novo sistema foi configurado e a equipe achava que estava pronto. Quando começaram a espelhar o tráfego, perceberam que tinham se esquecido completamente de uma funcionalidade. Isso foi pego porque o tráfego estava sendo espelhado, e ninguém estava de fato vendo o problema ainda, mas a equipe então teve um trabalho extra que não tinha planejado. Quem apresenta diz que isso é mais provável quando o sistema antigo é complexo ou cheio de armadilhas, o que costuma ser justamente o que as equipes querem reescrever.

> ❌ **Anti-padrão — Presumir que o novo sistema está perfeito no lançamento:** Planejar a troca como se a substituição fosse funcionar imediatamente. **Por que as pessoas fazem isso:** O novo sistema foi projetado para ser melhor e deve estar completo. **Consequência:** Funcionalidades esquecidas e bugs aparecem tarde, e o sistema antigo precisa continuar rodando. **Correção:** Espelhar o tráfego real antes da virada e reservar tempo para as surpresas que um sistema antigo e complexo tende a esconder.

### 3. Precisamos corrigir do jeito certo?
Quem apresenta contrapõe isso ao instinto, típico de desenvolvedores de meio de carreira, de sempre corrigir as coisas do jeito adequado. Segundo quem apresenta, o jeito certo nem sempre é o melhor. Muitas vezes é possível obter a maior parte do valor com uma correção muito menor, e o trabalho está em pensar de forma criativa em atalhos. Exemplos dados: em vez de fazer cada teste de integração se limpar por completo, um job de cron noturno poderia apagar o banco de testes; em vez de construir uma ferramenta completa, a equipe de suporte poderia corrigir valores manualmente toda vez que alguém liga; uma pequena quantidade de valores fixos no código pode bastar; ou reiniciar o servidor pelo menos uma vez por mês pode ser suficiente. Quem apresenta diz que isso não funciona em todos os casos, mas às vezes funciona. Nas palavras da palestra, "às vezes você consegue 80% do que quer com uma correção bem pequena".

Quem apresenta dá um caso concreto. Uma funcionalidade de produto parecia ter cerca de quatro semanas de trabalho. Quem apresenta percebeu que uma versão com valores fixos poderia ser feita em cerca de uma hora e atenderia à mesma necessidade, limitada a um espaço, com cerca de uma hora de limpeza depois. A equipe não adotou o atalho, porque esperava precisar dessa capacidade no futuro, mas quem apresenta diz que valia a pena considerar. A pergunta a fazer é se um atalho poderia atender ao caso de uso.

> ❌ **Anti-padrão — Sempre fazer a correção completa:** Presumir que a solução adequada é a única aceitável. **Por que as pessoas fazem isso:** Engenheiros querem corrigir as coisas direito, e uma correção completa parece a escolha responsável. **Consequência:** Assume-se um projeto grande e lento onde um pequeno teria atendido à necessidade. **Correção:** Antes de se comprometer, procurar o atalho que entrega a maior parte do resultado por uma fração do custo, e compará-lo com a correção completa.

### 4. Este é o momento certo?
O momento depende de várias tendências. Primeiro, o sistema está piorando ou melhorando sozinho? Se outros já estão corrigindo, ou se ele vai melhorar em alguns meses, esperar pode bastar. Segundo, trabalhar naquela área está ficando mais difícil ou mais fácil? O exemplo de quem apresenta é adotar um novo padrão: quanto mais se espera, mais instâncias do padrão ruim aparecem, e a troca fica mais difícil. O inverso também vale: se as pessoas já estão migrando para a abordagem certa, o impulso torna a limpeza mais fácil depois.

Terceiro, a dor vai crescer ou vai diminuir? Quem apresenta dá o exemplo de uma funcionalidade legada que será a única construída no sistema pelos próximos cinco anos. Mesmo que a dor seja alta hoje, pode não valer a pena corrigi-la se ninguém vai mexer no código de novo. Por fim, quem apresenta sugere observar novas ferramentas que facilitem o trabalho. A IA é o exemplo: algumas tarefas que quem apresenta hoje faz com IA "seriam realmente difíceis e chatas" antes, então esperar pode ser a melhor escolha.

> ❌ **Anti-padrão — Esperar enquanto o padrão ruim se espalha:** Deixar um novo padrão para depois quando o antigo ainda está sendo copiado. **Por que as pessoas fazem isso:** O custo de mudar agora é visível, enquanto o custo de mais instâncias depois não é. **Consequência:** A troca passa a cobrir mais código e fica mais difícil. **Correção:** Decidir se o padrão ainda está se espalhando; se estiver, mudar cedo, e se estiver perdendo força, considerar esperar.

### 5. Vamos conseguir levar o projeto até o fim?
Quem apresenta pergunta se um projeto pode ser concluído e, se não puder, se a base de código vai estar em um lugar melhor quando ele parar. Quem apresenta conta duas histórias.

A primeira é de uma base de código em PHP. Ela começou com controllers, templates Smarty e models, mas os models cresceram até ter "milhares de linhas cada" porque a lógica foi colocada neles. Uma equipe adicionou actions, que deveriam resolver isso. Depois, um time de framework adicionou "new actions" e mais tarde "new, new actions", e quem apresenta está "bastante confiante" de que as três ainda estão na base de código, porque as migrações nunca terminaram. Mais tarde, a equipe planejou commands, views, services e resolvers, que quem apresenta descreve como os mesmos conceitos com bordas levemente diferentes. Quem apresenta não diz que alguma versão era pior que a anterior; o problema é que nada foi totalmente migrado. "O estado final com cinco dessas é uma bagunça gigante."

A segunda é de uma funcionalidade de revendedores que precisava manter os dados sincronizados entre o Salesforce e um sistema interno. A equipe de quem apresenta queria inverter o sentido do fluxo de dados e esperava que fosse melhor. A migração foi feita em releases incrementais que mantinham o sistema funcionando o tempo todo, mas, quando o time estava por volta de "três quartos do caminho", todos os desenvolvedores envolvidos foram realocados para outros projetos. Quem apresenta acredita que a base de código ainda faz os dados fluírem nas duas direções e está mais confusa do que antes. Olhando para trás, sugere que a equipe deveria ter mantido o sentido original e feito algumas pequenas mudanças para fortalecê-lo.

> ❌ **Anti-padrão — Criar uma nova camada de framework sobre um código não migrado:** Adicionar uma nova abstração sem mover o código existente para ela. **Por que as pessoas fazem isso:** A nova abordagem parece melhor, e migrar tudo é lento. **Consequência:** Versões antigas, novas e mais novas sobrevivem juntas, e a base de código vira uma "bagunça gigante". **Correção:** Comprometer-se a mover tudo, ou não introduzir a nova camada.

> ❌ **Anti-padrão — Abandonar uma migração pela metade:** Interromper uma migração no meio do caminho, de modo que duas direções coexistam. **Por que as pessoas fazem isso:** Membros da equipe são realocados, ou o projeto perde prioridade. **Consequência:** A base de código fica mais confusa do que antes de o projeto começar. **Correção:** Planejar para que a migração termine, ou escolher uma mudança menor que não exija uma reversão.

### 6. Um projeto vai de fato deixar as coisas melhores?
Mesmo um projeto que pode ser concluído pode não melhorar nada. Quem apresenta diz que as decisões originais pesaram prós e contras, mas, com o tempo, as equipes passam a focar nos contras, e uma nova solução é vendida como se corrigisse todos eles, esquecendo os prós que justificaram o desenho antigo.

Quem apresenta dá um exemplo organizacional. A empresa passou de equipes verticais (frontend, backend e infraestrutura reunidos em uma equipe full-stack) para equipes horizontais, e depois o gestor considerou voltar ao modelo anterior. Quem apresenta questionou se a equipe tinha pensado bem nisso, já que "há um ano dissemos o contrário, e ficar trocando de um lado para o outro provavelmente é a pior solução aqui". A reestruturação não foi feita, embora quem apresenta não tenha certeza se os comentários mudaram o resultado.

O exemplo de autenticação de quem apresenta é mais ambíguo. A equipe substituiu sua autenticação por um serviço de terceiros. No início, os prós "superaram" os contras. Depois, quem apresenta ficou "não convencido de que valia o esforço". O fornecedor não tinha testado totalmente alguns sistemas, porque a empresa era "um dos maiores clientes desse fornecedor naquele momento", então a equipe encontrou bugs com mais frequência do que gostaria. O modelo do fornecedor também exigia um tenant separado para cada organização, o que significava armazenar informações extras localmente, então menos coisas podiam ser movidas para o fornecedor. Alguns clientes não quiseram trocar suas configurações legadas de single sign-on (SSO), então a equipe ainda precisava manter o próprio SSO junto com o novo provedor. Quem apresenta diz que a equipe deveria ter parado em vários pontos para se perguntar se, dado o que sabia agora, o projeto ainda valia a pena ou deveria ser encerrado. Quem apresenta também observa que as pessoas ficam "sempre um pouco com medo de desligar algo que defendemos".

#### Gestão de identidade e acesso
Este conceito abrange os processos e sistemas que gerenciam identidades, como pessoas e serviços, e controlam o que cada uma pode acessar. Autenticação, que verifica a identidade, e autorização, que decide o que essa identidade pode fazer, são etapas separadas. O exemplo de quem apresenta mostra que substituir um sistema de identidade pode ser pesado: integrações de SSO e SAML precisam de manutenção constante, e a configuração legada de cada cliente pode exigir que o sistema antigo continue em uso.

> 🔎 Contexto adicional: SAML é um padrão baseado em XML para single sign-on, que quem apresenta chama de "nada divertido" de trabalhar.

> ❌ **Anti-padrão — Hiperfocar nos contras:** Julgar um desenho atual apenas pelos seus problemas, e não pelas razões que levaram a escolhê-lo. **Por que as pessoas fazem isso:** A dor constante é vívida, e os prós são fáceis de esquecer. **Consequência:** Adota-se uma substituição que corrige alguns contras e perde os prós, e reverter o rumo é caro. **Correção:** Revisar os prós e contras originais antes de começar, e não ficar revertendo a decisão.

> ❌ **Anti-padrão — Nunca reavaliar um projeto longo:** Continuar um projeto sem pontos de checagem. **Por que as pessoas fazem isso:** As equipes relutam em parar algo que promoveram. **Consequência:** O projeto continua mesmo depois que os fatos mudaram. **Correção:** Definir pontos durante o projeto para perguntar se ele ainda vale a pena, e estar preparado para encerrá-lo.

> 📋 **Checklist — As seis perguntas**
> - [ ] Qual é o custo se não fizermos nada?
> - [ ] Qual é o custo de corrigir?
> - [ ] Precisamos corrigir do jeito certo?
> - [ ] Este é o momento certo?
> - [ ] Vamos conseguir levar o projeto até o fim?
> - [ ] Um projeto vai de fato deixar as coisas melhores?

> 🔎 Contexto adicional: A palestra não apresenta isso como um checklist formal. Ele foi compilado das seis perguntas acima, na ordem de quem apresenta.

## Reenquadrando como um caso de negócio
Quem apresenta descreve como transformar as seis perguntas em um caso de negócio. A última empresa de quem apresenta pedia um caso de negócio cada vez que a dívida técnica era levantada, e quem apresenta, a princípio, achou isso desnecessário, já que era sênior e já sabia que o trabalho era bom. Depois, um outro líder sênior explicou as perguntas, e hoje quem apresenta entende que o caso de negócio, principalmente, organiza essas perguntas e as torna concretas.

Quem apresenta deixa claro que isso não significa documentos de 10 páginas. O objetivo é traduzir cada item em algo próximo de dólares, para que a dívida técnica possa ser comparada com outros trabalhos e com funcionalidades de produto. Os passos são: partir de um problema, como cancelamento de clientes ou tempo dos desenvolvedores; avaliar se o custo dele está melhorando ou piorando; então propor algumas soluções possíveis e avaliar o custo de cada uma, a probabilidade de conclusão, o custo de uma solução parcial, e assim por diante.

#### Caso de negócio para dívida técnica
Quem apresenta agrupa os custos em duas metades. Os dois primeiros passos (o problema, e se ele está melhorando ou piorando) descrevem o custo atual, que é o custo incremental do problema ao longo do tempo. Os dois últimos (as soluções possíveis, e o que cada uma custa) descrevem o custo futuro da solução, que é o custo fixo da correção mais o custo incremental de mantê-la. Quem apresenta diz que um projeto é "inviável se o seu custo futuro incremental for maior que o seu custo atual incremental". Se uma empresa consegue absorver um grande custo fixo depende do seu porte e da estabilidade do negócio. Uma startup minúscula correndo para conquistar clientes tem pouco espaço, enquanto uma grande empresa com receita estável pode absorver um custo maior. Quem apresenta observa que dividir ou recombinar um monólito é mais provável em empresas maiores.

Para ilustrar, quem apresenta analisa um patch de segurança. A chance de exploração é "muito pequena, 5%". Não fazer nada não tem custo recorrente, mas um incidente poderia trazer um grande custo fixo, como multas, e o risco cresce à medida que mais pessoas ficam sabendo da vulnerabilidade. A opção é um patch sem custo recorrente e com alta chance de conclusão. Quem apresenta diz que o custo esperado é a perda multiplicada pelos 5% de chance e que, como a correção é pequena, ela "provavelmente vale a pena para a maioria das pessoas".

Em seguida, quem apresenta aplica o mesmo método ao projeto de autenticação. O custo recorrente da configuração antiga era que eles estavam "corrigindo bugs de SSO quase o tempo todo", o que quem apresenta estima em "pelo menos algumas semanas por ano", e provavelmente mais. A chance de uma violação grave por causa de um erro é pequena, mas o impacto seria grande. Se o projeto não for concluído, o custo pode ser maior do que o custo atual, então a equipe deve avaliar a probabilidade de conclusão, que quem apresenta chama de média neste caso, e o custo caso seja concluído, junto com o custo fixo. Quem apresenta resume: "É assim que eu penso os casos de negócio."

> 🔎 Contexto adicional: Custo esperado aqui significa a probabilidade de um evento ruim multiplicada pelo seu impacto, uma forma padrão de comparar uma pequena chance de uma grande perda com um custo pequeno e certo.

> ❌ **Anti-padrão — Argumentar com senioridade:** Pedir que a liderança aceite um projeto de dívida técnica porque o engenheiro é sênior e "claramente" sabe que é uma boa ideia. **Por que as pessoas fazem isso:** O engenheiro está confiante e quer economizar tempo na discussão. **Consequência:** A liderança não ouve uma razão de negócio, e o projeto é recusado ou adiado. **Correção:** Traduzir o problema e as opções em custos comparáveis, e declarar o custo esperado e o risco de conclusão. Quem apresenta admite que essa era a sua própria atitude no passado.

## E sobre a IA?
Quem apresenta compartilha pensamentos atuais. O slop gerado por IA está sendo adicionado a muitas bases de código. Quem apresenta diz que fez vibe coding no frontend de uma ferramenta interna de configuração, e que não pediria a um engenheiro de frontend que revisasse aquele código. Quando perguntou a um grupo de engenheiros staff-plus se esse slop importa, o primeiro passo foi definir slop. A definição de trabalho de quem apresenta era qualquer coisa que piore o código, como a dívida técnica, e o grupo achou essa definição ampla demais.

#### Vibe coding

> 🔎 Contexto adicional: Vibe coding, como usado aqui, significa pedir algo a uma IA, aceitar o resultado e julgar o sucesso pelo fato de aparentemente funcionar, sem especificações ou testes formais. Quem apresenta usa o termo sobre a sua própria ferramenta interna.

O desdobramento de quem apresenta é que a IA também torna código complicado mais fácil de entender, então talvez isso não importe. A resposta que recebeu foi que a IA "apenas amplifica os problemas que já tínhamos". Problemas que sempre foram fáceis e sem importância continuam fáceis e sem importância. Problemas difíceis e importantes ficam mais sérios. Exemplos incluem migrar dados para outro lugar, que continua difícil, e segurança, onde um bug é um grande problema. Mudanças difíceis de reverter não devem ser deixadas para o vibe coding, e código crítico para performance é uma área em que a IA pode não entender bem a linguagem.

Algumas áreas toleram slop. Um componente isolado, com limites claros, pode ser substituído depois, então um pouco de dívida técnica ali pode ser aceitável. A ferramenta interna de quem apresenta é um exemplo: se alguém vir algo que não deveria ou um botão estiver 10 pixels fora do lugar, quem apresenta diz que o pior resultado é uma reclamação, e nenhum cliente é perdido. Quem apresenta também diz que a IA é boa em correções pequenas e mundanas espalhadas pela base de código. A resposta de quem apresenta para "a IA está criando slop, precisamos nos importar?" é: "Depende. Nos importamos se ela estiver criando slop dessas formas grandes. Não nos importamos se estiver criando slop dessas formas pequenas que vão ser fáceis de limpar depois."

## Recapitulação
Quem apresenta resume a palestra: por que a dívida técnica importa, as seis perguntas, uma forma de construir um caso de negócio, e uma visão breve sobre a IA.

## Perguntas e respostas
**Participante 1** perguntou o que fazer quando não há vontade política de corrigir a dívida técnica. Quem apresenta diz que o caso de negócio ajuda porque mostra como o trabalho melhora as coisas e permite que a liderança compare com funcionalidades de produto, que normalmente também têm justificativas de receita e custo. Quem apresenta considera esse o argumento mais forte para a liderança, embora menos para pessoas juniores, e diz que ajudar as pessoas a enxergar como a mudança vai beneficiá-las no longo prazo importa, e que a abordagem depende da situação.

**Participante 2** perguntou como considerar a gestão de mudanças, como usuários frustrados com uma interface alterada ou engenheiros que precisam aprender um novo sistema. Quem apresenta diz que o custo de ensinar o novo sistema aos engenheiros faz parte do custo da solução e se aproxima de um custo fixo, já que as pessoas aprendem uma única vez. Quem apresenta também diz que alguns usuários podem ser perdidos durante a mudança, mas que as pessoas acabarão conhecendo o novo sistema. Quem apresenta concorda que vale a pena considerar isso.

## 🔑 Principais conclusões
- Classifique a dívida técnica com três eixos de custo: abrangência (quantas pessoas), profundidade (quão mal cada uma é atingida) e cascata (se o problema se espalha para clientes ou para contratações).
- Compare opções pelo custo esperado, ou seja, probabilidade vezes impacto, como quem apresenta faz com a chance de exploração de 5% no exemplo do patch de segurança.
- Trate o custo incremental futuro de uma correção contra o custo incremental atual. Quem apresenta chama um projeto de "inviável" se o custo futuro for maior.
- Procure uma solução de 80% antes de se comprometer com a correção completa. Os exemplos da palestra incluem a exclusão noturna de um banco de dados, uma solução paliativa no suporte e um valor fixo de uma hora contra uma funcionalidade de quatro semanas.
- Migrar só parcialmente, ou criar um novo framework sobre um código não migrado, pode deixar a base de código pior do que antes; os exemplos da palestra incluem cinco gerações de arquitetura coexistindo e uma migração de revendedores interrompida em três quartos do caminho.
- Revise os prós originais de um desenho antes de substituí-lo, e pare em pontos de checagem para perguntar se um projeto longo ainda vale a pena terminar.
- A IA amplifica a dívida existente. Aceite slop em áreas isoladas e de baixo impacto, e trate segurança, migração de dados, mudanças difíceis de reverter e código crítico para performance como alto risco.

## 🏛️ Para o Kenji
_Interpretação, não do autor._ No trabalho de arquitetura, o método de caso de negócio de quem apresenta é uma forma de colocar uma proposta de dívida técnica na mesma comparação que o trabalho de produto, o que importa para um cargo de Staff Architect que precisa justificar decisões para a liderança. A pergunta que ele levanta para você: qual migração inacabada ou parcialmente revertida nos seus sistemas atuais você pararia, terminaria ou trocaria por uma correção menor, usando as seis perguntas?

## 📚 Plano de leitura
### A partir do artigo
- [Apresentações da InfoQ com transcrições](https://www.infoq.com/transcripts/presentations/) — o índice para o qual o artigo aponta, com outras palestras que têm transcrição.
### Para aprofundar
- Análise de custo-benefício e de valor esperado para investimentos em engenharia — útil para o raciocínio de custo esperado e de custo futuro versus atual usado no caso de negócio.
- Strangler fig migration — uma forma de mover um sistema legado de forma incremental, relevante para as histórias de migração de quem apresenta.
- Architecture Tradeoff Analysis Method (ATAM) — uma forma estruturada de pesar os prós e contras de um desenho contra seus atributos de qualidade.

## 🔗 Conceitos
- [Dívida técnica](/pt-br/concepts/software-engineering/technical-debt.md)
- [Gestão de vulnerabilidades](/pt-br/concepts/security/vulnerability-management.md)
- [Gestão de identidade e acesso (IAM)](/pt-br/concepts/security/identity-access-management.md)
- [Shadow testing](/pt-br/concepts/software-engineering/shadow-testing.md)
- [Vibe coding](/pt-br/concepts/software-engineering/vibe-coding.md)
