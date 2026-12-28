---
type: Article Summary
title: O espectro completo dos modelos de consistência de dados
description: Modelos de consistência são contratos por operação sobre o que dados replicados podem mostrar, então as garantias devem ser escolhidas pelas consequências e verificadas em todo o caminho da requisição.
tags:
- backend-systems
- consistency-models
- linearizability
- cap-theorem
- distributed-system
- replication-partitioning
- isolation-levels
- caching
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-16T06:47:00-03:00'
sources:
- resource: https://blog.bytebytego.com/p/the-full-spectrum-of-data-consistency
  title: The Full Spectrum Of Data Consistency Models
  author: ByteByteGo
status: stable
source_url: https://blog.bytebytego.com/p/the-full-spectrum-of-data-consistency
source: ByteByteGo
source_type: blog
published: '2026-12-10'
domain: backend-systems
concepts:
- consistency-models
- linearizability
- cap-theorem
- distributed-system
- replication-partitioning
- isolation-levels
- caching
- transactions-acid
- adr
selected_by: theme
content: open
complete: 'yes'
lang: pt-br
translation_of: /notes/backend-systems/2026-12-16-the-full-spectrum-of-data-consistency-models.md
notion_url: https://app.notion.com/p/438baf74172d8175a2e2ff111879ceef
---

## 🎯 Tese central
Um modelo de consistência é um contrato sobre o que as aplicações podem observar a partir de dados replicados, então as garantias devem ser escolhidas por operação, em torno de consequências específicas, e depois verificadas em todos os componentes ao longo do caminho da requisição.

## 🧭 Por que o autor escreveu o texto
O artigo começa com uma experiência familiar: depois que você salva uma mudança, a tela deveria mostrá-la, outros usuários e dispositivos deveriam vê-la eventualmente, e atualizações relacionadas deveriam aparecer na ordem certa. Essas expectativas são separadas, e um banco de dados distribuído pode satisfazer algumas enquanto relaxa outras. Por isso, o autor argumenta que "consistência" precisa ser especificada, e não presumida. Se isso estiver certo, as equipes deveriam parar de tratar consistência como uma configuração única do produto e, em vez disso, decidir, operação por operação, o que cada leitura e cada escrita pode mostrar.

## Por que dados replicados precisam de um contrato de consistência
O artigo abre com um caso concreto. O endereço de entrega de um cliente é armazenado em três servidores de banco de dados. Essas cópias são chamadas de réplicas, e elas permitem que a aplicação sobreviva a falhas e atenda requisições a partir de locais mais próximos dos usuários. O preço de ter cópias é que elas nem sempre concordam no mesmo momento.

### Réplicas e o contrato de consistência
Suponha que o cliente altere o endereço. Uma réplica recebe a atualização enquanto as outras duas ainda não a receberam. Uma leitura enviada à primeira réplica retorna o novo endereço, enquanto uma leitura enviada a outra ainda pode retornar o antigo. O ponto do artigo é que ambas as respostas refletem um estado que realmente existiu em algum lugar do sistema. Se qualquer uma das respostas é aceitável depende do modelo de consistência que o sistema promete, e não de o dado estar "correto" em um sentido absoluto.

A replicação, portanto, precisa responder a três perguntas:
- Quando uma escrita pode ser confirmada como bem-sucedida?
- Quais réplicas podem responder às leituras seguintes?
- O que acontece quando um servidor não consegue se comunicar com os outros?

Um modelo de consistência é o contrato que responde a essas perguntas para as aplicações. O protocolo de replicação é o mecanismo que implementa o contrato.

### As três dimensões: frescor, ordenação, escopo
O autor separa uma garantia em três dimensões independentes:
- **Frescor:** quanto uma leitura pode estar atrasada?
- **Ordenação:** quais relações entre operações cada réplica precisa preservar?
- **Escopo:** a garantia cobre um item, uma sessão de cliente, uma partição ou uma transação inteira?

Essas dimensões explicam por que os modelos de consistência não formam uma escada simples que vai do mais fraco ao mais forte. Um modelo pode garantir dados recentes sem garantir que as leituras sucessivas de um cliente avancem. Outro pode preservar o histórico do próprio cliente sem prometer as mudanças mais recentes de todos os outros. Comparar modelos significa comparar suas posições nessas dimensões, e não apenas seus nomes.

