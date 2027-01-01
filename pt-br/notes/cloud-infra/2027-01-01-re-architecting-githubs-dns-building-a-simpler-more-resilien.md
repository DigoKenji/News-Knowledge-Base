---
type: Article Summary
title: 'Re-arquitetando o DNS do GitHub: construindo uma pilha mais simples e mais resiliente'
description: O GitHub consolidou seu DNS em uma única pilha PowerDNS que responde a partir de estado replicado localmente,
  em vez de transferências de zona.
resource: https://blog.github.com/engineering/architecture-optimization/re-architecting-githubs-dns-building-a-simpler-more-resilient-stack
tags:
- cloud-infra
- replication-partitioning
- consistency-models
- shadow-testing
- object-storage
- caching
- anycast-routing
- fault-tolerance
- observability
generated:
  by: claude-haiku (Project_News daily run)
  at: '2027-01-01T06:47:00-03:00'
sources:
- resource: https://blog.github.com/engineering/architecture-optimization/re-architecting-githubs-dns-building-a-simpler-more-resilient-stack
  title: 'Re-architecting GitHub’s DNS: Building a simpler, more resilient stack'
  author: Fabian Aguilar Gomez
status: stable
source_url: https://blog.github.com/engineering/architecture-optimization/re-architecting-githubs-dns-building-a-simpler-more-resilient-stack
source: GitHub blog
source_type: blog
published: '2026-12-28'
domain: cloud-infra
concepts:
- replication-partitioning
- consistency-models
- shadow-testing
- object-storage
- caching
- anycast-routing
- fault-tolerance
- observability
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/448baf74172d8170abddf23a6555669b
lang: pt-br
translation_of: /notes/cloud-infra/2027-01-01-re-architecting-githubs-dns-building-a-simpler-more-resilien.md
---

## 🎯 Tese central
O GitHub substituiu sua pilha interna de DNS em camadas por uma única plataforma PowerDNS consolidada, na qual cada host responde consultas a partir de estado replicado localmente, em vez de repassar dados de zona dos servidores primários para os secundários.

## 🧭 Por que o autor escreveu
O artigo parte de um problema operacional: quando uma consulta DNS interna falhava no GitHub, os mesmos sintomas podiam vir do resolvedor, do servidor autoritativo ou do sistema de sincronização de registros, então o diagnóstico e a recuperação eram lentos. A equipe Edge Foundation defende que menos componentes, menos transferências entre sistemas e um design em que cada host serve a partir de registros locais tornam as falhas mais fáceis de diagnosticar e as mudanças mais fáceis de gerenciar. Se isso estiver certo, um incidente toca menos sistemas e a recuperação depende de entender menos comportamentos.

## Problema inicial
A equipe Edge Foundation opera várias partes críticas da porta de entrada do GitHub: DNS, CDN, rede de borda e GitHub Pages. O design legado de DNS era frágil porque uma única consulta podia depender de três sistemas DNS diferentes, cada um com uma responsabilidade distinta.

### Resolvedor recursivo e cache
O Unbound era o resolvedor recursivo e a camada de cache. Ele recebia as consultas DNS, reaproveitava respostas em cache quando podia e encaminhava as solicitações que precisavam de resolução autoritativa. Os clientes falam com essa camada primeiro, então toda consulta passa por ela, e o cache dela decide com que frequência o restante da cadeia é acionado.

### Servidor de nomes autoritativo intermediário
O NSD respondia pelas zonas para as quais estava configurado. Ele ficava entre os resolvedores e o primário oculto, então a camada de serviço era um salto separado, com configuração e comportamento próprios.

### Primário oculto
O PowerDNS era o primário oculto e a fonte dos dados DNS autoritativos. Ele mantinha as informações canônicas de zona, e a camada de serviço obtinha suas atualizações a partir dele. Em termos de DNS, um primário é a cópia-mestra de uma zona, e "oculto" significa que ele é uma fonte de replicação, não um servidor que responde diretamente aos clientes.

