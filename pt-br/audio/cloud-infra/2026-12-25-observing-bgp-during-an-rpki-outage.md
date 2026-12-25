---
type: Narration
title: Observando o BGP durante uma interrupção do RPKI
description: Episódio de áudio (cerca de 8 minutos) sobre a nota "Observando o BGP durante uma interrupção do RPKI".
narrates: /notes/cloud-infra/2026-12-25-observing-bgp-during-an-rpki-outage.md
lang: pt-br
order: 2
est_minutes: 8
style: dialogue
notion_url: https://app.notion.com/p/441baf74172d81b18e36c1143e35b8e9
translation_of: /audio/cloud-infra/2026-12-25-observing-bgp-during-an-rpki-outage.md
---
A: {Upbeat, curious, leaning in} O tema de hoje é "Observando o BGP durante uma interrupção do RPKI", um post do blog da Cloudflare escrito por Bryton Herdes e Ties de Kock, publicado em dezembro. Por que um arquiteto deveria se importar com roteamento da internet?

B: {Calm, confident, a touch wry} Porque essa história é, no fundo, sobre uma raiz de confiança compartilhada. O Border Gateway Protocol, BGP, é o que define como as redes avisam umas às outras quais blocos de endereços conseguem alcançar. Aqui, um certificado foi publicado antes da hora, algumas redes trataram ele como quebrado, e tudo que estava embaixo dele sumiu dos resultados.

A: {Surprised, half laughing} Tudo? Por causa de um certificado só?

B: {Calm, explaining with natural pauses} Pois é, e essa é a parte desconfortável. O certificado pertence ao RIPE NCC, o registro regional de Internet para a Europa, o Oriente Médio e partes da Ásia Central. Ele fica dentro da Resource Public Key Infrastructure, RPKI, que permite às redes checar rotas contra declarações assinadas sobre quem pode anunciar quais blocos de endereços. |Isso.|

A: {Curious, leaning in} Um desvio rápido: o que é um trust anchor?

B: {Patient, clear} É o certificado do topo, ao qual todos os outros se encadeiam. As relying parties, os softwares que baixam e validam esses dados antes de alimentar os roteadores, partem dele. Os padrões tinham uma regra de contingência para um manifesto quebrado em outro ponto, mantendo o último bom, mas nenhuma para esse certificado do topo.

A: {Skeptical, leaning in} Então um trust anchor quebrado pode apagar tudo que está embaixo dele.

B: {Calm} Exato. O artigo chama isso de blast radius de uma raiz. E o momento foi estranho. O certificado ficou visível para as relying parties até quinze minutos antes de ser válido.

A: {Amused} Quinze minutos adiantado. <chuckles> Que jeito torto de estrear.

B: {Calm, confident} Funciona bem até deixar de funcionar. |Uhum.| As salvaguardas chegaram no mesmo dia. A RFC 10097, um Request for Comments, foi publicada em 18 de novembro e define regras de desempate para replay attacks e para certificados ainda não válidos. O validador principal, o Routinator, ainda não tinha implementado.

A: {Curious, a bit puzzled} Espera, a correção saiu no próprio dia da interrupção?

B: {Dry, measured} Mais ou menos isso. Como as relying parties se comportaram naquele dia dependeu de terem ou não essas salvaguardas.

A: {Curious} Replay attack? O que é isso?

B: {Patient} Alguém reutiliza um objeto antigo, legitimamente assinado, no lugar de um mais novo, e o sistema volta a usar dados desatualizados.

A: {Leaning in} Beleza. Então qual é a grande ideia que eles querem que a gente guarde?

B: {Calm, confident explanation with natural pauses} Duas regras de design. <short pause> Primeira: quando um validador não consegue dar uma resposta definitiva, não transforme desconhecido em inalcançável. Segunda: não guarde o resultado da validação nas rotas que você passa para outras redes.

A: {Reflective, checking} Então: fail open em NotFound, e mantenha o estado de validação fora das rotas que você envia. Entendi?

B: {Warm, brief} Exato. Agora as evidências, na ordem.

A: {Curious, leaning in} Me conta. O que os dados de roteamento mostraram?

B: {Calm} NotFound significa que nenhuma autorização assinada cobre a rota. O artigo usou os coletores do RIPE Routing Information Service, que registram o que as redes vizinhas anunciam. Compararam isso com um snapshot dos dados de validação de antes do incidente. Esperavam duas coisas: rotas Invalid passariam para NotFound, e rotas Valid também.

A: {Surprised} Milhares de prefixos Invalid ficaram visíveis?

B: {Calm, explanatory} Pelo gráfico, as rotas Invalid sob aquele trust anchor subiram de cerca de vinte e duas mil para cerca de vinte e seis mil. Os caminhos até elas saltaram de cerca de setenta mil para cerca de duzentos e cinquenta e cinco mil. |Ah.| As rotas Invalid sob outros trust anchors ficaram estáveis.

A: {Curious} Por que rotas Invalid de repente apareceriam?

