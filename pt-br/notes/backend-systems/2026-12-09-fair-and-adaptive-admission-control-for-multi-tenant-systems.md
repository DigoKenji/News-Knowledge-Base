---
type: Article Summary
title: Controle de admissão justo e adaptativo para sistemas multi-tenant
description: Controle de admissão adaptativo em nível de processo, com filas justas por tenant, mantém os serviços compartilhados saudáveis e restringe a sobrecarga ao tenant que a causa.
resource: https://www.databricks.com/blog/fair-and-adaptive-admission-control-multi-tenant-systems
tags:
- backend-systems
- adaptive-concurrency-limit
- cascading-failure
- gc-pressure
- latency-throughput
- availability-reliability
- admission-control
- load-shedding
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-09T06:47:00-03:00'
sources:
- resource: https://www.databricks.com/blog/fair-and-adaptive-admission-control-multi-tenant-systems
  title: Fair and adaptive admission control for multi-tenant systems
  author: Jiaying Wang, Gaurav Nanda, Darci Peoples
status: stable
source_url: https://www.databricks.com/blog/fair-and-adaptive-admission-control-multi-tenant-systems
source: Databricks
source_type: blog
published: '2026-12-04'
domain: backend-systems
concepts:
- adaptive-concurrency-limit
- cascading-failure
- gc-pressure
- latency-throughput
- availability-reliability
- admission-control
- load-shedding
- ai-gateway
- microservices
- rate-limiting
selected_by: theme
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/431baf74172d815ca47afcf3a2866576
lang: pt-br
translation_of: /notes/backend-systems/2026-12-09-fair-and-adaptive-admission-control-for-multi-tenant-systems.md
---

## 🎯 Tese central
Sistemas compartilhados multi-tenant precisam de um controlador de admissão local e de configuração zero, que ajuste a concorrência à saúde em tempo real de cada processo e imponha justiça entre tenants sob sobrecarga, porque limites de taxa predefinidos não enxergam a saúde do processo nem o custo real de cada requisição.

## 🧭 Por que o autor escreveu o texto
A Databricks executa centenas de microsserviços para milhares de tenants em infraestrutura compartilhada, então um surto de tráfego ou uma operação intensiva em recursos de um tenant pode degradar o serviço de todos os outros. A limitação de taxa distribuída já oferece a primeira linha de defesa, e o artigo defende que é necessária uma segunda camada, dentro do processo. Se essa camada funcionar, os tenants que não causaram a sobrecarga mantêm alta disponibilidade e baixa latência durante um pico.

## O problema de isolamento em infraestrutura compartilhada
Esta seção de abertura apresenta o que está em jogo, identifica a limitação de taxa distribuída como a base existente e apresenta o Controle de Admissão Adaptativo (AAC) como seu complemento. Os autores chamam o isolamento entre tenants de "um desafio fundamental de engenharia" para a plataforma.

### Isolamento de tenants
O isolamento de tenants significa que a carga de um cliente não degrada o serviço recebido pelos demais clientes. O artigo enquadra isso como o problema central de operar uma grande plataforma compartilhada: "um surto de tráfego inesperado ou uma operação intensiva em recursos de um cliente pode se propagar pelos serviços compartilhados e degradar o desempenho da plataforma para os demais." A palavra-chave é "propagar", porque o dano atravessa componentes compartilhados em vez de ficar restrito ao tráfego do tenant causador. Por isso, o isolamento precisa ser projetado no próprio caminho compartilhado.

### Limitação de taxa distribuída
A limitação de taxa distribuída restringe quanto tráfego um chamador pode enviar, com a contagem compartilhada entre muitas máquinas. O artigo a descreve como "uma primeira linha de defesa essencial", que protege tanto o tráfego de entrada quanto o tráfego entre serviços e estabelece o isolamento básico entre tenants. Seu limite, segundo os autores, é que limites de taxa predefinidos "não conseguem responder diretamente à saúde do processo em tempo real nem levar plenamente em conta requisições com custos de execução e necessidades de recursos substancialmente diferentes." Mesmo quando cada tenant permanece dentro do seu limite, um pico de um tenant ou uma réplica degradada ainda pode sobrecarregar um servidor. Por isso, o artigo trata essa técnica como necessária, mas não suficiente.

