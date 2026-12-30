---
type: Article Summary
title: Como um serviço compartilhado de dados de merchant pode degradar com elegância
description: Um serviço de leitura compartilhado só degrada com elegância quando cada fallback do cache é limitado, os chamadores são isolados pelo impacto no negócio e os dados obsoletos têm limite de validade.
resource: https://engineering.grab.com/shared-merchant-data-service
tags:
- backend-systems
- cascading-failure
- retry-storm
- circuit-breaker
- admission-control
- load-shedding
- caching
- latency-throughput
- fault-tolerance
- rate-limiting
- bulkhead
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-30T06:47:00-03:00'
sources:
- resource: https://engineering.grab.com/shared-merchant-data-service
  title: How a shared merchant data service can degrade gracefully
  author: Kang Huang
- resource: https://www.infoq.com/news/2026/12/grab-merchant-data-resilience
  title: Grab Redesigns Shared Merchant Data Service to Contain Cascading Failures
  author: Leela Kumili (InfoQ)
status: stable
source_url: https://engineering.grab.com/shared-merchant-data-service
source: Grab Engineering
source_type: blog
published: '2026-11-18'
domain: backend-systems
concepts:
- cascading-failure
- retry-storm
- circuit-breaker
- admission-control
- load-shedding
- caching
- latency-throughput
- fault-tolerance
- rate-limiting
- bulkhead
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/446baf74172d8114b610d36a14880b29
lang: pt-br
translation_of: /notes/backend-systems/2026-12-30-how-a-shared-merchant-data-service-can-degrade-gracefully.md
---

## 🎯 Tese central
Um serviço de leitura compartilhado só degrada com elegância quando cada fallback para uma dependência compartilhada é limitado, os chamadores são isolados pelo impacto no negócio e os dados obsoletos só são servidos dentro de uma janela de frescor explícita.

## 🧭 Por que o autor escreveu
O merchant data service (MDS) sofreu um problema localizado de cache que se espalhou até a exaustão do banco de dados e a queda de disponibilidade. O gatilho foi pequeno; o dano veio de cada camada repassando mais trabalho para a camada seguinte. Se a tese estiver certa, a correção não é apenas um cache melhor, mas limites explícitos para o que cada camada faz quando o cache falha.

## Introdução
A introdução define o que está em jogo. As leituras do cache começaram a dar timeout, as requisições de fallback aumentaram a pressão sobre o banco de dados e a disponibilidade caiu. O gatilho foi localizado, e o impacto maior veio da forma como cada camada reagiu. A lição central é que um fallback não é uma rede de segurança a menos que o trabalho que ele gera seja limitado.

### Amplificação por fallback
Um fallback é um segundo caminho que assume quando o primeiro falha. Se o fallback não tem orçamento, sua carga é ilimitada e recai sobre o que estiver atrás dele, de modo que a falha cresce em vez de ser contida. O enquadramento do artigo é que a mesma falha local pode permanecer pequena ou virar um problema de sistema inteiro, dependendo de cada camada limitar ou não o trabalho que encaminha. Trate cada fallback como uma fonte de carga que precisa de limite próprio.

## O merchant data service e seu cache
O MDS é um serviço de leitura compartilhado para informações de merchants. Aplicações clientes fazem perguntas como "Esta loja está aberta?", "Este merchant aceita pedidos manualmente?" e "Quais são as configurações deste merchant?". Ele atende muitos fluxos de produto e operação e lida com tráfego de alto volume e predominantemente de leitura. Os dados de merchant mudam com menos frequência do que são lidos, então o MDS usa um design cache-aside.

> 🖼️ **Figura (descrita):** Figura 1 (o design ANTES da correção): seis chamadores (serviços de pedidos, caixa, parceiros, anúncios, operação e jobs em lote) compartilham um circuit breaker, um pool de conexões Redis e um pool de conexões com o banco de dados.

Em operação normal, isso funciona bem. O banco de dados vê apenas os misses de cache, que são uma pequena fração do tráfego. O design depende de uma premissa raramente escrita: falhas de cache só parecem misses de cache de vez em quando. Sem bulkheads, o serviço é como um navio sem compartimentos estanques, em que uma pequena avaria no casco (uma falha menor de cache) inunda todos os compartimentos e afunda a embarcação sob uma carga no banco de dados para a qual ela nunca foi construída.

