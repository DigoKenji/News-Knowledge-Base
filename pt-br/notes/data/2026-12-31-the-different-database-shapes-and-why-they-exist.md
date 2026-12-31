---
type: Article Summary
title: "Os Diferentes Formatos de Banco de Dados e Por Que Eles Existem"
description: "O formato do banco de dados deve seguir os padrões de acesso e quais fatos precisam mudar juntos, não os rótulos SQL ou NoSQL."
resource: https://blog.bytebytego.com/p/the-different-database-shapes-and
tags:
- data
- data-model
- transactions-acid
- replication-partitioning
- consistency-models
- object-storage
- tiered-storage
- embedding
- semantic-search
- inverted-index
- transactional-outbox
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-31T06:47:00-03:00'
sources:
- resource: https://blog.bytebytego.com/p/the-different-database-shapes-and
  title: The Different Database Shapes and Why They Exist
  author: ByteByteGo
status: stable
source_url: https://blog.bytebytego.com/p/the-different-database-shapes-and
source: ByteByteGo
source_type: blog
published: '2026-12-24'
domain: data
concepts:
- data-model
- transactions-acid
- replication-partitioning
- consistency-models
- object-storage
- tiered-storage
- embedding
- semantic-search
- inverted-index
- transactional-outbox
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/447baf74172d8194ba7ccb25014a42cb
lang: pt-br
translation_of: /notes/data/2026-12-31-the-different-database-shapes-and-why-they-exist.md
---

## 🎯 Tese central
O formato certo do banco de dados decorre do padrão de acesso (o que uma requisição conhece, o que precisa devolver, com que frequência acontece e quanto tempo quem chama pode esperar) e de quais fatos precisam mudar juntos, não do rótulo SQL ou NoSQL.

## 🧭 Por que o autor escreveu
Times costumam escolher um banco pelo rótulo e depois descobrem leituras lentas, cópias desatualizadas ou uma consulta reversa que não existe. O artigo começa com um app de música e depois passa por outros domínios para mostrar que cada formato de banco torna algumas operações baratas e outras caras. Se a tese estiver certa, o primeiro passo de design é anotar as perguntas que o sistema precisa responder, não escolher um produto.

## Introdução: a playlist e a consulta reversa
O artigo abre com um app de música que guarda 10 milhões de playlists, cada uma como uma lista ordenada de IDs de músicas. Mostrar uma playlist é fácil, mas quando uma gravadora retira uma música, encontrar todas as playlists que a contêm significa abrir todas as 10 milhões de listas. Os oito tópicos do artigo são: quando você precisa de um índice, quando os dados devem ficar juntos, quando uma chave basta, o que acontece quando uma chave leva a milhões de registros, o pico dentro do caso médio, rastrear um item defeituoso por consultas, buscar por palavras e significado, e quando vale manter um segundo banco.

### Índice
Um índice é uma estrutura extra mantida ao lado dos dados que responde a uma busca por outra direção. Aqui, o autor mantém uma lista de playlists para cada música, de modo que um ID de música leva diretamente às playlists relevantes. As leituras ficam bem mais rápidas, mas cada escrita também precisa atualizar o índice, e o índice ocupa armazenamento. A troca é sempre velocidade de leitura comprada com trabalho de escrita e espaço.

## Quando você precisa de um índice?
Uma varredura noturna é uma resposta razoável se uma gravadora retira uma música uma vez por ano. Se toda página de música exibe as playlists que a incluem, o índice precisa estar pronto sempre que alguém abre a página. A pergunta, portanto, é com que frequência a busca acontece, não apenas se ela é possível.

### Padrão de acesso
Um padrão de acesso descreve o que se sabe quando uma requisição chega, o que a resposta deve conter, com que frequência a requisição é feita e quanto tempo quem chama pode esperar. O autor trata esses quatro fatos como os verdadeiros motores do design. SQL e NoSQL dizem pouco sobre eles: SQL é uma linguagem para consultar e alterar dados, enquanto NoSQL agrupa sistemas que funcionam de maneiras muito diferentes.

