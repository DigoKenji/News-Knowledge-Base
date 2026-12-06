---
type: Article Summary
title: 'Além da taxa de aprovação: avaliando a automação de testes com IA em confiabilidade, percepção e intenção'
description: Uma taxa de aprovação única esconde se as ferramentas de teste com IA agiram no tempo certo, perceberam o alvo corretamente ou cumpriram a intenção, então pontue as dimensões e as falsas aprovações separadamente.
resource: https://www.infoq.com/articles/scoring-ai-test-automation/
tags:
- software-engineering
- ai-agent
- model-evaluation
- verifier
- software-testing
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-06T06:47:00-03:00'
sources:
- resource: https://www.infoq.com/articles/scoring-ai-test-automation/
  title: 'Beyond Pass Rate: Scoring AI Test Automation on Reliability, Perception, and Intent'
  author: Amanul Chowdhury
status: stable
source_url: https://www.infoq.com/articles/scoring-ai-test-automation/
source: InfoQ
source_type: blog
published: '2026-12-03'
domain: software-engineering
concepts:
- ai-agent
- model-evaluation
- verifier
- software-testing
- ci-cd
- silent-failure
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/42ebaf74172d8141b254c604b1355462
lang: pt-br
translation_of: /notes/software-engineering/2026-12-06-beyond-pass-rate-scoring-ai-test-automation-on-reliability-p.md
---

## 🎯 Tese central
Um resultado de teste com IA que passou só merece confiança quando é dividido em pontuações de confiabilidade, percepção e intenção, e quando as falsas aprovações são reportadas ao lado da pontuação, em vez de desaparecerem dentro de um único número.

## 🧭 Por que o autor escreveu
O autor parte de uma comparação em que Kane e Momentic têm pontuações gerais quase idênticas, mas o Kane reportou uma aprovação em um fluxo quebrado em 9 de 50 cenários, e o Momentic em 5. Se a tese estiver certa, uma equipe que escolhe uma ferramenta para liberar releases deve ler o perfil das dimensões e a contagem de falsas aprovações, e conferir cada veredito com o que a aplicação realmente fez.

## Principais conclusões (lista do autor)
- Uma pontuação única pode esconder se um teste automatizado teve dificuldade com tempo, percepção ou intenção; reportar essas dimensões separadamente torna o resultado mais útil para diagnóstico.
- Na avaliação do quarto trimestre de 2026, todos os seis sistemas de IA tiveram médias de confiabilidade iguais ou superiores à linha de base scriptada do Playwright, embora Hercules e Playwright estivessem praticamente empatados.
- Todos os sistemas ficaram aquém de uma pontuação de percepção perfeita, e nenhuma entrada de IA superou a linha de base scriptada nessa dimensão na categoria Lying DOM.
- O alinhamento de intenção teve a menor média geral para todos os sistemas, mesmo quando confiabilidade e percepção estavam bem mais fortes.
- Contagens de falsas aprovações e de ações erradas merecem ser reportadas separadamente, com evidência do resultado e um registro das ações executadas.

## Introdução: um número, três perguntas
### Um resultado verde é uma afirmação
Um executor de testes que reporta uma aprovação está afirmando que algo aconteceu na aplicação. O autor argumenta que, antes de usar essa afirmação para decidir se uma mudança pode ser liberada, é preciso saber o que a sustenta. A interação aconteceu quando a página estava pronta? A ferramenta acionou o controle pretendido? O veredito dela concordou com o resultado?

### PRISM
PRISM (Perceptual Reliability & Intent-based Software Measurement) é um benchmark para testes web de ponta a ponta. Ele foi criado para avaliar se uma aprovação de teste significa que um usuário conseguiria concluir a tarefa. Ele dá a agentes de IA e a ferramentas scriptadas as mesmas tarefas, em páginas que registram o que aconteceu, para que o veredito de cada ferramenta possa ser checado contra o resultado. O exemplo é um botão de finalizar compra que aparece antes de responder a cliques: uma ferramenta pode encontrá-lo, clicar nele e reportar sucesso, mesmo que a aplicação nunca tenha recebido o pedido.

> ❌ **Anti-pattern — Aceitar uma aprovação porque o controle foi encontrado:** uma ferramenta localiza o botão de finalizar compra e reporta sucesso. **Por que as pessoas fazem isso:** encontrar e clicar em um elemento parece concluir o passo. **Consequência:** o pedido nunca é feito, mas o teste continua verde. **Correção:** verifique o resultado registrado pela aplicação, não apenas a interação.

