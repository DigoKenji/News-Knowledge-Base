---
type: Article Summary
title: 'Observabilidade Orientada por Ontologia: Construindo um Grafo de Conhecimento de Ponta a Ponta na Escala da Netflix'
description: Investigações de observabilidade ficam lentas porque os sistemas nunca concordam sobre as entidades, então um grafo de conhecimento compartilhado e tipado torna a análise de causa raiz consultável.
resource: https://medium.com/netflix-techblog/ontology-driven-observability-building-an-end-to-end-knowledge-graph-at-netflix-scale-421392cf5adf
tags:
- data
- knowledge-graph
- ontology
- data-model
- semantic-layer
- observability
- ai-agent
- multi-agent-orchestration
- structured-decision-model
- hallucination
- human-in-the-loop
- performance-regression
- rdf-triple
- etl-elt-pipeline
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-09T06:47:00-03:00'
sources:
- resource: https://medium.com/netflix-techblog/ontology-driven-observability-building-an-end-to-end-knowledge-graph-at-netflix-scale-421392cf5adf
  title: 'Ontology-Driven Observability: Building an End-to-End Knowledge Graph at Netflix Scale'
  author: Netflix Technology Blog
status: stable
source_url: https://medium.com/netflix-techblog/ontology-driven-observability-building-an-end-to-end-knowledge-graph-at-netflix-scale-421392cf5adf
source: Medium save
source_type: medium
published: '2026-10-16'
domain: data
concepts:
- knowledge-graph
- ontology
- data-model
- semantic-layer
- observability
- ai-agent
- multi-agent-orchestration
- structured-decision-model
- hallucination
- human-in-the-loop
- performance-regression
- rdf-triple
- etl-elt-pipeline
- load-shedding
selected_by: saved-backlog
content: member-session
complete: 'yes'
notion_url: https://app.notion.com/p/431baf74172d8110a1bac29623fb5c34
lang: pt-br
translation_of: /notes/data/2026-12-09-ontology-driven-observability-building-an-end-to-end-knowled.md
---

## 🎯 Tese central
A observabilidade de ponta a ponta na escala da Netflix é, sobretudo, um problema de modelagem de dados: quando as entidades operacionais são descritas em uma única ontologia compartilhada e legível por máquina, em um grafo de conhecimento, uma investigação vira uma consulta, e os agentes podem raciocinar sobre o mesmo vocabulário em vez de adivinhar.

## 🧭 Por que o autor escreveu
O artigo parte de uma regressão que faz a tela inicial levar cerca de 1,5 segundo a mais para renderizar, e de uma investigação de aproximadamente quatro horas, a maior parte gasta em reconstruir relações que os sistemas já conheciam, mas nunca registraram de forma legível. Se a tese se sustenta, o gargalo não é a falta de dados, e sim a falta de um acordo explícito sobre o que os dados se referem; é esse acordo que permite que agentes de IA trabalhem sem alucinar.

## Abertura: escala e o problema da agulha
Quando Jake Paul e Mike Tyson lutaram em novembro de 2024, a transmissão chegou a cerca de 65 milhões de streams simultâneos. Em um dia comum, a infraestrutura recebe mais de 2 bilhões de requisições e processa mais de 38 milhões de eventos de log em tempo real por segundo. Nessa escala, nenhuma equipe tem a visão completa e nenhum dashboard a mostra. Os autores descrevem encontrar a causa de um problema como procurar uma agulha no palheiro, numa selva escura, de olhos vendados, e o artigo trata dessa busca.

## As quatro horas antes de uma correção
O exemplo é uma regressão em que a tela inicial, uma lista de listas de filmes, passa a levar cerca de 1,5 segundo a mais para renderizar. Um alerta dispara, e a equipe precisa encontrar a causa e a correção. Os suspeitos podem estar em qualquer lugar: uma regressão no app cliente vinda de uma nova versão implantada ou de um teste A/B, load shedding na infraestrutura, ou uma consulta GraphQL retornando dados incorretos porque um serviço, seis saltos abaixo na cadeia, foi atualizado. Responder à pergunta "o que causou o problema?" exige percorrer o sistema inteiro e vasculhar cuidadosamente camadas de dados.