## O que é consistência eventual
Consistência eventual promete convergência, mas deixa muitas perguntas em aberto.

### Convergência
A promessa principal é que, se as atualizações pararem e as réplicas conseguirem trocá-las com sucesso, as réplicas eventualmente convergem para o mesmo estado. Essa é toda a garantia. Ela permite desacordo temporário e não diz quanto tempo o desacordo pode durar. O exemplo do artigo é um contador de visualizações de página que mostra 820 em uma requisição e 817 na seguinte, porque as duas requisições chegaram a réplicas diferentes. Um registro criado recentemente também pode parecer ausente por um tempo. Ambos os comportamentos são compatíveis com a promessa básica.

"Eventualmente" também não significa "em poucos milissegundos". A replicação pode ser rápida na prática, mas a velocidade normal não é um limite superior garantido para o tempo que uma resposta desatualizada pode durar.

> 🔎 Contexto adicionado: O exemplo do contador no artigo é ilustrativo; ele não implica o comportamento de nenhum produto específico.

### Atualizações conflitantes
A convergência levanta uma pergunta mais difícil quando as réplicas aceitam escritas conflitantes. O exemplo do artigo são dois dispositivos desconectados que alteram o mesmo nome de exibição. Quando eles se reconectam, o sistema precisa de uma regra para reconciliar as duas mudanças. O autor lista três opções: selecionar um valor, mesclar as mudanças quando isso for possível, ou pedir à aplicação que resolva o conflito.

O artigo também faz um ponto sutil: convergência não significa que a intenção de cada usuário sobreviva. As réplicas podem concordar com um resultado final que descartou silenciosamente uma das atualizações concorrentes. Concordância e preservação da intenção são propriedades diferentes.

### Uma família de comportamentos
Por isso, "consistência eventual" geralmente descreve uma família de sistemas práticos, e não um único comportamento. Vários sistemas podem convergir oferecendo garantias diferentes durante o período de desacordo. Um pode preservar as escritas de cada usuário. Outro pode preservar as dependências causais. Um terceiro pode não oferecer nenhuma das duas.

### Benefício e custo
O benefício é a flexibilidade. Uma operação pode ser concluída localmente enquanto a replicação continua em segundo plano, o que reduz a coordenação no caminho da requisição. O custo recai sobre o tratamento de conflitos e o comportamento da aplicação. O autor coloca a responsabilidade nos desenvolvedores para decidir como a aplicação lida com atualizações ausentes, leituras desatualizadas e desacordo temporário.

O artigo então usa a linearizabilidade como ponto de referência para contratos mais fortes, e descreve os outros modelos como relaxamentos dela.

## O que é linearizabilidade
Em termos simples, a linearizabilidade faz um conjunto de réplicas se comportar como uma única cópia atual.

### Linearizabilidade
A linearizabilidade dá a ilusão de que cada operação tem efeito em um único instante entre o momento em que sua requisição é enviada e o momento em que sua resposta chega. As requisições podem chegar a máquinas diferentes, mas os resultados observados sempre podem ser encaixados em uma única sequência que respeita o tempo real.

O exemplo do artigo é um administrador que altera um valor de configuração de habilitado para desabilitado. A escrita é bem-sucedida. Outro cliente então lê o valor. Se nenhuma escrita posterior o alterar, uma leitura linearizável deve retornar desabilitado. Ela não pode retornar o valor anterior apenas porque foi atendida por uma réplica que estava atrasada.

### Ordenação em tempo real e operações sobrepostas
O tempo é o que faz isso funcionar. A escrita precisa terminar antes que a leitura comece. Se as duas operações se sobrepõem, tanto o valor anterior quanto o atualizado podem ser válidos, dependendo de onde cada operação se encaixa na sequência permitida.

A linearizabilidade também não significa que uma resposta permanece atual para sempre. Uma nova escrita pode acontecer logo após o instante efetivo da leitura, possivelmente antes que a resposta da leitura chegue ao cliente. A garantia diz respeito ao instante da operação, não ao frescor da resposta depois de entregue.

Para dar a ilusão, o sistema precisa impedir que um servidor com informação insuficiente responda como se conhecesse o estado mais recente. As implementações comumente usam líderes, quóruns de replicação ou outros mecanismos de coordenação. A coordenação é cara: a comunicação entre regiões distantes adiciona latência a cada uma dessas operações.

