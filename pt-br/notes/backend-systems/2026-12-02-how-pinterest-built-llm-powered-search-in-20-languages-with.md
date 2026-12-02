---
type: Article Summary
title: Como a Pinterest construiu uma busca com LLM em 20 idiomas com treinamento mínimo
description: A Pinterest destilou um juiz de relevância baseado em LLM em um modelo aluno rápido, e testes online melhoraram a qualidade do ranqueamento da busca ao vivo.
resource: https://blog.bytebytego.com/p/how-pinterest-built-llm-powered-search
tags:
- backend-systems
- distillation
- fine-tuning
- embedding
- large-language-model
- model-evaluation
- supervised-learning
- lora
- training-vs-inference
- inference-tradeoffs
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-02T06:47:00-03:00'
sources:
- resource: https://blog.bytebytego.com/p/how-pinterest-built-llm-powered-search
  title: How Pinterest Built LLM-Powered Search in 20 Languages With Minimal Training
  author: ByteByteGo
status: stable
source_url: https://blog.bytebytego.com/p/how-pinterest-built-llm-powered-search
source: ByteByteGo
source_type: blog
published: '2026-12-01'
domain: backend-systems
concepts:
- distillation
- fine-tuning
- embedding
- large-language-model
- model-evaluation
- supervised-learning
- lora
- training-vs-inference
- inference-tradeoffs
- cross-encoder
selected_by: theme
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/42abaf74172d81ba9f39f6c5141255d0
lang: pt-br
translation_of: /notes/backend-systems/2026-12-02-how-pinterest-built-llm-powered-search-in-20-languages-with.md
---

## 🎯 Tese central
A Pinterest usou um modelo grande de linguagem como juiz de relevância offline e destilou seus julgamentos em um modelo pequeno e rápido que ranqueia os resultados de busca ao vivo. Testes online mostraram melhor qualidade de busca.

## 🧭 Por que o autor escreveu
A busca precisa encontrar e ordenar Pins a partir de algumas palavras de intenção, e um LLM julgando cada candidato na velocidade da busca ao vivo seria caro e lento demais. Se a abordagem funcionar, a qualidade do julgamento de um modelo grande pode ser reaproveitada com o custo de um modelo pequeno, que é o que os experimentos do artigo pretendem mostrar.

## Introdução
Uma consulta como "ideias para jardim pequeno em varanda" expressa uma intenção em poucas palavras. A Pinterest precisa encontrar os Pins úteis que podem atender a essa consulta e decidir como ordená-los. Um Pin é um conteúdo que contém uma imagem ou vídeo e, às vezes, um link para uma página externa. Relevância de busca mede o quanto um Pin atende à intenção por trás da consulta.

A Pinterest usa um modelo de linguagem poderoso para julgar a relevância, mas executar esse modelo repetidamente durante as buscas ao vivo seria caro. Por isso, o modelo é usado para produzir dados de treinamento para um modelo menor que possa responder rapidamente. O roteiro do artigo cobre cinco partes:
- Como a Pinterest define relevância
- Como um modelo de linguagem recebe informação suficiente para julgar um Pin
- Como a Pinterest treinou seu modelo para fazer os julgamentos corretos
- Como ela transfere esses julgamentos para um sistema de busca em produção ao vivo
- Como o custo do treinamento foi reduzido

O artigo diz que se baseia em detalhes publicamente compartilhados de várias fontes e pede que os leitores apontem imprecisões.

## Como a Pinterest define relevância
### Intenção de busca
A relevância de busca começa por entender o pedido, não por casar as palavras que o usuário digitou. Para a consulta "varanda", um Pin que mostra um arranjo compacto de plantas em uma varanda é altamente relevante. A foto de um jardim paisagístico enorme pode parecer atraente e popular, mas é menos útil quando o espaço é limitado. O ponto é que popularidade e utilidade podem divergir, então a relevância precisa ser medida em relação à intenção.