### Frequência de escrita
A frequência de escrita importa tanto quanto a de leitura. Milhares de pessoas editando uma playlist compartilhada durante um evento ao vivo mantêm o índice dela muito mais ocupado do que um único ouvinte faria. Um índice barato para um usuário pode se tornar o gargalo sob essa carga de escrita.

Por tipo de banco, o autor entende como o sistema organiza os dados e quais operações essa configuração facilita. A primeira decisão é quais fatos e dados devem ficar juntos.

## Quando dois dados devem ficar juntos?
Um cliente muda de Nova York para São Francisco. Seu endereço pode mudar, mas o endereço na fatura emitida no ano passado deveria mudar também? A resposta do autor é não, e o restante da seção explica como diferentes bancos tornam essa resposta fácil ou difícil.

### Modelo relacional e joins
Um banco relacional representa fatos em tabelas. Cada cliente tem uma linha com um ID único, e cada fatura carrega esse ID; um join cruza os IDs para trazer ambos para um único resultado. O modelo surgiu em parte para que desenvolvedores possam trabalhar independentemente da disposição física: você pergunta quais clientes compraram um item no mês passado, e o banco escolhe quais tabelas e índices ler. Ele também pode impor regras, como uma chave estrangeira que impede uma fatura de se referir a um cliente inexistente.

### Transações
Uma transação pode salvar uma fatura e seus itens juntos, de modo que uma falha no meio deixe os dois sem efeito. 🔎 Contexto adicionado: uma transação é um grupo de leituras e escritas que ou todas passam a valer ou nenhuma passa; o A de ACID significa essa atomicidade.

### Modelo de documentos
Um banco de documentos armazena um registro com campos e listas aninhados. Um documento de fatura pode conter o endereço de cobrança, os itens, suas quantidades e os preços cobrados na data da compra, além de instruções de entrega opcionais. A fatura inteira é buscada em uma operação, e cada campo individual continua consultável. Em alguns desses sistemas, uma escrita em um documento é atômica, e transações entre documentos existem, mas geralmente custam mais.

> ❌ **Anti-padrão — Copiar um valor que muda para dentro de cada registro:** copiar o telefone atual de um cliente em cada fatura. **Por que as pessoas fazem isso:** mantém cada registro autocontido e rápido de imprimir. **Consequência:** centenas de cópias precisam ser corrigidas quando o número muda. **Correção:** manter uma única cópia atual e referenciá-la, a menos que o valor precise ser congelado como estava na época, como um endereço de cobrança.

> ❌ **Anti-padrão — Recalcular fatos históricos a partir de dados atuais:** imprimir cada fatura fazendo join com o endereço atual do cliente. **Por que as pessoas fazem isso:** o join mantém uma única fonte da verdade, que é o hábito relacional normal. **Consequência:** a fatura do ano passado agora mostra São Francisco. **Correção:** guardar o endereço de cobrança na própria fatura, com o valor que ele tinha na compra.

O autor acrescenta que o endereço de uma fatura também pode ser preservado em uma tabela relacional. A questão de design é se dois valores que coincidem hoje devem sempre mudar juntos.

## Quando uma chave basta
Quando um usuário clica em um link encurtado, o sistema tem o código curto, como "k7p", e precisa da URL de destino. É para esse caso que uma chave foi feita.

### Armazenamento chave-valor
Um banco chave-valor guarda um valor sob uma chave única. Um armazenamento distribuído usa a chave para descobrir qual servidor guarda o valor, de modo que servidores diferentes atendem grupos diferentes de chaves. Buscar por qualquer outra coisa, como um nome de domínio enterrado dentro do destino, exige verificar todos os valores, a menos que você adicione um índice.

