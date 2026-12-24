---
type: Article Summary
title: Construindo um Ads Entity Graph em tempo real
description: O Ads Entity Graph da Netflix espelha entidades federadas no Neptune, permitindo
  travessias entre entidades que o GraphQL não consegue expressar.
resource: https://netflixtechblog.com/building-a-real-time-ads-entity-graph-68e747e53371
tags:
- data
- change-data-capture
- event-driven-architecture
- idempotency
- knowledge-graph
- ontology
- rdf-triple
- consistency-models
- batch-stream-processing
- data-model
- data-warehouse-lake-lakehouse
- latency-throughput
- scalability
- coupling-cohesion
- value-object
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-24T06:47:00-03:00'
sources:
- resource: https://netflixtechblog.com/building-a-real-time-ads-entity-graph-68e747e53371
  title: Building a Real-Time Ads Entity Graph
  author: Gerard Taylor, George Pesmazoglou, Alejandro Quesada and Nathaniel Navarro
status: stable
source_url: https://netflixtechblog.com/building-a-real-time-ads-entity-graph-68e747e53371
source: Netflix Tech Blog
source_type: medium
published: '2026-12-21'
domain: data
concepts:
- change-data-capture
- event-driven-architecture
- idempotency
- knowledge-graph
- ontology
- rdf-triple
- consistency-models
- batch-stream-processing
- data-model
- data-warehouse-lake-lakehouse
- latency-throughput
- scalability
- coupling-cohesion
- value-object
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/440baf74172d81c1a43ad56ca834e8b3
lang: pt-br
translation_of: /notes/data/2026-12-24-building-a-real-time-ads-entity-graph.md
---

## 🎯 Tese central
A Netflix construiu um espelho de grafo em tempo real e pré-computado de suas entidades de Anúncios, alimentado por um pipeline independente para cada tipo de entidade. Assim, perguntas entre entidades que o schema GraphQL federado não consegue expressar se tornam uma única travessia.

## 🧭 Por que o autor escreveu
Perguntas de Anúncios como "quais line items estão abaixo do ritmo previsto neste trimestre" atravessam contas, campanhas e line items que pertencem a times diferentes, e o schema GraphQL só aponta para baixo. Por isso, respondê-las exige muitas chamadas a serviços ou simplesmente não é possível. Se a tese se sustentar, um grafo navegável derivado das fontes pode responder essas perguntas em uma única chamada, enquanto os serviços donos mantêm suas fronteiras.

## O problema: perguntas que cruzam fronteiras de entidades
O domínio de Anúncios tem cerca de 100M de relacionamentos entre 245 tipos de entidade e cerca de 65M de instâncias de entidade. Um anunciante compra por meio de uma ou mais contas de anúncios. Cada conta tem campanhas, que são os contratos que definem o que o anunciante comprou. Cada campanha se divide em line items, as unidades que são segmentadas, precificadas e entregues. Cada entidade é fácil de descrever isoladamente, mas as perguntas mais importantes atravessam várias delas:

- Quais line items deste anunciante estão abaixo do ritmo planejado neste trimestre?
- Quais anunciantes têm line items em risco de entrega abaixo do previsto neste trimestre?
- Se uma campanha mudar, o que mais muda junto com ela?

Essas entidades pertencem a times diferentes e são expostas pelo Gateway GraphQL Federado (GQL) da Netflix. Isso traz vantagens e desvantagens. Os limites de serviço e a natureza unidirecional do GQL tornam a segunda pergunta difícil, porque ela inverte a hierarquia de entidades.

**Figura 1 (legenda).** Hoje, a árvore de entidades no GQL só aponta para baixo (à esquerda). Perguntas como "quais anunciantes têm line items em risco?" precisam de arestas que possam ser percorridas nos dois sentidos (à direita).

Encontrar um ponto de partida também é difícil. Pode exigir muito processamento por causa do padrão N+1 no motor de consultas e, às vezes, é praticamente impossível sem jogar um jogo de Boggle ou Twister, como se vê ao ir do line item até o anunciante. O que a equipe precisava era de uma forma de percorrer entidades em qualquer direção, filtrar, agregar e buscar em um grafo pré-computado fatia de Anúncios do Gateway GQL Federado.

> 🔎 Contexto adicionado: O padrão N+1 ocorre quando uma consulta faz uma requisição para obter uma lista e depois mais uma requisição para cada item, de modo que o total de chamadas cresce com o tamanho dos dados. Aqui, ele descreve como o gateway resolve uma pergunta que percorre muitas entidades.

**Figura 2 (legenda).** Percorrer as arestas vermelhas responde à pergunta invertida em uma única travessia.

A alternativa natural é estender cada tipo com uma referência ao outro, por exemplo adicionando uma referência de line item aos anunciantes, mesmo que o schema federado permita isso. O autor argumenta que isso se torna proibitivamente caro quando as entidades estão a vários saltos de distância. Traz sobrecarga de coordenação humana, contratos ocultos entre camadas e novos acoplamentos no armazenamento e nos serviços. Em um ambiente em que o negócio muda rapidamente, essa forma de expressar uma ontologia não escala e vai contra o princípio central da Netflix de estar altamente alinhada e fracamente acoplada.

