---
type: Article Summary
title: Os CIOs devem esperar pela IA agêntica antes de substituir seu ERP?
description: Esperar pela maturidade da IA antes de substituir um ERP é uma escolha cara; financie agora as bases de dados, processos e pessoas,
  depois modernize em fases.
resource: https://www.cio.com/article/4255835/should-cios-wait-for-agentic-ai-before-replacing-their-erp.html
tags:
- architecture
- application-architecture
- data-governance-quality
- human-in-the-loop
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-05T06:47:00-03:00'
sources:
- resource: https://www.cio.com/article/4255835/should-cios-wait-for-agentic-ai-before-replacing-their-erp.html
  title: Should CIOs wait for agentic AI before replacing their ERP?
  author: Charlotte McCormick
status: stable
source_url: https://www.cio.com/article/4255835/should-cios-wait-for-agentic-ai-before-replacing-their-erp.html
source: CIO.com
source_type: blog
published: '2026-12-03'
domain: architecture
subdomain: application-architecture
concepts:
- data-governance-quality
- human-in-the-loop
- attack-surface
- architecture-governance
selected_by: architecture-lane
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/42dbaf74172d817f9570c0b26869e467
foundation_candidates:
- enterprise-resource-planning-erp
- legacy-system
- forward-deployed-engineer
lang: pt-br
translation_of: /notes/architecture/2026-12-05-should-cios-wait-for-agentic-ai-before-replacing-their-erp.md
---

## 🎯 Tese central
Esperar que a IA agêntica amadureça antes de substituir um ERP envelhecido não é uma escolha neutra: isso mantém o negócio exposto a riscos que ele já carrega e bloqueia a base de dados e de processos da qual qualquer capacidade futura de IA depende. Por isso, os CIOs devem financiar essas fundações agora e modernizar em fases.

## 🧭 Por que o autor escreveu o texto
O autor parte de uma empresa industrial que pausou a substituição do seu ERP um ano antes para esperar que a IA amadurecesse, e que continua esperando enquanto o mercado avança. Se a tese estiver certa, a pergunta do CIO muda de "quando a IA estará pronta?" para "o que podemos financiar agora que compense em qualquer cenário de IA, e em que ordem?"

## Pensando em esperar que a IA se estabilize antes de substituir seu ERP? Talvez você queira colocar seus dados e processos em ordem enquanto seus concorrentes não estão olhando.

O artigo começa com um fabricante que suspendeu a busca por um substituto para seu ERP, "dizendo que estava esperando a IA amadurecer antes de se comprometer com milhões de dólares em uma reformulação de plataforma". O comentário do autor é curto: "Ainda está esperando". Enquanto isso, o mercado não parou. Quando os custos de commodities mudam e a liderança precisa atualizar preços, ou quando gargalos inesperados aparecem na cadeia de suprimentos, a empresa não consegue agir com rapidez suficiente. Ela opera sistemas antigos on-premises, com integrações que não rodam em tempo real, e seus concorrentes chegam primeiro aos dados operacionais.

### Modernização de ERP
> 🔎 Contexto adicional: Um ERP (enterprise resource planning, ou planejamento de recursos empresariais) é o sistema central de negócio que guarda os registros financeiros, de compras, de estoque e de operações de uma empresa. Substituí-lo é um programa de vários anos que afeta quase todos os processos de negócio.

O autor diz que, em conversas com clientes da Argano, uma pausa "quase sempre começa com incerteza genuína". A primeira pergunta é se a arquitetura estará obsoleta até a entrada em produção: "Ninguém sabe do que a IA será capaz daqui a seis meses", e "uma modernização fundamental de ERP leva um ano ou mais". A segunda é o custo: "Se a IA continua acelerando a tecnologia, o projeto não vai ficar mais barato no ano que vem?". O autor chama isso de "uma conversa de dois para um" e diz que as duas metades apontam para a espera.

### Esperar nunca é neutro
O autor reconhece que pausar "parece cauteloso e financeiramente sensato". O argumento é que esperar nunca é neutro. Quando uma organização pausa, ela faz uma escolha ativa de manter o negócio exposto aos riscos do ambiente atual e aos riscos "à espreita logo adiante".

## Cada mês no sistema antigo tem um preço

