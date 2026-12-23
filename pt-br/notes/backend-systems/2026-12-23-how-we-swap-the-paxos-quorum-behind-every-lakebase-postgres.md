---
type: Article Summary
title: Como trocamos o quórum Paxos por trás de cada commit do Lakebase Postgres
description: O Lakebase troca safekeepers com segurança ao versionar a composição do quórum e isolar quóruns antigos, para que nenhum WAL confirmado seja perdido.
resource: https://www.databricks.com/blog/how-we-swap-paxos-quorum-behind-every-lakebase-postgres-commit
tags:
- backend-systems
- distributed-systems
- consensus
- write-ahead-log
- fencing-token
- distributed-system
- fault-tolerance
- availability-reliability
- transactions-acid
- optimistic-concurrency
- object-storage
- serverless
- idempotency
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-23T06:47:00-03:00'
sources:
- resource: https://www.databricks.com/blog/how-we-swap-paxos-quorum-behind-every-lakebase-postgres-commit
  title: How we swap the Paxos quorum behind every Lakebase Postgres commit
  author: Dmitrii Kovalkov, Arseny Sher, Hans Norheim
status: stable
source_url: https://www.databricks.com/blog/how-we-swap-paxos-quorum-behind-every-lakebase-postgres-commit
source: Databricks
source_type: blog
published: '2026-12-17'
domain: backend-systems
subdomain: distributed-systems
concepts:
- consensus
- write-ahead-log
- fencing-token
- distributed-system
- fault-tolerance
- availability-reliability
- transactions-acid
- optimistic-concurrency
- object-storage
- serverless
- idempotency
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/43fbaf74172d819fb724dd026b3dac20
lang: pt-br
translation_of: /notes/backend-systems/2026-12-23-how-we-swap-the-paxos-quorum-behind-every-lakebase-postgres.md
---

## 🎯 Tese central
O Lakebase Postgres só consegue trocar um safekeeper em um banco de dados ativo sem perder dados confirmados se a composição for versionada por um número de geração e a troca for mantida em uma barreira, para que as composições antiga e nova nunca decidam de forma independente.

## 🧭 Por que o autor escreveu o texto
O Lakebase armazena o log de escrita antecipada (WAL) de cada banco de dados em safekeepers espalhados por zonas de disponibilidade, de modo que uma máquina ou zona perdida não faz com que commits se percam. O safekeeper perdido ainda precisa ser substituído enquanto o banco continua gravando, e a forma óbvia de fazer isso (atualizar a lista de membros) pode permitir que dois quóruns confirmem transações conflitantes. Se a tese se sustentar, os safekeepers passam a ser infraestrutura substituível, e patches, aposentadoria de hardware e rebalanceamento podem acontecer sem reiniciar os bancos que dependem deles.

## Introdução: por que substituir um safekeeper é difícil

### Safekeepers e redundância entre zonas
Um safekeeper é um nó de armazenamento que guarda o log de escrita antecipada (WAL) do Postgres de um ou mais bancos de dados. Os safekeepers de cada banco ficam espalhados por zonas de disponibilidade, e cada commit é gravado em um quórum deles antes de retornar ao cliente. Junto com os pageservers redundantes, que servem as páginas do banco, isso torna o armazenamento tolerante à perda de zona, com ou sem alta disponibilidade para o compute ligada. O exemplo do artigo usa três safekeepers: perder uma zona ainda deixa dois de três, que é um quórum.

### Por que a substituição não pode esperar
Com três safekeepers, um banco continua fazendo commits enquanto um deles está fora do ar, mas então não tolera outra falha. A redundância só é restaurada substituindo o safekeeper que falta enquanto o banco ainda atende escritas. O artigo lista vários motivos para substituir um: falhas, hosts que precisam de patch, hardware aposentado e carga que precisa ser rebalanceada.

