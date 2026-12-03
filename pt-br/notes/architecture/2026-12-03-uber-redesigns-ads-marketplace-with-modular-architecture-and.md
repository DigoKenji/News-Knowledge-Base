---
type: Article Summary
title: Uber redesenha marketplace de anúncios com arquitetura modular e frotas isoladas
description: A Uber dividiu seu marketplace de anúncios em camadas de supply, orquestração e demanda, isolando falhas de provedores e executando frotas de produção separadas sobre uma mesma base de código.
resource: https://www.infoq.com/news/2026/12/uber-generalized-ads-marketplace/
tags:
- architecture
- software-architecture
- coupling-cohesion
- architectural-style
- fault-tolerance
- distributed-system
- observability
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-03T06:47:00-03:00'
sources:
- resource: https://www.infoq.com/news/2026/12/uber-generalized-ads-marketplace/
  title: Uber Redesigns Ads Marketplace with Modular Architecture and Isolated Fleets
  author: Leela Kumili
status: stable
source_url: https://www.infoq.com/news/2026/12/uber-generalized-ads-marketplace/
source: InfoQ
source_type: blog
published: '2026-12-02'
domain: architecture
subdomain: software-architecture
concepts:
- coupling-cohesion
- architectural-style
- fault-tolerance
- distributed-system
- observability
selected_by: architecture-lane
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/42bbaf74172d8170a58dd161ce7272c1
foundation_candidates:
- failure isolation
- fleet isolation
- open exchange
lang: pt-br
translation_of: /notes/architecture/2026-12-03-uber-redesigns-ads-marketplace-with-modular-architecture-and.md
---

## 🎯 Tese central
A Uber pode operar um único marketplace de anúncios para muitos produtos ao dividi-lo em camadas de supply, orquestração e demanda, unidas por contratos explícitos, isolando falhas de provedores e executando frotas de produção separadas sobre uma base de código compartilhada.

## 🧭 Por que o autor escreveu
Os anúncios da Uber começaram como Sponsored Listings no Uber Eats e depois cresceram em mais formatos, superfícies e equipes, e a recuperação (retrieval), o ranqueamento e os lances (bidding) divergiram para cada um deles. O autor argumenta que uma plataforma deve expor capacidades reutilizáveis que os produtos possam compor de formas diferentes. Se isso estiver certo, um novo fluxo de produto pode ser adicionado sem mudar o marketplace central, e uma falha ou um deploy fica restrito a uma parte do sistema.

## O redesenho
A Uber redesenhou sua plataforma de publicidade para suportar múltiplos formatos de anúncio, fontes de supply e modelos de compra nos produtos Eats, Rider e na publicidade fora da plataforma (offsite). A arquitetura separa supply, orquestração do marketplace e provedores de demanda. Equipes de produto podem adicionar fluxos de trabalho sem colocar lógica específica de produto no marketplace central.

### Marketplace de anúncios
Um marketplace de anúncios é o sistema que recebe uma requisição para exibir um anúncio, encontra os candidatos elegíveis, executa uma seleção (um leilão ou um deal preferencial) e devolve os anúncios a exibir. O artigo o trata como um serviço compartilhado que várias superfícies de produto chamam. Sua função é tomar a decisão de seleção, e não saber como cada produto apresenta o resultado.

### Superfícies de anúncio
Uma superfície é um lugar em um produto onde um anúncio pode aparecer. O artigo cita três: Uber Eats, Rider e publicidade fora da plataforma. Cada superfície tem seus próprios formatos e regras, e por isso um único marketplace precisa aceitar entradas diferentes sem tratar cada uma como caso especial.

## Por que a plataforma anterior sofreu tensão
A Uber construiu inicialmente sua plataforma de publicidade em torno dos Sponsored Listings no Uber Eats. Conforme acrescentou Sponsored Items, Shoppable Display Ads, banners e vídeo, os fluxos de recuperação, ranqueamento e lances divergiram entre as superfícies de produto. Yuriy Bondaruk, Senior Staff Software Engineer na Uber, descreve o aumento da complexidade de deploy e os limites de responsabilidade pouco claros conforme produtos e equipes cresceram. A Uber também planejava consolidar a publicidade do Eats com o ad server usado para Rider e experiências com muito display.

