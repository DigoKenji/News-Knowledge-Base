---
type: Article Summary
title: 'FanOut e FanIn: duas formas de distribuição'
description: Fanout e fan-in moldam o trabalho distribuído, e limitar ramificações, esperas, retentativas e carga enfileirada mantém os sistemas dentro da capacidade.
resource: https://blog.bytebytego.com/p/fanout-and-fanin-two-shapes-of-distribution
tags:
- backend-systems
- distributed-system
- load-balancing-backpressure
- message-queue
- latency-throughput
- retry-storm
- idempotency
- availability-reliability
- fault-tolerance
- scalability
- observability
- batch-stream-processing
- replication-partitioning
- fanout-fan-in
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-30T06:47:00-03:00'
sources:
- resource: https://blog.bytebytego.com/p/fanout-and-fanin-two-shapes-of-distribution
  title: 'FanOut and FanIn: Two Shapes of Distribution'
  author: ByteByteGo
status: stable
source_url: https://blog.bytebytego.com/p/fanout-and-fanin-two-shapes-of-distribution
source: ByteByteGo
source_type: blog
published: '2026-12-17'
domain: backend-systems
concepts:
- distributed-system
- load-balancing-backpressure
- message-queue
- latency-throughput
- retry-storm
- idempotency
- availability-reliability
- fault-tolerance
- scalability
- observability
- batch-stream-processing
- replication-partitioning
- fanout-fan-in
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/446baf74172d815db513db219091ec03
lang: pt-br
translation_of: /notes/backend-systems/2026-12-30-fanout-and-fanin-two-shapes-of-distribution.md
---

## 🎯 Tese central
Antes de adicionar máquinas, reformule a forma como o trabalho se ramifica (fanout) e como converge (fan-in), porque essas duas formas multiplicam a carga, a latência e o risco de falha.

## 🧭 Por que o autor escreveu
Sistemas distribuídos costumam ser desenhados como componentes como serviços, bancos de dados, caches e filas. O artigo parte de outra pergunta: como o trabalho se move entre esses componentes, se uma unidade de trabalho se ramifica em muitas operações, e se muitos fluxos convergem para um único destino. Se a tese se sustenta, escalar significa primeiro limitar e reformular esse movimento, e não apenas adicionar servidores.

## Introdução
### Fanout
Fanout significa que o trabalho se espalha de uma origem para múltiplos destinos. Ele cobre duas intenções. Uma é a difusão (broadcasting): um evento ArticlePublished é recebido por um serviço de indexação, um serviço de notificação e um serviço de analytics, e cada um executa uma ação diferente sobre o mesmo evento. A outra é dividir uma carga de trabalho: 10K fotografias são divididas para que cada worker receba um subconjunto diferente. Um message broker costuma cuidar da distribuição, por exemplo um fanout exchange do RabbitMQ, que roteia uma mensagem para todas as filas vinculadas. Cada variação tem seu próprio custo. A difusão adiciona entregas conforme as assinaturas crescem, o particionamento adiciona agendamento e coordenação, e expandir uma requisição adiciona dependências e chamadas downstream.

### Fan-in
Fan-in significa que o trabalho vindo de múltiplas origens se reúne em um destino ou etapa de processamento compartilhada. O exemplo de dashboard do artigo torna o par concreto. Uma requisição de construção de dashboard dispara chamadas separadas para dados da conta, atividade recente e recomendações, o que é um fanout de requisição. Quando essas respostas voltam ao serviço que monta o dashboard, esse caminho de retorno é o fan-in. Muitas aplicações enviando jobs para uma única fila, ou muitos streams de log alimentando um mesmo pipeline de armazenamento, também são fan-in, mesmo quando cada job é tratado como uma entidade separada.

### Forma de uma carga de trabalho versus o caminho de um item
O artigo separa a forma de uma carga de trabalho inteira do caminho de um item. Um load balancer distribui muitas requisições entre servidores, escolhendo um servidor para cada requisição. Já uma única requisição que dispara cinco chamadas downstream cria cinco ramificações para essa requisição. Mantenha as duas visões em mente: um sistema pode parecer pouco carregado por requisição enquanto seu fanout agregado é muito grande.

