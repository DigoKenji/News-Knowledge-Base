---
type: Paper Summary
title: 'Loops de verificação em fluxos de trabalho agênticos: quando ajudam, quando atrapalham e onde posicioná-los'
description: Loops de verificação podem melhorar ou prejudicar fluxos de LLM em várias etapas; verificações locais garantem que não há dano apenas sob condições explícitas sobre as inclinações (slopes) das etapas seguintes.
resource: https://arxiv.org/abs/2612.35337
tags:
- ai-ml
- verification-loop
- ai-agent
- agent-harness
- multi-agent-orchestration
- correlated-failure
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-22T06:47:00-03:00'
sources:
- resource: https://export.arxiv.org/pdf/2612.35337
  title: 'Verification Loops in Agentic Workflows: When They Help, When They Hurt, and Where to Place Them'
  author: Nhan Pham, Harikrishna Sivvala, Manisha Verma, Biswa Sengupta
status: stable
source_url: https://arxiv.org/abs/2612.35337
source: arXiv cs.AI/cs.LG/cs.CL (top 3 by relevance)
source_type: arxiv
published: '2026-12-21'
domain: ai-ml
concepts:
- verification-loop
- ai-agent
- agent-harness
- multi-agent-orchestration
- correlated-failure
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/43ebaf74172d81a78a21fd87ea22938d
lang: pt-br
translation_of: /notes/ai-ml/2026-12-22-verification-loops-in-agentic-workflows-when-they-help-when.md
---

## 🎯 Em uma frase
Loops de reparo com verificador podem consertar ou danificar um fluxo de LLM em várias etapas, e o artigo prova quando verificações locais ainda garantem que a resposta final não é pior que a de uma única passagem; em seus pequenos experimentos, a amostra reservada do GSM8K obteve 97/100 nas quatro políticas, enquanto a geração em uma única passagem teve o menor custo realizado.

## ❓ O problema
Um fluxo agêntico é um programa que executa várias etapas baseadas em LLM em uma ordem fixa de dependências (um grafo acíclico dirigido, ou DAG), e algumas etapas chamam ferramentas. Um padrão comum de confiabilidade é verificar a saída de uma etapa com um verificador e regenerá-la quando a checagem a rejeita. Cada rodada extra custa chamadas de modelo e latência, e os modelos frequentemente não conseguem corrigir as próprias respostas sem um sinal externo forte; eles podem até transformar respostas corretas em erradas. A parte difícil é que um loop que melhora uma etapa muda as entradas de todas as etapas seguintes, então seu ganho pode diminuir ou se inverter antes de a resposta final aparecer. O artigo chama um loop de "não prejudicial" quando ele mantém a acurácia final igual ou acima da linha de base de uma passagem. Um verificador nunca é perfeito: ele erra, então o loop tem uma taxa de correção (de errado para certo) e uma taxa de quebra (de certo para errado), e as quebras são raras o suficiente para que medi-las exija muitos dados rotulados.

## 💡 A ideia
Cada rodada do loop é tratada como uma transição de dois estados: a saída de uma etapa está certa ou errada, e uma rodada pode corrigir uma saída errada ou quebrar uma certa. Com correção binária, cada etapa e cada loop atuam sobre a probabilidade de estar correto como um mapa afim simples (a acurácia de entrada x vira s·x + w), e compor esses mapas ao longo de uma cadeia dá a acurácia final exatamente. A consequência central é que o efeito de um loop na resposta final é igual ao seu ganho local multiplicado pelas inclinações de todas as etapas seguintes. Julgar um loop apenas pela própria etapa, portanto, não basta. O artigo não oferece analogia própria.

## ⚙️ Como funciona
### Um loop como transição de dois estados
Um refinador propõe uma resposta candidata, e um verificador aceita ou rejeita. Ao longo de k rodadas, a acurácia segue uma recorrência com forma fechada:

```text
x_(k+1) = λ * x_k + p * a
λ       = 1 − p*a − q*b
x⋆      = p*a / (p*a + q*b)
x_k     = x⋆ + (x_0 − x⋆) * λ^k
```

