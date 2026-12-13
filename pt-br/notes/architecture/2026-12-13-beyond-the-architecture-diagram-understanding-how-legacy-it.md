---
type: Article Summary
title: 'Além do Diagrama de Arquitetura: Entendendo como a Complexidade de TI Legada se Enraíza'
description: A complexidade de TI legada cresce a partir de escolhas passadas, feitas sob as pressões próprias de cada época, por isso o mapeamento precisa explicar como o parque de sistemas tomou forma.
resource: https://www.architectureandgovernance.com/uncategorized/beyond-the-architecture-diagram-understanding-how-legacy-it-complexity-takes-root
tags:
- architecture
- enterprise-architecture
- architecture-diagrams
- technical-debt
- application-portfolio
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-13T06:47:00-03:00'
sources:
- resource: https://www.architectureandgovernance.com/uncategorized/beyond-the-architecture-diagram-understanding-how-legacy-it-complexity-takes-root
  title: 'Beyond the Architecture Diagram: Understanding How Legacy IT Complexity Takes Root'
  author: Lisa Woodall
status: stable
source_url: https://www.architectureandgovernance.com/uncategorized/beyond-the-architecture-diagram-understanding-how-legacy-it-complexity-takes-root
source: Architecture & Governance Magazine
source_type: blog
published: '2026-12-09'
domain: architecture
subdomain: enterprise-architecture
concepts:
- architecture-diagrams
- technical-debt
- application-portfolio
selected_by: architecture
content: open
complete: 'yes'
lang: pt-br
translation_of: /notes/architecture/2026-12-13-beyond-the-architecture-diagram-understanding-how-legacy-it.md
notion_url: https://app.notion.com/p/435baf74172d81fcb17ad14da8655d91
---

## 🎯 Tese central
Mapear um parque de TI legado é necessário, mas o mapa só ajuda depois que você entende como cada sistema surgiu, porque os trade-offs de hoje se tornam o legado de amanhã.

## 🧭 Por que a autora escreveu
A autora parte de um CEO que pediu uma revisão forense do parque de TI, o que levou a um exercício de mapeamento de três meses e a um pôster A0 com 600 caixas. Ela argumenta que o quadro finalizado é onde a conversa mais útil começa, e que os roadmaps de IA estão prestes a acrescentar muitas caixas novas. Se ela estiver certa, um roadmap de simplificação deve ser avaliado pela sua capacidade de reduzir as causas da complexidade, e não pela aparência organizada do diagrama.

## Abertura (sem título no original)
A autora pergunta qual é o maior diagrama já pendurado em uma parede (o dela tinha 600 caixas). Arquitetos têm a sua própria versão: uma pessoa sênior pergunta "o que temos, afinal?", e o arquiteto corre atrás de donos e custos até que o parque caiba em uma página. Ela diz que arquitetos são bons nessa parte, mas que a conversa mais interessante começa depois que o quadro está pronto, e que essa conversa costuma ser pulada. Com a IA "entrando em tantos roadmaps", escreve ela, "estamos prestes a desenhar muitas caixas novas".

O trecho é um extrato do livro dela, *Whatever Next?*. Ele vem de Rewire, "uma das The Five Human Lenses of Transformation™", e começa com um CEO.

### The Five Human Lenses of Transformation
O livro organiza suas ideias por meio de cinco lentes, e este extrato vem de Rewire. O artigo nomeia as outras quatro como Reflect, Reimagine, Reframe e Reconnect, e diz que elas "tratam do que cerca o diagrama: as conversas que evitamos e as pessoas que convivem com o que projetamos". O artigo não define as lentes com mais detalhes, então trate-as como o framework próprio da autora e como sinalizações para o livro, não como um método padrão. Ela descreve Rewire como a lente em que arquitetos vão se sentir mais em casa.

## Extrato de Whatever Next?
O CEO tinha voltado de um cargo em um grupo e acreditava que sistemas legados eram um risco estratégico, não apenas dívida técnica. Ele disse: "Precisamos de uma revisão forense do nosso parque de TI. Replataformar. Simplificar. Resolver isso de uma vez por todas." Disse também que "todo sistema guarda algum tipo de dado, ligado a algum tipo de processo de negócio", e que "o legado vai nos segurar se formos sérios quanto à inovação".

### O legado como risco estratégico
A convicção do CEO é a premissa de todo o exercício. Dívida técnica é o custo futuro de atalhos anteriores; aqui o CEO trata o parque como um risco de negócio que limita a inovação, e é por isso que a revisão cobre o parque inteiro e não apenas uma base de código.

> 🔎 Contexto adicional: Dívida técnica é o custo extra futuro criado ao escolher uma solução rápida agora em vez de uma melhor. O artigo usa o termo apenas de passagem, na formulação "não apenas dívida técnica".

