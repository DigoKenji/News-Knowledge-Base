---
type: Narration
title: Escalando a autorização entre serviços na Uber
description: Episódio de áudio (cerca de 8 minutos) sobre a nota "Scaling Service-to-Service Authorization at Uber".
narrates: /notes/security/2026-12-26-scaling-service-to-service-authorization-at-uber.md
lang: pt-br
order: 3
est_minutes: 8
style: dialogue
notion_url: https://app.notion.com/p/442baf74172d8184a44ceccbc32fc0f3
translation_of: /audio/security/2026-12-26-scaling-service-to-service-authorization-at-uber.md
---
A: {Upbeat, curious, leaning in} Hoje o tema é um texto da Uber Engineering chamado "Scaling Service-to-Service Authorization at Uber", escrito por Yangmin Zhu, Amogh Budhkar, Gustavo Ciotto Pinton e Matt Mathew, publicado em dezoito de dezembro. Por que um arquiteto deveria se importar?

B: {Calm, confident, with a knowing tone} Porque a parte difícil não é a decisão em si. <short pause> A Uber tinha milhares de workloads conversando há anos, e algumas conexões só aparecem em relatórios trimestrais ou em jobs agendados. |Uhum.| Deixa passar um caller legítimo quando você aplica uma política, e pronto: você tem um outage.

A: {Genuinely curious} Espera, então ninguém sabia quem chamava quem? Beleza, qual é a tese, em palavras simples?

B: {Clear, steady} A tese é que autorização em escala é um problema de ciclo de vida. Avaliar uma regra é barato. Descobrir as dependências reais, lançar as políticas com segurança e mantê-las com least privilege ao longo do tempo, aí sim é o trabalho de verdade.

A: {Checking the notes, thoughtful} Então a decisão é barata, e manter ela é que é o projeto.

B: {Calm} Exato. |Isso.| Vamos por partes, começando por como as peças se encaixam.

A: {Curious, leaning in} Primeiro, como isso entra no zero trust? Já ouvi essa expressão tantas vezes que ela ficou meio vaga.

B: {Explaining patiently} Justo. Arquitetura zero trust significa não confiar implicitamente com base na localização na rede. Toda requisição é autenticada e checada contra a política no momento em que é feita, e cada caller recebe least privilege, ou seja, só o acesso que a tarefa precisa. Estar dentro da rede não te deixa passar.

A: {Thoughtful, working it out} Então autenticação é quem você é, e autorização é o que você pode fazer.

B: {Calm} Isso, dois passos separados. O mTLS, ou mutual TLS, deixa os dois lados provarem quem são antes de qualquer dado trafegar. |Ah.| Depois, o proxy do destino checa a política. Ser verificado não quer dizer ser permitido.

A: {Quick, interested} Um desvio rápido: o que é exatamente um service mesh?

B: {Explaining} É uma camada de infraestrutura feita de proxies que carrega o tráfego entre serviços. Cada conexão ganha uma identidade, criptografia e política aplicada, sem nenhuma mudança no código da aplicação. Pensa nisso como um checkpoint em cada porta, pra nenhum time precisar construir o seu.

A: {Upbeat, moving on} Agora, quem escreve as regras? Os donos dos serviços mexem na configuração do proxy?

B: {Calm, confident} Não, e isso foi proposital. O Envoy, o proxy em cada host, aplica as regras. Os donos escrevem as políticas no Charter, o sistema interno de políticas da Uber. Aí o Envoy Manager combina cada política com quais workloads rodam em cada host e quais portas eles usam, e gera a configuração de RBAC, ou role-based access control. |Uhum.| Editar à mão as regras do proxy era o anti-pattern que eles quiseram evitar.

A: {Surprised, half laughing} Beleza, mas como você monta a lista de callers para milhares de serviços?

B: {Calm, explaining} Você não pede pros donos listarem de cabeça. <short pause> A Uber primeiro rodou o Envoy em shadow mode em todos os workloads. Shadow mode avalia a política e registra as negações, mas não bloqueia nada. Logs por conexão eram pesados demais pra ingerir na frota inteira, então eles migraram principalmente para métricas agregadas no M3, a plataforma de métricas da Uber.

A: {Curious, leaning in} E quanto tempo você observa o tráfego antes de confiar nele?

B: {Explaining} A janela foi uma decisão de negócio. Viagens e entregas rodam o tempo todo, mas pagamentos mensais, relatórios trimestrais e jobs agendados rodam em outros ritmos. Então eles observaram por vários meses pra pegar os menos frequentes.

A: {Thoughtful} Então a janela de observação segue o calendário do negócio, e não um número arbitrário.

