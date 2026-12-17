---
type: Narration
title: Domain-Driven Design (DDD) Desmistificado
description: Episódio de áudio (cerca de 7 minutos) sobre a nota "Domain-Driven Design (DDD) Desmistificado".
narrates: /notes/architecture/2026-12-17-domain-driven-design-ddd-demystified.md
lang: pt-br
order: 1
est_minutes: 7
style: dialogue
translation_of: /audio/architecture/2026-12-17-domain-driven-design-ddd-demystified.md
---
A: {Upbeat, curious, leaning in} Hoje o tema é domain-driven design, ou DDD, do ByteByteGo. <short pause> Parece coisa de buzzword, né?

B: {Calm, confident explanation with natural pauses} Pode ser. Mas o artigo faz uma afirmação bem direta. A maioria dos sistemas não quebra por causa de sintaxe ou de algoritmo esperto. Quebra quando o modelo se descola do negócio.

A: {Half skeptical, half intrigued} Então é problema de modelagem, não de ferramenta.

B: {Warm, steady} É exatamente a frase do artigo. E é por isso que um arquiteto deveria se importar. Todo sistema grande, cedo ou tarde, acaba discutindo consigo mesmo sobre o que as palavras dele significam. <chuckles> Geralmente numa reunião que ninguém curte.

A: {Leaning in} Beleza. <short pause> Me passa a grande ideia.

B: {Calm, confident} Coloca o domínio de negócio no centro do design, faz o código falar a língua do negócio, e desenha fronteiras explícitas em volta de onde cada significado se aplica. DDD é uma forma de pensar, não um framework. Não tem nada pra instalar.

A: {Checking, quick} Então, em uma frase?

B: {Brisk, friendly} Modela o significado, não o banco de dados.

A: {Satisfied} Entendi. <short pause> Bora ver as ideias, começando por bounded contexts.

B: {Calm, explanatory} Sistemas grandes viram o que o artigo chama de campo de batalha semântico. O "Customer" de um time é um assinante pagante. O "Customer" de outro time é qualquer pessoa com perfil, até quem nunca pagou. |Uhum.| Os dois estão certos dentro do próprio contexto.

A: {Amused} Então a palavra tá fazendo dupla função.

B: {Calm} Exatamente. <short pause> Um desvio rápido: um bounded context é uma fronteira dentro da qual um modelo de domínio e a sua linguagem se aplicam de forma consistente. Fora dele, o mesmo termo pode significar outra coisa. É uma fronteira de significado, não só um módulo ou um serviço.

A: {Skeptical} Por que não usar um modelo só pra tudo?

B: {Calm, explanatory} Porque esse é o erro mais comum. Os times assumem que um modelo unificado vai escalar pro sistema inteiro. Não vai. Conforme o negócio se divide em subdomínios, um modelo esticado por todos eles gera abstrações emaranhadas e casos de borda sem fim. Então trate cada subdomínio como o próprio bounded context. Em pagamentos, uma fatura pode ser imutável e amarrada às regras fiscais. Já no suporte ao cliente, a mesma fatura pode ser editável e cancelável.

A: {Curious} E como os contextos conversam entre si?

B: {Explaining} Por meio de um context map, que mostra como os contextos se integram, quem depende de quem, e qual padrão governa cada ligação. O artigo cita três. O primeiro é o shared kernel, em que dois contextos compartilham um subconjunto do modelo. O segundo é o customer/supplier, em que um contexto depende muito do modelo de outro. O terceiro é a anti-corruption layer, em que um contexto traduz os dados de outro, pra que premissas de fora não contaminem a lógica interna.

A: {Half laughing} Três tipos de briga de vizinho.

B: {Calm} Mais ou menos isso. <short pause> Próxima ideia: ubiquitous language.

A: {Thoughtful} Parece chique.

B: {Calm, explanatory} É só um vocabulário compartilhado por todo o time: desenvolvedores, especialistas do domínio, testadores e analistas. O negócio fala em clientes, o código fala em users e o banco fala em accounts. Todo mundo concorda com a cabeça até um bug passar batido.

A: {Pressing} Então a solução é nome de variável melhor?

B: {Explaining} Mais do que nome. A linguagem vive no modelo. Os nomes das classes batem com os conceitos do negócio, tipo Booking ou Invoice. Os métodos refletem ações do domínio, tipo cancel ou reschedule. Eventos descrevem fatos do negócio, tipo OrderPlaced. O artigo diz que essa linguagem é o próprio modelo, e ela evolui junto com o domínio.

A: {Upbeat, leaning in} Terceira ideia: aggregates. <short pause> Essa palavra de novo.

B: {Calm} Não é aquele tipo de agregação de relatório. Um aggregate é um limite de consistência: um conjunto de objetos relacionados, alterado como uma unidade só, com uma raiz única que protege cada mudança. Código de fora só referencia o aggregate pelo identificador da raiz.

A: {Curious} Por que se dar ao trabalho? Por que não ligar tudo com tudo?