### Análise de causa raiz entre sistemas
A análise de causa raiz rastreia um sintoma de volta pelos componentes que poderiam tê-lo produzido. Aqui, o sintoma aparece em um único lugar, enquanto a causa pode estar a várias dependências de distância e em outra ferramenta. O ponto do artigo é que a dificuldade está na navegação, e não no cálculo: cada salto exige saber quem é dono de um componente, o que foi lançado recentemente e como os componentes estão conectados. A maior parte das quatro horas foi gasta nessa navegação, por isso é a parte que vale automatizar.

## A camada MELT
MELT significa Metrics (métricas), Events (eventos), Logs e Traces (rastreamentos). Os autores dizem que são o material bruto certo, e que cada um responde por aproximadamente um quarto da pergunta. A Netflix coleta os quatro e os unifica em uma única camada de dados de observabilidade, para que os engenheiros vejam em tempo real o que os usuários experimentam, como as aplicações se comportam e o que os serviços de backend estão processando e devolvendo. As duas figuras desta seção são citadas, mas o conteúdo delas não está no texto.

## A linha do tempo de uma investigação
As quatro horas da linha do tempo são recontadas. Muito pouco desse tempo foi gasto em computação pesada. A maior parte foi usada para reconstruir relações que os sistemas de observabilidade já conheciam, mas nunca tinham escrito de um jeito que uma pessoa ou uma máquina pudesse ler e descobrir.

## O desacordo por trás do problema
Por volta de 2023, o instinto natural seria mais dados ou dashboards melhores. Os autores dizem que ambos ajudam nas margens, mas nenhum resolve o que torna as investigações lentas. Em 2026, o instinto é trazer agentes, mas sem o contexto certo eles alucinam, e durante o plantão a equipe não pode deixar que uma análise imprecisa a leve na direção errada. O objetivo é "a agulha certa, não qualquer agulha".

Cada sistema é internamente coerente e externamente isolado. O Atlas, a plataforma de telemetria, conhece as aplicações e suas séries temporais. O Radar conhece os limiares e o histórico de disparos. O incident.io conhece as severidades e os responsáveis. O PagerDuty conhece as escalas de plantão. O Spinnaker sabe o que foi lançado e quando. O histórico do Slack sabe qual engenheiro resolveu um problema parecido no trimestre passado, de uma forma que nenhum motor de consulta consegue alcançar.

Os sistemas discordam sobre o que estão descrevendo. Uma aplicação em um sistema é um serviço em um segundo e um cluster em um terceiro, com nomes que diferem por um sufixo, uma convenção de capitalização ou um renomeio conhecido por poucas pessoas. Cruzar esses sistemas exige que alguém carregue o mapeamento na cabeça, e essa pessoa se torna o gargalo. A parte difícil da observabilidade de ponta a ponta é, portanto, um problema de modelagem de dados, e o que faltava era um acordo explícito, legível por máquina, sobre as entidades do mundo operacional.

> ❌ **Anti-padrão — mais dados ou dashboards melhores como solução:** adicionar telemetria ou painéis quando a lentidão vem de relações ausentes. **Por que as pessoas fazem isso:** é a resposta familiar a uma lacuna de observabilidade, e cada acréscimo parece progresso. **Consequência:** segundo o artigo, nenhuma das duas opções "resolve o que torna essas investigações lentas", então o tempo de investigação continua praticamente o mesmo. **Correção:** modelar primeiro as entidades e suas relações, e só depois associar dados a elas.

## A ontologia
O acordo tem um nome: ontologia, uma especificação formal dos tipos, das propriedades que eles carregam e dos relacionamentos que podem ter. Sua unidade é a tripla, um fato escrito como sujeito, predicado e objeto. O exemplo abaixo codifica fatos sobre uma aplicação e um incidente.

```javascript
api-gateway   rdf:type       ops:Application .
api-gateway   ops:ownedBy    "Team Bedrock" .
api-gateway   ops:deployedIn "us-east-1" .

INC-5377      rdf:type       ops:Incident .
INC-5377      ops:affects    api-gateway .
INC-5377      ops:severity   "SEV 2" .
```

**O que isso faz:**
- Cada linha é um fato (sujeito, predicado, objeto), então o bloco codifica seis fatos.
- `rdf:type` dá a cada entidade um tipo, o que permite que consultas e validações tratem as entidades de forma consistente.
- `ops:ownedBy` e `ops:deployedIn` colocam dono e localização na aplicação, informações que antes ficavam em outras ferramentas.
- `ops:affects` liga o incidente à aplicação, a aresta que permite que uma consulta vá de incidentes para aplicações.
- O prefixo `ops:` é um namespace compartilhado, um por domínio operacional no desenho dos autores.

