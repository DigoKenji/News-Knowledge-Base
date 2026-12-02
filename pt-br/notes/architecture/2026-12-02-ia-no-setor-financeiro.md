---
type: Article Summary
title: IA no setor financeiro
description: IA no setor financeiro só escala quando custo, retorno, dados, segurança e infraestrutura são acompanhados juntos, e não depois do fato.
resource: https://mitsloanreview.com.br/ia-no-setor-financeiro/
tags:
- architecture
- finops
- cloud-computing
- artificial-intelligence
- quality-attributes
- security-controls
- data-governance-quality
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-02T06:47:00-03:00'
sources:
- resource: https://mitsloanreview.com.br/ia-no-setor-financeiro/
  title: IA no setor financeiro
  author: MIT Sloan Management Review Brasil
status: stable
source_url: https://mitsloanreview.com.br/ia-no-setor-financeiro/
source: MIT SMR Brasil
source_type: blog
published: '2026-11-27'
domain: architecture
subdomain: enterprise-architecture
concepts:
- finops
- cloud-computing
- artificial-intelligence
- quality-attributes
- security-controls
- data-governance-quality
selected_by: architecture-lane (PC run)
content: member-session
complete: 'yes'
notion_url: https://app.notion.com/p/42abaf74172d8133aaecd5d71a703edc
foundation_candidates:
- return on investment
- cost allocation
- guardrail
lang: pt-br
translation_of: /notes/architecture/2026-12-02-ia-no-setor-financeiro.md
---

## 🎯 Tese central
Escalar IA em uma instituição financeira depende menos de construir modelos do que de saber quanto custa cada carga de trabalho de IA, que retorno ela produz e se dados, infraestrutura e segurança conseguem crescer junto com ela.

## 🧭 Por que o autor escreveu
O artigo parte do fato de que a IA cria novas opções de inovação, mas transformar projetos em resultados duradouros exige saber quanto eles custam e como os recursos são consumidos. Se a tese estiver certa, os bancos devem tratar a visibilidade de custos e a medição de valor como parte da entrega de IA, e não como uma etapa financeira que vem depois.

## Inovação precisa de parceiros, e visibilidade de custo precisa vir junto
O artigo começa dizendo que a IA amplia o que as empresas podem inovar, mas que construir soluções é só metade do trabalho. A execução também exige saber o preço da implementação, como os recursos são usados e o que eles retornam.

As parcerias são apresentadas como um acelerador. O artigo cita um texto de Pagani e Davenport na MIT Sloan Management Review (How AI Changes Partner Collaboration), cuja análise de mais de 1,000 sistemas de IA em uso real sugere que as organizações chegam a ideias melhores mais rapidamente quando trabalham com parceiros externos, e que a IA muda o que essas alianças entregam.

### Parcerias em rede e taxas de implantação
O autor se baseia no relatório The GenAI Divide: State of AI in Business 2025, do projeto MIT NANDA. Na amostra dele, soluções construídas com parceiros externos chegaram à implantação em cerca de 67% dos casos, contra 33% das soluções construídas internamente. O ponto é que a parceria é um padrão de entrega, não apenas uma escolha de fornecimento. O artigo não explica por que a diferença existe, e a composição da amostra não é descrita aqui.

## IA em finanças: útil e cara de manter
O artigo descreve a IA já apoiando operações de crédito, atendimento ao cliente, gestão de risco e detecção de fraude em serviços financeiros. Em seguida, nomeia o outro lado da adoção: a instituição precisa controlar o investimento e entender quanto custa manter e expandir essas soluções.

### Custo operacional como preocupação de design
Rodar IA em escala significa pagar por computação, armazenamento e movimentação de dados continuamente, e não uma única vez. O artigo trata esse gasto recorrente como um problema de gestão que fica entre engenharia e finanças, justamente a lacuna que a disciplina de FinOps busca fechar.

## O caso Ouribank: do gasto sem explicação ao custo atribuível
Em 2023, o crescimento acelerado elevou os custos de infraestrutura do Ouribank em 147%. Sem recursos padronizados ou tags, o banco não conseguia saber quanto custava cada produto, calcular o ROI ou precificar serviços. Com o apoio da e-Core, lançou um projeto de FinOps.

O primeiro passo foi o diagnóstico: descobrir o que puxava o gasto e como esse consumo se relacionava com os produtos. A e-Core avaliou a maturidade de FinOps do banco e os custos operacionais em nuvem, encontrou recursos ociosos ou superdimensionados e identificou onde o armazenamento poderia acompanhar a frequência de acesso aos dados. A partir disso, foi estruturado um plano para ampliar o controle e apoiar o planejamento de investimentos.

