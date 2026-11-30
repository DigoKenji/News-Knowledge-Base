---
type: Paper Summary
title: Backtracking em incidentes de segurança de aplicações com agentes
description: Origin faz backtracking de incidentes em aplicações de agentes até o ponto de entrada, usando regiões de funções inferidas, e acerta em todos os oito incidentes testados.
resource: https://arxiv.org/abs/2611.26525
tags:
- security
- ai-agent
- agent-memory
- indirect-prompt-injection
- rag
- multi-agent-orchestration
- memory-poisoning
- information-flow-control
generated:
  by: claude-haiku (Project_News Monday review, re-expanded from the full text)
  at: '2026-11-30T06:47:00-03:00'
sources:
- resource: https://arxiv.org/abs/2611.26525
  title: Backtracking Agent Applications Security Incidents
  author: Yicheng Cai, Taegyu Kim, Peng Liu
status: stable
source_url: https://arxiv.org/abs/2611.26525
source: arXiv
source_type: arxiv
published: '2026-11-19'
domain: security
concepts:
- ai-security
- indirect-prompt-injection
- memory-poisoning
- ai-agent
- rag
- incident-response
- information-flow-control
- observability
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/420baf74172d8139a64adaef06d9f6e4
lang: pt-br
translation_of: /notes/security/2026-11-22-backtracking-agent-applications-security-incidents.md
---

## 🎯 Em uma frase
Em oito incidentes de ataque em cinco aplicações de agentes populares, um analista que usou o Origin identificou o ponto de entrada do comprometimento em todos os oito, enquanto Joern e CodeQL, mesmo recebendo a resposta correta, não conseguiram verificá-la em nenhum caso.

## ❓ O problema
Aplicações de agentes envolvem um modelo de linguagem em código que chama ferramentas, lê páginas web e arquivos e mantém memória. Os autores citam uma previsão da Gartner segundo a qual aplicações empresariais com agentes específicos para tarefas passarão de menos de 5% em 2025 para cerca de 40% até o fim de 2026. Duas classes de ataque lideram a lista da OWASP para agentes: [injeção indireta de prompt](/pt-br/concepts/security/indirect-prompt-injection.md) (IPI), em que instruções escondidas em conteúdo que o agente lê, como uma página web, assumem o controle do seu comportamento, e envenenamento de memória e de contexto (MC-Poison), em que dados maliciosos são gravados na memória ou na base de conhecimento e recuperados depois. Após um incidente, quem responde precisa encontrar o ponto de entrada do comprometimento (CEP), ou seja, a única chamada de função cujo valor de retorno levou pela primeira vez os dados maliciosos para dentro da aplicação. A evidência utilizável é um log de trajetória, que registra passos do agente como planejamento, chamadas de ferramentas e recuperação de memória, além do código-fonte; porém o log nomeia funções do agente e não a chamada de código que buscou o conteúdo ruim. A análise estática de taint (contaminação), que segue dados não confiáveis por variáveis, pode rastrear o fluxo, mas no GPT-Researcher produziu 1,895 chamadas de API candidatas; a poda guiada por log deixou 1,518, e um analista precisaria de horas de leitura manual para escolher uma.

## 💡 A ideia
A observação-chave é que as funções de agentes se dividem em poucos grupos conforme o tipo de fonte de informação que tocam: fontes internas, como bases de conhecimento e memória, e fontes externas, como entrada do usuário, páginas web e saída de LLM. Os autores chamam cada grupo de região e associam uma região a cada função em um grafo que também se liga às variáveis que a análise de taint acompanha. Assim, um analista pode fazer perguntas no nível de região, como se dados da web chegam ao prompt, e o grafo devolve apenas as funções nesses fluxos, antes de qualquer código ser lido. As regiões não são digitadas à mão para cada função: um desenvolvedor rotula apenas as funções que tocam fontes de informação, e regras propagam esses rótulos ao longo dos caminhos contaminados, imitando as quatro perguntas que um analista faz ao ler código. O artigo não traz analogia separada; seu enquadramento é uma lacuna semântica entre a camada de funcionalidade do agente, onde vivem os logs de trajetória, e a camada de execução de código, onde vivem os CEPs.