### Formatos de anúncio
Um formato é a forma de um anúncio: um listing, um item, uma unidade de display comprável (shoppable), um banner ou um vídeo. Cada um traz seus próprios passos de recuperação, ranqueamento e lances. O ponto do artigo é que cada novo formato multiplicava os caminhos que precisavam ser mantidos.

### Limites de responsabilidade e complexidade de deploy
Quando muitas equipes alteram a mesma plataforma, fica pouco claro quem é dono de qual lógica e qual release é seguro publicar. O artigo associa isso ao aumento da complexidade de deploy. O problema é organizacional tanto quanto técnico, e o desenho posterior responde a ambos.

## Três camadas: supply, orquestração e demanda
A plataforma divide responsabilidades em três camadas. Supply converte requisições de produto em requisições normalizadas do marketplace, com metadados de posicionamento, entidades candidatas, formatos e contexto. A orquestração do marketplace seleciona as estratégias de leilão ou deal, invoca os provedores de demanda elegíveis e escolhe os anúncios a retornar. Os provedores de demanda recuperam campanhas, calculam as taxas previstas de clique e de checkout e geram lances.

### Supply
Supply é a borda voltada ao produto. A requisição de cada superfície é traduzida para uma forma normalizada, de modo que o marketplace nunca vê detalhes de produto de que não precisa. É nessa camada que as equipes de produto fazem seu trabalho.

### Orquestração do marketplace
A orquestração é a camada de decisão. Ela escolhe a estratégia de leilão ou deal, decide quais provedores de demanda são elegíveis para serem chamados e escolhe os vencedores. O artigo mantém essa camada genérica para que ela possa atender todas as superfícies.

### Provedores de demanda
Provedores de demanda são as fontes de anúncios e lances. Cada um pesquisa suas próprias campanhas, estima a probabilidade de um usuário clicar ou finalizar a compra e devolve um lance. Como cada provedor fica atrás da mesma interface, a camada de orquestração pode chamá-los sem conhecer seus detalhes internos.

### Taxas previstas de clique e de checkout
> 🔎 Contexto adicionado: Uma taxa prevista de clique é a estimativa do modelo sobre a fração de impressões que serão clicadas; uma taxa de checkout é a mesma ideia para compras feitas após um clique no anúncio. Os lances costumam ser calculados a partir dessas estimativas multiplicadas pelo valor da ação.

> 🔎 Contexto adicionado: As duas figuras de arquitetura do artigo são imagens, e o texto extraído traz apenas as legendas. As caixas e setas nelas não são descritas aqui, então leia o post original do blog para ver o layout.

## AdSpec: a descrição compartilhada de uma requisição de anúncio
Um componente central é o AdSpec, que descreve os formatos, os provedores elegíveis, a precificação e a configuração do leilão para um posicionamento. Supply preenche o AdSpec de acordo com os requisitos de cada superfície. As decisões do marketplace, portanto, dependem apenas do AdSpec, e os detalhes de veiculação específicos de produto ficam fora do marketplace.

### AdSpec
O AdSpec é o contrato entre supply e o marketplace. É a descrição única que diz que tipo de anúncio se deseja, quem pode preenchê-lo e como ele é precificado e leiloado. Mantê-lo como um objeto separado permite que o marketplace altere sua lógica de leilão sem alterar cada superfície.

### Precificação por clique
A precificação por custo por clique (CPC) cobra do anunciante quando um usuário clica em um anúncio, e não quando o anúncio é exibido. O artigo a usa para os anúncios do feed principal, combinada com um leilão de segundo preço. Outras superfícies podem usar outras precificações pelo mesmo AdSpec.

## Extensões de requisição e APIs em nível de página
A plataforma usa extensões de requisição para carregar contexto específico de produto. Serviços de supply anexam extensões contendo candidatos de busca, sinais de viagem ou metadados de vitrine. Os provedores validam se o contexto obrigatório está presente. Provedores de demanda consomem as extensões que lhes importam e recusam requisições quando informações necessárias não estão disponíveis. APIs em nível de página resolvem múltiplos posicionamentos em uma única requisição, mantendo a observabilidade e o comportamento de fallback.

### Extensões de requisição
Uma extensão é um conjunto tipado de contexto de produto anexado a uma requisição. O núcleo do marketplace a transporta sem interpretar regras de produto. Um provedor que precisa de um sinal de viagem o lê, e um provedor que não tem o contexto de que precisa recusa a requisição em vez de chutar.