### Provedores autoritativos externos
O DNS público acrescentava outra camada. O GitHub usava o Amazon Route 53 e o NS1 como provedores autoritativos externos para zonas voltadas à internet, o que dava redundância fora da própria infraestrutura. Cada provedor tinha sua própria API, modelo de configuração, comportamento de propagação e superfície de monitoramento, então manter os registros sincronizados entre eles tornava mais difícil validar e solucionar problemas nas mudanças de DNS público.

### Transferências entre sistemas
O ponto central desta seção é que o problema eram as transferências entre sistemas, e não um sistema específico. Uma resolução falha podia se originar no cache, na camada intermediária de serviço, na fonte autoritativa ou no caminho de sincronização que os conecta, então a recuperação dependia de entender os três sistemas.

**Figura.** DNS interno legado. O cliente consulta o Unbound (resolvedor recursivo e cache; acertos de cache são respondidos diretamente). Falhas de cache em zonas internas vão para o NSD (zonas autoritativas internas), e falhas de cache em nomes públicos vão para o DNS amplo da internet. O PowerDNS, o primário oculto com dados canônicos de zona, alimenta o NSD por replicação de zona (AXFR/IXFR), separada das consultas dos clientes.

No design legado, o caminho de replicação do PowerDNS para o NSD era separado do caminho que as consultas dos clientes percorrem. Essa separação é exatamente o caminho de sincronização que o artigo identifica como parte da superfície de falha.

## Excelsior
Com nome de código inspirado na nave da classe Excelsior, a nova arquitetura interna de DNS padroniza toda a pilha no PowerDNS. Uma única família de produtos cobria todos os papéis de DNS que a equipe precisava. O PowerDNS Recursor substituiu o Unbound na resolução recursiva e no cache, e o PowerDNS Authoritative Server substituiu o NSD e a camada anterior de PowerDNS autoritativo. A consolidação transformou três sistemas operados separadamente em uma única plataforma e reduziu a pegada necessária a uma máquina por implantação.

### PowerDNS Recursor
O Recursor cuida da resolução recursiva e do cache, função que o Unbound exercia antes. Ele vem da mesma família de produtos do servidor autoritativo, que é o ponto da consolidação.
> 🔎 Contexto adicionado: um recursor responde às consultas dos clientes a partir do cache ou perguntando a outros servidores em nome do cliente. Neste design, ele também encaminha as consultas de zonas locais para o servidor autoritativo no mesmo host.

### PowerDNS Authoritative Server
O Authoritative Server serve as zonas mantidas no host. Ele substitui tanto o NSD quanto a camada autoritativa anterior do PowerDNS, então um único componente passa a cumprir dois papéis que o design legado mantinha separados. Seu estado fica em um banco LMDB local, do qual o restante deste design depende.

### dnsdist
A consolidação também deu à equipe acesso ao dnsdist, a camada de gerenciamento de tráfego com reconhecimento de DNS do PowerDNS. Ele é o primeiro salto que uma consulta de cliente alcança em um host Excelsior.
> 🔎 Contexto adicionado: o dnsdist fica na frente dos servidores DNS e direciona as consultas recebidas para eles. O artigo não detalha suas regras, então considere seu papel exato na configuração do GitHub conforme descrito no artigo: gerenciamento de tráfego na frente de cada host.

**Figura.** Um host Excelsior. Cliente -> dnsdist -> PowerDNS Recursor (resolução recursiva e cache) -> PowerDNS Authoritative (serve zonas locais) para zonas internas, ou DNS amplo da internet para falhas de cache em nomes públicos. O Zone Updater consulta a API REST do Authoritative e atualiza os forward-zones do recursor. Estado: o Authoritative lê um LMDB local; o Lightning Stream lê e mescla esse estado, e publica e recupera snapshots no Azure Blob Storage, pelo qual os outros hosts se sincronizam. O DNS é servido a partir do estado local; o Blob Storage não está no caminho da consulta.

A propriedade-chave do host está declarada diretamente na figura: o DNS é servido a partir do estado local, e o Blob Storage não está no caminho da consulta.

