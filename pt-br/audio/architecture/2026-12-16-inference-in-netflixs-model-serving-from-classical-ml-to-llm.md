---
type: Narration
title: 'Inferência no model serving da Netflix: do ML clássico aos LLMs'
description: 'Episódio de áudio (cerca de 7 minutos) sobre a nota "Inferência no model serving da Netflix: do ML clássico aos LLMs".'
narrates: /notes/architecture/2026-12-16-inference-in-netflixs-model-serving-from-classical-ml-to-llm.md
order: 1
est_minutes: 7
style: dialogue
lang: pt-br
translation_of: /audio/architecture/2026-12-16-inference-in-netflixs-model-serving-from-classical-ml-to-llm.md
---
A: {Upbeat, curious, leaning in} O episódio de hoje é sobre um post do Netflix Tech Blog chamado "Inference in Netflix's Model Serving: From Classical ML to LLMs", de Rajat Shah, Fan Yang e Daneo Zhang. ML é machine learning, e LLM é large language model.

B: {Calm, confident} Por que um arquiteto deveria se importar? Porque é um caso real de tirar um runtime compartilhado de dentro de uma aplicação. A Netflix passou a inferência dos modelos pra um serviço próprio, e todo tipo de modelo agora passa por um único caminho. |Uhum.|

A: {Curious} Todo tipo? Até os large language models?

B: {Calm, confident explanation with natural pauses} Todos. <short pause> Machine learning clássico, deep learning e LLMs usam esse mesmo caminho. Então, onde o modelo roda vira uma decisão de deploy, não uma reescrita.

A: {Thoughtful, slowing down} Então qual é a tese, em palavras simples?

B: {Calm, confident explanation with natural pauses} A Netflix parou de rodar modelos dentro da aplicação de serving. Agora a inferência roda num serviço dedicado, baseado em padrões, sob um único control plane. <short pause> Um parêntese rápido: control plane é a camada de gerenciamento que faz o deploy e roteia os serviços, enquanto o data plane é o que de fato atende o tráfego.

A: {Reflective, checking it landed} Ou seja, o modelo pode mudar de lugar sem que o workflow perceba.

B: {Warm, agreeing} |É.| Isso mesmo, essa é a ideia. Bora ver os detalhes.

A: {Curious, leaning in} O que conta como um modelo na Netflix?

B: {Calm} É um workflow autocontido que transforma uma requisição em um resultado. Ele busca os dados, constrói as features, roda um artefato treinado e depois pós-processa a saída num score ou numa lista ranqueada. Ele é distribuído como um único artefato versionado, então a mesma lógica roda no treino e no serving ao vivo.

A: {Curious} E a peça que roda o modelo treinado?

B: {Calm, confident explanation with natural pauses} É a etapa de inferência. Ela executa o modelo sobre as entradas já preparadas e cuida do carregamento e dos recursos. Boa parte do artigo fala de onde essa etapa roda e como ela escala. O resto do workflow fica fixo.

A: {Thoughtful} Me dá um exemplo.

B: {Warm, explanatory} O exemplo que o texto usa é a fileira "Continue Watching". O workflow busca fatos sobre o membro e sobre cada título candidato, calcula as features como tensores, que são arrays de números, pontua cada título com uma rede neural, e depois ranqueia e registra o resultado. A chamada de pontuação é a etapa de inferência.

A: {Quick and curious} Um parêntese rápido: o que é um contrato aqui?

B: {Calm} É um acordo tipado sobre o que entra e o que sai da etapa de inferência. Os modelos clássicos recebem um vetor de features e devolvem um score. Os modelos de deep learning recebem tensores em lote. Os LLMs recebem uma requisição de chat no formato da OpenAI API. Então dá pra trocar um modelo linear por uma rede neural, ou por um LLM, e o workflow ao redor continua intacto.

A: {Skeptical, half-joking} Então o contrato é a costura.

B: {Calm} Exato. Essa costura permite à Netflix mudar como a inferência executa sem tocar no workflow.

A: {Curious} E antes disso tudo, onde a inferência ficava?

B: {Calm, confident} No processo Java, via JNI. Um parêntese rápido: o Java Native Interface é o jeito de código Java chamar bibliotecas escritas em C ou C++. Os serviços da Netflix são majoritariamente Java, mas as ferramentas de ML são majoritariamente Python. O deep learning precisava de um runtime nativo como o LibTorch, que não tem versão Java, então usaram bindings JNI.

A: {Thoughtful} E isso aguentou por um tempo?

B: {Calm} Até os modelos ficarem mais pesados. <short pause> O artigo lista quatro limites.

A: {Leaning in} Pode continuar.