### Mapeamento de capacidades do parque
O mandato se transformou em um deep dive de três meses no qual "centenas de sistemas foram codificados em capacidades, mapeadas para funções de negócio e avaliadas quanto a propriedade, risco e custo". O mapeamento parte do que o negócio faz e depois pergunta quais sistemas sustentam cada capacidade, quem é o dono deles e quanto custam. É esse passo que torna visíveis os sistemas órfãos e mal sustentados.

### O quadro A0 do parque
O parque foi colorido em uma impressão A0. Ela "acabou pendurada no escritório de todos os CEOs" e se tornou a âncora visual de um roadmap de simplificação em todas as unidades de negócio, que "expôs cada aplicação mal sustentada e cada serviço órfão". A autora trata o quadro como uma ferramenta de decisão, mas também como ponto de partida, não como ponto de chegada.

> 🔎 Contexto adicional: A0 é o maior formato padrão ISO, 841 × 1189 mm, então a impressão é um pôster do tamanho de uma parede.

> ❌ **Anti-padrão — Ignorar o histórico:** parar no quadro finalizado e perguntar apenas "o que temos?". **Por que as pessoas fazem isso (implícito):** o diagrama é a entrega visível. **Consequência:** a pergunta "como chegamos até aqui?" nunca é feita. **Correção:** depois do mapa, pergunte como cada sistema surgiu e quem o defendeu.

### Linha de base de um parque legado
A autora lista os pontos de dor de uma linha de base:

- as fronteiras borradas entre sistemas de propriedade do negócio e sistemas de propriedade de TI
- as armadilhas do "o que conta como aplicação?"
- os custos enterrados em contratos com fornecedores de preço fixo versus variável
- os fantasmas de sistemas do passado, rodando com premissas expiradas.

Ela chama esse entendimento de "inegociável": "você não consegue simplificar o que não tornou visível, não consegue replataformar o que não entende". Ela também alerta que "você não consegue lançar um novo futuro digital com credibilidade sem reconhecer a complexidade que ainda carrega".

> 🔎 Contexto adicional: Um contrato com fornecedor de preço fixo cobra um valor definido independentemente do uso, enquanto um contrato variável cobra pelo consumo. Os custos podem, portanto, estar dentro dos termos do contrato, e não em uma linha de custo evidente.

> ❌ **Anti-padrão — Migrar antes de mapear:** começar a replataformar ou simplificar antes que o parque seja entendido. **Por que as pessoas fazem isso:** o artigo não declara. **Consequência:** "você não consegue replataformar o que não entende", então a migração se apoia em suposições. **Correção:** invista em mapeamento antes de migrar.

### Conhecimento tácito e os limites das ferramentas
Por trás de cada sistema existe "um contrato, um contorno, ou um pedaço de conhecimento tácito que ninguém escreveu". A autora reconhece que as ferramentas melhoraram, "incluindo descoberta baseada em pesquisas e visualizações geradas automaticamente", mas diz que "nada disso substitui a necessidade de um entendimento profundo, liderado por pessoas". O trabalho é "exaustivo, mas necessário".

> ❌ **Anti-padrão — Ferramentas como substituto do entendimento:** confiar em descoberta baseada em pesquisas ou em visualizações geradas automaticamente como se produzissem entendimento. **Por que as pessoas fazem isso (implícito):** as ferramentas são rápidas e a saída parece completa. **Consequência:** contratos, contornos e conhecimento tácito não documentados continuam ocultos. **Correção:** combine as ferramentas com investigação profunda, liderada por pessoas.

### Mapear antes de migrar como postura
A autora diz que a lição foi "sobre postura", não sobre ferramentas ou processos: "A clareza para dizer: o legado não será ignorado. A coragem de investir em mapeamento antes de migrar. E a humildade de perceber que, mesmo agora, poucas pessoas conhecem a forma completa do parque." O artigo apresenta essas três qualidades como a postura necessária, mas não descreve como construí-las.

> 📋 **Checklist — Postura antes de um programa de legado**
> - [ ] Clareza: o legado não será ignorado.
> - [ ] Coragem: investir em mapeamento antes de migrar.
> - [ ] Humildade: mesmo agora, poucas pessoas conhecem a forma completa do parque.

*De Whatever Next?, de Lisa Woodall, páginas 140 a 142. © 2025 Lisa Woodall.*

### A Clear Tech Baseline
#### A imagem recorrente
A autora já viu essa imagem antes: "O diagrama espaguete. A paisagem caótica. Caixas demais. Linhas demais." Ela descreve um parque tecnológico com "sobreposição demais, sustentação de menos e nenhuma fonte única de verdade", e chama isso de "um rito de passagem corporativo". O ponto dela é que a imagem é comum, então vale a pena perguntar como ela surgiu.