### Engajamento versus relevância
A Pinterest quer um objetivo explícito de relevância junto com suas previsões de engajamento. Engajamento estima se as pessoas provavelmente vão interagir com algo. Relevância estima se aquilo atende ao que elas buscaram. O artigo diz que essas medições podem se complementar, mas respondem a perguntas diferentes; portanto, um Pin que recebe muitas interações não é automaticamente uma boa resposta para a consulta.

> ❌ **Anti-padrão — engajamento usado como relevância:** ranquear Pins pela frequência com que são clicados ou salvos e tratar isso como o quanto eles respondem à consulta. **Por que as pessoas fazem isso:** engajamento é um sinal fácil de registrar, e o artigo observa que os logs de busca registram engajamentos. **Consequência:** resultados populares, mas menos úteis, como o enorme jardim paisagístico do exemplo, podem subir no ranking. **Correção:** manter um julgamento de relevância separado e combiná-lo com as previsões de engajamento, em vez de substituir um pelo outro.

### Cinco níveis de relevância (L1 a L5)
A relevância tem graus, então a Pinterest usa cinco níveis:
- L5 significa altamente relevante. Corresponde diretamente à consulta ou se alinha de perto a ela.
- L4 significa relevante. É uma correspondência próxima ou um substituto útil, ainda que com pequenas diferenças.
- L3 é para marginalmente relevante. O resultado pode se relacionar com a consulta, mas atende apenas a parte da intenção.
- L2 significa irrelevante. Pertence à categoria geral, mas não atende à consulta.
- L1 é para altamente irrelevante. O resultado não tem nenhuma relação com a busca.

Os níveis formam uma escala ordenada. Um resultado L4 é claramente melhor que um L3, e é por isso que o artigo depois avalia acurácia e separação em vários pontos de corte.

### Rótulos como classificação multiclasse
Anotadores humanos usam essas diretrizes para rotular exemplos, cada um formado por uma consulta e um Pin. Os exemplos rotulados formam a linha de base a partir da qual o modelo aprende. Como cada exemplo pertence a um dos cinco níveis, a tarefa é uma classificação multiclasse: dados uma consulta e informações sobre um Pin, prever sua relevância entre as categorias. Os rótulos vêm de pessoas treinadas, o que o artigo depois identifica como a parte cara do processo.

## Como fornecer informações ao modelo de linguagem sobre um Pin
Antes que um modelo possa julgar a relevância, ele precisa de uma representação útil do conteúdo. Isso é difícil na Pinterest porque grande parte do conteúdo é visual. Uma imagem pode comunicar informações que o título deixa de fora. Um Pin chamado "minha sala favorita" pode mostrar um estilo de móvel, uma paleta de cores e um layout de cômodo específicos sem mencionar nada disso no título. Por isso, a Pinterest reúne texto de várias fontes, e cada fonte oferece uma visão diferente do Pin.

### Títulos e descrições do Pin
São escritos pelo usuário que criou o Pin. Descrevem o que o criador pretendia, mas costumam ser curtos e podem omitir detalhes que a imagem mostra.

### Títulos e descrições de páginas web vinculadas
Quando um Pin leva a uma página web, o título e a descrição dessa página acrescentam informações sobre o conteúdo por trás do Pin. O exemplo do artigo é um Pin de receita. A página vinculada pode deixar o prato e seus ingredientes muito mais claros do que a descrição curta que o usuário escreveu no Pinterest.

### Legendas sintéticas de imagens
Para obter informações da própria imagem, a Pinterest gera legendas sintéticas com o BLIP, um modelo existente de legendagem de imagens. Uma legenda pode mencionar uma mesa de jantar de madeira, luminárias penduradas e paredes brancas, o que dá ao modelo de relevância evidência textual sobre o conteúdo visual.

> 🔎 Contexto adicional: o BLIP é um modelo pré-treinado que recebe uma imagem como entrada e gera uma descrição textual dela. A legenda é texto simples, então pode ser fornecida ao mesmo modelo de linguagem que as outras fontes de texto.

### Títulos de boards
Os usuários salvam Pins em boards, que são coleções que eles organizam. Se um usuário salva uma imagem em boards sobre cozinhas compactas, os títulos dos boards acrescentam contexto sobre como ele pode interpretar e usar a imagem.