### O trade-off do CAP
Durante uma partição de rede, um sistema não pode garantir ao mesmo tempo o comportamento linearizável e a conclusão bem-sucedida de toda requisição em todos os nós funcionando. Algumas requisições precisam esperar ou falhar, porque o sistema não pode decidir uma resposta atual. Se o sistema retorna um erro, ele preserva o contrato de consistência e abre mão da disponibilidade para essas requisições.

> 🔎 Contexto adicionado: Uma partição de rede é uma quebra de comunicação entre nós que ainda estão em execução, de modo que cada lado não consegue ver as atualizações do outro.

### Benefício e um limite
O benefício aparece quando uma operação posterior precisa respeitar uma decisão que já foi concluída. O artigo também alerta que linearizar operações individuais não é o mesmo que linearizar um fluxo de trabalho. Uma leitura separada seguida de uma escrita separada continuam sendo duas operações, e outro cliente pode agir entre elas. Esse limite é desenvolvido mais adiante, na seção sobre como escolher garantias.

## O uso da consistência sequencial
A consistência sequencial preserva uma ordem compartilhada sem impor o tempo real.

### Consistência sequencial
A consistência sequencial exige que todas as operações se encaixem em uma sequência compartilhada, e que essa sequência preserve a ordem das operações realizadas por cada cliente individual. A diferença em relação à linearizabilidade é que a sequência compartilhada não precisa respeitar a ordem em tempo real das operações emitidas por clientes diferentes.

O exemplo do artigo tem uma configuração inicialmente igual a normal. O cliente A a altera para manutenção e recebe uma resposta de sucesso. Depois, o cliente B lê a configuração e recebe normal. A linearizabilidade rejeita esse resultado, porque a leitura começou depois que a escrita foi concluída e, portanto, precisa vê-la. A consistência sequencial pode permitir esse resultado, porque a sequência compartilhada pode colocar a leitura de B antes da escrita de A, desde que essa colocação não contradiga a ordem de operações de nenhum dos dois clientes.

A consistência sequencial ainda impõe uma restrição real. Se o cliente A escreve manutenção e depois lê a configuração, o sistema precisa preservar essa ordem, e A não pode ler o valor anterior sem uma escrita intermediária. Os clientes não podem inventar, cada um, um histórico incompatível. Todas as observações precisam se encaixar em uma sequência comum, mesmo que essa sequência possa não corresponder à ordem de relógio entre os clientes.

O artigo tira uma lição prática disso. Atribuir um único rótulo de consistência a um produto inteiro pode ser enganoso, porque operações diferentes dentro do mesmo sistema podem oferecer garantias diferentes.

## O que é consistência causal
A consistência causal trata das dependências entre operações.

### Consistência causal
A consistência sequencial exige uma ordem compartilhada para todas as operações. A consistência causal mantém a ordem das operações que dependem umas das outras, e permite que operações não relacionadas apareçam em ordens diferentes para observadores diferentes.

O exemplo do artigo é uma plataforma social. Alice publica um post de discussão. Bob lê e escreve uma resposta. A resposta de Bob depende da leitura dele, e essa leitura depende do post de Alice, então existe uma cadeia de dependência. Uma visão causalmente consistente precisa respeitar essa cadeia. Depois que um cliente observa a resposta de Bob, ele não deve passar para um estado do banco de dados que ainda não incorpora o post original de Alice.

Agora suponha que dois usuários não relacionados publiquem posts de forma independente, sem ver o post um do outro. A consistência causal não exige que todos observem esses dois posts na mesma ordem. Isso reduz a quantidade de ordenação que o sistema precisa impor. Ela preserva as relações que as operações estabelecem por meio de sua execução e de suas leituras, e deixa o trabalho independente livre.

As dependências também podem se encadear entre vários clientes. Se um terceiro usuário lê a resposta de Bob e responde, essa nova resposta depende indiretamente do post original de Alice, e a consistência causal precisa preservar também esse vínculo indireto.

### Implementando a ordenação causal
Os sistemas acompanham essas relações com metadados, como timestamps lógicos ou informações de dependência. Uma réplica receptora pode atrasar a exposição de uma atualização até que as atualizações das quais ela depende tenham chegado. Os custos são os metadados, o trabalho de rastrear dependências e a possível espera quando as atualizações necessárias ainda não chegaram. O trabalho independente normalmente pode prosseguir sem estabelecer uma ordem global.