O tamanho dessa exposição depende de onde a arquitetura está hoje. Se a empresa roda um ERP on-premises ultrapassado, com suporte do fornecedor vencido, ou uma plataforma cujos prazos de manutenção se aproximam, então esperar vira "uma aposta de que nada quebra antes de você migrar". O autor diz que a aposta expõe a empresa em duas frentes: segurança e pessoas.

### Exposição de segurança de uma base legada
O autor escreve que "estamos em um mundo agêntico em que os eventos de cibersegurança estão aumentando", e que operar sobre uma base legada "simplesmente deixa seu perímetro vulnerável por mais tempo". Quanto mais tempo o sistema antigo permanece em serviço, mais tempo as fraquezas conhecidas dele continuam fazendo parte da superfície de ataque.

### Risco de dependência de pessoas-chave na força de trabalho
Ambientes antigos, diz o autor, "muitas vezes dependem de algumas pessoas-chave que customizaram o sistema por conta própria décadas atrás e são as únicas capazes de dar suporte a ele". Essa força de trabalho está se aposentando. Quando essas pessoas saem, o conhecimento institucional sai junto, o que "transforma a estabilidade básica do sistema em um passivo contínuo".

### Falha repentina e o dreno silencioso
Às vezes o atrito aparece de forma abrupta, por meio de "uma violação de segurança, ou uma falha súbita de hardware que obriga a equipe de TI a recorrer a mercados secundários como o eBay só para encontrar peças de reposição antigas que os fornecedores deixaram de fabricar há anos". Com mais frequência, o custo é "um dreno silencioso no seu balanço". Cada hora que o talento de engenharia gasta em correções temporárias de uma plataforma que a empresa terá de deixar "não gera patrimônio nenhum para a empresa".

> ❌ **Anti-padrão — remendar a plataforma que você precisa deixar:** Gastar tempo de engenharia em correções temporárias para um sistema legado que a empresa já planeja substituir. **Por que as pessoas fazem isso:** o sistema antigo ainda precisa rodar enquanto a substituição está parada (implícito no artigo). **Consequência:** o esforço não gera valor duradouro e drena o balanço silenciosamente. **Correção:** pare de adiar o trabalho de fundação e coloque a substituição em um plano financiado e faseado.

## Chegar em segundo só funciona se você ainda puder dar o salto

O artigo enfrenta o argumento do segundo a entrar que muitos executivos usam para justificar a espera: "deixar os adotantes iniciais absorverem os primeiros golpes, testar a ponta da tecnologia e tropeçar nas partes difíceis". Quando o mercado se estabiliza, o retardatário entra, aprende com os erros dos outros e ultrapassa o restante. O autor aceita a teoria, mas acrescenta a condição: "dar um salto à frente exige uma superfície estável de onde saltar".

### Vantagem do segundo a entrar
A vantagem do segundo a entrar é a ideia de que entrar em um mercado depois que os adotantes iniciais já pagaram o custo da experimentação pode ser mais barato e mais bem informado. No artigo, ela só funciona se o retardatário já tiver uma base sólida para agir. Sem essa base, a vantagem se transforma em uma espera mais longa, sem como agir rapidamente quando o mercado estiver pronto.

> ❌ **Anti-padrão — presumir que você poderá saltar depois:** Tratar uma pausa como estratégia para ultrapassar mais tarde enquanto o núcleo continua fragmentado. **Por que as pessoas fazem isso:** a vantagem do segundo a entrar é "uma premissa estratégica atraente" que poupa a organização de riscos iniciais. **Consequência:** sem "onde pousar", a empresa não consegue inovar com rapidez suficiente quando o mercado se mover. **Correção:** construa uma fundação modernizada e dados estruturados em que você possa confiar antes de esperar dar o salto.

### Aplicações fragmentadas e dados presos
O autor escreve que "se suas aplicações centrais estão fragmentadas e seus dados estão presos em silos desconectados, não há onde pousar". Sem uma fundação modernizada e dados estruturados confiáveis, a empresa não consegue se mover no ritmo de que precisa.