### Tokens de consultas com alto engajamento
São tokens extraídos de buscas históricas que levaram a forte engajamento com um Pin nos últimos anos. Eles ajudam o modelo a entender os tipos de busca para os quais as pessoas acharam o Pin útil, informação que o próprio texto do Pin não contém.

### Visões complementares de um mesmo Pin
O artigo ressalta que essas fontes se complementam. Uma legenda descreve os objetos visíveis, uma página web descreve o conteúdo vinculado, e os títulos de boards capturam o contexto escrito pelos usuários. Juntas, elas dão ao modelo professor uma compreensão mais rica do que o título sozinho poderia oferecer. A qualidade do julgamento de relevância depende, portanto, em parte da qualidade dessa descrição, e um LLM capaz ainda precisa de informações sobre o que o Pin contém.

> ❌ **Anti-padrão — julgar um Pin apenas pelo título:** usar o título como o único texto que o modelo vê. **Por que as pessoas fazem isso:** o título é o texto mais óbvio para alimentar um modelo. **Consequência:** conteúdo visual ou dependente de contexto, como o Pin "minha sala favorita", é julgado com quase nenhuma informação. **Correção:** reunir texto das outras fontes listadas no artigo (legendas, páginas vinculadas, títulos de boards, tokens de consulta) e fornecer todas ao modelo.

## Como a Pinterest treinou o modelo professor
Depois que a Pinterest reúne o texto de um Pin, ela combina esse texto com a consulta de busca e passa os dois por um LLM.

### Cross-encoder
A arquitetura é um cross-encoder. Sua principal característica é processar a consulta e o texto do candidato juntos, para que consiga modelar a relação entre o pedido e o conteúdo. Considere a busca "bolo de aniversário sem ovos". Um candidato pode conter muitas palavras correspondentes e ainda descrever um bolo que exige ovos. Quando o pedido é processado junto com as informações da receita, o modelo consegue reconhecer que os ingredientes importam. A alternativa é transformar a consulta e o Pin em representações compactas separadas e compará-las, o que é mais barato por comparação, mas deixa menos espaço para uma interação detalhada. O processamento conjunto oferece interação mais detalhada, mas custa mais computação para cada par.

O LLM produz uma representação da entrada combinada. Essa representação passa por um pequeno perceptron multicamadas (MLP), que a converte em pontuações para os cinco níveis de relevância.

### Ajuste fino do professor
A Pinterest parte de modelos de linguagem pré-treinados e os adapta com seus exemplos anotados por humanos. Isto é [ajuste fino](/pt-br/concepts/ai-ml/fine-tuning.md). O modelo começa com o conhecimento do pré-treinamento e depois aprende a aplicá-lo às diretrizes de relevância específicas da Pinterest. O resultado é um modelo especializado na tarefa de relevância, e é por isso que ele pode servir como professor.

### Perda de entropia cruzada
O treinamento usa a perda de entropia cruzada, que mede o quanto as pontuações previstas diferem dos rótulos de treinamento. Se um humano julgou um Pin como altamente relevante, mas o modelo deu a essa categoria uma probabilidade muito baixa, o treinamento ajusta o modelo para reduzir essa discordância. Ao longo de muitos exemplos, o modelo aprende a tarefa de relevância da Pinterest, e suas previsões depois se tornam a supervisão para um segundo modelo.

## Por que o professor precisa de um aluno menor
Um cross-encoder pode fazer julgamentos úteis, mas cada par consulta-Pin exige sua própria passagem conjunta pelo modelo.

### A relevância depende do par
O mesmo Pin pode merecer avaliações muito diferentes para buscas diferentes. A foto de um sofá vermelho é ótima para "móveis vermelhos para sala de estar" e inútil para "móveis azuis para quarto". A relevância depende, portanto, da combinação entre consulta e conteúdo, e não só do conteúdo.