### APIs em nível de página
Uma API em nível de página pede vários posicionamentos de uma página em uma única chamada, em vez de uma chamada por posicionamento. O artigo diz que ela mantém a observabilidade e o comportamento de fallback, de modo que cada posicionamento ainda pode ser rastreado e ainda pode recorrer a um fallback se falhar.

> ❌ **Anti-padrão — lógica específica de produto no núcleo do marketplace:** regras de produto são escritas no caminho de código compartilhado do marketplace. **Por que as pessoas fazem isso:** o artigo não dá um motivo. 🔎 Contexto adicionado: uma nova superfície costuma precisar de um caso especial, e o caminho compartilhado é o lugar mais rápido para adicioná-lo. **Consequência:** o núcleo acumula ramificações para cada produto, o crescimento que o autor associa ao aumento da complexidade de deploy. **Correção:** mantenha o contexto de produto em extensões que o supply anexa e os provedores validam.

## Orquestração de deals e geração de lances
> Plataformas, porém, devem expor capacidades reutilizáveis que possam ser compostas de maneiras diferentes entre produtos e tipos de tráfego.

O marketplace separa a orquestração de deals da geração de lances. Ele oferece suporte a leilões de primeiro e de segundo preço e a deals preferenciais que priorizam fontes de demanda configuradas, com fallback para leilão quando candidatos elegíveis não estão disponíveis. Capacidades compartilhadas incluem hidratação de campanhas, pacing, ranqueamento, cálculo de lances, validação e filtragem.

### Orquestração de deals
A orquestração de deals decide qual caminho uma requisição segue: um deal preferencial com fontes de demanda configuradas, ou um leilão aberto. Manter isso separado da geração de lances significa que as regras de deals podem mudar sem mudar como os lances são calculados.

### Geração de lances
Geração de lances é o trabalho feito pelos provedores de demanda: recuperar campanhas candidatas e calcular quanto dar em lance para cada uma. O artigo lista o cálculo de lances como capacidade compartilhada, de modo que os provedores reutilizam a mesma lógica de cálculo.

### Leilões de primeiro e de segundo preço
Em um leilão de primeiro preço, o vencedor paga o próprio lance. Em um leilão de segundo preço, o vencedor paga o próximo maior lance. O artigo oferece suporte aos dois, de modo que a plataforma pode escolher a regra por posicionamento.

### Deals preferenciais
Um deal preferencial dá prioridade às fontes de demanda configuradas. Se nenhum dos candidatos elegíveis puder atender a requisição, o marketplace recorre a um leilão. O fallback mantém o posicionamento preenchido sem tornar o deal obrigatório.

### Hidratação de campanhas e pacing
> 🔎 Contexto adicionado: Hidratação de campanhas significa carregar os dados completos da campanha de que um provedor precisa para pontuar uma requisição. Pacing distribui o orçamento de um anunciante ao longo do tempo para que ele não seja gasto nos primeiros minutos do dia.

> ❌ **Anti-padrão — apenas isolamento em tempo de execução:** o autor diz que isso não basta quando uma plataforma compartilhada atende classes de tráfego e equipes diferentes (veja a última seção). **Por que as pessoas fazem isso:** o artigo não diz. **Consequência:** uma classe de tráfego ou equipe ainda pode afetar as outras por meio de caminhos compartilhados. **Correção:** isole no nível de falhas, deploys e responsabilidade, não apenas no nível de execução.

## Contraste com o exchange aberto (OpenRTB)
O desenho difere do modelo de exchange aberto padronizado pela especificação OpenRTB do IAB Tech Lab. O OpenRTB define requisições e respostas de lances entre exchanges e licitantes externos. O marketplace da Uber coordena suas próprias superfícies de supply e seus próprios provedores de demanda, o que permite que componentes internos compartilhem contexto mais rico.

### Modelo de exchange aberto
Em um exchange aberto, o exchange envia uma requisição de lance a licitantes externos e recebe lances de volta por meio de um formato de mensagem padrão. O padrão é o que torna interoperáveis muitos licitantes independentes. O preço dessa generalidade é que a mensagem carrega apenas o que o padrão define.

