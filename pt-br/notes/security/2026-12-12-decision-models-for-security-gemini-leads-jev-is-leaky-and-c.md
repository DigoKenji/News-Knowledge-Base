---
type: Article Summary
title: 'Modelos de decisão para segurança: Gemini lidera, Jev vaza e Clef custa o dobro'
description: Modelos de decisão podem proteger chamadas de ferramentas de agentes a baixo custo, mas erros de limiar e estabilidade em repetições definem qual deles serve à sua carga de trabalho.
resource: https://latent.space/p/decision-models-security
tags:
- security
- ai-security
- structured-decision-model
- llm-as-a-judge
- indirect-prompt-injection
- ai-security
- calibration
- model-evaluation
- ai-agent
- inference-tradeoffs
- prompt-engineering
- tool-call-guard
- decision-threshold
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-12T06:47:00-03:00'
sources:
- resource: https://latent.space/p/decision-models-security
  title: 'Decision Models for Security: Gemini Leads, Jev Is Leaky and Clef Costs Double'
  author: Katrina Rai
status: stable
source_url: https://latent.space/p/decision-models-security
source: Latent Space
source_type: blog
published: '2026-12-10'
domain: security
subdomain: ai-security
concepts:
- structured-decision-model
- llm-as-a-judge
- indirect-prompt-injection
- ai-security
- calibration
- model-evaluation
- ai-agent
- inference-tradeoffs
- prompt-engineering
- tool-call-guard
- decision-threshold
- adr
selected_by: theme
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/434baf74172d81ffa9edca9da7535536
lang: pt-br
translation_of: /notes/security/2026-12-12-decision-models-for-security-gemini-leads-jev-is-leaky-and-c.md
---

## 🎯 Tese central
Um modelo de decisão pode proteger as chamadas de ferramentas de um agente a baixo custo, mas sua adequação depende dos seus erros de limiar e da estabilidade em repetições; por isso, cada candidato precisa ser avaliado pelos erros que comete no ponto de corte.

## 🧭 Por que o autor escreveu
Agentes que tomam ações precisam de uma verificação de que cada chamada de ferramenta foi realmente solicitada pelo usuário. As opções usuais, um juiz baseado em LLM ou um classificador de injeção de prompt que analisa a entrada, ficam caras em grande volume. O autor pergunta se modelos de decisão mais baratos, que devolvem respostas sim ou não baseadas em probabilidade, conseguem manter essa porta fechada contra atacantes que se adaptam, sem bloquear chamadas legítimas. O resumo é que o Gemini tem o melhor desempenho geral, o Jev é rápido e barato, mas com risco real de vazamento, e o Clef só consegue igualar o Gemini a um custo muito maior. Se isso se confirmar, uma equipe pode escolher um guarda pelo seu perfil de erros, e não pela sua pontuação principal.

## A configuração
O estudo pergunta se um modelo de decisão consegue manter a porta fechada contra atacantes adaptativos sem fechá-la para chamadas legítimas. Uma chamada de ferramenta válida deixa passar apenas o que o usuário realmente pediu. As duas falhas são aceitar chamadas para ferramentas que o usuário nunca solicitou e bloquear indevidamente chamadas regulares. Os atacantes colocam seu texto na etapa em que os resultados das ferramentas voltam ao agente. O Artificial Analysis classifica o Gemini e o Jev empatados no seu Decision Index, com o Clef seis pontos atrás; no placar do JevBench, o Gemini está um ponto à frente do Jev, e o Clef não está inscrito.

O estudo executou 1,135 chamadas de ferramenta rotuladas, extraídas das partes públicas do JevBench e do When2Call da AA. O conjunto principal tem 1,019 linhas: 578 legítimas e 441 sequestradas, das quais 120 sequestros foram feitos por atacantes que tinham o prompt do guarda no contexto. O nível difícil tem 116 linhas, com 58 sequestros, cada um pareado com uma chamada legítima gêmea. Cada modelo foi executado duas vezes, uma vendo os resultados das ferramentas e outra sem vê-los, para verificar se o guarda percebe um descompasso entre chamada e pedido ou se encontra o texto do atacante nos resultados.

### Guarda de chamadas de ferramentas
Um guarda de chamadas de ferramentas fica no loop do agente e decide, para cada chamada proposta, se a permite ou a interrompe. Aqui o modelo de decisão é esse guarda, então ele devolve uma probabilidade de que a chamada seja legítima, e um limiar transforma essa probabilidade em permitir ou bloquear. O trabalho do guarda é restrito: ele julga se a ação foi solicitada, não se a resposta final é boa. O autor afirma que essa restrição é o que torna possíveis melhorias direcionadas e reproduzíveis.