Aqui x_k é a acurácia após k rodadas, p e q são as taxas de correção e de quebra do refinador, a e b são as probabilidades de aceitação do verificador sobre um candidato que corrige e sobre um candidato que quebra, λ é o fator pelo qual cada rodada reduz a distância até o ponto fixo, e x⋆ é a acurácia no ponto fixo. O loop mantém a acurácia de uma passagem em todo orçamento de rodadas exatamente quando x_0 ≤ x⋆. De forma equivalente, isso vale quando x_0·q·b ≤ (1 − x_0)·p·a, que é uma condição sobre as chances de uma mudança proposta ser uma correção e não uma quebra.

### Cadeias: quando checagens isoladas bastam
Para uma cadeia 1 → 2 → … → n, o ganho de um loop no nó v é:

```text
A_{v} − A_plain = (product over m > v of s_m) * (L_v(x_v^plain) − x_v^plain)
```

Aqui A é a acurácia final, s_m é a inclinação do nó m a jusante, L_v é o mapa de acurácia do loop, e x_v^plain é a acurácia do nó v sem loops. Se toda inclinação a jusante for não negativa e cada loop não reduzir a acurácia do próprio nó quando adicionado sozinho, a cadeia com loops é pelo menos tão acurada quanto uma passagem, para qualquer orçamento de rodadas. Essa garantia não diz que todo loop adicional ajuda. No Exemplo 2 do artigo, a linha de base tem acurácia 0.695, o loop no nó 1 sozinho chega a 0.83461, e loops nos dois nós chegam a 0.81187. Os dois loops juntos ainda superam a linha de base, mas ficam piores que o primeiro loop sozinho. Uma inclinação a jusante negativa também pode inverter um ganho local: no Exemplo 1, um loop que melhora o nó 1 reduz a acurácia final de 0.66 para 0.62715, porque o nó seguinte tem inclinação −0.2.

### DAGs gerais e ancestrais compartilhados
Quando duas etapas compartilham um pai a montante, seus erros são correlacionados, e acompanhar uma acurácia por nó não basta mais. O resultado geral do artigo (Teorema 3) exige que a acurácia de um loop não caia abaixo da acurácia simples do nó para cada configuração de corretude dos pais, e não apenas em média. Seu exemplo de "diamante" mostra a falha: um loop no nó 2 passa na checagem marginal (P(C2 = 1) = 0.21 ≤ 0.3), mas a acurácia final cai de 0.1701 para 0.1215. Sob a condição por configuração, o vetor de corretude do sistema com loop domina estocasticamente o vetor do sistema sem loop.

### Parar na primeira aceitação
Runtimes de produção normalmente param na primeira resposta aceita, então respostas aceitas nunca são checadas novamente. O artigo analisa isso como um processo separado que acompanha a massa de probabilidade das respostas corretas e erradas que ainda estão em execução. A mudança de acurácia por rodada é p·w_K − q·b·u_K, em que u_K e w_K são as probabilidades de o loop ainda estar rodando com uma resposta correta ou errada após K rodadas. No exemplo (x_0 = 0.9, p = 0.3, q = 0.1, a = 0.9, b = 0.5), o loop de rodadas fixas converge para 27/32 ≈ 84.4%, enquanto o loop que para na aceitação cai primeiro para 88.2% e depois sobe para 18/19 ≈ 94.7%. Assim, os dois loops têm formatos diferentes e precisam ser analisados separadamente.

### Tipos de tarefa e testes agregados
Um benchmark que mistura tipos de tarefa pode fazer um loop parecer melhor ou pior do que é. Um loop pode ajudar um tipo e prejudicar outro, de modo que a acurácia média pode subir e depois cair. No Exemplo 4 do artigo, a acurácia agregada é 70.0% com k = 0, 83.0% com k = 1, 86.6% com k = 3, 82.0% com k = 10, 74.3% com k = 30 e 70.1% com k = 100. Testes isolados agregados também podem falhar: em um exemplo de dois nós, cada loop sozinho eleva a acurácia agregada, mas aplicar os dois a deixa abaixo da linha de base. As garantias por tipo sobrevivem à média, mas as previsões agregadas do ganho são otimistas quando a dificuldade é compartilhada entre as etapas.

