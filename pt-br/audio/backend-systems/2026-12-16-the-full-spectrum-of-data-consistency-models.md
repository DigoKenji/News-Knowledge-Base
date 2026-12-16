---
type: Narration
title: O espectro completo dos modelos de consistência de dados
description: Episódio de áudio (cerca de 8 minutos) sobre a nota "O espectro completo dos modelos de consistência de dados".
narrates: /notes/backend-systems/2026-12-16-the-full-spectrum-of-data-consistency-models.md
order: 2
est_minutes: 8
style: dialogue
lang: pt-br
translation_of: /audio/backend-systems/2026-12-16-the-full-spectrum-of-data-consistency-models.md
---
A: {Upbeat, curious, leaning in} O texto de hoje é "The Full Spectrum Of Data Consistency Models", da ByteByteGo, publicado no dia dez de dezembro. Por que um arquiteto deveria se importar? Porque "nossos dados são consistentes" soa como uma promessa, mas muitas vezes não é uma promessa precisa.

B: {Calm, confident explanation with natural pauses} Exato. O artigo começa com algo familiar. <short pause> Você salva uma mudança, a tela mostra, outros usuários e dispositivos deveriam ver com o tempo, e atualizações relacionadas deveriam aparecer na ordem certa. São expectativas separadas, e um banco distribuído pode manter algumas enquanto relaxa outras.

A: {Curious, a little skeptical} Então qual é a grande ideia, em uma linha?

B: {Calm, confident explanation with natural pauses} Um modelo de consistência é um contrato sobre o que as aplicações podem observar a partir de dados replicados. <short pause> Então você escolhe as garantias por operação, com base nas consequências de errar, e depois verifica cada componente no caminho da requisição.

A: {Nodding, checking it landed} Então a escolha pertence a cada leitura e escrita, não ao banco inteiro. |Isso.| Entendi.

B: {Calm} Comece pelas réplicas. O endereço de entrega de um cliente pode estar em três servidores de banco. Essas cópias permitem que o sistema sobreviva a falhas e atenda pessoas a partir de locais próximos. O preço é que elas nem sempre concordam no mesmo momento.

A: {Thoughtful} E o artigo divide as garantias em partes?

B: {Calm} Três dimensões. Frescor (freshness) pergunta o quanto uma leitura pode estar atrasada. Ordenação (ordering) pergunta quais relações entre operações cada réplica precisa manter. Escopo (scope) pergunta se a garantia cobre um item, uma sessão, uma partição ou uma transação inteira. <short pause> Por isso os modelos não formam uma escada simples que vai do fraco ao forte.

A: {Hesitant, slightly amused} Consistência eventual soa como "vai dar tudo certo".

B: {Calm} É uma promessa mais estreita. Se as atualizações param e as réplicas conseguem trocá-las, elas convergem. É só isso a garantia. O exemplo do texto é um contador de visualizações que mostra 820 numa requisição e 817 na seguinte, porque as requisições caíram em réplicas diferentes.

A: {Half laughing} Então "eventualmente" não quer dizer "em alguns milissegundos".

B: {Calm} Certo. <short pause> A replicação pode ser rápida, mas velocidade não é um limite garantido para quanto tempo uma resposta desatualizada dura.

A: {Pointed, leaning in} E os conflitos? Dois dispositivos offline mudam o mesmo nome de exibição.

B: {Calm, confident explanation with natural pauses} Aí o sistema precisa de uma regra. Escolher um valor, mesclar quando possível, ou deixar a aplicação decidir. <short pause> A parte sutil: as réplicas podem convergir para um resultado que descartou silenciosamente a mudança de uma pessoa. Concordar não é o mesmo que preservar a intenção.

A: {Curious} Agora a ponta forte: linearizability.

B: {Calm} Ela faz as réplicas se comportarem como uma única cópia atual. Cada operação parece ter efeito num instante único entre o envio da requisição e o recebimento da resposta. Um parêntese rápido: se uma escrita terminou antes de uma leitura começar, a leitura precisa ver essa escrita.

A: {Curious} Me dá um exemplo.

B: {Calm} Um administrador muda uma configuração de habilitado para desabilitado. Assim que a escrita dá certo, uma leitura linearizável precisa retornar desabilitado, mesmo que uma réplica atrasada a tenha atendido. <short pause> O custo é a coordenação. Entre regiões distantes, cada operação dessas paga em latência.

A: {Surprised, half laughing} Então, durante uma partição, você abre mão de consistência ou de disponibilidade?

