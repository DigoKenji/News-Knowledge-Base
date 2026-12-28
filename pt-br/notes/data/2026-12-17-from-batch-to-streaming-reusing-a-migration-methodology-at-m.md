---
type: Article Summary
title: 'Do batch ao streaming: reaproveitando uma metodologia de migração na escala da Meta'
description: A Meta reaproveitou um playbook de migração em lote para pipelines de anúncios em streaming, mas o cutover, as verificações de correção e o rollback precisaram de um redesenho sensível ao tempo.
resource: https://engineering.fb.com/2026/12/14/data-infrastructure/from-batch-to-streaming-reusing-a-migration-methodology-at-meta-scale/
tags:
- data
- batch-stream-processing
- shadow-testing
- silent-failure
- consistency-models
- data-governance-quality
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-17T06:47:00-03:00'
sources:
- resource: https://engineering.fb.com/2026/12/14/data-infrastructure/from-batch-to-streaming-reusing-a-migration-methodology-at-meta-scale/
  title: 'From Batch to Streaming: Reusing a Migration Methodology at Meta Scale'
  author: Zihao Tao, Morteza Hamzi, Weijia Deng, Brock M, Henry Hu, Jack Hsueh
status: stable
source_url: https://engineering.fb.com/2026/12/14/data-infrastructure/from-batch-to-streaming-reusing-a-migration-methodology-at-meta-scale/
source: Meta Engineering
source_type: blog
published: '2026-12-14'
domain: data
concepts:
- batch-stream-processing
- shadow-testing
- silent-failure
- consistency-models
- data-governance-quality
- strangler-fig
- dry-run
- machine-learning
selected_by: theme
content: open
complete: 'yes'
lang: pt-br
translation_of: /notes/data/2026-12-17-from-batch-to-streaming-reusing-a-migration-methodology-at-m.md
notion_url: https://app.notion.com/p/439baf74172d81f791e1cdf8fe1fe83b
---

## 🎯 Tese central
A metodologia de migração de dados em lote da Meta foi aplicada aos pipelines de streaming de ranking de anúncios como processo geral, mas as partes que dependem do tempo e do tipo de pipeline (cutover, verificações de correção e rollback) precisaram ser reconstruídas.

## 🧭 Por que o autor escreveu o texto
A equipe já tinha movido o sistema de ingestão de dados da Meta com uma metodologia descrita em um post anterior, e este post testa se ela funciona para um sistema muito diferente: pipelines de ranking de anúncios em tempo real, cujo estado foi movido de um banco de dados remoto para o disco local. Se a tese se sustentar, um framework de migração compartilhado pode atender migrações futuras, com cada time escrevendo apenas três peças específicas do seu sistema.

## Abertura: o que este post cobre
O post descreve como a equipe aplicou a metodologia da sua migração de ingestão de dados aos pipelines de dados do ranking de anúncios. Ele cobre o que foi reaproveitado, o que precisou ser construído do zero e onde a equipe vê espaço para tornar a próxima migração ainda mais fácil.

A metodologia anterior se resumia a cinco ideias: dar a cada job um ciclo de vida de migração claro, definir critérios objetivos de sucesso, testar jobs novos lado a lado com os antigos, automatizar o processo e planejar as migrações em lotes. A migração do ranking de anúncios foi o teste de se essas ideias valem para um tipo de sistema diferente.

### Ranking de anúncios
Ranking de anúncios é como a Meta decide quais anúncios mostrar para cada pessoa. Modelos de machine learning pontuam os anúncios candidatos usando sinais de atividade recente, como quais anúncios alguém engajou na última hora ou semana. Esses sinais precisam estar sempre atualizados, então são calculados continuamente por pipelines de streaming, e não por jobs periódicos em lote.

