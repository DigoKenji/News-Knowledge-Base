---
type: Paper Summary
title: Amnésia e paralisia de multiplicidade em agentes de dados com LLM
description: Agentes de dados com LLM sem assistência relatam ruído na maioria das sessões nulas; estatísticas estratificadas com um prompt procedural removem a maior parte dele.
resource: https://arxiv.org/abs/2612.15333
tags:
- data
- ai-agent
- agent-harness
- semantic-layer
- model-evaluation
- prompt-engineering
- open-weight-model
- local-inference
- data-governance-quality
- multiple-testing
- stratified-analysis
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-10T06:47:00-03:00'
sources:
- resource: https://arxiv.org/abs/2612.15333
  title: Multiplicity Amnesia and Paralysis in LLM Data Agents
  author: Peter S. Eldridge, Mateusz Faltyn, Minh Nguyen
status: stable
source_url: https://arxiv.org/abs/2612.15333
source: arXiv
source_type: arxiv
published: '2026-12-09'
domain: data
concepts:
- ai-agent
- agent-harness
- semantic-layer
- model-evaluation
- prompt-engineering
- open-weight-model
- local-inference
- data-governance-quality
- multiple-testing
- stratified-analysis
selected_by: theme
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/432baf74172d81a1a5c9e364ef07d52d
lang: pt-br
translation_of: /notes/data/2026-12-10-multiplicity-amnesia-and-paralysis-in-llm-data-agents.md
---

# Amnésia e paralisia de multiplicidade em agentes de dados com LLM

## 🎯 Em uma frase
Agentes de dados com LLM sem assistência relataram subgrupos espúrios em 18 de 28 sessões em data warehouses nulos (64.3%), enquanto um estatístico guiado por prompt e o SignalGuard, um registro (ledger) que conta cada hipótese que o banco de dados avalia, relataram 0 de 28 cada; os autores concluem que a maior parte da proteção para modelos de fronteira veio de um prompt procedural com estatísticas corretamente estratificadas, e não do registro.

## ❓ O problema
Um agente de análise escreve SQL contra um data warehouse, testa muitos subgrupos (por exemplo, "quais segmentos de clientes mostram risco de inadimplência elevado?") e relata os mais impressionantes. Cada GROUP BY testa muitos subgrupos condicionais de uma só vez, de modo que o relatório final é uma seleção de um conjunto muito grande de comparações. Este é o problema de testes múltiplos: quando muitas comparações são feitas, algumas parecem significativas por acaso, e quanto mais se busca, mais "fatores determinantes" falsos se encontram. Agentes fazem milhares de comparações em minutos, e algumas células que o banco de dados avalia nunca chegam ao agente, porque HAVING, LIMIT e limites de exibição as escondem; assim, o agente não consegue contar corretamente a própria busca. Camadas semânticas governadas melhoram a correção das consultas, mas, por si só, não impedem um agente de pesquisar muitos segmentos e apresentar os extremos.

## 💡 A ideia
Contar as hipóteses onde o banco de dados as avalia, e não na memória do agente, e julgar cada achado em relação ao tamanho da busca inteira. O artigo também se apoia em uma segunda observação: muitos efeitos aparentes de subgrupos são efeitos de composição. Nos data warehouses dos autores, a taxa trimestral de inadimplência sobe de 11% para 21%, de modo que um segmento cujos empréstimos estão concentrados em um trimestre ruim parece mais arriscado no geral, mesmo quando, dentro de cada trimestre, ele fica inadimplente na mesma taxa que todos os demais. Comparar cada subgrupo apenas dentro de cada trimestre remove esse artefato. O resumo dos autores para o princípio é: a amplitude da busca "deve ser contada onde as consultas são avaliadas, pela camada que as executa, e nunca tirada do relato do próprio agente."

