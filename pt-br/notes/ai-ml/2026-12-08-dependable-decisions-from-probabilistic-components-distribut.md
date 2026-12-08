---
type: Article Summary
title: 'Decisões confiáveis a partir de componentes probabilísticos: garantias distribucionais e manifestos de decisão selados'
description: Decisões confiáveis de IA exigem uma estrutura de controle determinística, contexto versionado, garantias distribucionais
  e manifestos selados, e não um modelo determinístico.
resource: https://www.infoq.com/articles/dependable-ai-sealed-decision-manifests/
tags:
- ai-ml
- human-in-the-loop
- abstention
- ai-agent
- rag
- model-evaluation
- mlops-llmops
- context-engineering
- idempotency
- circuit-breaker
- durable-execution
- silent-failure
- indirect-prompt-injection
- observability
- software-testing
- distributional-guarantee
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-08T06:47:00-03:00'
sources:
- resource: https://www.infoq.com/articles/dependable-ai-sealed-decision-manifests/
  title: 'Dependable Decisions from Probabilistic Components: Distributional Guarantees and Sealed Decision Manifests'
  author: Agnivesh Middela, Pradeep Gunjala, Pierre Vassal
status: stable
source_url: https://www.infoq.com/articles/dependable-ai-sealed-decision-manifests/
source: InfoQ
source_type: blog
published: '2026-12-08'
domain: ai-ml
concepts:
- human-in-the-loop
- abstention
- ai-agent
- rag
- model-evaluation
- mlops-llmops
- context-engineering
- idempotency
- circuit-breaker
- durable-execution
- silent-failure
- indirect-prompt-injection
- observability
- software-testing
- distributional-guarantee
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/430baf74172d813fae2ae23e41646d0f
lang: pt-br
translation_of: /notes/ai-ml/2026-12-08-dependable-decisions-from-probabilistic-components-distribut.md
---

## 🎯 Tese central
Sistemas confiáveis construídos sobre componentes probabilísticos vêm de restringir o modelo dentro de um fluxo de trabalho governado, com limites de decisão explícitos e testáveis e evidências versionadas e reconstituíveis, e não de tornar o modelo determinístico.

## 🧭 Por que o autor escreveu
O artigo parte de um incidente: um modelo leu o mesmo documento como presente em uma execução e como ausente em outra, sem que nada tivesse mudado entre as execuções, e a equipe não conseguiu explicar nem reproduzir o caso. Se a tese estiver certa, as equipes deixam de perguntar se o modelo sempre dá a mesma resposta e passam a definir a variação aceitável, condicionar as liberações a ela e manter registros que permitam reconstituir qualquer decisão individual.

## Principais conclusões (a lista do próprio artigo)
O artigo abre com cinco tópicos que resumem seu argumento. Cada um é desenvolvido aqui.

### Confiabilidade é restringida, não determinística
A primeira afirmação do artigo é que a confiabilidade não vem de tornar determinístico um modelo probabilístico. Ela vem de confinar o modelo a um fluxo de trabalho governado, cujos limites de decisão estão escritos e são testáveis. O esforço passa de ajustar o modelo para projetar o processo em torno dele.

### "Mesma entrada" exige contexto versionado
"Mesma entrada" só tem sentido quando todo o contexto da decisão é versionado: o snapshot do caso, a data aplicável, o modelo, o prompt, as regras, o corpus de recuperação e a política de verificação. Fixar apenas o modelo deixa sem registro os demais fatores de mudança. Cada item pode alterar um resultado, por isso cada um precisa de um identificador de versão.

### Repetibilidade, correção e confiança são diferentes
A tese do artigo é que essas três são propriedades separadas. Um sistema pode ser perfeitamente repetível e completamente errado. A seção sobre o tema, mais adiante, desenvolve essa distinção.

### O manifesto de decisão selado
Toda transação relevante deve produzir um manifesto de decisão selado, para que o resultado original possa ser reconstituído e auditado mesmo quando uma reexecução não o reproduz. O manifesto registra o que o sistema fez. Ele não promete o que o modelo faria de novo.

### O Formulário I-9 é o exemplo, não o limite
O artigo usa a verificação do Formulário I-9 como exemplo e afirma que o padrão vale sempre que uma etapa probabilística está em um fluxo regulado. Sua condição de qualificação é um conjunto de testes dourado reexecutado. O artigo não afirma que o padrão seja específico do direito trabalhista.

## Abertura (sem título no original)
O artigo começa contrastando o software tradicional com componentes probabilísticos e, em seguida, apresenta seu exemplo de incidente.

### Contrato determinístico
O software tradicional nunca foi perfeitamente determinístico, pois engenheiros sempre lidaram com condições de corrida, novas tentativas e estado distribuído. Na fronteira da aplicação, porém, eles podiam especificar um contrato determinístico: dadas as mesmas entradas e o mesmo estado, o resultado esperado era conhecido de antemão. Os testes funcionam porque os resultados esperados podem ser verificados, os defeitos podem ser reproduzidos e as versões podem ser comparadas. O artigo argumenta que um modelo probabilístico perturba exatamente esse contrato.