### Atribuição de custos por meio de tags
Uma tag associa um recurso de nuvem a um produto e a um responsável. A cobertura de tags passou de zero para 94% dos recursos. Segundo o artigo, isso deu rastreabilidade ao banco, mostrou quais produtos tinham o uso mais intenso e identificou quem era responsável pela otimização. Com isso, o planejamento de investimentos, a precificação e a avaliação de retorno passaram a ter uma base.

> 🔎 Contexto adicionado: "Tagging" aqui significa rótulos de metadados em recursos de nuvem, que as plataformas de nuvem usam para agrupar e reportar gastos.

### Resultados relatados
O artigo relata economia de 60% em custos de nuvem, aumento de 18% em disponibilidade e capacidade de processamento, e um custo extra evitado estimado em até US$1 milhão até o fim de 2024. Esses números são os resultados do próprio banco, conforme relatados no artigo, e não foram verificados de forma independente aqui.

### Escopo do trabalho
A parceria cobriu diagnóstico, um plano de evolução e a disseminação de boas práticas entre as equipes. Classificar os gastos foi uma etapa central.

## Contexto de mercado: o gasto com IA agora faz parte do FinOps
O artigo cita o State of FinOps 2026, da FinOps Foundation, uma pesquisa com 1,192 profissionais que gerenciam mais de US$83 bilhões em gastos anuais com nuvem. A parcela que também gerencia gastos com IA subiu de 31% em 2024 para 63% em 2025 e chegou a 98% em 2026.

Em seguida, o artigo traz dados do setor bancário brasileiro. A Pesquisa Febraban de Tecnologia Bancária 2026 projeta R$50.4 bilhões em investimento em tecnologia neste ano, dos quais cerca de R$3 bilhões estão previstos para IA, analytics e big data. Ela informa que 84% das instituições já usam IA e IA generativa, e que 48% dos bancos veem ganhos na prevenção a fraudes. A citação do artigo sobre o tema é que o custo da tecnologia é real, mas o ROI no setor é forte por causa das fraudes.

## Sequência de decisões e o risco de pensar só em custo
O alerta central de Pereira é sobre a ordem das operações. As empresas habilitam projetos de IA primeiro e avaliam o ROI depois. Ele também observa que o acompanhamento orçamentário ainda olha para linhas de despesa, e não para iniciativas, de modo que ninguém consegue ver o que cada iniciativa retorna.

> ❌ **Antipadrão — Habilitar primeiro, medir o ROI depois:** Aprovar e lançar projetos de IA antes de haver uma linha de base de custo ou uma meta de retorno. **Por que as pessoas fazem isso:** Pressão para mostrar adoção e velocidade. **Consequência:** O gasto cresce sem como saber quais iniciativas se pagam, e cortes posteriores são feitos às cegas. **Correção:** Atribuir tags de custo e um retorno esperado a cada iniciativa antes da aprovação, e acompanhar contra eles.

> ❌ **Antipadrão — Orçamentar por linha de despesa, e não por iniciativa:** Acompanhar o gasto por categoria (nuvem, licenças, pessoal) em vez de pela iniciativa ou produto que ele atende. **Por que as pessoas fazem isso:** Estruturas orçamentárias e a contabilidade seguem categorias. **Consequência:** Decisões de investimento não podem ser ligadas aos resultados que compram. **Correção:** Mapear o gasto para iniciativas e produtos, como fez a atribuição por tags do Ouribank.

Pereira também alerta contra cortar custos isoladamente. Olhar para o custo sem a solução e o seu retorno pode levar a decisões que prejudicam o negócio. Ele defende um tratamento de ponta a ponta: a tecnologia deve ser avaliada pelo sentido financeiro que faz, porque toda escolha carrega um trade-off.

> ❌ **Antipadrão — Otimização só pelo custo:** Julgar o gasto com IA apenas pelo seu tamanho. **Por que as pessoas fazem isso:** Custo é o número mais fácil de ver e cortar. **Consequência:** Capacidades valiosas são cortadas, e a instituição perde o retorno que estava pagando. **Correção:** Avaliar o custo de cada carga de trabalho em relação à solução que ela sustenta e ao retorno que produz.

## Por que a maioria das organizações tem dificuldade de escalar
O artigo cita um levantamento da Gartner segundo o qual apenas 22% das organizações escalaram a IA em várias unidades de negócio ou adotaram uma abordagem AI-first, mesmo com o investimento continuando a crescer. O autor lê isso como evidência de que ir além de projetos isolados é a parte difícil.