B: {Calm} Porque o validador quebrou, e as redes que dependiam dele pararam de filtrar essas rotas. <short pause> Muitas tinham a origem correta, mas o maxLength errado. Um desvio rápido: o maxLength limita o tamanho que um bloco de endereços pode ter e ainda valer como válido. Se ele estiver errado, um anúncio correto parece Invalid.

A: {Half laughing} Então a rede de segurança tinha buracos, e os buracos eram majoritariamente acidentes?

B: {Dry} Alguns pareciam engenharia de tráfego entre redes. Outros eram acidentes que a autorização de cobertura normalmente pegaria. O texto chama a visibilidade extra de efeito colateral esperado do fail open.

A: {Leaning in} Agora a parte mais assustadora. Rotas válidas sumiram?

B: {Calm, careful} Sumiram, mas só um punhado. <short pause> No máximo oitenta e cinco prefixos antes Valid desapareceram, porque algumas upstreams rejeitam rotas NotFound. O pico foi por volta das 14h35 UTC, e quase tudo estava de volta por volta das 15h05.

A: {Puzzled} Por que alguém rejeitaria NotFound? Não é a escolha estrita e segura?

B: {Wry, explaining} Parece estrita, mas é frágil. <short pause> Se o validador falha, ou se a sessão RTR que leva os dados validados aos roteadores cai, RTR significando RPKI-to-Router, o roteador perde os dados. Aí ele rejeita rotas que de outra forma manteria.

A: {Thoughtful} Então fail open é aceitar a rota quando a resposta é desconhecida?

B: {Calm} Isso. Uma falha do validador não vira uma interrupção para aquele prefixo. A maioria dos operadores aceita NotFound, e o texto diz que fail open é a abordagem mais segura.

A: {Leaning in} Certo, terceira ideia. De onde vem o churn?

B: {Calm} Algumas redes marcam cada rota com o resultado RPKI dela, usando uma BGP community, um rótulo que viaja junto com a rota. |Uhum.| Então quando esse resultado muda, mesmo uma mudança que não deveria alterar nada no roteamento, a atualização sai para vizinhos externos.

A: {Surprised} Quanto tráfego de atualização estamos falando?

B: {Calm, explaining} Picos de cerca de 497 mil atualizações por minuto quando prefixos perderam a tag Valid, e cerca de 452 mil quando a recuperaram. <short pause> Os dois maiores contribuintes foram a F5 e o route server do France-IX Paris, com cerca de 770 mil e 710 mil rotas viradas.

A: {Curious} Route servers ficam em Internet exchanges, os pontos compartilhados onde as redes se conectam, certo?

B: {Calm} Certo. A correção proposta pelo texto é seguir a RFC 10102, best current practice BCP 250, e parar de guardar o estado RPKI nas rotas enviadas a vizinhos BGP externos.

A: {Thoughtful, leaning in} Onde isso aparece nos sistemas que um arquiteto projeta?

B: {Calm} Em qualquer lugar que tenha uma raiz de confiança compartilhada: certificados, provedores de identidade, chaves de assinatura. Tudo isso é um sistema distribuído, redes independentes coordenando sem um relógio compartilhado. Se essa raiz falha, tudo que depende dela cai de uma vez. Isso é falha correlacionada, quando partes que deveriam falhar de forma independente falham juntas porque compartilham uma causa oculta.

A: {Curious} Então a redundância nunca foi realmente redundante?

B: {Calm, confident explanation with natural pauses} Exato. Tolerância a falhas e redundância pressupõem que as cópias falham de forma independente. Aqui, a validação de tudo sob o RIPE NCC dependia de um único certificado. Disponibilidade é a fração do tempo em que algo está pronto quando é preciso. Noventa e nove vírgula nove por cento ainda permite cerca de oito horas e quarenta e cinco minutos fora do ar por ano. São os famosos noves.

A: {Amused, half laughing} Oito horas de indisponibilidade é a meta?

B: {Dry} É o orçamento. |É.| Confiabilidade é sobre funcionar sem falhar ao longo do tempo. Disponibilidade é sobre estar lá quando alguém precisa de você.

A: {Leaning in} Então o que devemos observar?

B: {Calm} Três coisas. <short pause> Primeira, falha dura na raiz: descartar um trust anchor inteiro quando o certificado dele não pode ser usado. Segunda, o rsync como fallback. O HTTPS foi adicionado em 2019, mas atacantes ainda podem forçar um downgrade para rsync e trocar um certificado por outro.

A: {Skeptical} E a terceira?

B: {Calm} Dependência de um único validador dominante. O Routinator tem a maior fatia de mercado e ainda não tinha implementado a RFC 10097, então a validação quebrou para muitas redes de uma vez. O remédio são implementações de validador diversas.

A: {Warm, unhurried} <long pause> Em 18 de novembro, um certificado precoce quebrou a validação para toda rede cujo software não aguentou. A resposta do texto é fazer fail open nas rotas NotFound e manter o estado de validação fora das rotas enviadas a outras redes.

B: {Calm} Duas perguntas pra levar com você. Primeira, sem olhar pra trás: o que significa NotFound, e por que rejeitá-lo transforma um pequeno soluço do validador numa interrupção? Segunda, qual é o argumento contra marcar rotas com estado de validação local?
