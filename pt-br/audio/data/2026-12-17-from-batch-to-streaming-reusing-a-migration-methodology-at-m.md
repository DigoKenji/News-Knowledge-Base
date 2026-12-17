---
type: Narration
title: 'De Batch a Streaming: reaproveitando uma metodologia de migração na escala da Meta'
description: 'Episódio de áudio (cerca de 8 minutos) sobre a nota "From Batch to Streaming: Reusing a Migration Methodology at Meta Scale".'
narrates: /notes/data/2026-12-17-from-batch-to-streaming-reusing-a-migration-methodology-at-m.md
lang: pt-br
order: 2
est_minutes: 8
style: dialogue
translation_of: /audio/data/2026-12-17-from-batch-to-streaming-reusing-a-migration-methodology-at-m.md
---
A: {Upbeat, curious, leaning in} Hoje o episódio é sobre um post da Meta Engineering chamado "From Batch to Streaming: Reusing a Migration Methodology at Meta Scale". Saiu no dia catorze de dezembro, escrito pelo Zihao Tao e mais cinco colegas. <short pause> Por que um arquiteto deveria se importar?

B: {Calm, confident explanation with natural pauses} Porque ele responde uma pergunta que você vai encarar mais cedo ou mais tarde. Se um playbook de migração funcionou para um tipo de sistema, ele ainda funciona para um sistema bem diferente? A Meta testou exatamente isso com o ranking de anúncios ao vivo.

A: {Curious, a little skeptical} O ranking de anúncios escolhe quais anúncios cada pessoa vê, né? <short pause> Por que isso é um teste difícil?

B: {Calm, confident explanation with natural pauses} Porque os sinais precisam continuar frescos. Os modelos pontuam os anúncios candidatos usando sinais como quais anúncios a pessoa interagiu na última hora. |Uhum.| Então os pipelines de streaming calculam esses sinais continuamente, em vez de fazer isso em jobs de batch periódicos.

A: {Thoughtful, slowing down} Antes, um desvio rápido. Qual é a diferença entre batch e streaming?

B: {Clear, patient} Processamento em batch trabalha sobre um conjunto de dados limitado, tipo os logs da noite passada, e produz um resultado pronto. Já o processamento de streaming lida com um fluxo infinito de eventos e produz resultados em segundos após cada um. <short pause> Batch tem uma linha de chegada natural. Streams nunca param.

A: {Upbeat, curious} Tá. Então qual era a grande ideia?

B: {Calm, confident explanation with natural pauses} A equipe manteve a metodologia geral da migração anterior de ingestão de dados, mas reconstruiu as partes que dependem do tempo e do tipo de pipeline: o cutover, as verificações de correção e o rollback.

A: {Reflective} Então o playbook viaja, mas a mecânica não. Qual era o playbook, então?

B: {Calm, confident explanation with natural pauses} Cinco ideias: um ciclo de vida claro para cada job, critérios de sucesso, testes lado a lado, automação e planejamento em lotes. Cada job passa por três fases: shadow, reverse shadow e cleanup.

A: {Curious, leaning in} Me explica o shadow. O que roda onde?

B: {Calm, clear} Um desvio rápido: o shadow testing roda um sistema novo sobre uma cópia do tráfego ao vivo enquanto o antigo ainda controla os resultados reais. Aqui, cada cópia lê os mesmos dados ao vivo, e só avança depois de vários dias limpos.

A: {Skeptical, half smiling} Vários dias com saída batendo, em streams ao vivo? Isso parece brutal.

B: {Calm, confident} É difícil mesmo. Dois pipelines ao vivo geralmente ficam a alguns segundos de distância, então correspondências exatas são raras. As checagens precisam julgar de outro jeito.

A: {Curious} E o reverse shadow?

B: {Calm, confident explanation with natural pauses} O reverse shadow inverte os papéis. A cópia assume no cutover, enquanto o original continua rodando ao lado, então você consegue voltar atrás sem reconstruir nada. O cleanup é o único passo irreversível: o original só é desativado depois que o novo pipeline serviu tráfego real de forma limpa por uma semana, sozinho.

A: {Thoughtful} Então mantém o caminho antigo vivo até o último momento. <short pause> Isso lembra um pouco uma migração strangler fig, né?

B: {Calm} Um desvio rápido: uma migração strangler fig move um sistema legado aos poucos, roteando as funcionalidades uma por uma para uma nova implementação ao redor dele, até que o antigo possa ser desligado. A nota não usa esse nome, mas a ideia encaixa.

A: {Curious, leaning in} Beleza, agora a passagem em si. Por que o cutover é mais difícil em streams do que em batch?

B: {Calm, confident} Com batch, o sistema antigo grava os dados de hoje e o novo grava os de amanhã. Com streams, os dois gravam continuamente, e um pode estar segundos ou até minutos atrás do outro.

A: {Puzzled} Então como se divide o trabalho?

B: {Clear, explanatory} Usa um horário de cutover definido pelo event time, não pelo relógio de parede. Um desvio rápido: event time é quando o evento aconteceu, enquanto o relógio de parede é quando a máquina o processa. |Ah.| Pipelines atrasados processam os eventos tarde, mas mantêm os event times originais.

A: {Upbeat, curious} E como isso divide as coisas de forma limpa?