### Por que o líder não pode conduzir a mudança
Em Raft e em muitos sistemas Multi-Paxos, uma mudança de composição passa pelo líder do consenso e é registrada no log de consenso. No Lakebase, o líder é o compute do Postgres, e muitos computes são escalados a zero. Reiniciar ou acordar cada banco só para substituir uma máquina era inaceitável, então os autores tiraram a mudança das mãos do líder e a colocaram em um serviço separado.

## Como as escritas funcionam no Lakebase Postgres
O artigo afirma o princípio central de forma direta: o WAL define o banco de dados. O WAL registra cada alteração, e o banco pode ser reconstruído a partir dele, então concordar sobre a sequência exata do WAL em caso de falha é o problema de consenso mais crítico do sistema.

### Compute e o proposer de WAL
O compute roda o Postgres, atende consultas e produz WAL. Ele não mantém estado local persistente, porque tudo o que precisa lembrar fica no armazenamento, e é isso que permite escalar computes a zero. Dentro do compute, um componente chamado proposer de WAL envia cada novo registro de WAL aos safekeepers.

### Timeline
Uma timeline é o histórico de WAL de um branch de banco de dados. O Lakebase consegue criar branches de um banco instantaneamente, mas, para este post, uma timeline pode ser lida como o WAL de um banco. Cada timeline tem seu próprio conjunto de safekeepers espalhados por zonas de disponibilidade, e a timeline é a unidade que se move quando esse conjunto muda. O Storage Controller, descrito como o escalonador do armazenamento, decide quais safekeepers hospedam cada timeline e coordena qualquer mudança nesse conjunto.

### Commit por maioria e durabilidade
O Postgres informa que uma transação foi confirmada assim que a maioria dos safekeepers a persistiu. Com o conjunto padrão de três, são dois. O artigo liga isso diretamente ao D do ACID: quando o Postgres confirma uma transação, ela sobrevive à falha de um nó. A mesma maioria permite que o banco continue rodando enquanto uma minoria de seus safekeepers está indisponível, por exemplo durante uma falha de hardware ou uma atualização contínua.

### Eleição Paxos por termo
Dois computes podem estar brevemente vivos para uma mesma timeline: um novo compute pode iniciar enquanto um antigo, isolado por uma partição, ainda está rodando. Os safekeepers evitam WAL conflitante com um protocolo Paxos que elege um proposer de WAL por termo, onde um termo é uma época de liderança que só cresce. Um proposer precisa coletar votos de uma maioria antes de poder anexar e confirmar WAL. Um safekeeper recusa mensagens de um termo anterior e passa para um termo mais novo quando o vê. Como quaisquer duas maiorias de uma composição fixa se sobrepõem, pelo menos um safekeeper leva o que foi aprendido em uma eleição para a seguinte.

> 🔎 Contexto adicionado: uma maioria de um conjunto de três é qualquer dois membros, por isso dois de três podem fazer commit e quaisquer duas maiorias precisam compartilhar pelo menos um membro.

Os autores executam a eleição Paxos uma vez por termo, e não a cada commit. Depois de eleito, o proposer transmite o WAL, e cada commit espera apenas que uma maioria o persista, então não há uma rodada extra de eleição no caminho do commit.

### Pageservers e object storage
Os safekeepers são ajustados para gravar o WAL em disco o mais rápido possível, que é justamente o que um commit normalmente espera. Os pageservers então ingerem o WAL de forma assíncrona, fora do caminho do commit, constroem um índice para leituras rápidas de páginas e mantêm o histórico de longo prazo em object storage. Os safekeepers guardam apenas a cauda do WAL que ainda não está no object storage, o que mantém a frota de consenso barata de operar e as migrações rápidas.

## Você não pode simplesmente trocar um membro de um quórum Paxos
Suponha que uma timeline viva nos safekeepers A, B e C, e que A deva ser substituído por D.

### A troca ingênua
A abordagem tentadora é atualizar uma lista do service discovery de {A, B, C} para {B, C, D}. O problema é que um proposer que ainda usa a lista antiga pode fazer commit por A e B, enquanto um proposer que usa a lista nova faz commit por C e D. Essas duas maiorias não se sobrepõem, então os dois escritores podem acreditar que têm um quórum.