> ❌ **Anti-padrão — cruzar referências entre entidades no schema federado:** Adicionar uma referência de um tipo próprio para outro tipo próprio, para que as duas direções possam ser consultadas. **Por que as pessoas fazem isso:** Parece a forma mais direta de responder a uma pergunta entre entidades dentro da API existente. **Consequência:** O custo de coordenação cresce entre os times, surgem contratos ocultos e o armazenamento e os serviços ficam acoplados. **Correção:** Manter o schema de cada dono como está e construir uma representação navegável separada, derivada das fontes.

## Apresentando o Ads Entity Graph
O Ads Entity Graph é uma plataforma centrada em entidades para leituras e escritas sobre um cluster Amazon Neptune. Hoje ele contém 245 tipos de entidade, cerca de 65M de vértices e cerca de 100M de arestas (cerca de 165M elementos de grafo). Ele absorve até cerca de 8k upserts de elementos por segundo, somando todas as entidades, e fica a alguns segundos atrás de suas fontes. A equipe espera que ele cresça 10x. É um espelho consultável dos datastores de fonte da verdade, não um substituto deles, e é otimizado para travessia e acesso seguro. O autor aponta uma solução semelhante no espaço de busca. O post cobre como o grafo em tempo real é construído. O próximo post cobre uma camada de consulta que permite que pessoas e agentes façam perguntas em linguagem natural.

## Construindo o grafo
O Ads Entity Graph é armazenado no Amazon Neptune como um grafo de propriedades rotulado (LPG) e consultado com Gremlin. O Neptune tem uma arquitetura de escritor único, então o escritor precisa escalar verticalmente. Seus leitores podem escalar horizontalmente até 15 réplicas de leitura. O autor diz que isso se encaixa na carga atual e na previsão. As escritas são um fluxo constante de upserts de captura de dados de alteração (change data capture, CDC), com rajadas ocasionais de backfill, e as leituras vêm de muitos serviços e agentes ao mesmo tempo.

### Grafo de propriedades rotulado (LPG)
Um LPG armazena vértices e arestas, cada um com um rótulo e um conjunto de propriedades chave-valor, de modo que um nó, como uma campanha, e uma relação, como "pertence a", carregam dados nomeados. Isso favorece a travessia porque as arestas são elementos de primeira classe e podem ser percorridas nos dois sentidos. O artigo o usa porque o grafo é construído a partir de muitos tipos de entidade com campos próprios. Cada vértice e aresta corresponde a um conceito no modelo de domínio, que define seu rótulo e os nomes de suas propriedades.

### Gremlin
Gremlin é a linguagem de travessia usada para consultar e escrever no grafo. Uma consulta é uma cadeia de passos que se movem de vértices para arestas e de volta, filtrando e agregando pelo caminho. As escritas também são expressas como passos, e isso é o que permite que o destino do grafo use operações de merge idempotentes.

> 🔎 Contexto adicionado: Gremlin faz parte do projeto Apache TinkerPop, que define uma linguagem comum de travessia de grafos entre bancos de dados de grafos. O Neptune o suporta como uma de suas linguagens de consulta.

### Arquitetura de escritor único
O Neptune tem um único escritor, então todas as escritas passam por um nó. Adicionar réplicas de leitura ajuda as leituras, mas a vazão de escrita só cresce tornando o escritor maior. O autor aponta o escritor único como algo a observar, já que o grafo se torna uma dependência compartilhada.

**Figura 3 (legenda).** Um único enriquecimento alimenta dois destinos, então Iceberg e Neptune recebem registros idênticos. Cada entidade tem seu próprio pipeline do Data Mesh, que é a plataforma da Netflix para movimentação e processamento de dados. O pipeline tem uma fonte CDC, um processador de enriquecimento GraphQL e os dois destinos.

**O tempo real é uma restrição de design**

Decisões de anúncios são tomadas em prazos curtos, então os dados usados para fundamentá-las devem refletir o estado atual o mais de perto possível. A equipe escolheu um pipeline de escrita orientado a eventos em vez de lotes temporais. As alterações fluem dos sistemas de origem para o grafo continuamente, normalmente chegando em cerca de 3s de ponta a ponta, em vez de horas. O autor é preciso sobre o que esse "tempo real" garante e o que não garante.

- **O grafo é eventualmente consistente.** As alterações nas fontes da verdade levam tempo para aparecer no grafo. Quando as atualizações chegam mais rápido do que o pipeline consegue processar, um backlog se acumula e o grafo fica mais atrasado, tipicamente durante um backfill. Com capacidade e tempo suficientes, o pipeline alcança. Para uma entidade, as novas alterações chegaram com P50 de 3s e P99 de 10s.

### Pipeline de escrita orientado a eventos
Cada alteração na fonte é emitida como um evento, e um pipeline consome o evento, enriquece-o e o escreve nos destinos. Nada é agrupado em lotes por agenda, então a latência é definida pelo tempo de processamento e pelas filas, e não por uma janela de lote. O custo é que o consumidor precisa lidar com rajadas e novas tentativas, e é por isso que escritas idempotentes importam mais adiante.

