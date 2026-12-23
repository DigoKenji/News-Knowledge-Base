---
type: Narration
title: Como trocamos o quórum Paxos por trás de cada commit do Lakebase Postgres
description: 'Episódio em áudio (cerca de 8 minutos) sobre a nota "Como trocamos o quórum Paxos por trás de cada commit do Lakebase Postgres".'
narrates: /notes/backend-systems/2026-12-23-how-we-swap-the-paxos-quorum-behind-every-lakebase-postgres.md
lang: pt-br
order: 2
est_minutes: 8
style: dialogue
notion_url: https://app.notion.com/p/43fbaf74172d819fb724dd026b3dac20
translation_of: /audio/backend-systems/2026-12-23-how-we-swap-the-paxos-quorum-behind-every-lakebase-postgres.md
---
A: {Upbeat, curious, leaning in} O papo de hoje é "Como trocamos o quórum Paxos por trás de cada commit do Lakebase Postgres", da Databricks, escrito por Dmitrii Kovalkov, Arseny Sher e Hans Norheim. Por que quem trabalha com arquitetura deveria se ligar nisso?

B: {Calm, confident explanation with natural pauses} Porque trocar uma máquina em um banco de dados ao vivo parece rotina, e pode perder transferências confirmadas sem fazer barulho. <short pause> O Lakebase guarda o write-ahead log, ou WAL, de cada banco em safekeepers espalhados por availability zones. Um desvio rápido: um write-ahead log registra cada mudança antes de ela tocar nos dados, então o banco pode ser reconstruído depois de uma queda.

A: {Curious, a little skeptical} Se uma máquina morre, o banco continua funcionando, né?

B: {Calm, measured} Mais ou menos. Com três safekeepers, se um cai, sobram dois, e isso é um quórum: a maioria que precisa concordar antes de um commit contar. Só que você não aguenta mais uma falha, então o que faltou precisa ser substituído enquanto as escritas continuam. |Pois é.|

A: {Thoughtful} Então por que não deixar o líder conduzir a troca, como o Raft faz?

B: {Explaining, matter-of-fact} Aqui o líder é o compute do Postgres, e muitos computes escalam para zero. Acordar todos os bancos só pra trocar uma máquina era inaceitável, então a mudança foi para um serviço separado, o Storage Controller. Um desvio rápido: um protocolo de consenso como o Paxos permite que os nós concordem com um log ordenado, mesmo quando alguns caem.

A: {Upbeat, leaning in} Então, qual é a grande ideia?

B: {Calm, clear} O Lakebase consegue trocar um safekeeper em um banco ao vivo sem perder dados confirmados, mas só se a composição do grupo for versionada por um número de geração e a troca for segurada por uma barreira. Assim, a composição antiga e a nova nunca decidem de forma independente.

A: {Upbeat, quick} Resumindo: versionamento, uma barreira e nenhuma decisão independente. Bora começar pelo conserto tentador.

B: {Calm, confident, a little ominous} O conserto tentador é atualizar a lista do service discovery, de três antigos para três novos. Imagine que a timeline fica no nó antigo e em outros dois. Um proposer desatualizado, a parte do compute que envia o log para os safekeepers, ainda commita pelos dois que ele conhece. Outro proposer, na lista nova, commita pelos outros dois. <short pause> Essas maiorias não se sobrepõem, então os dois acham que têm quórum.

A: {Genuinely surprised} Duas maiorias que não se sobrepõem? Isso quebra o próprio sentido de quórum.

B: {Explaining, slowing down} Quebra. Um desvio rápido: duas maiorias de uma mesma composição fixa sempre compartilham um membro, então tudo que foi commitado em uma fica visível para a próxima. Maiorias de composições diferentes podem não compartilhar nada. |Hum.|

A: {Half laughing} Soa abstrato. Me dá a versão do dinheiro.

B: {Amused, relaxed} <chuckles> O cliente tem um saldo de mil dólares. Um compute desatualizado manda setecentos e cinquenta pro Bob, commitado por dois safekeepers. Enquanto isso, o novo compute manda setecentos e cinquenta pra Alice, da mesma conta, commitado pelos outros dois. Os dois veem saldo de mil dólares e os dois reportam sucesso.

A: {Shocked, half laughing} <gasp> Mil e quinhentos dólares saindo de uma conta de mil dólares?

B: {Calm, serious} Cada histórico é consistente sozinho, mas uma transferência confirmada desaparece. Esse é o anti-pattern: atualizar uma lista de membros no lugar e deixar cada proposer trocar quando perceber.

A: {Thoughtful} Não dá pra simplesmente parar as escritas durante a troca?

B: {Calm, matter-of-fact} Dá, mas a manutenção de rotina virava downtime visível pro usuário, e algumas falhas tornam isso impossível. A migração também precisa sobreviver a reinícios, quedas e computes desatualizados isolados por uma partição. Então o sistema precisa sempre responder duas perguntas: qual composição é a atual, e quando é seguro trocar?