## Como funciona o fanout
Padrões de fanout difundem informação ou dividem trabalho. O artigo ressalta que, embora fanout descreva um movimento de um-para-muitos, os destinos não precisam executar tarefas idênticas. Não se trata apenas de contar setas; o significado de cada ramificação importa. Cada consumidor executa uma ação diferente com base no mesmo evento, ou cada worker processa uma fatia diferente do mesmo job. Qualquer que seja a forma usada, o número de ramificações se torna o principal fator de custo.

## Como fanout e fan-in funcionam juntos
### Scatter-gather
Scatter-gather conecta as duas formas. Um componente distribui trabalho para vários receptores (a etapa de scatter, que é fanout), depois combina as respostas deles (a etapa de gather, que é fan-in). A operação completa contém, portanto, as duas formas. O exemplo do artigo é um índice de busca dividido em três shards. Um coordenador envia a consulta para os três, cada shard busca em seus próprios documentos e devolve candidatos, e o coordenador mescla e ranqueia tudo em uma única resposta.

### Contrato explícito de resultado
O coordenador decide o que conta como conclusão. Uma busca que promete cobertura total precisa cobrir todo shard relevante, enquanto uma página de comparação de produtos pode retornar as ofertas recebidas antes de um prazo e informar que alguns fornecedores não responderam. A ausência muda o significado de um resultado: um shard de busca ausente não significa que seus documentos não tenham correspondências, e um timeout de fornecedor não significa que o fornecedor não tem disponibilidade. Por isso, o processo de coleta precisa de um contrato de resultado que declare quais entradas são obrigatórias, quais podem ser omitidas e como a incompletude é representada. A difusão simples de eventos não precisa desse caminho de retorno, porque o publicador de ArticlePublished talvez nunca reúna os resultados da indexação, das notificações e da analytics.

> ❌ **Antipadrão — tratar ramificações ausentes como resultados vazios:** retornar uma resposta combinada que omite silenciosamente um shard ou um fornecedor com timeout e a apresenta como completa. **Por que as pessoas fazem isso:** (não indicado pelo autor) a resposta parece normal, então a lacuna passa despercebida. **Consequência:** o usuário vê "nenhuma correspondência" ou "nenhuma disponibilidade" quando a verdade é "desconhecido". **Correção:** defina entradas obrigatórias e opcionais no contrato e marque resultados parciais como parciais.

## Como o fanout multiplica o trabalho
### Execução paralela e carga no backend
Execução paralela pode reduzir o tempo decorrido, mas não reduz o trabalho que precisa ser feito. O exemplo do artigo é uma API que recebe 1K requisições por segundo, em que cada requisição dispara 20 chamadas downstream. Essa camada gera aproximadamente 20K chamadas por segundo antes das retentativas. Um pequeno aumento de ramificações por requisição pode, portanto, causar um grande aumento no tráfego do backend.

> ❌ **Antipadrão — adicionar ramificações sem contá-las:** aumentar o número de chamadas que uma requisição faz, sem verificar a taxa multiplicada. **Por que as pessoas fazem isso:** (não indicado pelo autor) cada chamada adicionada parece pequena quando considerada isoladamente. **Consequência:** o tráfego do backend cresce pelo produto entre a taxa de requisições e as ramificações, muito além da mudança que foi revisada. **Correção:** acompanhe ramificações por requisição e chamadas downstream ativas como sinais de primeira classe.

### Esperar pela ramificação obrigatória mais lenta
Esperar pela saída adiciona um segundo custo. Suponha três chamadas independentes que levam 40, 80 e 300 milissegundos. Executadas em sequência, levam cerca de 420 milissegundos. Disparadas juntas e todas obrigatórias, levam cerca de 300 milissegundos. O paralelismo ajuda, mas a ramificação obrigatória mais lenta ainda controla o tempo total de conclusão.

