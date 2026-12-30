---
type: Narration
title: 'FanOut e FanIn: Duas Formas de Distribuição'
description: 'Episódio de áudio (cerca de 7 minutos) sobre a nota "FanOut and FanIn: Two Shapes of Distribution".'
narrates: /notes/backend-systems/2026-12-30-fanout-and-fanin-two-shapes-of-distribution.md
lang: pt-br
order: 3
est_minutes: 7
style: dialogue
notion_url: https://app.notion.com/p/446baf74172d815db513db219091ec03
translation_of: /audio/backend-systems/2026-12-30-fanout-and-fanin-two-shapes-of-distribution.md
---
A: {Upbeat, curious, leaning in} Hoje o episódio é "FanOut and FanIn: Two Shapes of Distribution", do ByteByteGo, publicado em dezessete de dezembro. Por que um arquiteto deveria se importar? <short pause> Porque a maioria dos conselhos de escalabilidade ignora as setas entre as caixas.

B: {Calm, confident explanation with natural pauses} Isso. Diagramas de arquitetura mostram serviços, bancos de dados, caches e filas. Esse artigo pergunta como o trabalho se move entre eles. Uma requisição se ramifica em muitas operações? Muitos fluxos convergem para um único destino?

A: {Curious, a little skeptical} Então as setas importam mais que as caixas?

B: {Calm, confident} É a ideia central. |Uhum.| Antes de adicionar máquinas, você precisa reformatar como o trabalho se ramifica, que é o fanout, e como ele converge, que é o fan-in. Essas duas formas multiplicam carga, latência e risco de falha.

A: {Thoughtful} Então escalar começa pela forma do trabalho. <short pause> Colocar mais servidores vem depois.

B: {Warm, nodding} Exatamente.

A: {Upbeat, leaning in} Bora começar pelo fanout.

B: {Calm, explaining} Fanout é quando o trabalho se espalha de uma origem para vários destinos. Ele serve a duas intenções. Uma é o broadcasting. Um evento de artigo publicado chega a um serviço de indexação, a um serviço de notificação e a um serviço de analytics, e cada um faz algo diferente com ele.

A: {Quick, interested} E a outra intenção?

B: {Calm} Dividir uma carga de trabalho. Dez mil fotos são separadas para que cada worker receba um subconjunto diferente. Um parêntese rápido: um message broker costuma cuidar da distribuição. O RabbitMQ, por exemplo, tem um fanout exchange que roteia uma mensagem para todas as filas vinculadas.

A: {Thinking aloud} E o fan-in é o contrário?

B: {Calm, explaining} Isso. Muitas origens se encontram em um único destino. O exemplo do dashboard do artigo mostra as duas coisas. Montar um dashboard dispara chamadas para os detalhes da conta, a atividade recente e as recomendações. Isso é fanout. Quando as respostas voltam, isso é fan-in.

A: {Surprised, half laughing} Então um carregamento de página usa as duas formas?

B: {Amused} Exatamente. <short pause> Juntando as duas, você tem o scatter-gather. Um parêntese rápido: um componente espalha o trabalho para vários receptores e depois reúne as respostas deles. O exemplo da nota é um índice de busca dividido em três shards. O coordenador envia a consulta para os três, depois mescla e ranqueia os candidatos.

A: {Curious} Onde isso começa a ficar complicado?

B: {Explaining} Nos ramos que faltam. Uma busca que promete cobertura total precisa cobrir todos os shards. Um shard ausente não significa que não há resultados, e um provedor que estourou o timeout não significa que não há disponibilidade. Então a etapa de reunião precisa de um contrato de resultado, dizendo o que é obrigatório, o que é opcional e como os resultados parciais são marcados.

A: {Concerned} Ou seja, "vazio" e "desconhecido" parecem iguais, a não ser que alguém projete para a diferença.

B: {Firm} Certo. |Yeah.| Broadcasting puro não precisa desse caminho de volta, porém. O publicador de um evento de artigo publicado talvez nunca colete os resultados.

A: {Curious} Execução em paralelo ajuda?

B: {Calm} Ela reduz o tempo decorrido, não o trabalho total. Imagina uma API que recebe mil requisições por segundo, e cada requisição dispara vinte chamadas downstream. Essa camada vê uns vinte mil chamadas por segundo antes dos retries. Pequenos aumentos por requisição se multiplicam por toda a carga.

A: {Genuinely surprised} Vinte mil a partir de mil? <gasp>

B: {Calm} Pois é. |Hum.| Esperar é o segundo custo. Três chamadas independentes levam quarenta, oitenta e trezentos milissegundos. Executadas em sequência, dá uns quatrocentos e vinte. Executadas juntas, todas obrigatórias, uns trezentos. O ramo obrigatório mais lento define o tempo de conclusão.

A: {Thoughtful} E mais ramos obrigatórios significa mais chances de bater numa resposta lenta.

B: {Explaining} Isso, é a tail latency. Um parêntese rápido: ela costuma ser descrita com percentis, como o p99, a latência que noventa e nove por cento das requisições ficam abaixo.