> ❌ **Anti-padrão — Supor que uma distribuição uniforme de chaves significa uma distribuição uniforme de carga:** um milhão de chaves distribuídas igualmente entre servidores. **Por que as pessoas fazem isso:** o hash espalha as chaves de modo uniforme, então o cluster parece equilibrado. **Consequência:** uma chave excepcionalmente popular, como um link viral, ainda envia todo o seu tráfego para um único lugar. **Correção:** o artigo nomeia o problema mas não dá uma correção; o tratamento de hot keys é o próximo tópico a pesquisar.

### Consistência de leitura
Quando o dono corrige um destino e alguém clica no link imediatamente, a questão é em quanto tempo um leitor pode ver a mudança. A leitura padrão de uma tabela pode devolver brevemente o valor antigo, enquanto uma leitura fortemente consistente devolve a mudança concluída. Um índice secundário global sobre o nome de domínio oferece apenas consistência eventual, então pode ficar atrás da tabela enquanto as atualizações se propagam pela rede.

🔎 Contexto adicionado: consistência eventual significa que réplicas ou índices alcançam os dados depois que as escritas param, então leituras nesse intervalo podem devolver valores mais antigos. Uma leitura fortemente consistente espera ou lê do estado autoritativo.

> ❌ **Anti-padrão — Tratar um índice atrasado como atual:** consultar um índice de nome de domínio logo após uma correção e supor que ele mostra todas as mudanças. **Por que as pessoas fazem isso:** o índice parece com a tabela da qual foi construído (implícito no artigo). **Consequência:** o destino antigo ainda pode aparecer nos resultados. **Correção:** usar uma leitura fortemente consistente para o próprio item, e aceitar o atraso de forma consciente onde o índice serve apenas para descoberta.

### Armazenamento de objetos
Um serviço de vídeo sabe o que buscar quando alguém aperta Play. O valor pode ser uma gravação grande, e o armazenamento de objetos permite ao serviço guardar o conteúdo e os metadados de um arquivo sob uma chave e mover gravações antigas para um armazenamento mais barato. Esses armazenamentos oferecem consistência forte de leitura após escrita: depois que um upload tem sucesso, uma leitura posterior consegue acessá-lo. O risco está na lacuna entre os armazenamentos. Se a aplicação travar antes de salvar a entrada do catálogo do vídeo em um banco separado, os espectadores não têm como encontrar o arquivo. Uma verificação periódica pode encontrar essas gravações sem listagem, para que sejam publicadas ou removidas.

## E se uma chave levar a milhões de registros?
Um aplicativo de chat poderia guardar uma conversa inteira sob um ID de canal. Para um grupo com vinte mensagens, isso é conveniente. Carregar cinco anos de histórico para ler as cinquenta mensagens mais recentes não é.

### Banco wide-column
Bancos wide-column surgiram da necessidade de distribuir tabelas muito grandes entre máquinas. Uma linha pode ter um punhado de colunas e outra milhares, colunas relacionadas pertencem a famílias, e colunas não usadas não ocupam espaço na linha.

### Chave de partição e colunas de clustering
Alguns desses bancos oferecem uma chave de partição, que determina quais linhas pertencem juntas e quais máquinas as armazenam, e colunas de clustering, que determinam a ordem das linhas dentro dessa partição. Juntas, elas permitem que a aplicação encontre a conversa e depois leia uma fatia pequena e ordenada dela.

> ❌ **Anti-padrão — Uma chave para um histórico sem limite:** guardar uma conversa inteira sob um único ID de canal. **Por que as pessoas fazem isso:** é simples e funciona para grupos pequenos. **Consequência:** ler as cinquenta mensagens mais recentes pode significar pesquisar cinco anos de histórico, e um canal movimentado pode sobrecarregar as máquinas da sua partição mais nova. **Correção:** dividir os dados com uma chave de partição e ordená-los com colunas de clustering, para que uma leitura toque apenas uma pequena fatia ordenada.

