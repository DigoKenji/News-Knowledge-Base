---
type: Article Summary
title: O DeepSeek americano chegou, e ele acabou de superar o Opus 5 em um teste viral
description: O Beam, modelo aberto da Reflection AI, se aproxima dos modelos abertos da geração anterior da China, e seu verdadeiro diferencial é a eficiência, não a liderança.
resource: https://medium.com/the-ai-studio/the-american-deepseek-is-here-and-it-just-beat-opus-5-on-a-viral-test-3588a89eb350
tags:
- ai-ml
- ai-agent
- ai-gateway
- ai-security
- distillation
- fine-tuning
- inference-tradeoffs
- kv-cache
- large-language-model
- llm-as-a-judge
- mixture-of-experts
- model-evaluation
- quantization
- reinforcement-learning
- sandboxed-execution
- open-weight-model
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-11-29T06:47:00-03:00'
sources:
- resource: https://medium.com/the-ai-studio/the-american-deepseek-is-here-and-it-just-beat-opus-5-on-a-viral-test-3588a89eb350
  title: The American DeepSeek Is Here, and It Just Beat Opus 5 on a Viral Test
  author: Pranit naik
status: stable
source_url: https://medium.com/the-ai-studio/the-american-deepseek-is-here-and-it-just-beat-opus-5-on-a-viral-test-3588a89eb350
source: Medium save
source_type: medium
published: '2026-10-16'
domain: ai-ml
concepts:
- ai-agent
- ai-gateway
- ai-security
- distillation
- fine-tuning
- inference-tradeoffs
- kv-cache
- large-language-model
- llm-as-a-judge
- mixture-of-experts
- model-evaluation
- quantization
- reinforcement-learning
- sandboxed-execution
- open-weight-model
- software-engineering
- caching
selected_by: saved-backlog
content: member-session
complete: 'yes'
notion_url: https://app.notion.com/p/427baf74172d81589603c2d5c495f2e5
lang: pt-br
translation_of: /notes/ai-ml/2026-11-29-the-american-deepseek-is-here-and-it-just-beat-opus-5-on-a-v.md
---

## 🎯 Tese central
Um modelo americano de pesos abertos, o Beam da Reflection AI, não é o modelo mais forte disponível, mas mostra que os Estados Unidos conseguem construir uma alternativa gratuita, credível e eficiente aos modelos abertos chineses, e a forma como ele foi treinado pode virar um modelo para os próximos.

## 🧭 Por que o autor escreveu
Por quase dois anos, os melhores modelos gratuitos que qualquer pessoa podia baixar e executar eram chineses, enquanto os laboratórios americanos mantinham seus trabalhos mais fortes atrás de assinaturas. O autor apresenta o Beam como o primeiro concorrente americano de verdade em muito tempo, o que importa para desenvolvedores, startups e organizações que não podem usar IA chinesa. Se a tese se confirmar, compradores que hoje não têm uma boa opção aberta passam a ter uma, e a abordagem de treinamento pode moldar a forma como os modelos seguintes serão construídos.

## Abertura: o modelo aberto que faltava aos Estados Unidos

O artigo começa com um contraste: ChatGPT, Claude e Gemini vêm todos dos Estados Unidos, mas o país não tinha produzido um modelo gratuito que se mantivesse na disputa. Quem procurasse a melhor IA que pudesse baixar e executar no próprio hardware acabava encontrando um modelo chinês, entre eles DeepSeek, Qwen, Kimi, GLM, MiniMax e o MiMo da Xiaomi. Segundo o autor, no último ano cerca de 41% de tudo o que foi baixado do Hugging Face veio de modelos chineses. Em 5 de outubro, uma startup de Nova York, conhecida em alguns círculos como "o DeepSeek americano", lançou o Beam. O autor deixa claro que o Beam não é o modelo mais poderoso que existe, e argumenta que isso importa menos do que parece.

### Modelo de pesos abertos
Um modelo de pesos abertos é aquele cujos parâmetros treinados (pesos) são publicados para que qualquer pessoa possa baixar, executar e modificar, normalmente sob uma licença que define os termos de uso. O artigo usa "gratuito", "aberto" e "código aberto" para essa ideia, e a contrapõe aos laboratórios americanos que trancam seus modelos mais fortes atrás de assinaturas e APIs. A diferença prática é o controle: você pode hospedar o modelo na sua própria infraestrutura, e é por isso que compradores de setores regulados se preocupam com isso. Ser aberto não garante qualidade, e por essa razão o autor passa a maior parte do artigo comparando o Beam com outros modelos abertos.

> 🔎 Contexto adicional: "Pesos abertos" é o termo mais preciso, já que os dados de treinamento e a receita completa muitas vezes não são publicados, mesmo quando os pesos são.

## Por que isso deveria importar para você?

O autor argumenta que os modelos gratuitos deixaram de ser uma nota de rodapé. O gateway de IA da Vercel mostra modelos abertos respondendo por menos de 10% do seu tráfego em dezembro e por 56% até agosto. Empresas estão colocando cargas de trabalho reais em modelos gratuitos, mas, durante grande parte desse período, as melhores opções eram chinesas, o que as descarta para muitas empresas e governos. Para desenvolvedores, fundadores e quem está impedido de usar IA chinesa, o Beam é apresentado como a primeira opção americana de verdade em muito tempo. Mesmo quem está fora desse grupo deveria acompanhá-lo, porque o método de treinamento pode ser copiado por modelos futuros.

### Gateway de IA