B: {Calm} Mais ou menos. <short pause> O teorema CAP, sigla para consistency, availability e partitions, diz que um sistema não consegue garantir respostas linearizáveis e uma resposta para toda requisição em todo nó funcionando. Um parêntese rápido: partição é uma quebra de comunicação entre nós que continuam rodando. Algumas requisições precisam esperar ou falhar.

A: {Curious} E onde entra a consistência sequencial?

B: {Calm} Ela abre mão do tempo real. Todas as operações precisam caber numa sequência compartilhada, e a ordem de cada cliente precisa ser preservada. Essa sequência não precisa bater com os relógios de parede. <short pause> Então uma leitura pode retornar um valor mais antigo mesmo depois que a escrita de outra pessoa terminou.

A: {Puzzled} Hmm, isso parece errado.

B: {Calm} |Hum.| É permitido desde que nenhum histórico próprio de cliente seja contradito. Um cliente ainda não consegue escrever um valor e depois ler um mais antigo sem outra escrita no meio.

A: {Leaning in} E a consistência causal?

B: {Calm} Ela ordena só as operações dependentes. A Alice posta. O Bob lê e responde. Quem vê a resposta do Bob também precisa conseguir ver o post da Alice. Mas dois posts não relacionados podem aparecer em ordens diferentes para pessoas diferentes. <short pause> Isso impõe menos ordem, ao custo de metadados e de possíveis esperas.

A: {Thoughtful} E o banco não consegue ver todas as dependências, né?

B: {Calm} Isso. Uma dependência que passa por outro serviço, uma fila ou um cliente separado é invisível para o store. A aplicação pode precisar carregar o contexto causal entre essas operações.

A: {Curious} E as sessões?

B: {Calm} Elas protegem a experiência de um cliente. Read-your-writes: depois da sua escrita, suas leituras seguintes refletem ela. Monotonic reads: depois que você viu um estado, não vão te mostrar um mais antigo. Monotonic writes: suas escritas têm efeito em ordem. Writes-follow-reads: sua escrita é ordenada depois do que você tinha observado.

A: {Surprised} Monotônico não quer dizer que os números só sobem?

B: {Calm} Isso mesmo. Tem a ver com o progresso pelo histórico do banco. Um saldo novo pode legitimamente ser menor.

A: {Curious} E o bounded staleness?

B: {Calm} Ele limita o frescor diretamente. As leituras podem atrasar no máximo cinco segundos, ou no máximo um certo número de versões. Dez versões podem ser uma fração de segundo num registro muito movimentado, ou um período longo num registro raramente atualizado. <short pause> E ele não impede o tempo de voltar para trás. Duas leituras podem ambas respeitar o limite de cinco segundos, e mesmo assim a segunda ser mais antiga.

A: {Upbeat} Onde isso aparece no design de um arquiteto?

B: {Calm, confident explanation with natural pauses} Nas escolhas por operação. Um contador público de popularidade pode tolerar divergência. Um editor de perfil precisa de read-your-writes. Um sistema de discussão pode precisar de ordenação causal. Uma tela de relatório pode aceitar bounded staleness. Uma decisão baseada numa atualização recém-concluída pode precisar de linearizability. <short pause> Os bancos expõem isso por meio de configurações de conta, opções de requisição, estado de sessão e APIs de transação, então defina explicitamente em vez de herdar um padrão.

A: {Serious, leaning in} Qual é a maior armadilha?

B: {Calm} Achar que operações individuais consistentes tornam um workflow seguro. Dois clientes leem que resta um assento e cada um reserva. Mesmo com leituras e escritas linearizáveis, as duas leituras podem acontecer antes de qualquer uma das escritas.

A: {Half laughing} Os dois ficam com o assento?

B: {Calm} <chuckles> Os dois acham que ficam. A correção é um update condicional atômico, que muda um registro só se ele ainda bater com o que quem chama espera, ou uma transação de verdade.

A: {Thoughtful} E a segunda armadilha?

B: {Calm} Uma garantia vale só até o componente mais fraco. Um cache pode devolver uma resposta antiga. Um índice de busca pode ficar atrasado em relação ao banco, mesmo quando o banco é fortemente consistente. <short pause> Rastreie cada requisição do cliente até o store e verifique cada hop.

<long pause>

A: {Warm, summarizing} Resumo rápido. Um modelo de consistência é um contrato sobre o que as leituras podem mostrar, e a replicação é quem o faz valer. As garantias são escolhidas por operação, em torno das consequências, não por produto. E uma garantia só vale se cada componente do caminho a mantiver. <short pause> Duas perguntas pra pensar. Num fluxo voltado ao usuário no seu próprio sistema, qual hop poderia enfraquecer silenciosamente a garantia que você acha que tem? E onde você assume que uma operação consistente protege um workflow de várias etapas?