O ganho: "Quais incidentes afetaram aplicações de propriedade do Team Bedrock em us-east-1?" vira uma única consulta, no lugar de procurar incidentes, Spinnaker e Radar separadamente. Os autores chamam a camada de Observability Ontology: o esquema, o conjunto de regras e o acordo compartilhado para entidades como aplicações, serviços, incidentes e implantações.

### Ontologia
Uma ontologia é um modelo formal dos tipos de coisas de um domínio, dos relacionamentos que elas podem ter e das regras que as governam. Aqui, ela é o contrato: todo sistema que escreve fatos usa os mesmos tipos e predicados, e todo leitor pode confiar nessas definições. Os autores mantêm separada a camada de conceitos, que muda devagar e é revisada como código, dos dados de instância, que mudam continuamente. Essa separação permite que muitas equipes contribuam sem quebrar umas às outras.

### RDF, OWL, SHACL e SPARQL
A ontologia é construída sobre a pilha do W3C. RDF é o modelo de dados de triplas, OWL define os tipos e relacionamentos da ontologia, SHACL valida os dados contra restrições de forma, e SPARQL consulta tudo isso. Os autores escolheram essas tecnologias porque são bem especificadas e amplamente implementadas, o que mantém o modelo portável entre diferentes bancos de grafos.

> 🔎 Contexto adicional: são padrões separados e publicados pelo W3C, cada um com seu papel, então a pilha é um conjunto de especificações que cooperam entre si, e não um único produto.

### Tripla (fato sujeito-predicado-objeto)
Uma tripla é a menor unidade de um grafo RDF: uma afirmação de que um sujeito tem um predicado com um valor de objeto. Como todo fato tem o mesmo formato, um grafo pode conter dados de muitas fontes e ainda assim ser consultado de forma uniforme. O valor vem de quantos fatos se conectam, não de nenhum fato isolado.

### QuipuDB e o armazenamento do grafo de conhecimento
Os dados da ontologia são armazenados como um grafo de conhecimento no QuipuDB, um banco de dados de grafos RDF desenvolvido internamente. O artigo o descreve como um quad store distribuído construído sobre o redb, um banco chave-valor embutido escrito em Rust. Os fatos são produzidos ao transformar telemetria bruta, logs e discussões de incidentes em triplas. Cada coleta também grava uma serialização Turtle completa, um formato de texto legível por humanos e amigável a diffs, que se mostrou mais útil para depuração do que os autores esperavam.

> 🔎 Contexto adicional: um quad store acrescenta um quarto elemento à tripla, geralmente o grafo nomeado ao qual ela pertence. O artigo não diz o que esse quarto elemento guarda aqui.

A ontologia tem doze namespaces, cada um responsável por um domínio operacional; a figura dos namespaces é citada, mas não reproduzida.

Duas decisões de design foram importantes. A primeira recusou um tipo genérico Service, porque "Service" significava quatro coisas diferentes nas ferramentas. As aplicações passam a ter exatamente um tipo, ops:Application, validado contra o catálogo de software de cerca de 49.000 entradas antes de ser criado. Nomes de dependências extraídos da topologia de rede nunca viram aplicações, e as arestas de dependência são limitadas nas duas direções, para que um serviço muito popular não domine o grafo com milhares de dependências reversas.

> ❌ **Anti-padrão — tipo genérico Service:** um único nome de tipo reutilizado para aplicações, componentes, clusters e outras coisas. **Por que as pessoas fazem isso:** a palavra é conveniente e as ferramentas já a usam. **Consequência:** o artigo diz que "Service" significa quatro coisas, então junções e contagens misturam silenciosamente entidades sem relação. **Correção:** dar a cada tipo de entidade um único tipo, validado contra um catálogo autoritativo.

> ❌ **Anti-padrão — strings não validadas viram entidades:** criar uma aplicação a partir de qualquer nome visto em logs, listas de equipes ou topologia. **Por que as pessoas fazem isso:** pula uma consulta e captura tudo. **Consequência:** nomes de usuários, de equipes e de dependências extraídas poluem o grafo. **Correção:** criar entidades somente depois de passarem pela validação no catálogo.

> ❌ **Anti-padrão — arestas de dependência sem limite:** registrar cada dependência sem nenhum limite. **Por que as pessoas fazem isso:** a topologia completa parece mais precisa. **Consequência:** um único serviço popular pode acumular milhares de dependências reversas e dominar o grafo. **Correção:** limitar as arestas nas duas direções.

