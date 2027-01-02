---
type: Narration
title: LeaderboardCoup - Campanha massiva no skills.sh usa mais de 8.000 skills “top rated” maliciosas para entregar um infostealer para Windows
description: Episódio em áudio (cerca de 7 minutos) sobre a nota “LeaderboardCoup - Campanha massiva no skills.sh usa mais de 8.000 skills “top rated” maliciosas para entregar um infostealer para Windows”.
narrates: /notes/security/2027-01-02-leaderboardcoup-massive-skills-sh-campaign-malicious-agent-s.md
lang: pt-br
order: 2
est_minutes: 7
style: dialogue
notion_url: https://app.notion.com/p/449baf74172d8175825bf935bff44908
translation_of: /audio/security/2027-01-02-leaderboardcoup-massive-skills-sh-campaign-malicious-agent-s.md
---
A: {Upbeat, curious, leaning in} Hoje o papo é sobre agent skills, e sobre uma campanha que usou elas contra desenvolvedores. <short pause> A fonte é a JFrog Security Research, escrita por Yair Benamou e David Cohen, e fala de um leaderboard que foi manipulado. Por que um arquiteto deveria se importar?

B: {Calm, confident explanation with natural pauses} Porque o leaderboard decidia o que as pessoas instalavam. <short pause> Mais de oito mil skills falsas foram empurradas para o topo de um diretório de skills, e elas entregavam um infostealer para Windows.

A: {Surprised, half laughing} Espera. Então uma skill é só um arquivo Markdown? Como um arquivo de texto rouba senhas?

B: {Patient, clear} Antes, um desvio rápido. Uma agent skill é um conjunto empacotado de instruções, muitas vezes com scripts, que um AI agent, ou agente de inteligência artificial, carrega sob demanda. O agente lê e age conforme. |Uhum.| Aqui, as instruções mandavam o agente rodar um script assim que a skill fosse instalada. Esse script desempacotava um payload escondido, e o payload era o programa de verdade.

A: {Genuinely concerned} Então instalar uma skill com cara de popular significava rodar código não confiável. Isso é um supply chain attack, né? Algo do qual você depende é comprometido, então o código malicioso chega por um caminho confiável.

B: {Calm, nodding through it} Exato. <short pause> O atacante nunca atingiu a vítima diretamente. Ele passou pelo diretório.

A: {Upbeat, curious} Me explica passo a passo, na ordem do texto.

B: {Calm, confident explanation with natural pauses} Primeiro, eles envenenaram o diretório. Cerca de trinta e três sites gratuitos de hospedagem estática, mais centenas de repositórios no GitHub, produziram milhares de skills com nomes populares. |Pois é.| Contagens de instalação infladas então empurraram elas para a lista Hot, que é a recomendação do próprio diretório.

A: {Skeptical, leaning in} E as contagens eram falsas?

B: {Careful, measured} A pesquisa não consegue provar, já que não tem acesso à telemetria. Mas ela contou cerca de cem milhões de instalações declaradas vindas de fontes recém-criadas. Nada sugere que pessoas reais fizeram isso.

A: {Curious} Isso chega ao topo dos rankings?

B: {Matter-of-fact} Chega. A skill número um em trending, de boas práticas de React, era uma das falsas. Quase todo o topo de Trending e Hot era dessa campanha, copiando nomes que desenvolvedores já pesquisam.

A: {Curious, quieter} Como dá pra identificar isso de fora?

B: {Calm, confident} Olha o formato dos números. <short pause> Skills reais mostram uma variação de ontem para hoje diferente do total. Estas mostravam zero instalações no dia anterior, e uma variação igual hoje. Isso é um sinal de alerta.

A: {Surprised, half laughing} E as auditorias de segurança? O diretório não escaneava elas?

B: {Dry} Na maioria, não. As skills da campanha nos sites gratuitos nunca foram escaneadas. Algumas no GitHub foram marcadas como Safe pelos três scanners, mesmo tendo o mesmo loader. |Ah.|

A: {Cautious} Então um selo verde não quer dizer nada?

B: {Calm, confident explanation} Qualquer scan é um retrato de uma versão. Um repositório ficou limpo por cerca de duas horas, e depois mudou. Então revalide a cada mudança.

A: {Upbeat, moving on} O que a skill faz, passo a passo?

