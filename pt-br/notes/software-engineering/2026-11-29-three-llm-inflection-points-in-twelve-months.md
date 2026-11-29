---
type: Article Summary
title: Três pontos de inflexão de LLMs em doze meses
description: Agentes de programação passaram por três pontos de inflexão em um ano, e os modelos de fronteira da classe Fable agora definem a referência do que esperar.
resource: https://simonwillison.net/2026/Nov/24/llm-inflection-points
tags:
- software-engineering
- ai-agent
- large-language-model
- software-engineering
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-11-29T06:47:00-03:00'
sources:
- resource: https://simonwillison.net/2026/Nov/24/llm-inflection-points
  title: Three LLM inflection points in twelve months
  author: Simon Willison
status: stable
source_url: https://simonwillison.net/2026/Nov/24/llm-inflection-points
source: Simon Willison
source_type: blog
published: '2026-11-24'
domain: software-engineering
concepts:
- ai-agent
- large-language-model
- software-engineering
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/427baf74172d816da9afdeb9ba481877
lang: pt-br
translation_of: /notes/software-engineering/2026-11-29-three-llm-inflection-points-in-twelve-months.md
---

## 🎯 Tese central
Ao longo dos últimos doze meses, LLMs e agentes de programação passaram por três pontos de inflexão distintos, cada um destravando tipos de trabalho que antes eram pouco confiáveis.

## 🧭 Por que o autor escreveu
O autor construiu este post a partir de um keynote na AI Engineer Code Summit, organizada em torno de três pontos de inflexão no que LLMs e agentes de programação conseguem fazer. Ele aprofunda o tema dos pontos de inflexão usando a própria experiência diária como evidência. Se a tese se sustentar, a pergunta prática para engenheiros deixa de ser se essas ferramentas são úteis e passa a ser com que tipo de trabalho elas podem agora ser confiáveis.

## Agentes de programação em novembro de 2025

Hoje, 24 de novembro de 2026, é o primeiro aniversário do lançamento do Claude Opus 4.5, que o autor chama de modelo consequente em retrospecto. Ele cita o anúncio da Anthropic, que dizia que os testadores descobriram que o modelo lida com ambiguidade e raciocina sobre trade-offs sem precisar de orientação constante:

> Testers noted that Claude Opus 4.5 handles ambiguity and reasons about tradeoffs without hand-holding. They told us that, when pointed at a complex, multi-system bug, Opus 4.5 figures out the fix. They said that tasks that were near-impossible for Sonnet 4.5 just a few weeks ago are now within reach.
>
> *Tradução livre:* Os testadores notaram que o Claude Opus 4.5 lida com ambiguidade e raciocina sobre trade-offs sem precisar de orientação constante. Disseram-nos que, quando apontado para um bug complexo que envolve vários sistemas, o Opus 4.5 descobre a correção. Disseram que tarefas quase impossíveis para o Sonnet 4.5 há apenas algumas semanas agora estão ao alcance.

O autor diz que isso se confirmou no próprio uso.

