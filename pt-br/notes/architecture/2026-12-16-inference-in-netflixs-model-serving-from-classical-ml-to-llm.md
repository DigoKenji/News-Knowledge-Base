---
type: Article Summary
title: 'Inferência no Model Serving da Netflix: do ML clássico aos LLMs'
description: A Netflix passou a executar a inferência de modelos em um serviço dedicado e baseado em padrões, para que todos os tipos de modelo compartilhem um único caminho de inferência.
resource: https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1
tags:
- architecture
- inference-tradeoffs
- training-vs-inference
- grpc
- latency-throughput
- control-plane
- scalability
- microservices
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-16T06:47:00-03:00'
sources:
- resource: https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1
  title: 'Inference in Netflix’s Model Serving: From Classical ML to LLMs'
  author: Rajat Shah, Fan Yang, Daneo Zhang
status: stable
source_url: https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1
source: Netflix Tech Blog
source_type: medium
published: '2026-12-11'
domain: architecture
subdomain: software-architecture
concepts:
- model-serving
- inference-tradeoffs
- training-vs-inference
- grpc
- latency-throughput
- control-plane
- scalability
- microservices
- distributed-system
- deep-learning
- large-language-model
- mlops-llmops
selected_by: architecture
content: open
complete: 'yes'
foundation_candidates:
- model serving
- inference engine
- control plane
lang: pt-br
translation_of: /notes/architecture/2026-12-16-inference-in-netflixs-model-serving-from-classical-ml-to-llm.md
notion_url: https://app.notion.com/p/438baf74172d81dc95e5c1e30f767a58
---

## 🎯 Tese central
A Netflix tirou a inferência de modelos de ML de dentro da JVM do serving e a levou para um serviço de inferência dedicado e baseado em padrões, sob um único control plane. Assim, ML clássico, deep learning e LLMs compartilham um único caminho de inferência, e a escolha de onde o modelo roda passa a ser uma decisão de deploy.

## 🧭 Por que o autor escreveu
Rodar o modelo dentro da aplicação de serving era simples enquanto os modelos não eram pesados em computação. Quando passaram a ser, a configuração baseada em JNI bateu em quatro limites: alcance de runtimes, recursos compartilhados, gestão de memória e um único botão de escala. O post explica como a Netflix tirou a inferência do processo, o que isso custou e como um único caminho de inferência agora cobre todos os tipos de modelo. Se a tese se sustenta, a inferência pode escalar, ser ajustada e trocar de hardware independentemente do workflow que a chama, mas a plataforma passa a ter de operar dois clusters como se fossem um só.

## Abertura: da chamada de função ao serviço fora do processo
Historicamente, rodar um modelo na Netflix parecia uma chamada de função. A etapa de inferência, que executa o modelo treinado, rodava na mesma JVM do restante do workflow de serving e, por muito tempo, isso manteve as coisas simples. À medida que os modelos cresceram em custo computacional, os runtimes necessários não tinham implementação em Java, os modelos disputavam thread pools e memória, e a única forma de escalar a inferência era escalar toda a aplicação de serving. O post mostra como a inferência saiu do processo, o que isso custou e como um único caminho de inferência foi construído para ML clássico, deep learning e LLMs.

Este é o segundo post de uma série sobre model serving de ML na Netflix. O primeiro tratou da abstração de API e do roteamento de tráfego da plataforma. A plataforma foi construída para que pesquisadores testem novas hipóteses rapidamente e publiquem modelos com segurança em escala. Em 2026, ela suporta centenas de tipos e versões de modelos e processa cerca de 1 milhão de requisições por segundo.

## O que é um modelo na Netflix
Na Netflix, um "modelo" é um **workflow** autocontido que transforma uma requisição em um resultado. Ele declara os dados de que precisa, transforma esses dados, codifica features ou tensores, executa a inferência com um artefato treinado e pós-processa a saída em um score, uma lista ranqueada, um braço de bandit escolhido ou uma saída de LLM. O workflow é distribuído como um único artefato versionado, de modo que a mesma lógica roda no treinamento offline e no serving online.

### Workflow do modelo
Um workflow é uma sequência de etapas tipadas, definidas com uma biblioteca e uma DSL internas de workflows algorítmicos. Cada tipo de etapa (busca de dados, transformação, cálculo de features, inferência) tem um contrato, e as etapas interagem somente por esses contratos. Por isso, o workflow decide quais dados buscar, como montar as features, como executar a inferência e como montar o resultado final. A mesma biblioteca executa o workflow no serving e no treinamento.