### Latência de cauda
À medida que o número de ramificações obrigatórias cresce, há mais chances de encontrar uma resposta incomumente lenta. Essas respostas lentas ocasionais formam a latência de cauda (tail latency) de um serviço. Atrasos que parecem raros em componentes individuais tornam-se muito mais significativos quando uma requisição grande depende de muitos deles.

> 🔎 Contexto adicional: A latência de cauda costuma ser descrita com percentis como p99, ou seja, a latência que 99% das requisições conseguem superar. Esta é uma definição padrão, não um dado do artigo.

### Ramificações obrigatórias versus intercambiáveis
As falhas se comportam de maneira muito diferente quando todas as ramificações são obrigatórias. O exemplo do artigo são 50 chamadas que, cada uma, têm sucesso independente em 99% das vezes. A chance de todas as 50 terem sucesso é de apenas cerca de 60%.

> 🔎 Contexto adicional: 0.99 elevado à 50ª potência é cerca de 0.605, de onde vem o "cerca de 60%" do artigo.

Fanout nem sempre reduz a confiabilidade, porém. Quando você chama réplicas independentes e aceita uma resposta válida, a chance de sucesso melhora. O resultado depende de cada ramificação ser uma parte obrigatória da resposta ou uma alternativa intercambiável.

### Retentativas multiplicam o trabalho
No padrão de fanout, as retentativas podem amplificar o trabalho. Se uma ramificação falha e a aplicação repete a operação inteira, ela pode repetir muitas chamadas bem-sucedidas também. Quando uma sobrecarga causou a falha original, esse tráfego extra pode dificultar muito a recuperação. A seção termina com uma frase inacabada que começa com "Amazon's". A página de origem corta a frase, então esta nota não a completa.

> ❌ **Antipadrão — repetir a operação inteira após falhar uma ramificação:** refazer toda a operação com fanout quando apenas uma ramificação falhou. **Por que as pessoas fazem isso:** (não indicado pelo autor) é o wrapper de retentativa mais simples de escrever em torno de uma operação com múltiplas chamadas. **Consequência:** chamadas bem-sucedidas são repetidas, aumentando a carga justamente quando uma dependência sobrecarregada tenta se recuperar. **Correção:** repita apenas a ramificação que falhou, dentro de um orçamento, como descrito na seção de controle.

## Como funciona o fan-in
### Agregação
O fan-in se torna agregação quando as entradas precisam ser combinadas em um resultado significativo. A convergência, em geral, inclui qualquer fluxo de trabalho que chega a um mesmo lugar. Um sistema de monitoramento pode combinar várias medições em um total regional, e um job de relatórios pode combinar resumos de várias partições de dados em um único pacote.

### As três decisões do agregador
Um agregador precisa decidir três coisas: como identificar entradas relacionadas, quando já chegou entrada suficiente e como combiná-las. O exemplo do artigo é um relatório dividido em dez tarefas. Cada resultado carrega um ID de relatório compartilhado e um ID de tarefa distinto. O ID do relatório agrupa os resultados, o ID da tarefa identifica qual contribuição chegou, a conclusão exige dez resultados de tarefas distintas e bem-sucedidas, e a regra de combinação monta o relatório. Os resultados podem chegar em qualquer ordem; então, se o relatório precisar preservar a ordem das tarefas, use as posições das tarefas em vez da ordem de chegada.

> ❌ **Antipadrão — depender da ordem de chegada:** montar o relatório na ordem em que os resultados chegam. **Por que as pessoas fazem isso:** (não indicado pelo autor) não exige nenhuma contabilidade extra. **Consequência:** a ordem do relatório depende do tempo e pode mudar entre execuções. **Correção:** posicione cada resultado pela posição da sua tarefa.

### Detecção de duplicatas
Dez mensagens não são necessariamente dez resultados distintos. Um worker pode concluir sua tarefa, perder a confirmação (acknowledgement) e enviar o resultado de novo. Se as entregas forem contadas sem reconhecer duplicatas, um relatório incompleto pode parecer completo. Dependendo da operação, a detecção de duplicatas é obrigatória.

