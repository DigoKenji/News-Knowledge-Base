---
type: Article Summary
title: 'Construindo um provedor de nuvem bare-metal com 48 pessoas: Railway'
description: Uma equipe de 48 pessoas construiu uma nuvem bare-metal porque, pela conta do fundador, cada servidor se paga em cerca de 2.5 meses.
resource: https://newsletter.pragmaticengineer.com/p/building-a-bare-metal-cloud-provider
tags:
- cloud-infra
- distributed-system
- fault-tolerance
- control-plane
- automated-reasoning
- incident-response
- least-privilege
- penetration-testing
- ai-agent
- bare-metal
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-11T06:47:00-03:00'
sources:
- resource: https://newsletter.pragmaticengineer.com/p/building-a-bare-metal-cloud-provider
  title: 'Building a bare-metal cloud provider with 48 people: Railway'
  author: Gergely Orosz
status: stable
source_url: https://newsletter.pragmaticengineer.com/p/building-a-bare-metal-cloud-provider
source: Pragmatic Engineer
source_type: blog
published: '2026-12-09'
domain: cloud-infra
concepts:
- distributed-system
- fault-tolerance
- control-plane
- automated-reasoning
- incident-response
- least-privilege
- penetration-testing
- ai-agent
- bare-metal
selected_by: theme
content: open
complete: 'yes'
lang: pt-br
translation_of: /notes/cloud-infra/2026-12-11-building-a-bare-metal-cloud-provider-with-48-people-railway.md
notion_url: https://app.notion.com/p/433baf74172d810db4eff5ca67dc767f
---

## 🎯 Tese central
Uma equipe com menos de 50 pessoas pode operar a própria nuvem bare-metal de forma economicamente viável, porque, segundo os números de Jake Cooper, cada servidor se paga em cerca de 2.5 meses e a redundância já está embutida nos racks. A capacidade alugada de nuvem cobre a demanda que supera o que a Railway consegue comprar.

## 🧭 Por que o autor escreveu
Gergely Orosz entrevista Jake Cooper, fundador da Railway, que começou a empresa em 2020 após deixar a Uber e hoje opera o próprio hardware com menos de 50 pessoas. A história começa com uma série de falhas graves do Google Cloud que levou Jake a propor a posse de data centers. Se a tese se sustentar, uma empresa de crescimento rápido não precisa alugar sua infraestrutura central, e o trabalho de confiabilidade passa a acontecer no design de racks, na orquestração e na verificação formal.

## Neste episódio
O episódio pergunta como construir um provedor de nuvem do zero, com servidores bare-metal, em 2026. A Railway é descrita como uma startup fundada em 2020, com mais de 5 milhões de usuários, classificada em 11º lugar entre as startups de crescimento de receita mais rápido na lista Ramp 100, e ainda com menos de 50 pessoas. A conversa cobre a economia do bare-metal, o orquestrador que decide para onde as cargas de trabalho são movidas, a escassez de CPU, o crescimento impulsionado por IA, um processo de integração de seis semanas e o incidente de segurança de outubro. Jake também diz que preferia ter começado com Rust.

## Principais aprendizados da conversa com Jake
O autor seleciona 14 áreas da conversa. Elas são mantidas abaixo na ordem original.

### 1. As demissões da Uber tornaram a Railway possível
Em março de 2020, o negócio de caronas da Uber entrou em colapso da noite para o dia por causa da pandemia de Covid-19. Jake tinha vinte e poucos anos e encarou com tranquilidade os cortes de pessoal de 20% que se esperavam, então decidiu "se voluntariar como tributo" e se colocou na lista de demissões. Ele foi demitido, e a Railway foi fundada alguns meses depois.

### 2. Uma reclamação sobre um painel virou produto
Na Uber, Jake não gostava do painel da AWS sempre que precisava de uma instância de Postgres. Ele criou uma ferramenta que provisionava Postgres por meio de uma API REST e depois adicionou Redis e MySQL. Outras pessoas pediram para usá-la, o que mostrou que havia demanda por um provisionamento bem mais fluido do que o oferecido pela AWS.