A segunda decisão diz respeito ao que modelar. O chat de incidentes carrega o raciocínio por trás de um incidente: hipóteses testadas e descartadas, a mitigação que funcionou, quem sabia por quê. Esse conhecimento evapora quando o canal fica em silêncio. Um canal de incidente com 200 mensagens, 50 pessoas e 15 serviços vira triplas ordenadas, transformando caos operacional em estrutura; o número dessa conversão é citado, mas não reproduzido.

## Criando determinismo a partir de não determinismo
O grafo é construído com ferramentas inerentemente estocásticas: LLMs resumem discussões, correspondência aproximada resolve nomes de serviços, e um motor probabilístico propõe cadeias causais. Nenhuma delas retorna a mesma saída com certeza, mas o resultado responde a uma consulta SPARQL sempre do mesmo jeito. Os autores descrevem o pipeline como uma escada que reduz a entropia, onde entropia é a parcela de informação ainda presa em forma não estruturada.

O movimento-chave é restringir o espaço de saída. Um LLM pode escrever qualquer prosa, mas não pode emitir uma tripla que viole o sistema de tipos.

```javascript
# The model may produce any prose. Its output MUST fit these predicates:
category  IN ["incident", "question", "discussion", "decision"]
sentiment IN ["positive", "neutral", "negative", "urgent"]

# Result — a deterministic triple:
thread:123  slack:category          "incident" .
thread:123  slack:isIncidentRelated "true"^^xsd:boolean .
```

**O que isso faz:**
- As duas primeiras linhas são o contrato: a leitura livre de uma thread precisa mapear para conjuntos fechados de valores de categoria e sentimento.
- As listas `IN [...]` são todo o espaço de saída, então qualquer coisa fora delas não entra no grafo.
- As linhas de resultado são o que o pipeline armazena, então as consultas posteriores veem apenas valores tipados.
- `isIncidentRelated` é um literal booleano com um tipo de dado explícito do XML Schema, para que os consumidores não precisem interpretar texto.
- A etapa estocástica é limitada pelo contrato, e isso é o que torna determinística a saída armazenada.

Cinco camadas movem o sistema pela escada. Qualquer etapa isolada é não determinística, mas, em conjunto, a cadeia é determinística, o que os autores chamam de "o truque inteiro". A figura das cinco camadas é citada, mas não reproduzida.

### Determinismo a partir de ferramentas estocásticas
O padrão é aceitar que um componente é probabilístico e, então, limitar o que ele pode produzir. A garantia vem do contrato, e não do modelo, então a saída só é confiável até o limite do seu tipo. A validação acontece na fronteira, e, uma vez que um fato passa, os consumidores o tratam como fixo. Modelos são úteis onde o determinismo é impossível, então o design os usa exatamente ali e em nenhum outro lugar.

> ❌ **Anti-padrão — saída de LLM sem restrição tratada como dado:** armazenar o texto livre de um modelo diretamente no grafo. **Por que as pessoas fazem isso:** a resposta é rica e fácil de obter. **Consequência:** o grafo se enche de valores que nenhuma consulta consegue filtrar, porque o modelo "poderia dizer qualquer coisa". **Correção:** definir predicados e valores permitidos antes de o modelo rodar, e rejeitar a saída que não se encaixa.

## Enriquecedores: agentes como redutores de entropia
Os enriquecedores reduzem a entropia no grafo. Dezenas rodam sobre ele. Cada um pega uma entrada ruidosa, emite triplas tipadas e pode ler o que os enriquecedores anteriores escreveram. O contrato é deliberadamente estreito.

```javascript
class Enricher:
    async def _enrich_async(self, ...):
        raw    = await self.fetch(...)      # 1. read noisy input
        result = self.analyze(raw)          # 2. process (may be stochastic)
        graph.add((uri, RDF.type, OPS.X))   # 3. emit TYPED triples
        graph.add((uri, OPS.pred, Literal(result.value)))
        return EnrichmentResult(success=True, triples_added=count)
```

