---
type: Article Summary
title: Esqueça o Agent Harness. Recursive Agent Harness² é 10x melhor
description: O Harness² melhora o ambiente de execução de um agente testando edições contra traces de execução e aprendendo quais correções se transferem entre tarefas.
resource: https://medium.com/data-science-collective/forget-harness-agent-recursive-agent-harness%C2%B2-10x-better-f150c10ad683
tags:
- ai-ml
- agent-harness
- ai-agent
- agent-memory
- prompt-engineering
- large-language-model
- model-evaluation
- observability
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-03T06:47:00-03:00'
sources:
- resource: https://medium.com/data-science-collective/forget-harness-agent-recursive-agent-harness%C2%B2-10x-better-f150c10ad683
  title: Forget Harness Agent. Recursive Agent Harness² 10x Better
  author: Gao Dalie
status: stable
source_url: https://medium.com/data-science-collective/forget-harness-agent-recursive-agent-harness%C2%B2-10x-better-f150c10ad683
source: Medium save
source_type: medium
published: '2026-11-15'
domain: ai-ml
concepts:
- agent-harness
- ai-agent
- agent-memory
- prompt-engineering
- large-language-model
- model-evaluation
- observability
selected_by: medium (PC run)
content: member-session
complete: 'yes'
notion_url: https://app.notion.com/p/42bbaf74172d812a9f96d866a2e2721a
lang: pt-br
translation_of: /notes/ai-ml/2026-12-03-forget-harness-agent-recursive-agent-harness-10x-better.md
---

## 🎯 Tese central
Um agente de IA pode melhorar o próprio harness ao editá-lo e verificar cada edição contra evidências de execução, de modo que seu desempenho sobe sem alterar os pesos do modelo.

## 🧭 Por que o autor escreveu
A engenharia de harness virou um termo comum, mas pessoas e artigos discordam sobre o que pertence a um harness, e se o tracing e a validação pertencem a ele ou à observabilidade. O autor usa o framework open-source Harness², do Google, para mostrar o que é um harness na prática e como ele pode ser melhorado automaticamente. Se a tese estiver certa, trabalhos que engenheiros hoje fazem à mão em skills e system prompts podem ser parcialmente delegados ao próprio sistema.

## Introdução
> 🔎 Contexto adicionado: a seção de abertura não tem título no original; este título foi acrescentado para dar estrutura.

### Engenharia de harness
A engenharia de harness começou a se espalhar depois de fevereiro de 2026, quando Mitchell Hashimoto e outros propuseram uma forma diferente de melhorar agentes. Em vez de reescrever o prompt toda vez que o agente erra, o desenvolvedor corrige o ambiente e as ferramentas do agente para que o mesmo erro deixe de se repetir. Um harness é o sistema construído ao redor de um agente de IA, e inclui memória, ferramentas e guardrails. O ponto do artigo é que a fronteira não está definida: o autor supôs, inicialmente, que o tracing e a melhoria pertenciam à observabilidade (monitoramento), não ao harness, e descobriu que os artigos traçam essa linha de forma diferente.

### Harness² (Harness2)
O Harness² é um framework open-source, de outubro de 2026, para melhorar automaticamente o ambiente de execução de um agente. O artigo credita o Google Research e também o Google Cloud AI Research, com a Northwestern University como colaboradores; a filiação não fica clara no texto. Em vez de treinar um novo modelo após cada falha, o sistema analisa a execução do agente, valida mudanças no harness e registra quais mudanças ajudaram. No exemplo do artigo, um agente que termina sem executar testes normalmente é corrigido por um engenheiro que edita suas skills ou seu system prompt; o Harness² assume esse ciclo de melhoria. Os autores relatam que uma etapa de melhoria no ambiente OpenCode elevou a pontuação média do GLM-5 no WorkBuddy-Bench de 64.2 para 75.7. É um ganho de 11.5 pontos em uma avaliação, e o artigo diz que não é um ganho garantido para outros modelos ou aplicações.

## Duas camadas de recursão
O núcleo do Harness² é a recursão de dois níveis: dois loops conectados, um que melhora a execução da tarefa e outro que melhora a forma como a melhoria é feita.

### Recursão em nível de tarefa
O sistema primeiro registra uma execução de linha de base com o harness inicial. Em seguida, usa esse trace para encontrar fraquezas e testar possíveis correções. O loop tem três etapas: sugestão, verificação e síntese.

