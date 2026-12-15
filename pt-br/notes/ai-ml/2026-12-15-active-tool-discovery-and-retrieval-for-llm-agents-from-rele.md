---
type: Paper Summary
title: 'Descoberta ativa e recuperação de ferramentas para agentes de LLM: da relevância à execução'
description: Mostrar a um agente de LLM seus pré-requisitos não atendidos não faz com que ele os recupere; deixar um modelo de dependência escolher a próxima ferramenta eleva a conclusão.
resource: https://arxiv.org/abs/2612.22756
tags:
- ai-ml
- ai-agent
- agent-harness
- model-context-protocol
- embedding
- semantic-search
- model-evaluation
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-15T06:47:00-03:00'
sources:
- resource: https://arxiv.org/abs/2612.22756
  title: 'Active Tool Discovery and Retrieval for LLM Agents: From Relevance to Execution'
  author: Mohammad Asadolahi, Amirfarhad Farhadi, Azadeh Zamanifar, Touraj BaniRostam, Samira Talebi
status: stable
source_url: https://arxiv.org/abs/2612.22756
source: arXiv
source_type: arxiv
published: '2026-12-14'
domain: ai-ml
concepts:
- ai-agent
- agent-harness
- model-context-protocol
- embedding
- semantic-search
- model-evaluation
selected_by: theme (arXiv)
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/437baf74172d813380cfd9b57ed5470e
lang: pt-br
translation_of: /notes/ai-ml/2026-12-15-active-tool-discovery-and-retrieval-for-llm-agents-from-rele.md
---

# Descoberta ativa e recuperação de ferramentas para agentes de LLM: da relevância à execução

## 🎯 Em uma frase
Mesmo quando lhe mostravam seus pré-requisitos não atendidos, um agente de LLM ainda escolheu uma próxima ferramenta fora da fronteira em 80.1% das decisões; mas deixar um modelo de dependência de execução escolher o próximo alvo de recuperação elevou a conclusão de tarefas do PlanBench-XL de 8.3% para 56.7% em uma intervenção preespecificada.

## ❓ O problema
Um agente de LLM que trabalha sobre um grande catálogo de ferramentas, como servidores MCP ou Agent Skills, só enxerga as ferramentas que a recuperação trouxe até o momento, e a recuperação tem orçamento (aqui, 20 recuperações por tarefa). O método usual ordena as ferramentas pelo quão parecidas são suas descrições com o texto da tarefa. Isso funciona quando a tarefa nomeia a capacidade, mas falha quando o passo que completa a tarefa precisa de uma entrada cujo produtor a tarefa nunca menciona: uma ferramenta de status de reembolso pode precisar de um identificador de solicitação de devolução que só outra ferramenta consegue produzir. Neste texto, um produtor é uma ferramenta cujo principal resultado é um determinado tipo de valor, e uma rota de referência é uma cadeia catalogada de ferramentas que conclui a tarefa. No PlanBench-XL, um benchmark longo de varejo com 1,665 ferramentas e look-alikes ruidosos (ferramentas semelhantes que confundem a busca), a recuperação baseada no texto da tarefa não expôs nenhuma rota de referência completa em nenhuma das 146 tarefas avaliadas. A parte difícil é decidir, no meio da execução, qual capacidade ausente buscar em seguida, e se um modelo de linguagem ou a estrutura de dependências da tarefa deve fazer essa escolha.

## 💡 A ideia
A intuição central é que o próximo item a recuperar deve ser determinado pelo que a execução está faltando, e não pelo que o texto da tarefa soa. Quando um passo trava em uma entrada que o agente não possui, o controlador trabalha de trás para frente a partir do objetivo, passando pelas ferramentas que já conhece, coleta os tipos de entrada ainda não atendidos (a "fronteira elegível") e busca um produtor do primeiro deles sem saber ainda qual ferramenta será. Os autores não dão nenhuma analogia; a ilustração deles é o caso do reembolso. Um ID de pedido é conhecido, e um ID de solicitação de devolução é necessário, então a consulta pede uma ferramenta que recebe o ID do pedido e retorna o ID da solicitação de devolução. A afirmação central é uma distinção entre exposição e governança: mostrar ao modelo a fronteira não é o mesmo que deixar a fronteira decidir o que ele recupera.