> ❌ **Anti-padrão — Clicar no console de um fornecedor para provisionamento rotineiro (implícito no artigo):** criar cada banco de dados manualmente no painel do provedor. **Por que as pessoas fazem isso:** o console é o caminho padrão oferecido pelo fornecedor. **Consequência:** uma configuração lenta e pouco intuitiva, que outros engenheiros também acabam pedindo para evitar. **Correção:** encapsular o provisionamento em uma API, como Jake fez com o Postgres, e expô-la a outras pessoas.

### 3. Uma promessa de provisionamento em cinco segundos
A meta de lançamento de Jake era tornar a infraestrutura rápida. Ele definiu o objetivo de nível de serviço para o provisionamento de bancos de dados de modo que nunca leve mais de cinco segundos. O artigo diz que a Railway mantém esse princípio de trabalhar com a infraestrutura para mantê-la rápida.

### 4. Possuir data centers e a conta do payback
Uma série de falhas graves do GCP deu a Jake a ideia de construir data centers bare-metal. O artigo diz que isso contrariava a visão convencional de que possuir um data center não é economicamente vantajoso, e que grandes neoclouds, como a Vercel, rodam na AWS ou no GCP. O número informado é de quatro anos para um servidor se pagar. Jake fez as contas, usando preços de hardware e o que a Railway cobra, e encontrou cerca de 2.5 meses por servidor. Ele observa que o prazo de retorno aumentou conforme o hardware ficou mais caro, mas que a mudança ainda fazia sentido.

> ❌ **Anti-padrão — Decidir entre construir e alugar com base na sabedoria convencional (implícito no artigo):** presumir que data centers próprios não são economicamente viáveis sem calcular os números por unidade. **Por que as pessoas fazem isso:** o artigo descreve isso como a visão convencional, mantida até por grandes neoclouds que alugam. **Consequência:** a equipe continua pagando preços de aluguel e absorve falhas que não consegue controlar. **Correção:** calcular o payback por servidor com os próprios preços e recalcular quando os preços mudarem.

### 5. Máquinas redundantes e nenhum engenheiro no local
A Railway projetou os próprios racks e tornou duplicada ou triplicada cada peça crítica, incluindo a placa de rede, a CPU, a fonte de energia e o armazenamento. Um engenheiro desafiou Jake a puxar um cabo de uma máquina que rodava cargas de produção. Ele puxou, e nada aconteceu, o que o artigo trata como prova de que a redundância funciona. É isso que permite à empresa operar seus data centers remotamente.

### 6. Um fórum de suporte com o qual agentes de IA aprendem
A Central Station é o fórum público de suporte da Railway. Ela foi projetada para funcionar mais como o Stack Overflow do que como Intercom ou Zendesk. Os engenheiros da Railway respondem a perguntas de usuários e de seus agentes, o que formou uma base de conhecimento com centenas de milhares de documentos. O artigo diz que agentes de IA foram treinados com esse conteúdo.

### 7. Agentes são a maioria dos usuários
Jake diz que 70% dos usuários da Railway agora são agentes de IA, ante 5% em janeiro. Ele afirma que gerenciar a Railway por meio do Claude ou do Cursor é hoje muito mais comum do que usar os painéis web. O autor observa que a Railway apostou cedo que agentes influenciariam as compras e as operações de infraestrutura.

### 8. A crise de CPU
A Railway sente a escassez de CPU. É comum que os preços subam 20–30% entre uma cotação recente e o momento em que o pedido é confirmado, então a empresa compra quando pode. Jake está confiante de que o negócio vai crescer com a IA e diz:

> "Inference makes tokens. Tokens make code. And code has to be hosted somewhere!"

*Tradução livre:* "A inferência gera tokens. Tokens geram código. E código precisa ser hospedado em algum lugar!"