### Consistência eventual
Consistência eventual significa que, depois que as escritas param, todas as réplicas ou cópias derivadas convergem para o mesmo estado, mas as leituras podem ver dados mais antigos nesse meio tempo. Aqui, o grafo é uma cópia derivada que fica atrás de suas fontes. O atraso é pequeno sob carga normal, pode crescer durante um backfill e diminui quando a capacidade excede a taxa de chegada. Equipes que usam esse grafo devem declarar o atraso esperado, por exemplo o P50 de 3s e o P99 de 10s citados aqui.

**Figura 4 (legenda).** A capacidade do pipeline é aproximadamente a concorrência dividida pelo tempo que cada slot fica ocupado, então um destino lento pode limitar a vazão tanto quanto uma API lenta (ou seja, C ≈ N / (L̄ + S̄eff)). C é a capacidade estimada de processamento do pipeline, em eventos/s. N é a concorrência dos processadores; L̄ é o tempo médio de processamento da API; S̄eff é o tempo médio adicional em que um slot de processador permanece ocupado esperando o flush do lote e a conclusão no destino. O tempo está em segundos.

**Figura 5 (legenda).** Medido em relação ao modelo da Figura 4 para uma entidade sem rótulo ao longo de 24 horas: a carga atinge o pico de 22.8 eventos/s, perto da capacidade máxima de 24.5 e acima do nível seguro de 19.6 (ou seja, Csafe = C * 80%). Assim que a capacidade máxima é excedida, um backlog começa a se formar. Um evento se expande em N elementos de grafo (vértices e arestas).

**Figura 6 (legenda).** Para obter L̄, precisamos olhar a latência média das chamadas de enriquecimento GQL. A visualização mostra a latência dessas chamadas de enriquecimento (P50, P90, P99) para a entidade sem rótulo da Figura 5.

### Modelo de capacidade do pipeline
A capacidade é modelada como concorrência dividida pelo tempo médio em que um slot fica ocupado. O tempo ocupado inclui a chamada à API e o tempo extra em que um slot espera o flush do lote e a conclusão no destino. No exemplo, a carga de pico da entidade, 22.8 eventos/s, fica logo abaixo do máximo de 24.5 eventos/s e acima do nível seguro de 19.6 eventos/s, que corresponde a 80% da capacidade. A lição é que a espera no destino conta tanto quanto a latência da API, então um destino lento pode limitar a vazão mesmo quando a API é rápida.

- **O grafo não é a fonte da verdade.** Nenhuma entidade no grafo pertence a ele. Essa é uma fronteira deliberada: o grafo pode ser otimizado para travessia sem assumir a responsabilidade de ser a fonte autoritativa. Por isso, o grafo pode ser reconstruído a partir de eventos. Como ele espelha as fontes, precisa aplicar o mesmo rigor de autorização dos sistemas de fonte da verdade, então deve conter um superconjunto das relações autoritativas necessárias para tomar uma decisão de autorização.

> ❌ **Anti-padrão — tratar o grafo como fonte da verdade (implícito na fronteira do artigo):** Deixar o grafo derivado se tornar o lugar onde os dados de uma entidade são escritos ou passam a pertencer. **Por que as pessoas fazem isso:** Um grafo central parece um lugar conveniente para guardar tudo. **Consequência:** O grafo passa a carregar toda a responsabilidade de um armazenamento autoritativo, o que tira a liberdade de otimizá-lo apenas para travessia e autorização. **Correção:** Manter o armazenamento de cada dono como autoritativo e derivar o grafo dos eventos dele.

### Espelho, não sistema de registro
Um espelho é uma cópia derivada otimizada para um uso diferente do original. Aqui, o grafo é otimizado para travessia e autorização, enquanto os serviços donos continuam autoritativos. Como o espelho pode ser reconstruído a partir de eventos, um grafo corrompido ou perdido é um problema de reconstrução, não de perda de dados.

## Entidades e o modelo
A Netflix roda grande parte do seu negócio com GraphQL. Cada time expõe seus dados por meio do seu próprio serviço GQL (DGS), e uma camada de federação os compõe em uma única API, na qual o estado atual completo de uma entidade pode ser montado a partir de vários serviços. A Unified Data Architecture (UDA) da Netflix transforma o schema de cada serviço em um modelo de domínio formal, escrito em RDF. O modelo captura o que cada tipo é, como ele é identificado e como se relaciona com outros tipos. Depois que um tipo é modelado, ele pode ser projetado em qualquer representação que um sistema precise: a consulta GQL que o busca, o schema Avro da tabela Iceberg que armazena seu histórico e os elementos de grafo que o representam.

A federação já tem o conceito de entidade: um tipo com uma chave que permite a qualquer serviço resolvê-lo. No modelo UDA, cada entidade se torna um conceito com chave, e é isso que o post quer dizer com entidade: um objeto de negócio com identidade própria, como um anunciante, uma conta de anúncios ou um line item. Todo o resto depende das entidades. Alguns valores não têm chave e só fazem sentido dentro do seu pai, como um endereço; estes são tipos de valor. Outros são referências a outras entidades, como a conta de anúncios à qual um line item pertence.