### Controle de Admissão Adaptativo (AAC)
O AAC é a segunda camada do artigo: uma salvaguarda que roda dentro de cada processo e decide quanto trabalho aquele processo deve aceitar agora. Os autores o descrevem como "uma salvaguarda de configuração zero que monitora a saúde do processo, ajusta dinamicamente a concorrência local e preserva a justiça entre tenants sob sobrecarga." Ele está integrado ao framework RPC unificado e vem ativado por padrão nos serviços JVM, incluindo os que sustentam Model Serving, AI Gateway e Genie. A equipe também estendeu o mecanismo para serviços em Rust, Go e Python, como os que sustentam AI Functions.

## Por que a sobrecarga na plataforma compartilhada acontece
O artigo lista as cargas de trabalho que essa plataforma executa: análise SQL, pipelines de streaming, processamento em lote e treinamento e inferência de modelos de IA. Todas rodam em uma grande plataforma multi-tenant, na qual muitos serviços e componentes de infraestrutura são compartilhados entre clientes. Esta seção explica por que a sobrecarga é difícil de conter nesse contexto.

### Fan-out de requisições entre serviços
Uma única requisição de usuário pode cruzar várias fronteiras de serviço e se espalhar por dependências a jusante. Cada salto adiciona trabalho para um serviço que pode ser compartilhado com outros tenants. O artigo diz que a sobrecarga "normalmente se origina de picos de tráfego não intencionais ou de operações intensivas em recursos geradas por tenants individuais." Como a requisição de um tenant pode tocar em muitos serviços compartilhados, um problema local em um ponto pode alcançar todos os serviços dependentes.

### Sobrecarga causada por tenants individuais
A tese do artigo é que a sobrecarga geralmente começa com uma única fonte, e não com crescimento uniforme da demanda. Um pico de tráfego ou uma única operação intensiva em recursos pode bastar para empurrar um serviço compartilhado além do que ele consegue suportar. Os autores então observam que os dois controles padrão, um limite de taxa por tenant e um limite fixo de concorrência por servidor, "protegem mal contra isso, por dois motivos." Esses dois motivos são desenvolvidos na seção seguinte.

## Por que os limites estáticos falham
Os autores dão dois motivos pelos quais limites estáticos são uma escolha ruim para serviços compartilhados. O primeiro é que eles contam requisições, enquanto a carga depende do que cada requisição faz. O segundo é que assumem que a capacidade é fixa, enquanto a capacidade real muda durante a execução do processo.

### Limites estáticos
Um limite estático é um número fixo escolhido antecipadamente, como uma taxa por tenant ou um teto de concorrência por servidor. Esse tipo de limite é fácil de entender e configurar, e por isso é o padrão em muitos sistemas. A objeção do artigo é que o limite não consegue se ajustar ao que o processo está de fato fazendo em determinado momento. Ele, portanto, é restrito demais para tráfego leve ou frouxo demais para tráfego pesado.

> ❌ **Anti-padrão — limites estáticos por contagem de requisições:** um número fixo de requisições por tenant ou por servidor é tratado como a proteção. **Por que as pessoas fazem isso:** o limite é simples de definir e fácil de explicar; esse motivo é inferido, não declarado no artigo. **Consequência:** segundo o artigo, um limite baixo o bastante para rajadas caras "rejeita desnecessariamente tráfego barato", enquanto um limite alto o bastante para tráfego barato deixa algumas poucas requisições caras sobrecarregarem o servidor sem nunca serem alcançadas. **Correção:** controlar a admissão pela saúde medida do processo e pelo trabalho em andamento, em vez de por uma contagem de requisições escolhida antecipadamente.

### Custo da requisição versus contagem de requisições
O ponto do artigo é que o mesmo número de requisições pode impor cargas muito diferentes. "Uma consulta cara pode consumir tanta CPU e memória quanto um grande número de consultas de metadados baratas." Um contador trata ambas como uma mesma unidade de trabalho, então não consegue distinguir uma rajada perigosa de uma inofensiva. As decisões de admissão precisam refletir o custo de execução, que o processo só observa enquanto roda. O artigo associa isso ao requisito de que o AAC "determine dinamicamente quanto trabalho o processo pode processar com segurança, com base na sua saúde em tempo de execução e na carga de trabalho em andamento."

### Capacidade que muda em tempo de execução
A capacidade não é constante. O artigo lista "uma pausa de coleta de lixo, throttling de CPU, um nó degradado ou uma dependência a jusante lenta" como condições que reduzem o que uma réplica consegue atender em determinado momento. Um limite definido antecipadamente "não consegue encolher junto", então as requisições entram em fila, os clientes repetem as chamadas e a lentidão se espalha para os serviços dependentes. Esse é o mecanismo pelo qual um problema em uma réplica se transforma em um incidente mais amplo.