## Por que migramos nossos pipelines de dados de ranking de anúncios
Os pipelines em tempo real rodam no XStream, a plataforma de processamento de stream da Meta. O artigo aponta para o paper do Turbine como contexto sobre como a Meta executa processamento de stream em escala: [Turbine: Facebook's Service Management Platform for Stream Processing](https://research.facebook.com/publications/turbine-facebooks-service-management-platform-for-stream-processing/).

### Processamento de stream com estado
Muitos pipelines do XStream são stateful, ou seja, precisam lembrar o que já viram para calcular um sinal. Por exemplo, uma contagem de quantas vezes uma pessoa interagiu com um tipo de anúncio na última semana exige que o pipeline mantenha esse estado em execução entre os eventos. O que está sendo migrado é o estado, não apenas o código.

### ZippyDB
Até a migração, o estado de cada pipeline ficava no [ZippyDB](https://engineering.fb.com/2021/08/06/core-infra/zippydb/), o banco de dados distribuído chave-valor da Meta. Cada consulta ou atualização feita pelo pipeline era uma requisição de rede para esse banco. O ZippyDB é a linha de base contra a qual o novo design é medido.

> ❌ **Anti-padrão — armazenamento remoto para estado de alta localidade:** enviar cada consulta e atualização de um pipeline de stream para um banco de dados remoto de uso geral, com capacidade reservada por shard para a carga de pico. **Por que as pessoas fazem isso:** o banco remoto é o padrão compartilhado, e um único banco que atende todas as cargas é mais simples de operar. **Consequência:** o artigo diz que a carga de stream "exibe alta localidade", então o tempo de ida e volta da rede e a capacidade de pico ociosa somam uma parcela significativa do overhead, e cada novo sinal em tempo real fica mais caro para ser lançado. **Correção:** manter o estado próximo de onde ele é usado, como fez a equipe do XStream (veja a próxima seção).

Pipelines de processamento de stream apresentam alta localidade: cada pipeline lê e atualiza as mesmas chaves repetidamente. Um banco de uso geral precisa atender muitos padrões de acesso, então trata essa carga como qualquer outra, e a capacidade que ele mantém permanece alocada, esteja ela totalmente em uso ou não.

### Estado local com RocksDB e backups
A equipe do XStream construiu uma alternativa em que cada pipeline mantém seu estado no disco local da máquina onde roda, usando o motor de armazenamento open source [RocksDB](https://rocksdb.org/). O pipeline faz backup periódico desse estado em armazenamento na nuvem e, se uma máquina falhar, restaura a partir do backup mais recente. O artigo diz que isso aproveita totalmente a alta localidade dos acessos ao banco do processamento de stream e reduz a quantidade de armazenamento necessária.

> 🔎 Contexto adicional: RocksDB é uma biblioteca chave-valor embutida que roda dentro do processo que a usa, então leituras e escritas de estado evitam o salto de rede até um banco separado. Essa propriedade é o que torna possível o design com disco local.

O novo sistema estava pronto. A parte difícil era mover centenas de pipelines em produção para ele sem nenhuma indisponibilidade.

## Mesma metodologia, problema diferente
As duas migrações compartilham traços importantes. Em ambas, a saída não deve mudar; apenas a maquinaria por baixo muda. O principal risco não é uma falha, e sim dados sutilmente errados, por isso as duas precisam de verificações no nível dos dados. As duas também envolvem jobs demais para checar à mão. O artigo então lista cinco diferenças e conclui que a equipe manteve o processo geral, mas reconstruiu as partes que dependem do tempo e do tipo de pipeline.

### Sem linha de chegada
Um job em lote produz uma tabela diária ou horária que está certa ou errada, então existe um momento natural para compará-la. Um pipeline de streaming nunca para, então não há um momento natural para comparar seus resultados. A equipe precisou encontrar um ponto de comparação diferente para cada verificação.

### Pipelines raramente concordam exatamente
Dois pipelines em tempo real processando o mesmo stream geralmente estão a alguns segundos de distância um do outro. Seus resultados mais recentes podem, portanto, diferir um pouco mesmo quando ambos estão corretos. Qualquer verificação que espere valores iguais no mesmo instante vai reportar falsas falhas.

### Tempo de aquecimento
Um novo pipeline que conta a atividade da última semana não é útil até ter visto uma semana de dados. Uma cópia, portanto, começa vazia e precisa construir uma janela completa antes que sua saída possa coincidir com a do original. Isso define quanto tempo cada cópia leva para se tornar confiável.

### Verificações de saúde são complexas
O status de um pipeline diz se ele está rodando, não se a saída está completa e correta. Por isso, todo julgamento nesta migração veio dos dados que cada pipeline de fato produziu, e não apenas do seu status.

> ❌ **Anti-padrão — julgar pelo status:** tratar um pipeline em execução como um pipeline saudável. **Por que as pessoas fazem isso:** o artigo não diz, mas um status de execução é o primeiro sinal que os operadores veem. **Consequência:** um pipeline pode rodar sem problemas enquanto sua saída está faltando ou errada, que é a falha que esta migração mais teme. **Correção:** comparar os dados que o pipeline gravou com a saída do original.

### Vários tipos de pipeline
O XStream roda vários tipos de pipeline que calculam e entregam resultados de formas diferentes. Eles diferem em para onde enviam os resultados (alguns alimentam vários destinos ao mesmo tempo, e uma cópia precisa reproduzir todos eles), em como registram o tempo e em onde a saída aparece depois. Uma regra única raramente servia para todos, então cada etapa, desde desligar a saída do original até decidir se dois resultados coincidem, precisou se adaptar ao tipo do pipeline.

> ❌ **Anti-padrão — uma regra para todos os tipos de pipeline:** aplicar uma única regra de cutover, comparação ou saída a todos os pipelines. **Por que as pessoas fazem isso:** uma regra só é mais fácil de construir e de explicar. **Consequência:** uma regra que serve a um tipo quebra outro, como uma cópia que perde um dos vários destinos. **Correção:** fazer com que cada etapa leve em conta o tipo do pipeline.

## O que reaproveitamos

### Um ciclo de vida de migração claro
A equipe levou a ideia de ciclo de vida da sua migração de ingestão de dados. Cada job passou por três fases: shadow, reverse shadow e limpeza. Um job só avançava para a próxima fase depois que sua saída coincidia exatamente com a do sistema antigo, sem lentidão e sem uso extra de recursos, por vários dias seguidos. As três fases foram mantidas; o que mudou foi como cada uma funciona, porque pipelines de streaming se comportam de forma diferente de jobs em lote.

#### Shadow
Uma cópia de cada pipeline roda no novo sistema e lê os mesmos dados ao vivo que o original, enquanto o original continua atendendo a todos. As duas são comparadas, e a cópia só avança depois que as verificações ficam limpas por vários dias seguidos. O que mudou foi a verificação: o pipeline shadow precisa aquecer antes que as checagens possam começar, e como dois pipelines ao vivo estão sempre a alguns segundos de distância, seus resultados raramente coincidem exatamente. A substituição proposta pelo artigo para a coincidência exata está em "Verificando a correção sem coincidência exata" abaixo.

#### Reverse shadow
Os dois pipelines trocam de papel durante o cutover. A cópia assume, e o original continua rodando ao lado dela, para que a equipe possa seguir comparando as duas e voltar atrás sem reconstruir nada. Na migração anterior, o job antigo simplesmente começou a gravar na tabela shadow. Aqui, os dois pipelines gravam continuamente, então a passagem precisou de um novo design, descrito em "Um cutover limpo" abaixo.

#### Limpeza (cleanup)
Quando os dois pipelines concordam por tempo suficiente, o original é aposentado. Esta é a única etapa que não pode ser desfeita. O original continua rodando até o fim, então, até a última etapa, uma migração pode ser desfeita sem reconstrução. A etapa irreversível só acontece depois que o novo pipeline atendeu tráfego real de forma limpa por uma semana sozinho.

### Automação e uma visão compartilhada
Na vez anterior, a equipe aprendeu que planilhas não conseguem acompanhar milhares de partes móveis, então usou de novo os dois tipos de ferramenta. Uma ferramenta de linha de comando executa cada mudança de estágio, verifica se ela é segura antes de aplicá-la e registra a mudança. Um dashboard mostra o estágio e a saúde de cada pipeline, para que engenheiros e liderança vejam o mesmo quadro. Engenheiros ainda aprovam cada promoção, e iniciar um rollback é um único comando.

> ❌ **Anti-padrão — acompanhar migrações em planilhas:** seguir os estágios e a saúde de milhares de pipelines em uma planilha. **Por que as pessoas fazem isso:** o artigo não diz, mas uma planilha é o rastreador compartilhado mais simples. **Consequência:** segundo a experiência relatada no artigo, ela não consegue acompanhar tantas partes móveis. **Correção:** uma ferramenta de linha de comando que registre cada mudança de estágio, mais um dashboard que mostre um quadro compartilhado.

### Planejando a capacidade em lotes
Rodar uma cópia de cada pipeline significa manter duas versões por um tempo. A cópia precisa de computação e armazenamento próprios. Enquanto aquece, o original também copia cada mudança de estado para um armazenamento de backup separado, para que sempre exista um ponto para o qual voltar. Após o cutover, o original foi projetado para continuar rodando em segundo plano por pelo menos uma semana, ainda mantendo seu estado completo no banco antigo.

Essa janela de segurança é um trade-off real. Enquanto o original permanece aquecido, o rollback não exige reconstrução, mas cada dia extra significa manter dois sistemas. Por isso, a equipe planejou em lotes de novo. Desta vez, agrupou os pipelines por tipo e pela quantidade de histórico de que precisam, de cerca de uma semana até um mês, porque esse tamanho de histórico define quanto tempo uma cópia leva para aquecer. Os grupos com prazo mais próximo começaram primeiro, com os menores pipelines dentro de cada grupo, para que o processo pudesse ser comprovado rapidamente. A capacidade dos grupos seguintes foi dimensionada a partir do que as cópias em execução realmente usavam, mais uma margem, porque os pipelines posteriores nem sempre se pareciam com os primeiros.

## O que construímos do zero

### Um cutover limpo
Com dados em lote, a troca é fácil: o sistema antigo escreve os dados de hoje e o novo escreve os de amanhã. Um pipeline de streaming grava resultados continuamente em um armazenamento que os modelos de ranking leem em tempo real, e dois pipelines ao vivo nunca estão em perfeito sincronismo, então um pode estar segundos ou até minutos atrás do outro. A equipe precisava de uma passagem em que cada resultado fosse gravado por um pipeline ou pelo outro, não importa quanto atrás cada um esteja rodando.

A solução é um horário de cutover, definido pelo momento em que os eventos aconteceram, e não pelo relógio de parede. Cada pipeline produz resultados para janelas de tempo e verifica cada resultado contra o horário de cutover por conta própria. O original descarta qualquer resultado de uma janela que termina depois do cutover, e o novo pipeline descarta qualquer resultado de uma janela que termina antes dele.

> 🔎 Contexto adicional: "event time" é o carimbo de tempo registrado quando um evento aconteceu, enquanto "wall clock" é o horário em que uma máquina processa o evento. O cutover do artigo depende dessa diferença, porque um pipeline atrasado processa os eventos tarde, mas mantém seus tempos de evento originais.

O artigo ilustra a regra com dois carteiros que dividem uma rota pelo carimbo postal. Um entrega toda carta com carimbo anterior à segunda-feira, e o outro entrega toda carta com carimbo de segunda-feira ou posterior. Como cada carta tem um único carimbo, exatamente um carteiro é responsável por ela, não importa a velocidade de cada um. O cutover aplica o mesmo princípio à saída dos pipelines, em quatro partes:

- **Todo resultado tem um dono.** Cada resultado é rotulado com o momento em que seus eventos aconteceram, então ele cai de um lado ou do outro do cutover, e o pipeline responsável é quem o grava. A ferramenta de migração não desliga as gravações do original até que o horário de cutover tenha passado, assim o original sempre completa o seu lado.
- **Os dois lados se sobrepõem apenas no próprio cutover.** O original grava apenas resultados rotulados em ou antes do cutover, e o novo pipeline grava apenas resultados rotulados em ou depois dele. Um resultado rotulado exatamente no cutover é gravado pelos dois, de propósito, como margem de segurança, já que ambos o calculam a partir dos mesmos eventos.
- **O atraso de processamento não move a fronteira.** Um pipeline atrasado grava seus resultados mais tarde, mas a fronteira é definida pelo tempo do evento, então a divisão entre os dois pipelines permanece fixa.
- **Resultados na fronteira se corrigem sozinhos.** Em torno do cutover, ambos os pipelines podem gravar os dados do mesmo usuário, e o armazenamento mantém a última gravação que chegar, e não a mais recente. Se o original estiver atrasado, seu último resultado pré-cutover pode chegar depois do primeiro resultado do novo pipeline e substituí-lo. Esse valor está defasado, não errado: estava correto no seu próprio tempo e só não inclui os eventos daquele usuário no intervalo entre os dois pipelines. As verificações de atraso e de qualidade de dados que controlam o cutover mantêm esse intervalo pequeno, e como cada atualização recalcula a janela de tempo inteira do usuário a partir de eventos brutos, a próxima atualização do usuário restaura o valor completo sem perda de dados.

> 🔎 Contexto adicional: um armazenamento "last-write-wins" mantém a chegada mais recente, e não o valor com o carimbo de tempo mais recente. Chegadas fora de ordem podem, portanto, sobrescrever dados mais novos, e é por isso que o desenho da fronteira e a etapa de recálculo do artigo importam.

> ❌ **Anti-padrão — fazer o cutover pelo relógio de parede:** trocar em um horário fixo do relógio, de modo que a fronteira se mova sempre que um pipeline atrasa. **Por que as pessoas fazem isso:** o relógio de parede é a referência compartilhada mais simples, e é a que os cutovers em lote usam. **Consequência:** um pipeline atrasado pode gravar resultados do lado errado da passagem, então resultados podem faltar ou ser duplicados. **Correção:** definir o cutover pelo tempo do evento, para que a divisão entre pipelines não dependa do atraso de processamento.

Após o cutover, o original continua rodando em segundo plano como um dry run. Ele ainda processa cada evento, mantém seu estado atualizado e registra exatamente o que teria gravado, mas não grava mais no armazenamento que os modelos de ranking leem. Voltar atrás então não exige reconstrução, porque o original está totalmente atualizado. A equipe também pode seguir comparando o novo pipeline com o log do original depois do cutover. Como cada gravação registra qual pipeline a fez, lacunas e sobreposições podem ser verificadas depois.

> ❌ **Anti-padrão — parar o original no cutover:** desligar o pipeline original ou deixá-lo parar de processar assim que o novo assume. **Por que as pessoas fazem isso:** um sistema aposentado é o estado final padrão de uma migração. **Consequência:** quando um problema aparece, o original já parou de gravar e o stream ao vivo seguiu sem ele, então o rollback exige reconstrução. **Correção:** manter o original processando e registrando como dry run até a etapa final de limpeza.

### Verificando a correção sem coincidência exata
Na migração anterior, sucesso significava 100% de coincidência entre a saída antiga e a nova. Isso é impossível aqui, porque dois pipelines ao vivo raramente estão em perfeito sincronismo. Compará-los de forma ingênua mostra diferenças em toda parte, e bugs reais desaparecem no ruído.

A equipe mudou o que compara. Ela só julga valores onde ambos os pipelines gravaram o mesmo usuário quase no mesmo instante. Medido nos seus pipelines, os resultados antigo e novo quase sempre coincidem no mesmo instante, e as diferenças só crescem com a distância de tempo entre eles. Cada verificação horária permite no máximo 2% dos usuários comparados como diferentes, e só conta se a hora tiver um número mínimo de comparações.

O número de 2% veio de medição. Em 30 dias, 98,5% das verificações horárias em pipelines saudáveis ficaram abaixo de 2%, e 99,7% dos usuários tinham valores coincidentes. O pequeno restante é o que um pipeline correto produz quando os dois gravam com um momento de diferença. Um pipeline saudável pode ultrapassar brevemente 2% quando alguns usuários caem nessa borda de tempo, mas volta a ficar abaixo em poucas verificações. Um pipeline que permanece acima de 2% aponta para um problema real.

Todo o resto é verificado por cobertura, e não por valor. Todo usuário que o original grava também precisa aparecer no novo pipeline. O verificador compara uma fatia de tempo por vez, então uma pequena margem cobre registros cujo par cai logo fora da fatia. Toda semana, milhares de usuários de um pipeline típico recebem uma comparação exata de valor, e em pipelines saudáveis de 99,8% a 100% deles coincidem. Cada outro usuário que o original grava é verificado quanto à presença, e mais de 99,7% deles também aparecem no novo pipeline. Uma verificação mais simples de volume de escrita roda junto, porque ela pega uma cópia que descarta silenciosamente parte da saída, uma falha que a comparação de valores sozinha poderia não detectar. A equipe também pergunta se o novo pipeline está acompanhando.

> ❌ **Anti-padrão — validação de saída ao vivo por coincidência exata:** exigir que os resultados antigos e novos sejam idênticos em cada verificação. **Por que as pessoas fazem isso:** igualdade exata é o teste de sucesso mais claro, e funcionou na migração de ingestão. **Consequência:** pipelines corretos falham por ruído de tempo, e bugs genuínos se perdem entre os falsos alarmes. **Correção:** comparar valores somente onde ambos os pipelines gravaram o mesmo usuário quase no mesmo instante, e verificar presença e volume separadamente.

O artigo observa que cada uma dessas verificações lutava contra o relógio. Quando um pipeline fica até alguns minutos atrás do outro, as bordas de cada janela de comparação cortam seus registros ao meio, e um pipeline saudável parece estar perdendo dados. A janela não pode simplesmente ser alargada: o log rápido mantém detalhe completo por cerca de 90 minutos, enquanto a cópia completa chega com dois dias de atraso. Todo veredito é, portanto, um trade-off entre dados frescos e dados completos.

O tempo em si também não era consistente. Uma família de pipelines carimba os registros com o relógio de parede e outra com um tempo lógico, então a mesma regra não consegue julgar as duas. Os pipelines mais esparsos produzem tão pouco em uma hora que não há nada para julgar.

### "Sem veredito" como resultado próprio
A lição mais importante, segundo o artigo, foi que "sem veredito" precisa ser um resultado próprio. Se uma verificação compara acidentalmente dois conjuntos de dados vazios, tudo coincide, e um pipeline quebrado passa. Por isso, toda verificação agora exige uma quantidade mínima de dados antes de poder dizer sim. Quando uma hora é fina demais para julgar, a equipe olha mais fundo. Uma verificação mais lenta lê um dia inteiro do log completo e, para os pipelines mais esparsos, soma dias anteriores, julgando cada dia separadamente para que um histórico limpo não esconda um dia ruim.

> ❌ **Anti-padrão — tratar dados vazios como aprovação:** deixar uma verificação reportar sucesso quando os dois lados não têm dados. **Por que as pessoas fazem isso:** a comparação roda sem erro, então a verificação parece ter funcionado. **Consequência:** um pipeline quebrado passa em todas as verificações porque não há nada em que elas discordem. **Correção:** exigir uma quantidade mínima de dados antes que um sim seja possível, e reportar "dados insuficientes" como um veredito próprio.

Como cada veredito é respaldado por evidências por pipeline, a equipe conseguia distinguir um problema causado pela migração de uma questão já presente no original, e encaminhar cada um ao responsável certo.

### Rollback com segurança
Um cutover só é seguro se puder ser desfeito. Em um sistema de streaming isso é mais difícil do que parece: quando um problema aparece, o original já parou de gravar e o stream ao vivo seguiu sem ele. Por isso, o caminho de volta é preparado antes de ser necessário.

Enquanto a nova cópia aquece, o original também salva sua memória em um banco de backup separado, retirado de um pool compartilhado pertencente à ferramenta de migração. A ferramenta não permite que a cópia comece a gravar resultados até que esse backup tenha sido preenchido por pelo menos uma janela de histórico completa, como uma semana para um pipeline que conta a última semana. O original, portanto, sempre tem um ponto de partida completo. Quando a cópia começa a gravar, o backup pausa e a ferramenta registra exatamente quando isso aconteceu.

Se algo der errado, o rollback é um único comando que pode mirar um pipeline ou um lote inteiro:

- A cópia para de gravar resultados, e o original imediatamente volta a assumir. O estado do próprio original nunca deixou de ser atualizado, então seus resultados estão corretos desde a primeira gravação.
- A ferramenta repara o que a cópia gravou. Um job temporário de backfill começa a partir do backup, reprocessa todos os eventos desde que a cópia começou a gravar e reescreve esses resultados com os valores do original. Até que o resultado de um usuário seja reescrito, seja por esse reparo ou pela próxima atualização do original para aquele usuário, os leitores ainda podem ver o valor que a cópia gravou. O reparo demora mais quanto mais tempo a cópia esteve gravando, porque há mais eventos para reprocessar.
- Só depois que o reparo termina o backup volta a salvar. A migração retorna à primeira etapa, então precisa conquistar sua promoção de novo.

> ❌ **Anti-padrão — iniciar a cópia antes de o backup estar pronto:** deixar uma cópia gravar resultados antes que o caminho de volta exista. **Por que as pessoas fazem isso:** o artigo não diz, mas uma cópia que já está correta parece pronta para atender. **Consequência:** não há estado completo para voltar, então um rollback não consegue restaurar resultados corretos. **Correção:** bloquear as gravações da cópia até que o backup tenha cobrido uma janela de histórico completa.

## Rumo a ferramentas de migração reutilizáveis
Lado a lado, as ferramentas de migração para ingestão de dados e para processamento de stream fazem basicamente as mesmas coisas. Ambas agrupam o trabalho em lotes, movem cada job por um conjunto fixo de estágios e promovem um job somente quando suas verificações passam. As duas podem desfazer qualquer etapa anterior à última e registram cada ação para que todos vejam o mesmo progresso. Ambas compartilham válvulas de segurança: um dry run que mostra o que aconteceria sem alterar nada, e uma forma de pôr um único job de lado enquanto alguém investiga.

Só algumas partes diferem. Cada sistema tem seu próprio jeito de decidir se a nova versão está correta: a ferramenta de ingestão espera coincidência exata em cada tabela diária, enquanto a ferramenta de streaming compara com a variação normal. Cada uma também tem sua própria passagem do antigo para o novo. A ferramenta de streaming também aplica mudanças de forma diferente. Em vez de agir imediatamente, ela registra o estágio em que um job deveria estar, e um processo em segundo plano faz a mudança e confirma que ela funcionou. Isso torna as novas tentativas seguras quando algo falha no meio do caminho.

### Registrar e depois confirmar
Uma ferramenta que grava primeiro o estágio pretendido e depois deixa um processo em segundo plano executá-lo e confirmar o resultado. O artigo apresenta isso como o que torna seguro tentar de novo quando algo dá errado no meio de uma mudança. É a peça que a equipe propõe compartilhar entre as duas ferramentas.

O artigo propõe um framework de migração compartilhado que seria dono de tudo o que as duas ferramentas têm em comum: lotes, estágios, o portão que segura um job até que seus critérios passem, rollback com um único comando, acompanhamento de progresso com dashboard e as válvulas de segurança, tudo usando registrar-e-confirmar. Um time que começa uma nova migração escreveria então apenas três peças específicas do seu sistema:

- Critérios de promoção, ou seja, o que um job precisa passar antes de avançar para o próximo estágio.
- Como avançar um job, incluindo o cutover.
- Como trazê-lo de volta a um estágio anterior quando algo dá errado.

A ferramenta de ingestão já tem o início desse desenho: um executor de etapas comum que faz a cada sistema duas perguntas, "O job está pronto?" e "Como eu o movo?". O artigo diz que construir sobre isso daria ao próximo time um processo de migração funcional e testado já no primeiro dia.

## 🧠 Modelos mentais

### A regra do carimbo postal
**O modelo:** atribua cada resultado a exatamente um dono pelo momento em que seus eventos aconteceram, e não pelo momento em que foram processados. Um dono atrasado está atrasado, mas isso não muda quem é dono de quê.
**Como aplicar:** antes de qualquer passagem entre dois escritores ao vivo, defina a fronteira em tempo de evento, decida qual lado cada escritor possui e verifique se as sobreposições são deliberadas e registradas.

### Mantenha o caminho antigo vivo até a última etapa irreversível
**O modelo:** uma migração só é reversível enquanto o original ainda roda com o estado atual. Aposentar o original é a única etapa que não pode ser desfeita, então ela vem por último.
**Como aplicar:** mantenha o original processando e registrando após o cutover como dry run, e condicione sua aposentadoria a um período fixo de operação limpa sozinho, como uma semana.

### "Sem veredito" é um resultado próprio
**O modelo:** uma verificação que passa com entrada vazia não prova nada. "Dados insuficientes" precisa ser um resultado distinto, não uma aprovação.
**Como aplicar:** defina um requisito mínimo de dados para cada verificação, escale janelas finas para uma fonte mais longa ou mais completa, e julgue cada subperíodo separadamente para que uma média limpa não esconda um dia ruim.

### Registrar, depois confirmar
**O modelo:** grave a mudança pretendida como estado armazenado primeiro, depois deixe um processo em segundo plano aplicá-la e verificar o resultado. Falhas parciais podem então ser repetidas com segurança.
**Como aplicar:** torne cada mudança de estágio idempotente e registrada, para que um dashboard e um comando de rollback sempre trabalhem a partir do mesmo registro.

## 🔑 Principais conclusões
- Pipelines de streaming precisam de um cutover em tempo de evento: uma fronteira fixada pelo momento em que os eventos aconteceram dá a cada resultado exatamente um dono, independentemente de quão atrasado qualquer pipeline esteja.
- A validação por coincidência exata é o teste errado para dois pipelines ao vivo; o artigo julga valores somente onde ambos gravaram o mesmo usuário quase no mesmo instante, e verifica presença e volume separadamente.
- A tolerância de 2% de diferença por hora foi definida a partir de 30 dias de medição, nos quais 98,5% das verificações horárias em pipelines saudáveis ficaram abaixo dela.
- O status de execução de um pipeline não diz nada sobre se sua saída está completa e correta, então todo veredito precisa vir dos dados que ele produziu.
- O rollback precisa ser preparado antes do cutover: o backup deve cobrir uma janela de histórico completa, o original deve seguir rodando como dry run, e um rollback reprocessa eventos para reparar o que a cópia gravou.
- Apenas três peças são específicas do sistema em um framework de migração compartilhado: critérios de promoção, o movimento para frente e o movimento para trás. O restante é comum a ingestão e streaming.

## 🏛️ Para o Kenji
Sua interpretação, não a do autor: o padrão do artigo se aplica a qualquer sistema com estado que você migre, em que as partes difíceis são a fronteira da passagem, a definição de "sem veredito" e a janela de rollback, e não a mudança de código. Mover estado de um armazenamento remoto compartilhado para o disco local, como fez o XStream, é um trade-off de arquitetura entre custo de rede e complexidade de recuperação, que você pode enfrentar quando o estado de uma plataforma crescer. A pergunta que isso levanta para o seu trabalho é quem é dono do veredito quando a evidência é fraca, e se o registro de cada mudança de estágio basta para que um auditor reconstrua por que uma promoção foi aprovada.

## 📚 Plano de leitura
### Do artigo
- [Migrating data ingestion systems at Meta scale](https://engineering.fb.com/2026/05/12/data-infrastructure/migrating-data-ingestion-systems-at-meta-scale/) — a metodologia anterior que este post reaproveita; leia primeiro.
- [Turbine: Facebook's Service Management Platform for Stream Processing](https://research.facebook.com/publications/turbine-facebooks-service-management-platform-for-stream-processing/) — contexto sobre como a Meta executa processamento de stream em escala.
- [ZippyDB](https://engineering.fb.com/2021/08/06/core-infra/zippydb/) — o armazenamento chave-valor remoto do qual os pipelines saíram.
- [RocksDB](https://rocksdb.org/) — o motor de armazenamento embutido que agora guarda o estado dos pipelines localmente.
### Para ir além
- Processamento em tempo de evento e watermarks em processadores de stream — como os sistemas decidem quando janelas de tempo de evento estão completas, do que o cutover depende.
- Tráfego shadow e padrões de migração com execução dupla — prática geral, além do design específico deste artigo.
- Conflitos last-write-wins em armazenamentos replicados — como escritas fora de ordem são resolvidas e por que o recálculo ajuda.

## Agradecimentos
O artigo credita um esforço conjunto das equipes de engenharia de features, processamento de stream, armazenamento e capacidade da Meta, e nomeia 22 colaboradores. Os nomes aparecem no post original.

## 🔗 Conceitos
- [Processamento em lote vs. stream](/pt-br/concepts/data/batch-stream-processing.md)
- [Shadow testing](/pt-br/concepts/software-engineering/shadow-testing.md)
- [Silent failure](/pt-br/concepts/backend-systems/silent-failure.md)
- [Modelos de consistência](/pt-br/concepts/backend-systems/consistency-models.md)
- [Governança e qualidade de dados](/pt-br/concepts/data/data-governance-quality.md)
- [Migração strangler fig](/pt-br/concepts/architecture/strangler-fig.md)
- [Simulação (dry run)](/pt-br/concepts/software-engineering/dry-run.md)
- [Machine learning (aprendizado de máquina)](/pt-br/concepts/ai-ml/machine-learning.md)