A entidade também é a unidade de ingestão. Um pipeline ingere uma pequena árvore enraizada em uma entidade: seus próprios campos, seus valores complexos por completo e apenas as chaves das entidades que ela referencia. O grafo completo é muitas dessas árvores unidas onde a referência de uma entidade coincide com a chave de outra. Cada tipo de entidade no domínio de Anúncios recebe seu próprio pipeline pequeno e declarativo no Data Mesh, em vez de um único job de ingestão monolítico. Uma mudança ruim na projeção de uma entidade não pode corromper a de outra, e um tipo de entidade pode ser adicionado, alterado ou desativado sem tocar no restante.

> ❌ **Anti-padrão — um único job de ingestão monolítico:** Ingerir todos os tipos de entidade por meio de um único job. **Por que as pessoas fazem isso:** É uma coisa só para construir e implantar. **Consequência:** Uma mudança ruim na projeção de uma entidade pode corromper as demais, e toda mudança afeta tudo. **Correção:** Usar um pipeline declarativo pequeno por tipo de entidade, derivado do modelo.

O mesmo modelo guia todos os pipelines de ponta a ponta. Quando uma entidade é reconhecida como um subgrafo do modelo, ele é usado para gerar a consulta de enriquecimento, o schema da tabela Iceberg, os rótulos de vértices e arestas, os IDs de vértices e arestas, os campos que o pipeline possui e os nomes pelos quais o lado de leitura consulta. Qualquer conceito do modelo pode ser integrado programaticamente como um novo pipeline independente, sem afetar os demais.

### Entidade
Uma entidade é um objeto de negócio com chave e identidade própria, e o tipo com chave é a unidade de ingestão, enriquecimento, armazenamento e consulta. Um pipeline é construído em torno de uma entidade e referencia outras entidades apenas por chave. Isso mantém os dados de cada entidade pertencendo a um único time e faz do grafo uma junção de árvores com chave.

### Tipo de valor
Um tipo de valor não tem chave e existe apenas dentro da sua entidade pai, então não tem identidade própria. No exemplo, Flight é um tipo de valor sob Campaign e é armazenado como um vértice sob sua campanha. Tipos de valor são enriquecidos inline com o pai, o que os mantém consistentes com ele.

### Identificador: @key versus @primaryKey
A federação GraphQL usa @key como chave de busca, mas um tipo pode ter várias chaves, então @key sozinho não identifica uma entidade. A equipe adicionou uma anotação separada, @primaryKey. A chave da fonte CDC, o argumento da consulta de enriquecimento e os IDs dos nós e arestas do grafo derivam todos dessa chave primária.

> ❌ **Anti-padrão — usar @key como identificador:** Tratar a chave de busca da federação como a identidade da entidade. **Por que as pessoas fazem isso:** A federação já a fornece, então parece suficiente. **Consequência:** Um tipo com várias chaves não tem uma identidade única, então a chave CDC, o argumento de enriquecimento e os IDs do grafo podem divergir. **Correção:** Declarar um único @primaryKey por entidade e derivar tudo a partir dele.

O exemplo abaixo mostra dois serviços. O serviço de contas é dono de AdAccount, que já está no grafo e lista suas campanhas. O serviço de campanhas é dono de Campaign, que está sendo integrado. Flight não tem @key, então não tem identidade própria e existe apenas por meio da Campaign que o carrega.

```graphql
# Already in the graph: owned by the account service (other fields omitted)  
type AdAccount @key(fields: "id") @primaryKey(fields: "id") {  
  id: ID!  
  name: String  
  campaigns: [Campaign]  
}  
  
# Being onboarded: owned by the campaign service (other fields omitted)  
type Campaign @key(fields: "id") @primaryKey(fields: "id") {  
  id: ID!  
  name: String  
  flight: Flight  
}  
  
# Value Type  
type Flight {  
  startDateUTC: DateTime  
  endDateUTC: DateTime  
}
```

**O que isso faz:**
- `AdAccount` já está no grafo e lista suas campanhas, então o pipeline de contas só precisa saber que as campanhas são referenciadas por chave.
- Ambos os tipos declaram `@primaryKey(fields: "id")` ao lado de `@key`, o que marca a única identidade que o pipeline usa para chaves CDC, argumentos de enriquecimento e IDs do grafo.
- `Flight` não tem `@key` nem `@primaryKey`, então é escrito como um tipo de valor que pertence à sua `Campaign`, e não como uma entidade própria.

**O modelo de domínio**

A UDA transforma o schema em um modelo de domínio. O modelo abaixo é uma forma mais ampla do grafo e está escrito em Upper, a linguagem de modelagem de domínio. O pequeno vocabulário do Upper cobre classes, chaves, atributos e relacionamentos, e `graphql:name` liga cada conceito de volta ao schema GQL de onde veio.