## Quatro princípios de proteção de serviços
Os autores afirmam que uma proteção eficaz "exige um mecanismo dentro do processo, construído em torno de quatro princípios centrais." Cada princípio também é uma restrição de projeto que o restante do artigo satisfaz.

### Justiça entre tenants
Quando a capacidade está restrita, o sistema deve encontrar a origem do excesso de carga e manter os demais tenants disponíveis. Esse princípio define o objetivo do comportamento sob sobrecarga: o custo da sobrecarga deve recair sobre o tenant que a provoca. Aqui, justiça é uma propriedade de quem é rejeitado, e não apenas de quantas requisições são admitidas no total.

### Resposta em tempo real
O sistema precisa reagir imediatamente à degradação causada por condições como pausas de GC, throttling de CPU ou dependências a jusante lentas. O artigo conclui disso que uma chamada de rede a um serviço centralizado é o desenho errado, porque cada processo precisa de "seu próprio circuito de controle local que proteja seus recursos." O controle local é o que permite reagir na escala de tempo da degradação.

### Operação de configuração zero
Os responsáveis pelos serviços não devem precisar ajustar pools de threads, limites de concorrência ou tamanhos de fila para cada carga de trabalho. Os autores tratam isso como requisito, não como aspiração. Isso transfere a responsabilidade de escolher limites de cada equipe de serviço para o framework, e essa é a razão pela qual o AAC é integrado na camada do framework.

### Comportamento work-conserving
A limitação justa deve ocorrer apenas quando um servidor está não saudável. "Um servidor saudável não limita, mesmo que alguns tenants usem mais recursos que outros." O princípio evita que um mecanismo de justiça se torne um teto artificial que desperdiça capacidade quando nada está errado.

## Trabalhos anteriores e a síntese do AAC
Os autores dizem que o AAC "se baseia em ideias demonstradas por vários sistemas de produção em larga escala" e então reúne essas ideias para um ambiente empresarial multi-tenant. A seção atribui a cada fonte uma influência específica, e o artigo não dá mais detalhes sobre nenhuma delas.

### LinkedIn Hodor e atraso de agendamento na JVM
O Hodor, do LinkedIn, influenciou a decisão de usar atrasos de agendamento da JVM como sinal de sobrecarga. A ideia é que o próprio atraso de agendamento do runtime é uma medida direta de se o processo está acompanhando a carga. O Hiccup Sampler do AAC se baseia nesse sinal.

### concurrency-limits, da Netflix
O concurrency-limits da Netflix explorou o controle adaptativo de concorrência, a ideia de deixar um limite de concorrência variar conforme as condições observadas, em vez de mantê-lo fixo. O loop de concorrência do AAC pertence a essa família de ideias.

### Equidade em sistemas multi-tenant, da Amazon
O trabalho da Amazon sobre equidade em sistemas multi-tenant embasou a decisão de tornar a identidade do tenant uma entrada de primeira classe para o controle de admissão. É por isso que o AAC não trata todas as requisições como iguais: o tenant por trás de cada requisição afeta a forma como ela é admitida.

### DAGOR, do WeChat, e prioridade de tráfego
O DAGOR, do WeChat, influenciou a abordagem de propagar a prioridade de tráfego pelas fronteiras de serviço. A prioridade viaja com a requisição, de modo que um serviço a jusante consegue ver quão urgente é o trabalho. Essa é a base da prioridade consciente da carga de trabalho que o AAC usa.

### Prioridade de tráfego consciente da carga de trabalho
O artigo descreve o AAC como algo que permite aos serviços "distinguir requisições sensíveis à latência de trabalho adiável ao tomar decisões de admissão com capacidade restrita." A prioridade é, portanto, uma segunda entrada ao lado da justiça entre tenants. Sob capacidade restrita, trabalho sensível à latência pode ser atendido antes de trabalho que pode esperar.

### Fail at Scale, do Meta, e esvaziamento de filas
O Fail at Scale, do Meta, influenciou a decisão de usar CoDel para garantir o esvaziamento das filas. Trabalho em fila só é útil se for atendido antes de ficar velho demais para importar, então a fila precisa continuar andando.

> 🔎 Contexto adicional: CoDel (Controlled Delay) é um algoritmo de gerenciamento de filas que observa quanto tempo os itens esperam na fila, e não o tamanho da fila. Quando esse atraso permanece acima de um alvo por um período prolongado, ele começa a descartar trabalho para que a fila possa se esvaziar.

