---
type: Narration
title: 'Reestruturando o DNS do GitHub: construindo uma pilha mais simples e mais resiliente'
description: 'Episódio em áudio (cerca de 7 minutos) sobre a nota "Reestruturando o DNS do GitHub: construindo uma pilha mais
  simples e mais resiliente".'
narrates: /notes/cloud-infra/2027-01-01-re-architecting-githubs-dns-building-a-simpler-more-resilien.md
lang: pt-br
order: 2
est_minutes: 7
style: dialogue
notion_url: https://app.notion.com/p/448baf74172d8170abddf23a6555669b
translation_of: /audio/cloud-infra/2027-01-01-re-architecting-githubs-dns-building-a-simpler-more-resilien.md
---

A: {Upbeat, curious, leaning in} Hoje o papo é sobre DNS, o domain name system, no GitHub. Parece coisa de encanador, né? <short pause> Por que um arquiteto deveria se importar?

B: {Calm, confident, with a hint of a smile} Porque quando a resolução falha, nada mais funciona. O artigo é "Re-architecting GitHub's DNS", de Fabian Aguilar Gomez, publicado no blog do GitHub no fim de dezembro. |Uhum.| O principal resultado: três sistemas de DNS rodando separados viraram um só.

A: {Skeptical, half laughing} Três sistemas pra uma consulta só? <chuckles> Isso parece o próprio problema.

B: {Calm, explanatory} Exato. O texto defende que o problema estava nas passagens entre os sistemas, não em nenhuma caixa isolada.

A: {Curious, leaning in} Então qual é a grande ideia?

B: {Calm, confident explanation with natural pauses} O GitHub substituiu o DNS interno, em camadas, por uma única plataforma PowerDNS. Cada host responde a partir da própria cópia local dos dados, em vez de receber cópias repassadas por um servidor principal.

A: {Reflective} Então, resumindo em uma frase: menos saltos, e cada host carrega o que precisa. <short pause> Ficou claro?

B: {Amused, relaxed} Isso aí. Menos saltos, cópias locais.

A: {Curious, leaning in} Me explica o caminho antigo. O que acontecia numa consulta?

B: {Calm, confident explanation with natural pauses} Os clientes batiam primeiro num recursive resolver, chamado Unbound. Um parênteses rápido: um recursive resolver responde do cache quando consegue, e pergunta a outros servidores em nome do cliente quando não consegue. <short pause> Ou seja, o cache decidia quantas vezes o resto da cadeia era acionado.

A: {Quick, interested} E o resto da cadeia?

B: {Calm, explanatory} Os cache misses de nomes internos iam pro NSD, um authoritative server, que responde pelas zonas que ele guarda. Um parênteses rápido: uma zona é a fatia do namespace pela qual um servidor responde, tipo um domínio e os registros dele. Por trás do NSD ficava o PowerDNS como hidden primary, a cópia mestra dos dados. |Isso.|

A: {Dry, half serious} E os nomes públicos? <short pause>

B: {Calm} As zonas públicas também passavam pelo Amazon Route 53 e pelo NS1, cada um com o próprio modelo de configuração. Manter os registros sincronizados entre todos eles tornava as mudanças difíceis de validar. |Uhum.|

A: {Sympathetic, a little winded} Então uma falha de resolução podia começar em quatro lugares. Boa sorte pra descobrir qual.

B: {Calm} Isso, e aí é que dói. Os sintomas eram iguais, tanto se a falha estivesse no resolver, no authoritative server ou no caminho de sincronização entre eles.

A: {Upbeat, curious} Então, o que substituiu tudo isso?

B: {Calm, confident explanation with natural pauses} O novo design tem o codinome Excelsior. Todos os papéis agora rodam em PowerDNS. O PowerDNS Recursor substitui o Unbound, e o PowerDNS Authoritative Server substitui o NSD e a camada authoritative mais antiga. Tudo roda como uma única máquina por deployment.

A: {Surprised, gasping} Uma máquina só? <gasp> Isso é muita coisa numa caixa só.

B: {Calm, explanatory} É justamente a ideia. Cada host roda a mesma pilha, com o dnsdist na frente como primeiro salto. Um parênteses rápido: o dnsdist é a camada de gerenciamento de tráfego do PowerDNS, que direciona as consultas que chegam para os servidores por trás dele.

A: {Curious, leaning in} Como eles confiaram nisso antes de ir pro ar?

B: {Calm, confident explanation with natural pauses} Shadowing. Eles usaram o dnstap pra copiar consultas reais pra nova pilha, enquanto a antiga seguia respondendo os clientes. As respostas da cópia nunca foram devolvidas. Um parênteses rápido: shadowing quer dizer que um sistema novo recebe tráfego real como cópia, e a saída dele é medida, mas nunca afeta o resultado.