> ❌ **Anti-padrão — pontuar um Pin sem a consulta:** atribuir a cada Pin uma única pontuação de relevância reutilizada em todas as buscas. **Por que as pessoas fazem isso:** uma pontuação por item pode ser calculada uma vez e armazenada. **Consequência:** o sofá vermelho recebe a mesma pontuação para as buscas de sala de estar e de quarto, então uma delas fica errada. **Correção:** pontuar pares consulta-Pin, por isso o professor é um cross-encoder e o aluno recebe atributos da relação consulta-Pin.

### Pressão de custo e latência online
Na escala da Busca da Pinterest, executar um LLM sobre os pares candidatos gera muito custo computacional e pressão sobre o tempo de resposta. Os usuários querem resultados rápidos, e a pontuação de relevância é apenas uma parte da produção desses resultados. Usar o modelo mais forte diretamente em cada candidato no momento da entrega é o desenho mais simples, mas os números do artigo mostram por que isso não serve à busca ao vivo.

> ❌ **Anti-padrão — executar o LLM em cada candidato no momento da entrega:** chamar o modelo grande dentro do caminho da requisição ao vivo para cada par consulta-candidato. **Por que as pessoas fazem isso:** é a forma mais direta de usar o melhor modelo. **Consequência:** alto custo computacional e respostas lentas para cada busca. **Correção:** destilar os julgamentos do modelo em um aluno menor que roda online, e manter o professor offline.

### Destilação de conhecimento
A Pinterest resolve isso com [destilação](/pt-br/concepts/ai-ml/distillation.md) de conhecimento. Um modelo professor capaz gera previsões, e um modelo aluno menor aprende a reproduzi-las. A destilação transfere comportamento útil por meio de exemplos de treinamento, e não por meio de pesos compartilhados. O aluno pode ter uma arquitetura diferente e entradas diferentes, porque seu objetivo é aprender os julgamentos de relevância do professor.

### Técnicas de redução de custo para treinar o professor
Outras técnicas facilitam o treinamento de modelos professores maiores. O QLoRA combina pesos de modelo comprimidos com pequenos adaptadores treináveis. A precisão mista reduz a precisão numérica usada em partes da computação. O checkpointing de gradientes troca computação adicional por menor uso de memória. O artigo diz que essas técnicas ajudam a reduzir os custos de treinamento.

> 🔎 Contexto adicional: o QLoRA é um método de ajuste fino que mantém o modelo base em forma comprimida (quantizada) e treina pequenos adaptadores LoRA sobre ele. Ele permite ajustar um modelo grande com muito menos memória do que o ajuste fino completo exigiria.

### Professor offline, aluno online
O professor roda offline, fora do caminho que precisa responder à busca de um usuário. Suas previsões se tornam material de treinamento. O aluno roda online, onde precisa calcular pontuações de relevância rápido o bastante para a busca ao vivo. A divisão professor-aluno é o que permite à equipe usar a qualidade do professor sem pagar seu custo de entrega.

## Transformando logs de busca em conjunto de treinamento
Rótulos humanos são um ponto de partida valioso, mas coletá-los é caro, porque pessoas treinadas precisam examinar pares consulta-Pin segundo as diretrizes.

### Impressões e engajamentos nos logs de busca
A Pinterest já tem uma fonte de exemplos muito maior nos seus logs de busca. Os logs contêm impressões, que registram conteúdo exibido durante as buscas, e engajamentos, que registram interações com esse conteúdo. O conjunto de dados de origem tem bilhões de linhas. No entanto, saber que um Pin foi exibido ou clicado não gera automaticamente um julgamento de relevância em cinco níveis. Esse julgamento ausente é o que o professor fornece.

### Soft labels
No fluxo de treinamento, o professor gera soft labels que pontuam cada par em todos os cinco níveis de relevância. Um par pode receber probabilidade substancial tanto em L4 quanto em L5. Comparado a um rótulo fixo único, isso dá ao aluno mais contexto sobre a incerteza do professor, além da categoria que ele prefere.

### Destilação de conhecimento encontra aprendizado semissupervisionado
O artigo observa que esse processo combina duas ideias. A destilação de conhecimento transfere informação do professor para o aluno. O [aprendizado semissupervisionado](/pt-br/concepts/ai-ml/supervised-learning.md) usa um conjunto de exemplos rotulados por humanos junto com uma coleção bem maior que não tem rótulos de relevância. O professor rotula a coleção sem rótulos, de modo que o aluno aprende com ambas.