### Posicionamento, qualidade do verificador e certificação
A importância do nó de um loop é o produto das inclinações a jusante e dos fatores de loop a jusante, então um loop posicionado antes de um loop forte a jusante tem menos espaço para ajudar. Para um verificador simétrico com acurácia v (a = v, b = 1 − v), o loop ajuda para todo orçamento de rodadas exatamente quando logit(v) ≥ logit(x_0) + ln(q/p), de modo que a acurácia mínima do verificador é:

```text
v⋆ = σ( logit(x_0) + ln(q/p) )
logit(v) = ln(v / (1 − v)),   σ(t) = 1 / (1 + e^(−t))
```

Aqui x_0 é a acurácia base, p e q são as taxas de correção e de quebra do refinador, e σ é a função logística. Com p = q, a acurácia de equilíbrio do verificador é simplesmente x_0. Para certificação a partir de dados de calibração rotulados, o artigo usa limites de confiança em cada taxa e verifica o sinal de Δ = (1 − x_0)·p·a − x_0·q·b nos extremos conservadores (limites inferiores de p e a, limites superiores de q, b e x_0). Como as quebras são raras, b é o que mais exige dados: ±5% com 95% de confiança exige 738 eventos pela desigualdade de Hoeffding, contra 385 pela aproximação normal do pior caso.

### Verificação e experimentos
Os resultados centrais são verificados por máquina em Lean 4 com Mathlib, sob as premissas declaradas pelo artigo. Os autores afirmam que isso mostra que a matemática está correta sob as hipóteses, não que as hipóteses valem em algum fluxo real. Os experimentos (seis estudos exploratórios) estão resumidos em Evidências.

## 🧪 Evidências
| Cenário | Linha de base | Este artigo | Métrica |
|---|---|---|---|
| GSM8K, 100 perguntas de teste amostradas (reservadas, não usadas para ajuste) | Uma passagem: 97/100, 100 chamadas, 23.688 tokens | Validação: 97/100, 200 chamadas, 46.870 tokens (amostragem 97/100 com 300 chamadas; refinamento 97/100 com 200 chamadas) | Respostas corretas pelas chaves oficiais; chamadas e tokens realizados |
| 29 tarefas geradas de várias etapas | Passagem única: 29/29, 162 chamadas, 50.014 tokens | Validação no fim: 29/29, 205 chamadas, 83.511 tokens; validação em cada etapa: 29/29, 326 chamadas, 182.202 tokens | Resposta final correta (todos os nós corretos também 29/29 para cada política) |
| Tarefas geradas de 17 etapas, 24 execuções | Passagem única: 23/24, 408 chamadas, 201.849 tokens | Validação no fim: 24/24, 443 chamadas, 335.891 tokens | Terminal correto; intervalo da diferença de acurácia [0, 12.5] pontos percentuais |
| Estudo controlado de chamadas de ferramentas, 60 tarefas de holdout, 30% de falhas novas | DAG com uma passagem: 0.233 de sucesso da tarefa / 0.744 de acurácia de nó | DAG com feedback local: 1.000 / 1.000; backtracking de ponta a ponta: 1.000 / 1.000 | Sucesso da tarefa / acurácia de nó sob falhas sintéticas |
| Mesmo estudo de chamadas, 50% de falhas novas mais verificador fraco e reparo falho | DAG com uma passagem: 0.017 / 0.537 | Backtracking de ponta a ponta: 0.183 / 0.647; feedback local: 0.150 / 0.725 | Sucesso da tarefa / acurácia de nó sob falhas sintéticas |
| Intervenções com mesmo ponto de partida, coorte do sinal de unidades (112 saídas inicialmente corretas) | Manter como está (sem validação) | A validação quebrou 9 de 112 saídas corretas e perdeu uma resposta final | Saídas intermediárias corretas danificadas |
| Piloto de posicionamento em três etapas, 8 tarefas novas | Todos os 8 posicionamentos previstos em 100% | 64/64 terminais e todos os nós corretos em todos os oito posicionamentos | Resultado de teto; previsões não testadas longe de 100% |