### Design cache-aside
> 🔎 Contexto adicionado: No cache-aside, a aplicação consulta o cache primeiro, lê o banco de dados apenas em caso de miss e grava o resultado de volta no cache. Assim, o banco de dados vê apenas a parcela do tráfego que o cache não atende.

Cache-aside serve bem a dados lidos com frequência e alterados raramente, como as configurações de merchant. O cache é preenchido pela aplicação, e não pelo banco de dados, então a aplicação decide o que é armazenado em cache e por quanto tempo. O benefício é a baixa carga no banco de dados em operação normal. O custo é que a aplicação precisa tratar sozinha uma falha de cache, algo que, segundo o artigo, não foi planejado.

### A premissa oculta: falhas de cache parecem misses
O design trata uma falha de cache e um miss de cache do mesmo modo. Isso só é seguro enquanto as falhas forem raras e breves. Quando o Redis fica lento ou retorna erros, toda leitura cai no banco de dados, que foi dimensionado para uma taxa baixa de misses, e não para todas as leituras. O artigo aponta três lacunas decorrentes disso mais adiante, e a primeira é que erros de cache seguiam o mesmo caminho dos misses normais.

> ❌ **Antipadrão — Tratar erros de cache como misses comuns:** uma leitura de cache com timeout ou falha segue o mesmo caminho de um miss normal, então uma indisponibilidade do cache vira carga total de leitura no banco de dados. **Por que as pessoas fazem isso:** o caminho de miss é aquele em torno do qual o design foi construído. **Consequência:** o banco de dados recebe um trabalho para o qual nunca foi construído. **Correção:** classifique os erros de cache separadamente dos misses e limite o trabalho que eles podem disparar no banco de dados.

> 🔎 Contexto adicionado: A linha "por que" é uma inferência minha a partir do design descrito no artigo, não uma afirmação feita pelo autor.

## Anatomia de uma falha em cascata
Uma disrupção no cache fez as leituras darem timeout e recorrerem ao banco de dados. A demanda de fallback subiu, os erros do banco e a pressão sobre conexões aumentaram, os chamadores viram mais falhas e a disponibilidade caiu. O artigo relaciona isso à descrição do livro do SRE do Google sobre falha em cascata: uma falha local dispara uma reação que adiciona carga, o que causa mais falhas.

### Falha em cascata
Uma falha em cascata se espalha porque a reação a um componente que falha sobrecarrega outros, que então também falham e repassam o problema adiante. Aqui, cada miss de cache acrescentava trabalho ao banco de dados, o banco mais lento fazia os chamadores darem timeout, e os retries aumentavam a carga sobre o caminho já degradado. O problema local do cache virou um ciclo de realimentação, e não uma simples indisponibilidade. O diagnóstico-chave é que a reação à falha, e não a falha em si, carregou o dano.

> 🖼️ **Figura (descrita):** Figura 2, um ciclo: latência/falha do Redis -> timeouts/erros de cache -> fallback para o MySQL -> recursos do banco esgotados -> erros nos endpoints -> retries/reconexões -> recursos do Redis esgotados -> de volta a timeouts/erros de cache.

### Amplificação por retries
Retries e reconexões são a parte do ciclo que mais costuma se esconder no código cliente. Durante o incidente, eles continuaram adicionando carga enquanto as camadas de cache e banco já estavam limitadas. O artigo diz que um retry contra uma dependência saturada é carga extra, não recuperação. A recuperação demorou mais exatamente por esse motivo, e as mitigações temporárias reduziram os sintomas sem restaurar a folga de capacidade.

> ❌ **Antipadrão — Fazer retry contra uma dependência saturada:** os chamadores repetem leituras que falharam ou deram timeout contra o mesmo caminho degradado. **Por que as pessoas fazem isso:** um retry parece o padrão seguro para um erro transitório. **Consequência:** os retries aumentam a carga justamente quando a dependência tem menos capacidade, o que mantém o ciclo fechado. **Correção:** limite os retries com um orçamento de retries e conte o trabalho que deu timeout como trabalho que ainda consome capacidade.

> 🔎 Contexto adicionado: "Retry budget" (orçamento de retries) significa um teto para o número de retries que o sistema emitirá em uma janela de tempo. O artigo lista a gestão de orçamentos de retry de ponta a ponta como trabalho futuro.