### Uber Cinnamon
O artigo diz que a Uber "posteriormente publicou o Cinnamon, que chegou de forma independente a uma arquitetura semelhante de descarte adaptativo de carga." O artigo apresenta isso como convergência independente para o mesmo design, e não como uma fonte do AAC. Para o leitor, é um segundo dado de que a arquitetura se repete.

## Integrando o AAC ao framework RPC unificado
O AAC é integrado ao framework que a maioria dos serviços da Databricks já usa. Os autores descrevem o framework como uma camada padronizada de processamento de requisições em toda a frota. Esse posicionamento transforma o controle de admissão em algo construído uma vez e aplicado em todo lugar.

### Framework RPC unificado
O framework RPC unificado é a camada compartilhada de processamento de requisições sobre a qual a maioria dos serviços é construída. Como toda requisição de entrada passa por ele, é um ponto natural de integração para o controle de admissão. O artigo apresenta isso como o motivo para implementar o controle uma única vez, em vez de por serviço.

### Proteção ativada por padrão
Como o AAC fica no framework, ele protege os serviços "sem exigir que cada equipe de serviço projete, configure e opere seu próprio sistema de controle de admissão." Ativado por padrão significa que um serviço recebe a proteção sem precisar optar por ela ou ajustá-la. O compromisso que o artigo aceita é que o framework é dono do comportamento, de modo que mudanças nele chegam a todos os serviços de uma vez.

> ❌ **Anti-padrão — controle de admissão por equipe:** cada equipe de serviço projeta, configura e opera seu próprio controlador de admissão. **Por que as pessoas fazem isso:** um serviço com formato de carga de trabalho incomum pode achar que suas necessidades são especiais; esse motivo é inferido, não declarado no artigo. **Consequência:** a posição do artigo é que esse encargo se repete por toda a frota e deixa a proteção desigual. **Correção:** implementar o controle uma vez na camada compartilhada de requisições e permitir que os serviços optem por não usá-lo apenas de forma deliberada.

## O caminho da requisição e seus quatro componentes
O AAC fica "diretamente no caminho de requisições RPC de entrada". Para cada requisição, ele escolhe entre três resultados: admitir imediatamente, colocar na fila até que a capacidade fique disponível ou rejeitar. O artigo nomeia quatro componentes que, juntos, tomam essa decisão.

### Controle de admissão
O controle de admissão é a decisão, tomada para cada requisição, sobre se o processo deve começar esse trabalho agora. No AAC, a decisão é guiada por um limite de concorrência que vem da saúde em tempo de execução, e não da configuração. Os autores enfatizam que "o AAC não requer nenhuma configuração específica de serviço", o que o distingue dos sistemas tradicionais de controle de admissão, que pedem aos responsáveis que definam manualmente pools de threads, limites e tamanhos de fila.

### Hiccup Sampler
O Hiccup Sampler é uma thread em segundo plano que mede os atrasos de agendamento da JVM, também chamados de hiccups, "a cada poucos milissegundos." Essas amostras alimentam um circuito de controle que define o limite ativo de concorrência de requisições. Quando os atrasos de agendamento sobem, o limite desce; quando o processo está saudável e próximo do seu limite, o limite sobe.

### Admission Controller
O Admission Controller é "um componente semelhante a um semáforo" que impõe o limite ativo de concorrência mantido pelo Hiccup Sampler. Uma requisição que encontra uma permissão livre é admitida imediatamente; caso contrário, é encaminhada ao caminho de descarte de carga. O número de permissões, portanto, muda com o tempo à medida que o limite se move.

> 🔎 Contexto adicional: um semáforo (semaphore) é um contador de permissões disponíveis; quem chama pega uma permissão para prosseguir e a devolve quando termina, de modo que uma contagem fixa limita quantos chamadores rodam ao mesmo tempo.

### Load Shedding Controller
O Load Shedding Controller trata as requisições que não puderam ser admitidas. Load shedding significa rejeitar ou adiar deliberadamente algum trabalho para que o restante possa ser concluído dentro de suas metas. Esse controlador enfileira as requisições em espera e usa estatísticas internas de justiça para pontuar a carga recente e ativa de cada tenant, e então atribui à requisição uma prioridade na fila.