#### Sugestão
O editor propõe dois tipos de mudança. Correções gerais tratam erros recorrentes de ferramentas e má gestão de contexto, enquanto mudanças de domínio miram as restrições da tarefa atual. Separar os dois é importante porque correções gerais devem ajudar em várias tarefas, enquanto mudanças de domínio são ajustadas para um trabalho específico. A saída é um conjunto de candidatos, e nenhum deles conta até passar pela verificação.

#### Verificação
Cada candidato roda na mesma tarefa, e seu comportamento é comparado com o trace de linha de base. A checagem pergunta se a fraqueza pretendida melhorou e se algum problema novo apareceu. Como o teste é comparativo, ele não exige um gabarito perfeito. Quando falta feedback de ground truth, a comparação de desempenho pode substituí-lo, mas o artigo diz que isso não garante que o produto final esteja correto, e benchmarks externos ainda são necessários para mostrar que o método funciona.

> ❌ **Anti-padrão — Tratar comparação como prova:** aceitar uma mudança no harness porque superou a linha de base em uma única execução. **Por que as pessoas fazem isso:** uma pontuação melhor parece um resultado final (não é uma afirmação que o artigo faz sobre as pessoas). **Consequência:** o artigo diz que a comparação não dá garantia completa de correção. **Correção:** medir a mudança em benchmarks externos antes de confiar nela.

#### Síntese
O sintetizador combina as modificações que foram comprovadas na execução no harness final. Só entram edições que sobreviveram à verificação, de modo que esta etapa transforma evidências na nova versão do harness. É a última etapa de uma rodada de nível de tarefa.

#### Recursão paralela e sequencial
A recursão pode buscar de forma ampla ou mudar passo a passo. No modo paralelo, o sistema valida k candidatos de propósito geral e um candidato de domínio, e então produz um resultado composto. No modo sequencial, faz modificações contínuas. O artigo observa que mais candidatos significam mais computação, o que é tratado em uma seção posterior.

### Recursão em nível de harness: aprender a melhorar
Depois que uma tarefa termina, o sistema faz um segundo loop sobre o próprio processo de melhoria. Os conceitos a seguir fazem esse loop funcionar.

### Refletor de experiência
O refletor de experiência analisa o trace de linha de base, as edições propostas, os resultados de verificação e as decisões de síntese. Em seguida, extrai componentes reutilizáveis e lições aprendidas. Isso transforma a experiência de uma tarefa em algo que a próxima rodada pode usar, em vez de descartá-la após a execução.

### EXPERIENCE.md
As lições e os componentes reutilizáveis são salvos em um arquivo chamado EXPERIENCE.md, que o artigo também diz estar registrado na documentação. A próxima tarefa começa do harness de execução base, mas o processo de edição pode usar o que esse arquivo contém. O que se retém é o conhecimento de quando uma modificação pode ajudar, não uma cópia de toda a configuração da tarefa anterior.

### Adaptação em tempo de execução sem atualização de pesos
Os parâmetros do modelo permanecem fixos o tempo todo. A adaptação acontece em tempo de execução, por meio de arquivos e evidências de execução. O artigo é explícito: isso não é aprendizado autônomo dos pesos do modelo.

## Benchmark
O Harness² foi testado em três benchmarks do mundo real: WorkBuddy-Bench (automação de trabalho), JobBench (desempenho profissional) e LAB (o benchmark jurídico avançado da Harvey). Foi aplicado a modelos fundacionais como Gemini 3.5 Flash e GLM-5.

### WorkBuddy-Bench
É um benchmark de automação de trabalho. O artigo relata ganhos de até +11.5 pontos sobre o harness de linha de base. "Até" significa o melhor caso relatado, não o resultado típico.

### JobBench
Este benchmark cobre desempenho profissional. O artigo relata ganhos de até +4.5 pontos sobre o harness de linha de base, uma melhoria menor do que as outras duas.

### LAB (Legal Benchmark)
O LAB é o benchmark jurídico avançado da Harvey. O artigo relata ganhos de até +11.8 pontos em taxa de aprovação parcial.
> 🔎 Contexto adicionado: a taxa de aprovação parcial dá crédito por atender parcialmente aos critérios, em vez de contar apenas respostas totalmente corretas.