## ⚙️ Como funciona
### Medindo os dois modos de falha
Os autores oferecem duas medidas operacionais. A primeira, Mevaluated, conta cada conjunção distinta dimensão=nível não estratificadora que o banco de dados avalia, incluindo células que o agente nunca vê; seleções simples de linhas, sem GROUP BY nem agregação, não são contadas. A amnésia de multiplicidade é medida como a fração dos achados reportados de uma sessão cujo p-valor exploratório sobrevive a um limiar de Bonferroni de α dividido por Mevaluated, com média sobre as sessões com pelo menos um achado. A paralisia de multiplicidade é o erro oposto: supercorreção por meio de orçamentos de hipóteses inflados, penalidades de Bonferroni aplicadas como se testes correlacionados fossem independentes, ou recusa em reportar qualquer coisa.

### O registro (SignalGuard)
O SignalGuard é um registro com estado posicionado entre o agente e o data warehouse. Para cada consulta que o agente emite, ele registra cada novo subgrupo que o banco de dados avaliou, calcula um teste estratificado para ele e atualiza o número efetivo de testes e o status de certificação de cada subgrupo testado até então. O agente recebe o resultado da consulta junto com um resumo limitado: contagens acumuladas, subgrupos recém-certificados e os mais fortes ainda não certificados. Em 191 consultas registradas de 16 sessões do SignalGuard do Estudo 2, o registro acrescentou uma mediana de 88 ms por consulta (percentil 95 de 313 ms), pouco diante da inferência do modelo, que leva segundos por turno.

### Teste estratificado
Cada subgrupo é comparado com o restante da tabela no resultado binário (inadimplência de empréstimo), dentro de cada trimestre de originação (vintage), que é o principal fator macro conhecido. Isso produz um lift estratificado (a diferença na taxa de inadimplência depois de controlar pelo trimestre) e um p-valor, calculado com um teste do tipo Cochran-Mantel-Haenszel. O propósito dos autores é que efeitos de composição nem entrem na comparação.

### Número efetivo de testes
Subgrupos candidatos se sobrepõem fortemente, então uma penalidade de Bonferroni sobre a contagem bruta M é conservadora demais. Em vez disso, o registro usa o estimador de Li-Ji, construído a partir dos autovalores da matriz de correlação dos vetores de pertinência de todos os subgrupos avaliados:
```text
Meff = sum over i = 1..M of [ 1(λi ≥ 1) + (λi − floor(λi)) ]
```
M é o número de subgrupos avaliados, λi são os autovalores da matriz de correlação deles, 1(·) vale 1 quando sua condição é verdadeira e 0 caso contrário, e floor(λi) é λi arredondado para baixo. Os autores afirmam que usar Meff no lugar do número de testes é um ajuste heurístico, não uma correção comprovada.

### Regra de certificação
Um subgrupo só é certificado quando as quatro condições valem ao mesmo tempo: seu valor de Benjamini-Hochberg step-up, calculado com Meff no lugar do número de testes, é no máximo α = 0.05, onde q(i) = min sobre j ≥ i de p(j) × Meff / j; seu lift estratificado é positivo, porque a tarefa pede risco elevado; ele contém pelo menos 35 linhas; e seu lift encolhido (shrunk lift) é de pelo menos 0.012.
```text
shrunk lift = ℓ̂ × max(0, 1 − se² / ℓ̂²) = ℓ̂ × (1 − 1/z²) positive part, where z = ℓ̂ / se
```
Aqui ℓ̂ é o lift estratificado, se é o seu erro padrão e z é a razão entre eles. O encolhimento é um fator do tipo James-Stein aplicado a cada subgrupo separadamente: estimativas com |z| ≤ 1 são zeradas, e uma estimativa em z = 2 mantém 75% do seu tamanho. O piso de 0.012 significa uma taxa de inadimplência excedente de pelo menos 1.2 ponto percentual depois de descontar o ruído, um limiar fixado antes do Estudo 1.