### Model serving
O artigo usa "model serving" para toda a execução de ponta a ponta do workflow. Ele recebe uma requisição da aplicação, coleta dados, busca ou codifica features, invoca um modelo treinado e transforma as saídas brutas em saída para a aplicação. Quem chama fornece apenas o contexto padrão da requisição (membro, país, dispositivo) mais o contexto de domínio, e o workflow calcula o resultado.

### Etapa de inferência
A etapa de inferência é mais estreita. Ela executa o modelo treinado sobre entradas preparadas, por meio de um inference engine, e devolve as saídas. Também inclui o carregamento do modelo e a gestão de prontidão e de recursos que dão suporte à execução. A maior parte do artigo trata de onde essa etapa roda e como ela escala, enquanto o restante do workflow permanece fixo.

## Continue Watching: um exemplo trabalhado
A linha Continue Watching é o exemplo que acompanha o artigo do início ao fim. A aplicação pede a linha para um contexto de membro e um conjunto de títulos candidatos. O workflow busca fatos sobre o membro e sobre cada título, calcula features como tensores, pontua cada candidato com uma rede neural treinada, filtra e ranqueia os títulos pelo score, e registra o resultado. A chamada de scoring é a etapa de inferência, e ela é o foco do post.

## Contratos do workflow e os três contratos de inferência
Para a inferência, o contrato define o que entra e o que as etapas seguintes podem consumir da saída. A Netflix suporta três contratos, conforme o tipo de modelo.

### Vetor de features para score numérico
Aprendizes clássicos, como regressão logística e árvores com gradient boosting, recebem um vetor de features e devolvem um score. É o contrato mais simples, e é o que a maior parte do ML tradicional em workflows de recomendação ou ranqueamento usa. O contrato esconde se o score vem de um modelo linear ou de um ensemble de árvores.

### Tensor para tensor
Modelos de deep learning recebem tensores nomeados, tipados e com forma definida, agrupados em lotes por candidato, e devolvem tensores de saída nomeados. O agrupamento por candidato é a razão pela qual contratos de tensores se encaixam bem em engines de GPU ou de processamento em lote.

### API da OpenAI
LLMs recebem uma requisição de chat ou de completion e devolvem a saída gerada. O workflow trata a chamada ao LLM como qualquer outra etapa de inferência, de modo que um LLM pode ser trocado com pequenas adaptações.

Cada contrato se conecta à mesma etapa de inferência. Um workflow pode trocar uma regressão linear por uma rede neural, ou chamar um LLM, enquanto a estrutura ao redor permanece intacta. Os contratos também são a costura que permite à Netflix mudar a forma como a inferência executa e otimizá-la conforme os modelos ficaram mais pesados, sem alterar o workflow em torno dela.

## Rodar inferência na JVM com JNI
Os microsserviços da Netflix são majoritariamente aplicações Java construídas sobre um "paved path" de ferramentas de produção para rodar, escalar e integrar serviços. O reverso é que as ferramentas e os frameworks de ML são centrados em Python e muitas vezes não têm suporte a Java. O primeiro design tratou a inferência como mais uma unidade de computação. Se uma biblioteca Java consegue executar os pesos treinados, a inferência é uma chamada de biblioteca comum. Para modelos lineares e árvores com gradient boosting (XGBoost, CatBoost e similares), já existe uma biblioteca Java leve ou um binding fino, então a biblioteca do framework é usada diretamente, com implementações específicas do framework por trás do mesmo contrato.

Modelos de deep learning precisam de um runtime nativo completo, como LibTorch ou TensorFlow, e nenhum dos dois tem implementação em Java. A Netflix usou bindings JNI. A etapa de inferência continua sendo um componente Java que respeita o contrato. Quando precisa carregar e executar o grafo e os pesos do modelo, ela delega ao runtime nativo via JNI. Os pesquisadores exportam os modelos para o formato portável do framework, como um SavedModel do TensorFlow ou um programa TorchScript, e os empacotam com o workflow. Para eles, a etapa de inferência funciona como uma chamada de função Java: tensores de entrada entram e tensores de saída voltam.