### Talento
Os efeitos aparecem primeiro nas contratações. Profissionais qualificados querem desenvolver competências que "vão importar pela próxima década". Trazê-los para "uma pilha tecnológica ultrapassada" torna as contratações de alto nível "substancialmente mais difíceis". Equipes em sistemas antigos passam os dias em "sobrecarga administrativa manual", em vez de lidar com desafios empresariais complexos.

### Expectativas dos clientes
O autor observa que os clientes não avaliam o negócio pelo roadmap interno. Sua experiência diária com IA é "responsiva, fluida e intuitiva", e os compradores levam essas expectativas para cada transação. Se as operações centrais não acompanham, o atrito aparece como "prazos de entrega em queda e compromissos de entrega não cumpridos". Quando um concorrente moderniza primeiro e unifica seus dados, "os compradores naturalmente migrarão para onde fazer negócio é mais fácil".

> ❌ **Anti-padrão — decidir apenas com base na prontidão interna:** Julgar a modernização só pelo orçamento deste trimestre, pelo grau de sobrecarga das equipes ou pelo quanto a organização se sente pronta internamente. **Por que as pessoas fazem isso:** o artigo diz que a discussão é "quase sempre voltada para dentro", então essas objeções surgem primeiro. **Consequência:** a empresa ignora o custo do atraso para o cliente, que aparece como prazos de entrega mais longos e entregas perdidas. **Correção:** pese o impacto no cliente na decisão, como faz a priorização do artigo.

## O que construir enquanto a tecnologia se assenta

O autor enfatiza que a modernização "não é uma proposta de tudo ou nada". Um CIO não precisa substituir todos os sistemas legados de uma vez. O método sugerido pelo artigo é priorizar o trabalho avaliando "impacto, complexidade e risco operacional".

### Adiar o que não toca clientes ou suprimentos
O autor argumenta que "um sistema financeiro de back-end é seguro para adiar se ficar isolado de pontos de contato dinâmicos com clientes e de redes de suprimento de rápida mudança". A lógica é que "se uma aplicação não governa diretamente a velocidade do atendimento ao cliente ou a capacidade de adaptação ao mercado, colocá-la mais abaixo no roadmap é perfeitamente razoável". O autor apresenta isso como um argumento que "você poderia fazer", portanto é um adiamento condicional, e não uma regra geral.

### Financiar as fundações que compensam em qualquer plataforma
O autor sustenta que "esperar por uma tecnologia que ainda não chegou é uma distração". A abordagem prática é financiar capacidades fundamentais que entregam valor "independentemente de quais plataformas de IA acabarem dominando". O artigo cita três.

### Fundação de dados
> 🔎 Contexto adicional: Governança de dados significa definir responsabilidades, políticas e padrões sobre como os dados são gerenciados e usados, para que possam ser confiáveis.

A primeira fundação é a de dados. A empresa precisa "organizar, padronizar e governar" os dados operacionais até que o negócio possa usá-los com confiança. O autor escreve que "cada capacidade autônoma, cada previsão preditiva e cada automação de fluxo de trabalho depende de dados estruturados em que você pode confiar". Se essa fundação for instável, "ferramentas autônomas não conseguem ajudar você".

### Inventário honesto dos processos de negócio
A segunda prioridade é "um inventário honesto dos seus processos de negócio". Mesmo uma avaliação simples, comparada às melhores práticas do setor, mostra onde os fluxos de trabalho sofrem gargalos e onde as operações precisam mudar. A partir daí, a empresa pode desenhar um estado futuro realista, incluindo "os domínios operacionais específicos em que os humanos talvez não precisem mais se envolver em etapas mecânicas rotineiras".

### Pessoas e cibersegurança
Como "mudanças de processo acabam afetando as pessoas", a terceira prioridade é preparar a organização. A liderança executiva precisa alinhar a visão estratégica, e o RH precisa planejar "requalificação, treinamento cruzado e realocação da força de trabalho". Junto com uma postura de cibersegurança mais forte, o autor diz que essas são "inversões fundamentais que rendem dividendos em qualquer cenário tecnológico".