> ❌ **Antipadrão — contar entregas em vez de resultados distintos:** incrementar um contador a cada mensagem recebida. **Por que as pessoas fazem isso:** (não indicado pelo autor) em operação normal, entregas e resultados coincidem, então o atalho parece funcionar. **Consequência:** um único resultado reentregue faz um relatório incompleto parecer finalizado. **Correção:** identifique cada contribuição pelo ID da tarefa e conte IDs de tarefas distintas e bem-sucedidas.

### Fluxos contínuos e janelas
Fluxos contínuos trazem um problema de conclusão diferente, porque as entradas podem nunca parar. Um sistema de monitoramento não pode esperar por todas as medições que ainda vai receber, então pode trabalhar com janelas de um minuto. Mesmo assim, o event time e o arrival time podem ser diferentes. O sistema precisa decidir, sob uma política definida, se atualiza a janela anterior, se encaminha a medição atrasada para outro lugar ou se a descarta.

> 🔎 Contexto adicional: Event time é o momento em que a medição aconteceu, e arrival time é o momento em que o sistema a recebeu. Uma janela agrupa um stream em intervalos de tempo fixos, para que a completude possa ser avaliada por intervalo.

### Estado da agregação
A agregação também cria um tipo diferente de estado. O sistema precisa lembrar resultados parciais, IDs de tarefas recebidas e totais acumulados. Precisa de um jeito de recuperar esse estado após uma falha e de remover, eventualmente, grupos abandonados. Caso contrário, uma única entrada permanentemente ausente pode deixar o estado de agregação inacabado acumulando indefinidamente.

## Como o fan-in lida com a carga
### Taxa de chegada combinada
O fan-in pode concentrar carga mesmo quando todo produtor se comporta como esperado. O exemplo do artigo tem 200 dispositivos, cada um enviando 60 medições por segundo, que juntos produzem 12K medições por segundo. Se o pipeline receptor só consegue processar 10K por segundo de forma sustentável, seu backlog cresce 2,000 a cada segundo. Com essas taxas constantes e nada descartado, um minuto acrescenta 120K medições em espera. O problema vem da taxa de chegada combinada.

### Filas compram tempo
Uma fila absorve rajadas temporárias. Os produtores continuam enviando enquanto os consumidores processam em um ritmo controlado, que é o propósito do padrão de load leveling baseado em filas. Porém, o buffer não consegue compensar indefinidamente quando as chegadas são muito mais rápidas que a capacidade de processamento. Em algum momento é preciso aumentar a capacidade, reduzir o trabalho que entra, ou aceitar rejeição ou perda, conforme os requisitos da aplicação.

> ❌ **Antipadrão — tratar a fila como capacidade ilimitada:** deixar o backlog crescer enquanto as chegadas superam o processamento. **Por que as pessoas fazem isso:** (não indicado pelo autor) uma fila crescendo não gera erro imediato. **Consequência:** o backlog continua aumentando, como mostra o exemplo de 2,000 por segundo. **Correção:** compare as taxas de chegada e de processamento e decida antecipadamente como adicionar capacidade, reduzir a entrada ou rejeitar trabalho.

### Idade da fila, não só o tamanho
O tamanho da fila mostra apenas parte do quadro. A idade do item mais antigo em espera informa o quanto o trabalho já está atrasado. Uma fila com notificações antigas pode ser um problema sério para o usuário, mesmo quando há muito armazenamento disponível. Um job lento também pode atrasar trabalhos não relacionados quando uma fila compartilhada alimenta uma capacidade limitada. Filas ou pools de workers separados para diferentes classes de carga podem ajudar, embora adicionem decisões de agendamento.

### Limites do receptor
O serviço receptor pode ser limitado por CPU para processamento, memória para resultados parciais, banda de rede, throughput de armazenamento ou contenção em um registro compartilhado. Adicionar workers ajuda apenas quando o recurso restrito pode se beneficiar disso.