## ⚙️ Como funciona
### Componente 1: rótulos do desenvolvedor sobre fontes de informação
O desenvolvedor fornece uma tabela que marca cada função como EXT (interage com fontes externas, como usuários, LLMs ou conteúdo público da web) ou INT (toca fontes internas, como o histórico armazenado da aplicação ou a base de conhecimento). A tabela é coletada uma vez por aplicação e reutilizada entre investigações, e apenas funções que chamam APIs embutidas ou de bibliotecas precisam de rótulo. Rotular à mão significa conferir cada chamada de API restante, o que é lento: 353 das 607 funções do GPT-Researcher precisam ser examinadas. Para reduzir esse trabalho, os autores pedem a um LLM as chamadas e o código de cada função, e ele devolve um relatório com uma decisão por chamada: EXT, INT, both, application_call, no_source_access ou unresolved. O desenvolvedor então confere o relatório em vez de rotular do zero.

### Componente 2: grafo de taint em nível de variável
O Origin executa propagação de taint para frente, sensível a contexto, a fluxo e a campos, a partir do valor de retorno de cada chamada de API da aplicação. O resultado é o plano de variáveis: toda variável que pode receber dados contaminados, com arestas mostrando como o taint se move entre variáveis. A mesma variável em duas instruções diferentes são dois nós. Como a propagação começa em cada chamada de API, qualquer CEP que satisfaça a definição deve estar em algum caminho desse plano. Uma função entra no plano de funções se alguma de suas variáveis aparece no plano de variáveis, e cada função é ligada às suas variáveis. A implementação corrige três lacunas do Joern: expressões geradoras, taint armazenado em atributos de instância (self.x) e grafos de chamada incompletos sob despacho dinâmico, este último tratado com resolução de chamadas indiretas informada por tipos.

### Componente 3: inferência de região
Cada função recebe uma de cinco regiões. Perceber (Per) lê passivamente a entrada externa. Planejar e agir (PA) armazena respostas do LLM e faz chamadas iniciadas pela aplicação a sistemas externos. Recordar e refletir (RR) lê fontes internas ou armazena resumos de atividades passadas. Prompt Kitchen (PK) monta o prompt enviado ao modelo. Desconhecido (UNK) cobre tudo o mais. Três regras de propagação levam os rótulos adiante a partir de leituras, para trás a partir de escritas, e mantêm os rótulos da montagem de prompt dentro de uma mesma função. Nove regras condição-ação, listadas na Tabela 1, transformam as respostas a quatro perguntas (toca alguma fonte? lê ou escreve? qual tipo predomina? monta um prompt?) em uma única região. Por exemplo, uma função que lê uma fonte externa e não monta prompt cai na Regra 2, que atribui Per. A Regra 9 foi acrescentada depois que estudos de caso mostraram que a montagem de prompt pode começar logo após a leitura de qualquer fonte, o que o primeiro conjunto de regras não cobria.

### Componente 4: o grafo entre camadas e a linguagem de consulta
O CLDG une o plano de funções e o plano de variáveis. Na notação do artigo:

```text
G = (R, V_fn, λ, E_cross, V_var, E_var)
R        regions, each a set of agent functionalities and their functions
V_fn     function nodes reachable from an API call by taint propagation
λ        maps each function node to its region, or to UNK
E_cross  links each function node to the variables it defines or uses
V_var    variable nodes reachable from an API call by taint propagation
E_var    taint edges between variable nodes
```

Consultas começam com CHECK e combinam átomos DEPENDS_ON com AND e OR. DEPENDS_ON afirma que o taint flui de um termo para outro. Um termo pode ser uma região ou um identificador de variável, de modo que o analista passa do nível de região para o nível de variável. Por exemplo:

```text
CHECK (PK DEPENDS_ON PA) AND (PA DEPENDS_ON PK)
```

pergunta se dados de PA, como uma página web coletada, podem chegar a PK, e se dados de PK podem voltar para PA. Uma consulta em nível de região intersecta o alcance para frente a partir de variáveis da região-fonte com o alcance para trás a partir de variáveis da região-destino. Uma consulta em nível de variável então usa o grafo de chamadas e o grafo de fluxo de controle para manter apenas caminhos viáveis no fluxo de controle, que são devolvidos como caminhos em nível de função. Uma investigação típica usa duas consultas: uma de região para restringir o escopo, e uma de variável para fixar a fonte e o destino. O operador seta (->) avalia uma segunda fórmula apenas sobre o resultado da primeira.