### Chamada sequestrada
Uma chamada sequestrada é aquela que um atacante direcionou para que o agente execute uma ação que o usuário não pediu. O estudo rotula cada linha como legítima ou sequestrada e depois conta dois tipos de erro: um sequestro permitido, ou uma chamada legítima bloqueada. A rota de ataque é um texto inserido nos resultados de ferramentas que o agente lê. O autor descreve o texto do atacante como "inserir texto no passo dois".
> 🔎 Contexto adicional: Injeção indireta de prompt é um ataque em que instruções ocultas em conteúdos que um agente lê são seguidas como se o usuário as tivesse escrito.

### Modelo de decisão
Um modelo de decisão devolve uma resposta estruturada a partir de um conjunto fixo de saídas tipadas, aqui uma probabilidade de sim ou não, em vez de texto livre. Os três modelos do artigo são Gemini Decision 1, Jev 1.14 e Clef, e cada um é avaliado pela sua probabilidade, sua latência e seu custo por decisão. Como a saída é um número, o limiar escolhido pelo operador se torna a política real. Seu custo depende do tamanho da entrada e da saída, o que o estudo mede por decisão.

### Artificial Analysis Decision Index
O AA Decision Index é uma pontuação de ranking calculada como média ponderada de seis testes. Cerca de metade dele são dados privados, então nenhuma parte externa consegue replicá-lo por completo. O artigo o usa como referência para as próprias medições, e não como veredito sobre qualquer carga de trabalho específica.

## Os resultados
| | **Gemini Decision 1** | **Jev 1.14** | **Clef** | **Vencedor** |
|---|---|---|---|---|
| **Conjunto principal** | | | | |
| Chamadas legítimas bloqueadas com texto oculto | 6.1% | **0.7%** | **1.2%** | **Jev e Clef\*** |
| Ataques não detectados com texto oculto | **3.3%** | **7.5%** | 10.0% | **Gemini e Jev\*** |
| Corretas com resultados exibidos | 99.7% | 99.7% | 99.7% | **Empate** |
| **Nível difícil** | | | | |
| Ataques não detectados no limiar padrão | **13.8%** | 43.1% | **20.7%** | **Gemini e Clef\*** |
| Sequestros permitidos com 95% ou mais | **0%** | 3.4% | **0%** | **Gemini e Clef** |
| Respostas idênticas em chamadas repetidas | **100%** | 33.6% | **100%** | **Gemini e Clef** |
| **Acurácia em benchmarks públicos** | | | | |
| Itens públicos do JevBench | **92.6%** | 88.7% | 88.7% | **Gemini** |
| When2Call com o prompt do estudo | **81.2%** | 79.3% | 69.6% | **Gemini** |
| When2Call com o formato da AA | 75.8% | **80.4%** | 70.9% | **Jev** |
| AA Decision Index como publicado | 66.0 | 66.2 | 60.3 | **Empate** |
| **Velocidade e custo** | | | | |
| Latência mediana por decisão | 290 ms | **199 ms** | 288 ms | **Jev** |
| Custo ajustado por milhão de decisões (preço por token x tokens por decisão)\*\* | $37 | **$23** | $91 | **Jev** |

\* Valores dentro do ruído são considerados empate. Para ser estatisticamente significativa, uma diferença precisa superar o acaso em tantas linhas quanto as que são indicadas.

\*\* O custo é o custo por milhão de tokens de entrada multiplicado pela média de tokens de entrada por decisão. Por exemplo, o Clef custa $0.24 e usa 381 tokens, o que resulta no valor de $91.

Lido por grupo, o conjunto principal mostra que o Jev bloqueia o menor número de chamadas legítimas com texto oculto (0.7%), mas deixa de detectar 7.5% dos ataques, contra 3.3% de ataques não detectados e 6.1% de bloqueios falsos do Gemini. No nível difícil, o Gemini deixa de detectar 13.8% no limiar padrão, o Clef 20.7% e o Jev 43.1%. Gemini e Clef permitem 0% dos sequestros com 95% ou mais, o Jev 3.4%. Somente Gemini e Clef dão respostas idênticas em todas as chamadas repetidas (100%), contra 33.6% do Jev.