### Uma falha que não se reproduz
No exemplo do artigo, um sistema de integração de novos contratados usa um modelo para ler documentos de identidade e decidir se a evidência exigida pelo Formulário I-9 está presente. Na execução de produção, o modelo informa que um documento obrigatório está ausente, e um fluxo determinístico devolve o caso ao funcionário. O funcionário contesta, e um engenheiro reexecuta o mesmo arquivo com o mesmo prompt e a mesma versão do modelo. Dessa vez, o modelo encontra o documento na segunda página. O resultado mudou porque uma única etapa probabilística caiu de outra forma.

A equipe fica então com perguntas que não consegue responder: com que frequência esta classe de documento retorna de forma inconsistente, se as divergências se concentram perto de decisões relevantes e quando confiar no modelo ou em uma pessoa. Sem essas respostas, o incidente é encerrado como "não foi possível reproduzir", embora o comportamento tenha sido real.

> ❌ **Antipadrão — encerrar como "não foi possível reproduzir":** tratar um resultado do modelo que não se reproduz como um bug que desapareceu. **Por que as pessoas fazem isso:** a reexecução parece limpa e o chamado é barato de fechar. **Consequência:** o comportamento real continua sem medição e pode voltar a ocorrer. **Correção:** registrar a execução original em um manifesto e medir com que frequência casos semelhantes mudam de resultado.

### Instabilidade medida
O artigo afirma que a instabilidade é medida também fora das verificações de emprego. Um estudo de 2025 no Journal of General Internal Medicine consultou seis modelos comerciais cinco vezes cada um, em quatro cenários clínicos. A consistência interna chegou a apenas 0.60, que o artigo interpreta como modelos que mudam sua recomendação em duas de cinco execuções para o mesmo caso. O rascunho de orientação da FDA de 2025 para software de dispositivos com IA pede que os fabricantes caracterizem diretamente a repetibilidade e a reprodutibilidade.

A seção se encerra com o desafio declarado pelo artigo: o objetivo não é forçar componentes probabilísticos a se comportarem como código determinístico, mas construir sistemas confiáveis em torno deles.

### EU AI Act, Artigo 15
O Artigo 15 exige que sistemas de IA de alto risco atinjam um nível adequado de acurácia, robustez e cibersegurança, e que "tenham desempenho consistente nesses aspectos ao longo de todo o seu ciclo de vida". Ele também exige que as métricas de acurácia sejam declaradas. O autor destaca a palavra "consistentemente", que se lê como um requisito sobre comportamento sustentado ao longo do tempo, e não sobre uma execução correta.

## O que muda quando uma regra vira modelo
### De entrada para saída, para entrada para distribuição
Uma regra pode ser descrita como entrada → saída esperada. Um componente probabilístico é melhor descrito como entrada → distribuição de saídas possíveis. O artigo pergunta por que aceitar isso e responde que os modelos leem evidências que as regras não conseguem ler: uma fotografia de um documento em qualquer layout, em qualquer condição, com campos que nenhum esquema previu. A questão, nas palavras do artigo, "não é se usar um modelo, mas o que deixar que ele decida".

> ❌ **Antipadrão — tratar a variação como um problema de configuração:** presumir que fixar os parâmetros impedirá a saída de variar. **Por que as pessoas fazem isso:** uma mudança de configuração é barata e parece uma correção. **Consequência:** a variação fica oculta em vez de medida, e a repetibilidade é confundida com confiabilidade. **Correção:** manter os controles, que o artigo considera úteis, e também medir variação e correção separadamente.

## Repetibilidade ≠ Correção ≠ Confiança
### Garantia pontual versus garantia distribucional
Para um componente determinístico, os engenheiros definem uma garantia pontual: para esta entrada, o sistema deve produzir este resultado. Para um componente probabilístico, o artigo propõe uma garantia distribucional com quatro partes. Para esta classe de entradas, o sistema deve produzir um resultado aceitável pelo menos com esta frequência, permanecer dentro deste nível de variação, escalar sob estas condições e manter evidências suficientes para reconstituir uma decisão individual.

### Quem define o que é "aceitável"
O artigo é explícito ao afirmar que a engenharia não define o nível aceitável. Esse número pertence a quem é dono do risco de negócio. A função da engenharia é torná-lo explícito, testável e aplicado.

### Medindo a variação
Saber que um modelo costuma acertar não basta. As equipes precisam saber com que frequência execuções repetidas concordam, quais casos são instáveis, com que frequência a instabilidade cruza um limite de decisão de negócio e qual variação é aceitável. Sem esses números não existe linha de base de confiabilidade, nem forma de avaliar se uma atualização do modelo é melhor.

