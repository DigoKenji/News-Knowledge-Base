---
type: Narration
title: Como a Uber valida a resiliência de failover em produção
description: Episódio de áudio (cerca de 7 minutos) sobre a nota "Como a Uber valida a resiliência de failover em produção".
narrates: /notes/cloud-infra/2027-01-01-how-uber-validates-failover-resilience-in-production.md
lang: pt-br
order: 3
est_minutes: 7
style: dialogue
notion_url: https://app.notion.com/p/448baf74172d814199a8f682898c84d2
translation_of: /audio/cloud-infra/2027-01-01-how-uber-validates-failover-resilience-in-production.md
---

A: {Upbeat, curious, leaning in} Hoje o episódio, Como a Uber valida a resiliência de failover em produção, é sobre como a Uber verifica se o failover realmente funciona, em produção, com tráfego real. Ele vem da Uber Engineering, publicado em dezembro de dois mil e vinte e seis, por Johan Mena, Tony He e Jingyu Cai.

B: {Calm, confident} E um arquiteto deve se importar porque um backup que ninguém testou pode virar uma indisponibilidade própria. A Uber aprendeu isso em outubro de 2020.

A: {Curious, a little skeptical} Espera, sério? O que aconteceu?

B: {Measured, explaining the incident} Um cluster de banco de dados que rastreava pedidos de entrega falhou. O failover mandou o tráfego para outra região que já estava ocupada, e ela sobrecarregou. |Ah.| Isso é uma falha em cascata, em que a reação a uma falha sobrecarrega outra coisa.

A: {Thoughtful} Então como você testa o failover sem fazer um simulado completo todo dia?

B: {Calm, confident} <short pause> Os simulados são ensaios planejados, em escala real, feitos em produção, mas são raros e difíceis de coordenar. A tese é que você pode validar cada serviço continuamente, desviando tráfego real para ele sob controles de segurança automatizados.

A: {Gently repeating it back} Então cada serviço é checado o tempo todo, e as checagens de segurança impedem que dê errado.

B: {Amused, relaxed} Mais ou menos isso.

A: {Curious} O que significa resiliência de failover aqui?

B: {Calm, explaining} Tirar o tráfego de uma região que falhou e jogar na capacidade que sobrou. Resiliência é saber se essa capacidade aguenta a carga deslocada no pico. <short pause> Então é uma questão de capacidade tanto quanto de correção.

A: {Thoughtful} Por que não fazer teste de carga num clone de staging?

B: {Patient, explaining} Clones de staging são caros e se afastam da produção. |Isso.| O tráfego de produção muda ao longo do dia, as taxas de cache hit oscilam, e os usuários se comportam de forma inesperada. Tráfego sintético deixa tudo isso de fora.

A: {Wry, half laughing} Então é um problema só, e é em produção. <chuckles>

B: {Calm, confident} Exatamente. Isso nos leva ao Muttloader, o sistema da Uber para isso. <short pause> Um parêntese rápido: um traffic drain tira algumas instâncias de rotação, então as requisições delas caem nas demais. A Uber usa isso em instâncias saudáveis, de propósito, para adicionar carga.

A: {Surprised but interested} Uma ferramenta de incidente virou ferramenta de teste?

B: {Calm} Isso. O redirecionamento acontece no service mesh, a camada de proxies entre serviços, então nenhum código da aplicação muda. |Uhum.|

A: {Curious} Qual é a meta?

B: {Calm} Geralmente a utilização da CPU, ou seja, o quanto as instâncias estão trabalhando. O controlador desloca o tráfego para menos instâncias até atingir essa meta, e depois a mantém por um período de soak definido.

A: {Quizzical} Como ele move o tráfego sem passar do ponto?

B: {Calm, explaining} Ele usa um controlador PID, que significa proporcional-integral-derivativo. Ele corrige com base na diferença atual para a meta, na diferença acumulada ao longo do tempo e na velocidade com que a diferença está mudando.

A: {Thoughtful} E quão agressivo ele deve ser?

B: {Calm} Agressivo demais e sobrecarrega o serviço. Passivo demais e o teste não serve para nada. <short pause> Então a Uber usa uma configuração padrão que funciona para a maioria dos serviços, sem ajuste manual.