A recuperação exigiu duas coisas: folga de capacidade restaurada e menor pressão de entrada. Mudanças de curto prazo no cliente e no caminho das requisições reduziram a exposição ao gatilho imediato, mas o artigo deixa claro que a vulnerabilidade central permaneceu. Uma falha de dependência ainda podia inundar recursos compartilhados com trabalho ilimitado e sem prioridade.

## As perguntas que o redesenho precisava responder
A cascata expôs três lacunas. Erros de cache seguiam o mesmo caminho dos misses normais. O trabalho de fallback não tinha um limite firme de admissão. Chamadores com impacto de negócio diferente disputavam a mesma capacidade compartilhada. Essas lacunas levaram a cinco perguntas:

1. Quais requisições devem sobreviver quando a capacidade é escassa?
2. Quanto tráfego de fallback de cache pode chegar a cada banco de dados?
3. Como impedimos que uma classe de carga esgote recursos usados por outra?
4. Todos os clientes precisam de dados em tempo real, ou seus casos de uso toleram um atraso limitado para ver atualizações?
5. Os chamadores podem usar um valor observado recentemente quando o dado fresco está temporariamente indisponível?

Essas perguntas apontam para um único objetivo: preservar as leituras interativas enquanto se descarta o trabalho que pode esperar. Os princípios de design são:

- Manter as leituras interativas disponíveis enquanto a capacidade permitir.
- Descartar trabalho de background e em lote antes do trabalho voltado ao usuário.
- Limitar o trabalho no banco de dados causado por falhas de cache.
- Falhar rápido quando uma dependência estiver saturada, em vez de construir uma fila sem limite.
- Servir dados obsoletos apenas em caminhos de leitura aprovados, com limites explícitos de frescor.
- Dar aos plantonistas (on-call) controles restritos que não exijam um deploy.

Cinco mecanismos colocam esses princípios em prática, começando na fronteira com o banco de dados e avançando até a aplicação cliente.

### Priorização por impacto
Priorizar exige saber quanto cada requisição importa para o negócio. A resposta do artigo é ordenar os chamadores pelo impacto, e não pela forma como a rede os enxerga. Assim, todos os controles a jusante usam o mesmo ranking, e o limitador do banco, os circuit breakers, as conexões de cache e os controles de tráfego tomam decisões consistentes.

### Falhar rápido em vez de filas sem limite
Quando uma dependência está saturada, uma fila apenas adia a falha e acrescenta memória e tempo de espera. O artigo prefere rejeitar a requisição prontamente, para que o chamador possa reagir. Esse princípio molda o controlador de admissão no Passo 2.

### Passo 1: Saber quem está chamando e o quanto isso importa
Em vez de confiar em rótulos fornecidos pelo chamador, o MDS deriva a classe da requisição a partir da autenticação. A tabela abaixo mostra as três classes por criticidade operacional.

| Classe | Significado |
|---|---|
| **P0 (Crítica)** | Leituras interativas com impacto direto no usuário, como a API do aplicativo do consumidor |
| **P1 (Padrão)** | Leituras rotineiras de produção |
| **P2 (Adiável)** | Trabalho de background, em lote e não classificado que pode esperar |

#### Classe de requisição derivada da autenticação
Classificar pela autenticação significa que a classe segue a identidade verificada do chamador, e não um header que o próprio chamador define. Um cliente não pode reivindicar uma classe mais alta simplesmente pedindo por ela. A mesma classe é então reutilizada por todos os controles a jusante, de modo que a prioridade é decidida uma única vez.

#### Padrão para a classe mais baixa
Clientes sem política explícita recebem P2 por padrão. Isso impede que chamadores novos ou não classificados reivindiquem capacidade escassa. A promoção para uma classe mais alta exige uma mudança de política revisada, não uma mudança de código, de modo que a decisão passa pela governança.

> ❌ **Antipadrão — Confiar em prioridade informada pelo chamador:** o chamador envia um rótulo de prioridade e o serviço o respeita. **Por que as pessoas fazem isso:** é a forma mais simples de repassar a intenção. **Consequência:** qualquer chamador, inclusive um job em lote, pode reivindicar capacidade destinada às leituras voltadas ao usuário. **Correção:** derive a classe a partir da identidade autenticada e atribua a classe mais baixa a chamadores desconhecidos.