Para Pereira, o ponto de partida para escalar são os dados e ativos que o banco já possui. O primeiro passo é usar esses dados de forma inteligente, combinado com FinOps, olhando o custo de ponta a ponta e atrelando a cibersegurança a essa visão. Ele descreve a combinação como uma fórmula de escala: a infraestrutura de nuvem é elástica e escalável, de modo que as equipes podem testar ideias e mudar de direção se uma falhar.

### Experimentos precisam de guardrails
Em serviços financeiros, a experimentação precisa acontecer junto com [controles de segurança](/pt-br/concepts/security/security-controls.md) e proteção de dados. Pereira diz que é preciso investir em segurança de ponta a ponta como guardrails para isso.

## Conclusão: escalar é combinar capacidade e responsabilização
O artigo conclui que expandir a IA depende da capacidade de construir e implantar soluções sabendo o custo de operá-las, acompanhando o retorno e garantindo que dados, infraestrutura e segurança cresçam junto com as soluções. Juntos, esses fatores transformam iniciativas isoladas em investimentos sustentáveis.

## 🧠 Modelos mentais
### Marque antes de escalar
**O modelo:** Todo recurso de nuvem deve carregar um rótulo que o vincule a um produto e a um responsável, para que o gasto possa ser lido como o custo de uma iniciativa específica.
**Como aplicar:** Antes de aprovar uma nova carga de trabalho de IA, defina suas tags, seu responsável e o retorno esperado, e reporte o gasto em relação a eles desde o primeiro mês.

### Habilite, meça e depois redirecione
**O modelo:** A infraestrutura elástica permite que as equipes testem uma iniciativa de IA a baixo custo e mudem de rumo se ela falhar, mas só se cada teste tiver uma linha de base de custo e uma meta de retorno.
**Como aplicar:** Rode experimentos com prazo definido e limites de custo e retorno acordados, e pare ou redirecione quando os limites não forem atingidos.

### Dados, FinOps e segurança como um único sistema
**O modelo:** Escalar a IA exige três coisas andando juntas: uso inteligente dos dados existentes, controle de custo de ponta a ponta e guardrails de segurança.
**Como aplicar:** Revise essas três dimensões juntas em cada gate de etapa, em vez de tratá-las como frentes de trabalho separadas.

## 🔑 Principais conclusões
- Na amostra da NANDA citada, soluções construídas com parceiros externos chegaram à implantação em cerca de 67% dos casos, contra 33% das construções internas.
- Os custos de infraestrutura em nuvem do Ouribank subiram 147% em 2023 porque o gasto não podia ser ligado a produtos, e por isso o banco iniciou um projeto de FinOps.
- Elevar a cobertura de tags de zero para 94% dos recursos deu ao banco rastreabilidade, permitindo o cálculo de ROI e a precificação de serviços.
- O artigo relata uma redução de 60% nos custos de nuvem, um ganho de 18% em disponibilidade e capacidade de processamento, e até US$1 milhão em custo evitado até o fim de 2024.
- Pereira argumenta que as empresas habilitam projetos de IA antes de avaliar o ROI, e que os orçamentos acompanham linhas de despesa em vez de iniciativas.
- Cortar custos sem olhar para a solução e seu retorno pode prejudicar o negócio, por isso custo e valor devem ser avaliados juntos.
- Apenas 22% das organizações escalaram a IA entre unidades de negócio ou adotaram uma abordagem AI-first, segundo a Gartner, conforme citada no artigo.

## 🏗️ Lente de arquitetura
| Aspecto | No artigo |
|---|---|
| Domínios TOGAF | Negócio (investimento, iniciativas, ROI, precificação de produtos); Tecnologia (recursos de nuvem, disponibilidade, capacidade, tiering de armazenamento); Dados (uso inteligente dos dados existentes como base da escala, custo mapeado para produtos). Aplicação: os casos de uso de IA são citados, mas sua arquitetura não é discutida. |
| Escopo | Corporativo para o gasto em nuvem e o mapeamento de produtos em um banco; o artigo não descreve uma única solução em detalhe. |
| Stakeholders e preocupações | Planejadores financeiros e de investimento (ROI, linhas orçamentárias); donos de produto (precificação, responsabilização); equipes de nuvem e engenharia (recursos ociosos ou superdimensionados, otimização); líderes de segurança e proteção de dados (guardrails); executivos (escalar além dos pilotos). |
| Frameworks e notações | FinOps é citado (por meio da pesquisa e da prática da FinOps Foundation). Nenhuma notação de modelagem como TOGAF, ArchiMate, BPMN ou outra é citada. |