A: {Wry, amused} Milhares de controladores ajustados à mão, nem pensar.

B: {Calm} Isso. O deslocador de tráfego só funciona enquanto o serviço continua saudável, e essa é a função do monitor de saúde.

A: {Leaning in, serious} Então vamos falar de segurança.

B: {Calm, confident} Primeiro, elegibilidade. O validador de elegibilidade verifica a capacidade distribuída entre zonas, o tráfego estável, uma topologia que permita redirecionar rápido e uma CPU que escale de forma previsível com as requisições. |É.| Serviços que falham simplesmente não são testados.

A: {Surprised} Excluídos de propósito?

B: {Calm} Isso. Testar um serviço que não dá para manter seguro é pior do que não testar.

A: {Curious} O que fica vigiando durante o teste?

B: {Calm} O Muttloader acompanha centenas de sinais. Ele se inscreve nos alertas de cada dono, com limites mais apertados. O melhor sinal antecipado é a latência da fila de requisições, que sobe antes de a latência de resposta disparar.

A: {Curious} Então esperar o alerta é tarde demais.

B: {Calm} Isso. Os alertas disparam quando os usuários já estão sendo afetados.

A: {Thoughtful} E a própria plataforma?

B: {Serious, calm} Um bug na plataforma pode ser tão prejudicial quanto um serviço sobrecarregado. Então cada mudança de código passa por testes de carga automatizados em serviços sintéticos, e uma invariante que falha significa rollback e revisão humana.

A: {Quick reaction} Faz sentido. E um teste que nunca para de adicionar carga?

B: {Calm} Cada movimentação de tráfego define um tempo de expiração, e um sistema separado aciona a equipe de plantão sobre qualquer operação que passe desse tempo.

A: {Curious} Qual o tamanho de um teste?

B: {Calm} Um parêntese rápido: o blast radius é o quanto de produção é atingido quando algo dá errado. A Uber mantém cada teste o menor possível sem deixar de ser útil.

A: {Thoughtful} E sistemas com estado, como storage?

B: {Calm} Eles guardam dados em instâncias específicas, então o tráfego deles não pode simplesmente migrar para menos nós. A Uber testa os serviços stateless que ficam na frente deles.

A: {Upbeat, leaning in} Onde isso aparece num sistema que um arquiteto projeta?

B: {Calm, confident} Em três lugares. Autoscalers adicionam capacidade quando a carga sobe, e um limite medido permite que eles mantenham um buffer menor, o que o artigo liga a dezenas de milhões de dólares em economia. Canary releases, em que uma pequena parcela do tráfego recebe a nova versão primeiro, podem usar o mesmo deslocador. |Isso.| Comparações de balanceamento de carga também.

A: {Serious, leaning in} Cuidado. Quais são as armadilhas?

B: {Calm} Testar em agenda fixa. A confiança atinge o pico logo depois de um simulado e decai conforme os serviços mudam. <short pause> Resolva com validação contínua.

A: {Thoughtful} E o oposto, testar tudo?

B: {Calm} Isso maximiza a cobertura, mas alguns serviços não conseguem ser mantidos seguros. <short pause> Filtre cada teste pela elegibilidade e aceite algumas exclusões.

A: {Skeptical} E os alertas barulhentos?

B: {Calm} Um alerta barulhento aborta testes que poderiam ter terminado. Os donos podem excluí-lo, o que aumenta o sucesso, mas enfraquece o monitoramento. |Hum.| É um trade-off que eles controlam.

A: {Thoughtful, wrapping up} <long pause> Failover é uma questão de capacidade, e os simulados ficam desatualizados entre uma rodada e outra. A resposta da Uber é o Muttloader, empurrando tráfego real para um serviço de cada vez. Os filtros de elegibilidade e os limites mais apertados que os alertas tornam isso seguro o bastante para produção.

A: {Calm, inviting thought} Duas perguntas para pensar. O que tornou o failover de 2020 uma indisponibilidade própria? E por que o Muttloader observa a latência da fila em vez de esperar o alerta?