**O que isso faz:**
- `fetch` lê a fonte ruidosa, como uma consulta de telemetria, um extrato de logs ou uma thread.
- `analyze` é a única etapa que pode ser estocástica, então é o único lugar onde um LLM ou um correspondente aproximado pode ficar.
- As duas chamadas `graph.add` escrevem saída tipada: primeiro o `rdf:type`, depois o predicado e o valor, seguindo a regra de que toda entidade carrega um tipo.
- O valor de retorno informa `success` e `triples_added`, então as execuções são mensuráveis e os resultados parciais ficam visíveis.
- O bloco está rotulado como javascript, mas é um pseudocódigo em estilo Python; a intenção é o contrato, não a linguagem.

Três invariantes valem para todos os enriquecedores: toda entidade carrega um rdf:type, toda URI segue um único esquema de nomes, e o catálogo controla cada ops:Application.

O pipeline roda de forma sequencial: carregar o grafo, adicionar triplas, salvar. Os autores aceitam um tempo de parede maior para eliminar uma categoria inteira de condições de corrida. As chamadas externas a métricas, logs e eventos são feitas em modo best-effort, para que uma API lenta não bloqueie a coleta, embora alguma degradação seja aceita. A equipe também está traduzindo esses sistemas para a ontologia, como uma Metrics Ontology e uma Alerts Ontology.

### Enricher (etapa do pipeline que adiciona fatos tipados)
Um enricher é uma etapa que lê uma entrada ruidosa, realiza uma análise possivelmente estocástica e escreve triplas tipadas. Sua restrição definidora é o contrato de saída: ele só pode adicionar fatos que carreguem tipos e sigam o esquema de nomes. Como cada enricher lê o que os anteriores escreveram, a ordem importa, e o artigo trata a ordenação como uma troca deliberada em relação ao paralelismo.

> ❌ **Anti-padrão — enriquecimento que espera uma dependência lenta:** aguardar uma chamada externa a métricas, logs ou eventos antes que o grafo possa ser salvo. **Por que as pessoas fazem isso:** dados completos parecem mais seguros do que um grafo parcial. **Consequência:** uma API lenta interrompe a coleta e o grafo fica desatualizado. **Correção:** tornar as chamadas externas best-effort.

> ❌ **Anti-padrão — enriquecedores paralelos sobre um mesmo grafo:** rodar as etapas de forma concorrente contra um armazenamento compartilhado. **Por que as pessoas fazem isso:** paralelismo parece velocidade grátis. **Consequência:** o artigo diz que a sequência "remove uma categoria inteira de condições de corrida", então a concorrência traz essas condições de volta. **Correção:** rodar sequencialmente e aceitar o tempo de parede maior.

## O motor de correlação: encontrando cadeias de correlação
O motor de correlação condensa sinais de muitas entradas em cadeias de eventos causais ou correlacionados. Ele lê treze tipos de sinal: erros de log, anomalias de métricas, traces lentos e com falha, alertas, incidentes, implantações, mudanças de configuração, experimentos, autoscaling, commits, gargalos de ponta a ponta e padrões de erro. Alguns pares ordenados são conhecidos como causais e recebem um peso a priori alto, como implantação antes de erro de log, mudança de configuração antes de anomalia de métrica, e trace com falha antes de incidente. As cadeias são pontuadas com base na proximidade temporal e na severidade dentro de uma janela de dez minutos, e qualquer uma com confiança abaixo de 0,6 é descartada. A figura do motor é citada, mas não reproduzida.

O motor propõe com evidências, em vez de tirar conclusões. Ele armazena cada cadeia junto com os registros do grafo usados para construí-la. No exemplo, uma cadeia de 0,87 é uma hipótese forte para uma pessoa ou um agente verificar, e o grafo registra a confiança ao lado da afirmação para que os consumidores possam pesar suas opções.

### Cadeia de correlação
Uma cadeia de correlação é um caminho ordenado de eventos ligados porque ocorrem próximos no tempo e compartilham severidade, com uma pontuação de confiança. Alguns elos são tratados como causais porque se assume uma ordem conhecida; outros são apenas correlacionados. Uma cadeia é uma hipótese, não um achado. A janela de dez minutos e o corte de 0,6 são limiares dos autores, e o artigo não explica como foram escolhidos.

> ❌ **Anti-padrão — apresentar uma correlação como conclusão (implícito no artigo):** devolver uma cadeia como causa, sem evidências anexadas. **Por que as pessoas fazem isso:** uma única resposta ranqueada é mais fácil de agir. **Consequência:** uma cadeia errada é confiada sem verificação, o que os autores assinalam, já que hipóteses ranqueadas "às vezes estão erradas". **Correção:** anexar registros de suporte e confiança a cada cadeia.