> ❌ **Antipadrão — repetibilidade como prova de correção:** ler uma saída consistente como evidência de que a saída está certa. **Por que as pessoas fazem isso:** resultados estáveis parecem confiáveis e são fáceis de verificar. **Consequência:** um sistema que devolve a mesma resposta errada cem vezes passa em todas as verificações de consistência. **Correção:** medir concordância, correção e confiança como três propriedades separadas.

### Proveniência da decisão
Dizer "o modelo devolveu esta resposta nesta invocação" não basta se reexecutar o caso produz outra coisa. O artigo lista o que um sistema confiável deve capturar: entrada, evidências recuperadas, versões do modelo e do prompt, configuração, chamadas de ferramentas, versões de política, decisão final, sinais de validação e qualquer intervenção humana. "Não estamos tentando enxergar dentro do modelo. Estamos tentando reconstituir a execução do sistema que produziu o resultado de negócio." O artigo associa incidentes de produção e atualizações de modelo a uma mesma causa raiz: a organização nunca definiu o que significava comportamento confiável para a etapa probabilística.

## Princípios para sistemas agentivos confiáveis
### Um componente de decisão probabilístico dentro de uma estrutura de controle determinística
O artigo não espera que o modelo ofereça as garantias que o software determinístico oferecia. A arquitetura em torno dele deve restringir o que ele pode fazer, fundamentar o que ele sabe, limitar por quanto tempo ele pode agir, preservar o que aconteceu e continuar medindo se o sistema permanece dentro do envelope operacional pretendido. A formulação do artigo é que "um sistema agentivo é melhor entendido não como um modelo autônomo, mas como um componente de decisão probabilístico dentro de uma estrutura de controle determinística".

### As seis áreas de controle arquitetural
As seis áreas da Figura 1 do artigo (uma imagem, não reproduzida aqui) são a síntese do autor sobre orientações de arquitetura de agentes da Microsoft, do Google Cloud e da Anthropic, somadas ao que este fluxo exigiu. Elas estão em sequência, desde a definição do escopo até a realimentação, com evidências de produção, do próprio escopo.
- Escopo e controle: o que o agente pode fazer e se cada ponto de decisão é controlado pelo código, pelo modelo, por uma pessoa ou por um gatilho externo.
- Interfaces, contexto e fundamentação: contratos de ferramentas versionados, memória e contexto separados e saídas factuais vinculadas a fontes autoritativas.
- Limites de ação e segurança: tratar tudo o que o modelo lê como não confiável, limitar a autonomia pelo risco e pela reversibilidade e manter a execução nas mãos do determinístico.
- Confiabilidade de execução: limitar laços, chamadas, tempo e custo, e posicionar idempotência, checkpoints e circuit breakers onde os agentes falham.
- Avaliação e supervisão: testar continuamente e escalonar a revisão humana conforme o risco.
- Observabilidade e governança do ciclo de vida: rastrear a trajetória, automatizar verificações repetíveis e versionar cada artefato que molda o comportamento.

Controles de base sustentam todas as seis: identidade, autorização, gestão de transações e dependências e segurança de rede.

## O fluxo de trabalho: verificação do Formulário I-9 no onboarding de novos contratados nos EUA
### A tarefa do revisor
Todo novo contratado nos Estados Unidos preenche o Formulário I-9, e alguém precisa conferi-lo. O revisor abre vários documentos, identifica seus tipos, compara nomes e datas, verifica as informações de validade, avalia se há evidência obrigatória ausente e consulta a política aplicável. Em volume de contratações, isso é lento e erros se infiltram. O fluxo assistido por IA acelera a revisão sem dar ao modelo autoridade sobre a decisão final. O revisor recebe um resumo com evidências, no qual cada achado está ligado ao documento que o sustenta.

### O resumo para o revisor
```text
Documents received:      3
Missing evidence:        1
Potential name mismatch: detected
Expiration check:        requires review
Recommended state:      HUMAN_REVIEW
```
**O que isto faz:**
- Oferece ao revisor um status compacto para cada verificação, e não a saída bruta da extração.
- "Documents received" e "Missing evidence" são contagens. "Potential name mismatch" e "Expiration check" são achados que precisam da atenção de uma pessoa.
- "Recommended state: HUMAN_REVIEW" é uma recomendação. O desenho do artigo faz com que o código determinístico, e não o modelo, defina o estado do fluxo.
- O alinhamento das colunas serve para a leitura rápida. O artigo apresenta isso como um resumo, não como código.

### Completude é apenas parte do problema
Completude pergunta se o funcionário apresentou a evidência que o Formulário I-9 exige. Um caso pode conter evidências aparentemente válidas e, ainda assim, exigir tratamento diferente, dependendo de quando o pedido foi apresentado, de quando um documento foi emitido, de sua categoria ou de qual versão da política estava em vigor. Um sistema de recuperação pode devolver a política mais recente porque ela é autoritativa e altamente relevante, e ainda assim devolver a política errada para este caso. A pergunta mais restrita é qual política autoritativa se aplica à evidência deste funcionário e à data do caso.