> ❌ **Antipadrão — atualizar a lista de membros no lugar:** substituir {A, B, C} por {B, C, D} no service discovery e deixar cada proposer trocar assim que percebe a mudança. **Por que as pessoas fazem isso:** parece uma simples mudança de configuração, e a falha só aparece com uma corrida. **Consequência:** duas maiorias não sobrepostas podem fazer commit cada uma, produzindo dois históricos válidos, mas conflitantes. **Correção:** versionar a composição e manter a troca em uma barreira, como o resto do artigo descreve.

### O exemplo do banco
O artigo ilustra a corrida com um cliente que tem $1,000. Um compute desatualizado, que não percebeu a mudança de composição, processa uma transferência de $750 para Bob e a confirma no LSN 42 por A e B. No mesmo momento, o novo compute processa uma transferência de $750 da mesma conta para Alice e a confirma no LSN 42 por C e D. Ambos os computes veem um saldo de $1,000, as duas transferências passam na verificação, as duas alcançam um quórum e as duas informam sucesso. O banco confirmou $1,500 em transferências a partir de uma conta que tinha $1,000. Cada histórico de WAL é internamente consistente, mas, qualquer que seja o histórico que sobreviva, uma transação confirmada desaparece.

### Por que parar as escritas não é a resposta
Parar as escritas durante a troca evitaria a maior parte da corrida, mas transformaria uma manutenção rotineira de armazenamento em indisponibilidade visível ao usuário, e em algumas falhas nem seria possível. A migração também precisa sobreviver a falhas durante a própria migração: a reinicialização de um processo, uma queda de rede, um compute desatualizado isolado por uma partição ou outro safekeeper que cai. Em todo momento o sistema precisa responder a duas perguntas: qual composição é a atual e quando é seguro mudar para uma nova?

## Fazendo certo, parte 1: versionando configurações
O artigo observa que a mudança de composição é um problema resolvido, descrito na literatura tanto do lado teórico quanto do lado de engenharia, mas que ainda leva tempo para ser absorvido. A primeira pergunta é qual composição é a atual, e cada componente precisa conseguir dizer, inclusive os desatualizados ou isolados.

### Relógios lógicos e a geração
Os autores tornam a composição uma configuração explícita e a versionam com um contador chamado geração, que sobe a cada mudança. Sistemas distribuídos usam esses contadores como relógios lógicos, porque as máquinas não podem confiar nos relógios de parede umas das outras, então numeram os eventos e comparam os números. O artigo remonta a ideia ao artigo de Lamport de 1978. Os termos do Paxos são outro relógio lógico.

### A configuração de composição
Cada timeline tem uma configuração de composição com três campos:
1. Geração: um número que só cresce.
2. Conjunto atual: os safekeepers que atualmente hospedam a timeline.
3. Novo conjunto: os safekeepers para os quais ela está se movendo, presente apenas durante uma migração.

O Storage Controller decide a ordem em seu próprio banco de dados, mas nenhum componente precisa consultar a configuração ali. Uma configuração mais nova se propaga: cada membro que a recebe passa para ela, e os safekeepers recusam trabalhar com qualquer outra.

### Gerações isolam configurações antigas
A geração é um fencing token. Uma geração mais nova substitui todas as anteriores, e duas configurações diferentes nunca compartilham uma geração. Os safekeepers persistem a configuração e recusam pedidos de voto e WAL de qualquer geração diferente da sua.

### Gerações vêm antes dos termos
A geração adiciona uma segunda dimensão aos termos. O termo responde "quem é o escritor atual?", e a geração responde "quem são os membros atuais?". Os membros elegem o escritor, então a composição precisa ser definida primeiro. Em cada mensagem recebida, um safekeeper verifica a geração primeiro e o termo depois.