## Validando o Excelsior com dnstap
O [dnstap](https://dnstap.info/) foi central para a forma como a equipe validou o Excelsior. Antes de mover o tráfego de produção, eles usaram sua capacidade de shadowing para duplicar consultas DNS reais e enviar uma cópia para a nova pilha PowerDNS, enquanto a pilha existente continuava fornecendo a resposta voltada ao cliente. Como a resposta da shadow nunca era devolvida ao solicitante, o Excelsior pôde ser exercitado com tráfego de produção representativo sem colocar a disponibilidade em risco.

### Shadowing como validação
O shadowing permitiu à equipe comparar os caminhos antigo e novo, identificar diferenças de resposta e observar latência e uso de recursos sob carga realista. Ele produziu evidências de que a pilha consolidada se comportava corretamente e dava conta da demanda de produção antes de ser tornada autoritativa para consultas reais. O resultado do artigo é uma arquitetura mais simples, com menos transferências entre sistemas, observabilidade mais consistente e um caminho orientado por dados para a virada.

**Figura.** Shadowing. No host dns-cache, o Unbound responde ao cliente pelo DNS legado e emite mensagens dnstap (protobuf) para um serviço dnstap-monitor, que reproduz as consultas para o Excelsior por um balanceador de carga e lê as respostas.

**Figura.** Painel de monitoramento dnstap, cerca de uma hora de tráfego reproduzido (valores lidos do gráfico, aproximados): contagem de replays em torno de 1M por intervalo; o donut de respostas que coincidem é quase inteiramente de uma cor, e nenhuma porcentagem é legível; o tempo máximo de resposta do Unbound fica em geral entre 200-400 ms nos hosts, e o do Recursor em torno de 200-250 ms; o p99 do Recursor fica em geral entre 20-50 ms. Um donut de 'quem é mais rápido?' mostra um lado vencendo na grande maioria dos casos, mas sua legenda não está visível.

O painel sustenta a afirmação do artigo apenas na direção: o tempo máximo de resposta do Recursor fica abaixo do do Unbound legado (valores aproximados lidos do gráfico), e a taxa de coincidência não pode ser lida na figura. O artigo não dá percentuais exatos, então a comparação exata não está disponível aqui.

## Indo além das transferências de zona
A replicação tradicional de DNS depende de transferências de zona completas ou incrementais, AXFR e IXFR, para copiar dados de zona de um servidor autoritativo primário para seus secundários. A equipe optou por não fazer das transferências de zona a base do Excelsior, porque elas preservariam a mesma hierarquia primário-secundário que eles queriam eliminar. As transferências exigem permissões, notificações, coordenação de números de série e conhecimento explícito de quais servidores são donos ou consumidores de cada zona. Elas também amarram a distribuição de estado à disponibilidade e à conectividade de hosts autoritativos designados. O artigo acrescenta que a falta de observabilidade deixava a equipe voando às cegas, sem saber quais zonas estavam atualizadas.

### Transferências de zona (AXFR e IXFR)
As transferências de zona são a forma padrão de DNS para copiar uma zona de um primário para seus secundários. O AXFR copia a zona inteira e o IXFR copia apenas as mudanças. A objeção do artigo não é que as transferências não funcionem, mas que elas codificam uma hierarquia e um modelo de coordenação que o novo design queria remover.
> 🔎 Contexto adicionado: uma zona é a parte do espaço de nomes DNS pela qual um servidor autoritativo responde, como um domínio e seus registros.

### Todo host roda a mesma pilha
Todo host Excelsior roda a mesma pilha autoritativa e recebe o mesmo estado replicado. Um host não precisa localizar um primário nem solicitar uma transferência antes de servir uma zona. Cada máquina é independentemente útil, e o caminho especial de transferência é removido da sincronização de estado normal.

> ❌ **Antipadrão - Transferências de zona como espinha dorsal do estado:** replicação primário-secundário como principal forma de mover dados autoritativos entre hosts, que é o que o artigo descreve como o modelo tradicional. **Por que as pessoas fazem isso:** é o mecanismo padrão de replicação de DNS, como o artigo descreve. **Consequência:** a distribuição depende da disponibilidade e da conectividade dos hosts autoritativos designados, e os operadores não conseguem ver quais zonas estão atuais. **Correção:** dar a todo host a mesma pilha e o mesmo estado replicado, para que um host possa servir uma zona sem localizar um primário ou solicitar uma transferência.

## Replicando o estado do PowerDNS com o Lightning Stream
Para distribuir o estado entre hosts Excelsior, a equipe escolheu o [Lightning Stream](https://github.com/PowerDNS/lightningstream), uma ferramenta de código aberto do PowerDNS que sincroniza bancos LMDB do PowerDNS Authoritative por meio de armazenamento de objetos compartilhado. Seu modelo multi-escritor permite que qualquer instância publique mudanças enquanto todas as instâncias convergem para uma visão global de dados DNS eventualmente consistente.

### Lightning Stream
O Lightning Stream é o motor de replicação. Cada instância pode publicar mudanças, e as instâncias convergem para os mesmos dados ao longo do tempo, em vez de instantaneamente. Seu armazenamento é plugável, o que importa porque a implementação original tinha como alvo apenas armazenamento compatível com S3.
> 🔎 Contexto adicionado: consistência eventual significa que réplicas podem discordar brevemente, mas convergem quando as escritas se estabilizam. Multi-escritor significa que qualquer nó pode aceitar mudanças, não apenas um primário designado.

### Simpleblob e o backend Azure
O Excelsior precisava do Azure Blob Storage, então a equipe [contribuiu](https://github.com/PowerDNS/simpleblob/pull/114) com um backend Azure para o [Simpleblob](https://github.com/PowerDNS/simpleblob), a biblioteca Go do PowerDNS que fornece uma interface comum para operações de armazenamento de objetos. Em seguida, eles integraram esse backend ao Lightning Stream. O motor de sincronização permanece livre de lógica de armazenamento específica de provedor, porque os detalhes de armazenamento ficam atrás da interface comum.

> ❌ **Antipadrão - Fork interno permanente:** manter uma modificação privada de uma ferramenta upstream para acrescentar um backend que faltava. **Por que as pessoas fazem isso:** o artigo não dá um motivo; um patch privado costuma ser o caminho mais rápido para obter um backend que falta. **Consequência:** a equipe manteria a divergência indefinidamente. **Correção:** contribuir com a mudança upstream, como a equipe fez, o que também tornou a opção Azure disponível para outros usuários do Lightning Stream.

### Snapshots e convergência
Com o backend Azure no lugar, o Lightning Stream lê as mudanças do banco LMDB local de cada host e armazena snapshots em um container compartilhado do Blob Storage. Outros hosts Excelsior recuperam esses snapshots e os mesclam em seus próprios bancos. As chaves DNSSEC e outros estados autoritativos se movem junto com o banco, então todo host alcança a mesma visão sem transferências de zona diretas entre servidores.

**Figura.** Painel de velocidade média de propagação de registros: registros individuais levam de cerca de 0.5 a 1.7 minutos; a propagação média de estado é 1.07 minutes (faixa exibida de 32.5 s a 1.6 min).

O Blob Storage é um ponto de coordenação durável, não parte do caminho da consulta DNS. Cada host responde consultas a partir de seu banco local e pode continuar servindo durante uma interrupção temporária do armazenamento. O compromisso que o design aceita aparece nesses números: a propagação leva minutos, não milissegundos.

## Mantendo o recursor sincronizado
Replicar o banco autoritativo resolve apenas parte do problema. O recursor também precisa saber quais zonas estão disponíveis localmente e devem ser enviadas ao serviço autoritativo. A equipe construiu o Zone Updater para gerenciar essa relação de forma explícita.

### Zone Updater
O Zone Updater consulta a API REST do PowerDNS Authoritative, compara as zonas autoritativas disponíveis localmente com a configuração atual do recursor e detecta adições ou remoções. Quando o conjunto de zonas muda, ele reescreve a configuração de [forward-zones](https://doc.powerdns.com/recursor/settings.html#forward-zones) do recursor para que as consultas dessas zonas vão ao servidor autoritativo local. Em seguida, o recursor recarrega a configuração direcionada sem usar AXFR ou IXFR para descobrir e copiar a zona.
> 🔎 Contexto adicionado: uma forward zone informa a um recursor qual servidor consultar para nomes dentro de um determinado domínio, em vez de resolvê-los pela hierarquia DNS mais ampla.

### Separando a movimentação de dados do roteamento de consultas
O Lightning Stream distribui os dados de zona, e o Zone Updater torna esses dados alcançáveis pelo caminho da consulta. O artigo argumenta que essa separação é mais observável e controlável do que usar transferências de zona tanto para movimentar estado quanto para coordenar servidores. Cada responsabilidade pode ser inspecionada e alterada isoladamente.

**Figura.** Fluxo do cliente. Requisição do cliente (/etc/resolv.conf) -> host físico? Anycast; host Azure? Azure Load Balancer -> dnsdist -> PowerDNS Recursor -> em cache? retorna o resultado em cache; não está em cache e a zona está em forward-zones (interna)? PowerDNS Authoritative; caso contrário (externa) recursão para a internet; o resultado volta pelo recursor ao cliente.

O fluxo do cliente mostra o caminho completo. Em hosts físicos, a requisição chega a um nó pelo roteamento anycast, e em hosts Azure ela passa por um Azure Load Balancer. Daí segue para o dnsdist e para o Recursor, que ou devolve um resultado em cache, ou responde pelo servidor autoritativo local para zonas listadas em forward-zones, ou faz recursão para a internet.

## Leve isto com você
O argumento de fechamento do artigo é que consolidar os papéis recursivo, autoritativo e de gerenciamento de tráfego dentro do ecossistema PowerDNS reduz o número de sistemas e transferências em cada consulta. Afastar-se das transferências de zona eliminou o acoplamento operacional entre servidores primários e secundários. O Lightning Stream com o Azure Blob Storage deu à equipe uma forma durável e nativa do Azure de replicar dados DNS, e o Zone Updater mantém o roteamento do recursor alinhado às zonas disponíveis em cada host.

O artigo diz que essas mudanças tornam a pilha mais fácil de implantar, validar, observar e recuperar. Cada host serve a partir de estado local, as atualizações percorrem caminhos definidos e menos componentes especializados precisam ser coordenados durante mudanças rotineiras ou incidentes.

**Conheça os blocos de construção.** [Saiba mais sobre o PowerDNS](https://github.com/PowerDNS/pdns) e [veja como o Lightning Stream funciona](https://github.com/PowerDNS/lightningstream).

## 🧠 Modelos mentais
### Faça shadow da resposta, nunca a devolva
**O modelo:** um sistema novo pode receber tráfego de produção real como cópia, enquanto o sistema antigo ainda produz a resposta voltada ao cliente. Sua saída é comparada e medida, mas não pode afetar o resultado.
**Como aplicar:** antes da virada, duplique consultas reais para o candidato, descarte suas respostas para os clientes e compare comportamento, latência e uso de recursos sob carga realista.

### Separe a movimentação de estado do roteamento de consultas
**O modelo:** um componente move dados entre hosts, e outro componente muda o que o caminho de consulta usa. Cada um pode então ser observado e alterado sem o outro.
**Como aplicar:** pergunte, para qualquer design de sincronização, qual componente move os dados e qual deles os torna alcançáveis, e se cada um pode ser verificado isoladamente.

### Mantenha o armazenamento de coordenação fora do caminho da consulta
**O modelo:** o armazenamento compartilhado pode coordenar a replicação, mas não deve ser necessário para responder uma consulta. Os hosts continuam servindo a partir do estado local quando o armazenamento está indisponível.
**Como aplicar:** verifique se uma consulta depende de uma chamada remota no momento da requisição. Se depender, uma indisponibilidade do armazenamento vira uma indisponibilidade do DNS.

## 🔑 Principais conclusões
- O modo de falha legado eram as transferências entre cache, servidor intermediário, fonte autoritativa e caminho de sincronização, não um componente isolado.
- O Excelsior substituiu três sistemas DNS operados separadamente por uma única plataforma PowerDNS, com uma máquina por implantação.
- O shadowing do dnstap permitiu à equipe comparar os caminhos antigo e novo com consultas reais de produção, sem devolver respostas shadow aos clientes.
- As transferências de zona foram rejeitadas porque mantêm a hierarquia primário-secundário e amarram a distribuição de estado a hosts designados.
- O Lightning Stream replica o estado LMDB de cada host por meio do Azure Blob Storage, com o backend Azure contribuído upstream pelo Simpleblob.
- A propagação é medida em minutos (propagação média de estado de 1.07 minutes no painel), e o Blob Storage fica fora do caminho da consulta.
- O Zone Updater mantém os forward-zones do recursor alinhados às zonas autoritativas locais de cada host, de modo que o roteamento segue os dados.

## 🏛️ Para o Kenji
_Esta é uma interpretação, não do autor._ A mesma separação entre movimentação de estado e roteamento de consultas se aplica a qualquer arquitetura com uma hierarquia primário-secundário, incluindo as camadas de dados e integração que você revisa. O artigo também sugere que um shadow run com tráfego real é uma forma mais barata de ganhar confiança para a virada do que um ambiente de teste. Quais dos seus sistemas atuais dependem de um primário designado que um design de estado replicado poderia eliminar, e que observabilidade você precisaria ter primeiro para saber que as réplicas estão atualizadas?

## 📚 Plano de leitura
### Do artigo
- [Lightning Stream](https://github.com/PowerDNS/lightningstream) - a ferramenta de replicação de código aberto no centro do design de estado.
- [dnstap](https://dnstap.info/) - o padrão de captura por trás da validação com shadowing.
- [PowerDNS Recursor](https://www.powerdns.com/powerdns-recursor) - o componente que substituiu o Unbound.
- [PowerDNS Authoritative Server](https://doc.powerdns.com/authoritative/index.html) - o componente que substituiu o NSD.
- [dnsdist](https://www.powerdns.com/powerdns-dnsdist) - a camada de gerenciamento de tráfego na frente de cada host.
- [Contribuição ao Simpleblob](https://github.com/PowerDNS/simpleblob/pull/114) - a mudança do backend Azure, útil para ver como o trabalho upstream foi delimitado.
- [forward-zones](https://doc.powerdns.com/recursor/settings.html#forward-zones) - a configuração do recursor que o Zone Updater reescreve.
- [PowerDNS](https://github.com/PowerDNS/pdns) - o projeto principal, para o ecossistema mais amplo.
### Para ir além
- Transferências de zona no DNS (AXFR e IXFR) - para ver o que o design abriu mão e por que o artigo as rejeita.
- Shadow testing e espelhamento de tráfego - técnicas gerais para validar um novo sistema com tráfego real.
- Replicação multi-escritor eventualmente consistente - o modelo por trás da convergência do Lightning Stream.
- Roteamento anycast - como um endereço IP compartilhado envia cada cliente a um host próximo.

## 🔗 Conceitos
- [Replicação e particionamento (sharding)](/pt-br/concepts/backend-systems/replication-partitioning.md)
- [Modelos de consistência](/pt-br/concepts/backend-systems/consistency-models.md)
- [Shadow testing](/pt-br/concepts/software-engineering/shadow-testing.md)
- [Object storage](/pt-br/concepts/cloud-infra/object-storage.md)
- [Cache](/pt-br/concepts/backend-systems/caching.md)
- [Roteamento anycast](/pt-br/concepts/backend-systems/anycast-routing.md)
- [Tolerância a falhas e redundância](/pt-br/concepts/backend-systems/fault-tolerance.md)
- [Observabilidade (logs, métricas, traces)](/pt-br/concepts/cloud-infra/observability.md)