### Partição quente
Um canal movimentado pode sobrecarregar as máquinas que atendem sua partição mais nova, criando uma partição quente. Outro custo aparece quando você frequentemente precisa de mensagens por autor em todos os canais: pode ser preciso manter uma segunda tabela organizada por autor e escrever cada mensagem duas vezes.

### Réplicas e quórum
Bancos podem armazenar várias cópias de uma partição, chamadas réplicas, em máquinas diferentes. Com três réplicas, uma escrita pode ter sucesso após uma resposta, e uma leitura de outra réplica pode não enxergá-la. Esperar duas respostas tanto nas leituras quanto nas escritas garante que pelo menos uma máquina que aceitou a escrita participe da leitura; essa maioria é chamada de quórum. Se apenas uma réplica estiver acessível, essas requisições não podem mais ter sucesso, e a disponibilidade cai.

🔎 Contexto adicionado: com três réplicas, dois mais dois é mais que três, então os conjuntos de máquinas usados por uma leitura e por uma escrita precisam se sobrepor em pelo menos uma réplica.

A figura de quórum do artigo mostra o efeito. Com W=1 e R=1, uma leitura pode atingir uma réplica ainda na v1. Com W=2 e R=2, os conjuntos de leitura e escrita se sobrepõem em uma réplica, então a leitura enxerga a v2.

## O pico dentro do caso médio
O aplicativo de chat usava o tempo para localizar algumas mensagens. Um engenheiro de fábrica olhando um gráfico de temperatura precisa ver o que aconteceu ao longo de um intervalo inteiro.

### Banco de séries temporais
Considere uma fábrica com 1 mil sensores, cada um informando uma leitura por segundo. São 86,4 milhões de leituras por dia, enquanto um gráfico do último mês pode ter espaço para apenas algumas centenas de pontos. Um banco de séries temporais lida com um fluxo constante de escritas e responde perguntas sobre intervalos, como a temperatura máxima de cada motor mudou de hora em hora. Uma consulta sobre o dia anterior pode pular os blocos do mês passado.

### Rollups e retenção
Você pode calcular resumos horários antecipadamente e mantê-los depois de descartar as leituras detalhadas, e uma política de retenção especifica por quanto tempo cada nível de detalhe é mantido. A figura de rollup mostra a troca: 60 leituras de um segundo a cerca de 20 C com um único pico de um segundo a 80 C resultam em uma média de um minuto de 21 C, que perde o pico, e um máximo de 80 C, que mantém o pico mas perde o segundo exato.

> ❌ **Anti-padrão — Guardar apenas a média:** armazenar somente a média de cada intervalo. **Por que as pessoas fazem isso:** médias são compactas, baratas de armazenar e fáceis de plotar. **Consequência:** um sensor que registra 20 C por 59 segundos e 80 C por um segundo mostra uma média de apenas 21 C, e o evento que o engenheiro quer investigar desaparece. **Correção:** guardar o máximo junto com a média, aceitando que o momento exato se perde, e manter as leituras brutas sempre que possível.

### Dados atrasados
Há uma diferença entre quando uma leitura foi feita e quando chegou. Um sensor desconectado pode enviar sua leitura das 10:03 às 10:12. A leitura bruta pode ser armazenada com segurança, enquanto o gráfico ainda mostra um máximo desatualizado, então é preciso decidir até que ponto recalcular os resumos quando leituras atrasadas chegam.

## Rastreando um item defeituoso com consultas ao banco
Um desenvolvedor rastreia uma temperatura excessiva até um rolamento defeituoso. O fornecedor recolhe o rolamento, então todo produto que o contém precisa ser encontrado, mesmo que esteja várias camadas de montagem abaixo.

### Banco de objetos
Em uma aplicação de design orientado a objetos, um objeto bomba referencia um objeto motor, que referencia um objeto rolamento, e vários projetos podem compartilhar uma mesma especificação de motor. Um banco de objetos salva esses objetos e suas referências, de modo que o programa reabre o projeto sem traduzi-lo para tabelas. Aqui, "objeto" significa uma instância de uma classe no código.