```turtle
adscampaigns:Campaign  
      a              upper:DirectClass ;  
      graphql:name   "Campaign" ;  
      upper:primaryKey  ( adscampaigns:Campaign-id ) ;  
      upper:lookupKey ( adscampaigns:Campaign-id ) ;  
      upper:property adscampaigns:Campaign-id , adscampaigns:Campaign-name ,  
                     adscampaigns:Campaign-flight .  
  
  # id and name are defined the same way (flight points at Flight, below)  
  
  adscampaigns:Flight                         # no key: value type  
      a              upper:DirectClass ;  
      graphql:name   "Flight" ;  
      upper:property adscampaigns:Flight-startDateUTC, adscampaigns:Flight-endDateUTC .  
  
  # In the account model: AdAccount links to an entity owned by another model  
  adsaccounts:AdAccount-campaigns  
      a              upper:Relationship ;  
      graphql:name   "campaigns" ;  
      upper:class    adscampaigns:Campaign ;  
      upper:minCount 0 .
```

**O que isso faz:**
- `upper:DirectClass` declara `Campaign` como uma classe, e `upper:primaryKey` e `upper:lookupKey` apontam ambos para `Campaign-id`, o que espelha as anotações `@primaryKey` e `@key`.
- `Flight` é uma classe sem chave, então o próprio modelo registra que ele é um tipo de valor.
- `adsaccounts:AdAccount-campaigns` é um relacionamento pertencente ao modelo de contas que aponta para uma classe pertencente ao modelo de campanhas. É assim que uma aresta entre modelos é expressa, sem que nenhum dos dois importe o outro.

> 🔎 Contexto adicionado: RDF expressa fatos como triplas de sujeito, predicado e objeto, e o documento W3C RDF 1.1 Concepts define esse modelo. Upper e sua palavra-chave `a` seguem esse estilo, então `a` significa "é do tipo".

**Fonte**

Para integrar um tipo de entidade, a única entrada necessária é uma fonte de captura de dados de alteração (CDC). Ela precisa emitir a chave de uma entidade sempre que a entidade mudar, e precisa ser completa em termos de keyspace, ou seja, reproduzi-la desde o início emite cada chave pelo menos uma vez. Isso permite que um novo pipeline faça backfill por reprodução e, como os upserts são idempotentes, as reproduções são seguras para repetir.

**Enriquecimento**

Um processador de enriquecimento GraphQL, construído sobre o Flink, hidrata cada chave com dados da fonte da verdade, executando a consulta de enriquecimento da entidade contra a API federada. A consulta é uma projeção do modelo de domínio. Ela expande os tipos de valor inline e para em qualquer tipo que tenha chave própria, selecionando apenas essa chave. O fragmento gerado para AdAccount mostra que suas propriedades são enriquecidas, mas suas campanhas **não** são. As campanhas são retornadas apenas como referências stub.

```graphql
fragment AdAccountInstance on AdAccount {  
   __typename  
   id  
   name  
   # Generates Stubbed References to related Campaigns  
   campaigns { __typename id }  
}
```

**O que isso faz:**
- O fragmento seleciona os campos escalares da própria conta, `id` e `name`, de modo que o registro da conta fica totalmente enriquecido.
- `campaigns { __typename id }` seleciona apenas o nome do tipo e a chave de cada campanha referenciada, que é o stub que o pipeline de contas escreve.
- O comentário inline declara a intenção: as campanhas relacionadas são stubs, não registros completos, então o pipeline de contas nunca lê dados de campanha.

As campanhas são enriquecidas pelo próprio pipeline e pelo próprio fragmento. O tipo Campaign não sabe nada sobre a AdAccount que o referencia, então os dois ficam desacoplados.

```graphql
fragment CampaignInstance on Campaign {  
   __typename  
   id  
   name  
   # value type that is fully enriched on each campaign  
   flight { startDateUTC endDateUTC }  
}
```

**O que isso faz:**
- O fragmento busca os campos próprios da campanha e expande `flight` inline, porque `Flight` é um tipo de valor sem chave própria.
- O fragmento não menciona `AdAccount` em nenhum lugar, o que mantém o pipeline de campanhas independente do pipeline de contas.

> ❌ **Anti-padrão — enriquecer entidades com chave aninhadas inline (implícito nos fragmentos):** Expandir cada entidade referenciada dentro de uma única consulta de enriquecimento. **Por que as pessoas fazem isso:** Uma consulta grande parece mais simples do que vários pipelines. **Consequência:** Cada pipeline leria e escreveria dados pertencentes a outros times, o que os acopla e permite que a mudança de um dono quebre o grafo de outro. **Correção:** Parar em cada chave e deixar o pipeline da entidade dona enriquecer os próprios dados.

**O registro enriquecido**

Quando a fonte CDC emite a chave `c-1`, o processador de enriquecimento executa a consulta e produz o registro abaixo. Ele trafega como Avro e é mostrado aqui como JSON.

```json
{  
    "__typename": "Campaign",  
    "id": "c-1",  
    "name": "foo",  
    "flight": {   
      "startDateUTC": "2026-09-01T00:00:00Z",   
      "endDateUTC": "2026-10-01T00:00:00Z"   
    }  
}
```

**O que isso faz:**
- `__typename` e `id` identificam o registro como uma `Campaign` com chave `c-1`, que é a chave que todos os destinos a jusante usam.
- `name` é um escalar simples, e `flight` vem aninhado inline com suas duas datas, como se espera de um tipo de valor.
- As duas datas são timestamps UTC com o sufixo `Z`, o que mantém o registro não ambíguo para ambos os destinos.