B: {Calm, confident explanation with natural pauses} Pensa em dois carteiros dividindo uma rota pelo carimbo postal. Um entrega tudo que foi postado antes de segunda-feira, e o outro pega segunda-feira em diante. Cada carta tem um único carimbo, então exatamente um carteiro é o responsável por ela, não importa o quão rápido cada um trabalhe.

A: {Thoughtful} E na fronteira? Os dois pipelines gravam ali?

B: {Calm, confident} De propósito, sim, como margem de segurança. Resultados marcados exatamente no cutover são gravados pelos dois, já que ambos os calculam a partir dos mesmos eventos. O atraso de processamento nunca move a fronteira, porque ela é fixa no event time.

A: {Puzzled} Espera. E se o armazenamento simplesmente guardar a última escrita que chegou?

B: {Calm, confident explanation with natural pauses} Um desvio rápido: um modelo de consistência é a promessa que um armazenamento distribuído faz sobre o que as leituras vão retornar. Esse armazenamento é last-write-wins: ele guarda a chegada mais recente, não o valor com o timestamp mais novo. <short pause> Então uma escrita atrasada do original pode sobrescrever uma mais nova.

A: {Alarmed, half laughing} Isso parece um bug de verdade.

B: {Calm} A nota chama de *stale*, não de errado. O valor estava correto em relação ao próprio momento e só faltava os eventos de um usuário do intervalo. A próxima atualização recalcula toda a janela desse usuário a partir dos eventos brutos, então o valor é restaurado.

A: {Upbeat, curious} Agora a correção. O grande risco da nota são dados sutilmente errados, não um crash. Isso não é uma falha silenciosa?

B: {Calm, confident} Um desvio rápido: uma falha silenciosa não produz erro nenhum. O sistema devolve uma saída que parece normal mas está errada, incompleta ou desatualizada. Monitoramento baseado em erros e uptime nunca percebe. <short pause> E um pipeline rodando não é um pipeline saudável.

A: {Thoughtful} Então eles julgaram os dados, não o status.

B: {Calm} Isso. Cada veredito veio do que cada pipeline realmente gravou. Comparação exata estava fora, então eles compararam valores só onde os dois pipelines gravaram o mesmo usuário quase no mesmo instante.

A: {Curious, leaning in} Quão apertada é essa janela?

B: {Calm, confident explanation with natural pauses} Cada checagem horária permite que no máximo dois por cento dos usuários comparados divirjam. Em trinta dias, noventa e oito vírgula cinco por cento das checagens horárias em pipelines saudáveis ficaram abaixo disso. |Hmm.| O pequeno resto é o que um pipeline correto produz quando duas escritas caem com um instante de diferença.

A: {Skeptical} Então uma hora ruim não é um veredito?

B: {Calm} Não sozinha. Pipelines saudáveis podem ultrapassar dois por cento por pouco tempo e voltar em poucas checagens. Ficar acima disso aponta para um problema real. Todo o resto é checado por presença: todo usuário que o original grava precisa aparecer no novo pipeline, e uma checagem de volume pega uma cópia que está descartando saída silenciosamente.

A: {Upbeat, curious} Agora o que me surpreendeu: o "sem veredito" como resultado próprio.

B: {Calm, confident} Se uma checagem compara dois datasets vazios, tudo bate, e um pipeline quebrado passa. <short pause> Então agora toda checagem precisa de uma quantidade mínima de dados antes de poder dizer sim. Horas com pouco dado são escaladas para uma fonte mais completa, e pipelines esparsos são avaliados dia a dia.

A: {Thoughtful} E se algo der errado depois do cutover?

B: {Calm, confident} O caminho de volta é preparado com antecedência. O original salva seu estado num backup enquanto a cópia aquece, e a cópia não pode gravar até que esse backup cubra uma janela de histórico completa, tipo uma semana.

A: {Surprised, half laughing} Então a cópia nem consegue começar sem uma rede de segurança.

B: {Calm} Isso. O rollback então é um comando só. A cópia para, o original assume, e um job de reparo reproduz os eventos e reescreve o que a cópia gravou. Quanto mais tempo a cópia rodou, mais demorado é o reparo.

A: {Curious, leaning in} Onde isso aparece num sistema que um arquiteto projeta?

B: {Calm, confident explanation with natural pauses} Os pipelines da Meta guardavam estado no ZippyDB, um banco de dados remoto, então cada consulta era um salto de rede. Eles passaram isso para o disco local com o RocksDB, um motor de armazenamento embarcado, mais backups periódicos. Embarcado quer dizer que roda dentro do pipeline, então as leituras pulam a rede. |Uhum.| A nota enquadra isso como um trade-off entre custo de rede e complexidade de recuperação.

A: {Serious, leaning in} Beleza, quais são as armadilhas?

B: {Calm, confident} Três se destacam. Fazer o cutover pelo relógio de parede, o que coloca resultados no lugar errado quando um pipeline fica atrasado. Parar o original no cutover, o que obriga a reconstruir se você precisar voltar atrás. E tratar dado vazio como aprovação.

A: {Warm, slower, summarizing} <long pause> Bora recapitular. O playbook foi levado para streaming, mas as partes dependentes do tempo tiveram que ser reconstruídas. O cutover roda pelo event time, as checagens comparam só valores quase simultâneos, e o rollback é preparado antes de a cópia gravar. A nota defende que o padrão vale para qualquer sistema com estado que você migrar. Duas perguntas pra pensar: o que decide qual pipeline é dono de um resultado no cutover, e por que a cópia precisa esperar pelo backup dela?