## ⚙️ Como funciona

### Seletor e renderizador
Cada consulta de recuperação é dividida em duas decisões. O seletor π escolhe o tipo de saída que o agente precisa em seguida, dado o estado do agente, e o renderizador ψ transforma esse tipo em texto de consulta. O estado s_t reúne a tarefa, o tipo de objetivo inferido, os valores aceitos, as ferramentas expostas, o histórico de interações, os orçamentos restantes e o modelo de dependência atual. Como as duas decisões são separadas, os autores podem trocar apenas o seletor enquanto o recuperador (Qwen3-Embedding-0.6B, top-50 por similaridade de cosseno) e o template de consulta permanecem fixos.

```text
q_t = ψ(z_t, s_t)
z_t = π(s_t)
```

Aqui q_t é a consulta de recuperação no passo t e z_t é o tipo de saída buscado, um rótulo para um tipo de valor e não uma ferramenta nomeada. π é a política de escolha de alvo sob estudo, ψ é o renderizador que escreve a consulta, e s_t é o estado que ambos leem.

### Aquisição de trás para frente (controlador do ToolDerive)
Quando a execução tipada trava, o controlador retrocede a partir do objetivo por uma derivação incompleta. Suas folhas não resolvidas tornam-se tipos candidatos, descontados aqueles que as regras de repetição e de usabilidade excluem, e são ordenadas por similaridade com o que o agente já possui. O primeiro tipo elegível torna-se o alvo, e a consulta ao produtor nomeia até dois tipos possuídos ou deriváveis como âncoras. O modelo de linguagem interpreta as interfaces recuperadas e ajuda a resolver aliases, mas a seleção de alvo e a construção da consulta acontecem em código, e cada tipo recebe no máximo duas consultas de produtor.

```text
c_t(z) = max over h in A_t of sim(h, z)      (c_t(z) = 0 when A_t is empty)
z_t    = first(F_t)
L_t    = Top≤2(A_t ; h ↦ sim(h, z_t))
query  = "tool that takes [anchors] and returns [target]"
```

A_t é o conjunto de tipos possuídos ou atualmente deriváveis, sim é um escore de similaridade entre rótulos de tipo, e F_t é a fronteira elegível ordenada. L_t é o conjunto de no máximo dois tipos âncora, e a cláusula de entrada é omitida quando não há âncoras.

### Medindo a lacuna e o ganho de rota
A lacuna é uma medida de contagem: sobre um conjunto S de estados avaliados, ela conta com que frequência o alvo que um redator efetivamente declara fica fora da fronteira. O ganho de rota pergunta o quanto uma recuperação reduz o número de ferramentas ainda faltantes na rota oficial mais próxima. Ambos são médias primeiro dentro de cada tarefa e depois entre tarefas, de modo que cada tarefa tem peso igual. A lacuna de 80.1% relatada abaixo é essa contagem sobre 321 estados.

```text
Gap(W)        = |S|^-1 * sum over s_t in S of 1{ẑ_W(s_t) not in F_t}
m_i(D)        = min over P in P_i of |P \ D|
Δ_i(D_t, q_t) = m_i(D_t) − m_i(D_t ∪ R_k(q_t))
```

ẑ_W(s_t) é o alvo que o redator W declara no estado s_t, F_t é a fronteira, e 1{·} vale 1 quando sua condição se cumpre. P_i é o conjunto de rotas oficiais sobreviventes para a tarefa i, e m_i(D) é o menor número de ferramentas ainda faltantes na melhor rota dado o conjunto recuperado D. R_k(q_t) é o resultado top-k da consulta q_t, e Δ_i é o ganho de rota de um passo.

## 🧪 Evidências