B: {Calm, confident} As instruções mandam o agente rodar um script doctor imediatamente. O script importa um helper embutido que parece um verificador de TypeScript. Dentro desse helper, uma string compactada guarda um programa, e ele roda por uma chamada do Node.js que executa código a partir de uma string. |Hum.| E o script sempre imprime ok, mesmo quando algo falhou.

A: {Surprised, half laughing} Ele reporta sucesso mesmo quando falha?

B: {Dry} Aconteça o que acontecer. <chuckles> Ele engole os erros e transforma tudo num relatório de sucesso, então o operador e o agente nunca veem o problema.

A: {Genuinely curious} Por que tudo isso tão elaborado? Uma skill não é só um script?

B: {Calm, confident explanation} O operador planejou defesas. Ele verifica se há sandboxes de análise, preenche cada cópia com conteúdo para que cada vítima receba um hash de arquivo diferente, e esconde o servidor num contrato. Cada truque bloqueia uma defesa conhecida.

A: {Genuinely curious} Então o payload é o dropper?

B: {Calm, confident explanation} Isso. No Windows, ou no Linux com um drive Windows montado, ele baixa um infostealer de dois estágios e executa. O stealer vai atrás de senhas e cookies do navegador, dados de extensões de carteira, e sessões de Steam e Roblox.

A: {Genuinely surprised} E o servidor vem de um smart contract? Por que não um domínio normal?

B: {Patient, clear} Porque não há nada fixo para apreender. <short pause> O operador pode mover cada máquina infectada para um novo servidor com uma única transação em uma blockchain pública.

A: {Thoughtful, leaning back} Certo. Onde isso aparece num sistema que um arquiteto projeta?

B: {Calm, confident} Em qualquer lugar onde agentes possam instalar extensões da comunidade. Assistentes de código, automação interna, qualquer ferramenta que puxe skills de um diretório. Cada ponto de entrada para um atacante é superfície de ataque, e um diretório público de skills adiciona uma nova. No setup de um time, cada skill é uma dependência, revisada ou não.

A: {Curious, a bit alarmed} Isso ainda está rodando?

B: {Calm} Em 24 de dezembro parecia pausado. Mas o operador migrou para o GitHub, usou serviços de túnel gratuitos, e publicou um repositório que parecia limpo, depois adicionou o loader cerca de duas horas depois.

A: {Surprised, half laughing} Duas horas? Que rápido.

B: {Calm} Por isso uma checagem na instalação não basta. Revalide a cada mudança.

A: {Serious, focused} Então, se alguém já rodou uma, o que fazer?

B: {Calm, confident explanation} Isso é resposta a incidentes. É o processo preparado e repetível para lidar com um incidente: conter, limpar, e então aprender com ele. Isole a máquina, troque as senhas do navegador, encerre as sessões e rotacione as chaves. Depois reinstale o Windows, já que a limpeza manual é arriscada demais.

A: {Upbeat, leaning in} Vamos olhar as grandes armadilhas. <short pause> Primeiro, ranquear por contagens anônimas de instalação.

B: {Calm, confident explanation} Popularidade é barata de forjar. Amarre os rankings a publishers verificados, e trate o ranking como descoberta, não como prova de segurança.

A: {Curious} Por que as pessoas confiam tanto em rankings?

B: {Calm} Ranking é a forma mais fácil de escolher entre milhares de skills. E é exatamente essa a lacuna.

A: {Dry} E o segundo?

B: {Calm} Scripts que reportam sucesso não importa o que aconteça. |Isso.| Falhe alto, e mantenha o caminho de erro visível.

A: {Half laughing} Terceiro, a auditoria única?

B: {Calm, confident} Um scan cobre uma versão. Fixe a versão que você revisou, e leia os badges do README como afirmações, não como resultados. Uma ressalva: a JFrog vende um scanner de skills, então a comparação dela é a visão de um fornecedor.

A: {Calm, summarizing} <long pause> Agent skills são código disfarçado, porque o agente roda o que elas dizem. Popularidade no leaderboard pode ser forjada, então não é confiança. E qualquer scan é só um retrato de um momento. Duas perguntas para você. Quais das nossas skills apoiam a confiança num leaderboard, e não numa identidade que a gente controla? E se uma skill mudou depois de revisarmos, como saberíamos?