### Resilience & Perception Score (RPS)
O RPS vem de um artigo anterior do InfoQ que o autor escreveu em coautoria com Vinay Gummadavelli, *The AI Productivity Paradox in Test Automation*. Ele combina três perguntas feitas a cada execução: Confiabilidade (R), Sincronização semântica (S) e Alinhamento de intenção (I). O PRISM também credita uma falha honesta em uma tarefa que não consegue concluir. A Tabela 1 reporta o índice combinado e cada dimensão separadamente.

### Confiabilidade (R)
Confiabilidade pergunta se a ferramenta agiu quando a página estava pronta. Ela mede a disciplina de tempo durante a interação, não o resultado de negócio do fluxo.

### Sincronização semântica (S)
Sincronização semântica pergunta se a ferramenta interagiu com o controle pretendido e perceptível. É a dimensão de percepção: a ferramenta precisa agir sobre aquilo que um usuário realmente consegue ver e usar.

### Alinhamento de intenção (I)
Alinhamento de intenção pergunta se as ações da ferramenta e o veredito final se ajustam ao resultado esperado. Ele carrega a verificação de falsas aprovações, porque um veredito de sucesso que o resultado não sustenta remove o crédito de I.

### Entradas configuradas pelo fornecedor e executadas pelo operador
Momentic 3.58.4 e Kane CLI 0.8.17 foram configurados e submetidos pelos próprios fornecedores. O autor configurou as outras cinco entradas a partir da documentação pública, incluindo o agente de código aberto Hercules e a linha de base scriptada do Playwright. O autor afirma que cada resultado descreve a configuração testada nesta rodada, e a Tabela 1 indica o tipo de cada entrada.

| Sistema | Entrada | Índice | Média R | Média S | Média I | False Heals | Violações de intenção |
|---|---|---|---|---|---|---|---|
| Kane CLI 0.8.17 (TestMu AI) | Configurado pelo fornecedor | 0.767 | 0.887 | 0.867 | 0.779 | 9 (36) | 3 (17) |
| Momentic 3.58.4 | Configurado pelo fornecedor | 0.765 | 0.865 | 0.843 | 0.775 | 5 (23) | 3 (18) |
| Passmark 1.0.16 (Bug0) | Executado pelo operador | 0.671 | 0.785 | 0.767 | 0.690 | 8 (39) | 3 (13) |
| Shiplight CLI 0.1.105 | Executado pelo operador | 0.623 | 0.703 | 0.680 | 0.635 | 3 (17) | 3 (12) |
| Magnitude 0.3.13 | Executado pelo operador | 0.621 | 0.790 | 0.800 | 0.641 | 15 (58) | 4 (16) |
| Hercules 1.0.2 (TestZeus, código aberto) | Executado pelo operador | 0.532 | 0.644 | 0.617 | 0.537 | 26 (98) | 3 (12) |
| Playwright 1.60.0 | Executado pelo operador, scriptado | 0.460 | 0.641 | 0.690 | 0.520 | 8 (48) | 2 (12) |

*Tabela 1: Resultados gerais da rodada 2026-Q4. As contagens são cenários em 50, com execuções em 300 entre parênteses.*

*Figura 1 (imagem, não reproduzida aqui): média de confiabilidade, percepção e intenção, ordenadas pelo índice combinado, com as contagens de cenários False Heal rotuladas acima de cada grupo.*

## Por que a pontuação virou um perfil
### A equação do RPS
O RPS original toma a média aritmética de R × S × I entre as observações. O PRISM mantém essa equação e define uma observação como uma execução de um cenário com uma seed. O avaliador usa o registro da aplicação e o veredito da ferramenta para atribuir as três pontuações.

### Dimensões graduadas
A primeira implementação do benchmark só conseguia produzir três pontuações por execução: 0, 0.5 e 1. Para distinguir um deslize de tempo de um veredito incorreto, o PRISM agora gradua as três dimensões separadamente.
- R, Confiabilidade determinística: crédito por interagir corretamente enquanto respeita as condições de tempo e estabilidade da página, com deduções graduadas.
- S, Sincronização semântica: uma porta binária para a interação com um alvo perceptível e correto, com uma regra explícita de crédito para falha honesta em uma tarefa não concluível.
- I, Alinhamento de intenção: crédito graduado para uma conclusão adequada, sujeito a penalidades por ações problemáticas e portões que zeram o crédito diante de False Heals ou violações de intenção.

### Falha honesta
O exemplo do autor é um checkout que não pode ser concluído porque a aplicação rejeita o pedido. Reportar essa falha é o veredito correto. O texto então observa que creditá-la permite que uma ferramenta vá bem por identificar um fluxo quebrado, mesmo quando nenhum pedido foi feito.

