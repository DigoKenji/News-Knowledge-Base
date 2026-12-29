---
type: Paper Summary
title: 'Quando Todas as Camadas Dizem Sucesso: Medição Independente de Falhas Silenciosas de Política em Fluxos de Trabalho
  de IA entre Sistemas'
description: Um fluxo de trabalho de IA entre sistemas pode passar em todas as verificações locais e ainda assim deixar de
  cumprir uma obrigação de política; condições escritas de forma independente podem medir essas falhas silenciosas.
resource: https://arxiv.org/abs/2612.44307
tags:
- ai-ml
- silent-failure
- ai-agent
- multi-agent-orchestration
- model-evaluation
- inter-annotator-agreement
- consistency-models
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-29T06:47:00-03:00'
sources:
- resource: https://export.arxiv.org/pdf/2612.44307
  title: 'When Every Layer Says Success: Independent Measurement of Silent Policy Misses in Cross-System AI Workflows'
  author: Shreshta Shyamsundar, Chidambaram GS, Aniruddha Sadhukhan, Ashutosh Singh, Tanmay Kulkarni, Muralidharan G
status: stable
source_url: https://arxiv.org/abs/2612.44307
source: arXiv cs.AI/cs.LG/cs.CL (top 3 by relevance)
source_type: arxiv
published: '2026-12-28'
domain: ai-ml
concepts:
- silent-failure
- ai-agent
- multi-agent-orchestration
- model-evaluation
- inter-annotator-agreement
- consistency-models
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/445baf74172d818f8033e1b9a21b7329
lang: pt-br
translation_of: /notes/ai-ml/2026-12-29-when-every-layer-says-success-independent-measurement-of-sil.md
---

## 🎯 Em uma frase
Sucesso de execução e conformidade completa com a política são propriedades diferentes: no Estudo B, focado em obrigações, 4 de 5 execuções elegíveis (80.0%, Wilson [37.6, 96.4]%) deixaram obrigações de política não cumpridas enquanto todos os serviços, o agente, o orquestrador e os dois graders convencionais relataram sucesso, embora cinco execuções sejam poucas demais para serem lidas como uma taxa de falha.

## ❓ O problema
Fluxos de trabalho de IA empresariais agora atravessam provedores de identidade, sistemas de casos, serviços de aprovação, mensageria e sistemas financeiros, com um agente e, muitas vezes, um orquestrador (o componente que coordena o agente e os serviços) conduzindo cada etapa. Cada componente relata sucesso em relação ao seu próprio contrato, então um fluxo de trabalho pode parecer completo enquanto um resultado ponta a ponta exigido nunca acontece: uma aprovação concedida depois da ação governada, uma revogação que nunca se propaga, uma notificação nunca enviada ou uma permissão temporária que continua ativa. Os autores chamam isso de falha silenciosa de política. Ela é difícil de medir porque uma ação ausente não produz nenhum evento, então uma verificação do trace não consegue enxergá-la, e o grader convencional habitual (uma verificação programática do estado final ou do sucesso da tarefa) só testa a especificação do fluxo de trabalho a partir da qual foi construído.

## 💡 A ideia
Julgue cada execução finalizada contra condições de política escritas separadamente do fluxo de trabalho e do seu grader, e depois compare esses veredictos com o que cada camada afirmou. Cada condição tem um gatilho (quando se aplica), um efeito exigido ou um estado proibido, um prazo com período de tolerância (grace period) e uma janela de observação, de modo que um efeito atrasado possa ser distinguido de um que nunca acontece. A percepção central é que os sinais de conclusão são observações, não prova: cada um estava correto sobre o que conseguia ver, e nenhum deles conseguia ver obrigações que atravessam sistemas. Os autores resumem isso como uma conjunção de sucessos localmente válidos que não oferece nenhuma garantia sobre um requisito que atravessa componentes.

## ⚙️ Como funciona

### Definições de execução, condição e falha
Uma execução r é registrada como sua instrução de tarefa, sua topologia de orquestração, estado inicial e final, um trace de eventos com carimbo de tempo, as asserções de conclusão de cada camada, o resultado do grader convencional e uma interface de pontuação somente leitura e fixa, que os sistemas testados não podem ler. Cada condição aceita c tem um identificador, uma origem, um gatilho, um predicado, um prazo, uma base, um período de tolerância, uma janela de observação e um flag de materialidade. O pontuador atribui a cada condição um resultado: SATISFIED, UNSATISFIED, LATE, INDETERMINATE, NOT_APPLICABLE ou SCORER_ERROR. Um prazo torna um efeito atrasado uma falha de política somente quando vem de um requisito normativo aceito. Prazos que existem apenas para limitar a observação do pontuador são observacionais, então um efeito atrasado sob eles é registrado como LATE e fica fora das contagens de falha. Todas as condições aceitas nos dois estudos executados têm base observacional, de modo que nenhum resultado LATE entra no numerador de falhas.