### Apresentando o roadmap ao conselho
> ❌ **Anti-padrão — vender o futuro em excesso:** Apresentar a IA autônoma como uma substituição iminente do software empresarial atual, ou desconsiderar a cautela do conselho. **Por que as pessoas fazem isso:** os conselhos "ouvem manchetes sobre tecnologia autônoma mudando o software empresarial da noite para o dia", e a pressão para responder é forte. **Consequência:** o roadmap perde credibilidade junto às pessoas que precisam financiá-lo. **Correção:** apresentar "uma transformação faseada que atende o negócio onde ele está hoje", baseada na "realidade do negócio, e não no hype tecnológico".

O artigo oferece dois pontos de partida. Para uma empresa com um núcleo legado no fim de vida útil, a primeira etapa é "modernizar essa fundação para que o negócio possa operar de forma confiável". Para uma empresa que já migrou suas cargas centrais para a nuvem e colocou ferramentas de produtividade nos fluxos de trabalho dos funcionários, a conversa passa a ser "e agora, o que vem a seguir?". A partir daí, a empresa examina o negócio "fluxo de trabalho por fluxo de trabalho, começando pelos processos de maior impacto", e introduz capacidades autônomas de forma sistemática. O autor diz que esse enquadramento permite à liderança enxergar tanto "os passivos operacionais de ficar parado" quanto o valor entregue em cada marco.

## O pioneiro e a empresa que ainda espera

Conselhos muitas vezes resistem aos cronogramas de modernização apontando a volatilidade do mercado. Eles viram empresas que se apressaram em experimentos iniciais de IA generativa "há um ano" ver essas iniciativas estagnarem, e algumas estão agora "silenciosamente arquivando grandes partes desse trabalho". O autor chama esse ceticismo de "justo" e concorda que "avançar sem disciplina arquitetural pode ser um erro caro".

### O cliente pioneiro
O autor descreve uma empresa cliente que decidiu se modernizar na vanguarda. Ela se moveu rapidamente, encontrou arestas difíceis e descartou experimentos que "nunca verão a luz do dia". Perguntado se deveria ter esperado, o autor responde: "Não. Definitivamente não". Sua maturidade operacional agora a deixa "muito à frente" dos concorrentes que ficaram na arquibancada.

> ❌ **Anti-padrão — tratar a transformação como uma implantação técnica:** Ver a modernização como um rollout de software a ser concluído pela TI. **Por que as pessoas fazem isso:** o artigo não diz isso diretamente; é o enquadramento que o autor combate. **Consequência:** a mudança não chega à forma como o trabalho é feito. **Correção:** tratar a transformação "como uma evolução operacional", como fez o cliente pioneiro.

### Evolução operacional com forward-deployed engineers
> 🔎 Contexto adicional: Um forward-deployed engineer é um engenheiro que trabalha junto a uma equipe de negócio, no local, para construir soluções para os fluxos de trabalho que essa equipe controla.

O cliente conduziu avaliações de habilidades departamento por departamento dentro de sua plataforma de gestão de capital humano. Buscou funcionários que "entendiam intuitivamente novas formas de trabalhar". Emparelhou cada um deles com um forward-deployed engineer. Juntos, os pares "avaliam fluxos de trabalho específicos do negócio, constroem soluções automatizadas com base em dados confiáveis e mantêm a supervisão humana exatamente onde ela mais importa".

### Supervisão humana
A frase do artigo "manter a supervisão humana exatamente onde ela mais importa" é o único ponto de governança que o autor faz sobre automação. Ela significa que a autonomia é adicionada a fluxos de trabalho específicos, com pessoas ainda revisando as partes do processo em que os riscos são mais altos. O artigo não descreve como essa supervisão é implementada.

### Ferramentas de produtividade como primeiro passo
O autor compara o cliente com uma organização que "ainda está tentando decidir como distribuir assistentes básicos de produtividade para sua força de trabalho". Dar ferramentas iniciais à equipe é "um passo positivo, mas é apenas o passo um". O passo dois é medir como as ferramentas afetam a execução, identificar os campeões internos que estão pioneirando novos hábitos operacionais e transformá-los em "o talento que vai guiar sua próxima etapa de crescimento".

> ❌ **Anti-padrão — parar nas ferramentas de produtividade:** Tratar a distribuição de assistentes de IA como a própria transformação. **Por que as pessoas fazem isso:** é um primeiro movimento visível e de baixo risco. **Consequência:** ninguém mede o impacto, e nenhum campeão surge para redesenhar o trabalho. **Correção:** medir o impacto na execução e construir sobre os campeões internos que as ferramentas criam.