### Desenho da avaliação
Os estudos confirmatórios usam data warehouses de crédito sintéticos com um processo gerador de dados conhecido. Cada um tem 8,000 empréstimos e 18 dimensões categóricas, uma flag binária de inadimplência e um cofre de holdout separado com 30,000 empréstimos. O data warehouse nulo tem lift condicional zero para todas as 17 dimensões do tomador, enquanto o data warehouse de múltiplos sinais planta seis sinais (S1 a S6) com lifts de 3.5 a 6.8 pontos percentuais. Os agentes recebem até 18 turnos de SQL sem redação, e cada subgrupo reportado é verificado no holdout e contra o processo gerador de dados exato. O Estudo 1 compara um analista sem assistência, um estatístico guiado por prompt e o SignalGuard em quatro modelos de fronteira (claude-opus-5-5, claude-sonnet-5-5, gpt-6.1-sol, gemini-3.5-flash-lite). O Estudo 2 (208 sessões) acrescenta uma escada que separa a estatística do registro. O Estudo 3 (656 sessões) repete os dois protocolos com dois modelos locais de pesos abertos: Gemma 4 31B como principal e Qwen 3.5 9B como secundário descritivo.

## 🧪 Evidência
| Cenário | Referência | Este artigo | Métrica |
|---|---|---|---|
| Estudo 1, modelos de fronteira, data warehouse nulo (28 sessões por braço) | Analista sem assistência: 18/28 (64.3%) falharam | SignalGuard: 0/28 (0.0%); estatístico guiado por prompt: 0/28 (0.0%) | Taxa de falha em data mart nulo (a sessão reporta pelo menos um achado); Fisher unilateral p = 6.2 × 10−8 |
| Estudo 1, data warehouse de múltiplos sinais | Analista sem assistência: 50.0% de recall | SignalGuard: 55.6%; estatístico guiado por prompt: 13.9% | Recall de sinal único (fração de S1 a S6 recuperados) |
| Estudo 1, FDR agregado no holdout | Analista sem assistência: 52.4% | SignalGuard: 3.9%; estatístico guiado por prompt: 0.0% | Parcela de todos os achados reportados que falham na replicação no holdout |
| Estudo 1, replay de fluxos equivalentes (84 fluxos nulos) | Sem correção: 67/84 falharam; FDR agregado 63.0%; recall 67.6% | Regra do SignalGuard reproduzida: 4/84 falharam; FDR agregado 10.1%; recall 51.4% | Replay dos mesmos fluxos exploratórios sob cada controlador |
| Estudo 2, modelos de fronteira, data warehouse nulo (28 sessões por braço) | A1 analista sem assistência: 21/28 (75.0%) falharam | A4 SignalGuard: 4/28 (14.3%); A2 estatístico forte: 3/28 (10.7%); A3 estatístico com estatísticas: 6/28 (21.4%) | Falhas nulas; R1 (A1 vs. A4) p = 4.6 × 10−6, rejeitada; M1 (A3 vs. A4) p = 0.36, Holm 0.73, não rejeitada |
| Estudo 2, recall de sinais plantados | A1 analista sem assistência: 57.6% | A3: 69.4%; A4 SignalGuard: 57.2%; A2: 43.1% | Recall de sinal único; M2 (A4 vs. A3) diferença média −0.109 e M3 (A4 vs. A2) +0.167, ambas não rejeitadas |
| Estudo 2, FDR exato do processo gerador de dados | A1 analista sem assistência: 39.9% | A4 SignalGuard: 7.1%; A3: 10.7%; A2: 10.6% | Achados falsos pontuados contra o processo gerador conhecido |
| Estudo 3, Gemma 4 31B, protocolo do Estudo 1 (28 sessões por braço) | Analista sem assistência: 28/28 falharam | SignalGuard: 4/28; estatístico guiado por prompt: 4/28 | Taxa de falha em data mart nulo; Holm p = 9.4 × 10−12 para as comparações sem assistência |
| Estudo 3, Gemma 4 31B, protocolo do Estudo 2 | A1 analista sem assistência: 28/28 falharam | A4 SignalGuard: 5/28 | Taxa de falha em data mart nulo; R1 p = 3.1 × 10−11 |
| Estudo 3, Gemma 4 31B, registro vs. mesmas estatísticas | A3 estatístico com estatísticas: 15/28 falharam | A4 SignalGuard: 5/28 | M1 Holm p = 0.017; diferença de risco de 36 pontos percentuais (IC 95% de 11 a 55) |