### Passo 2: Colocar um orçamento na frente do banco de dados
A mudança-chave é um controlador de admissão posicionado imediatamente antes do banco de dados, no caminho de fallback de cache. Cada consulta de fallback precisa adquirir capacidade de um orçamento compartilhado de tokens antes de ser executada. Se não houver capacidade, a requisição é rejeitada prontamente, em vez de entrar em uma fila para um banco já saturado.

#### Controle de admissão com orçamento compartilhado de tokens
Pense no orçamento de tokens como um pool compartilhado de unidades de trabalho no banco de dados. Cada fallback gasta unidades antes de rodar, e quando o pool está vazio a requisição é recusada. O orçamento geral é coordenado entre as instâncias do serviço e gerenciado por meio de configuração em tempo de execução, de modo que pode ser ajustado sem um novo deploy.

#### Orçamentos separados por papel de carga
Limites independentes protegem diferentes cargas de trabalho no banco de dados, de modo que a pressão em uma área não consome toda a capacidade disponível para outra. É a mesma ideia de isolamento do Passo 3, aplicada ao limitador do banco.

#### Ponderação do custo da consulta
Cada fallback consome capacidade de acordo com o trabalho que deve executar. Trabalho de prioridade mais baixa tem um custo relativo maior do que as consultas pontuais interativas. O artigo afirma que essa relação é ilustrativa, não uma configuração de produção, e que os valores de produção vêm da configuração em tempo de execução.

| Tipo de consulta | Custo base | Total P0 | Total P1 | Total P2 |
|---|---|---|---|---|
| Busca pontual por ID | 1 | 1 | 2 | 3 |
| Busca indexada ou varredura por intervalo | 3 | 3 | 4 | 5 |

Sob disputa, uma consulta mais cara de prioridade mais baixa usa a sua parcela mais depressa do que uma busca pontual de um chamador interativo. A ponderação dá às cargas de maior impacto uma chance melhor de prosseguir, mas não reserva capacidade. Se a demanda interativa exceder sozinha o limite compartilhado, algumas requisições interativas ainda podem ser rejeitadas. Um orçamento ponderado compartilhado também evita deixar capacidade ociosa quando uma classe tem pouca demanda.

#### Rejeição antecipada de P2 durante erros de cache
Quando uma leitura de cache falha por causa de um erro de dependência (e não por um miss comum ou dado inválido), as requisições P2 são rejeitadas antes de chegar ao limitador do banco. Isso preserva mais orçamento do banco para o trabalho interativo e rotineiro durante uma disrupção ampla do cache. Atenção à distinção: a regra se aplica a erros de dependência, não a todo miss.

> ❌ **Antipadrão — Enfileirar para um banco saturado:** requisições de fallback esperam em fila por uma capacidade do banco que já está esgotada. **Por que as pessoas fazem isso:** esperar parece mais elegante do que um erro. **Consequência:** o trabalho na fila continua ocupando memória e tempo, e a própria espera vira uma falha. **Correção:** admita ou rejeite na fronteira, usando um orçamento, e retorne uma falha rápida quando não houver capacidade disponível.

### Passo 3: Bulkheads para conexões e sinais de falha
O controle de admissão limita *quanto* trabalho chega ao banco de dados. Os bulkheads limitam *quem pode privar quem* ao longo do caminho. O nome vem dos compartimentos estanques do casco de um navio: uma avaria inunda um compartimento, não o navio inteiro.

#### Bulkhead
Um bulkhead isola cargas de trabalho para que uma falha em uma não possa drenar recursos necessários a outra. No MDS, os recursos são pools de conexões e circuit breakers, divididos por classe de requisição. O ponto do artigo é que o isolamento precisa ser real nos pontos compartilhados, não apenas físico.

#### Pools de conexões por classe de requisição
Cada classe de requisição usa um pool independente de conexões com o cache. Leituras lentas de background podem esgotar o próprio pool sem consumir conexões necessárias ao tráfego interativo. O artigo afirma que pools separados ajudam mais quando operações lentas mantêm as conexões por mais tempo e a exaustão do pool poderia transformar lentidão em falha.

