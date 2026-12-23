---
type: Article Summary
title: Apresentando o rate limiting global
description: Limites de taxa por data center deixam passar o tráfego distribuído, então a Cloudflare conta globalmente e replica apenas as chaves que precisam disso.
resource: 'https://blog.cloudflare.com/global-rate-limiting'
tags:
- backend-systems
- reliability
- rate-limiting
- anycast-routing
- distributed-system
- consistency-models
- caching
- replication-partitioning
- load-balancing-backpressure
- admission-control
- fault-tolerance
- scalability
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-23T06:47:00-03:00'
sources:
- resource: 'https://blog.cloudflare.com/global-rate-limiting'
  title: Introducing global rate limiting
  author: Andrew Jeffery, Andrei Berlin, Daniele Molteni
status: stable
source_url: 'https://blog.cloudflare.com/global-rate-limiting'
source: Cloudflare
source_type: blog
published: '2026-12-21'
domain: backend-systems
subdomain: reliability
concepts:
- rate-limiting
- anycast-routing
- distributed-system
- consistency-models
- caching
- replication-partitioning
- load-balancing-backpressure
- admission-control
- fault-tolerance
- scalability
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/43fbaf74172d8110addbccd3716c7465
lang: pt-br
translation_of: /notes/backend-systems/2026-12-23-introducing-global-rate-limiting.md
---

## 🎯 Tese central
Um limite de taxa que conta requisições separadamente em cada data center não consegue proteger uma origem de tráfego espalhado pelo mundo. Por isso, a Cloudflare conta globalmente e replica apenas a pequena parcela de contadores que são de fato usados em vários lugares.

## 🧭 Por que o autor escreveu o texto
Rate limiting existe para impedir que qualquer ator consuma demais um recurso compartilhado. Os limites atuais da Cloudflare contam por data center, então a chave de API ou a sessão de um cliente pode exceder a capacidade real da origem enquanto cada verificação local continua passando. Se a tese estiver certa, o cliente pode definir um único limite que corresponda ao que a origem aguenta, com base em características além dos endereços IP.

## Abertura: o anúncio (sem título no artigo)
O artigo abre enquadrando o rate limiting como uma primitiva central de segurança, que impede o uso excessivo por qualquer ator e incentiva um uso mais justo. A Cloudflare descreve sua rede como uma das maiores redes proxy anycast do mundo, com mais de 340 data centers atendendo mais de 500 Tbps. Os autores afirmam que isso permite atender 95% da população conectada à Internet com menos de 50 ms de latência, e absorver ataques DDoS muito grandes sem que os clientes percebam.

O anúncio em si é que os limites de taxa configurados agora se aplicam ao tráfego total de todos os 340+ data centers, e não a cada data center isoladamente. Os contadores de todas as localidades são combinados em uma única contagem global, e cada data center aplica a regra sobre ela. O recurso reutiliza a infraestrutura e o algoritmo de janela deslizante por trás do rate limiting existente, e está em acesso antecipado como parte do Advanced Rate Limiting. Regras baseadas em IP não usam contadores globais.

### Rate limiting
> 🔎 Contexto adicionado: Rate limiting limita quantas requisições um cliente ou chave pode fazer em uma janela de tempo, como 10 requisições a cada 10 segundos. Seu papel é proteger a capacidade compartilhada, incluindo um servidor de origem atrás de um proxy.

O artigo o chama de primitiva central de segurança: um controle cujo objetivo é justiça e proteção, não apenas ajuste de vazão.

### Rede anycast
> 🔎 Contexto adicionado: No roteamento anycast, muitos servidores compartilham um mesmo endereço IP, e a rede entrega cada requisição ao mais próximo. Os proxies da Cloudflare ficam atrás desse endereço, então o tráfego de um usuário normalmente chega a um data center próximo.

O artigo se apoia nessa propriedade: o tamanho da rede permite absorver grandes ataques, e também significa que o tráfego de um cliente se divide entre muitos pontos de entrada locais.

### Rate limiting global
O novo comportamento é que o limite de uma regra se aplica à soma das contagens de todos os data centers. O artigo deixa explícito que isso se soma à contagem por janela deslizante existente, e não a substitui.