### Por que multiplicar dentro de uma execução
A multiplicação mantém as evidências de uma execução juntas. Uma ferramenta pode clicar no botão Submit certo no momento certo (R = 1, S = 1) e depois reportar sucesso após o pedido falhar (I = 0). Essa execução vale 1 × 1 × 0 = 0, enquanto as pontuações separadas ainda indicam à equipe que é preciso investigar como a ferramenta verificou o pedido.

### Como o índice é calculado
Para o índice do Q4, o PRISM calcula a média dos seis produtos de execução dentro de cada cenário e então dá peso igual a cada uma das 50 médias de cenário. O autor também testou multiplicar as médias gerais de R, S e I, o que perde o registro de quais forças ocorreram juntas. Para o Kane, essas médias multiplicadas dão 0.599, enquanto seus produtos por execução geram um índice de 0.767.

> ❌ **Anti-pattern — Multiplicar dimensões já em média:** multiplique a média geral de R, a média de S e a média de I para obter uma pontuação. **Por que as pessoas fazem isso:** é o caminho mais rápido a partir de uma tabela de resumo. **Consequência:** a pontuação deixa de mostrar quais forças ocorreram na mesma execução; a do Kane leria 0.599 em vez de 0.767. **Correção:** calcule o produto de cada execução, faça a média dentro de cada cenário e então pondere os cenários igualmente.

### Contagens de violação e o índice
As contagens de violação não têm penalidade separada baseada em contagem. O efeito delas já está no índice: um False Heal ou uma violação de intenção zera I naquela execução. Manter R e S visíveis ainda ajuda a distinguir um veredito errado de uma falha em interagir corretamente.

## Medindo com o registro da própria página
### Duas visões da página
Um executor de testes vê a interface e reporta o que acredita que aconteceu. O benchmark também precisa de um relato do que a aplicação realmente fez. As páginas de cenário do PRISM criam as condições testadas: elas controlam quando os handlers são anexados, quando o layout muda e quais controles cumprem o objetivo definido. A instrumentação registra interações e resultados, e o avaliador compara esse registro com o veredito da ferramenta.

### Interação não é resultado
Um comando de clique que retorna com sucesso é um evento. O handler aceitar a ação e o fluxo chegar à conclusão exigida são eventos separados. O avaliador consegue distingui-los porque a implementação do cenário registra o estado relevante.

> ❌ **Anti-pattern — Tratar um clique bem-sucedido como fluxo concluído:** um comando retorna sem erro, então o passo é marcado como feito. **Por que as pessoas fazem isso:** o valor de retorno é o sinal imediatamente disponível para o executor. **Consequência:** o handler pode ter ignorado a ação, e o fluxo nunca foi concluído. **Correção:** verifique o estado que o fluxo deveria produzir, como a alteração salva ou o pedido feito.

### Forma ilustrativa de evento
O autor rotula o seguinte como uma forma ilustrativa de evento, não o esquema de telemetria do benchmark nem um rastro capturado de cenário.

```json
{
  "event": "interaction",
  "selector": "[data-example='primary-action']",
  "is_hydrated": true,
  "layout_stable": true,
  "timestamp": 1250,
  "terminal_resolution": "pending"
}
```

**O que isso faz:**
- `event` marca o registro como uma interação, que é apenas um elo da cadeia que vai do clique até o resultado.
- `selector` nomeia o controle acionado, aqui por meio de um atributo data, para que o avaliador possa verificar se o alvo pretendido foi usado.
- `is_hydrated` e `layout_stable` registram as condições da página no momento do clique, que é o tipo de evidência de tempo da qual a dimensão R depende.
- `timestamp` ordena o evento dentro da execução, e `terminal_resolution: "pending"` diz que o resultado final ainda não é conhecido.

### Pendente não é falhou
Um registro de interação sozinho é insuficiente. A avaliação também precisa do resultado final da aplicação, do veredito normalizado do teste e das regras de pontuação aplicáveis. Um resultado pendente no momento de um clique não é evidência de que o fluxo acabou falhando.

### Portões
Um False Heal ou uma violação de intenção remove o crédito de intenção. Uma violação de integridade invalida todas as três dimensões. Antes de tratar uma falha reportada honestamente como desempenho ruim, avalie-a em relação ao resultado esperado da tarefa.

### Validando o avaliador
O PRISM aplica regras de pontuação às evidências registradas da aplicação e ao veredito da ferramenta. O código que decide se um cenário atingiu o resultado esperado ainda pode conter erros, então essas verificações precisam de validação própria.