#### Como a complexidade cria raízes
Cada caixa do diagrama "um dia teve um defensor. Um patrocinador. Um business case". O artigo lista os caminhos até a complexidade: correções para problemas urgentes; sistemas táticos que ficaram mais tempo do que deveriam; promessas de equipes de vendas; "plataformas estratégicas" que não escalaram; resquícios de fusões em que a integração foi "adiada. Indefinidamente."; ferramentas que serviam a uma unidade de negócio, mas não à empresa; e sistemas envelhecidos mantidos vivos porque "alguém, ano após ano, defendeu o argumento de não atualizar". A maioria deles foi criada por pessoas "enfrentando pressões parecidas com as que enfrentamos hoje".

> ❌ **Anti-padrão — Julgamento em retrospecto:** condenar decisões legadas do passado a partir do ponto de vista de hoje. **Por que as pessoas fazem isso:** o artigo diz que é "fácil" fazer isso. **Consequência:** a culpa substitui o aprendizado, e as restrições que moldaram a escolha se perdem. **Correção:** tenha a história em mente e avalie as decisões com base nas informações e restrições da época.

#### Os trade-offs de hoje se tornam o legado de amanhã
O alerta da autora é que um roadmap pode repetir o problema: "vamos religar e redesenhar a mesma imagem em outra ferramenta, com caixas um pouco mais brilhantes e linhas um pouco mais emaranhadas".

> ❌ **Anti-padrão — Podar os galhos:** remover sintomas visíveis sem tratar a causa raiz. **Por que as pessoas fazem isso:** o artigo não declara; subentende-se que os galhos visíveis são mais fáceis de ver e de cortar. **Consequência:** a complexidade volta a crescer de outra forma. **Correção:** trate a raiz, não apenas os galhos.

> 📋 **Checklist — Pare antes de aprovar um roadmap de simplificação**
> - [ ] Estou criando coerência ou apenas mudando a complexidade de lugar?
> - [ ] Estou tratando a raiz, ou apenas podando os galhos?
> - [ ] Isso vai ajudar a próxima pessoa no meu papel ou vai deixá-la com mais nós para desatar?

A autora encerra a seção com: "Não basta limpar e religar o passado. Crie um caminho que o futuro não precise limpar depois."

## Escolha uma caixa
O artigo sugere escolher a caixa de que todo mundo reclama, descobrir quem a defendeu e perguntar o que essa pessoa esperava e o que estava acontecendo quando ela disse sim. A autora prevê que essa conversa vai revelar mais do que o diagrama. Em seguida, pede que você considere a última coisa que o comitê de arquitetura aprovou: "Quem estará diante dessa caixa daqui a dez anos, e o que você gostaria que essa pessoa soubesse?" Termina apontando para o livro, que cobre as outras quatro lentes e as conversas e pessoas em torno do diagrama.

## 🧠 Modelos mentais
### Os trade-offs de hoje se tornam o legado de amanhã
**O modelo:** cada escolha de design é feita sob as pressões de sua época e se torna uma restrição para as pessoas que vêm depois.
**Como aplicar:** ao aprovar uma mudança, pergunte o que ela vai deixar para a próxima pessoa no papel desatar.

### Você não consegue simplificar o que não tornou visível
**O modelo:** a visibilidade é pré-condição para a mudança: sistemas não mapeados não podem ser simplificados, e sistemas não documentados não podem ser replataformados.
**Como aplicar:** antes de qualquer migração, estabeleça a linha de base, incluindo donos, custos, contratos e o conhecimento tácito por trás de cada sistema.

### Coerência, não rotatividade
**O modelo:** um roadmap deve criar coerência em vez de mover a complexidade de um lugar para outro, e deve tratar a raiz, não os galhos.
**Como aplicar:** faça as três perguntas do checklist antes de aprovar o roadmap.

## 🔑 Principais aprendizados
- Mapear o parque responde "o que temos?", mas a autora argumenta que a pergunta mais útil é "como chegamos até aqui?".
- Cada sistema legado um dia teve um defensor, um patrocinador e um business case, então decisões passadas devem ser avaliadas com base nas pressões de sua época.
- O CEO enquadrou o legado como risco estratégico que travaria a inovação, não apenas como dívida técnica.
- Contratos, contornos e conhecimento tácito ficam por trás dos sistemas e muitas vezes não são documentados, então as ferramentas não substituem o entendimento liderado por pessoas.
- Mapear antes de migrar: "você não consegue replataformar o que não entende".
- Teste um roadmap com três perguntas: coerência ou rotatividade, raiz ou galho, e se ele ajuda ou sobrecarrega a próxima pessoa.
- A autora espera que roadmaps de IA acrescentem muitas caixas novas; redesenhar a mesma bagunça em uma ferramenta nova não a reduz.