A: {Skeptical} Fanout sempre prejudica a confiabilidade?

B: {Calm} Não. Se cinquenta chamadas obrigatórias têm cada uma noventa e nove por cento de sucesso, as cinquenta dão certo só uns sessenta por cento das vezes. Mas se você chama réplicas independentes e aceita uma resposta válida, suas chances melhoram. Depende de cada ramo ser obrigatório ou intercambiável.

A: {Quick, pointed} E os retries?

B: {Explaining} Repetir a operação inteira espalhada também repete as chamadas que já deram certo. Se uma sobrecarga causou a falha, esse tráfego extra torna a recuperação mais difícil. Refaça só o ramo que falhou, dentro de um orçamento, com jitter, que é uma variação aleatória na espera para que os clientes não façam retry todos juntos.

A: {Upbeat} Agora o lado da convergência.

B: {Calm, explaining} O fan-in vira agregação quando as entradas se combinam em um único resultado. O exemplo do artigo é um relatório dividido em dez tarefas. Cada resultado traz um ID de relatório compartilhado e o seu próprio ID de tarefa. O agregador agrupa por relatório, conta as tarefas distintas com sucesso e só monta o relatório ao chegar em dez.

A: {Quick} Por que distintas? <short pause>

B: {Explaining} Um worker pode terminar, perder o acknowledgement e enviar o resultado de novo. |Ah.| Se você conta entregas, uma duplicata faz um relatório incompleto parecer completo. Indexe cada contribuição pelo ID da tarefa. E como os resultados chegam em qualquer ordem, coloque-os pela posição da tarefa, não pela ordem de chegada.

A: {Amused} Então o bug só aparece quando a rede se comporta mal. <chuckles>

B: {Dry} Que é exatamente quando você menos quer surpresas.

A: {Curious} E os streams infinitos, em que as entradas nunca param?

B: {Calm} Aí você não pode esperar tudo, então usa windows, intervalos de tempo fixos. Um parêntese rápido: event time é quando a medição aconteceu, e arrival time é quando o sistema a recebeu. Uma medição atrasada precisa de uma política. Atualize a janela anterior, roteie para outro lugar ou descarte. O agregador também guarda totais parciais e IDs de tarefas, que precisam sobreviver a uma queda e ser limpos quando abandonados.

A: {Concerned} E uma fila absorve o pico, né?

B: {Firm} Temporariamente. Pega duzentos dispositivos, cada um enviando sessenta medições por segundo. São doze mil por segundo. Se o pipeline processa dez mil, o backlog cresce duas mil a cada segundo. Em um minuto, são cento e vinte mil medições esperando.

A: {Serious} Então decida cedo: adiciona capacidade, reduz a entrada ou rejeita trabalho.

B: {Calm} Isso. Acompanhe a idade da fila, não só o tamanho. O item mais antigo esperando mostra o quanto o trabalho está atrasado. Também fique de olho nas hot keys. Um cliente muito ativo pode sobrecarregar a sua partição enquanto o resto do cluster fica ocioso. E mais workers só ajudam se não ficarem presos atrás de um registro compartilhado ou de um limite de storage.

A: {Upbeat} Onde isso aparece nos sistemas que um arquiteto desenha?

B: {Calm, explaining} Em qualquer lugar em que uma requisição chama muitos serviços. Uma consulta com um ID de cliente deveria cair em uma partição, não em todos os shards. Filtre as assinaturas de eventos para que ninguém receba mensagens que descartaria. Para métricas, coletores locais podem enviar totais parciais para agregadores regionais, e depois para um global.

A: {Thoughtful} Totais parciais. Mas e as médias?

B: {Explaining} Essa é a armadilha. O grupo um tem dois itens com média dez. O grupo dois tem oito itens com média vinte. Média das médias dá quinze, e está errado. Mande somas e contagens, e você chega a dezoito. Divida só no final.

A: {Serious} O que devemos observar com mais atenção?

B: {Firm} Limites por requisição que ignoram o total. Mil requisições concorrentes, cada uma fazendo vinte chamadas, ainda são vinte mil chamadas. Limite a concorrência entre requisições, não só dentro de uma. <short pause> E não dê a cada chamada aninhada um timeout novo de quinhentos milissegundos. Repasse o deadline restante.

A: {Quick, reacting} Então cada chamada parece ok, e o total estoura.

B: {Calm} Isso. |Certo.| E retries só são seguros quando a operação é idempotente, o que significa que repeti-la tem o mesmo efeito de executá-la uma vez.

A: {Calm, reflective} <long pause> Resumindo rapidinho. Fanout multiplica chamadas, e fan-in concentra carga. Limite as duas, defina o que significa um resultado completo e carregue somas e contagens entre as etapas. Essas formas, mais que a quantidade de servidores, decidem se um sistema fica dentro da capacidade. Duas perguntas pra você, Kenji, sem respostas da nossa parte. <short pause> Primeira: no seu design atual, onde uma requisição se espalha para o maior número de chamadas? Segunda: quando o seu time agrega resultados, ele conta tarefas distintas ou entregas brutas?