### 9. Rust e o ciclo de validação de agentes
Se Jake começasse a Railway hoje, escolheria Rust. A Railway foi construída com TypeScript e Go, e Jake espera remover todo o Go da stack no ano que vem. Ele dá dois motivos para Rust: seu desempenho de primeira linha e o quanto ele se encaixa no "ciclo de validação de agentes", já que o compilador acusa muito mais tipos de erro em tempo de compilação do que outras linguagens.

> 🔎 Contexto adicional: O ciclo de validação de agentes é o termo do artigo para um agente que escreve código, verifica-o e o corrige. O artigo não detalha o ciclo em si.

### 10. Verificação formal e um sistema de arquivos distribuído em Rust
A Railway usa o Stateright, um model checker para sistemas distribuídos, junto com TLA+ e Antithesis para verificação e validação. Ela também construiu um sistema de arquivos distribuído personalizado em Rust. Uma escrita vai para o NVMe, obtém um quórum de nós pares e depois é copiada para o NAS. A equipe diz que construiu isso com agentes de IA e verificação formal.

> 🔎 Contexto adicional: Quórum é o número mínimo de réplicas que precisam confirmar uma escrita para que ela seja considerada armazenada, de modo que os dados sobrevivam a algumas falhas de nós. TLA+ é uma linguagem de especificação usada para verificar, por meio de model checking, o design de sistemas concorrentes e distribuídos.

### 11. Combater fogo com fogo após o incidente de outubro
A Railway sofreu uma invasão em outubro e publicou um postmortem detalhado. A principal lição de Jake é atacar continuamente os próprios sistemas. Isso inclui rodar modelos "abliterated" contra a base de código antes que os atacantes o façam. As outras lições são reforçar os serviços, remover todos os acessos desnecessários e arriscados e ter uma política de comunicação clara para quando ela for necessária. Jake acredita que a divulgação ampla e pública de segurança é a abordagem certa, e diz que a Railway tem feito isso.

> 🔎 Contexto adicional: Um modelo abliterated é um modelo de linguagem cujo comportamento de recusa foi removido, de modo que ele funciona em tarefas ofensivas de sondagem. O artigo não explica a técnica.

### 12. Um caminho de integração de seis semanas e nenhum fim de semana
A integração dura seis semanas, em três fases:
- Semanas 1–2: cinco tarefas de integração, cada uma simples o bastante para ser verificada ao terminar.
- Semanas 3–4: dois projetos mais complexos para planejar e um turno de plantão para aprender como os sistemas funcionam.
- Semanas 5–6: o engenheiro deve ser capaz de dizer do que a empresa precisa em seguida e, então, ir construir.

Engenheiros raramente trabalham aos fins de semana. Jake rejeita o modelo "996" (das 9h às 21h, seis dias por semana) como um cronograma brutal que não deixa energia para a criatividade. Ele mesmo trabalha cinco dias e meio, já que, como fundador, tem uma participação grande na empresa.

> ❌ **Anti-padrão — A escala 996 (citada no artigo como modelo a ser rejeitado):** das 9h às 21h, seis dias por semana. **Por que as pessoas fazem isso:** o artigo não dá um motivo. **Consequência:** segundo Jake, não sobra energia para a criatividade. **Correção:** um ritmo sustentável, com trabalho de fim de semana raro; os engenheiros da Railway quase nunca trabalham aos fins de semana.

### 13. Vida útil menor dos sistemas em hipercrescimento
Jake espera que os sistemas de empresas de IA em hipercrescimento tenham vida mais curta. No passado, sistemas sólidos eram projetados para um período de 18 meses e para um a duas ordens de magnitude de crescimento. Ele agora argumenta que 6–9 meses é o máximo que pode ser planejado, enquanto o crescimento ainda é de uma a duas ordens de magnitude. Assim, o peso da excelência aumenta para a engenharia. Ele também diz que engenheiros deveriam escrever um número quase infinito de testes, porque testes são "basicamente gratuitos agora".