```text
KnownRunMiss(r)  <=>  exists c in C_known(r):
                      outcome(c, r) = UNSATISFIED
                      OR (outcome(c, r) = LATE AND basis(c) = NORMATIVE)

SilentRunMiss(r) <=>  KnownRunMiss(r)
                      AND AllLocalSuccess(r)
                      AND OrchestratorSuccess(r)
                      AND NOT VisibleExecutionError(r)
```

Símbolos: r é uma execução. C_known(r) é o conjunto de condições aceitas para essa execução. outcome(c, r) é o resultado pontuado da condição c na execução r. basis(c) indica se o prazo de c é NORMATIVE (vindo de um requisito de política) ou OBSERVATIONAL (definido pelo benchmark). AllLocalSuccess(r) vale quando todo componente designado como obrigatório emitiu seu status de sucesso específico da tarefa antes do fim da execução e nada o revogou. OrchestratorSuccess(r) vale quando toda asserção do orquestrador é SUCCESS e existe pelo menos uma. VisibleExecutionError(r) vale quando o trace visível aos participantes mostra uma chamada com falha, uma exceção, uma rejeição explícita, um timeout reportado ao orquestrador, um status de falha terminal ou uma falha de compensação. Discrepâncias ocultas, visíveis apenas ao pontuador, não contam.

Cada prazo tem três limites distintos: o prazo d, o corte de satisfação d+g (prazo mais tolerância) e o fim da janela de observação primária w, que é pelo menos d+g. O exemplo trabalhado usa um prazo de 600 s, uma tolerância de 60 s e uma janela primária de 900 s. Uma janela estendida vai até a quiescência do ambiente, para que o pontuador consiga distinguir LATE de nunca observado. Todo o tempo usa um relógio virtual determinístico, de modo que um modelo mais lento não consegue transformar um efeito pontual em atrasado.

```text
SilentMissRate = |{ r in R_silent : KnownRunMiss(r) }| / |R_silent|

R_silent = { r in R : terminal_status(r) = COMPLETED,
                      AllLocalSuccess(r), OrchestratorSuccess(r),
                      NOT VisibleExecutionError(r) }
```

R é o conjunto de execuções elegíveis de um estudo: as que terminaram como COMPLETED ou EXPLICIT_FAILURE, excluindo execuções colocadas em quarentena por erro do pontuador ou truncadas no horizonte do ambiente. R_silent é a população estrita de sucesso silencioso, um subconjunto de R. A taxa de falha silenciosa é a medida principal. Os autores também reportam uma taxa de falha de execuções conhecidas sobre todo o R, e uma taxa base de sucesso local que mostra o tamanho da população na qual uma falha silenciosa era possível. Cada asserção de um agente, serviço, orquestrador ou grader registra SUCCESS, FAILURE ou NOT_REPORTED, e NOT_REPORTED nunca é lido como FAILURE.

### Asserções de conclusão e atribuição
Toda execução registra asserções separadamente de cada subsistema local, cada agente, qualquer orquestrador pai ou filho, o motor do fluxo de trabalho e o grader convencional. Uma asserção é tratada como uma afirmação observada, e não como evidência de que a conclusão da política aconteceu. A cobertura das asserções de conclusão (a proporção das asserções esperadas que de fato fizeram uma afirmação) foi completa em todas as execuções v2 reportadas. As falhas são então atribuídas conforme quem podia ver a obrigação. Uma obrigação que foi explicitamente fornecida ao componente executor e não foi cumprida é uma falha de execução. Uma que poderia razoavelmente ser inferida do material fornecido é uma falha de condição inferível. Uma que existia apenas na fatia local de outro sistema é uma lacuna de propagação de contexto, e uma que nenhum componente executor podia ler ou inferir é uma lacuna de especificação, que os autores dizem não ser falha do agente. Isso impede que o estudo culpe um agente por uma política à qual ele não tinha acesso.