**Destinos (sinks)**

O Data Mesh passa a saída enriquecida, como registros Avro, para dois destinos.

1. O destino Iceberg grava o registro no data warehouse para histórico, análise em lote e auditorias.
2. O destino Neptune é novo. Ele converte cada registro Avro em elementos de grafo de propriedades rotulado, consultando o modelo UDA para a forma. Cada registro se torna uma única requisição Gremlin idempotente, construída a partir de mergeV e mergeE, então as reproduções não precisam de coordenação. Em benchmarks, o escritor em uma instância r8g.24xlarge atingiu cerca de 130k elementos de grafo/s com tamanho de lote de 50. Regenerar o grafo inteiro do zero a uma taxa constante de 130k elementos/s, para cerca de 165M de elementos de Anúncios e sem contenção de upserts, levaria cerca de 21 minutos, assumindo sobrecarga zero no destino.

Ambos os destinos recebem os mesmos registros, então comparar as tabelas Iceberg com o Neptune é uma verificação de saúde determinística. Ela valida a simetria composicional e permite alguma tolerância para alterações em trânsito. A frequência da verificação pode ser ajustada por entidade, e o padrão é a cada 30 minutos. Como o destino Iceberg é mais maduro, a triagem de lacunas deve começar pelo destino Neptune.

**De Avro para um grafo de propriedades**

A conversão de Avro para LPG, que é o destino Neptune, é onde a maior parte da engenharia foi feita. Para cada registro, o destino de grafo precisa fazer quatro coisas.

- **Dar a cada vértice e aresta um ID determinístico e único.** O ID de uma entidade com chave é construído a partir do seu domínio, tipo e valores de chave, no formato `urn:nflx:uda:<domain>:<entity type>:<encoded key values>`, por exemplo `urn:nflx:uda:bfg_adscampaigns:Campaign:c-1`. O ID de um tipo de valor é construído a partir do seu pai e da sua posição, ou a partir de um hash do seu conteúdo quando ele está em uma lista. Uma aresta é nomeada pelos seus dois extremos e pelo seu rótulo. Como os IDs são determinísticos, as escritas são idempotentes, e reproduzir um evento não muda nada.
- **Mapear cada registro no modelo.** Cada campo é associado ao conceito que representa, o que determina os rótulos dos vértices, os nomes das propriedades e os tipos nativos. Campos tipados como union ou interface são resolvidos para o seu tipo concreto em tempo de execução.
- **Respeitar a propriedade e os limites.** Cada destino reescreve apenas os campos e relacionamentos que o modelo diz que ele possui, então uma exclusão remove apenas o que aquele pipeline escreveu. Uma referência a outra entidade se torna uma aresta para um vértice stub que contém apenas a chave da entidade. Escrever um stub nunca sobrescreve um vértice existente, então não importa se o stub ou o vértice completo do dono chega primeiro. Tipos GraphQL podem ser estendidos por outros serviços DGS, e essas extensões são integradas por pipelines separados. As atualizações precisam distinguir um tipo base da sua extensão e fazer upsert apenas dos campos relevantes.
- **Remover ruído.** Os usuários podem querer reduzir o grafo. Partes de uma entidade que não interessam podem ser cortadas, e registros inteiros que não são úteis podem ser descartados. A UDA atribui um URI único a cada conceito ou campo do seu modelo, então um usuário pode nomear um campo específico para descartar, ou uma entidade inteira para descartar quando esse campo tiver um determinado valor.

> ❌ **Anti-padrão — um stub que sobrescreve os dados do dono (implícito na regra de propriedade):** Escrever os campos da entidade referenciada a partir de um pipeline que conhece apenas a chave dela. **Por que as pessoas fazem isso:** Parece mais simples preencher com qualquer dado disponível. **Consequência:** Os dados do dono são substituídos por dados parciais, e o resultado depende da ordem de chegada. **Correção:** Escrever stubs apenas quando nenhum vértice existir, e deixar o pipeline dono escrever os campos completos.

## Um exemplo de ponta a ponta
O exemplo usa uma conta de anúncios, a-42, com duas campanhas, c-1 e c-2. O pipeline da conta é integrado primeiro e o da campanha depois, então a ordem importa: a conta se refere a campanhas que ainda não foram ingeridas. Em produção, os pipelines rodam lado a lado e processam milhares de eventos por segundo.

**Figura 7 (legenda).** Em t0 (ou tempo 0), o pipeline da conta é criado e, no backfill, a conta a-42 recebe upsert, o que também escreve um stub para cada campanha referenciada que ainda não existir. O stub contém a chave da campanha, então o pipeline da conta nunca toca nos dados da campanha.

**Figura 8 (legenda).** Em t1, antes de o pipeline da campanha ser criado e executado, as campanhas c-1 e c-2 existem apenas como chaves, e o vértice da conta a-42 já está completo.

**Figura 9 (legenda).** Em t2 e t3, o pipeline da campanha é criado e preenche os stubs das campanhas c-1 e c-2 sem tocar na conta. Os dois pipelines nunca precisam se coordenar.