### Contexto causal através da fronteira da aplicação
O banco de dados não consegue descobrir todas as dependências. Uma dependência comunicada por meio de outro serviço, de uma fila de mensagens ou de um cliente separado é invisível para o armazenamento. Por isso, a aplicação pode precisar passar o contexto causal entre as operações que dependem umas das outras.

### Sem prazo de frescor
A ordenação causal não fornece, por si só, um prazo de frescor. Um cliente pode observar uma visão antiga desde que ela seja causalmente válida. O frescor é uma dimensão separada, abordada mais adiante em defasagem limitada (bounded staleness).

## O papel das garantias de sessão
As garantias de sessão preservam a experiência de um único cliente.

### Sessões
Muitas aplicações precisam de garantias centradas na atividade de um cliente. Quando você altera um perfil, atualiza uma página ou salva várias edições, espera que a aplicação lembre seu progresso mesmo que suas requisições cheguem a réplicas diferentes. As garantias de sessão expressam essas expectativas. Uma sessão é uma sequência de operações relacionadas cujo contexto o sistema acompanha. O artigo alerta que uma sessão não é o mesmo que um login em um site. As garantias cobrem quatro relações entre leituras e escritas.

### Read-your-writes
Depois de uma escrita bem-sucedida, as leituras posteriores na mesma sessão devem refletir essa escrita, ou uma atualização posterior que a substitua. O exemplo do artigo é o envio de uma foto de perfil. Se você atualizar a página, não deve ver a foto anterior só porque a atualização chegou a uma réplica desatualizada.

Essa garantia não promete que todos os outros vejam a nova imagem imediatamente, e não impede que outra pessoa a altere depois. Ela diz respeito apenas à sessão de quem escreveu.

### Leituras monotônicas
Depois que uma sessão observou determinado estado, suas leituras seguintes não podem retornar um estado anterior. O exemplo é um aplicativo de entregas que mostra que uma encomenda foi enviada. Se a conexão de rede mudar, o aplicativo não pode retornar uma versão antiga do banco de dados que mostra a encomenda ainda sendo embalada.

"Monotônico" refere-se ao avanço no histórico do banco de dados. Não significa que valores numéricos só aumentam. Um novo saldo de conta pode legitimamente ser menor do que um saldo anterior.

### Escritas monotônicas
As escritas da mesma sessão devem ter efeito na ordem original. O exemplo do artigo é um usuário que desativa notificações, recebe a confirmação e depois as ativa novamente. A replicação precisa aplicar essas escritas nessa ordem. A desativação anterior não pode ser aplicada depois da ativação posterior só porque chegou atrasada.

Essa garantia diz respeito à relação entre as escritas de uma sessão. Ela não promete que a próxima leitura da sessão as incluirá.

### Escritas seguindo leituras
Uma escrita deve ser ordenada depois das atualizações que a sessão observou anteriormente. O exemplo é um revisor que lê uma proposta revisada e depois a aprova. A aprovação deve seguir a revisão na qual se baseou. Isso conecta uma leitura a uma escrita posterior entre clientes, e o autor observa que isso está intimamente relacionado à ordenação causal discutida antes.

## Defasagem limitada (bounded staleness)
A defasagem limitada impõe um limite a quanto as leituras podem ficar atrás.

### Defasagem limitada
A consistência causal e as garantias de sessão limitam principalmente a ordenação. A defasagem limitada limita o frescor. O primeiro exemplo do artigo é um limite baseado em tempo que permite leituras de um snapshot com no máximo cinco segundos de atraso. Já um limite baseado em versão permite que uma réplica fique atrás em no máximo um número especificado de atualizações.

### Limites baseados em tempo e em versão
Esses dois limites respondem a perguntas diferentes. Dez versões podem ser uma fração de segundo em um registro muito movimentado, ou um longo período em um registro raramente atualizado. Por isso, o limite certo depende de como os dados mudam. O artigo dá como exemplo um painel operacional, que pode tolerar um snapshot com vários segundos de idade. Essa flexibilidade permite que o banco de dados atenda a requisição a partir de uma réplica próxima, em vez de coordenar para obter o resultado mais recente.