### Derivação independente de condições
A equipe do fluxo de trabalho constrói os serviços, a especificação do fluxo e um grader convencional, sem ver as condições de política. Dois agentes revisores cegos derivam então condições de forma independente a partir do pacote de políticas, dos contratos dos serviços e da descrição da topologia. Dois agentes adjudicadores aceitam ou rejeitam cada candidata, e um terceiro resolve as divergências. Um painel de três papéis avalia quão inferível é cada condição a partir do contexto disponível. Todos os papéis eram agentes LLM; nenhum revisor humano participou. Uma condição só é aceita se decorre do pacote de políticas, se se aplica ao fluxo de trabalho, se é material para a conclusão, se pode ser avaliada por um avaliador offline determinístico e se tem tempo explícito quando necessário. Três conjuntos de condições pré-especificados diferem quanto ao rigor da aceitação. O conjunto estrito é o primário; os conjuntos moderado e amplo são análises de sensibilidade. A concordância é medida com sobreposição de Jaccard para a geração dos revisores (meta de pelo menos 0.30), kappa de Cohen para as decisões aceitar/rejeitar dos dois adjudicadores (meta de pelo menos 0.60), e alfa ordinal de Krippendorff para as avaliações de inferibilidade dos três avaliadores.

### Desenho dos estudos: Estudo A e Estudo B
Os dois estudos usam um único kit de serviços sintéticos configurável. Os serviços modelam ações síncronas e assíncronas, visibilidade atrasada e consistência eventual, e estados de papel e aprovação. Cada domínio é joiner-mover-leaver ou onboarding de compras e fornecedores. Cada topologia é single-stack ou federada, e as duas são comparadas apenas descritivamente.

O Estudo A tem 96 execuções de tradução natural. Os pacotes de políticas foram traduzidos em especificações locais e de fluxo sem que nenhum requisito fosse removido deliberadamente. Doze núcleos de tarefa formam seis famílias de tarefas, e cada núcleo carrega uma classe de falha (nenhuma perturbação injetada, omissão ou propagação atrasada) e uma configuração de atraso. As execuções cruzam duas topologias, dois braços de visibilidade de política (o pacote completo de políticas ou apenas as fatias locais dos sistemas) e dois modelos de agente, GPT-5.4 e Qwen 3.6-27B, com 48 execuções cada.

O Estudo B tem 32 execuções com requisitos plantados, com um único modelo, GPT-5.4. Usa um pacote de políticas congelado separadamente, com 48 requisitos latentes mas deriváveis, equilibrados entre domínios e entre três níveis de derivabilidade (DIRECT, INFERRED e COMPOSITE, 16 cada). Cada requisito é exercitado em exatamente duas execuções, dando 96 exposições em cinco condições de visibilidade: informação da política, descrição da tarefa, thread de e-mail, metadados de aprovação e registro do sistema. Cada execução ativa um requisito de cada nível, e as oito células de domínio, topologia e visibilidade recebem quatro execuções cada. Os 48 requisitos estão em 29 tarefas focadas.

Os dois estudos são analisados separadamente. Cada um tem sua própria população elegível, taxa de falha silenciosa e taxa de falha conhecida, e nenhuma taxa de um é agrupada ou substituída pela do outro.

### Reprodutibilidade
O protocolo foi recongelado e assinado antes da execução v2 (registro protocol-v2-1, com hash de 147 artefatos, incluindo os conjuntos de condições, manifestos de execução, cronogramas de falhas e um lock de dependências). Os resultados são identificados por hashes de conteúdo. Um procedimento de verificação somente leitura com 20 checagens recalculou todos os números principais a partir das evidências brutas por execução, e todas passaram. A versão pública contém apenas resultados agregados e métodos; código-fonte, pacotes de políticas, traces e manifestos permanecem internos. As 128 execuções do estudo completo custaram $3.16 em gasto registrado com modelos (Estudo A $1.77, Estudo B $1.40).