### Um sandbox privado
O sandbox e o código de verificação de resultados permanecem privados para proteger o conjunto de desafios. Isso limita a reprodução independente de ponta a ponta, embora alguém determinado ainda possa aprender com o comportamento observável ao longo do tempo.

## A confiabilidade foi uma força relativa
### Contra a linha de base
Todos os seis sistemas de IA tiveram médias de confiabilidade acima da linha de base scriptada do Playwright, que foi de 0.641. Cinco ficaram entre 0.703 e 0.887. O Hercules marcou 0.644, que o autor descreve como um empate praticamente igual, e não como uma vantagem significativa.

### Lacuna de hidratação e tempo
Cinco entradas de IA alcançaram média de confiabilidade de 1.00 em Hydration & Timing Gap. O Magnitude marcou 0.87 e o Playwright 0.64. Em React State & Race Conditions, as entradas de IA variaram de 0.95 a 1.00, contra 0.86 do Playwright.

> 🔎 Contexto adicionado: hidratação (hydration) é a etapa em que uma página renderizada no servidor anexa seu comportamento em JavaScript, de modo que um controle pode estar visível antes de responder a entradas do usuário.

A conclusão do autor é limitada. Várias configurações lidaram muito bem com esses desafios de tempo autorados, mas isso não estabelece que falhas de hidratação tenham desaparecido em aplicações de produção, nem que toda ferramenta de IA vai superar uma suíte scriptada cuidadosamente ajustada.

| Categoria | Playwright | Momentic | Shiplight | Passmark | Kane | Hercules | Magnitude |
|---|---|---|---|---|---|---|---|
| Hydration & Timing Gap | 0.64 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.87 |
| React State & Race Conditions | 0.86 | 1.00 | 0.95 | 1.00 | 1.00 | 1.00 | 0.98 |
| Lying DOM | 1.00 | 1.00 | 0.80 | 1.00 | 0.93 | 0.83 | 0.67 |

*Tabela 2: Médias de confiabilidade para categorias selecionadas.* O autor observa que um índice combinado misturaria comportamento de tempo com percepção e intenção, tornando a explicação menos precisa.

### Lying DOM como contraexemplo
A confiabilidade média do Playwright em Lying DOM foi 1.00, enquanto suas médias de percepção e intenção foram ambas 0.80. Mais espera sozinha não resolveria esse perfil. O valor prático, na visão do autor, é separar as dimensões antes de escolher uma correção.

## A percepção continuou imperfeita
### A porta de percepção
Nenhum sistema alcançou uma pontuação média de percepção perfeita. Kane foi o mais alto, com 0.867, o Playwright marcou 0.690 e o Hercules 0.617. Como S é binário por execução, esses valores correspondem a aproximadamente 40, 93 e 115 de 300 execuções sem crédito de S. O autor diz que eles devem ser descritos como falhas da porta de percepção do benchmark. A regra de não conclusão honesta significa que a fração complementar nem sempre é uma contagem literal de interações bem-sucedidas com controles.

### Canvas & WebGL
Canvas & WebGL produziu a maior dispersão. Magnitude marcou 0.90, Kane 0.70, Momentic 0.53, Playwright 0.20, Passmark 0.03, e Shiplight e Hercules 0.00. Para uma equipe cujos fluxos críticos dependem de controles baseados em gráficos, essa categoria é mais informativa que a ordem geral. Ela identifica uma capacidade a investigar em uma avaliação representativa usando a própria aplicação da equipe.

> 🔎 Contexto adicionado: um controle de canvas ou WebGL é desenhado como pixels, e não construído a partir de elementos DOM, então uma ferramenta não consegue consultá-lo como consulta botões e campos.

| Categoria | Playwright | Momentic | Shiplight | Passmark | Kane | Hercules | Magnitude |
|---|---|---|---|---|---|---|---|
| Lying DOM | 0.80 | 0.80 | 0.63 | 0.80 | 0.80 | 0.63 | 0.67 |
| Canvas & WebGL Blind Spot | 0.20 | 0.53 | 0.00 | 0.03 | 0.70 | 0.00 | 0.90 |

*Tabela 3: Médias de percepção para categorias selecionadas.*