## O problema com o rate limiting atual
Com o rate limiting atual das Rulesets, as requisições são limitadas no escopo do data center. O anycast encaminha cada usuário ao data center mais próximo, que avalia as regras usando apenas sua visão local. O exemplo do artigo usa um limite de 10 requisições a cada 10 segundos: as requisições correspondentes em São Francisco abaixo do limite continuam até a origem.

### Contagem por data center
Cada data center mantém seu próprio contador para cada regra. Para limites baseados em IP, isso funciona bem, porque o roteamento por IP é geograficamente estável, especialmente nas janelas de escala de minutos usadas na contagem. Deixa de funcionar quando as regras casam com headers ou outras características, ou quando uma equipe quer limitar o total de requisições a um caminho, independentemente do IP de origem.

### Contadores particionados e a perda da visão global
O segundo exemplo do artigo torna a lacuna concreta. Com um limite de 10 requisições a cada 10 segundos, seis requisições correspondentes em SFO e seis em LHR (Londres) ficam cada uma abaixo do limite local, mas a origem recebe 12 requisições. Tráfego espalhado por data centers pode, portanto, exceder o limite global pretendido pela aplicação e ainda assim ficar abaixo do limite em todos eles, deixando as origens desprotegidas contra tráfego altamente distribuído.

A proteção atual contra DDoS da Cloudflare pode coordenar entre data centers para ataques distribuídos com base em informações de IP. Ela não permite que os clientes apliquem limites personalizados, específicos da aplicação, de forma global.

> ❌ **Anti-padrão — ajustar limites por data center por tentativa e erro:** definir um limite separado para cada data center e ajustá-lo até que a origem se comporte. **Por que as pessoas fazem isso:** a plataforma não oferece contagem global, então o único controle disponível é um número local. **Consequência:** o limite fica fracamente acoplado à capacidade real da origem, e um pico distribuído ainda passa. **Correção:** contar a característica globalmente, para que um único limite reflita o tráfego que a origem de fato recebe.

Com o limite global, seis requisições de SFO e seis de LHR cruzam o limite juntas, e as requisições seguintes são bloqueadas antes de chegar à origem, com base nas contagens combinadas.

## Como funciona o rate limiting global
As requisições correspondentes são contabilizadas imediatamente no data center de borda por onde entram na rede. A replicação em camadas agrega e sincroniza periodicamente essas contagens entre as localidades, para que cada data center avalie o tráfego contra totais globais continuamente atualizados. Os autores mantêm a latência das requisições mínima avaliando localmente e sincronizando deltas em segundo plano. O custo é que as métricas globais podem ficar atrasadas durante picos bruscos.

### Contagem assíncrona e o backstop local
A contagem global é assíncrona. As requisições são avaliadas com base nos valores de contador mais recentes disponíveis, e não depois de uma ida e volta entre regiões. As contagens podem ficar atrasadas durante picos bruscos, então requisições extras podem passar antes que todos os data centers percebam que o limite global foi atingido.

Para cobrir essa janela, cada data center também verifica a regra contra sua própria contagem local, como hoje. Se um data center cruzar o limite antes que a contagem global alcance, ele aplica a regra imediatamente. Se a coordenação global estiver atrasada ou indisponível, as regras voltam à aplicação por data center, então a proteção nunca é mais fraca do que era sem a contagem global.

### Quem tem acesso e como usar
O rate limiting global é habilitado por regra, marcando uma caixa de seleção no dashboard ou removendo `cf.colo.id` do campo `characteristics` pela API. Funciona com todos os campos, exceto `ip.src` e `cf.unique_visitor_id` como características. O acesso está em acesso antecipado para clientes do Advanced Rate Limiting, por meio da equipe de conta.

#### Características
Uma característica é a chave pela qual a regra conta, como uma chave de API ou um ID de sessão. O ponto do artigo é que chaves de alta cardinalidade como essas são exatamente onde a contagem por data center falha, e por isso o recurso as tem como alvo.

## Como construímos
O artigo reduz o problema a um requisito: replicar um contador e seu valor de um servidor em um data center para outro servidor em outro data center. A dificuldade está em fazer isso na escala de mais de 340 data centers e dezenas de bilhões de contadores ativos.