### Decisões e trade-offs
- **Parceiro versus construção própria:** O artigo apresenta parceiros externos como mais rápidos para implantar (67% contra 33% na amostra da NANDA) e cita o uso da e-Core pelo Ouribank. Não discute os custos de depender de um parceiro.
- **Habilitar projetos primeiro versus avaliar o ROI primeiro:** O artigo critica o habilitar primeiro e recomenda vincular o investimento a um retorno mensurável. O custo de atrasar projetos para construir uma linha de base não é discutido.
- **Cortar custo versus investir por valor:** Pereira alerta contra cortes apenas por custo e defende julgar cada escolha pelo retorno que produz. Ele reconhece o trade-off, mas não o quantifica.
- **Velocidade de experimentação versus controles de segurança:** A nuvem elástica permite testar e redirecionar, enquanto serviços financeiros exigem guardrails junto aos experimentos. O artigo não detalha como esse equilíbrio é definido.
- **Meta de cobertura de tags:** A cobertura chegou a 94%, e não a 100%. O artigo não explica como os 6% restantes são tratados nem quanto custaria fechar a lacuna.

### Fundamentos em que se apoia
- [Arquitetura Empresarial](/pt-br/foundations/enterprise-architecture.md) — O artigo usa esse escopo para conectar decisões de investimento, custo e retorno em um banco inteiro, e não em um único sistema.
- [Arquitetura de Negócio](/pt-br/foundations/business-architecture.md) — A atribuição por tags mapeia o gasto em nuvem para produtos e responsáveis, uma visão do custo de tecnologia pelo lado de negócio, que o artigo trata como central.
- [Arquitetura de Tecnologia](/pt-br/foundations/technology-architecture.md) — O caso Ouribank trabalha com serviços e componentes de nuvem (recursos ociosos, camadas de armazenamento, disponibilidade), que esta definição cobre.
- [Domínio de arquitetura](/pt-br/foundations/architecture-domain.md) — O artigo abrange preocupações de negócio, tecnologia e dados, o que corresponde à divisão em quatro domínios.
- [Capacidade de negócio](/pt-br/foundations/business-capability.md) — O artigo mapeia o gasto para produtos e iniciativas, e não para capacidades, então estende esta definição apenas de forma frouxa.

## 🏛️ Para o Kenji
Onde se aplica: em um papel de Staff Architect, a atribuição por tags e o mapeamento de custo para produto descritos aqui são uma forma concreta de tornar rastreáveis as decisões de investimento em arquitetura, o que combina com as partes de arquitetura de negócio e governança do seu MBA. A conclusão do artigo também sugere uma pergunta para o seu próprio portfólio: antes de aprovar a próxima carga de trabalho de IA, qual produto é o dono dela, quanto custa operá-la por mês e qual retorno é esperado? Esta é minha interpretação, não a do autor.

## 📚 Plano de leitura
### Do próprio artigo
- O texto do artigo não cita links. Suas duas fontes externas são citadas apenas pelo título; veja abaixo.

### Para aprofundar
- How AI Changes Partner Collaboration (Margherita Pagani e Thomas H. Davenport, MIT Sloan Management Review) — a fonte do argumento sobre parcerias e da análise de mais de 1,000 sistemas de IA.
- The GenAI Divide: State of AI in Business 2025 (projeto MIT NANDA) — a fonte da comparação de implantação de 67% versus 33%.
- State of FinOps 2026 (FinOps Foundation) — a pesquisa por trás dos percentuais de gasto com IA.
- Pesquisa Febraban de Tecnologia Bancária 2026 — os dados brasileiros de investimento bancário e adoção de IA.
- Prática de FinOps e tagging para alocação de custos de nuvem — contexto de fundo para o caso Ouribank.

## 🔗 Conceitos
- [FinOps e custo de nuvem](/pt-br/concepts/cloud-infra/finops.md)
- [Computação em nuvem](/pt-br/concepts/cloud-infra/cloud-computing.md)
- [Inteligência artificial](/pt-br/concepts/ai-ml/artificial-intelligence.md)
- [Atributos de qualidade e trade-offs](/pt-br/concepts/architecture/quality-attributes.md)
- [Controles de segurança](/pt-br/concepts/security/security-controls.md)
- [Governança de dados e qualidade de dados](/pt-br/concepts/data/data-governance-quality.md)