## 🧪 Evidências
| Configuração | Linha de base | Este artigo | Métrica |
|---|---|---|---|
| Backtracking do CEP, 8 incidentes em 5 apps | Joern e CodeQL recebendo o CEP e o sink verdadeiros: falham em 8 de 8. Pysa: acerta 1 (IPI do MetaGPT) | Origin: CEP e caminho corretos em 8 de 8; duas consultas em cinco incidentes, quatro em três | O analista recupera o CEP e o caminho de referência |
| Acurácia da inferência de região | Não reportada | Precisão de 0.6960 (aider) a 0.8750 (SWE-agent); recall de 0.7068 (aider) a 0.8798 (MetaGPT) | Precisão e recall por função em relação ao gabarito |
| Escopo de inspeção | Plano de variáveis completo (100%) | 6.49% a 35.76% dos nós do plano de variáveis por consulta de região | Nós no resultado da consulta divididos pelo plano de variáveis |
| Esforço de rotulagem pelo desenvolvedor | Não reportado | 2.4% a 8.9% das funções rotuladas (17 a 119 funções por app) | Funções rotuladas como fração das funções da aplicação |
| Rotulagem com relatório do LLM (estudo com humanos) | Rotulagem manual, mesmos participantes | Velocidade +15.4% a +75.0%; acurácia de 88.9% a 100.0% (+8.3 a +50.4 pontos) | Funções rotuladas em 10 minutos; acurácia em relação à referência |
| Custo de execução | Não reportado | Construção do CLDG de 6.38 s a 109.09 s; inferência de região de 0.03 s a 1.97 s; consulta de 5.63 ms a 89.38 ms; pico de memória de 2.51 GB a 7.00 GB | Por aplicação, em uma máquina de 128 GB |

Os resultados mostram que a ferramenta recupera uma resposta conhecida em cada um dos oito incidentes, e cada incidente teve um único candidato a CEP após as consultas. A lista de contribuições também afirma uma redução de 64–94% no escopo de inspeção em relação ao grafo completo de taint. As falhas do Joern e do CodeQL vieram de alvos de chamadas indiretas não resolvidos, taint perdido em construções de linguagem e chamadas de API, e dados armazenados (Tabela 11). Os resultados não mostram que a ferramenta encontra pontos de entrada desconhecidos, pois todos os incidentes tinham resposta conhecida, e o artigo não reporta ablação das nove regras de região. O estudo com humanos cobre apenas a rotulagem, com quatro participantes rotulando cada um um conjunto de 200 funções por 10 minutos.

## ⚠️ Limitações
- Escopo: a abordagem cobre apenas agentes de fluxo de trabalho predefinido, em que o código da aplicação decide o controle de fluxo (C1). Agentes em que o LLM escolhe a próxima função em tempo de execução (C2, como agentes semelhantes ao OpenClaw) e frameworks de biblioteca de agentes estão fora do escopo.
- Despacho de frameworks: a análise estática não consegue resolver alvos de chamadas indiretas induzidas por frameworks, como o despacho de ferramentas do LangChain, então esses caminhos de taint faltam no grafo.
- Laços agentivos: para laços dirigidos por LLM, os autores dizem que a análise estática sozinha não consegue determinar qual ferramenta introduziu os dados maliciosos, exceto em um caso que discutem na Seção 9.3.
- Regras: as regras de região são "práticas, não exaustivas". A precisão de região vai de 0.6960 a 0.8750.
- Rótulos: desenvolvedores ainda precisam rotular funções, e relatórios gerados por LLM ainda precisam de validação humana.
- Ferramental: as lacunas do Joern exigiram correções, e a comparação com a linha de base usou cópias modificadas do código-fonte para testar o comportamento de algumas ferramentas.
- 🔎 Contexto adicional: os resultados de backtracking vêm de um único fluxo de trabalho de analista sobre oito incidentes, e o estudo com quatro pessoas testa apenas a rotulagem; portanto o artigo não mede como analistas diferentes se saem no backtracking com a ferramenta.
- 🔎 Contexto adicional: analistas pulam nós pela cor da região (Seção 9.2). No aider, cerca de 30% dos rótulos previstos estão errados (100 falsos positivos entre 329 previsões na Tabela 6), então uma função mal atribuída pode tirar um ponto de entrada da vista.