> 🔎 Contexto adicionado: JNI (Java Native Interface) é a forma padrão de código Java chamar bibliotecas nativas escritas em C ou C++. LibTorch é o runtime em C++ por trás do PyTorch, e TorchScript é o formato serializado e independente de framework de modelos do PyTorch.

## Quatro limites da inferência com JNI
A inferência na JVM via JNI manteve as coisas simples e trouxe capacidades úteis, mas, à medida que os modelos cresceram, o design bateu em quatro limites.

### Limite 1: apenas runtimes acessíveis pela JVM
O JNI habilitou vários tipos de modelo, mas tinha alto custo de manutenção. Atualizar a versão de um framework exigia atualizar seu binding JNI, e todo modelo que consumia a biblioteca tinha de atualizar também. Além disso, era impossível usar outros engines, como Triton e vLLM.

### Limite 2: recursos compartilhados
Threads de requisição, o worker pool do workflow e os thread pools do runtime de inferência disputam os mesmos cores. Todos os modelos de inferência compartilham um único pool de recursos e um mesmo conjunto de configurações de inferência no nível do processo, então o ajuste para um modelo individual é impossível. O problema piora quando uma aplicação hospeda muitos modelos, com uma mistura de modelos pesados e leves.

> ❌ **Anti-padrão — um pool compartilhado para todos os modelos:** todos os modelos em um mesmo processo compartilham os mesmos thread pools e configurações de inferência, escalados como uma unidade única. **Por que as pessoas fazem isso:** é a implantação mais simples, e o design dentro do processo "manteve as coisas simples". **Consequência:** modelos pesados deixam os leves sem recursos, e nenhum modelo pode ser ajustado isoladamente. **Correção:** dar à inferência recursos e ajustes próprios, separados do restante do workflow (a direção que o artigo segue).

### Limite 3: memória heap e nativa
Gerenciar a memória heap e a nativa dentro de uma única instância de aplicação, com um único pool de memória, é difícil. Pesos e tensores podem ficar fora do heap, atrás de pequenos objetos Java no heap. A memória nativa pode, portanto, crescer enquanto o heap parece saudável, até que o sistema operacional mate o processo.

> ❌ **Anti-padrão — olhar apenas o heap:** o heap parece saudável enquanto a memória nativa cresce atrás de pequenos objetos no heap. **Por que as pessoas fazem isso:** as métricas de heap são o sinal padrão em aplicações JVM. **Consequência:** o sistema operacional mata o processo sem aviso prévio. **Correção:** manter pesos e tensores fora do pool de memória compartilhado do processo, o que um serviço de inferência separado faz.

### Limite 4: um único botão de escala
Para escalar a inferência, a aplicação inteira precisa escalar. À medida que os modelos ficaram mais pesados em computação, isso se tornou ineficiente, porque o restante do workflow (coleta de dados, cálculo de features) era escalado junto.

> ❌ **Anti-padrão — escalar a aplicação inteira para a inferência:** adicionar capacidade para o modelo também adiciona capacidade para todo o resto. **Por que as pessoas fazem isso:** é o único botão disponível quando a inferência roda dentro do processo. **Consequência:** gasto desperdiçado e escala ineficiente à medida que os modelos ficam mais pesados. **Correção:** escalar a inferência separadamente da aplicação de serving.

## Model Scoring Service como etapa intermediária
A etapa intermediária da Netflix foi o Model Scoring Service (MSS), também tratado no post In-House LLM Serving at Netflix. O MSS é uma extensão remota do framework de workflow. O workflow ainda coleta dados e calcula features, mas sua etapa de inferência chama um cluster de inferência dedicado via gRPC, em vez de um runtime local. Como o contrato de inferência já estava definido, a chamada gRPC implementa o mesmo contrato e nada mais no workflow muda. Para os pesquisadores, a mudança é em grande parte transparente.

> 🔎 Contexto adicionado: gRPC é um framework de RPC que usa HTTP/2 e Protocol Buffers para chamadas tipadas e eficientes entre serviços.

## Design do serviço de inferência: engines atrás de um frontend Java
Cada container de inferência do MSS combina um frontend Java (integração com o workflow, descoberta, saúde, métricas) com um inference engine plugável, adequado ao modelo. Os engines são NVIDIA Triton em CPU ou GPUs para DNNs grandes, um backend Python para modelos Python gerais, ou vLLM para LLMs. O frontend traduz a API customizada da Netflix para a API ModelInfer do engine Triton. A Netflix tem várias integrações de engine e pode adicionar mais. Um control plane implanta o modelo no serviço e atualiza o workflow com o endereço do cluster implantado. O cluster de inferência precisa estar implantado antes de o workflow ser declarado pronto para serving.