### 14. Gosto, estrutura e agência
Jake aponta gosto, estrutura e agência como o que diferencia os engenheiros de destaque. Gosto é a capacidade de criar designs sólidos e bem pensados. Estrutura dá padrões claros para os agentes seguirem e ajuda a evitar código descuidado. Agência significa que todos na Railway devem encontrar um trabalho que importe e, então, executá-lo. A visão do próprio autor é que essa agência é o que levou a Railway a mais de 5 milhões de clientes com menos de 50 pessoas.

> ❌ **Anti-padrão — Deixar agentes gerarem código sem padrões claros (implícito no artigo):** pedir que agentes produzam código em uma base de código sem estrutura consistente. **Por que as pessoas fazem isso:** o artigo não diz; a geração é rápida. **Consequência:** código descuidado, que, segundo o artigo, a estrutura existe para evitar. **Correção:** documentar padrões claros e repetíveis que os agentes possam seguir.

## Deep dives do Pragmatic Engineer relevantes para este episódio
- The Pulse: What can we learn from the Railway hack? — contexto sobre o incidente de outubro.
- Pushing software engineering limits with "napkin math" — o mesmo tipo de raciocínio de estimativa rápida do cálculo de payback do aprendizado 4.
- Inside Uber's move to the Cloud — o caminho da própria infraestrutura da Uber, do período do aprendizado 1.
- Scaling Uber with Thuan Pham (Uber's first CTO) — contexto de liderança dos anos na Uber.
- The history of servers, the cloud, and what's next — a questão de alugar versus possuir, no longo prazo.
- Startups on hard mode: Oxide. Part 1: Hardware — outra empresa que construiu sobre hardware próprio.
- How to debug large, distributed systems: Antithesis — a ferramenta de testes do aprendizado 10.
- How Uber Built its Observability Platform — observabilidade, que o artigo não cobre em profundidade.
- Software correctness & supply chain security, with Sean Allen — correção e cadeia de suprimentos, ligadas aos aprendizados 10 e 11.

## Marcações de tempo
- 00:00 Introdução
- 02:56 Escala atual da Railway
- 04:14 Uber
- 08:27 Como a Railway começou
- 15:08 A proposta original da Railway
- 19:45 A stack tecnológica
- 26:04 O orquestrador da Railway
- 31:16 A escassez de CPU
- 35:08 Crescimento impulsionado por IA
- 40:39 Falhas do Google Cloud que levaram a Railway ao bare-metal
- 45:19 A economia do bare-metal
- 50:33 Operar data centers "remotamente"
- 53:20 Voltar ao Google Cloud
- 56:13 Como a Railway desenvolve software
- 59:05 Agentes de código, sandboxes e um sistema de arquivos personalizado
- 1:01:14 Como uma equipe de 48 pessoas opera uma nuvem
- 1:04:57 Por que engenheiros raramente trabalham aos fins de semana
- 1:09:41 Gastos com IA sem limite
- 1:12:45 A integração de seis semanas da Railway
- 1:18:27 O incidente de segurança de outubro da Railway
- 1:30:14 O que grandes engenheiros fazem na era da IA
- 1:33:57 Recomendação de livro
- 1:36:54 Principais aprendizados

## Referências
### Onde encontrar Jake Cooper
- Site: [justjake.me](https://justjake.me/)
- LinkedIn: [linkedin.com/in/thejakecooper](https://www.linkedin.com/in/thejakecooper/)
- GitHub: [github.com/JakeCooper](https://github.com/JakeCooper)

### Recomendações de livros
- Getting to Yes: Negotiating Agreement Without Giving In, de William L. Ury e Roger Fisher — [link](https://www.amazon.com/dp/0395631246/)
- Designing Data-Intensive Applications, de Martin Kleppmann — [link](https://www.oreilly.com/library/view/designing-data-intensive-applications/9781491903063/)
- Clean Code, de Robert C. Martin — [link](https://www.oreilly.com/library/view/clean-code-a/9780136083238/)
- Code Complete, de Steve McConnell — [link](https://www.oreilly.com/library/view/code-complete-2nd/0735619670)

## Links
- [Railway](https://railway.com/)
- [Anúncio da migração para o Metal da Railway](https://railway.com/changelog/2025-06-27-metal-migration-complete)
- [Railway Metal Gen 2](https://blog.railway.com/p/railway-metal-gen-2)
- [Relatório do incidente de segurança de 21 de outubro da Railway](https://blog.railway.com/p/incident-report-october-security-incident)
- [Railway Central Station, o fórum público de suporte](https://station.railway.com/)
- [Uber Engineering sobre testes com tráfego isolado](https://www.uber.com/us/en/blog/simplifying-developer-testing-through-slate/)
- [Estatísticas ao vivo da Railway](https://railway.com/stats)

O artigo lista estes sem URLs: o episódio do podcast Code Complete, a saída da Railway do Google Cloud e a opinião de Jake sobre trabalhar aos fins de semana.

## Tecnologias, ferramentas e fornecedores
- [PostgreSQL](https://www.postgresql.org/), [Redis](https://redis.io/), [Cadence](https://cadenceworkflow.io/), [Temporal](https://temporal.io/)
- [Go](https://go.dev/), [TypeScript](https://www.typescriptlang.org/), [Rust](https://www.rust-lang.org/)
- [TLA+](https://lamport.azurewebsites.net/tla/tla.html), [Stateright](http://github.com/stateright/stateright)
- [Envoy](https://www.envoyproxy.io), [Railway for Agents, incluindo o MCP da Railway](https://docs.railway.com/agents)
- [Google Cloud](https://cloud.google.com/), [Amazon Web Services](https://aws.amazon.com/)
- [OpenCode](https://opencode.ai), [Fireworks AI](https://fireworks.ai), [M3 / Chronosphere](https://m3db.io)

## 🧠 Modelos mentais
### Payback como teste de construir ou alugar
**O modelo:** possuir hardware se justifica quando cada unidade recupera seu custo rapidamente, em comparação com o tempo em que ela é útil. O número de Jake, cerca de 2.5 meses por servidor, contra os quatro anos informados, mostra o quanto a resposta pode mudar.
**Como aplicar:** calcule o payback por unidade com seu próprio preço de compra e sua própria receita por unidade, e recalcule quando as cotações mudarem. O artigo observa que o payback ficou mais longo conforme os preços do hardware subiram, mas a decisão ainda se sustentou.

### Redundância que você prova quebrando
**O modelo:** duplique cada componente em cada caminho de falha, para que uma falha não interrompa o serviço, e então teste essa afirmação em hardware real.
**Como aplicar:** escolha um componente em produção e remova-o sob condições controladas. O teste do cabo puxado, descrito no artigo, é um exemplo disso.

### Combater fogo com fogo
**O modelo:** ataque continuamente o próprio sistema com as ferramentas que um atacante usaria, e corrija o que encontrar antes que eles o façam.
**Como aplicar:** agende execuções adversariais automatizadas contra o próprio código e remova qualquer acesso que não seja necessário. O artigo dá como exemplo da Railway a execução de modelos abliterated contra a base de código.

### Gosto, estrutura e agência
**O modelo:** engenheiros fortes oferecem bom design (gosto), padrões claros que pessoas e agentes podem seguir (estrutura) e posse do trabalho que importa (agência).
**Como aplicar:** documente os padrões como exemplos ou especificações para que a saída dos agentes se mantenha consistente, e espere que cada engenheiro proponha o próprio trabalho.

## 🔑 Principais conclusões
- Pela conta de Jake, um servidor se paga em cerca de 2.5 meses, contra os quatro anos informados sob premissas convencionais.
- Os racks da Railway tornam duplicado ou triplicado cada componente crítico, e puxar um cabo de uma máquina em produção não causou nenhuma interrupção.
- A Railway verifica seu código de sistemas distribuídos com Stateright, TLA+ e Antithesis, e construiu um sistema de arquivos distribuído em Rust que aguarda o quórum de pares.
- Agentes de IA são 70% dos usuários da Railway, ante 5% em janeiro, então as interfaces voltadas a agentes agora importam mais do que os painéis.
- Após a invasão de outubro, a resposta da Railway foi o autoataque contínuo, a remoção de acessos desnecessários e a divulgação pública ampla.
- Jake agora planeja para 6–9 meses de vida útil dos sistemas em hipercrescimento de IA, com crescimento ainda de uma a duas ordens de magnitude, então os testes são o investimento barato.
- A integração de seis semanas da Railway e a rejeição da escala 996 são escolhas deliberadas, e Jake atribui a engenharia de destaque a gosto, estrutura e agência.

## 🏛️ Para o Kenji
Esta é a sua interpretação, não a do autor. A aritmética de construir ou alugar do aprendizado 4 é um modelo concreto para revisões de arquitetura de capacidade de IA, já que o artigo diz que os preços podem variar 20–30% entre a cotação e o pedido. O teste de redundância por quebra é uma forma de verificar alegações de resiliência nas suas propostas de plataforma. Uma pergunta que ele levanta: em que nível de utilização e de variação de preço a capacidade própria deixa de se pagar mais rápido do que alugar na sua organização?

## 📚 Plano de leitura
### A partir do artigo
- [Relatório do incidente de segurança de 21 de outubro da Railway](https://blog.railway.com/p/incident-report-october-security-incident) — o postmortem principal por trás do aprendizado 11.
- [Railway Metal Gen 2](https://blog.railway.com/p/railway-metal-gen-2) — a geração de hardware por trás do design bare-metal.
- [Anúncio da migração para o Metal da Railway](https://railway.com/changelog/2025-06-27-metal-migration-complete) — o registro datado da migração.
- [Uber Engineering sobre testes com tráfego isolado](https://www.uber.com/us/en/blog/simplifying-developer-testing-through-slate/) — a abordagem de testes que o artigo linka; leia para o lado de testes.
- [Designing Data-Intensive Applications](https://www.oreilly.com/library/view/designing-data-intensive-applications/9781491903063/) — o livro que Jake recomenda, para os fundamentos de sistemas distribuídos por trás das escritas com quórum.
- [Estatísticas ao vivo da Railway](https://railway.com/stats) — números atuais de escala para conferir os números do artigo.

### Para ir além
- Stateright e TLA+ — model checking para sistemas distribuídos, a pilha de verificação do aprendizado 10.
- How to debug large, distributed systems: Antithesis (The Pragmatic Engineer) — a ferramenta de testes que a Railway usa.
- Startups on hard mode: Oxide. Part 1: Hardware (The Pragmatic Engineer) — outra empresa que construiu sobre hardware próprio.
- The history of servers, the cloud, and what's next (The Pragmatic Engineer) — contexto para a questão de alugar versus possuir.

## 🔗 Conceitos
- [Sistema distribuído](/pt-br/concepts/backend-systems/distributed-system.md)
- [Tolerância a falhas e redundância](/pt-br/concepts/backend-systems/fault-tolerance.md)
- [Plano de controle](/pt-br/concepts/cloud-infra/control-plane.md)
- [Raciocínio automatizado](/pt-br/concepts/software-engineering/automated-reasoning.md)
- [Resposta a incidentes](/pt-br/concepts/security/incident-response.md)
- [Menor privilégio e defesa em profundidade](/pt-br/concepts/security/least-privilege.md)
- [Teste de penetração e avaliação de vulnerabilidades](/pt-br/concepts/security/penetration-testing.md)
- [Agente de IA](/pt-br/concepts/ai-ml/ai-agent.md)
- [Bare metal](/pt-br/concepts/cloud-infra/bare-metal.md)