B: {Explaining} Porque aí mudar uma coisa quebra outras dez, e carregar uma entidade puxa metade do banco. Aggregates protegem invariantes, regras tipo "uma reserva não pode ser confirmada sem pagamento", dentro de uma única transação. |Isso.| No exemplo de e-commerce, um aggregate de pedido guarda os itens do pedido e os dados de entrega. Você adiciona um item pelo próprio método do pedido, nunca mexendo direto nos itens.

A: {Thoughtful} E a pegadinha?

B: {Cautionary} Aggregates grandes demais. Coisa demais dentro de uma transação causa lock contention, que é quando as transações ficam na fila umas atrás das outras esperando o mesmo dado travado. Você ainda ganha carregamentos lentos e acoplamento forte entre coisas que não têm nada a ver. Então dimensione os aggregates pelas necessidades de consistência. Se duas entidades não precisam mudar na mesma transação, separa, e conecta com domain events, que a gente já já chega lá.

A: {Curious} Próximo: entidades e value objects. Parece jargão de novo.

B: {Calm} Mais simples do que parece. Uma entidade tem identidade ao longo do tempo. Alguém pode trocar o próprio e-mail e continuar sendo a mesma pessoa. Um value object não tem identidade. Ele é definido pelos atributos. Dois objetos de dinheiro com o mesmo valor e a mesma moeda são, na prática, a mesma coisa.

A: {Quick} Então um endereço é um value?

B: {Explaining} Geralmente. A regra do artigo é "Entities have identity. Value Objects have meaning." Value objects são imutáveis, o que evita mudança acidental e facilita o debug. As armadilhas são dar um ID pra tudo só por precaução, e passar um endereço mutável por vários aggregates. |É.| O artigo diz que isso quase garante problemas de integridade de dados no futuro.

A: {Leaning in} Domain events em seguida. <short pause> Isso são só logs?

B: {Firm} Não. Uma linha dizendo "email queued" não é um domain event. Um domain event registra uma ocorrência de negócio que já aconteceu, nomeada no passado, tipo PaymentReceived ou OrderPlaced. Em vez de um serviço chamar outro, o sistema emite o evento, e qualquer serviço que se interesse assina e reage com as próprias regras.

A: {Wary} Parece ótimo. Qual é o custo?

B: {Calm} Três coisas. Ordem e timing não são garantidos em sistemas distribuídos. Falhas num consumidor não podem derrubar o produtor, então resiliência importa. E depois que os eventos já estão em uso por aí, mudar o formato deles é arriscado.

A: {Quick} Última ideia central: repositories.

B: {Calm, explanatory} Um repository dá uma interface de coleção pros aggregate roots, escondendo como eles são carregados, salvos e consultados. O domínio diz "preciso desse pedido pra aplicar um desconto", e o repository entrega esse pedido sem expor o banco. |Hum.| O artigo alerta contra o repository genérico, uma classe pra cada entidade, porque isso apaga o significado do domínio.

A: {Upbeat} Beleza, onde isso aparece num sistema que eu projeto?

B: {Explaining} Principalmente nas fronteiras. O contexto de CRM diz que um cliente é um lead em potencial. O de faturamento diz que é alguém que assinou um contrato. Mesma palavra, dois modelos, e pontos de integração explícitos entre eles. Isso também influencia como você divide os serviços. A ordem que o artigo sugere é DDD primeiro, microservices depois, porque times que dividem primeiro acabam com serviços minúsculos e modelos sem sentido. Pra uma startup, um modular monolith, vários bounded contexts numa única unidade deployável, dá uma separação limpa sem o custo de um sistema distribuído.

A: {Thoughtful} Então contextos primeiro, deploy depois.

B: {Calm} Isso. Deployment é uma decisão à parte.

A: {Serious} Agora me fala das armadilhas.

B: {Calm} Três se destacam. Primeiro, DDD aplicado em tudo. Em features de CRUD simples, aggregates e eventos deixam o modelo mais pesado, não mais claro. O artigo diz que os times acabam projetando abstrações em vez de entregar features.

A: {Half laughing} Já passei por isso.

B: {Calm} Segundo, tratar cada bounded context como um repo ou um microservice por padrão. A fronteira é sobre significado, não sobre a organização do código. Terceiro, disparar eventos de todo lado sem modelar antes. O artigo diz que isso leva a caos, não a clareza.

A: {Warm, summarizing} Recapitulando rapidinho. DDD mantém o software alinhado ao significado do negócio, não aos schemas ou frameworks. Bounded contexts traçam as linhas de significado, aggregates garantem consistência, e eventos e repositories mantêm o modelo limpo. Use onde o domínio é profundo, ambíguo e está mudando, e deixa de lado quando for CRUD simples.

<long pause>

A: {Slower, reflective} Duas perguntas pra pensar. <short pause> Qual palavra dos seus sistemas significa coisas diferentes pra times diferentes? E qual aggregate do seu design guarda mais do que precisa?