### Cobertura de países, idiomas e tendências
Os logs de busca ampliam a cobertura dos dados de treinamento. Eles contêm consultas de diferentes países e idiomas, junto com interesses em mudança e conceitos sazonais que podem estar ausentes do conjunto rotulado por humanos. O artigo acrescenta que um professor multilíngue pode aplicar suas capacidades linguísticas a esses exemplos, o que dá ao aluno uma coleção mais variada de pares consulta-Pin.

## Como o modelo aluno pontua os resultados da busca ao vivo
O aluno é uma rede neural feed-forward leve. Suas entradas são atributos que o sistema de busca já possui, organizados em três grupos.

### Rede feed-forward leve
Uma rede feed-forward passa suas entradas por camadas de somas ponderadas e funções não lineares para produzir saídas. Aqui, as saídas são pontuações para os cinco níveis de relevância. Por ser pequena, pode ser avaliada rapidamente para cada candidato durante a busca ao vivo. Durante o treinamento, ela aprende a reproduzir as previsões do professor, e durante a busca ao vivo calcula suas próprias previsões a partir de seus atributos. Os julgamentos do professor ficam, então, incorporados em seus parâmetros.

### Atributos da consulta
O primeiro grupo descreve a consulta. Inclui informações sobre os interesses da consulta e sua intenção de compra, além de um [embedding](/pt-br/concepts/ai-ml/embedding.md) de consulta do SearchSAGE.

### Embeddings
O artigo define um embedding como um conjunto de números que representa as características de um ponto de dados, como uma consulta ou uma imagem. Um modelo treinado aprende essas representações, e outros modelos podem então usá-las como entradas. A Pinterest usa vários deles aqui.

### Atributos do Pin
O segundo grupo descreve o Pin. Usa embeddings do PinSAGE, embeddings visuais da imagem e embeddings de Pin do SearchSAGE. Juntos, eles oferecem várias visões numéricas do conteúdo candidato.

### Atributos da relação consulta-Pin
O terceiro grupo descreve como a consulta e o Pin se relacionam. Inclui pontuações de correspondência de texto, pontuações BM25 em vários campos de texto e taxas históricas de engajamento para o par. O BM25 é um método tradicional de pontuação de busca que compara os termos da consulta com o texto de um documento e considera quão informativo é um termo e o tamanho do texto. Esses atributos dão ao aluno evidência direta de correspondência de palavras, ao lado das representações aprendidas.

### Combinação com engajamento no ranking final
A pontuação de relevância do aluno é uma entrada do ranking final, ao lado de outras previsões de engajamento. O artigo apresenta isso como uma forma de conectar o novo modelo à meta do produto: mostrar conteúdo que atende à busca e garantir que as pessoas considerem vale a pena interagir com ele.

## A avaliação da abordagem
A Pinterest avalia várias partes da abordagem para ver quais decisões produziram a melhoria.

### Acurácia de 5 níveis
Esta medida verifica se a categoria prevista corresponde ao rótulo de avaliação. Ela é rigorosa. Se o modelo prevê L4 quando o rótulo é L5, isso conta como erro, mesmo que os dois níveis descrevam conteúdo útil.

### AUROC nos pontos de corte de relevância
A equipe também relata o AUROC, que mede o quão bem as pontuações do modelo separam grupos de exemplos. Eles usam pontos de corte nos níveis 3, 4 e 5. Por exemplo, um corte em L4 pergunta o quão bem o modelo separa os exemplos L4 e L5 dos exemplos de relevância menor. O artigo diz que isso importa porque o ranking precisa encontrar os candidatos mais fortes.

> 🔎 Contexto adicional: o AUROC é a área sob a curva ROC. Ele equivale à probabilidade de que um exemplo positivo escolhido ao acaso receba uma pontuação maior que um exemplo negativo escolhido ao acaso; 1.0 é separação perfeita e 0.5 é o acaso.