### Experimentos de autoaperfeiçoamento
Nessas execuções, o mesmo modelo executava as tarefas e modificava o próprio harness. O artigo diz que, mesmo quando modelos como o Claude Opus 5 alteraram seus próprios ambientes de execução, eles ainda alcançaram ganhos consistentes e substanciais.

### Transferência entre tarefas
Melhorias no harness aprendidas no JobBench também melhoraram o WorkBuddy-Bench. O autor interpreta isso como evidência de que os ganhos não são overfitting a tarefas individuais, mas uma capacidade geral de adaptação.

## Engenharia de prompt vs. engenharia de harness
O artigo argumenta que o Harness² oferece orientação prática para engenheiros e gerentes de produto que constroem sistemas com LLMs e agentes de negócio.

### 1. Da engenharia de prompt à "engenharia de harness"
Colocar todas as instruções em um único prompt tem limites. O artigo propõe separar responsabilidades em oito camadas distintas. Ele nomeia quatro papéis: restrições atuam como guardrails, procedimentos são organizados em skills, a verificação é feita por scripts de execução e o controle de loop é gerenciado por middleware. As outras quatro camadas não são nomeadas no artigo. A ideia central é uma arquitetura modular em que cada componente tem uma responsabilidade claramente definida.

> ❌ **Anti-padrão — Um prompt gigante:** todas as regras, procedimentos, verificações e a lógica de loop empacotados em um único bloco de instrução. **Por que as pessoas fazem isso:** é o lugar mais simples para adicionar uma correção (não é uma afirmação do artigo). **Consequência:** a posição do artigo é que esse desenho tem limites e não escala com as responsabilidades. **Correção:** dividir o trabalho em camadas, com guardrails, skills, scripts de execução e middleware, cada um responsável por uma função.

### 2. Incorporar testes comparativos e verificação diferencial nas tarefas sem ground truth
Mesmo quando uma tarefa não tem ground truth perfeito, a confiabilidade pode melhorar executando várias abordagens em paralelo. O sistema compara seus comportamentos, o que o artigo chama de Behavioral Contrast, e usa essas diferenças para encontrar, extrair e combinar os componentes seguros e eficazes. Esta é a verificação diferencial: a própria comparação é o teste.

### 3. Transformar metaconhecimento de falhas em ativos reutilizáveis
Armazenar logs de erro não basta. O sistema deve analisar o histórico de execução para entender por que uma falha aconteceu e quais módulos precisam mudar para evitá-la. Essa lição deve então ir para uma base de conhecimento para uso futuro. Com o tempo, a infraestrutura de agentes de uma organização aprende e se adapta pelo uso.

> ❌ **Anti-padrão — Manter apenas logs de erro:** registrar falhas sem analisá-las. **Por que as pessoas fazem isso:** logs são baratos de manter e dão sensação de progresso (não é uma afirmação do artigo). **Consequência:** a mesma falha pode se repetir, porque nenhum módulo é alterado para preveni-la. **Correção:** analisar cada falha quanto à causa e ao módulo a alterar, e então devolver a lição à base de conhecimento.

## Melhorias recursivas também exigem computação adicional
Cada rodada de modificação precisa de mais geração de candidatos, sessões de execução e edição. À medida que o orçamento recursivo cresce, o custo de inferência continua subindo.

### Trade-off da execução paralela
Executar candidatos em paralelo reduz o tempo de espera, mas não reduz a computação total. A análise de custo do artigo cobre apenas um orçamento limitado e não oferece um único orçamento que valha em todos os casos.

### Base de experiência como trabalho futuro
A base de experiência atual é uma estrutura de índice simples. Os autores listam como trabalho futuro: unir componentes sobrepostos, atualizar ou expirar experiências desatualizadas, melhorar a recuperação e alocar o orçamento recursivo dinamicamente conforme a dificuldade da tarefa e a experiência existente.

## Minha reflexão
A afirmação central do autor é que o aprendizado de IA não se resume a atualizar pesos de modelo. Mesmo com inteligência fixa, um sistema que atualiza seu ambiente de trabalho e sua caixa de ferramentas por tentativa e erro pode se adaptar muito melhor do que um sistema estático.

### Adaptabilidade pelo ambiente
O autor argumenta que o ambiente ao redor, e não apenas o modelo, determina como um agente se adapta. Melhorar esse ambiente a partir de evidências de execução é um caminho para agentes melhores que não exige novos pesos.

