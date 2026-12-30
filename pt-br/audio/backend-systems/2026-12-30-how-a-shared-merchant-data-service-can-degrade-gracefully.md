---
type: Narration
title: Como um serviço compartilhado de dados de comerciantes pode degradar com elegância
description: Episódio de áudio (cerca de 7 minutos) sobre a nota "Como um serviço compartilhado de dados de comerciantes pode degradar com elegância".
narrates: /notes/backend-systems/2026-12-30-how-a-shared-merchant-data-service-can-degrade-gracefully.md
lang: pt-br
order: 2
est_minutes: 7
style: dialogue
notion_url: https://app.notion.com/p/446baf74172d8114b610d36a14880b29
translation_of: /audio/backend-systems/2026-12-30-how-a-shared-merchant-data-service-can-degrade-gracefully.md
---
A: {Upbeat, curious, leaning in} O texto de hoje é do Grab Engineering, escrito por Kang Huang. Chama-se How a shared merchant data service can degrade gracefully. Por que um arquiteto deveria se importar?

B: {Calm, confident explanation with natural pauses} Porque um problema pequeno no cache virou esgotamento do banco de dados e uma queda real de disponibilidade. <short pause> O gatilho foi minúsculo. O estrago veio de como cada camada reagiu.

A: {Surprised, half laughing} Espera, sério? Uma falha pequena no cache causou tudo isso?

B: {Calm} Isso. |Uhum.| E a correção não é só um cache melhor. São limites explícitos para o que cada camada faz quando o cache falha.

A: {Thoughtful, slower} Então qual é a tese central, em palavras simples?

B: {Calm, confident explanation with natural pauses} Um serviço de leitura compartilhado só degrada com elegância sob três condições. Todo fallback para uma dependência compartilhada é limitado. Os chamadores são isolados por impacto no negócio. E dados desatualizados só são servidos dentro de uma janela de frescor explícita.

A: {Warm, checking it landed} Então: fallbacks limitados, isolamento por impacto e dados desatualizados com prazo. Entendi certo?

B: {Calm} Entendeu certo. Vamos começar pelo serviço em si.

A: {Curious, leaning in} Então, o que é o merchant data service, ou MDS?

B: {Calm} É um serviço de leitura compartilhado para informações de comerciantes. Apps perguntam coisas como: esta loja está aberta? Este merchant aceita pedidos manualmente? Leituras superam muito as mudanças, então ele usa cache-aside.

A: {Curious} Desvio rápido: o que é cache-aside?

B: {Calm, confident explanation with natural pauses} A aplicação consulta o cache primeiro. Se não encontra, lê o banco e grava o resultado de volta no cache. <short pause> Assim, o banco só vê a parcela do tráfego que o cache não atende.

A: {Nodding, reflective} Boa. Então, qual é o problema?

B: {Calm} O desenho trata uma falha do cache exatamente como um miss. |Ah.| Isso só é seguro enquanto as falhas forem raras. Quando o Redis fica lento ou dá erro, cada leitura cai no banco, que foi dimensionado para uma taxa pequena de miss.

A: {Surprised} Então o banco de repente recebe quase tudo.

B: {Calm} Basicamente. Essa é a primeira de três lacunas que o incidente expôs.

A: {Serious, leaning in} O que aconteceu de fato, passo a passo?

B: {Calm} As leituras do cache deram timeout e caíram no banco. A demanda de fallback subiu, os erros do banco aumentaram e os chamadores começaram a fazer retry. Isso é uma falha em cascata: uma falha local dispara uma resposta que aumenta a carga, que causa mais falhas. O texto relaciona isso ao livro Site Reliability Engineering, do Google, o SRE, para resumir.

A: {Curious} Desvio rápido: o que é um retry storm?

B: {Calm, explaining} Uma onda de requisições reenviadas batendo de uma vez numa dependência já sobrecarregada. Retries parecem seguros para um erro transitório. <short pause> Mas contra uma dependência saturada, eles são carga extra, não recuperação. |Pois é.| Por isso a recuperação demorou mais.

A: {Upbeat, leaning in} E o que o redesenho mudou?

B: {Calm, confident} Agora existe um admission controller logo antes do banco, no caminho de fallback. Cada query de fallback precisa pegar capacidade de um token budget compartilhado antes de rodar. Se não sobrar nenhum, a requisição é rejeitada rápido, não enfileirada.

A: {Curious} O que é admission control, em termos simples?

B: {Calm} É decidir, para cada requisição, se ela entra com base na capacidade atual. Pense no token budget como um pool compartilhado de unidades de trabalho no banco. Cada query gasta unidades, e quando o pool está vazio, a requisição é recusada.

A: {Skeptical} Isso não recusa usuários de verdade?