## 🏗️ O que isso significa para construir sistemas
Isto é interpretação, não afirmação dos autores. O lugar natural é o runbook de resposta a incidentes: executar a ferramenta offline contra o repositório e os logs de trajetória do agente, depois que a triagem descartou o próprio modelo. O custo é modesto para uma construção única, com construção do CLDG de 6.38 s a 109.09 s e pico de memória de 2.51 GB a 7.00 GB, além de 17 a 119 funções rotuladas por aplicação, que uma equipe pode manter atualizadas por meio de revisão de código. Antes de confiar nela, eu plantaria memória ou conteúdo web envenenados conhecidos em uma cópia de staging, confirmaria que a ferramenta devolve o ponto de entrada plantado e conferiria os rótulos de região nas funções que importam. O conselho dos autores de registrar os argumentos de uma função logo antes da chamada do ponto de entrada é uma regra barata para adotar em qualquer agente que você executa.

## 🔑 Principais conclusões
- Logs de trajetória nomeiam funções do agente, mas não a chamada de código que deixou entrar os dados maliciosos; por isso o backtracking precisa da camada de código.
- O CLDG liga funções com rótulo de região a um grafo de taint em nível de variável, e consultas de região reduzem o grafo inspecionado a 6.49% a 35.76% de seus nós.
- Os desenvolvedores rotulam apenas 2.4% a 8.9% das funções, e um relatório rascunhado por LLM aumentou a velocidade de rotulagem em 15.4% a 75.0% no teste dos autores.
- Em oito incidentes em cinco aplicações, o analista identificou todos os pontos de entrada, enquanto Joern e CodeQL não conseguiram verificá-los mesmo recebendo a resposta.
- A atribuição de região é uma pista, não prova: a precisão vai de 0.6960 a 0.8750 entre as cinco aplicações.
- O escopo são agentes de fluxo de trabalho predefinido; laços dirigidos por LLM e chamadas despachadas por frameworks continuam em aberto.

## 📚 Plano de leitura
### No artigo
- [GPT Researcher](https://gptr.dev) — o agente de pesquisa de código aberto usado como caso motivador.
- [Securing AI Agents with Information-Flow Control](https://arxiv.org/abs/2505.23643) — a abordagem preventiva que o artigo contrasta com o backtracking.
- [Defeating Prompt Injections by Design](https://arxiv.org/abs/2503.18813) — uma defesa em nível de projeto para comparar com a análise pós-incidente.
- [Where LLM Agents Fail and How They can Learn From Failures](http://arxiv.org/abs/2509.25370) — o trabalho sobre logs de trajetória em que os autores se apoiam.
- [Joern](https://joern.io/) — o analisador estático sobre o qual o Origin é construído.
- [Pysa basics](https://pyre-check.org/docs/pysa-basics/) — o outro analisador de taint avaliado.
### Para aprofundar
- Backtracking Intrusions (King and Chen, SOSP 2003) — a origem do backtracking como análise de dependências, que o artigo adapta.
- Not What You've Signed Up For (Greshake et al., 2023) — a fonte da injeção indireta de prompt como classe de ameaça.
- AgentPoison: Red-teaming LLM Agents via Poisoning Memory or Knowledge Bases (Chen et al., NeurIPS 2024) — a classe de ataque de envenenamento de memória usada na avaliação.
- Panorama: Capturing System-Wide Information Flow for Malware Detection and Analysis (Yin et al., CCS 2007) — a referência de rastreamento de taint por trás da definição de CEP.

## 🔗 Conceitos
- [Segurança de IA e aprendizado de máquina adversarial](/pt-br/concepts/security/ai-security.md)
- [Injeção indireta de prompt](/pt-br/concepts/security/indirect-prompt-injection.md)
- [Envenenamento de memória](/pt-br/concepts/security/memory-poisoning.md)
- [Agente de IA](/pt-br/concepts/ai-ml/ai-agent.md)
- [Geração aumentada por recuperação (RAG)](/pt-br/concepts/ai-ml/rag.md)
- [Resposta a incidentes](/pt-br/concepts/security/incident-response.md)
- [Controle de fluxo de informação](/pt-br/concepts/security/information-flow-control.md)
- [Observabilidade (logs, métricas, traces)](/pt-br/concepts/cloud-infra/observability.md)