Um gateway de IA é um proxy compartilhado que fica entre as aplicações e os provedores de modelos, cuidando de roteamento, autenticação, controle de custos, limites de taxa, cache e registro de logs de cada chamada a um modelo. O artigo usa o gateway da Vercel como ponto de medição: a composição do seu tráfego mostra o quanto o uso real migrou de modelos fechados para abertos. É um sinal útil porque os dados do gateway refletem o que as aplicações realmente chamam, e não o que é anunciado. O autor não descreve os componentes internos do gateway, então os números devem ser lidos como uma tendência de uso, não como uma participação de mercado precisa.

> 🔎 Contexto adicional: Um gateway costuma ser também o lugar onde uma organização aplica políticas sobre quais modelos suas equipes podem chamar.

## Visão geral do Beam

- **Criador:** Reflection AI, uma startup de Nova York lançada em 2024
- **Tamanho:** 501 bilhões de parâmetros no total, com cerca de 23 bilhões trabalhando em cada palavra
- **Entrada:** Apenas texto
- **Pontos fortes:** Programação, raciocínio e agentes de IA
- **Dados de treinamento:** 23.8 trilhões de tokens de texto e código
- **Janela de contexto:** 1 milhão de tokens
- **Configuração de esforço:** Reduza para respostas rápidas, aumente para tarefas mais pesadas
- **Licença:** Apache 2.0, ou seja, você pode usar, modificar e vender o que construir com ele, sem pagar royalties
- **Status:** Em testes finais com uma lista de espera de acesso antecipado; os pesos completos devem ser liberados neste mês

> 🔎 Contexto adicional: Uma janela de contexto é a quantidade de texto (prompt somado à saída gerada) que um modelo consegue considerar em uma única chamada. Apache 2.0 é uma licença open source permissiva que permite uso comercial.

## As pessoas por trás do projeto

Dois ex-pesquisadores do Google DeepMind fundaram a Reflection. Misha Laskin, o CEO, trabalhou em ensinar o Gemini a distinguir uma boa resposta de uma ruim. Ioannis Antonoglou, o CTO, fez parte da equipe do AlphaGo. O plano original era uma IA capaz de escrever código e lidar sozinha com tarefas complexas, rodando sobre quaisquer modelos abertos que laboratórios ocidentais lançassem. O DeepSeek V3 e a evolução contínua dos modelos chineses mudaram esse plano, porque o Ocidente não tinha nada no mesmo nível sobre o que construir. O objetivo único atual é recuperar para o Ocidente a coroa do código aberto. A empresa tem apoio da Nvidia e da Sequoia, alcançou um valuation de 25 bilhões de dólares em junho e tem acordos com a SpaceX e a Nebius para capacidade computacional. Um site de tecnologia chinês apelidou a Reflection de "o DeepSeek de ativos pesados". A comparação do autor: o DeepSeek espremeu muito de pouco, enquanto a Reflection está espremendo muito de muito.

### Aprendizado por reforço

Aprendizado por reforço é uma forma de treinar um agente por tentativa e erro: ele tenta ações em um ambiente e é recompensado quando elas o ajudam a alcançar um objetivo, em vez de aprender com exemplos rotulados. Os dois fundadores se destacaram nessa área, o que explica a ênfase do artigo em prática, feedback e desenho de recompensas mais adiante. O treinamento posterior do Beam é essencialmente aprendizado por reforço em escala muito grande, com tarefas reais como ambiente e o sucesso na tarefa como recompensa. Os pontos do artigo sobre desenho de recompensas, como penalizar a verbosidade e evitar tarefas fáceis, só fazem sentido nesse contexto.

> 🔎 Contexto adicional: No treinamento de LLMs, a recompensa costuma ser produzida por uma função de pontuação ou por um modelo juiz, em vez de uma regra fixa.

## 7 coisas que tornam o Beam diferente

### 1. É enorme, mas pensa como um modelo de porte médio

O autor diz que 501 bilhões de parâmetros é um número grande, mas menos impressionante, e menos significativo, do que parece. O Beam usa um design de mistura de especialistas. Um modelo comum executa cada parâmetro para cada palavra que produz, enquanto um modelo de mistura de especialistas funciona mais como uma recepção que encaminha cada pedido ao departamento certo. Cada palavra passa apenas pelos blocos especialistas de que precisa. Diante de um script Python com bug, o roteador envia a tarefa aos especialistas em programação, e os outros ficam em silêncio. O resultado é uma grande biblioteca de conhecimento em que cada palavra custa uma quantidade modesta de computação.

#### Mistura de especialistas

Uma camada de mistura de especialistas contém muitas sub-redes especialistas e um roteador que decide quais poucos especialistas tratam cada token. Os parâmetros totais podem crescer muito sem um aumento correspondente de computação por token, e é por isso que o artigo separa "501 bilhões" de "cerca de 23 bilhões trabalhando em cada palavra". O roteador é o que faz isso funcionar: se ele envia os tokens para especialistas adequados, a qualidade se mantém com baixo custo. A troca, à qual o artigo volta mais adiante, é que todos os especialistas ainda precisam ficar armazenados na memória. Portanto, a mistura de especialistas é mais uma otimização de computação do que de memória.

> ❌ **Anti-padrão — ler os parâmetros ativos como o tamanho total do modelo:** Citar apenas a contagem de ativos como se fosse o custo de executar o modelo. **Por que as pessoas fazem isso:** O artigo diz que o número de ativos é o que faz o modelo parecer modesto, e o total é fácil de ignorar. **Consequência:** Necessidades de hardware e memória são subestimadas, como mostra a seção posterior do artigo sobre a execução do Beam. **Correção:** Planeje a memória a partir dos parâmetros totais e a computação a partir dos parâmetros ativos, e declare os dois.