### OpenRTB
OpenRTB é a especificação do IAB Tech Lab para essas mensagens. O artigo a cita como ponto de referência para um exchange. O desenho da Uber não é um exchange desse tipo, porque tanto o supply quanto a demanda são internos.

## Isolamento de falhas e frotas separadas
> O isolamento em tempo de execução por si só não foi suficiente quando o exchange se tornou uma plataforma compartilhada atendendo classes de tráfego heterogêneas e várias equipes de engenharia.

O controlador do marketplace isola falhas dos provedores de demanda. Quando um provedor retorna erros, expira por timeout ou produz respostas inválidas, a requisição continua com os demais provedores elegíveis. A Uber também introduziu frotas de produção separadas para Eats, Rider e publicidade fora da plataforma, cada uma com deploys, rollouts, alertas e dashboards independentes. As frotas executam o mesmo código do marketplace, o que reduz o acoplamento de deploy e permite que as equipes façam rollouts de mudanças de forma independente.

### Isolamento de falhas de provedores
Um provedor com falha é descartado da requisição atual, e não é autorizado a interromper essa requisição. O marketplace continua com os provedores elegíveis que ainda respondem. O artigo não discute como isso muda a qualidade do leilão quando um provedor está ausente.

### Frotas de produção separadas
Cada superfície tem sua própria frota, com deploys, rollouts, alertas e dashboards próprios. Uma release ruim em uma superfície não precisa ser revertida nas demais. Trata-se de isolamento por fronteira operacional.

### Código compartilhado
Todas as frotas executam o mesmo código. As equipes têm tempos de release independentes sem bifurcar a plataforma. O artigo credita isso à redução do acoplamento de deploy, e não descreve o custo de operar várias frotas.

## 🧠 Modelos mentais
### Capacidades de plataforma componíveis
**O modelo:** uma plataforma expõe capacidades reutilizáveis (ranqueamento, pacing, validação, cálculo de lances) que cada produto compõe de forma diferente, em vez de construir um pipeline separado para cada produto.
**Como aplicar:** liste primeiro as capacidades compartilhadas entre as superfícies, e mantenha as escolhas de cada produto nas requisições que as chamam.

### Isolar pelo caminho de falha e pela responsabilidade, não apenas pelo processo
**O modelo:** o artigo diz que o isolamento apenas em tempo de execução é insuficiente para uma plataforma compartilhada. Falhas, deploys e responsabilidades também precisam ser separados.
**Como aplicar:** para cada componente compartilhado, pergunte qual falha deve impedir que uma classe de tráfego prejudique outra, e então dê a essa classe sua própria frota, alertas e dono.

## 🔑 Principais conclusões
- A Uber divide seu marketplace de anúncios em supply, orquestração do marketplace e provedores de demanda, de modo que a lógica de produto fique fora do núcleo.
- O AdSpec descreve formatos, provedores elegíveis, precificação e configuração de leilão, e mantém as decisões do marketplace separadas dos detalhes de veiculação de produto.
- Extensões de requisição carregam contexto de produto; os provedores de demanda o validam e recusam requisições quando ele está ausente.
- A orquestração de deals é separada da geração de lances, e deals preferenciais recorrem a um leilão quando nenhum candidato elegível está disponível.
- Quando um provedor retorna erros, expira por timeout ou produz respostas inválidas, a requisição continua com os demais provedores elegíveis.
- A Uber executa frotas de produção separadas para Eats, Rider e publicidade fora da plataforma, cada uma com seus próprios deploys, rollouts, alertas e dashboards, sobre um único código.
- Ao contrário de um exchange OpenRTB, o marketplace da Uber coordena supply e demanda internos, o que permite contexto mais rico entre seus componentes.

## 🏗️ Lente de arquitetura
| Aspecto | No artigo |
|---|---|
| Domínios TOGAF | Aplicação (principal: as três camadas, AdSpec, extensões de requisição, APIs em nível de página). Tecnologia (frotas de produção separadas, deploys, rollouts, alertas, dashboards). Negócio (leve: modelos de compra e superfícies de produto). Dados: não coberto além dos payloads de requisição. |
| Escopo | Segmento ou capacidade: uma capacidade compartilhada de anúncios atendendo três superfícies de produto, maior que uma solução, mas não a empresa inteira. |
| Stakeholders e preocupações (concerns) | Equipes de produto (adicionar fluxos sem tocar no núcleo); donos de plataforma e engenharia (complexidade de deploy, responsabilidade pouco clara); provedores de demanda (contexto válido, tratamento limpo de falhas). |
| Frameworks e notações | Nenhum citado. OpenRTB é citado apenas como contraste. |

