---
type: Narration
title: Apresentando o rate limiting global
description: 'Episódio de áudio (cerca de 6 minutos) sobre a nota "Apresentando o rate limiting global".'
narrates: /notes/backend-systems/2026-12-23-introducing-global-rate-limiting.md
lang: pt-br
order: 3
est_minutes: 6
style: dialogue
notion_url: https://app.notion.com/p/43fbaf74172d8110addbccd3716c7465
translation_of: /audio/backend-systems/2026-12-23-introducing-global-rate-limiting.md
---
A: {Upbeat, curious, leaning in} Hoje o papo é "Introducing global rate limiting", da Cloudflare, escrito por Andrew Jeffery, Andrei Berlin e Daniele Molteni, publicado em 21 de dezembro. <short pause> Por que quem trabalha com arquitetura deveria se importar?

B: {Calm, confident explanation with natural pauses} Porque um limite pode passar em todas as checagens locais e ainda assim derrubar o servidor que ele protege. Pensa no rate limiting como um segurança de balada contando quantas requisições cada cliente faz. O problema começa quando esse segurança trabalha em mais de trezentos e quarenta lugares ao mesmo tempo.

A: {Surprised, half laughing} Pera, sério? Tudo isso?

B: {Calm, confident} Sim. A rede da Cloudflare atende cerca de noventa e cinco por cento da população conectada à Internet com menos de cinquenta milissegundos de latência. A velocidade é excelente. O problema é a contagem.

A: {Thoughtful, slowing down} Me dá a tese em palavras simples.

B: {Calm, confident explanation with natural pauses} Contar separadamente em cada data center não consegue proteger o origin server, a máquina real que faz o trabalho, do tráfego espalhado pelo mundo. Então a Cloudflare conta globalmente, mas replica só a pequena parcela de counters que de fato são usados em vários lugares.

A: {Nodding, checking} Então contagem global, mas não pra tudo. Entendi.

A: {Curious, leaning in} Começa pelo básico. O que é rate limiting, aqui?

B: {Calm} Ele limita quantas requisições um cliente ou uma API key pode fazer numa janela de tempo, tipo dez requisições a cada dez segundos. |Uhum.| O artigo chama isso de uma primitiva de segurança central, então a função dele é justiça e proteção.

A: {Curious} Um parêntese rápido: o que é anycast routing?

B: {Clear, patient} Muitos servidores compartilham um mesmo endereço IP, e a rede entrega cada requisição ao mais próximo. Então o tráfego de um usuário geralmente cai num data center perto dele. Isso é ótimo pra velocidade, mas divide o tráfego de um cliente entre vários pontos de entrada locais.

A: {Picking up the thought} Então cada site só enxerga a sua fatia. <short pause> Certo?

B: {Calm} |Isso.| E é aí que o rate limit quebra.

A: {Leaning in} Me mostra a quebra. Passa o exemplo.

B: {Calm, explaining} O limite é dez requisições a cada dez segundos. Seis requisições que batem na regra chegam em São Francisco, seis em Londres. Cada site conta seis, abaixo de dez, então os dois deixam tudo passar. <short pause> O origin recebe doze.

A: {Surprised, half laughing} Doze, contra um limite de dez? <laugh>

B: {Calm} Todas as checagens locais passaram. O limite global quebrou silenciosamente.

A: {Serious} Então contar por data center funciona pra endereços IP, mas não pra tudo?

B: {Calm, confident} Isso. O roteamento de IP é geograficamente estável, então os limites por IP se comportam. Eles falham quando as regras batem em headers ou outras características, ou quando um time quer um teto total num path, independentemente da origem.

A: {Curious} Então o que os times fazem hoje?

B: {Calm} Muitas vezes ajustam um limite separado por data center até o origin se comportar. |Ah.| Esse número tem só uma ligação frouxa com a capacidade real, então um pico espalhado ainda passa.