A: {Upbeat, leaning in} Vamos à primeira. Como todo mundo sabe qual composição é a atual? <short pause>

B: {Explaining} Cada composição carrega um número de geração que só sobe. As máquinas não podem confiar nos relógios umas das outras, então contadores assim funcionam como relógios lógicos. A geração também é um fencing token: um número que só aumenta, para que o storage possa recusar pedidos de um detentor mais antigo.

A: {Curious} E os safekeepers recusam qualquer coisa de uma geração anterior?

B: {Calm, confident} Isso. Duas configurações diferentes nunca compartilham uma geração. As mudanças passam pelo Storage Controller, usando compare-and-swap, ou CAS: escreve o próximo valor só se o anterior ainda for o esperado. Assim as mudanças ganham uma ordem durável. |Uhum.|

A: {Thoughtful} O versionamento resolve qual configuração vence: a mais nova. Mas ele não consegue fazer todo mundo trocar no mesmo instante. Então, quando é seguro?

B: {Explaining, slower} A resposta é uma barreira de duas condições. Primeiro, fazer o fencing da configuração antiga: uma maioria do conjunto antigo precisa ficar sabendo da troca, então nada commita só pelo grupo antigo. <short pause> Segundo, depois que o conjunto antigo estiver com fencing, uma maioria do conjunto novo precisa se atualizar e guardar tudo que o conjunto antigo pode ter commitado. |É.|

A: {Curious} E o joint consensus preenche o intervalo entre as duas?

B: {Calm, confident} Isso. Por um tempo curto, toda eleição e todo commit precisam de maioria dos dois conjuntos. As escritas continuam fluindo, e os novos commits já ficam na maioria nova.

A: {Upbeat, eager} Me mostra a migração, de três antigos para três novos.

B: {Calm, step by step} Fase um: escreve a configuração conjunta com compare-and-swap, depois faz o fencing do conjunto antigo e registra uma posição de sincronização. O nó novo copia só o log recente, porque os registros mais antigos já estão no object storage. Aí o controlador espera até uma maioria do conjunto novo alcançar essa posição. Copiar inicia a transferência, mas provar que a maioria nova se atualizou é o que torna a troca segura. <short pause>

A: {Curious} E a fase dois?

B: {Calm} Mais um compare-and-swap escreve a próxima geração só com o conjunto novo. Depois o controlador publica, e um reconciliador em segundo plano remove a timeline do nó antigo quando ele estiver acessível. A limpeza leva a geração em conta, então uma remoção atrasada não pode apagar uma timeline que tenha migrado de volta entretanto.

A: {Thoughtful} E se quebrar no meio?

B: {Reassuring, careful} Cada etapa é registrada de forma durável, e cada operação é idempotente, o que significa que repetir a operação tem o mesmo efeito que fazê-la uma vez. Abortar é seguro antes da finalização: uma geração maior descarta o conjunto novo, e as gerações nunca voltam pra trás. Segurança não garante progresso, porém, já que finalizar exige maiorias alcançáveis dos dois conjuntos. <short pause> |Pois é.|

A: {Upbeat, leaning in} Na prática, onde isso me afeta?

B: {Confident, practical} Esvaziar um safekeeper inteiro. O controlador para de atribuir timelines a ele, escolhe substitutos que mantêm os domínios de falha espalhados, e migra várias de uma vez. Um esvaziamento interrompido retoma de onde parou. É assim que falhas, patches e aposentadoria de hardware viram operações do controlador, e não quedas. |Ah.|

A: {Serious} Agora os cuidados.

B: {Calm, firm} Dois grandes. Atualizar uma lista de membros no lugar. E pular direto de uma geração pra outra, sem estado intermediário. Os dois deixam um escritor desatualizado continuar commitando por uma maioria que já não se sobrepõe.

A: {Surprised, thoughtful} Então a solução é sempre uma barreira com joint consensus?

B: {Explaining} Isso, mais o versionamento. Antes de qualquer mudança de quórum, pergunta se toda maioria antiga e toda maioria nova se sobrepõem, ou se o conjunto antigo recebeu fencing primeiro.

A: {Calm, summing up} <long pause> O Lakebase troca um safekeeper num banco ao vivo sem perder dados confirmados, mas só quando a composição do grupo é versionada e a troca fica segurada por uma barreira. O conjunto antigo recebe fencing, o conjunto novo prova que tem tudo que pode ter sido commitado, e só então a composição antiga se aposenta. O joint consensus mantém as escritas fluindo enquanto a barreira espera. Kenji, duas perguntas pra pensar. Quais são as duas condições da barreira, e por que a ordem delas importa? E por que o compute, o líder neste desenho, não pode conduzir a mudança por conta própria?