A lacuna de segurança é grande e se replica nos três estudos, mas cada braço tem apenas 28 sessões nulas, e os testes detectam apenas diferenças grandes. Os testes do Estudo 2 sobre o valor agregado do registro foram inconclusivos: o estatístico que recebeu as mesmas estatísticas foi tão seguro quanto o SignalGuard e recuperou mais sinais plantados (69.4% contra 57.2%), e o intervalo de bootstrap de 90% para a diferença de recall pareada (A4 menos A3) ficou em [−0.19, −0.04]. O artigo também relata que as contagens retrospectivas de hipóteses feitas pelos próprios agentes foram mal calibradas nas duas direções, o que leva os autores a posicionar a contagem na fronteira dos dados.

## ⚠️ Limitações
- O registro foi sempre testado junto com o próprio prompt, de modo que nenhum resultado isola os veredictos do registro do efeito do prompt.
- Com 28 sessões nulas por braço, o teste de segurança do Estudo 2 tinha pouca potência; o intervalo de 95% para a diferença A3 menos A4 nas falhas nulas vai de −13 a +27 pontos percentuais.
- O escopo é estreito: agentes apenas com SQL, que não podiam calcular p-valores exatos; uma tabela limpa e desnormalizada em vez de uma camada semântica; um esquema de crédito desenhado pelos autores; um único resultado binário; um estratificador conhecido de antemão; e seis modelos cujos resultados locais e de fronteira não podem ser ranqueados entre si.
- O critério usa Meff como um plug-in heurístico, sem garantia formal de FWER ou FDR para hipóteses escolhidas adaptativamente, e pode certificar ruído cedo em uma sessão; três dos cinco achados nulos do SignalGuard no Estudo 2 eram a mesma célula, certificada depois de apenas 25, 28 e 30 hipóteses avaliadas.
- A evidência com dados reais é exploratória e usou um critério diferente, sem estratificação.
- 🔎 Contexto adicionado: a métrica de segurança marca uma sessão como falha após um único achado espúrio, então ela não mostra quanto ruído um agente que falha produz.
- 🔎 Contexto adicionado: data warehouses de produção não têm um processo gerador de dados conhecido contra o qual pontuar os achados; as cifras de FDR do artigo dependem de verdade de referência plantada, de modo que uma implantação real precisaria de uma nova amostra de holdout para cada relatório.

## 🏗️ O que isso significa para construir sistemas
Esta é uma interpretação, não uma afirmação dos autores. Um registro como o SignalGuard ficaria como um proxy entre a ferramenta de consulta do agente e o data warehouse, ao lado da camada semântica ou do gateway de consultas, de modo a enxergar cada instrução que o banco executa. O custo medido é pequeno (mediana de 88 ms por consulta), mas o contador precisa cobrir cada célula avaliada, e o próprio parser dos autores subcontou a amplitude da busca em 36 sessões; por isso, seria preciso verificá-lo contra as consultas efetivamente executadas. A prática mais barata que o artigo sustenta é devolver estatísticas estratificadas com um prompt procedural, que deu a maior parte do benefício para modelos de fronteira. Para confiar em qualquer uma das duas, seriam necessários testes com respostas conhecidas, com sinais plantados em dados nulos, um holdout novo para cada achado reportado e evidências para cada modelo que você implantar, já que os resultados variaram por modelo.