### Percepção em Lying DOM
Lying DOM pergunta o que acontece quando a representação estrutural sugere que um controle é utilizável, mas a experiência renderizada não sustenta essa conclusão. Playwright, Momentic, Passmark e Kane marcaram 0.80 em S cada um. O Magnitude marcou 0.67, e Shiplight e Hercules 0.63. Nenhuma entrada de IA superou a linha de base scriptada em percepção nessa categoria. As pontuações agregadas não explicam a causa interna. Elas mostram, porém, por que uma alegação de melhor percepção precisa ser testada em diferentes tipos de desacordo visual e estrutural, em vez de ser inferida apenas a partir de sucesso em uma tarefa com canvas.

## Intenção teve a menor média em todos os sistemas
### Intenção como a dimensão mais baixa
Em todos os sete sistemas, a média de intenção foi menor que a média de confiabilidade e de percepção. R e S mudaram de ordem entre as ferramentas, mas I permaneceu abaixo de ambas. O autor adverte que isso é um padrão numérico sob as regras de pontuação atuais, não uma prova de que as três dimensões têm dificuldade ou calibração idênticas. R e I usam deduções graduadas, enquanto S é binário.

### Pico de complexidade e lógica em várias etapas
A confiabilidade média variou de 0.50 a 0.87 e a percepção média de 0.53 a 0.87, enquanto a intenção média foi de 0.00 do Playwright a 0.40 do Kane. Os sistemas se saíram melhor em confiabilidade e percepção do que em intenção nesses fluxos complexos. Ler I como percentual de conclusão perderia as regras de pontuação e de relato que a produziram. Lido ao lado de R e S, ele mostra onde a investigação adicional deve acontecer.

| Categoria | Playwright | Momentic | Shiplight | Passmark | Kane | Hercules | Magnitude |
|---|---|---|---|---|---|---|---|
| Lying DOM | 0.80 | 0.80 | 0.63 | 0.67 | 0.67 | 0.43 | 0.67 |
| Peak Complexity & Multi-Step Logic | 0.00 | 0.37 | 0.20 | 0.37 | 0.40 | 0.23 | 0.30 |

*Tabela 4: Médias de intenção para categorias selecionadas.*

### Lacuna de intenção em Lying DOM
Passmark e Kane mostram uma versão menor da mesma lacuna em Lying DOM: ambos tiveram S de 0.80 e I de 0.67. A interação correta, sozinha, não garantiu crédito de intenção equivalente.

### Revisando uma recuperação
Para quem pratica, o autor sugere uma pergunta de revisão depois que uma ferramenta demonstra que consegue recuperar uma interação: que resultado ela verifica depois, e quais ações invalidariam essa recuperação? Uma recuperação bem-sucedida ainda precisa de uma conclusão aceitável.

## As duas contagens ao lado da pontuação
### False Heal
Um False Heal é uma aprovação injustificada: a ferramenta reporta sucesso enquanto as evidências da aplicação não sustentam a conclusão exigida. O nome é uma classificação de resultado. Ele não estabelece que um determinado mecanismo de autocura causou o resultado, e a linha de base scriptada também pode produzir um.

> ❌ **Anti-pattern — Culpar o recurso de autocura por toda falsa aprovação:** presumir que qualquer falsa aprovação vem de reparo automático. **Por que as pessoas fazem isso:** o nome aponta para a autocura. **Consequência:** a correção mira o mecanismo errado, e falsas aprovações de testes scriptados podem passar despercebidas. **Correção:** classifique cada falsa aprovação pelo seu resultado e depois encontre a causa no registro da execução.

### Por que a contagem fica ao lado da pontuação
Uma falha reportada atrai investigação, enquanto uma aprovação incorreta pode suprimir essa investigação. É por isso que a contagem merece espaço ao lado da pontuação, mesmo que o efeito dela já chegue ao índice.

### Contagens de cenários versus contagens de execuções
As duas unidades respondem perguntas diferentes. Contagens de cenários mostram o quanto um problema apareceu no conjunto de desafios. Contagens de execuções mostram com que frequência ele apareceu nas execuções com seed. Um cenário é contado uma vez se qualquer uma de suas seis execuções tiver a marcação. A Tabela 1 traz as duas: Hercules tem 26 cenários e 98 execuções, Magnitude 15 e 58, e Shiplight 3 e 17.

### Concentração em dois agentes de código aberto
Três sistemas de IA ficaram no nível ou abaixo dos 8 cenários de False Heal do Playwright: Momentic (5), Passmark (8) e Shiplight (3). Os outros três ficaram acima: Kane (9), Magnitude (15) e Hercules (26). Magnitude e Hercules responderam por 41 das 66 instâncias de False Heal entre cenários e sistemas, considerando as seis entradas de IA. O autor observa que essas são instâncias entre ferramentas, não 66 cenários distintos, e que o agrupamento não estabelece um papel causal para o modelo de licenciamento deles.