### Compare-and-swap dá uma única ordem
O Storage Controller mantém a configuração autoritativa em um banco de dados fortemente consistente e a altera com um compare-and-swap (CAS) atômico: grava o próximo valor apenas se o valor anterior ainda for o esperado. Duas tentativas concorrentes de migração não conseguem criar, ambas, a próxima geração, então as mudanças têm uma única ordem durável, mesmo quando várias instâncias do controlador disputam.

A versionagem resolve qual configuração prevalece quando os componentes discordam: a mais nova. Ela não consegue fazer com que todos troquem no mesmo instante, porque cada um fica sabendo de uma nova configuração no seu próprio tempo. Resta a segunda pergunta: quando é seguro trocar.

## Fazendo certo, parte 2: a barreira de troca
Se o Storage Controller pulasse diretamente de uma geração com {A, B, C} para uma com {B, C, D}, a troca ingênua voltaria. Por um momento, um proposer que já viu a nova geração e outro que ainda não a viu poderiam, cada um, fazer commit por maiorias que não se sobrepõem.

> ❌ **Antipadrão — salto direto entre gerações:** passar de {A, B, C} diretamente para {B, C, D} sem nenhum estado intermediário. **Por que as pessoas fazem isso:** a composição-alvo é a única coisa que parece importante. **Consequência:** um proposer desatualizado continua fazendo commit por {A, B}, que é o exemplo do banco de novo. **Correção:** uma barreira de duas condições com consenso conjunto no meio.

A troca segura tem duas fases. A nova configuração é anunciada primeiro, e a troca só se completa quando duas condições são verdadeiras, nesta ordem. Juntas, formam a barreira.

### Condição 1: isolar a configuração antiga
Uma maioria do conjunto antigo precisa ficar sabendo da troca, para que nada seja confirmado apenas pela configuração antiga. Sem isso, um proposer desatualizado continua fazendo commit pela maioria antiga.

### Condição 2: a nova maioria alcança
Depois que a configuração antiga está isolada, o sistema consegue saber até onde ela poderia ter confirmado. Antes que a troca se complete, uma maioria da nova configuração precisa ter todo esse WAL. O exemplo do artigo: uma transferência confirmada apenas em A e B. {C, D} é uma maioria do novo conjunto, mas, se D ainda não tiver uma cópia e C estiver atrasado, um escritor eleito por C e D nunca enxerga a transferência, e a transferência confirmada desaparece silenciosamente.

### Consenso conjunto
O consenso conjunto vale por um curto período em que toda eleição e todo commit precisam de uma maioria do conjunto antigo e uma maioria do novo. As escritas continuam fluindo, e tudo o que é confirmado a partir daí já está em uma maioria do novo conjunto. O que resta para a condição 2 é o WAL confirmado pela configuração antiga antes do isolamento, que a etapa de alcance trata. No exemplo, B e C pertencem aos dois conjuntos e formam uma maioria de cada um.

## O algoritmo de migração
A migração de {A, B, C} para {B, C, D} tem duas fases: a fase 1 entra na configuração conjunta, e a fase 2 finaliza a nova.