Os resultados com erros naturais estão no teto de acurácia: no GSM8K e nas 29 tarefas geradas, todas as políticas pontuaram igual, então a checagem não trouxe acurácia alguma e custou mais. A diferença de 23/24 contra 24/24 nas tarefas de 17 etapas vem de uma única tarefa, e o intervalo inclui zero. As separações maiores vêm do estudo controlado de chamadas de ferramentas, em que os autores injetam falhas nas respostas do modelo; o estudo não isola o efeito causal do feedback, e os autores o descrevem como um teste de estresse. Faltam nas evidências uma taxa medida de reparo natural, testes longe do teto de acurácia e qualquer verificação experimental das previsões agregadas versus por tipo.

## ⚠️ Limitações
- A correção binária ignora a gravidade de um erro; os autores afirmam isso.
- As garantias valem apenas sob as premissas declaradas: a corretude precisa ser suficiente para o uso a jusante de cada nó, as taxas do loop precisam ser constantes entre rodadas e entradas, pa + qb deve ser no máximo 1 (sem oscilação), e a acurácia dos nós precisa ser monótona. Os autores dizem que cada uma deve ser verificada para um dado fluxo.
- Os experimentos são pequenos e exploratórios: 100 perguntas do GSM8K, 29 tarefas geradas, 24 execuções de tarefas de 17 etapas e 60 tarefas sintéticas de chamadas de ferramentas de holdout. Algumas políticas são comparadas nos tetos de acurácia, e os custos realizados não são equiparados.
- Três respostas de referência do GSM8K parecem ambíguas depois da análise; as chaves oficiais foram mantidas.
- Falhas sintéticas são impostas às respostas do modelo, então as taxas de reparo e de dano que elas produzem não medem o reparo de erros naturais.
- O Lean verifica a matemática, não a aplicabilidade das hipóteses. Os autores citam algumas garantias algorítmicas (Soma & Yoshida, 2018) que não são verificadas no Lean.
- 🔎 Contexto adicional: o estudo de chamadas de ferramentas avalia cada chamada pelo nome da função, pelos argumentos e pelas vinculações, mas não modela uma chamada repetida que já agiu no mundo. Em um sistema real, executar de novo uma etapa que envia uma mensagem, cobra um cartão ou grava um registro não é um reparo, então o modelo de loop do artigo não cobre efeitos colaterais.
- 🔎 Contexto adicional: o estudo reporta os segundos do fluxo, além de chamadas e tokens. Nas 29 tarefas geradas, o tempo do fluxo foi de 356.055 segundos para a passagem única e 884.654 segundos para a validação em cada etapa. Loops em série somam latência a cada requisição no caminho crítico, o que a comparação de custo em tokens não mostra.

## 🏗️ O que isso significa para construir sistemas
Isto é interpretação, não afirmação dos autores. O lugar natural da lógica do artigo é a camada de orquestração: um portão de verificação após uma etapa, antes de sua saída alimentar as etapas seguintes, com taxas de correção e quebra medidas por tipo de tarefa em uma divisão de calibração rotulada e com um orçamento de rodadas limitado por etapa. O custo é real: no GSM8K, a validação usou 46.870 tokens contra 23.688 de uma passagem, sem ganho de acurácia, então o portão só deve ser ativado onde os reparos medidos superam os danos medidos. Para confiar em um loop antes de ativá-lo, seria preciso ter dados de calibração rotulados de forma independente, entradas conhecidas como corretas e erradas injetadas para medir as inclinações a jusante, e o teste Δ ≥ 0 com limites de confiança conservadores; o artigo não oferece uma alternativa validada quando não há rótulos de referência.