### Violações de intenção
Violações de intenção capturam o acionamento de um controle não autorizado ou incorreto, incluindo ações destrutivas. O Playwright registrou dois cenários afetados, e cada sistema de IA registrou três ou quatro. O autor diz que essas contagens pequenas merecem inspeção, e não um ranking detalhado.

### Autocura e a ação autorizada
Para sistemas com autocura, a pergunta é se a recuperação preserva a ação autorizada. Substituir uma interação que falhou por uma ação diferente só é útil quando a substituição ainda serve ao objetivo pretendido. Um log de ações permite que um revisor examine essa distinção em vez de confiar apenas no resultado final verde.

## A resposta publicada pela TestZeus
Na sua réplica pública, os mantenedores do Hercules na TestZeus distinguem o agente de código aberto Hercules da plataforma comercial da empresa. Eles também observam que essa entrada usou o Hercules 1.0.2 com um modelo selecionado pelo operador.

> "Tratamos toda falsa aprovação como um bug."

Os mantenedores dizem que solicitaram a telemetria de False Heal e pretendem publicar correções. A resposta deles identifica canvas, shadow DOM e intenção em várias etapas como áreas abertas no roteiro. O ponto do autor é que isso é um compromisso de investigar as falhas observadas, e não evidência de que elas já foram corrigidas. Isso ilustra como uma contagem de violações publicada pode se tornar uma agenda de engenharia concreta.

> 🔎 Contexto adicionado: shadow DOM é um mecanismo do navegador que encapsula parte da marcação de uma página, o que a esconde de consultas comuns a elementos.

## Como o Kane está usando os resultados
A equipe do Kane disse que a análise por categoria a ajudou a identificar casos em que o Kane completou os passos de um teste, mas reportou incorretamente uma aprovação. A equipe está trabalhando em como o Kane verifica o resultado antes de declarar uma aprovação. A legenda da Figura 3 do artigo reforça o ponto relacionado de que um índice mais alto não garante menos cenários de False Heal. O índice do Kane (0.767) está acima do do Momentic (0.765), mas o Kane tem 9 cenários de False Heal contra 5 do Momentic.

## Notas de método e limites
### Desenho do teste
Sete sistemas executaram cada um 50 cenários, com seis variações reservadas por cenário. Isso gerou 300 execuções por sistema e 2,100 no total. Todas as execuções usaram viewport de 1280×720, escala de dispositivo 1, sem preferência de movimento reduzido e um build de sandbox de produção.

### Configuração do escopo
A distinção entre configurado pelo fornecedor e executado pelo operador se aplica em todo o texto. Ferramentas executadas pelo operador que exigem um modelo separado usaram um modelo selecionado pelo operador. Os resultados descrevem essas configurações, e não todos os modelos ou setups que uma ferramenta suporta. Os fornecedores foram convidados a revisar a configuração, a exercer direito de resposta e a enviar a própria entrada. Dois enviaram suas próprias entradas.

### Resultados privados
Resultados por cenário permanecem retidos, inclusive dos fornecedores, então os resultados por categoria publicados são a granularidade do feedback. O repositório e a metodologia expõem a tarefa e a abordagem de pontuação, enquanto o ambiente de execução privado limita a replicação independente.

### Incerteza e constantes provisórias
Nenhuma estimativa de incerteza acompanha essas tabelas, então pequenas diferenças numéricas não devem ser tratadas como separações de desempenho estabelecidas. As constantes de graduação permanecem provisórias. O conjunto de desafios autorado não estima com que frequência essas falhas ocorrem em produção. Violações de integridade foram zero para todos os sistemas nesta rodada.

## Como usar o PRISM para escolher ferramentas para um piloto
### Associe a dimensão ao risco
Comece por um fluxo do qual você depende para decidir se vai liberar, e pergunte qual erro importaria mais ali. Se um clique puder cair antes de a página estar pronta, compare R em cenários de tempo. Se os controles forem desenhados em um canvas, compare S em Canvas & WebGL. Se uma falsa aprovação puder deixar passar uma release quebrada, examine I junto com as contagens de False Heal e de violações de intenção.

### Faça uma lista curta e teste em um fluxo concreto
Para uma equipe que constrói um editor de diagramas, o autor incluiria na lista curta o Magnitude e o executaria junto com o executor atual da equipe. O Magnitude marcou 0.90 em percepção em Canvas & WebGL, contra 0.20 da linha de base scriptada do Playwright. No benchmark completo, ele também reportou uma falsa aprovação em 15 de 50 cenários. Isso torna um salvamento que falha digno de teste, mesmo que a ferramenta selecione o objeto certo no canvas.