### Fase 1: estabelecer o consenso conjunto
1. Criar a configuração conjunta. O Storage Controller usa CAS para gravar uma nova geração com conjunto atual {A, B, C} e novo conjunto {B, C, D}.
2. Isolar a configuração antiga. O controlador envia a configuração conjunta a uma maioria do conjunto antigo. Quando isso tem sucesso, um proposer que usa apenas a geração antiga não consegue reunir uma maioria antiga, porque toda maioria antiga possível intersecta a maioria que já avançou. A partir das respostas, o controlador registra uma posição de sincronização, um limite superior conservador de até onde a configuração antiga poderia ter confirmado WAL.
3. Semear o novo membro. O safekeeper D puxa uma cópia da timeline do conjunto antigo. As escritas podem continuar chegando, então D pode estar um pouco atrasado quando a cópia termina. O histórico completo de WAL não é necessário: os pageservers já enviam o WAL ao object storage, e o WAL que chegou lá não é mais necessário nos safekeepers. Só os registros mais recentes precisam ser copiados, o que normalmente leva bem menos de um segundo.
4. Tornar D alcançável. O controlador entrega ao serviço de gerenciamento de compute os endereços de {A, B, C, D}, para que o compute consiga alcançar todos os membros de qualquer um dos conjuntos. O momento disso afeta apenas quão logo as escritas podem usar D, não a segurança, porque os votos só contam a partir dos membros da configuração.
5. Esperar que o novo quórum alcance. O controlador não finaliza até que uma maioria de {B, C, D} tenha chegado à posição de sincronização. A cópia inicia a transferência, mas provar que a nova maioria alcançou é a condição de segurança. O controlador também eleva o termo do novo conjunto até o termo mais alto que a maioria antiga reportou, para que dois escritores não sejam eleitos com o mesmo termo, um em cada configuração.

Quando o proposer de WAL aprende a configuração conjunta, toda eleição e todo commit precisam de uma maioria do conjunto antigo e uma do novo. B e C formam uma maioria dos dois, então o WAL continua fluindo durante o período conjunto mesmo se A estiver indisponível. A troca tem um pequeno custo: os commits pausam brevemente enquanto o proposer passa para a nova configuração. Isso não é uma reinicialização do Postgres nem do compute, e as sessões dos clientes continuam conectadas, o que torna a abordagem adequada para manutenção planejada sem indisponibilidade.

### Fase 2: tornar o novo conjunto autoritativo
6. Confirmar a configuração final. Quando a condição de sincronização é verdadeira, o controlador faz outro CAS, gravando a próxima geração com {B, C, D} como conjunto atual e sem novo conjunto.
7. Publicar e reconciliar. O controlador envia a configuração final a uma maioria do novo conjunto e informa ao serviço de gerenciamento de compute que o compute não precisa mais de A. Um reconciliador em segundo plano remove a timeline de A se A se tornar alcançável.

A limpeza considera as gerações. Um pedido atrasado do passado não consegue apagar uma timeline que já migrou de volta para o mesmo safekeeper, e a mesma regra de isolamento por geração protege toda cópia ou remoção atrasada.

## O que acontece quando uma migração é interrompida?
O protocolo foi projetado para parar com segurança em cada etapa. A finalização ainda precisa de uma maioria alcançável dos conjuntos antigo e novo, então a segurança não garante progresso. O que ele garante é que um timeout, uma reinicialização ou um destino indisponível nunca faça perder WAL confirmado nem permita que ele se divida em históricos conflitantes.

### A configuração durável registra a etapa
Um novo conjunto preenchido significa que a timeline está em consenso conjunto. O controlador também registra qual geração cada serviço downstream já viu, para que uma nova tentativa saiba quais notificações ainda estão pendentes.

### As operações são idempotentes
O controlador pode repetir com segurança a publicação de uma configuração, a cópia de uma timeline, a verificação da posição de sincronização ou a notificação ao serviço de gerenciamento de compute.

### O CAS resolve disputas
Se dois controladores tentarem migrar a mesma timeline, apenas um consegue criar a próxima geração. O outro vê o conflito e ou para, ou continua a migração que já foi registrada.

### Abortar é seguro antes da finalização
Durante o consenso conjunto, todo commit ainda precisa de uma maioria do conjunto original, então esse conjunto mantém todo o WAL confirmado. Se D ficar indisponível no meio da migração, ou se o destino errado tiver sido escolhido, o controlador pode gravar uma geração mais alta que descarte o novo conjunto e volte para {A, B, C}. As gerações só avançam, então um aborto nunca faz as gerações retrocederem.

### Limpeza assíncrona com isolamento
Uma migração não espera para sempre para remover dados de um membro antigo inalcançável, e um pedido de limpeza desatualizado não consegue sobrepor uma composição mais nova.