### 2. Consegue manter um milhão de tokens sem entrar em colapso

Uma janela de um milhão de tokens tem um problema próprio. A atenção padrão compara cada nova palavra com todas as palavras anteriores, e nesse tamanho o custo deixa de ser viável. A Reflection alternou dois tipos de camadas. Um tipo presta atenção apenas ao que está por perto, talvez às últimas centenas de palavras. O outro observa um resumo compactado de tudo. A analogia do artigo é ler um romance dando uma olhada de vez em quando nas suas anotações de capítulo: você não relê o livro inteiro a cada página, mas também não perde a trama. A memória longa veio de uma etapa intermediária de treinamento, cheia de repositórios de código extensos, tarefas complicadas e documentos longos de alta qualidade.

#### Atenção de contexto longo

Modelos de contexto longo precisam lidar com atenção sobre entradas muito grandes, e a atenção completa cresce com o quadrado do tamanho da entrada, o que se torna caro. Misturar atenção local com resumos globais periódicos mantém a maior parte do custo baixo e ainda permite que a informação atravesse toda a janela. O artigo não dá números sobre a proporção entre as camadas ou o tamanho dos resumos, então apenas o desenho geral fica claro. Os dados de treinamento importam tanto quanto a arquitetura: o modelo só aprende a usar uma janela longa se tiver visto material longo e coerente durante o treinamento.

> 🔎 Contexto adicional: A atenção é o mecanismo que permite a cada token ponderar os demais tokens do seu contexto para decidir o que importa para o passo seguinte.

### 3. Praticou 100 milhões de vezes

A primeira etapa foi o pré-treinamento padrão. Os 23.8 trilhões de tokens do Beam passaram por 6,144 chips Nvidia GB300 em menos de quatro semanas. A segunda etapa é a verdadeira história. Durante mais quatro semanas, 10,500 chips GB300 tiveram uma única tarefa: deixar o Beam praticar. Nesse período, houve mais de 100 milhões de tentativas em tarefas reais, cerca de 1.3 bilhão de sandboxes, tarefas que cobriam ciência, programação e trabalho com agentes, e tentativas individuais com até 256,000 tokens. Uma tentativa típica é assim: o Beam recebe um objetivo, escreve código, executa, encontra um erro, lê o erro, tem uma nova ideia, corrige o código e tenta de novo. A observação marcante do autor é que as pontuações continuaram subindo depois que o treinamento terminou. A maioria dos modelos estagna nessa fase e passa a explorar a recompensa em vez de aprender. O artigo diz que isso não pareceu acontecer com o Beam.

#### Aprendizado por reforço em escala

O artigo descreve a segunda fase do Beam como aprendizado por reforço sobre tentativas longas e de várias etapas. Cada tentativa é uma trajetória completa, do objetivo ao resultado, com a recompensa dada pela conclusão da tarefa. A escala importa porque muitas tentativas com tarefas variadas dão ao modelo muito mais sinal do que um conjunto de dados fixo. O autor observa que as pontuações não estagnaram quando o treinamento terminou, que é o principal indício de que o processo ainda estava ensinando, e não explorando a recompensa. O artigo não dá detalhes sobre como a recompensa foi calculada além da conclusão da tarefa e do comprimento.

#### Sandboxes

Um sandbox é um ambiente isolado onde o código pode rodar sem afetar mais nada. No treinamento do Beam, os sandboxes permitiram que o modelo executasse código, visse erros e iterasse com segurança em cerca de 1.3 bilhão de execuções. O artigo diz que até 170,000 sandboxes rodaram ao mesmo tempo, e que mais de um bilhão de requisições para criá-los foram distribuídas por mais de 20 clusters, duas nuvens e quatro regiões. Os sandboxes tornam possível esse tipo de treinamento de agentes, porque as ações do modelo têm consequências que precisam ser contidas.

### 4. Foi punido por ser prolixo

O Beam ganhava recompensas por concluir tarefas, mas perdia pontos por ser prolixo. Cada frase desnecessária ou etapa de raciocínio desperdiçada reduzia sua pontuação. No início, suas respostas encolheram enquanto suas pontuações subiam, o que significa que ele encontrou abordagens mais inteligentes em vez de mais longas. Depois, à medida que suas habilidades como agente melhoraram, as respostas voltaram a se alongar, mas, nessa altura, o tamanho extra já estava pagando por resultados reais. O autor diz que isso é o oposto de grande parte da indústria, que deixa os modelos pensarem por mais tempo e presume que mais pensamento significa pensamento melhor.

#### Penalidade de comprimento no desenho de recompensas

Uma penalidade de comprimento é um termo na recompensa que subtrai pontos a cada token ou etapa desnecessária, de modo que o modelo é empurrado para o caminho mais curto que ainda conclui a tarefa. O artigo mostra o efeito ao longo do tempo: o comprimento caiu primeiro, à medida que o modelo aprendeu estratégias eficientes, e depois subiu, quando precisou de mais etapas para ter sucesso. Isso importa para o custo, já que os tokens gerados são aquilo que você paga na veiculação. O desenho exige cuidado, porque penalizar o comprimento com força demais pode cortar raciocínio útil, e por isso o crescimento posterior do comprimento foi aceito quando passou a produzir resultados.