### Request Scoped Executor (RSE)
O Request Scoped Executor é "um executor de thread única com escopo em uma requisição individual", pelo qual toda requisição admitida é executada. Ele dá a cada requisição seu próprio caminho de execução isolado. Também mantém o uso de threads alinhado ao limite global de concorrência que o Admission Controller impõe, já que cada requisição admitida usa no máximo uma thread por vez.

### O fluxo da requisição
O artigo percorre uma requisição em quatro etapas. Primeiro, a requisição tenta adquirir uma permissão, e o número de permissões muda conforme o limite definido pelo Hiccup Sampler. Segundo, se houver uma permissão livre, a requisição roda imediatamente pelo seu RSE. Terceiro, se nenhuma permissão estiver livre, o Load Shedding Controller a coloca em uma fila justa, ordenada pelo uso recente e ativo de recursos do tenant e pela prioridade de tráfego da requisição. Quarto, quando uma permissão é liberada, ela vai para a requisição que está no início da fila justa. A fila ordena pela capacidade consumida menos recentemente, e não pela ordem de chegada.

### Timeouts de fila
Requisições em fila que esperam além de um timeout são rejeitadas. O artigo diz que, "tomando emprestado do CoDel, o AAC encurta esse timeout quando a fila não se esvaziou recentemente, para não desperdiçar recursos com requisições que dificilmente serão atendidas." A ideia é que trabalho que quase certamente vai estourar o timeout deve ser descartado cedo, liberando os recursos que ele consumiria.

## Definindo o limite de concorrência dinamicamente
O Hiccup Sampler alimenta uma janela deslizante de amostras de atraso de agendamento em um circuito de controle que ajusta a concorrência máxima do AAC. O circuito tem três resultados: reduzir, aumentar ou manter inalterado. A regra de decisão do artigo é enunciada em palavras, e não em números.

### Limiar de hiccup e janela deslizante
O circuito de controle observa a fração das amostras recentes que excedem um limiar de hiccup. Quando "uma parcela grande" das amostras recentes excede o limiar, o limite é reduzido, o que "diminui a quantidade de novo trabalho admitido no processo." O artigo não informa o valor do limiar nem a fração que conta como grande, então esses parâmetros não constam desta nota.

### Limite adaptativo de concorrência
O limite adaptativo de concorrência é o número de requisições que o processo admite ao mesmo tempo, e ele se move conforme a saúde em tempo de execução. Quando apenas uma pequena parcela das amostras recentes excede o limiar e as requisições ativas estão "se aproximando do limite atual", o AAC eleva o limite para usar a capacidade ociosa. Caso contrário, o limite permanece onde está. O artigo resume o efeito como um limite que "se contrai quando o processo está sob estresse e se expande quando o processo permanece saudável, sem exigir que os responsáveis pelos serviços determinem um limite estático antecipadamente."

## Distribuindo a capacidade restrita de forma justa
Quando o servidor está sobrecarregado, o AAC distribui a capacidade restante de forma justa entre os tenants que estão em execução no momento. A lógica de justiça só entra em ação sob sobrecarga, o que está de acordo com o princípio work-conserving descrito antes.

### Identidade de justiça
O AAC mantém estatísticas por requisição para cada identidade de justiça, que atualmente é "a combinação de método RPC e ID do tenant". Como se trata de uma chave, e não de uma regra fixa, a identidade pode ser estendida sem alterar o algoritmo de controle de admissão. Usar o método, além do tenant, como chave significa que o método caro de um tenant é contabilizado separadamente dos métodos baratos desse mesmo tenant.

### Peso da fila e prioridade
Cada requisição enfileirada recebe um peso a partir de três entradas: a carga recente do seu tenant, o trabalho ativo já admitido para esse tenant e sua prioridade de tráfego. A regra do artigo é que "quanto mais capacidade o AAC gastou ou comprometeu com um tenant, mais baixa é a posição desse tenant na fila de prioridade." Tenants pouco atendidos são admitidos primeiro conforme a capacidade se libera. Esse é o mecanismo que desloca as rejeições para o tenant que gera o excesso de carga.

## Threads de execução isoladas e elásticas
O artigo observa que muitos serviços JVM da Databricks rodam em threads do sistema operacional. Antes do AAC, cada serviço gerenciava seus próprios pools de threads, e "o esgotamento do pool de threads era uma causa comum de sobrecarga." Por isso, os autores introduziram um modelo de threads isolado e elástico, para que o limite de concorrência, e não o dimensionamento do pool de cada serviço, controle quantas threads rodam.