### Banco de grafos
Um banco de grafos representa peças e produtos como nós e suas conexões como relações. Começando pelo rolamento, você segue as relações "contains" de entrada até chegar aos produtos acabados, e o caminho também explica por que cada produto aparece na lista de recall. A figura de grafo é um exemplo resolvido. O rolamento B-17 é usado pelos motores M2 e M5. M2 alimenta o ventilador F3 (unidade de ar Y) e a bomba P1 (resfriador X). M5 alimenta a bomba P1 e o compressor C4 (geladeira Z). O resfriador X é, portanto, alcançado por 2 caminhos.

### Consultas recursivas
Bancos relacionais conseguem percorrer essas cadeias com consultas recursivas que fazem join repetidamente de peças com seus conjuntos-pai. Um grafo se torna a melhor escolha quando explorar caminhos é rotina, porque o recall começa na outra ponta e você não sabe quantos níveis de montagem vai encontrar.

> ❌ **Anti-padrão — Enumerar todos os caminhos quando é preciso apenas uma resposta:** devolver cada caminho do rolamento até cada produto. **Por que as pessoas fazem isso:** o caminho é a saída mais literal de uma travessia. **Consequência:** se um produto usa o rolamento em doze lugares, você recebe doze resultados onde a equipe de recall precisava de um. **Correção:** moldar a consulta em torno da pergunta, como os produtos afetados distintos, em vez de em torno de cada caminho.

## Buscando por palavras e significado
Um usuário que digita "meus fones ficam cortando" pode precisar do artigo intitulado "Solucionando áudio Bluetooth intermitente". Chaves e números de rolamento são um bom ponto de partida, mas texto livre precisa de busca.

### Índice invertido
Um mecanismo de busca full-text processa artigos em termos pesquisáveis e constrói um índice invertido: para cada termo, a lista de artigos que o contêm. O autor observa que é a mesma ideia de buscar playlists pela música. Uma busca por "áudio Bluetooth" procura os dois termos e ranqueia os resultados. Um termo que aparece em poucos artigos geralmente distingue melhor os resultados relevantes do que um que aparece quase em todos.

### Embeddings e bancos vetoriais
Um modelo de embedding converte um trecho em uma lista de números chamada vetor, aprendida de modo que trechos relacionados fiquem próximos uns dos outros. Um banco vetorial indexa esses vetores, então uma pergunta pode ser transformada em vetor e comparada com trechos próximos. Assim se encontra o artigo sobre Bluetooth apesar da redação diferente. Cada edição do artigo também exige uma atualização do seu vetor.

> ❌ **Anti-padrão — Deixar o vetor desatualizado após uma edição (implícito no artigo):** mudar o texto sem regenerar o seu vetor. **Por que as pessoas fazem isso:** o texto é o que os editores veem e revisam. **Consequência:** o índice continua casando com o significado antigo do artigo. **Correção:** regenerar o vetor como parte de cada atualização do conteúdo.

### Busca aproximada e recall
Um índice vetorial totalmente atualizado ainda pode deixar de encontrar uma correspondência próxima se usar busca aproximada para economizar tempo. Você pode medir a troca comparando seus dez primeiros resultados com os dez mais próximos de uma busca exata. Oito acertos dão 80% de recall em 10 para aquela consulta. Verificar mais candidatos pode melhorar o recall, embora a busca possa demorar mais.

## Quando vale manter um segundo banco?
Um produto pode usar vários tipos de banco, o que se chama persistência poliglota. Cada sistema extra adiciona trabalho, desde monitoramento e atualizações até recuperação de falhas, então algumas faturas com campos opcionais dificilmente justificam um banco de documentos separado.