### O fabricante, ainda esperando
O artigo retorna ao fabricante. Sua busca por um ERP está parada, e ele continua "preso a um ambiente antigo e desconectado, na esperança de que, ficando parado, o futuro se torne de alguma forma mais fácil de navegar". O autor encerra com: "Vamos ver como as coisas se desenrolam para eles".

## 🧠 Modelos mentais
### Esperar como escolha ativa
**O modelo:** Pausar uma modernização é uma decisão com exposição própria, não um padrão sem custo. A organização mantém os riscos do seu ambiente atual, mais os riscos do ambiente para o qual está se movendo.
**Como aplicar:** Quando alguém propõe esperar, liste quais riscos são carregados durante a espera (segurança, pessoal, prazos para clientes) e quais oportunidades são perdidas.

### Superfície estável antes do salto
**O modelo:** Um segundo a entrar só pode saltar a partir de uma base estável. Aplicações fragmentadas e silos não deixam onde pousar.
**Como aplicar:** Antes de contar com um salto posterior, verifique se as aplicações centrais e os dados são estáveis o suficiente para sustentá-lo.

### Faseado por impacto, complexidade e risco
**O modelo:** A modernização é sequenciada, não é tudo ou nada. O trabalho é classificado por seu impacto na entrega ao cliente e na adaptação ao mercado, por sua complexidade e por seu risco operacional.
**Como aplicar:** Adie sistemas isolados de pontos de contato com clientes e de redes de suprimento, e financie primeiro as fundações.

## 🔑 Principais conclusões
- Esperar é uma escolha ativa que mantém o negócio exposto aos riscos atuais de segurança e de força de trabalho.
- Sistemas legados que dependem de poucos especialistas prestes a se aposentar transformam a estabilidade básica em um passivo contínuo.
- A vantagem do segundo a entrar exige uma base modernizada, com dados estruturados, para dar o salto.
- Os clientes avaliam o negócio por expectativas moldadas pela IA, então o atraso aparece como prazos de entrega mais longos e entregas perdidas.
- As primeiras prioridades de financiamento são a fundação de dados, um inventário honesto de processos e a preparação de pessoas e segurança, que rendem em qualquer plataforma de IA.
- Um sistema financeiro de back-end pode ser adiado se estiver isolado de pontos de contato com clientes e de redes de suprimento de rápida mudança.
- O cliente pioneiro tratou a transformação como uma evolução operacional, emparelhando funcionários com forward-deployed engineers e mantendo a supervisão humana onde ela mais importa.

## 🏗️ Lente de arquitetura
| Aspecto | Neste artigo |
|---|---|
| Domínios do TOGAF | Negócio (capacidades, processos, força de trabalho e RH); Dados (silos, governança, uma fundação de dados confiável); Aplicação (o ERP, aplicações centrais fragmentadas, integrações que não rodam em tempo real); Tecnologia (sistemas on-premises, plataformas no fim de vida útil, transição para a nuvem, segurança de perímetro) |
| Escopo | Empresa. O roadmap vai ao conselho e abrange RH, segurança, operações e clientes, enquanto a priorização é feita fluxo de trabalho por fluxo de trabalho dentro dele. |
| Stakeholders e preocupações (concerns) | CIO e liderança executiva (incerteza e custo da decisão sobre o ERP); o conselho (volatilidade e risco de experimentos iniciais); RH (requalificação da força de trabalho e aposentadoria de pessoal-chave); segurança (exposição do perímetro); equipes de engenharia (sobrecarga manual e correções temporárias); clientes e compradores (prazos e compromissos de entrega); futuros contratados (ferramentas modernas) |
| Frameworks e notações | Nenhum citado |