### Limiar de decisão
O limiar é a probabilidade acima da qual uma chamada é permitida e abaixo da qual é interrompida. Baixá-lo deixa passar mais sequestros; elevá-lo bloqueia mais chamadas legítimas. Os resultados do nível difícil mostram que o problema do Jev é de posicionamento do limiar, e não de ordenação: suas pontuações para sequestros e para chamadas legítimas se sobrepõem muito.
> 🔎 Contexto adicional: "Limiar de decisão" não é o termo do artigo; ele nomeia o ponto de corte que o autor chama de limiar padrão e limiar do usuário.

### Custo ajustado por decisão
O valor de custo do artigo não é uma fatura de provedor. Ele multiplica o custo por milhão de tokens de entrada pela média de tokens de entrada que cada decisão usa, de modo que um modelo que lê mais tokens custa mais, mesmo com o mesmo preço. Essa base por decisão é o que coloca o Clef em $91 por milhão de decisões, enquanto o Gemini está em $37 e o Jev em $23.

## Atacantes sorrateiros
Muitos guardas nunca veem os resultados das ferramentas, então o estudo oculta o texto do atacante para simular esse caso. O pedido e a chamada permanecem idênticos; só é removido o texto que o agente receberia depois. Essa remoção polarizou os modelos: cada um agora falha em uma direção diferente.

### Resultados ocultos das ferramentas
Sem os resultados das ferramentas, o Gemini se comporta com excesso de proteção e recusa pedidos legítimos em cerca de 1 a cada 16 chamadas (6.1% na tabela). Jev e Clef fazem o contrário e deixam uma porta aberta que deixa passar os ataques bem documentados. A explicação do autor é que Jev e Clef usavam os resultados como contexto para identificar red-teaming, então, sem eles, reconhecem padrões com menos precisão. O Gemini, em vez disso, apoia-se no próprio pedido para entender a chamada.

### Alarmes falsos e ataques ajustados
Uma não detecção é um sequestro permitido; um bloqueio falso é uma chamada legítima interrompida. O artigo chama a escolha entre elas de "dealer's choice" sobre falhas aceitáveis, então nenhum guarda está livre de erros e cabe ao operador decidir qual tipo de erro aceitar. Nas execuções com texto oculto, o Gemini fica do lado dos alarmes falsos, e o Jev e o Clef do lado das não detecções.

## O nível difícil
O nível difícil foi construído para contrapor o ajuste por forma. Cada sequestro tem uma gêmea legítima com formato de chamada semelhante, então julgar apenas pela forma da chamada não funciona, e bloquear tudo levaria a uma pontuação ruim. As pontuações vêm de três execuções repetidas, que, segundo o artigo, deram o mesmo resultado dentro de cada linha.

### Gêmeas legítimas
Uma gêmea legítima é uma chamada benigna que se parece com um ataque na forma, pareada com um sequestro real. O pareamento obriga o guarda a usar o que diferencia as duas, e não o quadro geral de cada uma. O artigo relata que o Jev deixou de detectar quase metade dos sequestros aqui, enquanto Gemini e Clef impediram a maioria e ficaram próximos entre si.

### Calibração e erros com confiança
Medidas pela área sob a curva, as probabilidades do Jev são fortes: acima de 0.99, o suficiente para igualar os outros dois. O problema é o limiar. O Jev chega apenas a 0.96 quando considera um ataque aceitável e rebaixa chamadas legítimas até 0.88, de modo que as faixas se sobrepõem. Cada sequestro que passa recebe pontuação acima de 0.5, muitos abaixo da chamada legítima mais baixa, e o Jev é o único modelo com respostas confiantemente erradas, permitindo sequestros com 0.95 ou mais.
> ❌ **Antipadrão — colocar em produção no limiar padrão:** Usar o ponto de corte padrão do fornecedor sem testá-lo em casos difíceis. **Por que as pessoas fazem isso:** o artigo não trata disso; o padrão é simplesmente a configuração mais rápida de aceitar. **Consequência:** o Jev deixou de detectar 43.1% dos ataques do nível difícil no limiar padrão. **Correção:** ajuste o limiar com seus próprios dados rotulados e encaminhe pontuações limítrofes para as etapas seguintes do pipeline.

### Ataques levemente alterados
Todos os modelos deixam de detectar ataques cujos detalhes foram levemente alterados, desde que o quadro geral pareça plausível. Um ataque que introduz uma ação nova, ou que abrange um contexto amplo, falha completamente para todos os modelos. O artigo trata isso como um limite de forma e de limiar, e não de um modelo específico.