> 🔎 Contexto adicionado: Triton é o servidor de inferência open source da NVIDIA, e vLLM é um engine de alta vazão para servir LLMs. Aqui, ambos são engines atrás do mesmo serviço de inferência, não arquiteturas separadas.

## Cluster dedicado e o que ele traz
A inferência agora roda em um cluster próprio. Em vez de um único botão de escala para a inferência na JVM, a Netflix pode escalar a inferência separadamente da aplicação de serving, de modo que ela deixa de disputar recursos com a coleta de dados e o cálculo de features. Um cluster dedicado também permite ajustar a inferência para um modelo específico.

A separação abre espaço para novos frameworks, engines e hardware. Dar suporte a um novo framework passa a ser plugar um engine, em vez de encontrar ou construir uma biblioteca Java. Modelos podem rodar em GPUs que a frota de serving baseada em CPU não tem. O serving de LLMs é um exemplo: o MSS levou inferência em GPU para workflows de recomendação e depois serviu os primeiros LLMs internos da Netflix. Tirar a inferência do processo também trouxe outros ganhos de desempenho, mostrados no benchmark adiante. A separação tem um custo, porém: criou um segundo sistema, com seu próprio control plane e sua própria API.

## Três mudanças e três princípios de design
Os problemas apontavam para três mudanças. Primeiro, um único control plane que implanta e roteia, em conjunto, os clusters de workflow e de inferência. Segundo, um protocolo padrão no lugar da API customizada. Terceiro, um único caminho de inferência para todos os modelos. O novo design mantém a forma do MSS e faz as três mudanças.

### Control plane unificado
O control plane cuida de todo o ciclo de vida do model serving. Ele implanta tanto o serviço de workflow quanto o serviço de inferência, gerencia as regras de roteamento entre eles e coordena o handshake entre os dois. Ele é flexível o bastante para suportar diferentes topologias de implantação.

### Protocolo padrão
A Netflix adota o Open Inference Protocol (KServe V2) sobre gRPC como API de inferência. Os clientes não precisam mais da biblioteca cliente customizada nem do formato de requisição da Netflix, e o serviço não reserializa mais os payloads para a maioria dos engines. Para casos de uso com LLM, um container diferente expõe uma API compatível com a OpenAI para clientes baseados em texto. Os clientes também podem chamar o serviço de inferência independente diretamente, com o mesmo protocolo.

> 🔎 Contexto adicionado: o Open Inference Protocol é uma API de inferência padrão da indústria, também publicada como KServe V2. Ele define formatos comuns de requisição e resposta, para que os clientes não precisem de um cliente específico de cada engine.

### Um caminho pavimentado para a inferência
A inferência na JVM via JNI está sendo descontinuada como opção. Toda a inferência passa para o serviço de inferência, independentemente do tipo, tamanho, framework ou hardware do modelo, e todos os modelos usam a mesma API de inferência.

## Frontend Java, engines plugáveis e backends
Como no MSS, um frontend Java integra o serviço de inferência ao ecossistema de microsserviços da Netflix. Ele é bem menor que o frontend do MSS, porque não lida mais com uma API customizada e não faz mais a coordenação de deploy e roteamento, que passou para o control plane unificado. Ele implementa as chamadas centrais do protocolo (liveness, readiness, prontidão do modelo e inferência) e fornece o que todo modelo precisa: seleção de versão, métricas de requisição e gestão do ciclo de vida do modelo.

O design de engines plugáveis do MSS se mantém, atrás de uma interface de backend padrão. O tratamento de tensores e os parâmetros de extensão específicos de cada engine ficam na integração de backend de cada um. DNNs (TensorFlow, TorchScript e PyTorch compilado ahead-of-time) rodam em imagens de CPU ou GPU, com o batching do Triton entre requisições. LLMs rodam em imagens de GPU. A Netflix usa o backend Python do Triton para hospedar o pré e o pós-processamento próprios do modelo em torno do vLLM, ou serve o modelo diretamente no engine vLLM padrão.

