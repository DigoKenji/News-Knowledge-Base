---
type: Narration
title: "Os Diferentes Formatos de Banco de Dados e Por Que Existem"
description: "Episódio de áudio (cerca de 7 minutos) sobre a nota 'Os Diferentes Formatos de Banco de Dados e Por Que Existem'."
narrates: /notes/data/2026-12-31-the-different-database-shapes-and-why-they-exist.md
lang: pt-br
order: 2
est_minutes: 7
style: dialogue
notion_url: https://app.notion.com/p/447baf74172d8194ba7ccb25014a42cb
translation_of: /audio/data/2026-12-31-the-different-database-shapes-and-why-they-exist.md
---
A: {Upbeat, curious, leaning in} O papo de hoje é do ByteByteGo, chamado The Different Database Shapes and Why They Exist. Por que um arquiteto deveria se importar? <short pause>

B: {Calm, confident, a little amused} Porque a gente escolhe banco de dados pelo rótulo e aí descobre na marra. Leitura lenta, cópias desatualizadas, uma consulta que ninguém planejou.

A: {Skeptical, half smiling} Então, qual é a tese central?

B: {Calm, confident explanation with natural pauses} O formato certo depende do padrão de acesso. Ou seja, o que a requisição sabe, o que ela precisa devolver, com que frequência isso acontece e quanto tempo quem chama pode esperar. <short pause> Além disso, quais fatos precisam mudar juntos. O rótulo SQL ou NoSQL, sendo que SQL quer dizer Structured Query Language, diz pouca coisa.

A: {Thoughtful} Então o primeiro passo é listar as perguntas, não escolher um produto.

B: {Explaining, warm} Imagina um app de música com dez milhões de playlists. Mostrar uma é fácil. Mas quando uma gravadora busca uma música, achar todas as playlists que têm aquela música significa abrir as dez milhões.

A: {Curious} Então você coloca um index?

B: {Calm} Isso. Um index é uma estrutura extra ao lado dos dados, tipo uma lista de playlists por música. As leituras ficam mais rápidas, mas toda escrita precisa atualizar esse index, e ele ocupa espaço. |Uhum.| Velocidade de leitura se paga com trabalho de escrita e espaço.

A: {Thinking aloud} Então depende de com que frequência a consulta roda.

B: {Confident} Exato. A frequência de escrita também importa. Milhares de pessoas editando uma mesma playlist durante um evento ao vivo podem transformar o index dela no gargalo.

A: {Surprised, half laughing} Milhares editando uma playlist só?

B: {Amused, relaxed} Acontece. <chuckles>

A: {Curious} Próxima: quais fatos devem ficar juntos?

B: {Calm, measured} A fatura do ano passado deveria mudar quando um cliente se muda pra San Francisco? O artigo diz que não. Tabelas relacionais ligam os fatos por IDs, enquanto um documento guarda a fatura inteira, com o endereço como era.

A: {Thinking aloud} Então o documento copia o endereço, e a tabela mantém uma cópia atual.

B: {Explaining} Copiar é ok pro endereço de cobrança, porque é um retrato de um fato passado. Mas copiar um telefone em cada fatura significa centenas de correções quando ele mudar. |É.|

A: {Surprised} Então um join com o endereço atual imprimiria San Francisco na fatura do ano passado?

B: {Calm} Isso, essa é a armadilha. A pergunta certa é se dois valores que batem hoje devem mudar juntos.

A: {Curious, leaning in} Beleza. E como uma fatura e os itens dela ficam consistentes?

B: {Explaining} Uma transaction agrupa leituras e escritas pra que tudo aconteça ou nada aconteça. As garantias são atomicidade, consistência, isolamento e durabilidade, que é o ACID.

A: {Upbeat, moving on} Próxima: quando uma chave basta?

B: {Calm} Pra um link curto, um key-value store mapeia o código direto pro destino. Um store distribuído faz hash da chave pra escolher um servidor. Mas um link viral sobrecarrega um servidor só, e o artigo não dá uma solução pra isso.

A: {Thoughtful} E quando o dono corrige um destino, quanto tempo leva pros leitores verem?

B: {Explaining} Uma leitura strongly consistent devolve a mudança já concluída. Um index no nome de domínio oferece só eventual consistency, ou seja, as cópias se atualizam quando as escritas param. |Ah.| Então logo depois de uma correção, esse index ainda pode mostrar o destino antigo.