### Decisões e trade-offs
- **Divisão em três camadas (supply, orquestração, demanda):** o artigo a descreve como a divisão de responsabilidades da plataforma. O artigo não declara seus custos. Custo inferido: as camadas precisam de contratos estáveis, como o AdSpec, que todas as equipes devem manter alinhados.
- **Contexto de produto por extensões de requisição, e não por lógica do núcleo:** o supply anexa o contexto e os provedores o validam. O custo é que os provedores precisam tratar contexto ausente recusando requisições.
- **Marketplace interno em vez do exchange aberto OpenRTB:** o artigo escolhe contexto mais rico entre componentes internos. Custo inferido: o desenho não serve como exchange aberto para licitantes externos.
- **Continuar o leilão após a falha de um provedor:** a requisição prossegue com os provedores restantes. O artigo não discute o efeito sobre a qualidade do leilão.
- **Frotas separadas em um único código:** deploys e rollouts independentes, com menos acoplamento de deploy. Custo inferido: várias frotas precisam ser executadas, monitoradas e mantidas na mesma versão de código.
- **Orquestração de deals separada da geração de lances:** regras de deal podem mudar sem tocar na lógica de lances. O artigo não descreve custo algum.

### Fundamentos em que se apoia
- [Arquitetura de Aplicações](/pt-br/foundations/application-architecture.md) — as três camadas, o AdSpec e as extensões são a estrutura de aplicações e de suas capacidades compartilhadas segundo o artigo, usada como definida.
- [Domínio de Arquitetura](/pt-br/foundations/architecture-domain.md) — o artigo toca mais os domínios de aplicação e tecnologia; cobre negócio apenas de leve e dados quase nada.
- [Arquitetura de Tecnologia](/pt-br/foundations/technology-architecture.md) — frotas separadas, deploys, rollouts e dashboards são os serviços de tecnologia descritos pelo artigo.
- [Arquitetura de Solução](/pt-br/foundations/solution-architecture.md) — o artigo estende essa definição: a plataforma é compartilhada por várias superfícies, em vez de restrita a um projeto.

## 🏛️ Para o Kenji
Esta é a sua interpretação, não a do autor. A lição transferível é a divisão entre capacidades compartilhadas e contexto específico de produto, que surge sempre que uma plataforma de IA ou de governança atende várias unidades de negócio. Para o seu trabalho de arquitetura no MBA, é um caso concreto de definir o escopo de uma capacidade entre superfícies. Pergunta que ele levanta: em uma plataforma que você governa, onde você traçaria a linha entre uma capacidade compartilhada e uma regra de produto, e quem aprova essa linha?

## 📚 Plano de leitura
### A partir do artigo
- [Post do blog da Uber sobre o desenho do marketplace de anúncios](https://www.uber.com/us/en/blog/designing-ads-marketplace/) — a fonte primária; traz as figuras que este artigo apenas legenda.
- [Especificação OpenRTB do IAB Tech Lab](https://iabtechlab.com/standards/openrtb/) — o modelo de exchange aberto com o qual o artigo contrasta.
- [Perfil de Yuriy Bondaruk no LinkedIn](https://www.linkedin.com/in/yuriybondaruk/) — o autor das duas passagens citadas.
### Para aprofundar
- Isolamento bulkhead — o padrão por trás de frotas separadas para classes de tráfego diferentes.
- Leilões de segundo preço — a regra de leilão por trás do exemplo de precificação do feed principal do artigo.
- Architecture Decision Records — uma forma de registrar as decisões de camada, frota e contrato discutidas acima.

## Conceitos
- [coupling-cohesion](/pt-br/concepts/architecture/coupling-cohesion.md)
- [architectural-style](/pt-br/concepts/architecture/architectural-style.md)
- [fault-tolerance](/pt-br/concepts/backend-systems/fault-tolerance.md)
- [distributed-system](/pt-br/concepts/backend-systems/distributed-system.md)
- [observability](/pt-br/concepts/cloud-infra/observability.md)