B: {Calm, confident explanation with natural pauses} Alcance: cada upgrade exigia atualizar cada binding, e engines como Triton e vLLM simplesmente não podiam ser usadas. Recursos compartilhados: as threads de requisição e os pools de threads de inferência disputam os mesmos cores, com um único conjunto de configurações para todos os modelos. Memória: os pesos podem ficar fora do heap, então a memória nativa cresce enquanto o heap parece saudável, até o sistema operacional matar o processo. E uma única alavanca de escala: para adicionar capacidade de inferência, você escala a aplicação inteira.

A: {Surprised, half laughing} O heap parece bem e o processo morre mesmo assim?

B: {Wry, calm} <chuckles> Isso. Por isso olhar só para o heap é um anti-pattern.

A: {Curious} Então, o que a Netflix fez?

B: {Calm} Primeiro, um passo intermediário: o Model Scoring Service. A etapa de inferência dele chamava um cluster separado via gRPC, um framework de chamadas remotas tipadas. Como a chamada implementava o mesmo contrato, quase nada mais mudou. Para os pesquisadores, foi quase invisível.

A: {Upbeat} E o design final?

B: {Calm, confident} Três mudanças. <short pause> Um único control plane faz o deploy e roteia tanto o workflow quanto os clusters de inferência. Um protocolo padrão, o Open Inference Protocol, também chamado KServe V2 e enviado via gRPC, substitui a API customizada. E um único caminho de inferência para todos os modelos, porque o JNI está sendo descontinuado.

A: {Curious} Quem de fato roda o modelo?

B: {Calm, explanatory} Cada container junta um frontend Java com uma engine plugável. Um parêntese rápido: a engine é o runtime que executa o modelo. O Triton, o servidor de inferência open source da NVIDIA, cuida das redes profundas grandes. Um backend Python cobre modelos Python gerais. O vLLM, uma engine de alto throughput, serve os LLMs. Adicionar um framework significa plugar uma engine, não procurar uma biblioteca Java.

A: {Curious} Outros chamadores podem usar esse cluster?

B: {Calm} Podem. Serviços Python, jobs batch ou aplicações de LLM que já têm tensores ou prompts podem chamá-lo direto, |Isso.| sem um cluster de workflow na frente.

A: {Thoughtful, practical} Onde um arquiteto veria isso?

B: {Calm} Sempre que você separa um componente compartilhado pesado da aplicação que o chama. Um modelo pesado pode deixar os leves sem recurso, e escalar a aplicação inteira por causa de um modelo desperdiça gasto. |Uhum.| A Netflix usa inferência remota por padrão e reserva a co-localização para modelos muito leves ou sensíveis à latência.

A: {Serious, leaning in} Agora, com o que a gente deve tomar cuidado?

B: {Calm} Dois clusters precisam fazer deploy, escalar e dar rollback juntos, e o cluster de inferência precisa estar no ar antes de o workflow ser declarado pronto.

A: {Curious} E a co-localização? Por que não usar em tudo?

B: {Calm, confident explanation with natural pauses} Ela elimina o salto de rede, mas acopla os containers. Eles dividem um orçamento de CPU, uma unidade de escala e um domínio de falha. A Netflix usa só onde a latência economizada compensa esse acoplamento.

A: {Pointed} E a rede era a culpada no benchmark?

B: {Calm, confident} Não. Na mediana, o salto adicionou uns dois milissegundos de seiscentos e oitenta e um. A maior parte dos cento e sessenta e um milissegundos de diferença veio de fila e contenção de threads dentro do cluster de inferência. |Ah.| Um parêntese rápido: p99 é a latência abaixo da qual ficam noventa e nove por cento das requisições. Quebre a diferença em partes antes de culpar a rede.

A: {Surprised} E depois do ajuste?

B: {Calm} A remota melhorou, mas ainda ficou atrás da co-localizada em uns dezesseis por cento na mediana e dezoito por cento no p99. Em troca, ela escala de forma independente e pode rodar em GPUs. O artigo chama isso de trade-off, não de vitória.

A: {Cautious} Isso se generaliza?

B: {Calm} Pelo que o artigo diz, não. Ele cobre uma carga de recomendação baseada em CPU. Não classifica topologias em geral, e não cobre o serving de LLMs.

A: {Calm, wrapping up} <long pause> Então: a Netflix tirou a inferência de dentro da aplicação de serving e colocou num serviço dedicado, baseado em padrões. Um caminho agora cobre modelos clássicos, deep learning e LLMs, então o lugar do modelo é uma decisão de deploy. O preço é um segundo control plane, um salto de rede, e uma API padrão que os clientes precisam adotar. Duas perguntas pra você, Kenji. No seu próprio ambiente, o que precisaria ser verdade pra que um tier de inferência dedicado se pagasse com esse segundo control plane? E quando aparece uma diferença de latência, como você a dividiria em rede, fila e computação antes de escolher uma correção?