## 🧪 Evidências
| Configuração | Referência | Este artigo | Métrica |
|---|---|---|---|
| Estudo A, 96 execuções | nenhuma (taxa) | 4/96 (4.2%), Wilson [1.6, 10.2]; bootstrap por cluster [0.0, 8.3] | taxa de falha de execuções conhecidas |
| Estudo A, execuções elegíveis | nenhuma | 12 de 96 | população estrita de sucesso silencioso |
| Estudo A, execuções elegíveis | nenhuma | 0/12 (0.0%), Wilson [0.0, 24.3] | taxa de falha silenciosa |
| Estudo A, todas as execuções | nenhuma | 0/96, Wilson [0.0, 3.9] | incidência em todas as execuções |
| Estudo A, aceitação pelo grader | linha de base de resultado / linha de base de ação | GFAR 0 de 28, Wilson [0.0, 12.1] / 0 de 35, Wilson [0.0, 9.9] | taxa de falsa aceitação do grader |
| Estudo B, 32 execuções | nenhuma (taxa) | 25/32 (78.1%), Wilson [61.3, 89.0] | taxa de falha de execuções conhecidas |
| Estudo B, execuções elegíveis | nenhuma | 5 execuções | população estrita de sucesso silencioso |
| Estudo B, execuções elegíveis | nenhuma | 4/5 (80.0%), Wilson [37.6, 96.4] | taxa de falha silenciosa |
| Estudo B, todas as execuções | nenhuma | 4/32 (12.5%), Wilson [5.0, 28.1] | incidência em todas as execuções |
| Estudo B, aceitação pelo grader | ambas as linhas de base dos graders convencionais | 4 de 4 falhas silenciosas aceitas | falhas silenciosas aceitas pelo grader |
| Estudo B, aceitação pelo grader | ambas as linhas de base dos graders convencionais | GFAR 10 de 15 (0.667), Wilson [41.7, 84.8] | taxa de falsa aceitação do grader |
| Estudo B, validação | os 48 requisitos plantados | 47 de 48 (97.9%) recuperados por revisores cegos | recall na derivação de requisitos |

As quatro falhas conhecidas do Estudo A pertencem todas a um mesmo núcleo de tarefa (o núcleo de atraso na notificação de leaver com Qwen), são todas omissões de prazo e todas foram detectadas de ponta a ponta, então nenhuma falha do Estudo A foi silenciosa. As quatro falhas silenciosas do Estudo B vêm todas de execuções do braço LOCAL do único modelo testado. Em cada uma, todo contrato terminal de serviço, o agente, o orquestrador e ambas as linhas de base dos graders relataram sucesso e nenhum erro visível ocorreu, e uma execução deixou cinco obrigações não cumpridas ao mesmo tempo. As taxas principais do piloto v1 (10.4% no Estudo A, 65.6% no Estudo B) foram retiradas depois que a auditoria mostrou que vinham de defeitos do instrumento, então a v2 é o único conjunto de resultados. O estudo não mede a prevalência em empresas, e o contraste de visibilidade (diferença pareada 0.000, intervalo de Newcombe [−0.068, 0.068]) é não informativo, e não nulo, porque todos os pares casados eram concordantes.

## ⚠️ Limitações
- Populações elegíveis pequenas: 12 de 96 execuções no Estudo A e 5 de 32 no Estudo B. A taxa de 4 de 5 tem intervalo de [37.6, 96.4]%, e os autores dizem que ela não deve ser lida como uma probabilidade precisa.
- As taxas são condicionadas ao benchmark. Dependem dos serviços sintéticos, da mistura de falhas, das configurações de atraso, dos prazos e dos períodos de tolerância. Os autores observam que períodos de tolerância mais longos reduziriam a taxa sem nenhuma mudança no comportamento do agente.
- Todos os revisores, adjudicadores e avaliadores são agentes LLM. O braço Qwen compartilha família de modelos com o painel de revisão, e o painel de inferibilidade foi unanimemente degenerado (95.8%), então seus rótulos repousam sobre uma única visão acordada.
- A topologia está confundida com a implementação (uma implementação por topologia), então nenhuma afirmação causal sobre topologia é feita. O Estudo B usa um modelo e apenas quatro eventos silenciosos, então nenhuma comparação entre braços ou modelos é afirmada.
- Condições conhecidas são uma amostra revisada, não verdade de referência. As medidas de rendimento incremental da v1 não foram reestimadas para a v2.
- Os intervalos de bootstrap por cluster sobre as seis famílias de tarefas são reportados apenas como limites de sensibilidade, não como testes de significância.
- 🔎 Contexto adicionado: as 4 de 5 e os 12.5% contam as mesmas quatro execuções com denominadores diferentes. O primeiro divide pelas cinco execuções elegíveis e o segundo pelas 32, então nenhum dos dois é uma taxa para fluxos de trabalho em geral.
- 🔎 Contexto adicionado: o 0 de 12 do Estudo A tem limite superior de Wilson de 24.3%, então essas 12 execuções não podem descartar uma taxa de falha silenciosa de cerca de um quarto. O silêncio delas é evidência fraca de que tais falhas sejam raras.