**Figura 10 (legenda).** Em t4 e t5, as campanhas c-1 e c-2 foram enriquecidas. Com os dois pipelines rodando, esta fatia do grafo está completa. Flight não tem chave, então vive como um vértice sob sua campanha.

### Vértice stub
Um vértice stub contém apenas a chave de uma entidade e existe para que uma aresta possa apontar para uma entidade cujo dono ainda não foi ingerido. O pipeline que possui a entidade que referencia escreve o stub e nunca escreve os dados da entidade referenciada. Quando o pipeline do dono chega, ele preenche o vértice completo, e nada que já está em execução é tocado. É isso que permite que os pipelines iniciem em qualquer ordem.

### Pipelines independentes
Cada tipo de entidade roda como seu próprio pipeline, e dois pipelines nunca precisam se coordenar entre si. Cada um escreve apenas o que possui, e o grafo compartilhado é o resultado das escritas combinadas. O autor observa que o valor do grafo cresce com as conexões que esses pipelines criam.

Integrar uma entidade segue sempre o mesmo processo mecânico. Um time contribui com um novo pipeline a partir de uma fonte CDC existente e do modelo da entidade. A consulta de enriquecimento, o schema, os IDs e as arestas são todos derivados do modelo.

## O que isso trouxe
O domínio de Anúncios agora tem uma representação fisicamente conectada dos seus datastores de fonte da verdade: 245 tipos de entidade de muitos serviços, unidos por seus relacionamentos reais em um único grafo que normalmente fica a até cerca de 3s das suas fontes. Cada vértice e aresta é derivado do mesmo modelo UDA, então o grafo tem uma forma consistente. Como é um espelho, e não um sistema de registro, ele pode ser otimizado puramente para travessia e autorização.

Para o primeiro exemplo do autor, "quais line items deste anunciante estão em risco de entrega abaixo do previsto neste trimestre", o GraphQL exige pelo menos 4 chamadas de serviço (anunciante, depois conta, depois campanha, depois line item). Pelo Ads Entity Graph, a resposta são 1 chamada. A pergunta invertida, "quais anunciantes têm line items em risco de entrega abaixo do previsto neste trimestre", não pode ser expressa em GQL hoje, porque o schema só aponta para baixo. O grafo a responde em uma única travessia, sem pedir que os times donos assumam mais complexidade.

### Travessia de grafo versus fan-out de chamadas de serviço
O custo de uma pergunta não cresce mais com o número de serviços ou times que ela atravessa, então as leituras podem escalar em um único lugar. O trade-off é que o grafo se torna uma dependência compartilhada, e o escritor único do Neptune é algo que o time vai continuar observando. O próximo post cobre a camada de consulta que permite que pessoas e agentes façam perguntas em linguagem natural sem precisar aprender Gremlin ou o schema.

## Créditos
O artigo agradece a 17 colaboradores nomeados. É apenas uma seção de créditos e não traz conteúdo técnico.

## 🧠 Modelos mentais
### Entidade como uma árvore de ingestão
**O modelo:** Uma entidade é uma pequena árvore enraizada em um tipo com chave. Ela contém os campos próprios da entidade, seus tipos de valor por completo e apenas as chaves das entidades que referencia, e o grafo inteiro é formado por essas árvores unidas por chaves correspondentes.
**Como aplicar:** Ao integrar um tipo, escolha a raiz com chave e pare em cada outro tipo com chave. Verifique se cada referência é uma chave que o outro dono vai fornecer.

### Capacidade do pipeline como concorrência sobre tempo ocupado
**O modelo:** A capacidade é aproximadamente o número de slots de processadores concorrentes dividido pelo tempo que cada slot fica ocupado, e o tempo ocupado inclui a espera pelo destino, não apenas a chamada à API.
**Como aplicar:** Meça a latência da API e a espera no destino separadamente antes de escalar. Um destino lento pode limitar a vazão mesmo quando a API é rápida, e a carga de pico deve ficar abaixo do nível seguro, que é 80% da capacidade no artigo.

### Espelho, não sistema de registro
**O modelo:** Um grafo derivado pode conter tudo o que é necessário para travessia e autorização sem ser dono de nenhuma entidade. Como pode ser reconstruído a partir de eventos, pode ser otimizado livremente.
**Como aplicar:** Antes de adicionar um campo ao espelho, pergunte se o dono ainda mantém a cópia autoritativa e se o espelho pode ser reconstruído a partir de eventos.

### IDs determinísticos tornam as reproduções seguras
**O modelo:** Quando um identificador é derivado do domínio, do tipo e da chave, o mesmo evento sempre escreve o mesmo elemento, então uma reprodução não muda nada.
**Como aplicar:** Derive IDs de chaves de negócio, nunca da ordem de chegada ou de valores aleatórios, e faça de cada escrita um upsert.