> ❌ **Antipadrão — adicionar workers ao gargalo errado:** escalar consumidores quando o limite real é um registro compartilhado ou o throughput de armazenamento. **Por que as pessoas fazem isso:** (não indicado pelo autor) mais workers é a primeira resposta mais comum a um backlog. **Consequência:** os workers extras formam fila atrás da mesma restrição e não aumentam o throughput. **Correção:** identifique qual recurso está saturado antes de escalar.

### Hot keys
O fan-in também pode produzir carga desigual. Se os eventos são particionados por ID de cliente, um cliente excepcionalmente ativo pode sobrecarregar sua partição enquanto as outras permanecem pouco usadas. Isso é uma hot key. Um cluster grande pode, portanto, conter um ponto de convergência pequeno e sobrecarregado.

## Como controlar a quantidade de trabalho
Depois que as formas ficam visíveis, coloque limites onde o trabalho se ramifica e onde ele converge. O objetivo é manter o trabalho fluindo dentro da capacidade disponível.

### Concorrência limitada
Uma requisição com 1K subtarefas não precisa disparar todas as 1K chamadas de uma vez. Um pool de workers pode executar um número limitado por vez. Isso pode aumentar o tempo de conclusão daquela requisição, mas reduz a pressão imediata sobre recursos compartilhados. Limites também são necessários entre requisições: se cada uma de 1K requisições concorrentes disparar 20 chamadas a mais, o sistema ainda permite 20,000 chamadas.

> ❌ **Antipadrão — limitar a concorrência apenas dentro de uma requisição:** cada requisição é limitada, mas o total não é. **Por que as pessoas fazem isso:** (não indicado pelo autor) limites por requisição são locais ao código que está sendo escrito. **Consequência:** 1K requisições concorrentes com 20 chamadas cada ainda produzem 20,000 chamadas. **Correção:** adicione também um limite compartilhado entre requisições.

### Orçamento de prazo
Dê à operação inteira um prazo. Se o chamador tem 500 milissegundos e a preparação consome 100, o trabalho downstream precisa caber nos 400 milissegundos restantes, incluindo o tempo necessário para combinar e devolver os resultados.

> ❌ **Antipadrão — um timeout novo em cada chamada aninhada:** dar a cada chamada aninhada seus 500 milissegundos completos. **Por que as pessoas fazem isso:** (não indicado pelo autor) o timeout de cada chamada é definido isoladamente. **Consequência:** as chamadas aninhadas, somadas, estouram o orçamento da requisição original. **Correção:** repasse o prazo restante, para que cada chamada herde o que sobrou.

### Cancelamento
Quando a requisição expira, as atividades downstream devem receber cancelamento onde houver suporte, e devem parar o trabalho que não é mais útil.

### Retentativas com orçamento e jitter
Repita apenas operações falhas elegíveis, dentro do prazo restante. Limite o número de tentativas e aumente a espera entre elas. Jitter, uma variação aleatória somada à espera, ajuda a evitar que clientes repitam juntos. Se a operação tem efeitos colaterais, também é preciso uma forma de evitar repetir esses efeitos.

> 🔎 Contexto adicional: Idempotência significa que repetir uma operação tem o mesmo efeito que executá-la uma única vez. É a forma usual de tornar seguras as retentativas de operações com efeitos colaterais.

### Backpressure
Backpressure significa que uma etapa mais lenta influencia a velocidade com que uma etapa anterior fornece trabalho. Um consumidor pode pedir lotes menores ou aceitar menos operações concorrentes.

### Isolamento e degradação explícita
Filas de consumidores ou pools de conexão separados podem impedir que uma tarefa de analytics com dificuldades consuma a capacidade de que as notificações precisam. Esse isolamento tem limites quando as ramificações ainda compartilham um broker, um banco de dados ou uma rede.

### Resultados opcionais
Para requisições voltadas ao usuário, identifique antecipadamente os resultados opcionais e trate-os de acordo. Uma página pode omitir recomendações e ainda mostrar seu conteúdo essencial.

## Conclusão
### Reformule o trabalho antes de adicionar máquinas
Reformular o padrão de trabalho vem antes de adicionar máquinas. Aumentar capacidade pode ajudar, mas às vezes a melhoria melhor é mudar quanto o trabalho se ramifica ou converge.