O artigo aponta para o protocolo completo em um RFC de design e afirma que seu núcleo foi verificado por model checking em TLA+.

## Como outros sistemas fazem
O resumo do artigo: todas as soluções colocam as configurações em ordem e mantêm a troca em uma barreira até que ela seja segura.

### Raft
O Raft mantém as configurações como entradas em seu log replicado, o equivalente do WAL do Lakebase, então o log as ordena e nenhum número separado é necessário. Para trocar, o Raft pode usar consenso conjunto ou mudar um servidor por vez, o que a tese recomenda.

### MongoDB
O MongoDB mantém as configurações fora do log, como o Lakebase, mas seu primary (o equivalente do compute) emite cada uma, numerada por termo e versão. Com uma troca de nó por vez, as maiorias antiga e nova sempre se sobrepõem, então não é preciso consenso conjunto. A barreira fica entre as mudanças: a próxima mudança só começa depois que a atual está totalmente consolidada.

### Amazon Aurora
O Aurora numera as composições com épocas e permite que uma segunda mudança comece antes que a primeira termine. As escritas então precisam de um quórum em todo conjunto de membros que as duas mudanças podem produzir, o que dá quatro no exemplo do artigo. O Lakebase executa uma mudança por vez.

### Vertical Paxos
No Vertical Paxos, um mestre externo ordena as configurações, mas cada uma pertence a um termo de líder, e esse líder executa a mudança. As configurações do Lakebase não pertencem a nenhum termo, então o próprio Storage Controller executa a mudança.

A comparação do artigo: o consenso conjunto permite que o Lakebase mova uma timeline para qualquer configuração em uma única mudança, como faz o Raft, enquanto o MongoDB precisa de duas mudanças para substituir A por D. As gerações permitem fazer isso sem um compute ativo. No Raft e no MongoDB, o líder conduz a mudança.

## De uma timeline a esvaziar um nó
Cada migração move uma timeline, mas o objetivo operacional é maior: esvaziar um safekeeper inteiro quando ele falha ou está programado para aposentadoria.

### Esvaziando um safekeeper
Para esvaziar um nó, o Storage Controller para de atribuir novas timelines a ele, escolhe substitutos que mantenham a distribuição pretendida entre domínios de falha e migra as timelines afetadas, muitas por vez. Como a etapa de migração de cada timeline é durável, um esvaziamento interrompido retoma de onde parou: as timelines já concluídas permanecem concluídas, e as que estavam pela metade são retomadas ou abortadas com segurança. O artigo descreve isso como transformar a substituição de safekeepers de uma indisponibilidade coordenada do banco em uma operação do controlador, com o mesmo mecanismo servindo para recuperação de falhas, manutenção, rotação de hardware e rebalanceamento de capacidade.

## Bônus: desanexar completamente timelines ociosas
A migração ao vivo também pode desanexar uma timeline dos safekeepers por completo. Isso ajuda quando um banco foi escalado a zero e sua timeline está ociosa há muito tempo, já que manter arquivos locais e estado em memória em vários safekeepers desperdiça recursos e atrasa esvaziamentos futuros.

### Desanexar como mudança de composição para object storage
Desanexar é um caso especial do mesmo protocolo. A timeline primeiro entra em uma configuração conjunta cujo destino é o object storage, em vez de outro conjunto de safekeepers. O compute não consegue falar o protocolo de consenso dos safekeepers com o object storage, então não consegue alcançar o quórum de destino, e as escritas ficam efetivamente congeladas. Para uma timeline ociosa, escalada a zero, nenhum compute é esperado de qualquer forma, e o congelamento também bloqueia um compute desatualizado escondido atrás de uma partição. O safekeeper de origem mais atualizado envia o WAL restante junto com os metadados necessários para restaurar a timeline. Uma configuração final atômica torna o estado no object storage autoritativo, e uma limpeza isolada por geração remove o estado local de todos os safekeepers.