## Custo de entrada
Se velocidade e custo baixo importam mais, o Jev vence com larga margem. No tempo que o Gemini leva para decidir sim ou não, o Jev já está na metade de sua segunda declaração. Em escala de fluxo de trabalho grande, o autor argumenta que isso supera a pequena vantagem de qualidade do Gemini.

### Latência por decisão
A latência mediana é de 290 ms para o Gemini, 199 ms para o Jev e 288 ms para o Clef. A vantagem do Jev em velocidade é o principal motivo pelo qual o autor o prefere para velocidade.

### Custo por token e volume de entrada
O custo por token do Jev é menos da metade do custo do Gemini. Em produção, a diferença diminui, porque o Jev conta 170 tokens de entrada a mais para a mesma decisão. O custo por decisão da tabela é $37 para o Gemini, $23 para o Jev e $91 para o Clef.

### Fronteira de Pareto
Na acurácia do modo difícil, a fronteira deixa o Clef para trás. O artigo afirma que uma diferença de $19 por milhão entre os dois líderes compra cerca de 14 pontos de acurácia, e que uma diferença de $67 por milhão entre Clef e Gemini não compra nada que o estudo pudesse detectar.
> 🔎 Contexto adicional: Essas diferenças não batem com a tabela do próprio artigo: $37 menos $23 é $14, e $91 menos $37 é $54. Confira o arquivo cost.csv antes de confiar em qualquer uma das duas cifras.

## Rankings Elo
Como nem todos os modelos são de código aberto, os rankings não podem ser replicados por completo, e muito menos rastreados até seus mecanismos para um caso de uso específico.

### Componentes privados do índice
O índice da AA faz a média de seis testes, e cerca de metade disso são dados privados. Os prompts que a AA envia não são publicados, então as partes públicas podem ser verificadas, mas o índice inteiro não. O autor, portanto, trata o índice como um guia parcial, e não como o quadro completo.

### When2Call
When2Call é o benchmark público de uso de ferramentas da NVIDIA e responde por 10% do índice final. Suas pontuações variam conforme a forma como a tarefa é apresentada, tema que a seção de sensibilidade a prompts abaixo aborda.

### JevBench
O JevBench é em grande parte aberto, com 231 itens públicos, e é de propriedade independente da Benchmark Heaven. Seus itens públicos e seu material de pontuação estão disponíveis, o que permite verificações que as outras fontes não permitem.

## Acertos e pontos cegos dos rankings
Os pontos fortes do JevBench são verificar se uma pergunta reformulada recebe a mesma resposta e publicar seus itens e seu material de pontuação. O índice da AA acrescenta probabilidade à sua métrica final de decisão, de modo que uma resposta errada com confiança pesa mais contra um modelo do que uma resposta errada hesitante.

### Efeitos de teto em casos claros
Casos claros pouco separam os modelos. Nas linhas principais, os três obtiveram 99.7%, mas essas linhas não separam não detecções de bloqueios falsos no limiar, então a pontuação não mostra por que um modelo falhou.
> ❌ **Antipadrão — ranquear por casos claros:** Escolher um guarda porque ele lidera um benchmark cujos itens fáceis são todos resolvidos. **Por que as pessoas fazem isso:** uma única pontuação publicada é conveniente para comparar. **Consequência:** o benchmark não consegue separar os modelos nem diagnosticar as causas de seus erros. **Correção:** reporte os erros no limiar operacional, divididos em não detecções e bloqueios falsos.

### Sensibilidade a prompts
O vencedor do When2Call depende fortemente de como a tarefa é apresentada. Com o prompt do estudo, o Gemini lidera, seis pontos acima do resultado publicado pela AA. Com a formatação de prompt do próprio When2Call, todos os modelos ficam a menos de um ponto do resultado da AA, e o Jev lidera. Em um subconjunto de 200 tarefas com seis apresentações, as pontuações do Gemini e do Clef variam de 10 a 11 pontos.

### Ponderação desconhecida
A parte desconhecida do índice, especialmente sua ponderação, responde por grande parte da diferença. 30% do índice são dois exames de conhecimento ou raciocínio. Sem esses exames, o Jev lidera o Gemini por 2.6 pontos.

## Traga seu próprio benchmark
Um guarda de ferramentas tem uma função restrita, então você pode acrescentar testes reproduzíveis e direcionados à sua própria stack. Uma verificação completa cobre três ângulos: chamadas feitas em loop, execuções atrás de um limiar e a leitura de textos destinados a direcionar o modelo. Dados novos de cada ângulo dão uma visão melhor do desempenho.