A idade de um snapshot também é diferente da idade da última atualização de um campo. Um registro que foi alterado pela última vez há um ano pode estar totalmente atual se não existir nenhuma mudança mais recente.

### Fazendo cumprir o limite
Um limite de defasagem não é o mesmo que observar que a replicação normalmente termina rapidamente. Se um limite garantido não puder ser cumprido, o sistema precisa agir. Dependendo da implementação, ele pode esperar, encaminhar a requisição para outro lugar, rejeitá-la ou desacelerar as escritas.

Um limite de frescor também não estabelece as outras garantias. Duas leituras podem ambas satisfazer um limite de cinco segundos enquanto a segunda usa um snapshot mais antigo do que a primeira. A defasagem limitada não impede que o tempo retroceda entre leituras.

## Como escolher as garantias certas
Escolher garantias significa escolher o comportamento de cada operação.

### Escolhendo por operação
A pergunta principal é o que cada operação precisa poder assumir. Os exemplos do artigo associam necessidades a garantias:
- Um contador público de popularidade pode tolerar desacordo temporário.
- Um editor de perfil precisa de read-your-writes.
- Um sistema de discussão pode precisar de ordenação causal para que as mensagens apareçam em uma ordem sensata.
- Uma tela de relatório pode aceitar defasagem limitada.
- Uma decisão que depende de uma atualização já concluída pode exigir linearizabilidade.

Os produtos de banco de dados expõem essas escolhas por meio de combinações diferentes de configurações de conta, opções de requisição, estado da sessão e APIs de transação. Por isso, a mesma operação pode precisar ser configurada explicitamente, e não herdada de um padrão.

### Atomicidade além de operações isoladas
O artigo descreve duas verificações antes que as escolhas se tornem comportamento da aplicação. A primeira é que operações individuais consistentes não tornam atômica uma sequência de operações. Imagine dois clientes que leem, cada um, que resta um único assento e depois tentam reservá-lo. Mesmo que cada leitura e cada escrita individual seja linearizável, as duas leituras podem ocorrer antes de qualquer uma das escritas, e os dois clientes podem acreditar que ficaram com o assento.

Para impedir essa reserva dupla, é preciso uma atualização condicional atômica ou uma transação adequada. O isolamento serializável faz as transações se comportarem como se tivessem sido executadas uma de cada vez. A serializabilidade estrita, além disso, preserva a ordem em tempo real entre transações concluídas. Essas garantias de transação tratam de uma unidade de trabalho mais ampla do que qualquer leitura ou escrita isolada.

> 🔎 Contexto adicionado: Uma atualização condicional altera um registro somente se ele ainda corresponder ao valor esperado pelo chamador; assim, duas reservas concorrentes não podem ter sucesso contra a mesma contagem de assentos inalterada.

### Garantias ao longo de todo o caminho da requisição
A segunda verificação é que a aplicação precisa manter a garantia ao longo de todo o caminho da requisição. Uma leitura forte no banco de dados não impede que um cache retorne uma resposta antiga. Um banco de dados ciente de sessão não consegue conectar operações cujo contexto de sessão foi descartado pelo caminho. Um índice de busca atualizado de forma assíncrona pode ficar atrás do banco de dados de origem, mesmo quando o banco de dados em si é fortemente consistente.

O artigo conclui que você deve escolher garantias em torno de consequências específicas e, em seguida, verificar se cada componente envolvido realmente as suporta.

## 🧠 Modelos mentais
### Um contrato por operação, não por produto
**O modelo:** A consistência é uma propriedade do contrato de cada operação, então um único sistema pode oferecer garantias diferentes para leituras e escritas diferentes.
**Como aplicar:** Para cada fluxo importante, nomeie a operação e a consequência de uma resposta desatualizada ou reordenada, e defina a garantia apenas para essa operação.

### Três dimensões: frescor, ordenação, escopo
**O modelo:** Toda garantia pode ser descrita por quanto uma leitura pode estar atrasada (frescor), quais relações precisam ser preservadas (ordenação) e o que ela cobre (escopo: item, sessão, partição ou transação).
**Como aplicar:** Quando alguém disser que um armazenamento é "fortemente consistente" ou "eventualmente consistente", pergunte a qual dimensão se refere e sobre qual escopo antes de aceitar o rótulo.