## O volante de conhecimento
Cada ciclo de coleta roda quatro fases, e cada rotação deixa o grafo mais rico. Observe coleta sinais. Enrich adiciona triplas tipadas. Infer encontra padrões invisíveis nos dados brutos. Adapt devolve o conhecimento para que padrões estabelecidos se tornem regras de detecção. A figura do volante é citada, mas não reproduzida.

No exemplo, um incidente no api-gateway causado por um timeout é resolvido e convertido em entradas da ontologia. Ao longo de ciclos repetidos, o grafo aprende padrões, e depois de N ciclos eles se tornam o que os autores chamam de sabedoria, como "deploys do api-gateway causam 40% dos incidentes SEV-2" e "30% dos problemas de implantação no api-gateway vêm de Connection Timeouts". Trazer esses padrões à tona permite que a equipe reduza incidentes de forma proativa. Os autores dizem que a ontologia aos poucos deixa de ser um esquema e passa a ser uma memória.

### Volante de conhecimento
O volante é um laço de realimentação em que a saída de cada ciclo se torna a entrada do ciclo seguinte. Seu valor se acumula porque um padrão encontrado uma vez é armazenado e aplicado a incidentes posteriores sem precisar ser redescoberto. Os percentuais de 40% e 30% são exemplos dos autores sobre o que o laço eventualmente produz, e não resultados gerais.

## Colocando o grafo para trabalhar
Sobre o grafo fica o AutoRCA, uma solução agêntica interna, formada por agentes especialistas coordenados em torno de uma única pergunta. Aplicado à regressão da tela inicial, a cadeia de raciocínio vai do sintoma até as causas candidatas, usando o grafo. A figura da cadeia de raciocínio é citada, mas não reproduzida.

Os especialistas podem passar descobertas uns aos outros sem concordar com termos ou sequer conhecer uns aos outros, porque a ontologia é a interface. Uma equipe registra achados de trace como triplas sobre um ops:Application, outra lê logs sobre a mesma entidade, e nenhuma sabe que a outra existe. Um novo especialista aprende um único vocabulário e consegue ler o que os outros seis escreveram.

A mudança é mais restrita do que parece. O alerta ainda dispara às 15h30, um engenheiro ainda pesa as evidências, e uma pessoa que entende o código ainda escreve a correção. O que o grafo absorve é a hora ou duas gastas montando o contexto. As hipóteses ranqueadas às vezes estão erradas, por isso cada uma carrega suas evidências, mas o engenheiro começa já com um quadro que antes levava meia tarde para ser montado.

### AutoRCA e agentes especialistas
O AutoRCA é um conjunto de agentes, cada um responsável por um tipo de evidência, que se coordenam por meio de fatos tipados compartilhados, e não por troca direta de mensagens. Um novo especialista precisa do vocabulário do grafo só uma vez, o que torna o sistema extensível. Os autores são francos ao dizer que este é um sistema inicial.

> 🔎 Contexto adicional: análise de causa raiz (RCA) é o processo de encontrar a causa subjacente de um incidente, distinta do sintoma ou do primeiro alerta que dispara.

> ❌ **Anti-padrão — agentes coordenando por formatos privados (implícito no artigo):** cada agente passa suas descobertas aos outros no próprio formato. **Por que as pessoas fazem isso:** um formato próprio é rápido para uma única equipe. **Consequência:** cada par precisa de sua própria tradução, e os especialistas não conseguem ler as descobertas uns dos outros. **Correção:** usar um vocabulário compartilhado, que é o papel da ontologia aqui.

## Se você quiser construir algo assim
Os autores dizem que grande parte do que construíram foi aprendida errando primeiro. Estes são os princípios que levariam para uma segunda tentativa.