### Anexar ao acordar
Quando o banco volta a iniciar, a operação inversa escolhe um novo conjunto de safekeepers, restaura o WAL e os metadados do object storage e só então habilita as escritas. As mesmas salvaguardas de geração e CAS tornam a desanexação e a anexação repetíveis e seguras, mesmo que existam vários computes ao mesmo tempo. O resultado é que bancos ociosos não deixam nenhum estado de timeline nos safekeepers, o que reduz sua pegada em regime permanente.

## Mudando a composição sem mudar o contrato
A composição dinâmica soa como "substitua A por D", mas a operação real é uma transferência de autoridade cuidadosamente ordenada. A versionagem coloca as configurações em uma única ordem e isola as antigas. A barreira de troca torna segura a passagem de uma configuração para a seguinte, e o consenso conjunto mantém as escritas fluindo enquanto a barreira espera.

A ordem importa: primeiro o quórum antigo fica sabendo que o novo quórum é necessário, depois o novo quórum prova que tem todo registro de WAL que poderia já estar confirmado, e só então a composição antiga é aposentada. Em nenhum momento um registro de WAL confirmado pode se perder. O ponto final do artigo é que os safekeepers se tornam infraestrutura substituível, trocada para falhas, correções, aposentadoria de hardware ou rebalanceamento, sem reiniciar nem acordar os bancos que dependem deles.

## 🧠 Modelos mentais

### Maiorias sobrepostas
**O modelo:** duas maiorias da mesma composição fixa sempre compartilham pelo menos um membro, então o que foi confirmado em um quórum é visível para o seguinte. Duas maiorias tiradas de composições diferentes podem não se sobrepor de forma alguma.
**Como aplicar:** antes de mudar qualquer quórum, verifique se toda maioria antiga possível e toda maioria nova possível se intersectam, ou se o conjunto antigo foi isolado primeiro.

### Ordenação em dois eixos: geração, depois termo
**O modelo:** a geração responde quem são os membros, e o termo responde quem é o escritor. Os membros precisam estar definidos antes de elegerem um escritor, então toda mensagem é verificada pela geração primeiro e pelo termo depois.
**Como aplicar:** quando um sistema tem tanto uma configuração quanto um líder, dê a cada um seu próprio número monotônico e defina qual dos dois é comparado primeiro.

### Isolar, depois alcançar
**O modelo:** uma troca só é segura depois que a configuração antiga está isolada, para não conseguir confirmar nada novo, e a nova maioria contém tudo o que a antiga poderia ter confirmado.
**Como aplicar:** trate qualquer mudança de topologia como uma barreira de duas condições, e escreva o que cada condição prova antes que o passo seguinte seja executado.

### Máquina de estados interrompível
**O modelo:** toda etapa de migração é registrada de forma durável, todo passo é idempotente, e cada aborto ou nova tentativa faz a versão avançar. Uma queda então retoma ou aborta o trabalho em vez de corrompê-lo.
**Como aplicar:** projete operações longas de modo que o estado armazenado, sozinho, diga a uma nova tentativa exatamente o que resta, e de modo que nenhum passo faça retroceder um contador de versão.

## 🔑 Principais conclusões
- Trocar um membro de um quórum no lugar pode permitir que duas maiorias não sobrepostas façam commit de transações conflitantes, como mostra o exemplo da conta de $1,000.
- A composição é versionada por um número de geração que só cresce, e as mudanças são aplicadas com compare-and-swap para que mudanças concorrentes tenham uma única ordem.
- A troca precisa de uma barreira em duas etapas: primeiro isolar uma maioria do conjunto antigo, depois esperar que uma maioria do novo conjunto tenha tudo o que o antigo poderia ter confirmado.
- O consenso conjunto exige uma maioria dos conjuntos antigo e novo durante a migração, o que mantém as escritas fluindo sem reiniciar o compute.
- Mover a composição para fora do log de consenso do líder permite que bancos escalados a zero continuem dormindo durante as migrações de safekeepers.
- Toda etapa é durável e idempotente, então migrações interrompidas e esvaziamentos de nós retomam ou abortam sem perder WAL confirmado.