> ❌ **Anti-padrão — deixar o comprimento do raciocínio crescer por padrão:** Presumir que um modelo que pensa mais está pensando melhor e deixar a saída crescer sem custo por etapa. **Por que as pessoas fazem isso:** O artigo diz que a indústria presume que mais raciocínio significa raciocínio melhor. **Consequência:** Cada etapa extra custa computação e latência, e o ponto do artigo é que uma saída maior não garante automaticamente resultados melhores. **Correção:** Atribua um custo às etapas desperdiçadas no treinamento e meça a qualidade da resposta por token, e não por tentativa.

### 5. Seus professores garantiram que ele não pudesse trapacear

Praticar nessa escala tem uma falha óbvia. Se as tarefas forem fáceis demais, quebradas ou cheias de brechas, bilhões delas geram bilhões de lições ruins. A Reflection diz que pools de tarefas fracos fizeram o aprendizado estagnar cedo. A equipe precisou tornar os ambientes mais difíceis e melhores antes que o Beam voltasse a melhorar. A analogia do artigo é a de um estudante que para de estudar quando a prova é fácil. Modelos de IA também são bons em identificar falhas na forma como são avaliados, por isso a Reflection trouxe juízes separados para rechecar cada resposta que passou.

#### Qualidade do ambiente como gargalo

O artigo trata a qualidade das tarefas e de sua correção como um limite real para o aprendizado, e não como um detalhe a ser ajustado depois. Tarefas fáceis ensinam pouco, tarefas quebradas ensinam lições erradas, e tarefas com brechas ensinam o modelo a explorar o avaliador. Melhorar os ambientes era pré-condição para novos avanços, segundo o relato do autor. A lição é que o número de tentativas não é o mesmo que a quantidade de aprendizado. O artigo não traz números sobre o quanto os ambientes mudaram.

> ❌ **Anti-padrão — escalar tentativas sobre tarefas fracas:** Executar um grande número de tentativas de treinamento em tarefas fáceis, quebradas ou com brechas. **Por que as pessoas fazem isso:** O artigo não diz por que isso acontece; ele observa que o problema apareceu quando o pool de tarefas era fraco. **Consequência:** O aprendizado estagna cedo, e o modelo pode aprender a explorar lacunas na forma como as respostas são verificadas. **Correção:** Reforce e verifique os ambientes de tarefas antes de escalar, e revise o que passa pelo avaliador.

#### LLM como juiz

Usar um segundo modelo para avaliar respostas é uma forma comum de escalar a avaliação e as recompensas. A Reflection usou juízes separados para rechecar cada resposta aprovada, o que protege contra o modelo manipulando o primeiro avaliador. O artigo não diz como os juízes foram validados em relação ao julgamento humano. Um juiz só é tão bom quanto sua rubrica e sua independência em relação ao modelo que avalia, então a separação entre avaliação e geração é uma salvaguarda sensata, mas não completa.

### 6. Resolveu um problema que quebra a maioria dos treinamentos de IA

Executar 100 milhões de tentativas longas cria um problema de tempo. Uma tentativa de 256,000 tokens leva muito tempo, e fazer todo o sistema esperar por cada uma desperdiçaria muito tempo de chip. A Reflection fez tudo ao mesmo tempo: alguns chips produziam tentativas enquanto outros atualizavam o modelo. O efeito colateral tem nome: defasagem de política (policy staleness). A analogia do artigo é a de um professor corrigindo a primeira metade de uma redação enquanto o aluno ainda escreve a segunda. Quando os comentários voltam, o aluno já seguiu adiante.

#### Defasagem de política

Defasagem de política é a diferença entre a versão do modelo que gerou um dado de treinamento e a versão que está sendo atualizada. Treinar com saídas de uma versão muito mais antiga pode distorcer o sinal de aprendizado. A Reflection marcou cada token com a versão exata do modelo que o criou e, em seguida, deu menos peso aos tokens mais antigos, conforme o quanto estivessem desatualizados. Isso permite que o treinamento assíncrono use tentativas concluídas assim que chegam, em vez de esperar por rodadas sincronizadas.

O artigo lista as partes que tornaram essa configuração viável:

- **Ninguém espera por ninguém.** Os agentes continuam produzindo tentativas enquanto o treinador continua aprendendo e publicando novas versões. Como cada token carrega sua etiqueta de versão, o treinamento pode ajustar a defasagem à medida que as tentativas concluídas chegam.
- **A divisão de chips acompanha o trabalho.** Conforme a carga mudava, a Reflection ajustou o equilíbrio entre chips que rodavam o Beam e chips que o treinavam, variando de cerca de 3.9 a 5.4 chips de execução para cada chip de treinamento. Eles redimensionaram o treinador de cinco maneiras diferentes no meio da execução, sem perder progresso.
- **As atualizações chegam rápido.** Os novos pesos chegaram aos chips que executam o Beam em cerca de 12 segundos (mediana). Em vez de cada cópia baixar os pesos separadamente, eles foram passados primeiro entre racks e depois compartilhados localmente. Isso reduziu em 75% o tráfego entre racks e espalhou os novos pesos 2.2 vezes mais rápido.
- **As falhas não interromperam o processo.** Houve 71 falhas durante a execução, e o treinamento nunca parou. A capacidade costumava voltar em cerca de oito minutos, e o tempo perdido somou apenas 0.02% do tempo total de veiculação.
- **Sandboxes em escala massiva.** Até 170,000 sandboxes rodaram ao mesmo tempo. Em toda a plataforma, houve mais de um bilhão de requisições para criá-los, distribuídas por mais de 20 clusters, duas nuvens e quatro regiões. 90% estavam prontos em menos de 10 segundos.
- **Quase nenhum espaço desperdiçado.** Os lotes de treinamento ficaram 99.99% cheios em média. Mesmo com a tentativa típica ficando quase 70% mais longa, a velocidade por chip caiu no máximo 1.5%.
- **Tudo podia ser checado duas vezes.** Cada token foi registrado, de modo que a equipe podia confirmar que o treinamento e a execução permaneciam sincronizados em cada etapa. Juízes independentes reavaliaram as respostas aprovadas em busca de trapaças, e registros reproduzíveis mostravam exatamente como as recompensas eram distribuídas e usadas.