As versões históricas da política permanecem disponíveis com metadados de aplicabilidade: data de vigência, data de substituição, categoria do documento e autoridade. Evidência e política são ambas validadas antes que qualquer recomendação chegue ao revisor. A fronteira do artigo é afirmada com clareza: "o modelo lê os documentos, mas não decide quais regras se aplicam a eles".

> ❌ **Antipadrão — recuperação com vitória da política mais recente:** devolver a política mais recente e mais relevante, qualquer que seja a data do caso. **Por que as pessoas fazem isso:** "mais recente" e "mais relevante" parecem padrões seguros. **Consequência:** um caso é julgado com base em uma regra que não estava em vigor para ele. **Correção:** resolver a versão aplicável a partir das datas de vigência e de substituição antes de gerar qualquer recomendação.

A Figura 2 (imagem não reproduzida aqui) mostra o fluxo desde o envio, passando pela extração e pela resolução da política, até a decisão do revisor, com o manifesto de decisão registrando cada etapa.

## Aplicando os princípios ao fluxo do I-9
O artigo mapeia as seis áreas sobre o fluxo do I-9, com uma seção numerada para cada uma. Essas seções seguem.

## 1. Escopo e controle
### Um fluxo determinístico com uma camada de modelo limitada
O código é dono do estado do caso, dos prazos, dos lembretes, do roteamento, do escalonamento e das regras versionadas que avaliam combinações aceitáveis de documentos. O modelo interpreta imagens de documentos, identifica evidências ausentes ou conflitantes, gera orientações a partir de resultados validados e sinaliza pontos para revisão humana.

### Nenhuma autoridade sobre o resultado
O modelo não pode determinar a elegibilidade para o emprego, atestar a autenticidade, executar o E-Verify ou alterar um estado do caso com consequências legais. O gerente de contratação mantém a responsabilidade pela verificação física. O administrador de conformidade mantém as responsabilidades de verificação e de TNC.
> 🔎 Contexto adicionado: "TNC" não é expandido no artigo. Refere-se à etapa de tentative nonconfirmation do processo E-Verify dos EUA.

Extrações incertas são direcionadas para NEEDS_MORE_INFORMATION ou HUMAN_REVIEW e não podem avançar um caso. O fluxo permanece limitado mesmo que o modelo esteja indisponível ou seja substituído.

## 2. Interfaces, contexto e fundamentação
### Contexto mínimo e ferramentas estreitas
O modelo recebe apenas a informação mínima do caso que sua tarefa exige. As ferramentas são estreitas, tipadas, versionadas e classificadas como consultivas ou controladas pelo orquestrador. A arquitetura separa o registro durável do caso, os resultados provisórios de extração, os dados de referência regulatórios e o registro de auditoria.

### Fonte autoritativa de política
O USCIS M-274 Handbook for Employers é a fonte autoritativa para os requisitos de documentos do Formulário I-9. Sua versão aplicável é resolvida a partir dos metadados da política antes que qualquer recomendação seja gerada. Todo resultado de regra registra a versão da política e o identificador da regra.

### Proveniência dos fatos extraídos
Os fatos extraídos mantêm sua fonte, sua confiança e seu status de validação. Evidências ausentes ou conflitantes permanecem explícitas e não são inferidas.

> ❌ **Antipadrão — inferir silenciosamente fatos ausentes:** preencher lacunas de uma extração para que o caso pareça completo. **Por que as pessoas fazem isso:** um resultado que parece completo é mais agradável de ler e mais fácil de encaminhar. **Consequência:** o revisor vê um caso menos completo do que parece, e a lacuna nunca é revisada. **Correção:** manter cada lacuna explícita, com seu status de validação.

### Manifesto de decisão selado
Cada caso relevante produz um manifesto de decisão selado, que é um registro autocontido das entradas, evidências, política aplicável, versões do sistema, verificações de validação, resultado do fluxo e ação do revisor. "Selado" significa endereçado por conteúdo e gravado uma única vez em um armazenamento somente de acréscimo, de modo que qualquer alteração posterior seja detectável, e não apenas desencorajada. O manifesto é retido pelo mesmo prazo legal do registro do caso que descreve, porque as evidências do Formulário I-9 não são mantidas indefinidamente. Ele se torna a referência única sempre que a decisão for questionada.

## 3. Limites de ação e segurança
### Não confiável até ser validado
Documentos enviados, conteúdo recuperado, resultados de ferramentas e saídas do modelo são todos tratados como não confiáveis até serem validados. Um agente pode ser direcionado pelo que lê, e não apenas pelo prompt que recebe, portanto nenhum desse conteúdo pode determinar diretamente o resultado do fluxo.
> 🔎 Contexto adicionado: este é o mecanismo por trás da injeção indireta de prompt, em que instruções ocultas em conteúdo que o modelo lê são seguidas como se fossem legítimas.