> 📋 **Checklist — Princípios para construir um grafo de observabilidade orientado por ontologia**
> - [ ] **Modele a identidade antes de qualquer outra coisa.** Escolha um catálogo autoritativo por tipo de entidade e valide contra ele antes de criar uma entidade.
> - [ ] **Trate a ontologia como código.** Versione, revise, teste e faça as mudanças chegarem como pull requests. Tratar a ontologia como código favorece o desenvolvimento agêntico e permite que as equipes escalem e contribuam para ela.
> - [ ] **Separe conceitos de instâncias.** Conceitos mudam no ritmo humano e instâncias mudam continuamente; misturá-los dificulta a evolução de ambos.
> - [ ] **Construa sobre padrões abertos.** RDF, OWL, SHACL e SPARQL são especificados, implementados muitas vezes e portáveis. Um modelo de grafo sob medida prende um futuro consumidor a uma única implementação.
> - [ ] **Restrinja ferramentas estocásticas com um sistema de tipos.** Este é o princípio que mais defenderíamos. Modelos são úteis justamente onde o determinismo é impossível, e um contrato de saída suficientemente estreito transforma a saída deles em algo em que um motor de consulta pode confiar.
> - [ ] **Torne o enriquecimento best-effort e ordenado.** Uma dependência lenta deve, no máximo, degradar o grafo, nunca bloqueá-lo. E ordenar os enriquecedores para que cada um se apoie no anterior traz mais precisão, e vale a troca pelo paralelismo que traz velocidade.
> - [ ] **Modele o raciocínio humano junto com a telemetria de máquina.** As arestas mais valiosas do nosso grafo vieram de discussões. A telemetria registra o que o sistema fez; a discussão registra o que as pessoas entenderam e interpretaram. Esse raciocínio vale mais para armazenar e servir como sabedoria quando precisamos dele.
> - [ ] **Mantenha humanos como aprovadores.** Deixe agentes proporem correções, enriquecedores e mudanças na ontologia, e encaminhe cada proposta por um processo de revisão com humanos no circuito.

> ❌ **Anti-padrão — modelo de grafo sob medida:** um formato de grafo privado no lugar de padrões. **Por que as pessoas fazem isso:** parece mais rápido para um único sistema. **Consequência:** consumidores futuros ficam presos a uma única implementação. **Correção:** usar RDF, OWL, SHACL e SPARQL.

> ❌ **Anti-padrão — agentes alterando o sistema sem revisão:** a saída do agente vai direto para correções, enriquecedores ou mudanças na ontologia. **Por que as pessoas fazem isso:** a automação promete velocidade durante um incidente. **Consequência:** uma mudança não verificada chega à produção ou ao vocabulário compartilhado. **Correção:** encaminhar cada proposta por revisão, com um aprovador humano.

## O que vem a seguir
São citados três passos: análise automática de causa raiz, com hipóteses ranqueadas e sustentadas pelo grafo; remediação automatizada, como um rollback direcionado, um desvio de tráfego ou uma mudança de código quando o diagnóstico é confiável; e infraestrutura que age sobre uma falha prevista antes que os membros a percebam.

Os autores também planejam integrar a Observability Ontology com o Upper, a linguagem de modelagem de domínios no centro da Unified Data Architecture (UDA) da Netflix. O Upper descreve domínios de negócio e de sistemas como modelos legíveis por máquina e mantém o significado e as restrições deles quando são projetados em esquemas concretos. O objetivo é uma camada semântica compartilhada que conecte aplicações, alertas, implantações e incidentes aos domínios mais amplos modelados na Netflix. O primeiro passo é uma prova de conceito que modela incidentes no Upper.

## Agradecimentos
Os autores agradecem às equipes que compartilharam dados e paciência com um sistema inicial, aos integrantes da equipe que contribuíram desde o começo, ao grupo de trabalho de ontologia da Netflix e à equipe UDA/Knowledge Foundations, que compartilhou o Upper e sua experiência em modelagem de domínios.

## 🔑 Principais conclusões
- O tempo de investigação vai principalmente para reconstruir relações entre ferramentas, e não para computação; o exemplo levou cerca de quatro horas.
- Um catálogo autoritativo e validado por tipo de entidade impede que nomes virem entidades silenciosamente.
- Um componente estocástico pode alimentar um grafo determinístico quando sua saída precisa se encaixar em um contrato de tipos fechado, validado na fronteira.
- Enriquecedores escrevem triplas tipadas em sequência fixa, e chamadas externas best-effort permitem que uma dependência lenta degrade o grafo em vez de bloqueá-lo.
- Cadeias de correlação são hipóteses com evidências e confiança (no exemplo, 0,87), não conclusões.
- Agentes especialistas se coordenam por um vocabulário compartilhado, então cada novo agente o aprende uma única vez.
- Humanos continuam sendo os aprovadores das correções, enriquecedores e mudanças na ontologia propostos por agentes.