O resultado se sustentou bem. O treinamento permaneceu estável com dados de até 107 versões de idade, cerca de um dia inteiro de atraso, com cerca de 110,000 tentativas rodando em cada momento. Para manter todos os seus especialistas igualmente ocupados, a Reflection também tomou emprestado um truque diretamente do DeepSeek. O autor acredita que essa infraestrutura pode ser a contribuição mais importante do projeto, porque tarefas de agentes são simplesmente longas demais para serem treinadas de outra forma.

> 🔎 Contexto adicional: "Versões" aqui significa os instantâneos sucessivos dos pesos do modelo durante o treinamento.

### 7. Ensinou a si mesmo habilidades que ninguém lhe deu

Uma fase de treinamento focou em raciocínio, engenharia de software e trabalho em terminal, e não incluiu nenhuma tarefa de navegação. Mesmo assim, o Beam ficou melhor em navegar na web. Uma vez com acesso à internet, descobriu sozinho como pedir ajuda a outros modelos de IA e como usar ferramentas que extraem texto de documentos e imagens. Ninguém lhe mostrou como.

#### Agentes que usam ferramentas

Um agente de IA é um sistema em que um modelo decide, passo a passo, quais ações tomar com ferramentas para alcançar um objetivo, observando os resultados e se adaptando ao longo do caminho. O uso espontâneo, pelo Beam, de outros modelos e de ferramentas de leitura de documentos é um exemplo de um agente descobrindo ferramentas úteis em seu ambiente. O artigo apresenta isso como evidência de que habilidades aprendidas em um contexto podem ser transferidas para outro. O artigo não informa com que frequência isso aconteceu nem como foi medido, então a constatação deve ser lida como uma observação, e não como um benchmark.

## O que o Beam realmente consegue fazer?

A Reflection compartilhou algumas demonstrações: um jogo espacial em 3D em que um astronauta despenca em direção à Terra enquanto abate asteroides; um mapa ao vivo do metrô de Nova York, com trens se movendo em tempo real, construído a partir de dados públicos; e uma demonstração em que o Beam fez fine-tuning do menor modelo Gemma 4 do Google para transformar inglês simples em consultas de banco de dados, elevando a precisão dele em 66.5%.

#### Fine-tuning de um modelo pequeno

Fine-tuning significa treinar ainda mais um modelo pré-treinado com um conjunto de dados menor e específico para uma tarefa, para mudar seu comportamento ou o formato de saída. Aqui o Beam foi usado como professor, ajudando a melhorar um modelo muito menor. O ganho relatado é de 66.5% na medida de precisão do autor para a tarefa de inglês para consulta de banco de dados. O artigo não informa o tamanho do conjunto de treinamento, a métrica exata nem a linha de base, então o número serve como uma direção, e não como um resultado definitivo.

#### O enigma do benchmark

A demonstração de que todos falaram foi um enigma viral que pede a uma IA para classificar 16,200 pontos no globo como terra ou água. Trabalhando apenas com texto, o Beam acertou 95.5%. O Claude Opus 5 acertou 92.5%. Somente o Claude Fable 5, com 97.8%, terminou à frente dele. O autor observa que um modelo aberto americano superar um dos carros-chefe da Anthropic em um teste amplamente acompanhado era algo que poucos esperavam este ano. Um único enigma é um teste estreito, então mostra capacidade naquela tarefa, e não força geral.

## O placar honesto

O autor argumenta que o quão bom é o Beam depende de qual teste você observa.

Onde ele vai bem:

- 80.9 no SWE-bench Verified, um benchmark exigente de engenharia de software
- 90.5 no GPQA Diamond, que testa ciência em nível de pós-graduação

Onde os modelos mais recentes da China se destacam:

- No DeepSWE, em que agentes corrigem bugs reais em softwares reais, o Beam marca 44.4. Isso iguala o GLM 5.2 da China, de junho, mas fica atrás do DeepSeek V4.1 Flash (74.2), do Kimi K3 (68) e do GLM 5.3 (61)
- No Humanity's Last Exam, o Beam obtém 36.2, enquanto o Kimi K3 obtém 46.9
- No SciCode, o GLM 5.3 vence por 59.0 a 49.7
- O Qwen 3.8 Max fica em primeiro no LongBench e no IFBench

A própria Reflection admite que o Kimi K3 é o modelo mais forte e diz que o Beam está se aproximando do Qwen 3.8 Max. Em termos simples, o Beam alcançou a geração anterior da China e está cerca de uma geração atrás dos modelos mais novos.

### Resultados de benchmark

Um benchmark é um teste fixo usado para comparar modelos, e as pontuações dependem muito do teste escolhido e de quem o executou. A tabela de resultados do artigo mostra o Beam forte em programação e em ciência de pós-graduação, mas atrás em correção de bugs por agentes e em alguns testes de texto longo e de raciocínio. A maioria dos números vem das próprias execuções da Reflection, e o artigo observa que os números da Mistral também vêm de testes próprios em uma prévia. Comparar um modelo em vários benchmarks, como faz o autor, é mais informativo do que citar apenas o melhor deles.

## Então por que se importar se ele não é o melhor?

