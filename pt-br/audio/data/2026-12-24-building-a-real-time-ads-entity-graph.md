---
type: Narration
title: Construindo um grafo de entidades de anúncios em tempo real
description: 'Episódio de áudio (cerca de 7 minutos) sobre a nota "Construindo um grafo de entidades de anúncios em tempo real".'
narrates: /notes/data/2026-12-24-building-a-real-time-ads-entity-graph.md
lang: pt-br
order: 2
est_minutes: 7
style: dialogue
notion_url: https://app.notion.com/p/440baf74172d81c1a43ad56ca834e8b3
translation_of: /audio/data/2026-12-24-building-a-real-time-ads-entity-graph.md
---
A: {Upbeat, curious, leaning in} Hoje o papo é "Building a Real-Time Ads Entity Graph", do Netflix Tech Blog, escrito por Gerard Taylor, George Pesmazoglou, Alejandro Quesada e Nathaniel Navarro. Por que quem trabalha com arquitetura deveria se importar? <short pause> Porque o artigo resolve um problema que toda plataforma grande enfrenta: perguntas que atravessam as fronteiras entre times.

B: {Calm, confident explanation with natural pauses} Exato. Os dados de anúncios da Netflix têm cerca de 245 tipos de entidade, uns 65 milhões de instâncias e perto de 100 milhões de relações entre elas. Algumas das perguntas mais úteis atravessam vários desses tipos. <short pause> Pega esta: quais anunciantes têm line items em risco de não entregar o que foi contratado neste trimestre?

A: {Skeptical, half smiling} Parece uma consulta simples. Por que a API não consegue responder direto?

B: {Calm, explanatory} |Uhum.| Parêntese rápido: GraphQL federado significa que cada time expõe a sua parte de uma mesma API, e o schema só aponta pra baixo. Partindo de um anunciante, dá pra chegar em contas, campanhas e line items. Voltar pra cima é a parte difícil. <short pause> Você acaba com muitas chamadas de serviço, ou sem um jeito limpo de fazer isso.

A: {Thinking aloud} Então a solução óbvia é adicionar referências nos dois sentidos?

B: {Firm, a little wary} Esse é o anti-padrão que o texto alerta. Até funciona com um salto só, mas quando as entidades ficam a vários saltos de distância, o custo de coordenação, os contratos escondidos e o acoplamento se acumulam. |Isso.|

A: {Curious, leaning in} Então o que eles construíram no lugar?

B: {Calm, confident explanation with natural pauses} Um grafo separado. Um espelho em tempo real e pré-calculado das entidades de Ads. Os serviços donos mantêm as suas fronteiras e os seus schemas, e o grafo é derivado dos dados deles. Aí uma pergunta que cruza entidades vira uma travessia só.

A: {Reflective} Então os donos continuam onde estão, e um grafo derivado responde perguntas que o schema não consegue. <short pause> Vamos ver como isso é construído.

B: {Upbeat, matter of fact} Bora. Ele é armazenado como um grafo de propriedades rotulado (labeled property graph) no Amazon Neptune. Parêntese rápido: é um grafo em que vértices e arestas carregam, cada um, um rótulo e propriedades chave-valor. Cada campanha é um vértice, e "pertence a" é uma aresta que dá pra percorrer nos dois sentidos. As consultas são escritas em Gremlin, uma linguagem de travessia feita de passos encadeados.

A: {Amused, half laughing} <chuckles> Percorrer arestas nos dois sentidos é exatamente o que o schema não consegue fazer.

B: {Calm, measured} Isso. Mas o Neptune tem um único escritor. As réplicas de leitura escalam até quinze, mas toda escrita passa por um nó só, então a vazão de escrita só cresce aumentando esse nó. O texto aponta isso como o ponto de atenção.

A: {Concerned} Então o grafo vira uma dependência compartilhada.

B: {Calm} Isso. <short pause> O que nos leva à atualidade dos dados, porque tempo real é uma restrição de design aqui.