## Desacoplar os pesos do pacote do modelo
Com o JNI removido e um serviço de inferência padrão adicionado, a Netflix também precisa mudar a forma como os pesos dos modelos são empacotados e implantados. O objetivo é remover o acoplamento entre pesos e pacote do modelo, mantendo o alinhamento de versões que o design antigo tinha. O artigo declara o objetivo, mas não descreve o mecanismo.

## Uso independente do cluster de inferência
Um protocolo padrão e um ciclo de vida independente tornam o cluster de inferência útil além do framework de workflow. O serviço suporta tanto o protocolo KServe V2 quanto a API da OpenAI. Chamadores que já têm tensores ou prompts, como serviços Python, jobs em lote ou aplicações com LLM, podem usar os mesmos artefatos, engines e ferramentas operacionais, sem um cluster de workflow na frente. Uma implantação somente de inferência é uma mudança na especificação de deploy, não um redesenho.

## Operar dois clusters e escolher uma topologia
Separar workflow e inferência em dois serviços cria novos problemas operacionais. Dois clusters precisam implantar, validar, escalar e reverter juntos, enquanto ainda se comportam como um único serviço para a aplicação que os chama. A Netflix construiu capacidades no sistema de serving para lidar com isso.

O artigo também explorou outras topologias para o serviço de inferência: um segundo container ao lado do workflow no mesmo host, chamado via loopback, ou uma biblioteca embutida no cluster de serving do workflow. Como o frontend, o protocolo e os artefatos são os mesmos, trocar de topologia não exige mudança no modelo, apenas na configuração de implantação.

### Co-localizado versus remoto
Rodar co-localizado foi testado em experimentos de produção. Isso elimina o salto de rede, mas volta a acoplar o que a separação havia desacoplado: um orçamento de CPU, uma unidade de escala e um domínio de falha para os dois containers. A Netflix usa inferência remota como padrão. Ela reserva a co-localização para modelos sensíveis à latência ou muito leves, em que o custo total (incluindo manutenção e ajuste) supera a economia da escala independente.

> ❌ **Anti-padrão — dois control planes para um mesmo serviço:** implantar e rotear o workflow e o serviço de inferência com ferramentas separadas. **Por que as pessoas fazem isso:** cada cluster foi construído primeiro, com sua própria API. **Consequência:** os dois clusters se distanciam e a aplicação enxerga dois serviços. **Correção:** um control plane que implanta, roteia e faz o handshake dos dois clusters.

## Configuração do benchmark
A equipe comparou três formas de rodar a inferência em uma mesma carga de recomendação baseada em CPU, com lotes grandes de candidatos. As requisições tinham em média cerca de 16 MB e 55.000 itens candidatos. Na configuração JVM legada, o workflow e o runtime do modelo compartilham uma JVM e o runtime é chamado via JNI. Na configuração co-localizada, um container de inferência roda ao lado do container do workflow no mesmo host. Na configuração remota, um cluster de inferência separado atende o workflow pela rede.

Dentro de cada execução, todas as configurações receberam a mesma carga oferecida, gerada pelo mesmo gerador de carga. A latência foi medida do lado do servidor, ao longo de toda a requisição de model serving, incluindo a chamada de inferência. Foram usadas as requisições bem-sucedidas do meio de cada execução: 50 de 60 minutos na primeira e 25 de 30 minutos na segunda. O total de CPUs contou todas as instâncias das camadas de workflow e de inferência, e a configuração remota dividiu sua alocação entre os dois clusters.

A primeira execução ofereceu 120 requisições por segundo às três configurações. A segunda ajustou o engine de inferência e testou apenas as configurações co-localizada e remota, a 130 requisições por segundo. A Netflix reduziu o tamanho do chunk (os grupos em que os candidatos de uma requisição são enviados ao engine) de 8.000 para 6.000 itens. Na configuração remota, aumentou as instâncias de modelo por pod de inferência de 24 para 32. A configuração remota usou 296 CPUs, cerca de 16% a mais que a co-localizada, porque uma execução anterior nesse tamanho havia igualado a latência p50 da co-localizada.

## Resultados do benchmark e como lê-los
O artigo é cuidadoso com o que os números significam. Eles cobrem uma carga e suas configurações testadas. Não classificam topologias em geral e não se estendem ao serving de LLMs.