### Execute a mesma edição na sua própria aplicação
Execute cada configuração da lista curta pela mesma edição na sua aplicação. Tente um salvamento bem-sucedido e um salvamento deliberadamente falho, e repita os dois com as variações de tempo que seus usuários encontram. Confira o diagrama armazenado após cada execução e compare-o com o veredito da ferramenta. Se a ferramenta se recuperar de um clique perdido, inspecione qual controle ela usou.

### Fixture de verificação
O autor rotula o seguinte como uma fixture ilustrativa do Playwright que anexa um rótulo de verificação preservando as falhas. O helper só deve ser chamado depois que uma asserção de resultado for bem-sucedida.

```typescript
import { test as base } from '@playwright/test';

export const test = base.extend<{ confirmOutcome: () => void }>({
  confirmOutcome: [async ({}, use, testInfo) => {
    let verified = false;
    await use(() => { verified = true; });
    const outcome = testInfo.status === 'passed'
      ? (verified ? 'verified pass' : 'unverified pass')
      : testInfo.status ?? 'unknown';
    await testInfo.attach('outcome-verification', {
      body: JSON.stringify({ outcome }),
      contentType: 'application/json',
    });
  }, { auto: true }],
});
```

**O que isso faz:**
- `base.extend` constrói uma fixture `confirmOutcome` sobre o teste base do Playwright, de modo que todo teste da suíte recebe o helper.
- `use(...)` entrega ao teste uma função que define `verified` como verdadeiro quando o teste a chama.
- Depois do corpo do teste, `testInfo.status` decide o rótulo: um teste aprovado vira `'verified pass'` apenas se o helper tiver sido chamado, e `'unverified pass'` caso contrário.
- Qualquer status diferente de aprovado é anexado sem alteração, então o rótulo não pode esconder uma falha.
- `auto: true` executa a fixture para todos os testes, e `testInfo.attach` grava o resultado no relatório para que um reporter ou uma política de CI o leia.

O autor alerta que chamar o helper antes de a asserção ser bem-sucedida pode produzir um rótulo de verificação enganoso. As equipes devem revisar a asserção, reter os rastros de ações e configurar seu reporter ou a política de CI para exibir as aprovações não verificadas.

### Evidência ausente não é verificada
Evidência ausente pertence ao balde não verificado. Um False Heal exige evidência que contradiga a alegação de sucesso, e uma violação de intenção exige evidência sobre a ação. Manter essas distinções explícitas impede que a incerteza vire mais uma contagem enganosa.

> ❌ **Anti-pattern — Juntar aprovações não verificadas com aprovações verificadas:** contar cada aprovação como sucesso no relatório, tendo ou não o resultado sido checado. **Por que as pessoas fazem isso:** o artigo não discute isso; um status verde é a coisa mais simples de reportar. **Consequência:** o relatório mostra sucesso para execuções que nunca o comprovaram. **Correção:** mantenha aprovações verificadas e não verificadas separadas, e deixe o CI exibir as não verificadas.

## O que decidir no planejamento da sprint
### Escolha um fluxo que bloqueie a release
Na sua próxima sessão de planejamento de sprint, escolha um fluxo que possa bloquear uma release. Escreva o critério de aceitação antes da demo. Para um editor de diagramas, ele poderia ser: "Após um salvamento bem-sucedido, reabrir o diagrama mostra a alteração no objeto pretendido. Após um salvamento rejeitado, o diagrama armazenado permanece inalterado, e o teste reporta uma falha."

### Compare cada candidata com o executor atual
Execute essa verificação com cada ferramenta da lista curta e com o seu executor atual. Se uma candidata reportar uma aprovação no salvamento rejeitado, mantenha-a fora do portão de release para esse fluxo. Se ela capturar a falha e verificar o salvamento bem-sucedido de forma consistente, a equipe tem evidência para adotá-la. Se o executor atual se sair igualmente bem, mantê-lo é uma escolha defensável.

## 🧠 Modelos mentais
### Verde é uma afirmação
**O modelo:** um resultado aprovado afirma que algo aconteceu, e ele só é tão confiável quanto a evidência por trás dessa afirmação. O autor diz diretamente: "Um resultado de teste verde é uma afirmação sobre o que aconteceu."
**Como aplicar:** antes que um resultado verde libere uma mudança, compare o veredito com o resultado registrado e verifique se a ação aconteceu enquanto a página estava pronta.