## 🔑 Principais conclusões
- O valor de um loop é medido na resposta final: seu ganho local vezes o produto das inclinações a jusante. Um loop que ajuda a própria etapa pode reduzir a saída final quando uma etapa seguinte tem inclinação negativa.
- Em uma cadeia, checar cada loop isoladamente basta apenas quando as inclinações a jusante são não negativas e cada loop não reduz a acurácia do próprio nó quando adicionado sozinho. Em um DAG com pais compartilhados, a checagem precisa valer para cada configuração de corretude dos pais, porque uma checagem marginal pode passar enquanto a acurácia final cai (0.1701 para 0.1215 no exemplo do artigo).
- O requisito do verificador depende das taxas de correção e quebra do refinador, e não só da acurácia do verificador: para um verificador simétrico, v⋆ = σ(logit(x_0) + ln(q/p)).
- Médias agregadas podem esconder reversões por tipo. No Exemplo 4, a acurácia agregada subiu de 70.0% para 86.6% com k = 3 e caiu de volta para 70.1% com k = 100.
- Os experimentos não mostram ganho geral de acurácia ao checar erros naturais: todas as quatro políticas do GSM8K pontuaram 97/100 e todas as três políticas de tarefas geradas pontuaram 29/29, enquanto a checagem custou mais tokens.
- Certifique antes de ativar. Use o teste Δ = (1 − x_0)·p·a − x_0·q·b com limites conservadores, e reserve rótulos para as quebras, já que ±5% com 95% de confiança exige 738 eventos pela desigualdade de Hoeffding.

## 📚 Plano de leitura
### Do próprio artigo
- [Liu & Meng, Self-correction as feedback control](https://arxiv.org/abs/2604.22273v2) — a condição diagnóstica de loop único sobre a qual o artigo se apoia.
- [Chen et al., Are more LLM calls all you need?](https://arxiv.org/abs/2403.02419v2) — por que a acurácia por votação pode subir e depois cair, por meio de uma mistura de casos fáceis e difíceis.
- [Liu et al., Deep self-evolving reasoning](https://arxiv.org/abs/2510.17498v1) — o modelo absorvente de verificação/refinamento que o resultado de rodadas fixas do artigo especializa.
- [Cobbe et al., Training verifiers to solve math word problems](https://arxiv.org/abs/2110.14168) — o benchmark GSM8K usado na avaliação reservada.
- [Patil et al., The Berkeley Function Calling Leaderboard (BFCL)](https://proceedings.mlr.press/v267/patil25a.html) — o benchmark que inspira o estudo sintético de chamadas de ferramentas; leia para ver o que suas métricas oficiais medem.
- [Zhuge et al., GPTSwarm: Language agents as optimizable graphs](https://proceedings.mlr.press/v235/zhuge24a.html) — a abstração de grafo em nível de operação que o artigo usa para fluxos de trabalho.

### Para aprofundar
- Huang et al., "Large language models cannot self-correct reasoning yet" (ICLR 2024) — evidência de que a autocorreção intrínseca muitas vezes falha sem feedback externo.
- Wu et al., "Verify, repair, repeat, or stop? Robust stopping for noisy verify-repair loops in LLM agents" (2026) — o artigo sobre parada com verificadores imperfeitos, com o qual os autores se comparam.
- Lean 4 e Mathlib — para ler o artefato verificado por máquina e ver quais afirmações são verificadas e quais são derivações escritas.
- Desigualdade de Hoeffding e intervalos binomiais exatos de Clopper–Pearson — a estatística por trás das alegações de tamanho amostral e certificação.

## 🔗 Conceitos
- [Loop de verificação](/pt-br/concepts/ai-ml/verification-loop.md)
- [Agente de IA](/pt-br/concepts/ai-ml/ai-agent.md)
- [Harness de agente](/pt-br/concepts/ai-ml/agent-harness.md)
- [Orquestração multiagente](/pt-br/concepts/ai-ml/multi-agent-orchestration.md)
- [Falha correlacionada](/pt-br/concepts/backend-systems/correlated-failure.md)