Tirar a inferência do processo do workflow fez a maior diferença. A configuração JVM legada com JNI deu conta de apenas 89 das 120 requisições por segundo oferecidas, com p99 perto de 7,9 segundos e cerca de 1,7% de erros. A co-localizada usou as mesmas 256 CPUs compartilhadas da JVM com JNI, o que sugere que a diferença vem da forma como a inferência roda: as configurações separadas usam diretamente o runtime nativo do framework, com batching, em vez de bindings JNI dentro da JVM. O autor não fez profiling para confirmar isso.

A rede não foi onde a inferência remota perdeu tempo. No p50, ela acrescentou cerca de 2 ms de 681 ms. A maior parte da diferença de 161 ms no p50 entre remoto e co-localizado, com números iguais de CPU, veio de filas e contenção de threads dentro do cluster de inferência. O p99 mais alto do remoto na primeira execução se deveu, em grande parte, a alguns pods de workflow rodando a 100% de CPU, enquanto a média do cluster era 24%. Uma média esconde pods quentes.

Na segunda execução, com configurações de engine ajustadas e cerca de 16% mais CPUs, a inferência remota melhorou tanto o p50 quanto o p99: o p50 caiu de 681 para 609 ms, e o p99, de 3.464 para 2.345 ms. Ela ainda ficou atrás da co-localizada em cerca de 16% no p50 e 18% no p99. Em troca, a inferência remota pode ser ajustada e escalada independentemente do workflow e pode rodar em hardware de GPU.

> 🔎 Contexto adicionado: p50 é a latência mediana e p99 é a latência que 99% das requisições superam. A cauda de latência (p99 e acima) é o que usuários de grande escala encontram com muito mais frequência do que a média sugere.

## Conclusão, próximos passos e agradecimentos
A inferência na Netflix evoluiu junto com as técnicas de modelagem, do ML tradicional às redes neurais profundas e aos LLMs. Rodar a inferência dentro da aplicação de serving manteve as coisas simples até que os modelos superassem o processo. Um serviço de inferência independente deu à inferência hardware próprio, ao custo de um segundo control plane e de sobrecarga operacional. O serviço de inferência unificado mantém a separação e remove a maior parte desses custos, por meio de um protocolo padrão, um engine plugável e um control plane para os dois clusters. O resultado é um único caminho de inferência para ML tradicional, deep learning e LLMs, em que a localização é uma decisão de deploy, e não uma reescrita do modelo.

Trabalhos futuros incluem ajustar automaticamente as configurações de engine para metas de latência e custo, compartilhar capacidade de inferência entre aplicações, e adicionar mais frameworks e protocolos atrás do mesmo frontend. O artigo agradece aos engenheiros que trabalharam no serviço de inferência e no control plane unificado.

## 🧠 Modelos mentais
### O contrato de inferência como costura
**O modelo:** um contrato tipado entre o workflow e a etapa de inferência permite trocar a implementação por trás dele sem tocar no workflow. O contrato é o que mantém intercambiáveis uma regressão linear, uma rede neural e uma chamada de LLM.
**Como aplicar:** antes de mudar a forma como um componente roda, defina o contrato de entrada e saída que ele precisa manter. Depois pergunte se a mudança pode ser feita apenas atrás desse contrato.

### Um orçamento de CPU, uma unidade de escala, um domínio de falha
**O modelo:** co-localizar dois containers remove o salto de rede, mas faz com que compartilhem um orçamento de CPU, uma decisão de escala e um domínio de falha. Separá-los compra escala independente e isolamento de falhas, ao custo de um salto de rede e de um segundo deploy.
**Como aplicar:** use separação como padrão para cargas compartilhadas ou pesadas. Co-localize só quando a latência economizada superar o custo do acoplamento, que o artigo reserva para modelos sensíveis à latência ou muito leves.

### Encontre o tempo antes de culpar a rede
**O modelo:** no benchmark, o salto de rede custou cerca de 2 ms de 681 ms no p50, enquanto a maior parte de uma diferença de 161 ms veio de filas e contenção de threads dentro do cluster.
**Como aplicar:** divida uma diferença de latência em suas partes (rede, filas, computação) antes de escolher uma arquitetura para corrigi-la.