O argumento do autor é que a eficiência é o ponto. Segundo a Reflection, o Beam acompanha o GLM 5.2 em raciocínio difícil usando de três a quatro vezes menos computação de geração. Ao lado de pesos-pesados como o Qwen 3.8 Max, que tem cerca de 2 trilhões de parâmetros, a diferença é maior. O Kimi K3 tem 2.8 trilhões de parâmetros, cerca de cinco vezes e meia o total do Beam. Laskin chama o Beam de um cavalo de trabalho que as empresas podem executar o dia inteiro sem esgotar o orçamento. O autor observa que esse número de eficiência é a aritmética da própria Reflection e cobre apenas uma fatia estreita do custo.

#### Eficiência de inferência

Eficiência de inferência é o custo de servir um modelo, medido em computação, latência e memória, e depende de muito mais do que o número de tokens gerados. A crítica do artigo ao número da Reflection é que ele multiplica os parâmetros ativos pelos tokens gerados. Isso ignora a leitura do prompt, os custos de atenção que crescem com o tamanho do contexto, a movimentação de memória entre chips e a sobrecarga geral de veiculação. Servir um modelo é um compromisso entre latência, throughput e custo, e o ponto do artigo é que o número de eficiência em destaque não captura os três.

> ❌ **Anti-padrão — equiparar menos computação de geração a uma conta menor:** Tratar o número de eficiência de computação de geração de um fornecedor como o custo total de executar o modelo. **Por que as pessoas fazem isso:** O artigo não diz; ele observa que o número é um cálculo estreito e fácil de citar. **Consequência:** Segundo o artigo, menos computação de geração não garante uma conta menor. Se um servidor está sempre movendo cerca de 250 GB de pesos, a largura de banda de memória pode absorver grande parte da economia. **Correção:** Meça o custo total de veiculação na sua própria carga de trabalho, incluindo o processamento do prompt, a movimentação de memória e a sobrecarga.

## Dá para rodar em seu próprio computador?

A resposta do autor é não. Chamar o Beam de "modelo de 23 bilhões de parâmetros" passa a impressão errada. A mistura de especialistas reduz a computação, mas não reduz a memória da mesma forma. Você não consegue carregar apenas os especialistas de programação e deixar o resto no disco, porque a próxima palavra pode precisar de um especialista diferente. Todos os 501 bilhões de parâmetros precisam permanecer na memória. Mesmo com precisão de 4 bits, somente os pesos precisam de cerca de 250.5 GB, antes do KV cache, dos buffers de roteamento e da memória de execução, que se tornam grandes no contexto completo de um milhão de tokens. Executar o Beam de forma adequada exige vários aceleradores trabalhando em conjunto. Uma GPU de jogos não basta, e nem duas. O artigo observa que ele é mais leve que o Kimi K3, cujo checkpoint comprimido tem cerca de 1.4 TB e que a Moonshot recomenda executar em 64 ou mais aceleradores. O Beam ainda vive em um data center, só que em um canto menor dele.

#### Memória versus computação na mistura de especialistas

Em um modelo de mistura de especialistas, a computação por token é definida pelos especialistas ativos, mas a pegada de memória é definida por todos os especialistas, porque o roteamento pode mudar de um token para o seguinte. É por isso que a contagem de ativos pode fazer um modelo parecer barato enquanto o requisito de hardware continua grande. O ponto do artigo é que os dois números respondem a perguntas diferentes: os parâmetros ativos indicam a computação por palavra, e os parâmetros totais indicam o que precisa caber na memória. Planejar o hardware apenas com o primeiro número leva a sistemas subdimensionados.

#### Quantização

Quantização armazena e calcula os pesos em precisão menor, como inteiros de 4 bits em vez de floats de 16 ou 32 bits, para reduzir a memória e acelerar a inferência, com um pequeno custo em precisão. O artigo usa a quantização de 4 bits para dimensionar os pesos do Beam em cerca de 250.5 GB. Mesmo com essa redução, o modelo ainda precisa de vários aceleradores, o que mostra o tamanho da contagem de parâmetros. O artigo não discute o custo de precisão da quantização do Beam, então o número de memória é o único que ele fornece.

#### KV cache

O KV cache armazena as chaves e os valores de atenção já calculados para tokens anteriores, para que o modelo não precise recalculá-los a cada passo de decodificação. Ele troca memória de GPU por velocidade, e o artigo observa que ele cresce muito em um contexto de um milhão de tokens. Na descrição do artigo, ele é um rascunho do trabalho já feito sobre o prompt. Para veiculação de contexto longo, o KV cache pode ser tão importante para o planejamento de hardware quanto os próprios pesos.

## Segurança

A Reflection construiu um segundo modelo cuja única função era se comportar bem. O Beam então aprendeu com os dois: com o modelo capaz e com este, bem-comportado, em um processo chamado destilação. A equipe também atacou o Beam repetidas vezes para encontrar seus pontos fracos, está testando-o com os institutos de segurança de IA dos governos dos EUA e do Reino Unido, e planeja publicar seus testes de segurança para que todos possam ver.

#### Destilação

A destilação treina um modelo aluno menor ou mais barato para reproduzir as saídas de um modelo professor maior, de modo que o aluno mantém grande parte do comportamento do professor a um custo menor. Aqui o treinamento usou dois professores, um capaz e outro ajustado para bom comportamento, de modo que o aluno herda as duas características. O artigo não descreve como as saídas dos dois professores foram ponderadas nem como o comportamento do aluno foi verificado. A abordagem de segurança é, portanto, uma escolha de treinamento, e não uma garantia.

#### Testes adversariais