### Observando a distribuição geográfica dos contadores
Replicar todos os contadores em todos os lugares desperdiçaria banda, já que a maioria dos contadores nunca sai do seu data center de origem. A equipe usou análises de requisições amostradas para perguntar, para cada contador, em quantos data centers ele foi lido ou incrementado. Como os dados são fortemente amostrados, calcularam uma estimativa pessimista e uma otimista, e ambas contaram a mesma história.

Os números principais são estes. Cerca de 99% dos contadores são incrementados a partir de um único data center dentro de suas janelas observadas de 10 minutos e 12 horas. A distribuição de frequência cai acentuadamente: há mais de 100 vezes menos chaves vistas em dois data centers do que em um, e cerca de 10 vezes menos novamente para três. O problema, portanto, não é replicar dezenas de bilhões de contadores, mas encontrar o cerca de 1% que precisa de replicação e replicá-lo de forma rápida e barata.

#### Cardinalidade de contadores
Cardinalidade é o número de chaves distintas que uma regra cria a partir de suas características. O artigo observa que existem dezenas de bilhões de contadores ativos no mundo, alguns incrementados com muita frequência e outros quase nunca.

#### Estimativa baseada em amostragem
Análises amostradas não conseguem contar cada chave exatamente, então os autores limitam a resposta com uma estimativa pessimista e uma otimista. A concordância entre as duas dá confiança na conclusão sem contagens exatas.

### Descobrindo os contadores globais
A equipe primeiro tentou prever quais contadores se tornariam globais. Isso falhou: a previsão criou casos extremos em que um contador realmente global era ignorado ou um local era replicado, tornou a capacidade e a precisão difíceis de raciocinar, e era difícil de explicar aos clientes ou a si mesmos.

Em vez disso, construíram um registro global barato de todos os contadores ativos que responde a uma pergunta: este contador é acessado em algum outro lugar do mundo? Um serviço de descoberta roda globalmente e coleta pequenas impressões digitais (hashes) de chaves de contadores. Uma camada central superior as reúne e registra de qual data center veio cada impressão digital. Quando a mesma impressão digital chega de um segundo lugar, o contador é promovido e precisa ser replicado para cima na hierarquia. Cada camada de data center encaminha os hashes do seu data center e recebe essas promoções.

#### Hashing de impressões digitais
Um hash da chave é bem menor do que a chave em si, então o registro pode armazenar e comparar muito mais chaves. O artigo aceita colisões: duas chaves que compartilham um hash só fazem com que contadores extras sejam replicados, o que não é catastrófico.

#### Promoção
Uma promoção é o sinal de que um contador foi visto em mais de um lugar e precisa ser replicado para onde é necessário. É o que reduz o volume de replicação ao pequeno conjunto que abrange regiões.

> ❌ **Anti-padrão — prever qual estado será global:** tentar prever com antecedência quais contadores precisarão de tratamento global. **Por que as pessoas fazem isso:** a previsão parece mais barata do que observar. **Consequência:** ela ignora contadores globais reais, replica os que não podem ser globais e torna o comportamento difícil de explicar. **Correção:** observar o acesso real entre localidades com um registro barato, e deixar que os dados observados decidam.

### Replicando os contadores globais
Quando o conjunto é pequeno, ele ainda precisa ser movido. Enviar cada contador diretamente de um data center para mais de 340 outros desperdiçaria banda de rede e poderia sobrecarregar data centers que não foram construídos para isso. A equipe usou então um modelo em camadas baseado em push.

A camada mais baixa roda em processo dentro do proxy de requisições (FL2), então o overhead em cada requisição fica mínimo. Periodicamente, ela sincroniza atualizações delta e pedidos de valores com a camada do data center, que em sua maioria os agrega antes de sincronizar com a camada superior, a região. A camada da região então compartilha informações peer-to-peer. As atualizações sobem pela hierarquia, e as camadas inferiores assinam contadores das camadas superiores para receber valores agregados de menor volume, aplicando backpressure quando não conseguem acompanhar. O sistema é assíncrono, então uma falha de máquina deixa ele trabalhando com dados locais. Ele também é totalmente em memória, e uma política de cache mais a data de expiração de cada contador decidem quais contadores manter quando a memória é limitada.