### Reduza o fanout roteando com precisão
O fanout desnecessário pode ser reduzido roteando com mais precisão. Uma consulta que contém um ID de cliente identificando uma partição de dados deve acionar essa partição, em vez de fazer broadcast para todos os shards. Filtrar assinaturas de eventos irrelevantes evita entregas que os destinatários descartariam imediatamente.

### Particione o fan-in
O fan-in pode ser particionado atribuindo clientes, relatórios ou dispositivos diferentes a agregadores diferentes, de modo que cada agregador trate um subconjunto do estado. Isso funciona quando esses grupos podem progredir de forma independente. O esquema de particionamento ainda precisa considerar hot keys e quaisquer requisitos de ordenação.

### Agregue em estágios
Em vez de enviar cada medição bruta para um serviço central, coletores locais podem enviar totais parciais para agregadores regionais, que então enviam os totais regionais adiante. Isso reduz o tráfego e o processamento no ponto final de convergência. A figura "Aggregate in stages" do artigo mostra dispositivos -> local -> regional -> global, com cada estágio passando (sum, n).

### Resultados parciais precisam carregar informação suficiente
Resultados parciais precisam preservar informação suficiente para uma resposta final correta. Contagens e somas se combinam naturalmente. Para uma média, cada coletor envia uma soma e uma contagem, e a etapa final soma-as e divide a soma combinada pela contagem combinada. O exemplo do artigo: o grupo A tem 2 itens com média 10, e o grupo B tem 8 itens com média 20. A média das duas médias dá 15, o que está errado. Somar e contar dá (20+160)/10 = 18, o que está certo.

> ❌ **Antipadrão — calcular a média de médias locais:** tirar a média das médias de cada grupo. **Por que as pessoas fazem isso:** (não indicado pelo autor) a média de cada grupo já está disponível, então tirar a média delas parece um passo final gratuito. **Consequência:** quando os grupos têm tamanhos diferentes, o resultado geralmente está errado, como mostra o exemplo de 15 versus 18. **Correção:** envie soma e contagem de cada etapa e divida somente no final.

### Meça o padrão
As medições precisam corresponder ao padrão. Para fanout, os sinais úteis são ramificações por requisição, chamadas downstream ativas, tentativas de retentativa e ramificações obrigatórias lentas. Para fan-in, os sinais úteis são taxa de chegada, taxa de processamento, idade do item mais antigo, estado de agregação não concluído e carga por partição.

## 🧠 Modelos mentais
### Forma da carga versus caminho de um item
**O modelo:** Avalie um sistema por duas visões ao mesmo tempo: a forma agregada do trabalho (muitas requisições distribuídas entre servidores) e o caminho de um item (uma requisição que cria cinco ramificações).
**Como aplicar:** Meça ramificações por requisição, além de requisições por segundo, porque um pequeno fanout por requisição se multiplica por toda a carga.

### A ramificação obrigatória mais lenta define a latência
**O modelo:** Quando todas as ramificações são obrigatórias, o tempo de conclusão é igual ao da ramificação mais lenta, não ao da média.
**Como aplicar:** Pergunte quais ramificações são realmente obrigatórias. Torne as opcionais não bloqueantes e observe a latência de cauda das obrigatórias.

### Peças obrigatórias versus alternativas intercambiáveis
**O modelo:** A matemática de falhas depende do papel de cada ramificação. Ramificações obrigatórias acumulam falhas, enquanto réplicas independentes em que basta uma resposta válida melhoram as chances de sucesso.
**Como aplicar:** Antes de fazer fanout, classifique cada ramificação como obrigatória ou intercambiável, e só então estime a probabilidade de sucesso.

### Carregue somas e contagens entre etapas
**O modelo:** Resultados parciais só se combinam corretamente quando carregam o estado de que a etapa final precisa, como somas e contagens. Médias de médias não se combinam corretamente.
**Como aplicar:** Passe soma e contagem de cada etapa, e divida apenas na etapa final.