B: {Calm, confident} Isso. E a análise da frota inteira mostrou padrões que nenhum dono conseguia ver sozinho. Serviços de produto típicos têm menos de vinte callers. Um health check de MySQL sonda mais de duas mil instâncias. Mais de três mil workloads chamam um mesmo serviço de configuração. Mais de quinze times de plataforma modelaram esses padrões compartilhados uma vez, em vez de redescobrir isso para cada instância.

A: {Skeptical, curious} Por que não escrever uma política por API? Parece mais preciso.

B: {Calm, explaining} É mais preciso, mas com mais de cem mil APIs, é uma carga enorme de gestão pra pouco ganho. <short pause> Então a fronteira padrão virou o serviço e o ambiente. Regras mais finas são adicionadas só onde o risco justifica o custo.

A: {Upbeat, leaning in} Agora a parte assustadora: ligar o enforcement.

B: {Calm, explaining} Mesmo uma política logicamente correta pode causar uma queda em um sistema que evolui. Então, antes de um workload sair do shadow mode, eles rodavam checks de prontidão. As negações em shadow tinham que chegar a zero e ficar ali por um período de lookback definido, e no começo um humano revisava a política. O rollout foi escalonado pela criticidade para o negócio, então os sistemas de menor risco ensinaram eles primeiro.

A: {Surprised, half laughing} Então enforcement é tratado como um deploy?

B: {Confident} Exatamente. Mudança de política recebeu o mesmo cuidado de um release de alto risco. <short pause> A mudança foi primeiro pra uma canary zone, uma fatia pequena de tráfego onde os problemas aparecem cedo. Depois avançou uma zona por vez, com bake time entre as etapas. Bake time é uma pausa em cada estágio, enquanto a mudança é observada antes de avançar. Se apareciam novas negações, o rollout parava, dava rollback automático e avisava o dono. Remoções de callers também foram simuladas antes contra o tráfego histórico, e um interruptor de emergência podia desligar a autorização rapidamente.

A: {Thoughtful, slower} Uma janela de observação limpa provou que a política estava completa?

B: {Calm} Não. <short pause> Um serviço teve mais de três meses de observação limpa, aí uma campanha de publicidade disparada manualmente bateu num caminho de chamada que nunca apareceu nessa janela. Histórico é uma evidência forte, mas nunca é garantia. |É.|

A: {Curious, leaning in} E a própria plataforma chegou a dar problema?

B: {Explaining} Atualizar a configuração de RBAC do Envoy podia derrubar conexões de longa duração na filter chain afetada. Então uma mudança ampla podia agitar conexões em milhares de hosts em poucos segundos. <short pause> A correção teve três partes. Manter múltiplas versões da política. Tornar a tradução determinística, pra que a mesma entrada gere a mesma ordenação. E deixar as remoções de callers ignorarem o batching, pra que o acesso seja revogado logo, enquanto as adições esperam a propagação normal.

A: {Practical, curious} Onde isso aparece num sistema que um arquiteto projeta?

B: {Calm, confident} Em qualquer lugar onde você adiciona enforcement a um parque existente em que o mapa de dependências está incompleto. Serviços de plataforma compartilhados são o grande exemplo. Um serviço de configuração que milhares de workloads chamam precisa de uma única política revisável, não de milhares escritas à mão. E a escala é real: mais de três milhões e meio de decisões de autorização por segundo, mais de duzentos e cinquenta mil callers nas políticas, depois de quatro anos de trabalho.

A: {Sharp, leaning in} Hora do alerta. Quais trade-offs importam mais?

B: {Calm, explaining} Wildcards são um. Uma identidade escrita com wildcard no fim concede uma classe inteira de serviços de uma vez, e a linha de base enfraquece sem ninguém perceber. O Charter rejeita isso. O outro são as permissões obsoletas. Callers que deixaram de existir continuam permitidos indefinidamente, então a Uber sinaliza os callers inativos para remoção, e esse fluxo está sendo ampliado.

A: {Quick, interested} E como os desenvolvedores pegam isso mais cedo?

B: {Calm} Linters sinalizam mudanças de código que adicionam novos caminhos de chamada entre serviços, e avisam o desenvolvedor de que a política de autorização talvez precise de atualização. Isso pega a lacuna durante o code review, antes da nova integração ir pro ar sem acesso.

A: {Calm, reflective} <long pause> Então aqui vai o resumo. Autorização em escala é um ciclo de vida, não uma decisão única, e o trabalho difícil é descoberta, rollout e manutenção. A Uber tratou mudanças de política como deploys de produção, com shadow mode, canaries, simulação e rollback. E least privilege nunca termina, então automatize as partes que você tem segurança e mantenha humanos nas decisões de julgamento.

A: {Warm, encouraging} Duas perguntas pra levar com você. Primeiro, por que as remoções de callers pularam o batching que as adições tinham que esperar? E segundo, o que você precisaria ver antes de tirar um dos seus próprios serviços do shadow mode e colocá-lo em enforcement?