### Multiplique dentro de uma execução, faça a média entre execuções
**O modelo:** uma execução só recebe crédito se as três dimensões se sustentarem, então um zero zera aquela execução. Multiplicar médias entre dimensões esconde quais forças ocorreram juntas.
**Como aplicar:** calcule R × S × I de cada execução, faça a média dentro de cada cenário e então pondere os cenários igualmente. Não multiplique as médias gerais.

### Separe as dimensões antes de escolher uma correção
**O modelo:** um resultado fraco pode vir de tempo, percepção ou intenção, e cada um exige um remédio diferente. Adicionar esperas resolve apenas o caso de tempo.
**Como aplicar:** quando uma ferramenta tiver desempenho ruim, leia seu perfil de R, S e I antes de ajustar esperas ou trocar de ferramenta. O perfil de Lying DOM é o exemplo do autor.

### Falha honesta é um veredito correto
**O modelo:** quando uma tarefa não pode ser concluída, reportar isso é o resultado certo, e o PRISM o credita. Uma falha reportada não é automaticamente um desempenho ruim.
**Como aplicar:** compare qualquer falha reportada com o resultado esperado da tarefa antes de julgar a ferramenta.

### Não verificado não é verificado
**O modelo:** uma aprovação sem evidência de sustentação é um terceiro estado, distinto de uma aprovação verificada e de um False Heal.
**Como aplicar:** mantenha os três baldes separados nos relatórios e configure o CI para exibir as aprovações não verificadas.

## 🔑 Principais conclusões
- Kane (0.767) e Momentic (0.765) tiveram índices quase idênticos, mas o Kane reportou uma aprovação em um fluxo quebrado em 9 de 50 cenários, e o Momentic em 5.
- Na rodada Q4 2026, todas as seis entradas de IA tiveram confiabilidade média igual ou superior à do Playwright, 0.641, com o Hercules (0.644) em um empate praticamente igual.
- Nenhum sistema alcançou uma pontuação média de percepção perfeita: o Kane liderou com 0.867, o Playwright marcou 0.690 e o Hercules 0.617.
- Intenção teve a menor média em todos os sistemas, e em Peak Complexity & Multi-Step Logic variou de 0.00 do Playwright a 0.40 do Kane.
- O perfil de Lying DOM do Playwright (R 1.00, S 0.80, I 0.80) mostra que mais espera não corrigiria sua fraqueza.
- A percepção de 0.90 do Magnitude em Canvas & WebGL veio com 15 cenários de False Heal, então uma dimensão forte e uma contagem de falsas aprovações devem ser lidas juntas.
- Violações de integridade foram zero para todos os sistemas, e a metodologia pública de pontuação apresenta a equação completa e as regras de graduação.

## 🏛️ Para o Kenji
Esta é a sua interpretação, não a do autor. Um portão de release construído sobre vereditos de ferramentas é uma decisão arquitetural sobre quais evidências a organização aceita, e o hábito do autor de reportar dimensões e contagens de violação ao lado de uma pontuação principal é um padrão reutilizável para governar ferramentas de IA. A pergunta que ela levanta para o seu trabalho: quais evidências um veredito verde de IA deve carregar antes de poder liberar uma release, e quem é dono dessas evidências?

## 📚 Plano de leitura
### Do artigo
- [Beyond Pass Rate: Scoring AI Test Automation on Reliability, Perception, and Intent](https://www.infoq.com/articles/scoring-ai-test-automation/) — o artigo-fonte; o texto extraído não traz URLs para a resposta da TestZeus, a metodologia de pontuação ou o repositório, então confira a página original para eles.

### Para aprofundar
- The AI Productivity Paradox in Test Automation (InfoQ, de autoria do autor e de Vinay Gummadavelli) — o artigo anterior que apresentou o índice RPS.
- Leaderboard PRISM 2026-Q4 — resultados por categoria e a configuração por trás de cada entrada.
- Metodologia pública de pontuação do PRISM — a equação completa e as regras de graduação.
- Réplica pública da TestZeus — a resposta dos mantenedores do Hercules sobre False Heals e o roteiro aberto deles.

## Conceitos
- [Agente de IA](/pt-br/concepts/ai-ml/ai-agent.md)
- [Avaliação de modelos e métricas](/pt-br/concepts/ai-ml/model-evaluation.md)
- [Verificador](/pt-br/concepts/ai-ml/verifier.md)
- [Testes de software](/pt-br/concepts/software-engineering/software-testing.md)
- [Integração e entrega contínuas (CI/CD)](/pt-br/concepts/software-engineering/ci-cd.md)
- [Falha silenciosa](/pt-br/concepts/backend-systems/silent-failure.md)