A: {Thoughtful} Faz sentido. Então como a contagem global funciona sem deixar cada requisição mais lenta?

B: {Calm, explaining} As requisições que batem na regra são contadas na hora, no data center de borda por onde elas entram. Depois, a replicação em camadas agrega periodicamente os totais de todas as localidades. Cada site aplica o limite com base em totais continuamente atualizados.

A: {Curious} Parêntese rápido: o que significa assíncrono aqui?

B: {Clear} Nenhuma requisição espera uma ida e volta até outra região. Ela checa o counter mais recente que tem. O custo é que as contagens podem atrasar durante picos bruscos, então algumas requisições extras podem passar.

A: {Hmm, skeptical} Então o que segura essas requisições extras?

B: {Calm, confident} Um backstop local. Cada data center também checa a própria contagem, como antes, então um que ultrapassa o limite aplica na hora. Se a coordenação falhar, as regras voltam pra aplicação por data center. |Isso.| A proteção nunca fica mais fraca do que era antes da contagem global.

A: {Curious, leaning in} Replicar todo counter em todo lugar parece caro.

B: {Calm} Seria. A maioria dos counters nunca sai do data center onde foi criado. Cerca de noventa e nove por cento são incrementados a partir de um único data center. Então o trabalho de verdade é achar o um por cento raro que é compartilhado.

A: {Impressed} E como eles acham esses?

B: {Patient, explaining} Eles tentaram prever quais counters iriam virar globais. Não deu certo, porque a previsão deixava de fora counters globais de verdade e replicava os locais. Então construíram um registro global barato.

A: {Curious} Parêntese rápido: o que é um fingerprint?

B: {Clear} É um hash da chave, um código curto, bem menor que a própria chave. Duas chaves podem ter o mesmo, o que só causa replicação extra, não uma catástrofe. Quando o mesmo fingerprint aparece de um segundo lugar, o counter é promovido e replicado para cima na hierarquia.

A: {Thoughtful} Onde isso aparece num sistema que eu projeto?

B: {Calm, confident} Em qualquer controle que soma até um número global. Os exemplos do artigo são API keys e session IDs, que criam muito mais chaves do que endereços IP. Ou um teto no total de requisições para um path, sem importar a origem.

A: {Picking up the thought} Então a pergunta de design é qual característica você conta globalmente.

B: {Calm} Isso, e o custo acompanha em quantos lugares cada chave é realmente usada, não quantas chaves existem.

A: {Serious} Do que eu devo tomar cuidado?

B: {Calm} Primeiro, o fan-out direto. Se cada data center manda counters para todos os outros, a banda cresce com o número de sites, e os menores podem ser sobrecarregados. A correção é o push em camadas: proxy, data center, região.

A: {Curious} E o backpressure? Parêntese rápido.

B: {Clear} A camada que recebe avisa a camada de cima quando não consegue acompanhar, e o remetente desacelera. Os assinantes das camadas superiores recebem valores agregados, o que mantém o volume baixo.

A: {Hmm, wary} E os problemas em aberto?

B: {Calm} Chaves de alta cardinalidade. Cardinalidade é só o número de chaves distintas que uma regra cria. Session IDs e API keys geram muitas, embora poucas virem globais. O time também quer encurtar a janela de propagação antes da disponibilidade geral.

A: {Warm, summarizing} <long pause> Resumindo rapidinho. Limites por data center deixam tráfego espalhado ultrapassar o limite pretendido de um origin enquanto todas as checagens locais passam. A contagem global resolve isso replicando só a pequena parcela de counters usados em vários lugares, com um backstop local e um fallback. O hábito central é observar com um registro barato, e não prever.

A: {Playful, challenging} Duas perguntas pra você ruminar, Kenji. Quais dos seus limites locais somam silenciosamente um número global que ninguém acompanha? E quando a coordenação falha, para o que o seu sistema volta, e você já chegou a testar isso?