## 🔑 Principais conclusões
- GraphQL federado aponta apenas para baixo, então perguntas inversas entre fronteiras de entidades precisam de uma representação separada e navegável, e não de referências cruzadas extras no schema.
- Tempo real aqui significa consistência eventual com um atraso típico de ponta a ponta de cerca de 3s, um P50 de 3s e um P99 de 10s para uma entidade, e um backlog se acumula sempre que as chegadas excedem a capacidade.
- A capacidade é modelada como concorrência dividida pelo tempo em que cada slot fica ocupado, incluindo as esperas no destino. No exemplo, o pico de 22.8 eventos/s ficou abaixo do máximo de 24.5 eventos/s e acima do nível seguro de 19.6 eventos/s.
- Cada entidade tem seu próprio pipeline declarativo do Data Mesh, e os stubs de vértice permitem que os pipelines rodem em qualquer ordem, sem coordenação.
- IDs determinísticos e escritas idempotentes de mergeV e mergeE tornam as reproduções seguras. No benchmark do autor, uma reconstrução completa de cerca de 165M de elementos a cerca de 130k elementos/s levaria cerca de 21 minutos, assumindo sobrecarga zero no destino.
- O custo de uma pergunta não cresce mais com os serviços que ela atravessa. O exemplo cai de 4 chamadas de serviço para 1 travessia.
- O trade-off é uma dependência compartilhada, e o escritor único do Neptune é a restrição que o autor vai observar.

## 🏛️ Para o Kenji
> 🔎 Esta é a sua interpretação, não a do autor. Em trabalho de arquitetura, um espelho derivado e otimizado para travessia, alimentado por pipelines por entidade, é uma forma de adicionar leituras entre domínios sem pedir que os times donos mudem suas APIs ou suas fronteiras. A questão em aberto é em que tamanho o grafo compartilhado deixa de ser um modelo de leitura e passa a ser uma dependência compartilhada, e quem governa o seu schema e as suas regras de autorização quando muitos times alimentam o grafo.

## 📚 Plano de leitura
### Do artigo
- [Como a Netflix escala sua API com a federação GraphQL, parte 1](https://netflixtechblog.com/how-netflix-scales-its-api-with-graphql-federation-part-1-ae3557c187e2) — o gateway federado ao lado do qual este grafo fica.
- [Como a engenharia de conteúdo da Netflix torna um grafo federado pesquisável](https://netflixtechblog.com/how-netflix-content-engineering-makes-a-federated-graph-searchable-5c0c1c7d7eaf) — a solução do espaço de busca com a qual o autor compara.
- [Data Mesh](https://netflixtechblog.com/data-mesh-a-data-movement-and-processing-platform-netflix-1288bcab2873) — a plataforma de pipelines na qual cada tipo de entidade roda.
- [Unified Data Architecture (UDA)](https://netflixtechblog.com/uda-unified-data-architecture-6a6aee261d8d) — de onde vêm o modelo de domínio e a linguagem Upper.
- [Amazon Neptune](https://aws.amazon.com/neptune/) — o armazenamento de grafo e seu design de escritor único.
- [Gremlin](https://tinkerpop.apache.org/gremlin.html) — a linguagem de travessia usada nas consultas.
- [Apache Iceberg](https://iceberg.apache.org/) — o formato de tabela por trás do destino de histórico.
- [Referência do Gremlin (mergeV e mergeE)](https://tinkerpop.apache.org/docs/current/reference/) — os passos de escrita idempotente usados pelo destino Neptune.
- [W3C RDF 1.1 Concepts](https://www.w3.org/TR/rdf11-concepts/) — a base de modelagem do modelo de domínio UDA.
- [Netflix DGS](https://netflix.github.io/dgs/) — o framework que cada time usa para seu serviço GraphQL.

### Para aprofundar
- Lei de Little e estimativas de capacidade de filas, para verificar de forma independente a fórmula de capacidade do pipeline.
- Escritas idempotentes e identificadores determinísticos em sistemas orientados a eventos, a base para reproduções seguras.
- Ontologias e modelagem RDF, para ler modelos Upper e raciocinar sobre relacionamentos.
- Processamento de streams com Apache Flink, o motor por trás do processador de enriquecimento.

## 🔗 Conceitos
- [Captura de dados de alteração (CDC)](/pt-br/concepts/data/change-data-capture.md)
- [Arquitetura orientada a eventos](/pt-br/concepts/architecture/event-driven-architecture.md)
- [Idempotência](/pt-br/concepts/backend-systems/idempotency.md)
- [Grafo de conhecimento](/pt-br/concepts/data/knowledge-graph.md)
- [Ontologia](/pt-br/concepts/data/ontology.md)
- [Tripla RDF](/pt-br/concepts/data/rdf-triple.md)
- [Modelos de consistência](/pt-br/concepts/backend-systems/consistency-models.md)
- [Processamento em lote vs. streaming](/pt-br/concepts/data/batch-stream-processing.md)
- [Modelo de dados (relacional, documento, grafo)](/pt-br/concepts/data/data-model.md)
- [Data warehouse, data lake e lakehouse](/pt-br/concepts/data/data-warehouse-lake-lakehouse.md)
- [Latência, vazão e latência de cauda](/pt-br/concepts/backend-systems/latency-throughput.md)
- [Escalabilidade (vertical e horizontal)](/pt-br/concepts/backend-systems/scalability.md)
- [Acoplamento e coesão](/pt-br/concepts/architecture/coupling-cohesion.md)
- [Objeto de valor (tipo de valor)](/pt-br/concepts/software-engineering/value-object.md)