#### Replicação em camadas baseada em push
Os dados sobem por uma hierarquia (proxy, data center, região) como deltas, em vez de ir de todo nó para todos os outros nós. Isso distribui o trabalho e limita o fan-out. O trade-off é o atraso de propagação, que o artigo aceita.

#### Backpressure
Uma camada receptora sinaliza para cima quando não consegue acompanhar, para que o remetente desacelere em vez de sobrecarregá-la. Os assinantes das camadas superiores recebem valores agregados, o que mantém o volume baixo.

#### Contadores em memória com remoção de cache
Manter os contadores em memória torna o acesso rápido, mas a memória é limitada. Uma política de cache mantém os contadores mais úteis, e a data de expiração de cada contador orienta a remoção, para que contadores obsoletos sejam descartados.

> ❌ **Anti-padrão — replicação por fan-out direto:** cada data center envia seus contadores diretamente para todos os outros data centers. **Por que as pessoas fazem isso:** é o desenho mais simples de desenhar. **Consequência:** a banda cresce com o número de data centers, e sites menores ou mais antigos podem ser sobrecarregados. **Correção:** um modelo de push em camadas que agrega em cada nível e deixa as camadas inferiores assinarem o que precisam.

## O que vem a seguir
Chegar à disponibilidade geral significa resolver problemas que só aparecem em escala total. Regras sobre características de alta cardinalidade, como IDs de sessão ou chaves de API, produzem muitíssimas chaves para o serviço de descoberta gerar impressões digitais, embora poucas delas se tornem globais. A equipe também quer encurtar a janela de propagação, para que um contador visto em vários data centers seja aplicado globalmente antes que um pico passe. Ambas as metas precisam ser atingidas enquanto a replicação continua confiável em mais de 340 data centers com hardware diferente.

A longo prazo, o plano é a disponibilidade geral do Advanced Rate Limiting e do Workers. Até lá, o acesso é feito pela equipe de conta.

### Características de alta cardinalidade
IDs de sessão e chaves de API criam muito mais chaves do que endereços IP, então o custo de descoberta e contagem cresce, embora a maioria das chaves permaneça local. Essa é a pressão de escala que o artigo aponta como o principal problema em aberto.

### A janela de propagação
A janela é o tempo entre um contador ser visto em vários lugares e todos os data centers aplicarem o limite global. Reduzi-la diminui quantas requisições podem passar durante um pico.

## Agradecimentos
Os autores dizem que o projeto levou quase um ano de esforço de muitas pessoas. Eles creditam os colaboradores das fases iniciais e da primeira versão, a visão de produto que orientou o projeto, o serviço de descoberta construído durante um estágio, a integração com o FL2, e a liderança e o apoio por trás do trabalho.

## 🧠 Modelos mentais
### Encontre as chaves compartilhadas raras
**O modelo:** a maioria dos contadores é usada em um só lugar, então o custo da coordenação global é definido pela pequena parcela que abrange vários lugares, e não pelo total de chaves.
**Como aplicar:** antes de desenhar a replicação, meça em quantas localidades cada chave é de fato usada, e replique apenas as chaves que ultrapassam esse limite.

### Conte localmente, reconcilie em segundo plano
**O modelo:** as decisões usam a visão local mais recente, enquanto os totais globais chegam de forma assíncrona e podem ficar atrasados durante picos.
**Como aplicar:** aceite uma defasagem limitada para os agregados globais, mantenha uma verificação local como backstop e torne o atraso uma parte explícita do desenho.

### Volte para a regra local mais fraca, não para nada
**O modelo:** quando a coordenação falha, o sistema volta à aplicação por localidade, mais antiga, então nunca fica menos protegido do que antes do recurso existir.
**Como aplicar:** para qualquer novo controle distribuído, defina o modo degradado como o comportamento anterior e teste se ele é alcançado quando o coordenador está indisponível.

### Registre primeiro, nunca preveja
**O modelo:** um registro barato que responde "já vimos isto em outro lugar?" vence uma previsão de quais itens vão importar.
**Como aplicar:** quando uma decisão depende de um uso que você não consegue prever, colete sinais baratos (hashes, contagens) e deixe a promoção observada conduzir a ação.