### Esgotamento do pool de threads
O esgotamento do pool de threads acontece quando todas as threads de trabalho de um serviço estão ocupadas e novos trabalhos precisam esperar ou falhar. O artigo o identifica como uma causa comum de sobrecarga no mundo anterior ao AAC. Como cada serviço dimensionava o próprio pool, o ponto de falha variava de serviço para serviço. Um limite central de admissão elimina essa inconsistência.

### Modelo de threads elástico
Cada requisição admitida recebe seu próprio Request Scoped Executor, que é um executor serial. Executores seriais são multiplexados sobre um pool de threads compartilhado, em cache, sem limite e de transferência direta (direct-handoff). Quando um RSE tem trabalho, o pool lhe dá uma thread ociosa ou cria uma nova. A conclusão do artigo é que o pool nunca faz uma requisição admitida esperar por uma thread, de modo que apenas o limite de concorrência decide quanto trabalho roda.

> 🔎 Contexto adicional: um pool de threads em cache cria threads sob demanda e reaproveita as ociosas, de modo que não tem tamanho fixo. Uma fila de transferência direta (direct-handoff) entrega a tarefa diretamente a uma thread em espera, em vez de armazená-la em buffer.

### Contrato de threads para handlers
Um RSE executa uma tarefa por vez; portanto, não importa como um handler foi escrito, o trabalho que ele roda pelo seu RSE ocupa no máximo uma thread em qualquer momento. O artigo, assim, afirma que as threads de processamento de requisições "nunca excedem o número de requisições admitidas." Quando o AAC reduz o limite sob saturação ou throttling de CPU, o uso de threads cai junto. Esse é um contrato que a aplicação aceita, não algo que o runtime impõe.

### Handlers bloqueantes e assíncronos
Um handler bloqueante mantém sua thread durante toda a vida da requisição. Um handler assíncrono mantém uma thread apenas enquanto um de seus callbacks está em execução, e não mantém thread alguma enquanto espera uma chamada a jusante. Ambos se encaixam no modelo de RSE, mas usam o tempo de thread de maneiras muito diferentes. Handlers bloqueantes rodam no RSE automaticamente, enquanto handlers assíncronos passam o RSE como executor para seus callbacks.

> ❌ **Anti-padrão — pools de threads ocultos dentro de uma requisição:** um handler cria seu próprio pool para trabalho paralelo dentro de uma mesma requisição. **Por que as pessoas fazem isso:** o paralelismo dentro de uma requisição é uma forma natural de acelerá-la, o que o artigo reconhece como legítimo. **Consequência:** essas threads "não são contadas no limite de concorrência", de modo que o processo pode exceder o limite que acredita estar impondo. **Correção:** a resposta do artigo é que o serviço é responsável por dimensionar esse pool, então a equipe precisa contabilizá-lo.

## Resultado: incidente de sobrecarga causada por tenant
O primeiro estudo de caso compara dois eventos de sobrecarga em produção em um serviço importante do início do caminho de requisições. Um ocorreu antes de o AAC ser ativado e outro depois da sua implantação. Em ambos, a sobrecarga veio principalmente do excesso de tráfego de um único tenant. O artigo usa esse par para testar o quão bem o AAC contém a sobrecarga causada por tenants.

### Cenário do incidente
Os dois incidentes envolveram o mesmo serviço e o mesmo tipo de causa de sobrecarga, o que leva os autores a considerá-los comparáveis. O artigo descreve os incidentes como "semelhantes", mas os relata como dois eventos separados, e não como um experimento controlado.

> 🔎 Contexto adicional: dois incidentes reais diferem em composição de tráfego, horário do dia e outros fatores, de modo que uma comparação antes e depois é uma evidência observacional. Os números do artigo são fortes, mas não constituem um teste isolado do AAC sozinho.

### Antes do AAC
A carga de um tenant degradou a disponibilidade e a latência de cauda para todos os tenants. Tanto os clientes causadores quanto os não causadores viram taxas de rejeição mais altas e latência de requisição maior. Nesse incidente, o serviço compartilhado não tinha mecanismo que separasse a causa da sobrecarga de suas vítimas.

### Disponibilidade para tenants não causadores
Sem o AAC, os tenants não causadores tiveram disponibilidade de 91.43% no incidente comparável. Com o AAC, a disponibilidade geral deles foi de 99.79%. O resumo do artigo é que o AAC "pode impor justiça sob sobrecarga real", protegendo a disponibilidade dos tenants que não geravam o excesso.