B: {Calm} Às vezes, sim. |É.| O texto admite isso abertamente. Nos testes de carga controlados, o limitador trocou um pouco de sucesso das requisições por menos saturação do banco.

A: {Stunned, quiet} Quão ruim ficou sem o limitador?

B: {Calm, confident explanation} O uso de CPU, ou seja, da unidade central de processamento, subiu para trezentos e cinquenta e nove por cento com cinco mil queries por segundo, ou QPS. Com o limitador, ele se estabilizou em um teto de oitenta e seis por cento. O limitador não deixa o banco mais rápido. Ele limita o trabalho que aceita.

A: {Stunned, quiet} Uau. <gasp> Então as recusas são o preço de não entrar em saturação.

A: {Curious} Toda query custa o mesmo?

B: {Calm} Não. Um point lookup custa uma unidade para chamadores críticos, duas para padrão e três para adiáveis. Um range seek indexado custa três, quatro ou cinco. Trabalho de menor prioridade gasta a cota mais rápido. Esses valores são ilustrativos, não são configurações de produção.

A: {Thoughtful} E os bulkheads?

B: {Calm, confident explanation with natural pauses} O bulkhead é a antepara estanque de um navio. Uma avaria inunda um compartimento, não o casco inteiro. No MDS, cada classe de requisição tem seu próprio pool de conexões de cache e seu próprio circuit breaker. O circuit breaker para as chamadas a uma operação que está falhando, para que esse caminho ganhe espaço para se recuperar.

A: {Quick, sharp} Então uma enxurrada de jobs em lote não consegue esvaziar o caminho dos pedidos?

B: {Calm} Em grande parte. |Isso.| Mas o texto é explícito: se a dependência compartilhada em si falha, todas as classes sentem. Bulkheads reduzem a interferência. Eles não protegem contra um banco que está fora do ar.

A: {Practical, curious} O que um engenheiro de on-call pode fazer no meio do incidente?

B: {Calm} Controles de tráfego em runtime, com escopo, sem deploy. <short pause> As regras vão do mais estreito ao mais amplo: um cliente e uma operação, depois uma classe de requisição e uma operação, e por fim uma classe de requisição inteira. Health checks ficam isentos, então o roteamento baseado em saúde continua funcionando.

A: {Impressed} Então você mira primeiro na origem exata e só amplia se for necessário.

A: {Skeptical} E os chamadores? Os retries deles fazem parte do loop.

B: {Calm} O SDK agora tem um cache opt-in. Em caminhos de leitura aprovados, ele pode servir um valor armazenado quando as leituras frescas falham. <short pause> Cada valor carrega a própria janela de frescor, e depois dela, o chamador recebe um erro.

A: {Practical, leaning in} Onde isso importaria num sistema que um arquiteto desenha?

B: {Calm} Em qualquer serviço de leitura compartilhado com chamadores de importância muito diferente. Os exemplos do texto vão de tráfego de pedidos e caixa no topo, passando por parceiros e ads, até serviços de operação e jobs em lote. <short pause> A prioridade deve vir da identidade autenticada, não de um header que o chamador define.

A: {Serious} Quais são as armadilhas?

B: {Calm, confident} Primeiro, confiar na prioridade informada pelo chamador. Um job em lote que envia um rótulo de alta prioridade pode reivindicar capacidade destinada a leituras de usuários. <short pause> A correção é derivar a classe a partir da identidade e tratar chamadores desconhecidos como a classe mais baixa, P2.

A: {Surprised, half laughing} Então um chamador desconhecido começa no fim da lista.

B: {Calm} Isso. Segundo, dados desatualizados sem limite. |É.| Qualquer cliente que devolve o que guardou por último no cache pode servir respostas desatualizadas indefinidamente, sem ninguém perceber. A correção é uma janela de frescor por valor.

A: {Concerned} E a terceira?

B: {Calm} Testar os controles um de cada vez. Retries, expiração de cache, limitadores e servir dados desatualizados interagem, então as falhas muitas vezes vêm da combinação deles. Teste tudo junto sob sobrecarga realista.

A: {Slow, reflective} <long pause> Recapitulando. Nenhum serviço compartilhado consegue tornar suas dependências infalíveis. O que ele controla é quanto trabalho envia em direção a uma dependência que falha, qual trabalho passa primeiro, e o que os chamadores fazem quando as respostas atrasam. Limite cada fallback, isole os chamadores por impacto e sirva dados desatualizados só em caminhos aprovados.

A: {Thoughtful, calm} Duas perguntas para levar com você. Por que um fallback sem orçamento amplifica uma falha em vez de contê-la? E por que a prioridade vinda da autenticação é mais segura do que um rótulo que o chamador define?