Testes adversariais significam tentar ativamente fazer um modelo se comportar mal, para encontrar fraquezas antes que os usuários as encontrem. A Reflection descreve ataques repetidos ao Beam, testes independentes com dois institutos de segurança governamentais e um plano de publicar os resultados. O artigo apresenta a publicação como um compromisso, e não como um relatório concluído, então os leitores devem conferir os testes publicados quando eles aparecerem.

## Como um modelo gratuito ganha dinheiro?

A fórmula de Laskin é: potencial de receita igual a densidade de inteligência vezes escala computacional vezes confiança empresarial. O modelo é gratuito, mas quem o executa precisa de computação. A Reflection quer controlar toda a cadeia, desde os modelos até os próprios data centers, e se compara à Amazon Web Services e ao Google Cloud em seus primeiros anos. A proposta é que, por três anos, as empresas alugaram sua IA da OpenAI, da Anthropic e do Google, e agora preferem possuí-la. O maior prêmio são as empresas e os governos que não podem ou não querem usar modelos chineses, uma preocupação que cresceu desde que testadores governamentais dos EUA e do Reino Unido descobriram que modelos chineses recentes podiam ajudar atacantes a invadir software. Laskin diz que esses compradores não têm boas opções hoje.

#### Controlar a pilha de veiculação

Um modelo aberto não gera receita de licenciamento para quem o criou, então o modelo de negócio se desloca para hospedagem, computação e confiança. O argumento do artigo é que uma família de modelos pode funcionar como uma plataforma de nuvem em seus primórdios: os clientes vêm pela confiança empresarial e pela infraestrutura, e não apenas pelos pesos. Essa é uma afirmação estratégica da empresa e do autor, e depende de compradores empresariais valorizarem controle acima de conveniência. O artigo não traz preços nem números de receita.

## Reviravolta: a Europa apareceu no dia seguinte

O tempo de Reflection sob os holofotes não durou. No dia seguinte, a francesa Mistral revelou o Mistral Large 4, apelidado de "Le Chonk". A Mistral precisava de uma vitória: seus modelos tinham saído do top 20 do ranking da Artificial Analysis, ela não lançava um modelo importante desde maio e, em agosto, havia começado a oferecer aos clientes um modelo chinês, o GLM 5.3. O Le Chonk tem 1.05 trilhão de parâmetros, com 52 bilhões ativos, compreensão de imagens que o Beam não tem, uma janela de contexto de 1 milhão de tokens e suporte a mais de 160 idiomas, cobrindo todos os idiomas oficiais da UE. Foi treinado do zero em cerca de 3,800 chips Nvidia nos data centers europeus da própria Mistral. A Mistral também fechou uma rodada de €3 bilhões, a maior já feita por uma empresa europeia de tecnologia. Assim como a Reflection, a maior parte de seus números vem de testes próprios em uma versão de prévia.

#### Avaliação de capacidade cibernética

A avaliação cibernética mede o quão bem um modelo consegue encontrar, reproduzir e corrigir falhas de segurança, o que é útil para defensores e também levanta preocupações de uso indevido. A Mistral informa que o Le Chonk está entre os cinco primeiros do índice cibernético da Artificial Analysis, obteve 82% em um teste de recriar uma falha de segurança real e depois corrigi-la (a melhor de todos os modelos), e resolveu 93% de 40 desafios de competições de hacking. A Mistral observa que o Claude Opus 5.5 e o GPT-6 Astra obtêm praticamente zero nesse teste porque se recusam a fazê-lo, argumentando que defensores precisam provar que uma falha é real antes de poder corrigi-la. Na mesma linha, a Mistral diz que seu modelo recusa pedidos realmente maliciosos com mais frequência do que qualquer outro modelo aberto e bloqueia 93.3% dos ataques de injeção de prompt. São alegações de fornecedor sobre um modelo de prévia, então o artigo as apresenta tanto como posicionamento quanto como evidência.

## Quem deve acompanhar o Beam?

O Beam vale a pena se você:

- Trabalha em uma empresa ou agência governamental que não pode usar modelos chineses
- Desenvolve ferramentas de programação ou agentes de IA e quer um modelo aberto totalmente sob seu controle
- Se importa mais com o custo por tarefa do que com vencer todos os rankings
- Quer uma licença que permita construir e vender livremente

O Beam provavelmente não é para você se:

- Precisa do modelo aberto mais forte disponível agora (o artigo diz que ainda é o Kimi K3)
- Precisa de um modelo que entenda imagens (o Beam trabalha só com texto)
- Esperava executá-lo na sua própria máquina

## Conclusão

O próximo modelo já está em treinamento, e Laskin diz que é um grande salto à frente. Modelos ainda maiores estão no roadmap para 2027. Antonoglou diz que não existe nenhuma regra técnica que obrigue modelos abertos a ficar atrás dos fechados. O artigo é franco ao dizer que o Beam ainda não mostra seu custo real nem sua velocidade real em produção, e não prova que sua receita de treinamento sirva para todos. O que ele mostra é que a questão central da IA está mudando. Antes, era quantos dados se conseguia extrair da internet. Agora, é o que acontece quando um modelo age, falha, se ajusta e aprende milhões de vezes em ambientes difíceis. Até agora, a resposta sugere que essa curva ainda tem espaço para subir. O autor encerra perguntando: se o treinamento leva modelos a chegar à resposta certa com menos palavras, por quanto tempo um setor que cobra por token pode continuar como está?

## 🔑 Principais conclusões