### Latência de cauda
O artigo relata a latência como p90 de latência atendida, ou seja, o tempo de resposta abaixo do qual ficam 90% das requisições atendidas. Para os tenants não causadores, a latência p90 caiu de 327 ms para 52 ms. O resultado é que os tenants que não eram a causa viram uma grande melhora na capacidade de resposta, e não apenas no fato de as requisições terem sucesso.

### Depois do AAC
O AAC reduziu a concorrência efetiva para proteger a saúde do processo. Ao mesmo tempo, a justiça no nível do tenant garantiu que as rejeições recaíssem principalmente sobre o tenant causador. O artigo apresenta isso como o mecanismo que preservou a qualidade do serviço para todos os demais.

## Resultado: expansão da concorrência durante um pico
O segundo estudo de caso mostra o AAC elevando seu limite quando há capacidade disponível. É o contraponto do primeiro caso, em que o AAC reduziu o limite. Os autores afirmam o ponto diretamente: o AAC "pode, portanto, expandir a concorrência com segurança quando há capacidade disponível, e não apenas reduzi-la durante a sobrecarga."

### Teto de concorrência estático
Antes do AAC, um limite de concorrência configurado estaticamente funcionava como um teto rígido. Assim que as requisições ativas o alcançavam, o servidor começava a rejeitar tráfego. Isso podia afetar endpoints não relacionados ao pico, mesmo que os pods conseguissem processar com segurança mais trabalho. O problema é o mesmo descrito na seção de limites estáticos: o número era fixo, enquanto a capacidade não era.

### Expansão com sinal de saúde
No estudo de caso, um serviço crítico enfrentou um pico repentino em um único endpoint de API, mas seus pods permaneceram saudáveis e com capacidade ociosa. Os sinais de hiccup saudáveis da JVM permitiram ao AAC elevar a concorrência máxima de cerca de 100 para 750 requisições por pod. A concorrência ativa então subiu acima de 300 requisições por pod, sem rejeições desnecessárias. O resultado descrito no artigo é que o serviço absorveu o pico, a latência dos pods permaneceu baixa e os endpoints não relacionados continuaram funcionando normalmente.

## Conclusão e encerramento
A conclusão reafirma o argumento em três frases. A limitação de taxa distribuída é a primeira defesa, e o AAC protege cada instância a partir da sua própria saúde e carga de trabalho. O desenho combinado permite que os serviços descartem trabalho sob estresse, expandam-se quando há capacidade e mantenham a sobrecarga restrita ao tenant que a provoca. Os parágrafos finais convidam os leitores a se juntar à equipe de engenharia da Databricks, e a última linha é um convite para assinar o blog.

### Proteção em camadas
O modelo do artigo tem duas camadas. A limitação de taxa distribuída limita o tráfego na borda e entre serviços. O AAC limita a concorrência dentro de cada processo, com base no que aquele processo está fazendo. Nenhuma das camadas, sozinha, cobre tanto a taxa global quanto a saúde local, e é por isso que os autores mantêm as duas.

## 🧠 Modelos mentais
### Conte o custo, não a requisição
**O modelo:** uma contagem de requisições não mede a carga, porque uma operação cara pode custar tanto quanto muitas operações baratas. A proteção deve se basear no trabalho que o processo está de fato realizando.
**Como aplicar:** ao dimensionar um limite, pergunte quanto CPU e memória custa uma única requisição e se um limite baseado em contagem deixaria passar uma rajada cara.

### Capacidade é um alvo em movimento
**O modelo:** a capacidade de uma réplica muda com pausas de GC, throttling e dependências lentas. Um limite fixado antecipadamente não consegue acompanhá-la.
**Como aplicar:** escolha um sinal de tempo de execução que mostre que o processo está sob estresse, como o atraso de agendamento, e deixe o limite reagir a esse sinal, e não a uma constante.

### Enfileire pelo consumo recente, não pela chegada
**O modelo:** quando a capacidade se libera, a próxima requisição deve vir do tenant que menos usou capacidade recentemente. Quanto mais um tenant consumiu ou comprometeu, mais tarde suas requisições são atendidas.
**Como aplicar:** acompanhe o uso recente e em andamento de cada tenant e use isso para ordenar a fila. Mantenha um timeout e encurte-o quando a fila não estiver se esvaziando.