A: {Skeptical, teasing} Legal. Mas ganhou mesmo?

B: {Measured} O dashboard só sustenta a direção. O tempo máximo de resposta do Recursor parece menor que o do Unbound, mas a taxa de correspondência não dá pra ler, e o artigo não traz percentuais exatos. |Hum.| Então eu diria que é animador, não prova.

A: {Pushing, curious} Agora a grande decisão de design. Por que não usar as zone transfers padrão?

B: {Calm, explanatory} Porque as zone transfers mantêm exatamente a hierarquia que a equipe queria remover. Um parênteses rápido: uma zone transfer copia uma zona de um primary para os secondaries dela. O AXFR copia a zona inteira, o IXFR só as mudanças. Os dois precisam de permissões, notificações e coordenação de serial number.

A: {Dry, a little wry} E ninguém conseguia ver quais zonas estavam atualizadas. <short pause>

B: {Calm} Isso, a equipe tava no escuro. |Uhum.| Então escolheram o Lightning Stream, uma ferramenta open-source do PowerDNS. Ele publica as mudanças do banco local de cada host por meio de object storage compartilhado, aqui o Azure Blob Storage. Um parênteses rápido: object storage guarda os dados como objetos nomeados em buckets planos, não como arquivos numa árvore de pastas.

A: {Curious} Cada host precisa se coordenar com todos os outros?

B: {Calm, confident explanation with natural pauses} Não. O Lightning Stream é multi-writer, então qualquer instância pode publicar. Um parênteses rápido: eventually consistent quer dizer que as réplicas podem discordar por um tempo, mas convergem quando as escritas se acomodam. A equipe também contribuiu com um backend do Azure para o Simpleblob, no upstream, em vez de manter um fork privado.

A: {Upbeat} Upstream em vez de fork, boa.

B: {Calm} E os detalhes de storage ficam atrás de uma interface comum, então o sync engine não precisa de lógica específica de provedor.

A: {Curious, quick} Quão rápido uma mudança se espalha?

B: {Calm, explanatory} Uns um minuto, em média. Registros individuais variavam de cerca de meio minuto a um pouco menos de dois. Esse é o trade-off: minutos, não milissegundos.

A: {Curious} E o recursor? Como ele sabe quais zonas são locais?

B: {Calm, explanatory} O Zone Updater. Ele consulta a REST API do authoritative server, compara as zonas dele com a configuração do recursor e reescreve as forward zones quando o conjunto muda. Um parênteses rápido: uma forward zone diz a um recursor qual servidor consultar pelos nomes de um domínio. Então as consultas vão direto pro servidor local.

A: {Upbeat, practical} Onde isso apareceria num sistema que um arquiteto projeta?

B: {Calm, explanatory} O padrão é a lição. Separe o movimento dos dados do roteamento das consultas, assim você consegue inspecionar cada um sozinho. O fluxo do cliente passa por anycast em hosts físicos, por um Azure Load Balancer em hosts Azure, e depois pelo dnsdist e pelo Recursor. Um parênteses rápido: anycast quer dizer que muitos servidores compartilham um mesmo endereço IP, e a rede entrega cada requisição ao mais próximo.

A: {Pleased, nodding along} Então uma requisição cai no nó mais próximo e segue o mesmo caminho em todo lugar.

B: {Calm} Isso. E o DNS é servido a partir do estado local. O Blob Storage não está no caminho da consulta.

A: {Serious, leaning in} Com o que a gente deve tomar cuidado?

B: {Calm, explanatory} Primeiro, as zone transfers como espinha dorsal do estado. A distribuição então depende de hosts designados estarem no ar, e você não consegue ver quais zonas estão atualizadas.

A: {Skeptical} E remendar uma ferramenta upstream em privado?

B: {Calm} Isso é um fork interno permanente. Você manteria a divergência para sempre. A solução é contribuir com o upstream, como eles fizeram.

A: {Pointed, emphatic} E o mais importante: mantenha o storage fora do caminho da consulta. <short pause> Se uma consulta precisa de uma chamada remota na hora, uma queda do storage vira uma queda de DNS.

B: {Serious, a little grim} É. Os hosts continuam servindo do estado local quando o storage cai, e essa é a graça toda. |Ah.|

A: {Warm, unhurried, summarizing} <long pause> Resumo rápido. O GitHub juntou uma consulta de três sistemas numa única pilha PowerDNS. Cada host responde a partir do próprio estado replicado, sem zone transfers. E o shadowing de tráfego real deu evidências antes da virada.

A: {Reflective} Duas perguntas de revisão pra você, Kenji. Por que as respostas do shadowing nunca foram enviadas aos clientes? E do que uma consulta nunca pode depender na hora da requisição?