| Configuração | Linha de base | Este artigo | Métrica |
|---|---|---|---|
| Redator que vê a fronteira, sem instrução (321 estados) | Pedido livre: 47/321 (15%) na fronteira | Redator exposto à fronteira: 64/321 (19.9%) na fronteira; 257 fora da fronteira (80.1%) | Seleção de alvo na fronteira |
| Instrução explícita sobre a fronteira (321 estados) | Redator exposto à fronteira: 64/321 (19.9%) | Instrução explícita: 246/321 (76.6%) | Seleção de alvo na fronteira (resumo: 77%) |
| Ganho de rota, seis políticas (321 estados, top-50) | Redator exposto à fronteira: 0.2825 | Controlador ancorado na execução: 0.6907 | Ganho de rota de um passo, com peso igual por tarefa |
| Reprodução com template fixo (319 estados) | Alternativa pareada fora da fronteira: 0.5288 | Alvo derivado da execução: 0.6677, +0.1389 (IC 95% [0.0905, 0.1921]) | Ganho de rota com peso igual por tarefa |
| End-to-end preespecificado (60 tarefas) | Redator exposto à fronteira: 5/60 (8.3%) | Controlador ancorado na execução: 34/60 (56.7%) | Tarefas resolvidas; +48.3 pontos, IC 95% pareado [33.3, 63.3], McNemar exato p = 4.2 × 10⁻⁷ |
| Harness compartilhado, avaliador oficial (75 tarefas) | Código liberado do BRIA: 13/75 (17.3%) | ToolDerive: 53/75 (70.7%) | Sucesso oficial; +53.3 pontos, IC pareado [38.7, 66.7] |
| Harness compartilhado, avaliador no estilo BRIA (75 tarefas) | Código liberado do BRIA: 12/75 | ToolDerive: 51/75 | Sucesso no estilo BRIA; +52.0 pontos, IC pareado [37.3, 65.3] |
| Conjunto completo do PlanBench-XL (146 tarefas) | Recuperação pelo texto da tarefa: nenhuma rota completa em nenhuma tarefa | ToolDerive: 103/146 (70.5%); rota completa em 117 (80.1%) | Sucesso oficial, IC 95% de Wilson [62.7, 77.3] |
| MCP-Atlas (49 tarefas) | MCP-Zero: 0.547 (20/49 aprovadas); BRIA: 0.401 (15/49) | ToolDerive: 0.797 (34/49 aprovadas) | Cobertura média de afirmações, juiz primário |

Os resultados com estado fixo isolam a escolha do alvo. Mantida constante a renderização da consulta, o alvo derivado da execução supera a alternativa pareada por +0.1389, e um embaralhamento dos alvos dentro de cada tarefa por +0.1247; os autores leem isso como evidência de que um alvo precisa corresponder ao estado atual, e não apenas ser geralmente útil. O teste causal mais limpo é a intervenção preespecificada de 60 tarefas, em que o único elemento alterado é quem escolhe o alvo. A lacuna das 75 tarefas é bem maior, mas compara com o código liberado do BRIA sob um único backbone (gpt-6-luna em esforço máximo) e um único recuperador, e a execução com Gemini 3.1 Flash-Lite é relatada apenas no apêndice.

## ⚠️ Limitações
- A evidência controlada vem do PlanBench-XL, um único benchmark de varejo cujas tarefas tipadas são buscas de identificadores por meio de registros vinculados e cujas ferramentas expõem um único tipo de dado de saída principal. A generalização para interfaces sem tipos declarados não foi testada.
- A consistência dos rótulos é dentro da amostra: a concordância de 99.0% na saída e 95.2% na entrada com os tipos de dados canônicos usa mapeamentos ajustados sobre os mesmos cartões.
- A aderência é medida por correspondência de rótulos normalizados, e não por equivalência semântica; por isso, paráfrases podem contar como fora da fronteira. Os autores também observam que um alvo fora da fronteira não é necessariamente incorreto.
- A fronteira continha um único tipo não atendido em 316 dos 321 estados, de modo que a priorização entre vários pré-requisitos simultâneos é quase não testada.
- A aquisição ancorada na execução não minimiza o uso de modelo por tarefa tentada, e o artigo não compara diretamente com outros métodos de recuperação sensíveis a dependências.
- A avaliação no MCP-Atlas não isola a contribuição da seleção de alvo ancorada na execução.
- 🔎 Contexto adicionado: o PlanBench-XL executa suas ferramentas em um ambiente simulado, de modo que o comportamento de APIs reais (autenticação, limites de taxa, indisponibilidades parciais) não é testado aqui.
- 🔎 Contexto adicionado: os juízes do MCP-Atlas (gpt-6-luna como primário, gpt-6-sol como segundo juiz cego) pertencem à mesma família de modelos do backbone do agente; a verificação do segundo juiz só trata parcialmente essa família compartilhada.