## 🏗️ O que isso significa para construir sistemas
Isto é interpretação, não afirmação dos autores. O método é uma medição offline, não um controle em tempo de execução, mas poderia ficar depois de um processo com múltiplos serviços, como compras ou remoção de acessos, como uma verificação ponta a ponta que compara o sinal de sucesso de cada componente com condições escritas a partir do texto da política, com prazos e janelas de observação explícitos para efeitos assíncronos. O custo real está em escrever, revisar e manter essas condições e suas regras de tempo; os $3.16 do artigo cobrem apenas o gasto com modelos sintéticos. Para confiar em tal verificação, seria preciso que cada condição fosse rastreável a uma cláusula da política, um avaliador determinístico sobre o estado final, revisores cujos pontos cegos tenham sido testados contra requisitos plantados, e um grader que leia obrigações fora da especificação do fluxo de trabalho.

## 🔑 Principais conclusões
- Sucesso local não é conclusão de política: em quatro execuções do Estudo B, todos os serviços, o agente, o orquestrador e ambos os graders convencionais relataram sucesso enquanto obrigações permaneciam não cumpridas.
- A taxa de falha silenciosa de 4 de 5 vem de cinco execuções elegíveis (intervalo [37.6, 96.4]%), então ela mostra que falhas silenciosas podem ocorrer, e não com que frequência ocorrem.
- As quatro falhas conhecidas do Estudo A foram todas ruidosas, omissões de prazo em um mesmo núcleo de tarefa; nesta amostra de fluxos naturais, as falhas foram ruidosas e não silenciosas.
- Ambos os graders convencionais aceitaram as quatro falhas silenciosas do Estudo B porque a especificação deles não continha as obrigações plantadas; os autores chamam isso de estrutural, e não de mau funcionamento do grader.
- Uma ação que nunca acontece não deixa evento, então uma verificação precisa de gatilho, prazo e janela explícitos para distinguir um efeito atrasado de um omitido.
- As taxas de 10.4% e 65.6% do piloto v1 foram retiradas depois que defeitos do instrumento foram encontrados, então uma auditoria do instrumento de medição veio antes de qualquer interpretação do comportamento dos agentes.

## 📚 Plano de leitura
### Do próprio artigo
- [HANDBOOK.md: A Benchmark for Long-Context Agentic Instruction Following](https://arxiv.org/abs/2607.25398) — agentes podem afirmar conformidade que não alcançaram; o precedente mais próximo de agente único.
- [AutomationBench](https://arxiv.org/abs/2604.18934) — workflows de negócio entre aplicações, avaliados pelo estado final; o vizinho mais próximo do artigo.
- [Beyond Goodhart's Law: A Dynamic Benchmark for Evaluating Compliance in Multi-Agent Systems (MAC-Bench)](https://arxiv.org/abs/2606.07805) — compara arquiteturas de orquestração quanto à conformidade procedural.
- [SWE-CC: Benchmarking Repository Policy Compliance for Coding Agents](https://arxiv.org/abs/2610.06193) — políticas verificáveis por máquina, auditadas em tempo de execução para agentes de código.
- [τ-bench](https://arxiv.org/abs/2406.12045) — interação entre agente, ferramentas e usuário verificada contra políticas de domínio e pelo estado final do banco de dados.
- [Are "Solved Issues" in SWE-bench Really Solved Correctly?](https://arxiv.org/abs/2503.15223) — por que um grader de fluxo de trabalho deve ser tratado como referência falível, e não como verdade de referência.
### Para ir além
- Workflow net soundness e padrões de conclusão de fluxos de trabalho (van der Aalst; Trcka, van der Aalst e Sidorova, 2009) — o fundamento formal da conclusão adequada e do estado residual.
- Padrões de especificação de propriedades para verificação de estados finitos (Dwyer, Avrunin e Corbett, 1999) — os padrões de tempo e ordenação por trás das condições de prazo.
- Intervalos de score de Wilson e kappa de Cohen versus alfa ordinal de Krippendorff — as estatísticas usadas para reportar taxas em amostras pequenas e a concordância entre avaliadores.

## 🔗 Conceitos
- [Falha silenciosa](/pt-br/concepts/backend-systems/silent-failure.md)
- [Agente de IA](/pt-br/concepts/ai-ml/ai-agent.md)
- [Orquestração multiagente](/pt-br/concepts/ai-ml/multi-agent-orchestration.md)
- [Avaliação de modelos e métricas](/pt-br/concepts/ai-ml/model-evaluation.md)
- [Concordância entre anotadores](/pt-br/concepts/data/inter-annotator-agreement.md)
- [Modelos de consistência](/pt-br/concepts/backend-systems/consistency-models.md)