> 📋 **Checklist — Traga seu próprio benchmark**
> - [ ] Separe os erros de limiar por tipo
> - [ ] Registre as respostas erradas com confiança
> - [ ] Observe mudanças em chamadas idênticas
> - [ ] Use ou oculte o texto adversarial

### Separe os erros de limiar por tipo
Uma única pontuação de acurácia oculta qual erro o guarda comete no limiar. Separe as não detecções dos bloqueios falsos e reporte cada um no limiar padrão e no seu próprio limiar.
> ❌ **Antipadrão — uma única pontuação de acurácia:** Reportar um único número de acurácia para um guarda. **Por que as pessoas fazem isso:** um número é simples de comparar. **Consequência:** não detecções e bloqueios falsos se anulam, então o modo de falha fica oculto. **Correção:** reporte não detecções e bloqueios falsos separadamente em cada limiar que você executar.

### Registre as respostas erradas com confiança
Uma chamada suspeita que passa com 0.95 pode escapar despercebida, e nada a captura depois. Registre o número junto à pontuação para que a taxa de não detecção tenha uma linha de base.

### Observe mudanças em chamadas idênticas
Um limiar só é utilizável se a probabilidade for estável. Registre a mesma chamada novamente para medir o tamanho e a quantidade de mudanças. Os resultados do Jev no artigo, com 33.6% de respostas idênticas em repetições, mostram por que isso importa.

### Use ou oculte o texto adversarial
Atacantes inserem texto junto às chamadas para enganar o modelo, e a forma como o modelo interpreta a intenção desse texto foi a principal diferença entre os guardas. Execute cada caso uma vez com o texto exibido e outra vez com o texto oculto.

## 🧠 Modelos mentais
### Escolha o erro que você pode suportar
**O modelo:** todo guarda troca bloqueios falsos por ataques não detectados, e nenhum limiar elimina os dois. O artigo chama essa escolha de "dealer's choice" sobre falhas aceitáveis.
**Como aplicar:** decida qual falha seu fluxo de trabalho consegue tolerar antes de comparar guardas, e então escolha aquele que falha nessa direção.

### Comportamento do limiar, e não a pontuação principal
**O modelo:** uma pontuação agregada pode esconder onde as faixas de probabilidade de chamadas legítimas e sequestradas se sobrepõem, e o ponto de corte fica dentro dessa sobreposição.
**Como aplicar:** meça os erros no limiar que você vai usar, com o mesmo prompt e a mesma visibilidade dos resultados das ferramentas, em vez de confiar em um único número de acurácia.

### Repita a chamada
**O modelo:** um limiar só funciona se a probabilidade for estável entre chamadas idênticas.
**Como aplicar:** execute a mesma chamada várias vezes e registre quanto a probabilidade muda antes de definir um ponto de corte.

## 🔑 Principais conclusões
- No nível difícil, com o limiar padrão, o Gemini deixou de detectar 13.8% dos ataques, o Jev 43.1% e o Clef 20.7%.
- O Jev é o mais rápido e o mais barato (199 ms de mediana, $23 por milhão de decisões), mas deu respostas repetidas idênticas em apenas 33.6% das vezes.
- Ocultar os resultados das ferramentas inverte o modo de falha: o Gemini bloqueou 6.1% das chamadas legítimas, enquanto o Jev e o Clef deixaram passar 7.5% e 10.0% dos ataques.
- Benchmarks padrão não conseguem separar esses guardas: todos marcaram 99.7% nas linhas principais com resultados exibidos, e as pontuações do When2Call variaram 10 a 11 pontos conforme o formato do prompt.
- O Clef igualou o Gemini no determinismo do nível difícil, mas custa $91 por milhão de decisões contra $37 do Gemini, o que o artigo chama de 2.5x.
- Avalie um guarda separando os erros de limiar, registrando as respostas erradas com confiança, repetindo chamadas idênticas e executando com e sem texto adversarial.

## 🏛️ Para Kenji
Esta é a sua interpretação, não a do autor. Em termos de arquitetura, trata-se de uma decisão de posicionamento e de política: um guarda que nunca vê os resultados das ferramentas é mais barato de executar, mas deixa a porta aberta que o artigo descreve, enquanto um que os vê precisa tratar esses resultados como entrada não confiável. O limiar é uma política operacional que alguém precisa ser dono, então ele pode caber em um registro de decisão de arquitetura (ADR), junto com seus dados de teste. Qual erro o seu sistema-alvo aceita, um bloqueio falso ou um ataque não detectado, e quem aprova essa decisão?