### Autorização independente e validação determinística
O acesso é restrito por ator, caso e etapa do fluxo. Toda ação que altera estado exige autorização independente e validação determinística pelo orquestrador. Nada do que o modelo produz chega a uma mudança de estado sem passar por um código que poderia tê-lo rejeitado.

## 4. Confiabilidade de execução
### Invocações limitadas e orientadas a eventos
A camada de modelo roda por meio de invocações limitadas e orientadas a eventos, e não por um laço de raciocínio aberto. Cada invocação tem limites de tempo, de novas tentativas, de retrabalho e de uso de recursos. Uma falha transitória do provedor recebe uma nova tentativa limitada. Uma falha contínua direciona o caso para revisão manual, e não para um laço sem limite ou para uma falha silenciosa.

> ❌ **Antipadrão — laço de raciocínio sem fim:** deixar o modelo continuar trabalhando até produzir uma resposta. **Por que as pessoas fazem isso:** um laço aberto único é mais simples de escrever do que limites explícitos. **Consequência:** custo, latência e novas tentativas crescem sem limite, e as falhas se tornam difíceis de ver. **Correção:** limitar tempo, novas tentativas e recursos por invocação, e direcionar os casos esgotados para um revisor.

### Idempotência e checkpoints
Operações que alteram estado são idempotentes e auditáveis, de modo que novas tentativas não possam duplicar lembretes nem avançar um caso duas vezes. Estado durável e checkpoints permitem que trabalhos interrompidos retomem sem reexecutar ações já concluídas.

### Circuit breaking e degradação graciosa
Falhas do provedor são contidas com circuit breaking e degradação graciosa. O sistema prefere um estado explícito de incompleto ou de revisão a um resultado confiante, porém sem suporte. A confiabilidade é medida por quão limitadas, recuperáveis e visíveis ao revisor certo as falhas permanecem.

> ❌ **Antipadrão — resultado confiante, porém sem suporte:** devolver uma resposta de aparência normal quando a etapa subjacente falhou ou não tinha evidências. **Por que as pessoas fazem isso:** uma resposta de aparência normal mantém o fluxo andando e passa em verificações superficiais. **Consequência:** trata-se de uma falha silenciosa, que o monitoramento baseado em erros não detecta. **Correção:** tornar o estado de incompleto ou de revisão o padrão sempre que faltar suporte.

## 5. Avaliação e supervisão humana
### Estabilidade onde o resultado muda
O sistema não precisa de redação idêntica em toda execução. Ele precisa permanecer estável onde o resultado muda. Três explicações com redações diferentes que se resolvem em NEEDS_MORE_INFORMATION concordam. Uma quarta que se resolve em SUPPORTED não concorda. A primeira é variação na expressão. A segunda é a ultrapassagem de um limite de negócio, e só a segunda é um defeito.

### O conjunto de testes dourado
Um conjunto de testes dourado (golden test set) é uma coleção versionada e rotulada de casos representativos, cada um com o resultado de fluxo que deve atingir. O resultado é o estado em que o caso termina, e não a redação produzida pelo modelo. O conjunto deve dar peso à fronteira de decisão, porque um conjunto extraído do tráfego comum é dominado por casos claros que jamais detectariam uma regressão.

O artigo observa um problema de inicialização: antes que existam dados de produção, ninguém sabe onde fica a fronteira. A recomendação é começar pelos casos que especialistas do domínio já discutem e deixar que a produção desloque o peso com o tempo. Cada caso é reexecutado várias vezes. Uma passagem registra o que aconteceu em uma invocação, enquanto a taxa de inversão entre as passagens mostra se o caso é estável. O artigo acrescenta: "Na nossa experiência, geralmente é preciso um incidente para que alguém construa um desses de forma adequada."

### Métricas de resultado de negócio e gates
A Tabela 1 do artigo lista as métricas do fluxo do I-9, com exemplos de critérios de liberação (gates).

| Métrica | Definição | Exemplo de gate |
|---|---|---|
| Taxa de falsa liberação | Problemas relevantes não detectados ÷ casos rotulados que contêm um problema | < 0.5%; uma falha crítica abre um incidente |
| Taxa de inversão na fronteira de decisão | Casos reexecutados que entram em estados de fluxo diferentes ÷ casos reexecutados | < 1%; zero no conjunto crítico de invariantes |
| Recall de evidências críticas | Fatos críticos ausentes ou conflitantes identificados ÷ casos rotulados que os contêm | ≥ 99%; mais alto para recortes de alto risco |
| Acurácia de aplicabilidade da política | Casos que usam a versão e a janela corretas da política ÷ casos rotulados | ≥ 99.5%; uma divergência desativa as recomendações |
| Taxa de recomendações sem suporte | Recomendações sem evidências verificadas ÷ recomendações auditadas | Zero em regressão; quarentena em produção |
| Taxa de substituição humana | Recomendações alteradas pelo revisor ÷ recomendações revisadas | Tendência por recorte; investigar um 2× sustentado sobre a linha de base |
| Taxa de escalonamento e abstenção | Casos de revisão ou de mais informações ÷ casos elegíveis | Uma faixa aprovada; ler junto com as falsas liberações |