#### Circuit breakers por classe de requisição
Um circuit breaker interrompe chamadas a uma operação que está falhando, para que o caminho com falha tenha espaço para se recuperar. Aqui, cada classe tem seu próprio breaker, avaliado com base nos seus próprios erros observados. Uma falha no tráfego de prioridade mais baixa, portanto, não bloqueia automaticamente o trabalho interativo. Uma falha na dependência compartilhada ainda pode afetar todas as classes, e o artigo é explícito quanto a isso.

> 🖼️ **Figura (descrita):** Figura 3: três compartimentos. P0 crítico (pedidos, caixa), P1 padrão (parceiros, anúncios), P2 adiável (serviço de operação, jobs em lote); cada um mostra seu próprio pool de conexões Redis, circuit breaker e orçamento de tokens de consultas ao DB. A legenda da figura diz que uma inundação de P2 não pode afetar P1 nem P0; o texto é mais cuidadoso (um orçamento ponderado compartilhado não reserva capacidade, e a falha de uma dependência compartilhada ainda pode afetar todas as classes).

A legenda é mais forte do que o texto. O texto é a afirmação confiável: os bulkheads reduzem a interferência, mas não protegem contra uma dependência compartilhada que está ela mesma falhando.

Juntos, esses controles contêm falhas localizadas de cache e cargas de trabalho barulhentas. Os bulkheads reduzem a interferência enquanto houver capacidade. Eles não conseguem preservar o serviço se o banco de dados subjacente estiver indisponível.

> ❌ **Antipadrão — Compartilhar pools e breakers entre todos os chamadores:** todo chamador usa o mesmo pool de conexões e o mesmo circuit breaker. **Por que as pessoas fazem isso:** um único conjunto compartilhado de recursos é mais simples de operar e de dimensionar. **Consequência:** um job de background lento esgota as conexões de que uma requisição interativa precisa, e a separação apenas física não ajuda. **Correção:** divida pools e breakers por classe de requisição e mantenha os limites próprios da dependência compartilhada.

### Passo 4: Dar aos responsáveis um controle restrito
Os controles automáticos tratam os modos de falha que a equipe previu. Incidentes revelam cenários novos, então o artigo acrescenta uma alavanca operada por pessoas: reduzir o tráfego de um cliente ou carga de trabalho sem esperar por uma release de código.

#### Controles de tráfego em tempo de execução com escopo
O MDS oferece controles de tráfego com escopo, gerenciados por meio de configuração em tempo de execução centralmente controlada. As regras podem mirar escopos cada vez mais amplos. Os padrões abaixo são ilustrativos.

| Padrão de escopo | Grupo de requisições atingido |
|---|---|
| client:endpoint | Um cliente e operação específicos |
| criticality:endpoint | Uma classe de requisição acessando uma operação específica |
| criticality: | Uma classe de requisição inteira |

Os escopos vão do mais estreito ao mais amplo, então o responsável pode mirar primeiro a origem exata da carga e ampliar a regra apenas se necessário.

#### Rollout gradual e isenção de health checks
As políticas correspondentes podem ser aplicadas gradualmente, por percentual, em vez de como um bloqueio total. As requisições limitadas recebem uma resposta padrão de indisponibilidade. Os health checks continuam isentos para que o roteamento baseado em saúde siga funcionando. Os responsáveis podem ajustar o escopo e o nível de proteção durante um incidente sem um deploy de código.

> ❌ **Antipadrão — Esperar por uma release para reduzir a carga:** a única forma de cortar o tráfego de um cliente barulhento durante um incidente é uma mudança de código e um deploy. **Por que as pessoas fazem isso:** os controles de tráfego costumam ser adicionados depois do primeiro incidente, e não planejados desde o início. **Consequência:** o incidente dura o tempo de um ciclo de release. **Correção:** ofereça controles de tempo de execução com escopo que os operadores possam usar sem um deploy.

### Passo 5: Levar a degradação segura para mais perto dos chamadores
Tudo o que foi visto até aqui protege o MDS contra a carga. Os chamadores também podem amplificar falhas. Retries e expirações de cache sincronizadas podem adicionar pressão enquanto o MDS se recupera. O descarte do lado do servidor afasta o tráfego excedente, mas uma requisição rejeitada continua sendo uma requisição falha para o usuário por trás dela.