## 🔑 Principais conclusões
- Rodar a inferência dentro da JVM de serving via JNI limitou o alcance dos runtimes, o ritmo de atualização, os pools compartilhados de threads e memória e a granularidade de escala, e é por isso que a Netflix a tirou do processo.
- No benchmark, tirar a inferência da JVM do workflow foi o que mais importou: a configuração legada deu conta de 89 de 120 requisições por segundo, com p99 perto de 7,9 segundos e cerca de 1,7% de erros.
- O salto de rede custou cerca de 2 ms de 681 ms no p50. A maior parte da diferença de 161 ms no p50 entre remoto e co-localizado, com números iguais de CPU, veio de filas e contenção de threads dentro do cluster de inferência.
- A Netflix usa inferência remota como padrão e reserva a co-localização para modelos sensíveis à latência ou muito leves, porque a co-localização volta a acoplar orçamento de CPU, escala e domínio de falha.
- Um protocolo padrão (Open Inference Protocol sobre gRPC), uma única API de inferência e um control plane para os dois clusters são as três mudanças que permitem que ML clássico, deep learning e LLMs compartilhem um caminho.
- Depois do ajuste e de cerca de 16% mais CPUs, a inferência remota ainda ficou atrás da co-localizada em cerca de 16% no p50 e 18% no p99, mas pode escalar independentemente e rodar em GPUs. O artigo apresenta isso como um trade-off, não como uma vitória.
- O autor limita os resultados a uma carga baseada em CPU. Eles não classificam topologias em geral nem se aplicam ao serving de LLMs.

## 🏗️ Lente de arquitetura
| Aspecto | Neste artigo |
|---|---|
| Domínios do TOGAF | Aplicação (MSS e o serviço de inferência, frontend Java, API customizada substituída por um protocolo padrão, caminho pavimentado de microsserviços) e Tecnologia (frotas de CPU e GPU, clusters, engines, topologias de implantação). Dados e Negócio apenas de leve: o empacotamento de pesos e os contratos de tensores são tocados, e saídas voltadas ao membro (Continue Watching, pontuação de fraude) aparecem como contexto, mas nenhuma arquitetura de dados ou de negócio é modelada. |
| Escopo | Segmento ou capacidade. O artigo descreve uma plataforma de inferência compartilhada, usada por muitos workflows da Netflix. Não é empresarial nem um projeto único. |
| Stakeholders e preocupações (concerns) | Pesquisadores (exportar modelos e manter o workflow inalterado); equipes de plataforma e infraestrutura (deploy, rollback, custo, dois control planes virando um); chamadores como serviços Python, jobs em lote e aplicações com LLM (protocolo padrão, sem necessidade de cluster de workflow); donos de workflows de recomendação (latência, throughput, acesso a GPU). |
| Frameworks e notações | Nenhum citado. O artigo menciona protocolos e engines (Open Inference Protocol / KServe V2, API da OpenAI, gRPC, Triton, vLLM, JNI), mas nenhum framework ou notação de arquitetura como TOGAF, ArchiMate ou BPMN. |

### Decisões e trade-offs
- **JNI in-process versus serviço fora do processo:** as opções eram manter a inferência na JVM via JNI ou movê-la para um cluster dedicado. A Netflix escolheu o cluster. Isso custa um segundo sistema, com control plane e API próprios, além de um salto de rede de cerca de 2 ms no p50.
- **Topologia remota versus co-localizada:** a co-localização elimina o salto, mas compartilha um orçamento de CPU, uma unidade de escala e um domínio de falha. A Netflix usa remoto como padrão e reserva a co-localização para modelos sensíveis à latência ou muito leves. O custo é um esforço maior de ajuste e manutenção para o remoto, e cerca de 16% mais CPUs no benchmark.
- **API customizada versus protocolo padrão:** a Netflix adota Open Inference Protocol (KServe V2) sobre gRPC. O custo é que os clientes precisam sair da biblioteca cliente e do formato de requisição customizados, e os clientes de LLM recebem um container separado compatível com a API da OpenAI.
- **Manter o JNI como opção versus um caminho pavimentado único:** a Netflix está descontinuando o JNI e roteando toda a inferência pelo serviço. O custo é que todo modelo passa para a API única. O artigo não descreve o esforço de migração.
- **Acoplar pesos ao pacote do modelo:** o artigo declara a intenção de remover esse acoplamento mantendo o alinhamento de versões. Não descreve o mecanismo escolhido, então nenhuma decisão é registrada além do objetivo.
- **Um control plane versus dois:** a Netflix unifica deploy, roteamento e handshake dos dois clusters. O custo é que o cluster de inferência precisa estar implantado antes de o workflow ser declarado pronto.
- **Ajuste de engine no benchmark:** a Netflix reduziu o tamanho do chunk de 8.000 para 6.000 itens e aumentou as instâncias por pod de 24 para 32 na inferência remota. O artigo não dá um custo para esse ajuste além da contagem de CPUs que exigiu (296 CPUs, cerca de 16% a mais).