Considere um site de vagas em que empresas publicam oportunidades e candidatos as buscam. As duas operações começam em um único banco relacional. Quando as buscas ficam lentas, você inspeciona as consultas, melhora os índices e testa novamente com tráfego realista. Se o tráfego pesado de busca desacelera os envios de vagas todas as manhãs e os testes mostram que um mecanismo de busca separado resolveria o problema, um segundo sistema se torna uma opção real.

> ❌ **Anti-padrão — Adicionar um segundo sistema antes de ajustar o primeiro:** mover a busca para um mecanismo separado como primeira resposta à lentidão. **Por que as pessoas fazem isso:** um mecanismo novo parece uma correção rápida e decisiva. **Consequência:** você passa a operar dois sistemas, com o trabalho de monitoramento, atualizações e sincronização que os acompanha. **Correção:** inspecionar as consultas, melhorar os índices e testar com tráfego realista primeiro, e mover uma carga de trabalho apenas quando um problema medido persistir.

### Fonte da verdade
Qual sistema deve ter a palavra final sobre se uma vaga está aberta? O status oficial da vaga pode permanecer no banco relacional. Os resultados de busca podem mostrar brevemente uma vaga fechada, mas a aplicação verifica o status no banco como parte da transação que aceita um envio.

### Outbox transacional
Suponha que uma empresa feche uma vaga. O banco salva a mudança, mas a aplicação trava antes de atualizar o mecanismo de busca, e a vaga permanece nos resultados indefinidamente, a menos que a falha tenha sido prevista. O padrão outbox transacional salva a mudança e um registro da atualização na mesma transação. Um worker em segundo plano entrega as atualizações pendentes e refaz as falhas. Se cada mudança em uma vaga for numerada, o worker instrui o mecanismo de busca a aceitar apenas versões mais novas, para que uma atualização atrasada não reabra uma vaga fechada.

A figura do outbox mostra a sequência. Uma transação grava "vaga fechada, v7" e "evento outbox v7". Um worker busca os eventos pendentes, faz upsert da vaga v7 na busca (aplicado somente se v7 for maior que a versão atual) e então os marca como enviados.

> ❌ **Anti-padrão — Escritas duplas sem plano de recuperação:** gravar no banco e depois chamar o mecanismo de busca como duas etapas separadas. **Por que as pessoas fazem isso:** é o código mais direto e parece correto quando nada falha. **Consequência:** uma falha entre as duas etapas deixa a busca desatualizada indefinidamente. **Correção:** usar um outbox transacional e atualizações versionadas, aceitas apenas se forem mais novas, do lado da busca.

O autor acrescenta duas verificações operacionais: monitorar o quanto a busca fica atrás e praticar a reconstrução do índice. Desligar a busca por uma hora em um ambiente de teste responde a duas perguntas: as empresas ainda conseguem fechar vagas, e quanto tempo a busca leva para alcançar os dados? O princípio de fechamento é que um segundo banco precisa resolver um problema que valha o custo de manter dois sistemas sincronizados.

## 🧠 Modelos mentais
### Padrão de acesso primeiro
**O modelo:** Antes de nomear um tipo de banco, descreva o que a requisição conhece, o que precisa devolver, com que frequência acontece e quanto tempo quem chama pode esperar, e conte as escritas além das leituras.
**Como aplicar:** Para cada caminho importante de leitura e escrita, anote esses quatro fatos e a taxa, depois escolha o formato que atende barato ao caminho mais importante.

### Estes valores devem mudar juntos?
**O modelo:** Dois valores iguais hoje podem representar fatos diferentes. Se um precisa seguir o outro, eles pertencem juntos como uma referência viva; se o histórico precisa permanecer, guarde o valor como ele era.
**Como aplicar:** Para cada campo copiado, decida se ele é uma referência viva ou um instantâneo de um fato passado, como um endereço de cobrança, e torne essa escolha explícita no schema.