## 🧠 Modelos mentais
### Restrinja a saída, não o modelo
**O modelo:** uma etapa estocástica é aceitável quando sua saída precisa se encaixar em um conjunto fechado de tipos, e uma cadeia dessas etapas se torna determinística como um todo.
**Como aplicar:** para cada etapa com IA, defina primeiro os predicados e os valores permitidos, e rejeite a saída que não se encaixa.

### A ontologia como interface compartilhada
**O modelo:** especialistas independentes cooperam sem se conhecer se leem e escrevem um mesmo vocabulário sobre as mesmas entidades.
**Como aplicar:** antes de adicionar um agente ou ferramenta, verifique se as descobertas dela podem ser expressas como fatos sobre entidades que o grafo já define.

### Proponha com evidências
**O modelo:** uma análise automatizada deve devolver hipóteses junto com as evidências e a confiança que as produziram.
**Como aplicar:** armazene cada conclusão ao lado de seus registros de origem, e trate resultados de baixa confiança como pistas.

## 🏛️ Para o Kenji
Esta é a sua interpretação, não a do autor. Para um arquiteto Staff que trabalha com governança de IA, a lição do artigo é que agentes são mais fáceis de governar quando vocabulários e contratos de saída são definidos antes de os agentes agirem, e quando humanos aprovam as mudanças. O mesmo padrão vale sempre que vários sistemas descrevem uma mesma entidade com nomes diferentes. A pergunta que ele levanta para o seu trabalho: em que parte do seu cenário atual um catálogo único e validado de entidades renderia mais primeiro, e qual equipe seria dona do seu contrato?

## 📚 Plano de leitura
### Do artigo
- [Unified Data Architecture (UDA) da Netflix](https://netflixtechblog.com/uda-unified-data-architecture-6a6aee261d8d) — o contexto de modelagem de domínios para o Upper e a integração planejada.
- [RDF](https://www.w3.org/RDF/) — o modelo de dados por trás de cada tripla do grafo.
- [OWL](https://www.w3.org/2001/sw/wiki/OWL) — como os tipos e relacionamentos da ontologia são definidos.
- [SHACL](https://www.w3.org/TR/shacl/) — a camada de validação que controla o que entra no grafo.
- [SPARQL](https://www.w3.org/TR/sparql11-query/) — a linguagem de consulta por trás das investigações em uma única consulta.
- [redb](https://www.redb.org/) — o armazenamento embutido sob o QuipuDB.
- [Atlas](https://github.com/Netflix/atlas) — a plataforma de telemetria cujas séries temporais o grafo utiliza.
- [incident.io](http://incident.io) — a fonte dos dados de severidade e responsáveis citada no artigo.
### Para aprofundar
- Grafos de conhecimento e a pilha RDF/SPARQL — para entender stores de triplas antes de construir um.
- Validação SHACL em dados de grafo — para ver como restrições de forma impõem um contrato na ingestão.
- Engenharia de ontologias como código — para aprender a versionar e revisar um vocabulário compartilhado.
- Fundamentos de observabilidade: métricas, logs e traces distribuídos — para embasar a discussão sobre MELT.
- Revisão com humanos no circuito para mudanças propostas por agentes — para desenhar a etapa de aprovação que os autores recomendam.

## 🔗 Conceitos
- [Grafo de conhecimento](/pt-br/concepts/data/knowledge-graph.md)
- [Ontologia](/pt-br/concepts/data/ontology.md)
- [Modelo de dados (relacional, documento, grafo)](/pt-br/concepts/data/data-model.md)
- [Camada semântica](/pt-br/concepts/data/semantic-layer.md)
- [Observabilidade (logs, métricas, traces)](/pt-br/concepts/cloud-infra/observability.md)
- [Agente de IA](/pt-br/concepts/ai-ml/ai-agent.md)
- [Orquestração multiagente](/pt-br/concepts/ai-ml/multi-agent-orchestration.md)
- [Modelo estruturado de decisão](/pt-br/concepts/ai-ml/structured-decision-model.md)
- [Alucinação](/pt-br/concepts/ai-ml/hallucination.md)
- [Human-in-the-loop](/pt-br/concepts/ai-ml/human-in-the-loop.md)
- [Regressão de desempenho](/pt-br/concepts/software-engineering/performance-regression.md)
- [Tripla RDF](/pt-br/concepts/data/rdf-triple.md)
- [ETL / ELT e pipeline de dados](/pt-br/concepts/data/etl-elt-pipeline.md)
- [Load shedding](/pt-br/concepts/backend-systems/load-shedding.md)