Tabela 1: Métricas de resultado de negócio para o fluxo do I-9, com exemplos de critérios de liberação. As metas do artigo são ilustrativas, não resultados observados. Cada equipe deriva as suas a partir do custo de errar no próprio fluxo. O que importa é que um número exista, esteja escrito e bloqueie uma liberação quando se mover na direção errada.

### Métricas como funções de aptidão
As métricas fazem mais do que reportar. Elas condicionam a promoção, da mesma forma que funções de aptidão (fitness functions) condicionam características arquiteturais na arquitetura evolutiva. Antes que qualquer modelo, prompt, índice de recuperação, regra de política ou extrator seja promovido, o conjunto de testes dourado é executado contra as duas versões. O valor de negócio fica ao lado desses números: horas de revisão economizadas contra o custo de tokens e de infraestrutura, e o tempo até a resolução.

> ❌ **Antipadrão — promover com base na acurácia agregada:** liberar porque a acurácia geral melhorou. **Por que as pessoas fazem isso:** a acurácia é o número de destaque e é fácil de comparar. **Consequência:** o exemplo do artigo mostra a acurácia subindo de 94% para 96% enquanto a taxa de inversão na fronteira de decisão sobe de 0.6% para 3.8%, o que não é uma mudança digna de liberação para este fluxo. **Correção:** condicionar a liberação às métricas de fronteira, e não apenas à média.

### Escalonamento é uma condição definida
A evidência obrigatória ausente retorna NEEDS_MORE_INFORMATION. Evidência conflitante, aplicabilidade de política não resolvida e falha de verificação são direcionadas para HUMAN_REVIEW. Uma conclusão não suportada do modelo é bloqueada. O sistema nunca escalona porque o modelo parece incerto. Ele escalona porque uma condição definida foi atendida. É isso que torna a taxa de escalonamento um sinal em que se pode agir, e não uma impressão.

> ❌ **Antipadrão — ler a queda da taxa de revisão como melhoria:** tratar menos revisões humanas como eficiência. **Por que as pessoas fazem isso:** uma taxa de revisão menor parece ganho de produtividade em um painel. **Consequência:** o exemplo do artigo mostra o escalonamento caindo de 12% para 3% enquanto as falsas liberações aumentam, de modo que o sistema se tornou mais autônomo e menos confiável. **Correção:** ler a taxa de escalonamento junto com a taxa de falsa liberação e tratar a supervisão humana como um controle de risco.

## 6. Observabilidade e governança do ciclo de vida
### Observabilidade que acompanha toda a trajetória
Latência, disponibilidade, uso de tokens e custo continuam importantes, mas informam sobre a infraestrutura de IA, e não sobre o sistema de negócio. A observabilidade deve acompanhar toda a trajetória da execução, e as convenções do OpenTelemetry para IA generativa padronizam a forma de capturá-la. As métricas da Tabela 1 também rodam continuamente em produção, segmentadas por tipo de documento, fluxo, versão da política, versão do modelo e tempo. A segmentação é o que as torna úteis: uma taxa de sucesso agregada de 99% pode esconder uma categoria de documento que falha em 8% das vezes.

> ❌ **Antipadrão — monitoramento apenas agregado:** acompanhar uma única taxa de sucesso geral. **Por que as pessoas fazem isso:** um número único é simples de plotar e de gerar alertas. **Consequência:** uma categoria com falhas desaparece dentro da média. **Correção:** segmentar cada métrica de negócio por tipo de documento, fluxo, versão da política e versão do modelo.

### O manifesto responde "por quê"
As métricas estabelecem que algo deu errado. O manifesto de decisão selado estabelece por quê. O manifesto é escrito uma vez e nunca revisado, de modo que o que ele diz sobre um caso em março continua dizendo o mesmo em novembro. O artigo apresenta a cadeia do ciclo de vida assim:

```text
Inputs → Extracted Facts → Retrieved Evidence → Policy Version →
Model / Prompt / Tool Versions → Verification Checks → Workflow Outcome → Reviewer Action
```
**O que isto faz:**
- Lista as etapas de uma decisão na ordem em que o sistema as percorre.
- Cada etapa é um ponto em que uma versão ou uma verificação pode ser registrada, de modo que a decisão possa ser rastreada.
- As setas mostram a ordem de dependência: etapas posteriores dependem das evidências e da política escolhidas antes.
- A cadeia é um registro do que aconteceu, e não uma afirmação sobre reexecutar o modelo.