A: {Curious, pressing} Qual o nível de tempo real? Decisões de anúncios precisam de dados atuais, mas nada é instantâneo.

B: {Careful, precise} Tipicamente uns três segundos de ponta a ponta. As mudanças entram como eventos. Parêntese rápido: em um design orientado a eventos, cada mudança na fonte é emitida como um evento, e um pipeline consome, enriquece e grava nos destinos. Ninguém espera uma janela de batch.

A: {Skeptical} Tipicamente, não sempre.

B: {Firm, precise} Isso. O grafo tem consistência eventual. Parêntese rápido: significa que, quando as escritas param, todas as cópias convergem, mas as leituras nesse meio-tempo podem ver dados mais antigos. Com carga normal, o atraso fica pequeno. Durante um backfill, um backlog se acumula. Para uma entidade, a mediana do atraso foi de uns três segundos, e o percentil 99 foi de dez. Esses são os números que um time deve citar. |É.|

A: {Thoughtful} Ok, então como os pipelines evitam se embaraçar uns com os outros?

B: {Calm, explaining} Um pipeline por tipo de entidade, cada um gravando só o que possui. Parêntese rápido: um vértice stub guarda apenas a chave da entidade, então uma aresta pode apontar para uma entidade cujo dono ainda não carregou. Gravar um stub nunca sobrescreve um vértice existente, então a ordem de chegada não importa.

A: {Surprised} Então o pipeline de contas pode rodar antes do pipeline de campanhas?

B: {Calm} |Uhum.| No exemplo deles, a conta chega primeiro e as campanhas da conta aparecem como stubs. Depois, o pipeline de campanhas preenche tudo. Os dois nunca se coordenam.

A: {Upbeat, practical} Onde isso aparece num sistema que eu projeto?

B: {Calm, confident} Em qualquer lugar em que vários times são donos de dados e você precisa de leituras entre domínios sem pedir que mudem suas APIs. O padrão é um espelho derivado e otimizado para travessias, alimentado por pipelines por entidade. Como o grafo espelha as fontes, um grafo corrompido ou perdido é um problema de reconstrução, não de perda de dados. IDs determinísticos tornam os replays seguros, então reconstruir a partir dos eventos é possível.

A: {Serious, leaning in} O que a gente deve tomar cuidado?

B: {Direct, measured} Três coisas. Primeiro, não faça do grafo a fonte da verdade. Os donos continuam sendo a autoridade. Segundo, não adicione referências cruzadas ao schema federado. Terceiro, não use um único job de ingestão monolítico, porque uma mudança ruim pode corromper todo o resto. <short pause>

A: {Wry} |Ah.| Então um pipeline por dono, sempre.

B: {Calm} Quase isso. Como o grafo espelha as fontes, ele precisa do mesmo rigor de autorização que elas têm. |Isso.| A capacidade também importa. Concorrência dividida pelo tempo ocupado, e o tempo ocupado inclui esperar pelo destino. Um destino lento pode limitar a vazão mesmo quando a API é rápida.

A: {Impressed, curious} Algum número sobre isso?

B: {Calm, precise} No exemplo deles, o pico de carga foi de 22,8 eventos por segundo. Isso fica logo abaixo do máximo de 24,5 e acima do nível seguro de 19,6, que são 80 por cento da capacidade.

A: {Warm, slower} <long pause> Resumo rápido. A Netflix manteve o schema de cada dono intacto e construiu um grafo separado, em tempo real, das entidades de Ads. Perguntas que cruzam entidades viram uma travessia em vez de várias chamadas. É de consistência eventual, em geral uns três segundos atrás, e é um espelho, não um sistema de registro. Os custos são uma dependência compartilhada e o único escritor do Neptune.

A: {Thoughtful, unhurried} Duas perguntas pra ruminar. Primeiro, por que o time evitou referências cruzadas no schema federado, mesmo o schema permitindo? Segundo, em que tamanho um grafo compartilhado deixa de ser um modelo de leitura e vira uma dependência compartilhada, e quem governa o schema dele?