## 🏛️ Para o Kenji
Onde isso se aplica: em qualquer arquitetura em que um armazenamento replicado, um cluster ou um conjunto de coordenadores muda de composição sob tráfego ativo, a ordem da transferência importa mais que o estado-alvo, e um registro durável de etapa é o que torna recuperável uma transferência que falhou. Questão que isso levanta: quais dos seus sistemas mudam de composição ou de propriedade atualizando uma lista, e o design deles alguma vez permite que dois subgrupos ajam com base em visões diferentes dessa lista? Isto é uma interpretação, não a do autor.

## 📚 Plano de leitura
### Do artigo
- [How Lakebase architecture stays resilient to cloud failures](https://www.databricks.com/blog/how-lakebase-architecture-stays-resilient-cloud-failures) — o post complementar sobre como o armazenamento sobrevive a falhas, base para este artigo.
- [Artigo de Lamport de 1978 sobre tempo e relógios](https://lamport.azurewebsites.net/pubs/time-clocks.pdf) — a origem da ideia de relógio lógico por trás de gerações e termos.
- [Tese de Raft de Ongaro](https://github.com/ongardie/dissertation) — as seções 4.1 a 4.3 cobrem o consenso conjunto e a mudança de composição de um servidor por vez.
- [Schultz et al., reconfiguração do MongoDB (OPODIS 2021)](https://arxiv.org/abs/2102.11960) — a abordagem de uma mudança por vez e sua especificação TLA+ sem log.
- [Verbitski et al., Amazon Aurora (SIGMOD 2018)](https://doi.org/10.1145/3183713.3196937) — seção 4.1 sobre épocas e mudanças de composição sobrepostas.
- [Vertical Paxos](https://lamport.azurewebsites.net/pubs/vertical-paxos.pdf) — um mestre externo ordena as configurações, com líderes executando cada mudança.
- [RFC de design 035, mudança dinâmica de composição de safekeepers](https://github.com/neondatabase/neon/blob/main/docs/rfcs/035-safekeeper-dynamic-membership-change.md) — o protocolo completo, incluindo os casos-limite que o post deixa de lado.
- [Modelo TLA+ da reconfiguração de proposer e acceptor](https://github.com/neondatabase/neon/blob/main/safekeeper/spec/ProposerAcceptorReconfig.tla) — o núcleo verificado por model checking do protocolo.
### Para ir além
- Paxos e consenso multi-decree — o protocolo de eleição de base sobre o qual o artigo se constrói, útil antes de ler as seções de composição.
- Mudanças de configuração no log de consenso do Raft — como as configurações vivem como entradas de log, para comparação com um design fora do log.
- Compare-and-swap para coordenar mudanças de configuração — uma primitiva comum para ordenar mudanças entre controladores concorrentes.

## 🔗 Conceitos
- [Consenso](/pt-br/concepts/backend-systems/consensus.md)
- [Log de escrita antecipada (WAL)](/pt-br/concepts/data/write-ahead-log.md)
- [Fencing token](/pt-br/concepts/backend-systems/fencing-token.md)
- [Sistema distribuído](/pt-br/concepts/backend-systems/distributed-system.md)
- [Tolerância a falhas e redundância](/pt-br/concepts/backend-systems/fault-tolerance.md)
- [Disponibilidade e confiabilidade](/pt-br/concepts/backend-systems/availability-reliability.md)
- [Transação e ACID](/pt-br/concepts/data/transactions-acid.md)
- [Concorrência otimista](/pt-br/concepts/data/optimistic-concurrency.md)
- [Object storage](/pt-br/concepts/cloud-infra/object-storage.md)
- [Serverless](/pt-br/concepts/cloud-infra/serverless.md)
- [Idempotência](/pt-br/concepts/backend-systems/idempotency.md)