A: {Curious} Agora dados maiores, tipo um canal de chat com milhões de mensagens?

B: {Calm} Bancos wide-column espalham tabelas enormes por várias máquinas. Uma partition key diz quais linhas pertencem juntas, e as clustering columns as ordenam dentro dela. Então você lê as últimas cinquenta mensagens como uma fatia pequena, e não cinco anos de histórico.

A: {Pleased} Legal. Mas um canal movimentado ainda bate num mesmo conjunto de máquinas.

B: {Explaining} Isso, um hot partition. Guarda isso na cabeça.

A: {Concerned} E as médias?

B: {Explaining} Imagina uma fábrica com mil sensores reportando a cada segundo. São uns oitenta e seis milhões de leituras por dia. Um time-series database, feito pra esse fluxo constante, guarda o detalhe, e os rollups guardam resumos por hora. Um sensor a vinte graus Celsius por cinquenta e nove segundos, e depois oitenta por um segundo, dá média de vinte e um. O pico some.

A: {Serious} Então guarda o máximo junto com a média.

B: {Calm} Isso, aceitando que o segundo exato dele se perde. <short pause> Guarda as leituras brutas onde der.

A: {Upbeat} Beleza, a última ideia: rastrear um rolamento com defeito.

B: {Explaining} Você precisa de todos os produtos que contêm um rolamento com defeito, várias camadas abaixo. Um graph database modela peças como nós e conexões como relacionamentos, então você segue os links até os produtos acabados. Bancos relacionais também conseguem, mas grafos são melhores pra explorar caminhos do dia a dia.

A: {Curious} Agora buscar por palavras e significado.

B: {Explaining} Um desvio rápido: um inverted index mapeia cada termo pros artigos que o contêm. Um embedding é uma lista de números que coloca trechos parecidos perto uns dos outros. A busca semântica transforma a pergunta num vetor desses, então você acha um artigo mesmo com palavras diferentes.

A: {Skeptical} E a pegadinha?

B: {Calm} Cada edição precisa ter o vetor regenerado, senão o index continua batendo com o significado antigo. A busca aproximada também pode deixar passar correspondências próximas pra economizar tempo, então meça o recall.

A: {Thoughtful} Quando vale a pena manter um segundo banco?

B: {Explaining} Cada sistema extra traz monitoramento, upgrades e trabalho de recuperação. Pega um site de vagas: começa com um banco relacional. Quando a busca ficar lenta, ajuste as queries e os indexes primeiro. Um segundo sistema só compensa se os testes mostrarem um problema medido que ele resolve.

A: {Curious} Mas aí dois sistemas podem discordar. Quem é dono da verdade?

B: {Calm} O banco relacional é dono do status de uma vaga. A busca pode mostrar brevemente uma vaga fechada. O transactional outbox salva a mudança e um registro de atualização numa mesma transaction, e um worker entrega. |Uhum.|

A: {Surprised} Então uma queda não perde a atualização.

B: {Explaining} Isso. Mudanças numeradas significam que a busca aceita só versões mais novas, então uma atualização atrasada não reabre uma vaga fechada. O anti-pattern são as dual writes: atualizar o banco e depois a busca como um passo separado, porque uma queda deixa a busca desatualizada indefinidamente.

A: {Serious, leaning in} Onde isso aparece pra um arquiteto hoje?

B: {Calm, confident} A interpretação da própria nota, não do texto original, aponta pra IA. Um vector index ao lado dos documentos de origem precisa de uma atualização correspondente a cada edição. E oitenta por cento de recall, ou seja, oito dos dez verdadeiros melhores, sugere medir a qualidade das respostas, em vez de presumir.

A: {Thoughtful} Então a pergunta é quem reconcilia uma atualização perdida.

B: {Calm} Isso. Dê nome ao dono de cada fato, e planeje pra atualizações perdidas.

A: {Warm, summarizing} <long pause> Vamos fechar. O formato de um banco deve seguir os padrões de acesso e quais fatos precisam mudar juntos, não o rótulo. Indexes, cópias e rollups compram um tipo de velocidade cada, e cobram por ela em outro lugar. E um segundo banco precisa pagar o próprio custo. Duas perguntas pra você. Primeiro, pra sua leitura e escrita mais importantes, quais valores copiados deveriam ser referências vivas, e quais deveriam ser snapshots? Segundo, pra qualquer sistema que lê de um index derivado, quem é dono da verdade, e como uma atualização perdida apareceria?