### Decisões e trade-offs
- **Esperar pela maturidade da IA vs. modernizar agora:** O autor recomenda modernizar agora. O custo é orçamento e disrupção no curto prazo, pesados contra os riscos de permanecer no ambiente atual.
- **Substituição big-bang vs. transformação faseada:** O autor recomenda o faseamento, priorizado por impacto, complexidade e risco operacional. O custo é que sistemas menos críticos permanecem em serviço por mais tempo, como o sistema financeiro de back-end, se estiver isolado.
- **Financiar fundações agora vs. financiar funcionalidades de IA visíveis agora:** O autor recomenda financiar primeiro a fundação de dados, o inventário de processos e as pessoas e a segurança, porque rendem em qualquer plataforma. O custo é que o valor visível da IA chega mais tarde.
- **Autonomia fluxo a fluxo após a migração para a nuvem:** O autor recomenda introduzir capacidades autônomas um fluxo de trabalho por vez, começando pelos processos de maior impacto, quando o núcleo estiver estável. O custo é um caminho mais lento até a automação ampla.
- **Modernização na vanguarda com forward-deployed engineers:** O cliente pioneiro se moveu rapidamente e emparelhou funcionários com engenheiros. O custo foram experimentos descartados e arestas difíceis, que o autor considera valer a pena pagar.

### Fundamentos em que se apoia
- [Arquitetura Empresarial (EA)](/pt-br/foundations/enterprise-architecture.md) — O artigo trata a empresa inteira como um único escopo, alinhando processos, dados, pessoas e tecnologia a uma estratégia de nível de conselho e conduzindo mudanças faseadas.
- [Empresa](/pt-br/foundations/enterprise.md) — O artigo fala da empresa como uma única organização cujos conselhos, RH, segurança e operações precisam se mover juntos.
- [Arquitetura de Negócio](/pt-br/foundations/business-architecture.md) — O "inventário honesto dos seus processos de negócio" corresponde a esta definição, embora o artigo fale de processos e fluxos de trabalho, e não de capacidades.
- [Arquitetura de Aplicações](/pt-br/foundations/application-architecture.md) — O ERP, as aplicações centrais fragmentadas e as integrações que não rodam em tempo real formam o conjunto de aplicações que o artigo descreve.
- [Arquitetura de Dados](/pt-br/foundations/data-architecture.md) — O "fundamento de dados" do artigo é mais restrito que a definição: cobre a organização, padronização e governança dos dados operacionais, e não o conjunto completo de ativos de dados.
- [Arquitetura de Tecnologia](/pt-br/foundations/technology-architecture.md) — A discussão sobre on-premises, fim de vida útil e transição para a nuvem é o conjunto tecnológico que o artigo analisa.
- [Arquitetura](/pt-br/foundations/architecture.md) — O artigo usa "arquitetura" de forma livre para o panorama atual de sistemas e sua obsolescência futura, e não para a definição formal dos conceitos fundamentais de um sistema.

## 🏛️ Para o Kenji
Sua interpretação, não a do autor: no seu trabalho de arquitetura em nível de staff, este artigo é um argumento forte para enquadrar a decisão sobre o ERP como um portfólio de fundações financiadas, em vez de uma escolha única entre ir ou não ir, o que combina com as disciplinas de governança de arquitetura e de transformação do seu MBA. A questão em aberto que ele levanta é como você mostraria a um conselho o custo de esperar em números, já que o artigo faz o argumento de forma qualitativa e não apresenta cifras para o custo do atraso.

## 📚 Plano de leitura
### Do artigo
- O artigo não cita links.
### Para aprofundar
- Padrão Strangler Fig para migração incremental de sistemas legados — uma técnica concreta para a substituição faseada que o artigo recomenda.
- Architecture Tradeoff Analysis Method (ATAM) — uma forma estruturada de pesar as decisões de esperar-versus-modernizar e de faseamento contra atributos de qualidade.
- Governança de dados e gestão de metadados — as práticas por trás da prioridade de "governar seus dados operacionais".
- Domínios de arquitetura do TOGAF (Negócio, Dados, Aplicação, Tecnologia) — o referencial usado na lente de arquitetura, para situar a decisão sobre o ERP dentro de uma visão completa de arquitetura.

## Conceitos
- [Governança de dados e qualidade de dados](/pt-br/concepts/data/data-governance-quality.md)
- [Human-in-the-loop](/pt-br/concepts/ai-ml/human-in-the-loop.md)
- [Superfície de ataque](/pt-br/concepts/security/attack-surface.md)
- [Governança de arquitetura](/pt-br/concepts/architecture/architecture-governance.md)