### Experimento 1: escolha do modelo de linguagem
Este experimento compara modelos de linguagem mantendo fixos os atributos de texto do Pin e o comprimento máximo de entrada. A linha de base apenas com SearchSAGE atinge 50.3% de acurácia. O modelo mais forte testado, Llama-3-8B, atinge 60.2%. O artigo conclui que o modelo de linguagem testado extrai informação de relevância além do que a linha de base baseada em embeddings oferece.

### Experimento 2: texto fornecido ao professor
Este experimento mantém fixos o modelo e o comprimento máximo do texto, e varia o texto. A acurácia sobe de 45.7% usando apenas legendas sintéticas para 58% usando o conjunto completo de atributos de texto, que acrescenta títulos, descrições, informações de páginas vinculadas, títulos de boards e informações históricas de consulta. O artigo conclui que representações melhores do Pin melhoram os julgamentos mesmo quando o modelo subjacente não muda.

### Experimento 3: quantidade de dados de treinamento do aluno
Um aluno treinado com cerca de 300K rótulos humanos atinge 48.4% de acurácia. Treinando com 30 milhões de rótulos gerados pelo professor, isso sobe para 54.8%. O artigo apresenta isso como o valor prático da destilação: uma grande coleção de julgamentos do professor pode treinar um modelo de produção mais forte do que os rótulos humanos disponíveis sozinhos.

## Conclusão
Experimentos offline mostram que um modelo prevê melhor em um conjunto de avaliação. A questão que resta é se essas previsões melhoram a experiência de busca, então a Pinterest fez um experimento A/B online comparando feeds de busca produzidos com e sem o novo modelo de relevância.

### nDCG@20
Uma medida online é o nDCG@20, que mede a relevância nas primeiras 20 posições e dá mais peso aos resultados mais próximos do topo. Um Pin altamente relevante na posição um contribui mais do que o mesmo Pin no fim da lista. O artigo diz que isso é um bom indicador da experiência do usuário, porque as pessoas veem os primeiros resultados antes de decidir se continuam procurando. A Pinterest relata uma melhoria de 2.18% no nDCG@20. O artigo não diz se essa mudança é relativa ou absoluta.

> 🔎 Contexto adicional: nDCG é o ganho cumulativo descontado normalizado. O "@20" significa que apenas as 20 primeiras posições são pontuadas, com o ganho de cada posição descontado pela sua classificação e normalizado em relação à ordenação ideal.

### Avaliações humanas de relevância
A equipe também realizou avaliações humanas de relevância em vários países. O artigo relata melhorias para Estados Unidos, Alemanha, França e Reino Unido, mas não apresenta números para eles.

### Search fulfillment
O search fulfillment acompanha as sessões de busca que terminam em uma ação do usuário de alta relevância. A Pinterest relata melhorias de 0.7% para o tráfego dos EUA e de 2.0% para o tráfego fora dos EUA. O artigo apresenta isso como o elo entre os ganhos de relevância e as mudanças no comportamento do usuário.

## 🧠 Modelos mentais
### A relevância pertence ao par
**O modelo:** A relevância de um resultado é uma propriedade da consulta e do candidato juntos, não do candidato sozinho. O sofá vermelho é certo para uma busca e errado para outra.
**Como aplicar:** Ao avaliar um ranqueador, julgue pares consulta-item e evite armazenar uma pontuação de qualidade fixa por item quando a consulta muda o seu significado.

### Mantenha engajamento e relevância separados
**O modelo:** Engajamento diz que as pessoas interagiram com algo. Relevância diz que aquilo respondeu à pergunta. O artigo trata ambos como sinais complementares que respondem a perguntas diferentes.
**Como aplicar:** Meça cada sinal separadamente e depois combine-os deliberadamente no ranking final.

### Professor offline, aluno online
**O modelo:** Use o juiz mais capaz onde custo e latência não importam, e depois transfira seus julgamentos para um modelo pequeno que roda no caminho da requisição.
**Como aplicar:** Pergunte qual parte do sistema precisa responder em milissegundos e coloque ali apenas o modelo barato e destilado. Gere rótulos de treinamento do modelo caro em lote.