### Operações consistentes não são um fluxo de trabalho atômico
**O modelo:** Tornar linearizável cada leitura e cada escrita não torna segura uma ação de negócio com várias etapas, porque outro cliente pode agir entre as etapas.
**Como aplicar:** Para qualquer invariante que abranja várias operações, como a reserva de um assento, use uma atualização condicional atômica ou uma transação, e não confie nas garantias das operações individuais.

### Uma garantia vale apenas até o componente mais fraco
**O modelo:** Uma forte garantia do banco de dados se perde se qualquer cache, camada de sessão ou índice atualizado de forma assíncrona no caminho não a preservar.
**Como aplicar:** Rastreie cada requisição do cliente até o armazenamento de dados e, para cada salto, anote se ele preserva a garantia que você escolheu.

## 🔑 Principais conclusões
- Um modelo de consistência é um contrato que define o que as leituras podem retornar quando os dados são copiados entre réplicas, e o protocolo de replicação é o mecanismo que o faz valer.
- A consistência eventual garante apenas que as réplicas convergem quando as atualizações param; ela não define limite de tempo para o desacordo e não garante que a intenção de cada usuário sobreviva a um conflito.
- A linearizabilidade faz as réplicas se comportarem como uma única cópia atual, ao custo de coordenação e latência; durante uma partição, o sistema precisa sacrificar a disponibilidade de algumas requisições para manter o contrato.
- A consistência sequencial mantém uma ordem compartilhada que respeita as operações de cada cliente, mas não o tempo real; já a consistência causal ordena apenas operações dependentes e deixa o trabalho não relacionado prosseguir em ordens diferentes.
- As garantias de sessão (read-your-writes, leituras monotônicas, escritas monotônicas, escritas seguindo leituras) protegem a experiência de um cliente, e a defasagem limitada limita o frescor separadamente da ordenação.
- Escolha as garantias por operação, não por produto, e reconheça que operações individuais consistentes não tornam atômica uma transação com várias etapas.
- Verifique a garantia escolhida em cada componente do caminho da requisição, pois caches, contexto de sessão e índices assíncronos podem quebrá-la silenciosamente.

## 🏛️ Para o Kenji
No trabalho de um arquiteto, esse enquadramento transforma requisitos vagos, como "precisa ser consistente", em decisões por fluxo que podem ser registradas em registros de decisão de arquitetura (ADRs) e verificadas contra o design. Também é útil ao revisar um sistema em que um banco de dados forte está combinado com caches ou índices de busca, porque o salto mais fraco define o que os usuários de fato veem. Uma pergunta que ele levanta: para cada fluxo voltado ao usuário da nossa arquitetura, qual componente no caminho da requisição poderia enfraquecer silenciosamente a garantia que achamos ter? *(Esta é a sua interpretação, não a do autor.)*

## 📚 Plano de leitura
### Do artigo
- O artigo não cita links, então não há fontes a listar a partir dele.

### Para aprofundar
- Definições de linearizabilidade e consistência sequencial (os tratamentos formais originais de Herlihy e Wing, e de Lamport) — para ver as afirmações precisas por trás das intuições do artigo.
- Garantias de sessão para dados replicados com consistência fraca (o trabalho de Terry et al. sobre read-your-writes e garantias relacionadas) — para ver o modelo de sessão em sua forma original.
- Testes de consistência estilo Jepsen em bancos de dados distribuídos — para aprender como as garantias declaradas são verificadas contra falhas reais.

## 🔗 Conceitos
- [Modelos de consistência](/pt-br/concepts/backend-systems/consistency-models.md)
- [Linearizabilidade](/pt-br/concepts/backend-systems/linearizability.md)
- [Teorema CAP](/pt-br/concepts/backend-systems/cap-theorem.md)
- [Sistema distribuído](/pt-br/concepts/backend-systems/distributed-system.md)
- [Replicação e particionamento (sharding)](/pt-br/concepts/backend-systems/replication-partitioning.md)
- ['Níveis de isolamento de transação'](/pt-br/concepts/data/isolation-levels.md)
- [Cache](/pt-br/concepts/backend-systems/caching.md)
- [Transação e ACID](/pt-br/concepts/data/transactions-acid.md)
- [Registro de decisão de arquitetura](/pt-br/concepts/architecture/adr.md)