Considere um revisor que relata que o sistema deixou passar uma inconsistência. Sem proveniência, a engenharia reexecuta o caso contra o modelo, o prompt, o índice e as políticas de hoje. O problema pode não se repetir, e nada fica estabelecido. Com o manifesto, a transação original pode ser reconstituída:

```text
Model v12 + Prompt v8 + Extractor v5 + Policy Rules v17 + Retrieval Index v31
  → HUMAN_REVIEW at 10:42:16 UTC
    Using these evidence passages and these validation checks
```
**O que isto faz:**
- Nomeia cada versão que moldou a decisão: modelo, prompt, extrator, regras de política e índice de recuperação.
- Informa o resultado (HUMAN_REVIEW) e seu horário em UTC, para que possa ser situado no tempo.
- A última linha, recuada, registra as evidências e as verificações usadas, para que o revisor veja a base da decisão.
- O bloco mostra que a decisão pode ser reconstituída no nível do sistema, mesmo que a execução não possa ser repetida.

> ❌ **Antipadrão — depurar reexecutando contra as versões de hoje:** explicar uma decisão antiga com o modelo, o prompt e as políticas atuais. **Por que as pessoas fazem isso:** reexecutar é o movimento padrão de depuração. **Consequência:** a reexecução reflete o sistema de hoje, de modo que a decisão original nunca é estabelecida. **Correção:** ler primeiro o manifesto selado para encontrar as versões e as evidências originais.

### Sinais que mudam o sistema
A observabilidade só se justifica quando os sinais mudam o sistema. O artigo dá quatro exemplos. Um pico de substituições para um tipo de documento adiciona esses casos ao conjunto de testes dourado. Uma divergência de versão da política acima de um limite desativa as recomendações automatizadas. Um aumento de inversões na fronteira após uma atualização aciona um rollback ou uma verificação mais rígida. Uma categoria que exige intervenção humana repetidamente ou é melhor ferramentada, ou é codificada de forma determinística, ou é removida do escopo do agente.

A síntese do artigo sobre essa mudança é: "Já não monitoramos se o modelo está funcionando. Medimos se o sistema permanece dentro dos limites que declaramos para ele."

## A dependabilidade agora é uma propriedade do sistema
### O modelo interpreta, o sistema verifica
Modelos probabilísticos não tornam obsoletos os princípios tradicionais de engenharia. Eles mudam onde a confiabilidade precisa ser criada. O sistema ao redor deve fornecer a garantia, por meio de limites de controle explícitos, fundamentação em fontes autoritativas, execução limitada, verificação, avaliação, supervisão humana e evidências rastreáveis. A versão resumida do artigo é: "O modelo interpreta. O sistema verifica. O humano mantém a autoridade onde o risco a exige."

### O Formulário I-9 é o exemplo, não o limite
O mesmo padrão se aplica sempre que um componente probabilístico está dentro de um fluxo cujas evidências, regras e tecnologia subjacente mudam em cronogramas independentes. O artigo cita seguros, saúde, serviços financeiros e apoio à decisão no setor público. O domínio muda as regras, mas não aquilo que a confiabilidade exige. O artigo associa isso de volta ao Artigo 15: vincular cada decisão a um contexto versionado e sensível ao tempo, qualificar cada mudança contra uma linha de base aprovada, falhar com segurança quando as evidências forem escassas e manter um registro que sobreviva ao modelo que o produziu.

### As perguntas a fazer
O artigo reformula as perguntas que as equipes devem fazer. Não "o modelo sempre dará a mesma resposta?", mas "o sistema consegue tolerar variação sem perder o controle sobre o resultado?". E quando algo dá errado: "conseguimos provar o que aconteceu, por que aconteceu e se permaneceu dentro do comportamento que concordamos em aceitar?"

## Referências
O artigo lista dez referências, todas por título e sem URLs. Elas são abordadas no plano de leitura ao final desta nota.

## 🔑 Modelos mentais
### Componente probabilístico dentro de uma estrutura de controle determinística
**O modelo:** o modelo é um componente de decisão, e o código ao redor é dono do estado, do roteamento, dos limites e do escalonamento.
**Como aplicar:** antes de adicionar capacidade ao modelo, pergunte quais decisões o código deve controlar e escreva essas regras como limites versionados e testáveis.

### Repetibilidade ≠ Correção ≠ Confiança
**O modelo:** três propriedades separadas. Repetibilidade é concordância entre execuções, correção é concordância com a verdade, e confiança é o quanto o sistema está seguro de si.
**Como aplicar:** reporte as três para qualquer etapa probabilística e nunca deixe um valor alto em uma delas substituir as outras.

### Garantia pontual versus garantia distribucional
**O modelo:** código determinístico promete um resultado por entrada. Um componente probabilístico só pode prometer um resultado aceitável pelo menos com uma parcela declarada do tempo, dentro de uma variação declarada.
**Como aplicar:** escreva a garantia distribucional junto com o dono do negócio, incluindo a parcela, a variação e as condições de escalonamento.