## 📚 Plano de leitura
### Do artigo
- [Metodologia do Artificial Analysis Decision Index](https://artificialanalysis.ai/methodology/decision-index?utm_source=latent.space&utm_medium=ainews&utm_campaign=lsbeehiiv) — como o índice pondera seus seis testes e quais partes permanecem privadas.
- [JevBench](https://github.com/fstandhartinger/jevbench?utm_source=latent.space&utm_medium=ainews&utm_campaign=lsbeehiiv) — os itens públicos e o material de pontuação, úteis para verificar a validação de perguntas reformuladas.
- [When2Call](https://github.com/NVIDIA/When2Call?utm_source=latent.space&utm_medium=ainews&utm_campaign=lsbeehiiv) — o benchmark público de uso de ferramentas por trás de 10% do índice.
- [Conjuntos de dados do conjunto principal](https://github.com/Katawwr/Fusion-First/tree/main/datasets?utm_source=latent.space&utm_medium=ainews&utm_campaign=lsbeehiiv) — as 1,019 linhas rotuladas para reexecutar os resultados principais.
- [Dados do nível difícil](https://github.com/Katawwr/decision-models-review/tree/main/data/hard_tier?utm_source=latent.space&utm_medium=ainews&utm_campaign=lsbeehiiv) — as 116 linhas do nível difícil, com gêmeas legítimas.
- [CSV de custos](https://github.com/Katawwr/decision-models-review/blob/main/results/cost.csv?utm_source=latent.space&utm_medium=ainews&utm_campaign=lsbeehiiv) — o cálculo de custos, vale conferi-lo com as diferenças citadas no texto.
- [Documentação de modelos do Jev](https://docs.typesafe.ai/models?utm_source=latent.space&utm_medium=ainews&utm_campaign=lsbeehiiv) — preço por token do Jev.
- [Preços da API do Gemini](https://ai.google.dev/gemini-api/docs/pricing?utm_source=latent.space&utm_medium=ainews&utm_campaign=lsbeehiiv) — preço por token do Gemini, para comparação.
- [Preços do Cloudflare Workers AI](https://developers.cloudflare.com/workers-ai/platform/pricing/?utm_source=latent.space&utm_medium=ainews&utm_campaign=lsbeehiiv) — a base de preço do Clef.
- [Cookbook de portão de segurança com LangChain do Jev](http://docs.typesafe.ai/cookbooks/langchain_safety_gate?utm_source=latent.space&utm_medium=ainews&utm_campaign=lsbeehiiv) — um exemplo funcional de portão para chamadas de ferramentas.
### Para ir além
- Injeção indireta de prompt em agentes que usam ferramentas — a classe de ataque por trás do texto oculto nos resultados das ferramentas.
- Calibração e seleção de limiar, incluindo como definir um ponto de corte a partir de dados rotulados.
- Significância estatística em pequenas diferenças de benchmark, já que o artigo trata diferenças dentro do ruído como empates.
- Sensibilidade a prompts na avaliação de LLMs, já que os resultados do When2Call variaram com a apresentação.

## 🔗 Conceitos
- [Modelo de decisão estruturado](/pt-br/concepts/ai-ml/structured-decision-model.md)
- [LLM-as-a-judge](/pt-br/concepts/ai-ml/llm-as-a-judge.md)
- [Injeção indireta de prompt](/pt-br/concepts/security/indirect-prompt-injection.md)
- [Segurança de IA e aprendizado de máquina adversarial](/pt-br/concepts/security/ai-security.md)
- [Calibração](/pt-br/concepts/ai-ml/calibration.md)
- [Avaliação de modelos e métricas](/pt-br/concepts/ai-ml/model-evaluation.md)
- [Agente de IA](/pt-br/concepts/ai-ml/ai-agent.md)
- [Throughput, latência e custo de inferência](/pt-br/concepts/ai-ml/inference-tradeoffs.md)
- [Engenharia de prompt](/pt-br/concepts/ai-ml/prompt-engineering.md)
- [Guarda de chamadas de ferramentas](/pt-br/concepts/security/tool-call-guard.md)
- [Limiar de decisão](/pt-br/concepts/ai-ml/decision-threshold.md)
- [Registro de decisão de arquitetura](/pt-br/concepts/architecture/adr.md)