Para alguns campos relativamente estáveis, um valor recente é preferível a um erro. Dados mais sensíveis ao tempo podem exigir limites de frescor mais rígidos ou precisar ser sempre lidos frescos. O SDK cliente do MDS agora inclui um cache opt-in, para que os caminhos de leitura aprovados possam fazer essa troca explicitamente, dentro de uma política de frescor limitada.

#### Cache obsoleto limitado no cliente
O SDK armazena valores no cliente e pode servi-los quando as leituras frescas estão indisponíveis, mas apenas em caminhos de leitura que aderem a isso. O cache é uma troca deliberada de frescor por disponibilidade, feita caminho a caminho, e não um padrão global.

#### Janela de frescor por valor
Cada valor em cache carrega a sua própria janela de frescor. O SDK armazena metadados de frescor com cada valor, incluindo quando ele foi guardado e os limites para o uso fresco e o uso obsoleto aprovado. A retenção no cache cobre apenas essa janela limitada, enquanto o SDK decide se um valor pode ser servido. Manter os metadados junto ao valor faz com que a mesma política funcione em todos os backends de cache suportados.

> 🖼️ **Figura (descrita):** Figura 4, sequência de leitura do SDK: o cliente pede ao SDK; o SDK lê seu cache. Acerto fresco: retorna o valor. Miss ou candidato obsoleto: chama o MDS. Se o MDS responder: armazena o envelope e retorna o dado fresco. Se o MDS retornar erro, a degradação for elegível e existir um valor obsoleto: retorna o valor obsoleto limitado. Se não houver valor obsoleto utilizável: retorna o erro.

> ❌ **Antipadrão — Servir dados obsoletos sem limite:** um cliente devolve o que estava em cache da última vez quando a origem falha. **Por que as pessoas fazem isso:** uma resposta obsoleta parece melhor do que um erro. **Consequência:** dados obsoletos podem ser servidos indefinidamente e passar despercebidos. **Correção:** armazene uma janela de frescor com cada valor, sirva valores obsoletos apenas em caminhos aprovados e falhe quando a janela for excedida.

## O que os testes e os dados de produção mostraram
O artigo relata testes de carga controlados e observações de produção. Ele apresenta números para os testes de carga, mas não informa uma redução numérica para o cache do SDK.

### O controle de admissão limita o fallback para o banco
Em testes de carga controlados, o controle de admissão rejeitou o trabalho de fallback excedente antes que ele chegasse ao banco de dados. O limitador manteve o trabalho no banco dentro do orçamento configurado conforme a carga oferecida subia, trocando parte do sucesso das requisições por menor saturação do banco.

Sob carga oferecida alta nesses testes, o uso médio de CPU do banco foi menor com o limitador do que sem ele.

> 🖼️ **Figura (descrita):** Figura 5, CPU do banco vs. QPS oferecido em um teste de carga controlado: sem o limitador, a CPU cresce aproximadamente de forma linear e chega a 359% em 5,000 QPS; com o limitador, ela se estabiliza em um teto de 86%.

> 🔎 Contexto adicionado: QPS significa consultas por segundo, a taxa de requisições que o serviço recebe a cada segundo. Um valor de CPU acima de 100% normalmente significa mais do que o trabalho de um núcleo; o artigo não explica a escala que usa.

A troca é a parte importante. O limitador não torna o banco mais rápido. Ele limita quanto trabalho aceita, e as requisições rejeitadas são o preço para manter o banco fora da saturação.

### Os controles de prioridade descartam primeiro o trabalho de menor prioridade
Os testes mostraram que os controles descartam trabalho por prioridade, em vez de rejeitar todos os chamadores igualmente.

**Circuitos isolados.** O trabalho de menor prioridade cedeu primeiro, enquanto as leituras interativas continuaram dentro dos próprios limites.

**Controle de admissão no banco.** Um orçamento ponderado compartilhado pode dar ao trabalho de maior impacto mais chances de prosseguir, mas não reserva capacidade. Requisições interativas ainda podem falhar quando a dependência compartilhada está esgotada.

> 🖼️ **Figura (descrita):** Figura 6, taxa de sucesso da API por classe em um teste de carga: o tráfego adiável começa a cair em cerca de 800 QPS, o padrão em 1,000 QPS. Em 3,000 QPS, o sucesso é de 95% para o crítico, 68% para o padrão e 23% para o adiável.