## 🔑 Principais conclusões
- Fanout multiplica o tráfego do backend: 1K requisições por segundo com 20 chamadas downstream cada significam cerca de 20K chamadas por segundo antes das retentativas.
- Chamadas paralelas reduzem o tempo decorrido, mas não o trabalho total, e a ramificação obrigatória mais lenta define o tempo de conclusão: cerca de 300 milissegundos em vez de 420 no exemplo.
- Cinquenta chamadas obrigatórias que têm sucesso 99% das vezes cada uma só têm sucesso juntas cerca de 60% das vezes, enquanto réplicas intercambiáveis podem aumentar a chance de sucesso.
- O fan-in precisa de um contrato de resultado: identificar entradas relacionadas, decidir quando já chegou o suficiente, combiná-las e detectar duplicatas.
- Filas só absorvem rajadas temporárias; 200 dispositivos enviando 60 medições por segundo para um pipeline de 10K por segundo fazem o backlog crescer 2,000 a cada segundo.
- Limite a concorrência e os prazos em toda a requisição, não por chamada, e retente apenas ramificações que falharam, dentro de um orçamento, com jitter.
- Particione o fan-in ou agregue em estágios, e garanta que resultados parciais carreguem somas e contagens, não médias.

## 🏛️ Para o Kenji
_Esta é uma interpretação, não do autor._ Na revisão de um arquiteto Staff, o artigo oferece uma lente para qualquer desenho em que uma requisição chama muitos serviços ou muitos produtores alimentam um mesmo consumidor: encontre os pontos de ramificação e de convergência, depois pergunte o que o contrato de resultado diz quando uma ramificação está ausente. Uma pergunta que ele levanta para o seu trabalho de governança de arquitetura: quando um time adiciona fanout ou agregação a um caminho crítico, qual garantia de completude o negócio aceita, e quem toma essa decisão?

## 📚 Plano de leitura
### Do artigo
- O texto do artigo não cita links. Ele menciona o fanout exchange do RabbitMQ e o padrão de load leveling baseado em filas sem dar URLs.
### Para aprofundar
- Load leveling baseado em filas: o padrão em que o artigo se apoia para absorver rajadas; veja como ele troca latência por processamento mais suave.
- Fanout exchange do RabbitMQ: o mecanismo concreto do broker para enviar uma mensagem a todas as filas vinculadas.
- Latência de cauda: por que respostas lentas raras passam a dominar quando uma requisição depende de muitos componentes.
- Orçamentos de retentativa e jitter: como limitar retentativas dentro de um prazo sem ondas de retentativa sincronizadas.
- Hot keys em sistemas particionados: como uma chave de partição muito ativa pode sobrecarregar um cluster grande.

## 🔗 Conceitos
- [Sistema distribuído](/pt-br/concepts/backend-systems/distributed-system.md)
- [Balanceamento de carga e backpressure](/pt-br/concepts/backend-systems/load-balancing-backpressure.md)
- [Fila de mensagens e mensageria assíncrona](/pt-br/concepts/backend-systems/message-queue.md)
- [Latência, throughput e latência de cauda](/pt-br/concepts/backend-systems/latency-throughput.md)
- [Retry storm](/pt-br/concepts/backend-systems/retry-storm.md)
- [Idempotência](/pt-br/concepts/backend-systems/idempotency.md)
- [Disponibilidade e confiabilidade](/pt-br/concepts/backend-systems/availability-reliability.md)
- [Tolerância a falhas e redundância](/pt-br/concepts/backend-systems/fault-tolerance.md)
- [Escalabilidade (vertical e horizontal)](/pt-br/concepts/backend-systems/scalability.md)
- [Observabilidade (logs, métricas, traces)](/pt-br/concepts/cloud-infra/observability.md)
- [Processamento em lote vs. stream](/pt-br/concepts/data/batch-stream-processing.md)
- [Replicação e particionamento (sharding)](/pt-br/concepts/backend-systems/replication-partitioning.md)
- [Fan-out e fan-in](/pt-br/concepts/backend-systems/fanout-fan-in.md)