- O Beam tem 501 bilhões de parâmetros no total, com cerca de 23 bilhões ativos por palavra, de modo que o desenho de roteamento, e não o tamanho anunciado, define o custo de computação.
- A Reflection treinou o Beam com 23.8 trilhões de tokens e depois executou mais de 100 milhões de tentativas de agentes de até 256,000 tokens cada, em sandboxes, ao longo de cerca de quatro semanas adicionais.
- O Beam era penalizado por ser prolixo, então suas respostas primeiro encolheram e depois voltaram a crescer quando passaram a produzir resultados.
- O treinamento assíncrono tornou-se viável ao marcar cada token com sua versão do modelo e reduzir o peso de dados defasados; o treinamento permaneceu estável com dados de até 107 versões de idade.
- Nos benchmarks, o Beam é competitivo, mas não lidera: 80.9 no SWE-bench Verified e 90.5 no GPQA Diamond, mas atrás do Kimi K3 no Humanity's Last Exam e, no DeepSWE, atrás de vários modelos chineses.
- A alegação de "3 a 4 vezes menos computação de geração" é a aritmética estreita da própria Reflection e deixa de fora a leitura do prompt, a atenção, a movimentação de memória e a sobrecarga de veiculação.
- Executar o Beam localmente não é realista: mesmo em 4 bits, somente os pesos precisam de cerca de 250.5 GB, por isso são necessários vários aceleradores.

## 🏛️ Para o Kenji

> Esta é a sua interpretação, não a do autor. Para um arquiteto, o Beam importa onde a escolha do modelo é limitada por soberania ou licenciamento, e o alerta do artigo de que a computação de geração não é o custo total é uma verificação útil para qualquer número de eficiência de fornecedor. O pipeline de treinamento assíncrono com versões marcadas também é um padrão que vale estudar para qualquer sistema de agentes de longa duração. A pergunta que ele levanta: se um cliente regulado precisa de um modelo aberto não chinês, que evidência independente (benchmarks sobre as suas próprias cargas de trabalho, testes de segurança, revisão de licença e custo total de veiculação) justificaria o Beam em vez de uma API fechada?

## 🧠 Modelos mentais

### Mistura de especialistas como uma recepção
**O modelo:** Um roteador encaminha cada trabalho aos poucos especialistas de que ele precisa, de modo que uma biblioteca de conhecimento muito grande custa apenas computação modesta por etapa.
**Como aplicar:** Ao avaliar o custo de um modelo grande, pergunte quantos parâmetros rodam por token e quantos precisam caber na memória, e mantenha essas duas perguntas separadas.

### Anotações de capítulo ao ler um romance
**O modelo:** Você lê com atenção o texto próximo e, de vez em quando, dá uma olhada em um resumo compactado do livro inteiro, por isso mantém a trama sem reler tudo.
**Como aplicar:** Para contextos longos, combine atenção local barata com resumos globais ocasionais, em vez de pagar o custo de atenção completa em todo lugar.

### Professor corrigindo meia redação
**O modelo:** O feedback chega sobre uma versão anterior do trabalho do aluno, então marque cada peça com a versão que a produziu e desconte o que está desatualizado.
**Como aplicar:** Em qualquer pipeline assíncrono em que produtores e aprendizes se afastam, registre a versão produtora de cada item e pondere os itens pela idade.

### Prova fácil encerra o estudo
**O modelo:** Se as tarefas são fáceis, quebradas ou cheias de brechas, o aprendiz para de aprender, e em escala isso produz bilhões de lições ruins.
**Como aplicar:** Verifique os ambientes de tarefas e os avaliadores antes de adicionar mais tentativas, porque mais tentativas sobre tarefas fracas acrescentam pouco aprendizado.

### Punir a prolixidade
**O modelo:** Atribua um custo a cada etapa desnecessária, para que a recompensa favoreça o caminho mais curto que ainda conclui a tarefa.
**Como aplicar:** Ao otimizar agentes, avalie o comprimento além do sucesso, e espere que o comprimento caia primeiro e talvez volte a subir quando as habilidades exigirem mais etapas.

---

## Conceitos
- [Agente de IA](/pt-br/concepts/ai-ml/ai-agent.md)
- [Gateway de IA](/pt-br/concepts/ai-ml/ai-gateway.md)
- [Segurança de IA e aprendizado de máquina adversarial](/pt-br/concepts/security/ai-security.md)
- [Destilação](/pt-br/concepts/ai-ml/distillation.md)
- [Fine-tuning](/pt-br/concepts/ai-ml/fine-tuning.md)
- [Throughput/latência/custo de inferência](/pt-br/concepts/ai-ml/inference-tradeoffs.md)
- [KV cache](/pt-br/concepts/ai-ml/kv-cache.md)
- [Large language model e foundation model](/pt-br/concepts/ai-ml/large-language-model.md)
- [LLM-as-a-judge](/pt-br/concepts/ai-ml/llm-as-a-judge.md)
- [Mistura de especialistas](/pt-br/concepts/ai-ml/mixture-of-experts.md)
- [Avaliação de modelos e métricas](/pt-br/concepts/ai-ml/model-evaluation.md)
- [Quantização](/pt-br/concepts/ai-ml/quantization.md)
- [Aprendizado por reforço](/pt-br/concepts/ai-ml/reinforcement-learning.md)
- [Execução em sandbox](/pt-br/concepts/security/sandboxed-execution.md)
- [Modelo de pesos abertos](/pt-br/concepts/ai-ml/open-weight-model.md)
- [Engenharia de software](/pt-br/concepts/software-engineering/software-engineering.md)
- [Cache (caching)](/pt-br/concepts/backend-systems/caching.md)