### Qual sistema tem a palavra final?
**O modelo:** Quando os mesmos dados vivem em dois sistemas, um deve ser dono da verdade e o outro é uma visão derivada que pode ficar atrás dele.
**Como aplicar:** Nomeie o dono de cada fato, diga como a cópia derivada é atualizada e planeje o que acontece quando uma atualização se perde.

### Guarde o extremo, não apenas a média
**O modelo:** Uma média pode esconder o único evento que importa, então os resumos devem guardar também os extremos.
**Como aplicar:** Para cada rollup, adicione o máximo (ou mínimo) e decida por quanto tempo as leituras brutas são retidas.

## 🔑 Principais conclusões
- Um índice acelera um caminho de leitura, mas adiciona armazenamento e trabalho de escrita, e uma carga de escrita intensa torna esse custo visível rapidamente.
- A primeira decisão de design de banco é quais fatos devem ficar juntos, e o autor enquadra a questão dessa forma.
- Um join relacional mantém uma única fonte atual da verdade, mas um fato histórico, como o endereço de uma fatura, deve ser guardado como era na época.
- Uma busca por chave-valor se adapta a chaves conhecidas, mas uma única chave viral ainda sobrecarrega um servidor, e um índice com consistência eventual pode ficar atrás de uma correção.
- Uma chave de partição e colunas de clustering permitem que as mensagens mais recentes de um canal movimentado sejam lidas como uma pequena fatia ordenada, em vez de carregar todo o seu histórico.
- Médias escondem picos: um resumo que guarda o máximo preserva a evidência do evento, embora não seu momento exato.
- Cada banco extra adiciona trabalho de monitoramento, atualização e recuperação, e um outbox transacional com atualizações versionadas é a forma que o artigo propõe para manter um índice de busca sincronizado.

## 🏛️ Para o Kenji
_Esta é uma interpretação, não do autor._ Em arquitetura de IA, um índice vetorial usado para recuperação é um segundo banco ao lado dos documentos de origem, então cada edição precisa de uma atualização correspondente do vetor, e a questão do outbox passa a ser qual sistema é dono da verdade sobre o status ou as permissões de um documento. A figura de recall de 80% sugere que a qualidade das respostas desse índice deve ser medida, e não presumida. A pergunta que ele levanta: para cada carga de trabalho de IA que lê de um índice derivado, quem é responsável pela reconciliação, e como uma atualização perdida apareceria?

## 📚 Plano de leitura
### Do artigo
- O artigo não cita links.
### Para aprofundar
- Leituras e escritas com quórum em armazenamentos replicados — para entender por que conjuntos de leitura e escrita sobrepostos dão leituras mais frescas.
- Padrão outbox transacional — para projetar publicação confiável de um banco para outros sistemas.
- Índices invertidos e ranqueamento em busca full-text — para entender como a relevância dos termos é pontuada.
- Busca aproximada de vizinho mais próximo e medição de recall — para ajustar a recuperação vetorial contra resultados exatos.
- Persistência poliglota e seus custos operacionais — para julgar quando um segundo banco se paga.

## 🔗 Conceitos
- [Modelo de dados (relacional, documento, grafo)](/pt-br/concepts/data/data-model.md)
- [Transação e ACID](/pt-br/concepts/data/transactions-acid.md)
- [Replicação e particionamento (sharding)](/pt-br/concepts/backend-systems/replication-partitioning.md)
- [Modelos de consistência](/pt-br/concepts/backend-systems/consistency-models.md)
- [Armazenamento de objetos](/pt-br/concepts/cloud-infra/object-storage.md)
- [Armazenamento em camadas](/pt-br/concepts/cloud-infra/tiered-storage.md)
- [Embedding](/pt-br/concepts/ai-ml/embedding.md)
- [Busca semântica](/pt-br/concepts/ai-ml/semantic-search.md)
- [Índice invertido](/pt-br/concepts/data/inverted-index.md)
- [Outbox transacional](/pt-br/concepts/backend-systems/transactional-outbox.md)