### Harness autoevolutivo
O autor descreve o desenvolvimento de agentes da próxima geração como o projeto de um harness autoevolutivo ao redor do modelo, em vez de apenas esperar que o modelo melhore. A pergunta final indaga o que um sistema de IA que você opera aprende com sua execução diária, e como ele evolui.

## 🧠 Modelos mentais
### Corrija o ambiente, não o prompt
**O modelo:** Quando um agente repete um erro, a correção duradoura geralmente está em suas ferramentas, skills, guardrails ou memória, e não em mais uma frase de prompt.
**Como aplicar:** Antes de editar um prompt, pergunte qual camada (restrição, procedimento, verificação ou controle de loop) teria evitado a falha.

### Verifique contra o trace de linha de base
**O modelo:** Uma mudança só conta se uma execução candidata na mesma tarefa superar a linha de base e não introduzir problemas novos.
**Como aplicar:** Guarde o trace anterior à mudança e verifique tanto a fraqueza pretendida quanto efeitos colaterais antes de aceitar uma edição.

### Guarde o quando, não o quê
**O modelo:** Lições de execuções passadas devem registrar quando uma modificação ajuda, e não copiar uma configuração anterior inteira.
**Como aplicar:** Armazene cada lição com as condições em que ela se aplica, e comece toda nova tarefa a partir do harness base.

## 🔑 Principais conclusões
- O Harness² melhora o ambiente de execução de um agente analisando execuções, validando mudanças no harness e registrando quais mudanças ajudaram, em vez de retreinar o modelo.
- Cada rodada de melhoria tem dois loops: um loop de nível de tarefa (sugestão, verificação, síntese) e um loop de nível de harness que salva lições em EXPERIENCE.md.
- A verificação compara cada candidato com um trace de linha de base na mesma tarefa, e o artigo diz que isso não garante correção sem benchmarks externos.
- Uma etapa de melhoria elevou a pontuação média do GLM-5 no WorkBuddy-Bench de 64.2 para 75.7 (+11.5), e o artigo diz que não é um ganho garantido para outros modelos ou aplicações.
- Os ganhos relatados são de até +11.5 (WorkBuddy-Bench), até +4.5 (JobBench) e até +11.8 de taxa de aprovação parcial (LAB).
- Os ganhos foram transferidos: lições aprendidas no JobBench também melhoraram o WorkBuddy-Bench, e a autoaperfeiçoamento do Claude Opus 5 também funcionou.
- Mais recursão custa mais inferência, e a execução paralela reduz o tempo de espera, mas não a computação total.

## 🏛️ Para o Kenji
> Esta é a sua interpretação, não a do autor.

Em trabalho de arquitetura, o harness é um elemento arquitetural: suas ferramentas, guardrails e memória decidem o que um agente pode fazer e como ele falha, por isso merece a mesma revisão de qualquer outro componente de sistema. Um harness que edita a si mesmo também muda o quadro de governança, porque a configuração pode mudar sem que uma pessoa escreva a mudança. A pergunta que isso levanta é quem aprova uma edição no harness que o agente propôs e verificou por conta própria, e que evidências uma revisão de arquitetura exigiria antes de aceitá-la.

## 📚 Plano de leitura
### Do artigo
- Nenhum. O único link do artigo é [EXPERIENCE.md](http://EXPERIENCE.md), que nomeia um arquivo e não é uma referência.

### Para ir além
- Artigo e projeto open-source do Harness² (Google Research e Northwestern University, segundo o artigo) — a fonte primária do método, do desenho do loop e dos números do benchmark.
- O trabalho de Mitchell Hashimoto sobre engenharia de harness, de fevereiro de 2026, citado pelo artigo — a origem do termo; a fonte original não é nomeada no texto.
- WorkBuddy-Bench, JobBench e LAB (o benchmark jurídico da Harvey) — leia as definições dos benchmarks antes de confiar nos ganhos pontuais relatados.

## Conceitos
- [agent-harness](/pt-br/concepts/ai-ml/agent-harness.md)
- [ai-agent](/pt-br/concepts/ai-ml/ai-agent.md)
- [agent-memory](/pt-br/concepts/ai-ml/agent-memory.md)
- [prompt-engineering](/pt-br/concepts/ai-ml/prompt-engineering.md)
- [large-language-model](/pt-br/concepts/ai-ml/large-language-model.md)
- [model-evaluation](/pt-br/concepts/ai-ml/model-evaluation.md)
- [observability](/pt-br/concepts/cloud-infra/observability.md)