## 🏗️ Lente de arquitetura
| Aspecto | Neste artigo |
|---|---|
| Domínios de arquitetura (TOGAF) | Negócio: capacidades, sistemas de propriedade do negócio versus de propriedade de TI, unidades de negócio. Aplicação: o inventário de sistemas, "o que conta como aplicação?", replataformação e simplificação. Tecnologia: o cabeçalho "Clear Tech Baseline" e a replataformação, tocados de leve. Dados: apenas de passagem ("todo sistema guarda algum tipo de dado"). |
| Escopo | Corporativo: o parque inteiro, um roadmap em todas as unidades de negócio e um pôster pendurado no escritório de todos os CEOs. |
| Stakeholders e preocupações (concerns) | CEO: legado como risco estratégico e barreira à inovação. Arquitetos: tornar o parque visível e conduzir o roadmap. Defensores e patrocinadores de sistemas passados (implícito): por que os financiaram. Aprovadores de roadmap e a próxima pessoa no papel: coerência, causas-raiz e complexidade herdada. Donos de contratos com fornecedores (implícito): custos escondidos na estrutura contratual. |
| Frameworks e notações | Nenhum citado. A autora se refere ao próprio framework, The Five Human Lenses of Transformation™. A impressão A0 é um formato, não uma notação. |

### Decisões e trade-offs
- **Invista em mapeamento antes de migrar:** as opções são começar a replataformar e simplificar de imediato, ou mapear o parque antes. A autora recomenda mapear primeiro, o que foi um exercício de três meses e "exaustivo", e argumenta que migrar sem entendimento é andar às cegas. O custo é tempo e esforço humano sustentado.
- **Entendimento liderado por pessoas acima de ferramentas:** as opções são confiar em descoberta baseada em pesquisas e visualizações geradas automaticamente, ou acrescentar um entendimento profundo, liderado por pessoas. A autora diz que as ferramentas ajudam, mas "nada disso substitui" o entendimento humano. O custo é um trabalho mais lento e intensivo em pessoas.
- **Legado como risco estratégico, não apenas dívida técnica:** este é o enquadramento do CEO, que o artigo apresenta sem contestação. O artigo não pondera quanto custa essa revisão mais ampla, em todo o negócio, comparada a uma correção apenas de engenharia.
- **Manter, descontinuar ou investir:** o artigo apresenta essa escolha, mas não oferece uma regra de decisão, apenas três perguntas para parar e fazer. O custo é que o julgamento permanece com quem aprova.

### Fundamentos em que se apoia
- [Capacidade de negócio](/pt-br/foundations/business-capability.md) — A expressão "codificados em capacidades, mapeados para funções de negócio" do artigo usa a capacidade como unidade do mapa do parque, o que corresponde à definição de trabalho.
- [Arquitetura Empresarial (EA)](/pt-br/foundations/enterprise-architecture.md) — A visão do parque inteiro e o roadmap que abrange todas as unidades de negócio são escopo corporativo, consistente com a definição.
- [Arquitetura de Aplicações](/pt-br/foundations/application-architecture.md) — O artigo usa "aplicação" no sentido cotidiano de qualquer sistema e pergunta "o que conta como aplicação?", o que é mais solto do que o foco do fundamento em como as aplicações são estruturadas e interagem.

## 🏛️ Para o Kenji
*Esta é a sua interpretação, não a da autora.* As perguntas de mapeamento e de aprovação de roadmap se aplicam diretamente ao trabalho de portfólio que um Staff Architect lidera, e o ponto sobre IA sugere que decisões de governança de IA vão acrescentar caixas a parques que já estão emaranhados. O ângulo do MBA é governança e estratégia: quais decisões passadas agora funcionam como restrições. A pergunta que ele levanta para você é: quando o seu comitê aprovar a próxima plataforma de IA, o que um futuro arquiteto precisaria saber para entender como ela foi escolhida?

## 📚 Plano de leitura
### A partir do artigo
- [Whatever Next? está disponível na Amazon](https://www.amazon.co.uk/dp/B0FT793B7L) — O livro completo, onde a autora desenvolve o extrato e as outras lentes.
### Para ir além
- Rationalização de portfólio de aplicações — Como as equipes decidem o que manter, replataformar, consolidar ou desativar, que é a questão de roadmap que o artigo levanta.
- As outras quatro lentes (Reflect, Reimagine, Reframe, Reconnect) — O artigo diz que elas cobrem as conversas e pessoas em torno do diagrama.

## 🔗 Conceitos
- [Diagramas de arquitetura e design orientado por diagramas](/pt-br/concepts/architecture/architecture-diagrams.md)
- [Dívida técnica](/pt-br/concepts/software-engineering/technical-debt.md)
- [Portfólio de aplicações](/pt-br/concepts/architecture/application-portfolio.md)