### Claude Code
O Claude Code tinha nove meses naquele momento, tendo sido [apresentado junto com o Claude 3.7 Sonnet](https://www.anthropic.com/news/claude-3-7-sonnet) em 24 de fevereiro de 2025.

> 🔎 Contexto adicionado: o Claude Code é o agente de programação da Anthropic, que funciona dentro do terminal e da base de código do desenvolvedor, lendo arquivos, executando comandos e fazendo edições.

Antes do Opus 4.5, o autor não o usava como ferramenta do dia a dia porque ele não parecia confiável o bastante. Precisava corrigi-lo com frequência suficiente para que ele não fosse um acelerador claro. O Opus 4.5 foi o primeiro modelo que ele usou com o Claude Code em que o resultado padrão era, em geral, o certo. Para a maioria dos seus problemas diários de programação, o Opus acertava, e era claramente mais rápido do que resolvê-los sozinho.

### GPT-5.1-Codex
No mesmo mês, a OpenAI lançou o GPT-5.1 Instant, o GPT-5.1 Thinking, o GPT-5.1-Codex e o GPT-5.1-Codex-Max. O autor diz que eles tiveram efeito parecido sobre o agente de programação Codex, que se tornou confiavelmente útil para muitas das suas tarefas de programação.

> 🔎 Contexto adicionado: o artigo se refere ao agente de programação Codex da OpenAI sem descrevê-lo. É o agente da OpenAI para escrever e editar código.

O momento foi favorável para ele. As férias de dezembro deram a muitas pessoas, o autor incluído, tempo para experimentar as novas ferramentas, e em janeiro elas já estavam prontas para uso em trabalho de verdade.

## Modelos da classe Fable em junho e julho

Tivemos a primeira pista do Claude Fable em abril, quando a Anthropic anunciou o Claude Mythos e [disse que ele era *perigoso demais* para ser lançado](https://simonwillison.net/2026/Apr/7/project-glasswing/), por causa de suas capacidades aprimoradas de cibersegurança. O Mythos não só conseguia encontrar vulnerabilidades de segurança, como também descobrir como explorá-las.

### Claude Fable 5
Em junho, o autor pôde usar o lançamento, o Claude Fable 5, que ele descreve como um Mythos "desarmado". Ele resolvia a maioria dos problemas, mas bloqueava ativamente o uso em trabalho de segurança. O autor teve o modelo por três dias gloriosos antes de o governo dos EUA tirá-lo de circulação. O Fable 5 foi colocado sob controles de exportação que efetivamente baniram o modelo, e só voltou em 1º de julho.

> 🔎 Contexto adicionado: controles de exportação são regras governamentais que restringem a exportação de certas tecnologias, aqui um modelo de IA. O artigo apresenta o efeito como um banimento prático para os usuários, e esse é o relato do autor.

### Modelos da classe Fable
O autor apresenta "modelos da classe Fable" como rótulo próprio para modelos desse tipo, que, segundo ele, o apresentaram a um novo nível de comportamento. Ele ilustra a ideia com exemplos, e não com uma definição formal. Em junho, escreveu sobre como [o Claude Fable é incansavelmente proativo](https://simonwillison.net/2026/Jun/11/fable-is-relentlessly-proactive/). Quando pediu ajuda para corrigir um problema de exibição no Safari, o modelo montou um mecanismo próprio de captura de tela com `pyobjc-framework-Quartz` e um servidor de log em localhost com CORS habilitado para ajudar a resolver o bug.

> 🔎 Contexto adicionado: CORS (Cross-Origin Resource Sharing) é uma regra do navegador que controla quais origens web podem chamar um servidor. Um servidor localhost com CORS habilitado aceita requisições de uma página web servida de outra origem, o que é necessário para uma ferramenta de depuração baseada em navegador.

Um exemplo mais recente é o seu [localizador de bipes misteriosos](https://simonwillison.net/2026/Nov/9/mysterious-beeps/). Ele deu acesso a cinco microfones WebAudio em uma sala cheia de caixas, primeiro ao Opus 5.5 e depois ao Fable 5.2, e o modelo triangulou a origem de um bipe misterioso e irritante a cerca de 40 cm de distância.

> 🔎 Contexto adicionado: WebAudio é a API do navegador para capturar e processar áudio. Triangulação localiza a fonte de um som comparando quando ele chega a vários microfones em posições conhecidas.

O resumo do autor sobre o padrão é: "Dê um objetivo, dê as ferramentas certas, e veja ele arrasar."

Ele classifica Claude Fable 5, 5.1, 5.2 e Claude Opus 5.5 como da classe Fable, e pensa no Opus 5.5 como "Fable barato". Também diz que o GPT-6 Astra chegou lá para ele, e acha que o novo Gemini 4 Neon pode se enquadrar também. Esses modelos agora representam a referência que ele espera de um modelo de fronteira.

## Modelagem 3D e desenvolvimento de jogos em setembro e outubro

Nos últimos quatro meses, os LLMs de fronteira ficaram "realmente bons" em modelagem 3D. Configure-os [com o Blender](https://til.simonwillison.net/llms/blender-coding-agents-macos) ou peça que escrevam código Three.js, e eles produzirão modelos convincentes de quase qualquer coisa que você pedir.

> 🔎 Contexto adicionado: Three.js é uma biblioteca JavaScript para desenhar cenas 3D em um navegador web.

Ele notou isso pela primeira vez com o Claude Fable 5. O modelo "realmente engrenou" com o Opus 5.5, o GPT-5.6 Sol, o GPT-6 Astra e, mais recentemente, a família Gemini 4. Como exemplo, o autor linka [a tentativa do Gemini 4 Neon](https://static.simonwillison.net/static/2026/gemini-4-neon-yonkers/index.html) para este prompt: "Make a three js animation where yonkers stands up as a big mech (cool stand up motion) and stomps around manhattan and queens and Brooklyn, use openstreetmap mapping data" (em português: "Faça uma animação em three.js em que o yonkers se levanta como um mech gigante, com um movimento legal de se levantar, e pisoteia Manhattan, Queens e Brooklyn, usando dados de mapa do OpenStreetMap").

### Percepção espacial 3D
O autor diz que a percepção espacial 3D é crucial se você quiser usar LLMs de visão em robótica. Ele não sabe se a capacidade de modelagem 3D é um efeito colateral de laboratórios focados em percepção espacial, ou o contrário.

### Diversão como atividade humana
Em agosto, pediu ao Fable 5 que construísse um jogo de assalto de guaxinins. Ele tinha gráficos 3D e parecia um jogo, mas jogava muito mal. O GPT-5.6 Sol Ultra [fez um trabalho bem melhor](https://simonwillison.net/2026/Aug/7/moonlight-mayhem/), mas o jogo ainda ficou bem monótono depois dos primeiros 90 segundos. Ele ficou um tanto aliviado por projetar um jogo *divertido* parecer continuar sendo uma atividade exclusivamente humana, e usou isso em uma palestra de setembro para tranquilizar as pessoas de que os humanos ainda têm um papel a desempenhar.

### Testes com o Opus 5.5
Depois, disse ao Claude Opus 5.5: "Este jogo ainda não é divertido o bastante. Torne-o MUITO mais divertido." Seu RTS no estilo Command & Conquer, Battledrones, passou de chato a profundamente envolvente da noite para o dia, depois que [o Opus passou 12 horas testando novas funcionalidades](https://simonwillison.net/2026/Oct/20/battledrones/#v4-the-fun-update) e rebalanceando a jogabilidade. O Opus 5.5 foi o primeiro modelo que ele usou que pareceu entender o que é diversão. Depois, vários pequenos projetos de jogos produziram resultados que o mantiveram engajado por períodos significativos, a partir de prompts como "Think hard about how to make sure it is both fun and beautiful" (em português: "Pense bem em como garantir que seja ao mesmo tempo divertido e bonito"). O modelo também é bom em modelagem 3D. Ele mostra o mech "Goliath" do Battledrones em [uma ferramenta de depuração para visualizar modelos](https://simonw.github.io/battledrones/models.html).

O Opus 5.5 foi lançado em 22 de setembro de 2026. Desde então, ele esteve em duas conferências em que pessoas lhe mostraram projetos de jogos que realmente pareciam jogos de verdade, valiosos. A cena de jogos indie [descambou para uma guerra cultural](https://kotaku.com/big-walk-ai-disclosure-igf-awards-vg-chat-2000755514) sobre programação assistida por IA, e muitas pessoas chamam o GTA VI [o último blockbuster anterior à IA generativa](https://gamingbolt.com/gta-6-is-the-last-pre-ai-blockbuster-video-game-of-its-kind-says-former-take-two-ceo). O autor conclui: "It feels like another inflection point to me." (em português: "Para mim, parece mais um ponto de inflexão.")

## O Fable 5.2 também é um ponto de inflexão?

O autor ainda está decidindo se o Fable 5.2 é um novo ponto de inflexão ou apenas mais uma melhoria incremental. Ele diz que está "fazendo *muita* coisa" com ele, e que o gosto do modelo quase coincide exatamente com o seu. Tem trabalhado em problemas complicados que vinha pensando, ou adiando, há vários anos.

As notas de lançamento por trás disso mostram muita mudança em pouco tempo. [Datasette 1.0a42](https://docs.datasette.io/en/latest/changelog.html#a42-2026-11-08), [1.0a43](https://docs.datasette.io/en/latest/changelog.html#a43-2026-11-15) e [1.0a44](https://docs.datasette.io/en/latest/changelog.html#a44-2026-11-22), além de [LLM 0.37](https://llm.datasette.io/en/stable/changelog.html#v0-37), [0.37.1](https://llm.datasette.io/en/stable/changelog.html#v0-37-1), [0.37.2](https://llm.datasette.io/en/stable/changelog.html#v0-37-2), [0.37.3](https://llm.datasette.io/en/stable/changelog.html#v0-37-3) e [0.38](https://llm.datasette.io/en/stable/changelog.html#v0-38), todos saíram nas últimas três semanas, representando uma enxurrada de correções, funcionalidades e melhorias.

### Descrever o software como interface
Se este é um ponto de inflexão, o autor diz que a característica-chave é:

> *if you can imagine and then clearly describe a piece of software, Fable can build it*
>
> *Tradução livre:* *se você consegue imaginar e depois descrever com clareza um software, o Fable consegue construí-lo*

Ele chama isso de uma afirmação estranha, mas diz que ela combina com a sua experiência nas últimas semanas. Conclui que o desenvolvimento de software se transformou além do reconhecível no último ano, e que não espera voltar a digitar a maior parte do seu código à mão.

## Artigos mais recentes
O post termina com quatro posts mais recentes do blog do autor. Eles são navegação, e não parte do argumento:

- [Ilustrações de IA geradas por código são mais úteis do que imagens de modelos de imagem dedicados](https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations/) - 28 de novembro de 2026
- [Primeiro lançamento alfa do Ladybird](https://simonwillison.net/2026/Nov/23/ladybird/) - 23 de novembro de 2026
- [Executando o app Datasette completo em Python, originalmente do lado do servidor, no navegador, com service workers e Pyodide](https://simonwillison.net/2026/Nov/17/datasette-lite/) - 17 de novembro de 2026
- [Localizando a origem de um bipe misterioso com o Claude](https://simonwillison.net/2026/Nov/9/mysterious-beeps/) - 9 de novembro de 2026

> 🔎 Contexto adicionado: Pyodide é uma versão do Python que roda no navegador por meio de WebAssembly, o que permite que o app Datasette rode no lado do cliente no post vinculado.

## 🧠 Modelos mentais
### A classe Fable como referência
**O modelo:** um modelo de fronteira é avaliado por se ele resolve proativamente um problema inteiro a partir de um objetivo e de um conjunto de ferramentas, e não por responder bem a uma pergunta. O autor agora espera isso de qualquer modelo de fronteira, então a classe Fable é o padrão, e não a exceção.
**Como aplicar:** ao avaliar um novo modelo, dê a ele um objetivo concreto e ferramentas realistas, e então compare o resultado com o padrão da classe Fable, e não com respostas anteriores de chat.

### Dê um objetivo, dê as ferramentas certas
**O modelo:** a capacidade aparece quando o modelo tem um objetivo e os meios para agir sobre ele. No exemplo do bipe, os microfones foram as ferramentas que tornaram a triangulação possível.
**Como aplicar:** declare o resultado, exponha os instrumentos, APIs ou ferramentas de build de que ele precisa, e deixe-o iterar até conseguir mostrar um resultado.

### Combine um padrão de qualidade com uma forma de testá-lo
**O modelo:** um padrão de qualidade curto e vago, como "deixe muito mais divertido", gerou melhorias grandes assim que o modelo pôde testar o próprio jogo por 12 horas e rebalanceá-lo.
**Como aplicar:** dê ao modelo uma forma de observar a própria saída, para que ele meça o progresso em relação ao objetivo de qualidade em vez de adivinhar.

## 🔑 Principais conclusões
- O Opus 4.5, lançado em novembro de 2025, foi o primeiro modelo que o autor usou com o Claude Code em que o resultado padrão era geralmente certo, o que tornou o Claude Code a sua ferramenta do dia a dia.
- No mesmo mês, a família GPT-5.1 tornou o agente Codex da OpenAI confiavelmente útil para muitas das suas tarefas de programação, e em janeiro ele já usava essas ferramentas em trabalho real.
- Modelos da classe Fable agem proativamente: para corrigir um problema de exibição no Safari, o Fable construiu seu próprio mecanismo de captura de tela e um servidor de log em localhost com CORS habilitado.
- O autor teve o Fable 5 por três dias antes de os controles de exportação dos EUA efetivamente banirem o modelo, e ele só voltou em 1º de julho.
- Modelos de fronteira ficaram bons em modelagem 3D em setembro e outubro, enquanto o teste do assalto de guaxinins em agosto mostrou um jogo que parecia certo, mas jogava mal.
- O Opus 5.5 passou 12 horas testando e rebalanceando o Battledrones após um único prompt, o que o autor toma como evidência de que ele entendeu o que é diversão.
- Descrever com clareza um software agora basta para que o Fable 5.2 o construa, embora o autor ainda não tenha certeza se isso é um novo ponto de inflexão.

## 🏛️ Para o Kenji
Esta é a sua interpretação, não a do autor. Para um arquiteto, a mudança é que uma especificação clara pode se tornar a principal entrada da entrega, então a habilidade escassa passa a ser definir atributos de qualidade, limites e testes de aceitação contra os quais um modelo possa ser medido. O artigo também descreve modelos trabalhando em um ciclo com ferramentas reais e feedback, o que levanta uma questão de governança: quais decisões nos seus sistemas devem manter um revisor humano, e como você saberia se um resultado gerado está certo?

## 📚 Plano de leitura
### Do artigo
- [o vídeo](https://www.youtube.com/watch?v=9RKrSF9d2SE) — a palestra keynote em que este post se baseia.
- [anúncio do Claude Opus 4.5](https://www.anthropic.com/news/claude-opus-4-5) — a origem das afirmações citadas sobre ambiguidade e bugs de múltiplos sistemas.
- [disse que ele era *perigoso demais* para ser lançado](https://simonwillison.net/2026/Apr/7/project-glasswing/) — o contexto de abril sobre o Claude Mythos e suas capacidades de segurança.
- [Claude Fable é incansavelmente proativo](https://simonwillison.net/2026/Jun/11/fable-is-relentlessly-proactive/) — o exemplo do Safari em detalhe.
- [Localizando a origem de um bipe misterioso com o Claude](https://simonwillison.net/2026/Nov/9/mysterious-beeps/) — o caso de triangulação com cinco microfones.
- [Battledrones v4 "the fun update"](https://simonwillison.net/2026/Oct/20/battledrones/#v4-the-fun-update) — o teste de 12 horas em detalhe.
- [changelog do Datasette 1.0a44](https://docs.datasette.io/en/latest/changelog.html#a44-2026-11-22) — a mais recente das notas de lançamento por trás da afirmação sobre o Fable 5.2.

### Para aprofundar
- Controles de exportação para modelos de IA — por que governos restringem o acesso a modelos, e o que isso significa para times que dependem de um único fornecedor.
- Custo de verificação de código gerado por IA — quanta revisão e teste ele exige antes de realmente economizar tempo.
- Geração de saída 3D com Blender e Three.js — como agentes produzem cenas 3D e como essa saída pode ser verificada.

## Conceitos
- [Agente de IA](/pt-br/concepts/ai-ml/ai-agent.md)
- [Modelo de linguagem de grande porte (LLM) e modelo de fundação](/pt-br/concepts/ai-ml/large-language-model.md)
- [Engenharia de software](/pt-br/concepts/software-engineering/software-engineering.md)