A figura mostra a ordem com clareza. O tráfego adiável começa a cair em cerca de 800 QPS, o padrão em 1,000 QPS, e em 3,000 QPS as taxas de sucesso são 95% para o crítico, 68% para o padrão e 23% para o adiável. O tráfego crítico não é imune, mas é o último a degradar.

### O cache do SDK reduziu leituras repetidas
Nos caminhos de leitura que adotaram o cache do SDK, o cache no cliente reduziu o número de requisições que chegavam ao MDS no pico. As leituras servidas pelo cache retornaram mais rápido do que as que precisavam de uma chamada de rede. O cache também aliviou a carga sobre a camada de cache e sobre a aplicação. Quando as leituras frescas estavam temporariamente indisponíveis, os clientes puderam recorrer a valores obsoletos aprovados, em vez de falhar.

## O que aprendemos
### Todo fallback precisa de um limite
O fallback do cache para o banco de dados foi projetado como uma rede de segurança e se comportou como um amplificador. Um fallback sem orçamento espalha a falha em vez de contê-la. O mesmo vale para dados obsoletos: são seguros apenas dentro de uma janela de frescor aprovada.

### O isolamento deve seguir o impacto, não a topologia
A separação física sozinha não bastou, porque os chamadores ainda compartilhavam os mesmos controles. Isolar por impacto da carga de trabalho permite ao serviço escolher quais trabalhos têm mais chance de sobreviver. Topologia descreve onde as coisas rodam; impacto descreve o que importa, e somente o segundo orienta a decisão certa sob carga.

### Latência e filas são sinais de falha
Incidentes podem começar com o aumento da latência antes que erros visíveis apareçam. Trabalho com timeout continua consumindo capacidade, e um retry contra uma dependência saturada é carga extra, não recuperação. Observar latência e profundidade de fila pode dar um alerta mais cedo do que as taxas de erro.

### Teste os controles em conjunto
Circuit breakers, limitadores, retries, expiração de cache e servir dados obsoletos interagem, e as falhas muitas vezes vêm da forma como se combinam. Testá-los juntos sob sobrecarga realista revela interações que testar um de cada vez pode deixar passar.

## O que vem a seguir
Os controles atualmente se concentram no MDS e no seu SDK cliente. A equipe está explorando formas de melhorar a coordenação entre camadas, alinhar as decisões de admissão com a capacidade atual, gerenciar orçamentos de retry de ponta a ponta e levar a prioridade de requisição validada no servidor para as dependências a jusante. Cada item trata uma lacuna que o artigo já nomeou: a falta de coordenação entre camadas e a falta de um limite de retry compartilhado.

## Considerações finais
Um serviço compartilhado não consegue tornar suas dependências infalíveis. Sistemas de cache podem falhar, e bancos de dados podem ficar sem folga. O que o serviço controla é quanto trabalho envia a uma dependência que está falhando, qual trabalho passa na frente e o que os chamadores fazem quando uma resposta é atrasada. Ao limitar o trabalho de fallback, isolar os chamadores por impacto, rejeitar cedo a demanda excedente e servir dados obsoletos apenas em caminhos aprovados, o MDS contém disrupções de cache sem transformá-las em indisponibilidade mais ampla.

## 🧠 Modelos mentais
### Compartimentos do navio (bulkhead)
**O modelo:** O casco de um navio é dividido em compartimentos estanques, de modo que uma avaria inunda um compartimento, não o navio inteiro. Aplique a mesma ideia a um serviço compartilhado: divida seus recursos para que a falha de uma carga de trabalho fique dentro da sua própria parte.
**Como aplicar:** Para cada pool, breaker ou orçamento compartilhado, pergunte quais cargas de trabalho podem drená-lo, e divida-o para que a carga mais importante tenha a sua própria parcela.

### Fallback como rede de segurança ou amplificador
**O modelo:** Um fallback só é uma rede de segurança se o seu trabalho for limitado. Sem limite, o fallback é um amplificador que repassa uma falha local para recursos compartilhados.
**Como aplicar:** Para cada caminho de fallback, anote a carga máxima que ele impõe à dependência compartilhada. Se você não consegue dizer um número, o fallback ainda não é seguro.