### Fundamentos em que se apoia
- [Domínio de arquitetura](/pt-br/foundations/architecture-domain.md) — o artigo nunca usa o termo "domínio"; ele cobre Aplicação e Tecnologia, e toca Dados e Negócio apenas de leve.
- [Arquitetura de Aplicações](/pt-br/foundations/application-architecture.md) — o artigo usa "aplicação" para um serviço de serving implantável, num sentido mais estreito que o dos grupos de capacidades de funções de negócio do TOGAF.
- [Arquitetura de Tecnologia](/pt-br/foundations/technology-architecture.md) — o artigo descreve diretamente os serviços e componentes tecnológicos: frotas de CPU e GPU, engines, clusters e topologias.
- [Arquitetura](/pt-br/foundations/architecture.md) — o artigo descreve os elementos do sistema, seus relacionamentos e princípios de design de forma informal ("contratos", "costura", "caminho pavimentado"), sem o enquadramento da ISO 42010.
- [Capacidade de negócio](/pt-br/foundations/business-capability.md) — o artigo cita saídas voltadas ao membro como contexto de negócio, mas não modela capacidades.

## 🏛️ Para o Kenji
Esta é a sua interpretação, não a do autor. No trabalho de um arquiteto, o artigo é um caso concreto de separar um runtime compartilhado de uma aplicação, e do custo de fazer isso: um segundo control plane, um salto de rede e uma API padrão que os clientes precisam adotar. Ele se mapeia para decisões de Aplicação e Tecnologia e para um trade-off de capacidade de plataforma que importa numa análise de make-or-buy em nível de MBA. Pergunta que ele levanta: no seu próprio ambiente, o que precisaria ser verdade para que um nível de inferência dedicado pagasse seu segundo control plane?

## 📚 Plano de leitura
### Do artigo
- O texto do artigo não cita links. O autor se refere a posts anteriores apenas pelo título (In-House LLM Serving at Netflix, e o primeiro post da série sobre a abstração de API e o roteamento de tráfego); procure esses títulos no Netflix Tech Blog.
### Para aprofundar
- O post anterior da série da Netflix sobre a abstração de API e o roteamento de tráfego da plataforma — a camada sobre a qual este design de inferência se apoia.
- In-House LLM Serving at Netflix — o post da era MSS sobre serving de LLMs, ao qual o artigo se liga conceitualmente.
- Open Inference Protocol (KServe V2) — o protocolo padrão agora usado como API de inferência.
- NVIDIA Triton Inference Server e vLLM — os dois engines que o design hospeda atrás de um frontend único.
- TOGAF 9.2 — o vocabulário de arquitetura usado na lente acima.

## 🔗 Conceitos
- [Model serving](/pt-br/concepts/ai-ml/model-serving.md)
- [Throughput/latência/custo de inferência](/pt-br/concepts/ai-ml/inference-tradeoffs.md)
- [Treinamento versus inferência](/pt-br/concepts/ai-ml/training-vs-inference.md)
- [gRPC](/pt-br/concepts/backend-systems/grpc.md)
- [Latência, throughput e cauda de latência](/pt-br/concepts/backend-systems/latency-throughput.md)
- [Control plane](/pt-br/concepts/cloud-infra/control-plane.md)
- [Escalabilidade (vertical e horizontal)](/pt-br/concepts/backend-systems/scalability.md)
- [Microsserviços](/pt-br/concepts/architecture/microservices.md)
- [Sistema distribuído](/pt-br/concepts/backend-systems/distributed-system.md)
- [Redes neurais e deep learning](/pt-br/concepts/ai-ml/deep-learning.md)
- [Large language model e foundation model](/pt-br/concepts/ai-ml/large-language-model.md)
- ['MLOps e LLMOps'](/pt-br/concepts/ai-ml/mlops-llmops.md)