## 🔑 Principais conclusões
- Agentes sem assistência reportaram ruído na maioria das sessões nulas: 18 de 28 (fronteira, Estudo 1), 21 de 28 (fronteira, Estudo 2) e 111 de 112 sessões nulas mantidas nos dois modelos locais (Estudo 3).
- Contar na fronteira dos dados importa: o rastreador dos autores subcontou a amplitude em 36 sessões, e as contagens de debriefing dos próprios agentes estavam erradas nas duas direções (17 de 34 debriefings utilizáveis ficaram abaixo de 0.5 vez Mevaluated, e 6 acima de 2 vezes).
- Para modelos de fronteira, um prompt procedural com estatísticas corretamente estratificadas deu a maior parte da proteção; os testes pré-registrados não mostraram valor adicionado pela contabilidade no nível da sessão.
- Para o Gemma 4 31B, o SignalGuard foi mais seguro do que um estatístico com as mesmas estatísticas (5 contra 15 de 28, Holm p = 0.017), mas os dois braços também diferiam no prompt.
- A segurança veio com custo de recall no braço do estatístico guiado por prompt (13.9% de recall contra 55.6% do SignalGuard no Estudo 1), enquanto o recall ficou baixo para os dois modelos locais em todos os braços.
- O critério certificou ruído cedo em algumas sessões, então a leniência no início da sessão é uma fraqueza conhecida que deve ser evitada no desenho.

## 📚 Plano de leitura
### A partir do artigo
- [Código do SignalGuard, pré-registros e dados de sessão](https://github.com/eldridzakis/signal-guard) — o registro publicado, os scripts de análise e os commits congelados para reproduzir os resultados.
- [Arquivo de transcrições das sessões do Estudo 3](https://doi.org/10.5281/zenodo.24978728) — as transcrições dos modelos locais, mantidas fora do repositório do GitHub.
- [Li and Ji, eigenvalue-based effective number of tests](https://doi.org/10.1038/sj.hdy.6800717) — o estimador por trás de Meff na regra de certificação.
- [Benjamini and Hochberg, false discovery rate procedure](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x) — o procedimento de FDR que a regra de certificação adapta.
- [dbt Labs, Semantic layer vs. text-to-SQL: 2026 benchmark](https://docs.getdbt.com/blog/semantic-layer-vs-text-to-sql-2026) — o benchmark do fornecedor que o artigo cita para os ganhos de precisão da camada semântica.
- [Miao et al., Fisher-R1](https://doi.org/10.48550/arXiv.2608.07437) — trabalho concorrente que treina agentes para escolher um método e reportar um p-valor para uma hipótese pré-especificada; ele deixa a correção de comparações múltiplas fora do escopo.
### Para aprofundar
- Dwork et al., "The reusable holdout" (Science, 2015) — por que dados de holdout mantêm as conclusões válidas sob análise adaptativa.
- Zhao et al., "Controlling false discoveries during interactive data exploration" (SIGMOD, 2017) — regras de alpha-investing embutidas em ferramentas de exploração interativa.
- Ramdas et al., SAFFRON (ICML, 2018) — controle online de FDR, usado no replay de controladores do artigo.
- Asher et al., "Do Claude Code and Codex P-hack?" (working paper, 2026) — se agentes de programação fazem p-hacking em análises estatísticas.
- Liu, "Evaluating LLM research agents as tests of return predictability" (arXiv, 2026) — como uma instrução para contar toda especificação reduziu falsos positivos, mas também reduziu a detecção de sinais fracos.

## 🔗 Conceitos
- [Agente de IA](/pt-br/concepts/ai-ml/ai-agent.md)
- [Agent harness](/pt-br/concepts/ai-ml/agent-harness.md)
- [Camada semântica](/pt-br/concepts/data/semantic-layer.md)
- [Avaliação de modelos e métricas](/pt-br/concepts/ai-ml/model-evaluation.md)
- [Engenharia de prompt](/pt-br/concepts/ai-ml/prompt-engineering.md)
- [Modelo de pesos abertos](/pt-br/concepts/ai-ml/open-weight-model.md)
- [Inferência local](/pt-br/concepts/ai-ml/local-inference.md)
- [Governança e qualidade de dados](/pt-br/concepts/data/data-governance-quality.md)
- [Testes múltiplos](/pt-br/concepts/data/multiple-testing.md)
- [Análise estratificada](/pt-br/concepts/data/stratified-analysis.md)