### Escopos do mais estreito ao mais amplo
**O modelo:** Controles de tráfego funcionam melhor quando as regras podem mirar primeiro um único cliente e operação, depois uma classe de trabalho e, por fim, uma classe inteira. Regras estreitas prejudicam o menor número de chamadores.
**Como aplicar:** Dê aos plantonistas o escopo mais estreito que interrompe o dano, e exponha os controles como configuração de tempo de execução, e não como código.

### Rejeitar cedo em vez de enfileirar
**O modelo:** Quando uma dependência está saturada, uma fila apenas adia a falha e retém recursos enquanto espera. Uma rejeição rápida permite ao chamador reagir e preserva a capacidade da dependência para o trabalho que ela consegue concluir.
**Como aplicar:** Coloque uma verificação de admissão na frente de cada recurso saturável e retorne uma falha rápida e explícita quando não houver capacidade disponível.

## 🔑 Principais conclusões
- Um fallback do cache para o banco de dados sem orçamento transformou uma falha localizada de cache em esgotamento do banco e queda de disponibilidade.
- O controle de admissão antes do banco rejeita cedo o trabalho de fallback excedente e, em testes de carga controlados, estabilizou a CPU do banco em um teto de 86%, em vez de crescer até 359% em 5,000 QPS.
- A prioridade deve vir da identidade autenticada, não de rótulos informados pelo chamador, e chamadores não classificados assumem a classe mais baixa (P2).
- Bulkheads dividem pools de conexões e circuit breakers por classe de requisição, mas a falha de uma dependência compartilhada ainda pode afetar todas as classes.
- Sob sobrecarga nos testes, o tráfego adiável começou a cair em cerca de 800 QPS e o padrão em 1,000 QPS, enquanto em 3,000 QPS o sucesso do crítico foi de 95%.
- Dados obsoletos são seguros apenas dentro de uma janela de frescor por valor, em caminhos de leitura aprovados, e o SDK decide se um valor obsoleto limitado pode ser servido.
- Os controles precisam ser testados em conjunto, porque retries, expiração de cache, limitadores e a entrega de dados obsoletos interagem de formas que testes de controle isolado não revelam.

## 🏛️ Para o Kenji
_Esta é uma interpretação, não do autor._ Para um arquiteto, o artigo é um exemplo trabalhado de transformar um princípio de resiliência em uma decisão de posicionamento: onde fica o orçamento, quais recursos são divididos e quem pode mudar as regras em tempo de execução. Ele também mostra que o modo de falha de uma dependência (lenta, e não fora do ar) pode ser mais perigoso do que uma indisponibilidade. A pergunta que ele levanta para o seu próprio ambiente é: qual caminho de fallback em um serviço compartilhado não tem orçamento hoje, e quem seria o responsável por definir um?

## 📚 Plano de leitura
### Do artigo
- [Google SRE book, Addressing Cascading Failures](https://sre.google/sre-book/addressing-cascading-failures/) — o relato canônico do ciclo de realimentação que o artigo descreve.

### Para ir além
- Padrão bulkhead em engenharia de resiliência — como isolar cargas de trabalho por pool de recursos e breaker.
- Cache-aside e stale-while-revalidate — quando servir um valor obsoleto limitado é uma troca sensata.
- Token bucket e controle de admissão ponderado — como orçamentos compartilhados e custos por classe são implementados.
- Orçamentos de retry e amplificação por retries — como limitar retries entre camadas para que não aumentem a carga durante um incidente.

## 🔗 Conceitos
- [Falha em cascata](/pt-br/concepts/backend-systems/cascading-failure.md)
- [Retry storm](/pt-br/concepts/backend-systems/retry-storm.md)
- [Circuit breaker](/pt-br/concepts/backend-systems/circuit-breaker.md)
- [Controle de admissão](/pt-br/concepts/backend-systems/admission-control.md)
- [Descarte de carga (load shedding)](/pt-br/concepts/backend-systems/load-shedding.md)
- [Caching](/pt-br/concepts/backend-systems/caching.md)
- [Latência, throughput e tail latency](/pt-br/concepts/backend-systems/latency-throughput.md)
- [Tolerância a falhas e redundância](/pt-br/concepts/backend-systems/fault-tolerance.md)
- [Limitação de taxa (rate limiting)](/pt-br/concepts/backend-systems/rate-limiting.md)
- [Bulkhead](/pt-br/concepts/backend-systems/bulkhead.md)