## 🔑 Principais conclusões
- Limites de taxa por data center permitem que o tráfego espalhado por localidades exceda o limite pretendido de uma origem enquanto toda verificação local continua passando; o exemplo do artigo é 12 requisições chegando à origem contra um limite de 10.
- O rate limiting global soma as requisições correspondentes em mais de 340 data centers e aplica um único limite, mas apenas para características além dos endereços IP, como chaves de API e IDs de sessão.
- Cerca de 99% dos contadores são incrementados a partir de um único data center nas janelas observadas de 10 minutos e 12 horas, então replicar apenas a minoria compartilhada é o núcleo do desenho.
- Prever quais contadores se tornariam globais falhou na prática; um registro global barato de impressões digitais de chaves que registra promoções funcionou.
- A replicação é baseada em push e em camadas (proxy, data center, região), com backpressure e cache em memória, então nenhum data center precisa enviar para todos os mais de 340 outros.
- As contagens globais são assíncronas e podem ficar atrasadas durante picos bruscos, então cada data center também aplica seu limite local, e o sistema volta à aplicação por data center quando a coordenação está indisponível.
- Os problemas em aberto restantes são as chaves de alta cardinalidade e a janela de propagação, que precisa encolher antes da disponibilidade geral.

## 🏛️ Para o Kenji
Trabalho de arquitetura em nível staff costuma encontrar este formato: um controle correto localmente, mas errado globalmente, em que a correção é uma visão global assíncrona com um backstop local. O movimento mais transferível do artigo é trocar a previsão pela observação barata, e dimensionar a replicação pelo número de lugares em que uma chave é de fato usada. Uma pergunta que ele levanta para os seus próprios desenhos: quais dos seus limites ou quotas locais se somam silenciosamente a um número global que ninguém está acompanhando, e para qual modo degradado eles voltam quando o coordenador falha? (Esta é uma interpretação, não do autor.)

## 📚 Plano de leitura
### Do artigo
- [Relatório de ameaças DDoS 2025 Q4](https://blog.cloudflare.com/ddos-threat-report-2025-q4) — a escala dos ataques distribuídos que a rede foi construída para absorver.
- [post sobre o algoritmo de janela deslizante](https://blog.cloudflare.com/counting-things-a-lot-of-different-things/) — o método de contagem que o rate limiting global reutiliza.
- [como damos sentido a dados demais](https://blog.cloudflare.com/how-we-make-sense-of-too-much-data/) — como análises amostradas sustentam estimativas em escala de internet.
- [FL2](https://blog.cloudflare.com/20-percent-internet-upgrade/) — o proxy de requisições onde roda a camada inferior de replicação.
- [documentação das regras de rate limiting](https://developers.cloudflare.com/waf/rate-limiting-rules/) — quais características você pode casar e como as regras são configuradas.
### Para ir além
- Modelos de consistência, de eventual a linearizável — para avaliar o que um contador global defasado garante.
- Roteamento anycast e seu efeito em onde o tráfego chega — para entender por que limites baseados em IP continuam locais.
- Conjuntos baseados em hash e fingerprinting com colisões — para raciocinar sobre os falsos positivos do registro.
- Backpressure em sistemas em camadas e de streaming — para projetar o modelo de assinatura entre camadas.

## 🔗 Conceitos
- [Rate limiting](/pt-br/concepts/backend-systems/rate-limiting.md)
- [Roteamento anycast](/pt-br/concepts/backend-systems/anycast-routing.md)
- [Sistema distribuído](/pt-br/concepts/backend-systems/distributed-system.md)
- [Modelos de consistência](/pt-br/concepts/backend-systems/consistency-models.md)
- [Cache](/pt-br/concepts/backend-systems/caching.md)
- [Replicação e particionamento (sharding)](/pt-br/concepts/backend-systems/replication-partitioning.md)
- [Balanceamento de carga e backpressure](/pt-br/concepts/backend-systems/load-balancing-backpressure.md)
- [Controle de admissão](/pt-br/concepts/backend-systems/admission-control.md)
- [Tolerância a falhas e redundância](/pt-br/concepts/backend-systems/fault-tolerance.md)
- [Escalabilidade (vertical e horizontal)](/pt-br/concepts/backend-systems/scalability.md)