### Limite apenas quando não estiver saudável
**O modelo:** um servidor saudável não deve limitar ninguém, mesmo que alguns tenants usem mais. A justiça se aplica apenas quando o processo está sob estresse.
**Como aplicar:** condicione a rejeição baseada em justiça a um sinal de saúde, para que um sistema saudável permaneça work-conserving.

## 🔑 Principais conclusões
- Limites estáticos por contagem de requisições são uma proteção ruim para serviços compartilhados: rejeitam tráfego barato quando baixos e deixam passar rajadas caras quando altos.
- A capacidade muda em tempo de execução com pausas de GC, throttling de CPU, nós degradados e dependências lentas, então o limite de concorrência deve acompanhar um sinal de saúde local.
- O AAC usa o atraso de agendamento da JVM, amostrado a cada poucos milissegundos, para reduzir o limite sob estresse e elevá-lo quando o processo está saudável e perto do limite.
- A justiça é definida pelo método RPC e pelo ID do tenant, e o trabalho na fila é ordenado pelo uso recente e em andamento da capacidade de cada tenant, com a prioridade de tráfego como uma entrada adicional.
- Cada requisição admitida roda no seu próprio Request Scoped Executor, de modo que o limite de concorrência também limita o uso de threads, desde que o handler respeite o contrato.
- Em um incidente de sobrecarga, a disponibilidade dos tenants não causadores passou de 91.43% para 99.79%, e sua latência p90 caiu de 327 ms para 52 ms.
- Em um pico de tráfego, o AAC elevou o teto de concorrência de cerca de 100 para 750 requisições por pod e absorveu mais de 300 requisições ativas por pod sem rejeições desnecessárias.

## 🏛️ Para Kenji
Esta é a sua interpretação, não a do autor. O artigo é um caso concreto de uma decisão de arquitetura transversal: o isolamento entre tenants é colocado no framework RPC compartilhado, de modo que todo serviço o recebe por padrão, e o compromisso está entre proteção de configuração zero e o framework ser dono do comportamento. Para o seu trabalho de arquitetura, a pergunta que ele levanta é: quais serviços compartilhados do seu próprio ambiente manteriam disponíveis os tenants não causadores diante do pico de um único tenant, e qual sinal de tempo de execução os faria descartar carga?

## 📚 Plano de leitura
### A partir do artigo
- O artigo não cita links. Ele se refere a um post anterior sobre limitação de taxa distribuída, que não está linkado no texto. Leia as seções do próprio artigo sobre o Hiccup Sampler e o Request Scoped Executor, pois é ali que o design é especificado.

### Para aprofundar
- concurrency-limits, da Netflix — o trabalho de concorrência adaptativa que o artigo credita; leia para comparar um circuito de concorrência com o do AAC.
- LinkedIn Hodor — a origem de usar o atraso de agendamento da JVM como sinal de sobrecarga, base do Hiccup Sampler do AAC.
- WeChat DAGOR — como a prioridade de tráfego é propagada pelas fronteiras de serviço, origem da entrada de prioridade do AAC.
- Meta "Fail at Scale" — o raciocínio por trás do uso de CoDel para manter as filas se esvaziando.
- Uber Cinnamon — uma arquitetura publicada de descarte adaptativo de carga que, segundo o artigo, chegou a um design semelhante.
- Trabalho da Amazon sobre equidade em sistemas multi-tenant — a base para tratar a identidade do tenant como entrada de admissão.
- Gerenciamento de filas CoDel (Controlled Delay) — o algoritmo por trás da regra de timeout de fila; uma referência adicionada aqui, não citada no artigo.

## 🔗 Conceitos
- [Limite adaptativo de concorrência](/pt-br/concepts/backend-systems/adaptive-concurrency-limit.md)
- [Falha em cascata](/pt-br/concepts/backend-systems/cascading-failure.md)
- [Pressão de GC](/pt-br/concepts/backend-systems/gc-pressure.md)
- [Latência, vazão e latência de cauda](/pt-br/concepts/backend-systems/latency-throughput.md)
- [Disponibilidade e confiabilidade](/pt-br/concepts/backend-systems/availability-reliability.md)
- [Controle de admissão](/pt-br/concepts/backend-systems/admission-control.md)
- [Load shedding](/pt-br/concepts/backend-systems/load-shedding.md)
- [Gateway de IA](/pt-br/concepts/ai-ml/ai-gateway.md)
- [Microservices](/pt-br/concepts/architecture/microservices.md)
- [Limitação de taxa (rate limiting)](/pt-br/concepts/backend-systems/rate-limiting.md)