### O modelo interpreta, o sistema verifica
**O modelo:** o modelo lê e propõe, e o código determinístico, com autorização independente, decide se algo muda.
**Como aplicar:** para cada saída do modelo, identifique a etapa de validação que poderia rejeitá-la e garanta que nenhuma mudança de estado pule essa etapa.

## 🔑 Principais conclusões
- A confiabilidade vem de restringir o modelo dentro de um fluxo governado, com limites explícitos e testáveis, e não de torná-lo determinístico.
- Cada decisão precisa de um contexto versionado que cubra o snapshot, a data, o modelo, o prompt, as regras, o corpus de recuperação e a política de verificação.
- Um manifesto de decisão selado, gravado uma vez e endereçado por conteúdo, permite reconstituir um resultado original mesmo quando uma reexecução difere.
- Os critérios de liberação devem usar taxas de inversão na fronteira de decisão e métricas de resultado de negócio, porque uma acurácia geral melhor pode ainda assim ser pior para o fluxo.
- O escalonamento deve seguir condições definidas, e não a incerteza do modelo, e uma taxa menor de revisão humana só é boa se a taxa de falsa liberação se mantiver.
- Conjuntos de testes dourados devem dar peso à fronteira de decisão e ser reexecutados várias vezes, para que as taxas de inversão mostrem se um caso é estável.

## 🏛️ Para o Kenji
*Esta é a sua interpretação, não a do autor.* As ideias de manifesto selado e de gating se mapeiam sobre o trabalho de governança que você já conhece do watsonx.governance: elas são artefatos de governança tanto quanto de engenharia, e importam para as decisões de arquitetura que você é responsável por tomar. A questão que levantam é quem assina a taxa de inversão aceitável para uma classe de decisão pela qual você responde, e se a sua arquitetura registra contexto versionado suficiente para responder a um questionamento daqui a um ano.

## 📚 Plano de leitura
### A partir do artigo
- Nenhum com link. O corpo do artigo não cita URLs, e suas referências listam apenas títulos. A única URL na fonte é a própria página do artigo.

### Para aprofundar
- EU AI Act, Artigo 15 (Accuracy, Robustness and Cybersecurity): o texto regulatório por trás do requisito de "consistência".
- "Variation in LLM Recommendations in Challenging Inpatient Management Scenarios", Journal of General Internal Medicine, 2025: o estudo de instabilidade medida que o artigo cita.
- FDA, "Artificial Intelligence-Enabled Device Software Functions", rascunho de orientação, 2025: pede que os fabricantes caracterizem repetibilidade e reprodutibilidade.
- "A Statistical Framework for Evaluating Repeatability and Reproducibility of LLMs": o método por trás da medição com execuções reexecutadas, citado apenas pelo título.
- USCIS, M-274 Handbook for Employers: a fonte autoritativa para as regras de documentos do Formulário I-9 no exemplo.
- OpenTelemetry, Semantic Conventions for Generative AI: como capturar a trajetória da execução.
- Ford, Parsons, Kua e Sadalage, Building Evolutionary Architectures, 2nd ed. (O'Reilly, 2022): a ideia de função de aptidão usada para condicionar promoções.
- Microsoft, AI Agent Orchestration Patterns; Google Cloud, Choose a Design Pattern for an Agentic AI System; Anthropic, Building Effective Agents: as três fontes de orientação por trás das seis áreas de controle.

## Conceitos
- [Human-in-the-loop](/pt-br/concepts/ai-ml/human-in-the-loop.md)
- [Abstenção](/pt-br/concepts/ai-ml/abstention.md)
- [Agente de IA](/pt-br/concepts/ai-ml/ai-agent.md)
- [Geração aumentada por recuperação (RAG)](/pt-br/concepts/ai-ml/rag.md)
- [Avaliação de modelos e métricas](/pt-br/concepts/ai-ml/model-evaluation.md)
- [MLOps e LLMOps](/pt-br/concepts/ai-ml/mlops-llmops.md)
- [Engenharia de contexto](/pt-br/concepts/ai-ml/context-engineering.md)
- [Idempotência](/pt-br/concepts/backend-systems/idempotency.md)
- [Circuit breaker](/pt-br/concepts/backend-systems/circuit-breaker.md)
- [Execução durável](/pt-br/concepts/backend-systems/durable-execution.md)
- [Falha silenciosa](/pt-br/concepts/backend-systems/silent-failure.md)
- [Injeção indireta de prompt](/pt-br/concepts/security/indirect-prompt-injection.md)
- [Observabilidade (logs, métricas, traces)](/pt-br/concepts/cloud-infra/observability.md)
- [Testes de software](/pt-br/concepts/software-engineering/software-testing.md)
- [Garantia distribucional](/pt-br/concepts/ai-ml/distributional-guarantee.md)