### Visões complementares de um mesmo item
**O modelo:** Nenhuma fonte de texto isolada descreve um item por completo. Legendas descrevem o que está visível, páginas vinculadas descrevem o destino, e rótulos escritos pelo usuário descrevem intenção e contexto.
**Como aplicar:** Antes de julgar um item com um modelo, liste as fontes que o descrevem e verifique quais delas o modelo realmente vê.

## 🔑 Principais conclusões
- A Pinterest usou um LLM como professor que rotula pares consulta-Pin em cinco níveis de relevância (L1 a L5), e um pequeno modelo aluno reproduz esses rótulos para a busca ao vivo.
- Relevância e engajamento são medidas separadas. O artigo trata relevância como a questão de saber se um Pin atende à consulta.
- O texto dos Pins foi enriquecido com várias fontes, incluindo legendas do BLIP, texto de páginas vinculadas, títulos de boards e tokens de consulta, porque o título de um Pin visual pode deixar de fora o que o Pin mostra.
- Logs de busca com bilhões de linhas fornecem muito mais exemplos de treinamento do que os rótulos humanos, e o professor preenche os julgamentos de relevância ausentes como soft labels.
- Acrescentar 30 milhões de rótulos gerados pelo professor elevou a acurácia do aluno para 54.8%, comparado a 48.4% com cerca de 300K rótulos humanos.
- No teste A/B online, o nDCG@20 melhorou 2.18%, e o search fulfillment subiu 0.7% para o tráfego dos EUA e 2.0% para o tráfego fora dos EUA.
- A acurácia é uma medida rigorosa, então a equipe também relata o AUROC nos pontos de corte L3, L4 e L5.

## 🏛️ Para o Kenji
Sua interpretação, não a do autor: a divisão professor-aluno é uma decisão de arquitetura geral. Ela separa o custo do julgamento, que pode ser pago offline em lotes, da latência do caminho ao vivo, que precisa continuar pequena. Seu trabalho de arquitetura em decisões assistidas por IA pode usar a mesma divisão quando um modelo mais forte for caro demais para ser chamado em tempo de execução. Uma questão que ela levanta: como você detectaria que o aluno se desviou do professor, e com que frequência o professor precisaria rerrotular os dados?

## 📚 Plano de leitura
### Do artigo
- O artigo não tem links no texto extraído. Ele diz que as referências estão no final, mas elas não estão incluídas no extrato, então não é possível fornecer links de leitura a partir dele.

### Para ir além
- Embeddings SearchSAGE e PinSAGE (o trabalho de embeddings da Pinterest) — a origem dos atributos de consulta e de Pin dos quais o aluno depende.
- Destilação de conhecimento, a partir do artigo de Hinton, Vinyals e Dean "Distilling the Knowledge in a Neural Network" (2015) — a formulação original do treinamento professor-aluno.
- QLoRA — o método de ajuste fino com eficiência de parâmetros que o artigo usa para treinar professores grandes.
- BM25 e nDCG — o método tradicional de pontuação lexical e a métrica de ranqueamento em que o artigo se apoia, ambos válidos de estudar a fundo para avaliação de busca.

## 🔗 Conceitos
- [Destilação](/pt-br/concepts/ai-ml/distillation.md)
- [Ajuste fino](/pt-br/concepts/ai-ml/fine-tuning.md)
- [Embedding](/pt-br/concepts/ai-ml/embedding.md)
- [Modelo de linguagem de grande porte e modelo de fundação](/pt-br/concepts/ai-ml/large-language-model.md)
- [Avaliação de modelos e métricas](/pt-br/concepts/ai-ml/model-evaluation.md)
- [Aprendizado supervisionado](/pt-br/concepts/ai-ml/supervised-learning.md)
- [Adaptação de baixo posto (LoRA)](/pt-br/concepts/ai-ml/lora.md)
- [Treinamento vs inferência](/pt-br/concepts/ai-ml/training-vs-inference.md)
- [Throughput/latência/custo de inferência](/pt-br/concepts/ai-ml/inference-tradeoffs.md)
- [Cross-encoder](/pt-br/concepts/ai-ml/cross-encoder.md)