## 🏗️ O que isso significa para construir sistemas
Esta é a minha interpretação, não a afirmação dos autores. O controlador ficaria entre o loop do agente e o registro de ferramentas, decidindo qual ferramenta buscar quando um passo trava, e precisaria de um modelo de dependências construído a partir dos tipos de entrada e saída de cada ferramenta. O método depende de tipos de saída declarados, então um catálogo MCP com descrições em texto livre precisaria de uma etapa prévia de rotulagem, o que já é um custo em si. Espere mais chamadas de modelo por tarefa tentada (38.2 contra 24.7 do BRIA), embora menos por tarefa bem-sucedida (54.0 contra 142.4). Antes de confiar nisso, eu reproduziria o meu próprio catálogo de ferramentas em modo sombra e registraria cada decisão de aquisição, para que um alvo de recuperação errado possa ser rastreado.

## 🔑 Principais conclusões
- Mostrar a um agente seus pré-requisitos não atendidos não basta: quando o redator escolheu livremente, 257 dos 321 alvos (80.1%) ficaram fora da fronteira.
- A instrução explícita elevou a seleção na fronteira para 246/321 (76.6%), mas o controlador que pega o alvo diretamente da fronteira alcançou o maior ganho de rota, 0.6907 contra 0.2825 do redator exposto à fronteira.
- A aquisição de trás para frente fez a maior parte do trabalho de descoberta: 70 das 73 descobertas de rotas completas (95.9%) ocorreram durante ela, com mediana de 8 recuperações.
- Na intervenção preespecificada de 60 tarefas, apenas a política de seleção de alvo mudou, e a conclusão passou de 5/60 (8.3%) para 34/60 (56.7%).
- Nas 75 tarefas do PlanBench-XL, o sucesso oficial foi de 53/75 (70.7%) contra 13/75 (17.3%) do código liberado do BRIA, com um número maior de requisições ao modelo por tarefa tentada (38.2 contra 24.7).
- As evidências cobrem uma família de benchmarks e um backbone principal, então trate-as como forte apoio à escolha de design, e não como um resultado geral.

## 📚 Plano de leitura
### Do artigo
- [BRIA (código liberado)](https://github.com/megagonlabs/BRIA) — o principal comparativo, em que o modelo de linguagem escolhe o alvo de recuperação; leia para ver o design que o artigo contesta.
- [Explore Separately, Adopt Selectively (artigo do BRIA)](https://arxiv.org/abs/2610.22688v2) — o método e o raciocínio por trás da principal linha de base.
- [MCP-Zero](https://arxiv.org/abs/2506.01056) — descoberta ativa de ferramentas dirigida pelo modelo, a segunda linha de base.
- [MCP-Atlas](https://arxiv.org/abs/2602.00933v3) — o benchmark com servidores MCP reais por trás do segundo conjunto de resultados.
- [PlanBench-XL](https://aclanthology.org/2026.emnlp-main.385/) — o benchmark de uso de ferramentas de longo horizonte que sustenta os experimentos controlados.
- [Reverse Chain](https://aclanthology.org/2024.findings-naacl.22/) — raciocínio de trás para frente para planejamento com múltiplas APIs, a ideia anterior mais próxima.
### Para aprofundar
- Composição retroativa de serviços em serviços web semânticos — a linhagem da descoberta orientada por requisitos sobre a qual o artigo se apoia.
- Completude de recuperação para recuperação de ferramentas (Qu et al., CIKM 2024) — por que a recuperação pelo texto da tarefa pode deixar de fora as ferramentas intermediárias de que a tarefa precisa.

## 🔗 Conceitos
- [Agente de IA](/pt-br/concepts/ai-ml/ai-agent.md)
- [Agent harness](/pt-br/concepts/ai-ml/agent-harness.md)
- [Model Context Protocol (MCP)](/pt-br/concepts/ai-ml/model-context-protocol.md)
- [Embedding](/pt-br/concepts/ai-ml/embedding.md)
- [Busca semântica](/pt-br/concepts/ai-ml/semantic-search.md)
- [Avaliação de modelos e métricas](/pt-br/concepts/ai-ml/model-evaluation.md)
