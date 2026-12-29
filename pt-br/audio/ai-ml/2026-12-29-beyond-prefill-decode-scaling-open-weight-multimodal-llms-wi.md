---
type: Narration
title: 'Além do prefill-decode: escalando LLMs multimodais de pesos abertos com desagregação TEPD'
description: 'Episódio de áudio (cerca de 7 minutos) sobre a nota "Beyond prefill-decode: scaling open-weight multimodal LLMs
  with TEPD disaggregation".'
narrates: /notes/ai-ml/2026-12-29-beyond-prefill-decode-scaling-open-weight-multimodal-llms-wi.md
lang: pt-br
order: 3
est_minutes: 7
style: dialogue
notion_url: https://app.notion.com/p/445baf74172d81dfabe5d881d7396407
translation_of: /audio/ai-ml/2026-12-29-beyond-prefill-decode-scaling-open-weight-multimodal-llms-wi.md
---
A: {Upbeat, curious, leaning in} Hoje o episódio vem da Cloudflare, escrito por Kaushik Chatterjee e Kevin Flansburg. O título é "Beyond prefill-decode: scaling open-weight multimodal LLMs with TEPD disaggregation." <short pause> Por que um arquiteto deveria se importar?

B: {Calm, confident explanation with natural pauses} Porque é um caso limpo de uma stack de serving que esconde vários custos atrás de um único número de latência. A Cloudflare roda modelos open-weight no Workers AI, e, quando esses modelos passam a aceitar imagens, o trabalho se acumula nas mesmas máquinas.

A: {Curious, a little skeptical} Se acumula como? <short pause> O modelo não é só o modelo?

B: {Amused, relaxed} Não exatamente. |Uhum.| Antes de o modelo fazer qualquer coisa, o texto precisa ser tokenizado, ou seja, quebrado nas unidades que o modelo lê. As imagens precisam ser codificadas, transformadas em vetores numéricos chamados embeddings. As duas etapas disputam o mesmo hardware que o modelo precisa.

A: {Surprised, half laughing} Então a primeira resposta demora mais?

B: {Calm, measured} Isso. O time to first token, o tempo até a resposta começar, é o que sofre. Os autores dizem que a cauda lenta desse atraso caiu um pouco abaixo de cinquenta e dois por cento depois da mudança.

A: {Thoughtful, leaning in} Então qual é a grande ideia?

B: {Confident} Tirar a tokenização e a codificação de imagens de dentro do pod de prefill, e colocá-las em serviços que escalam de forma independente. Depois, rotear cada requisição usando conhecimento exato do que já está em cache. Prefill é a fase em que o modelo lê o prompt inteiro.

A: {Checking it landed} Então cada etapa ganha seu próprio pool, e o roteador fica mais esperto. <short pause> Entendi.

B: {Warm, quick} |Isso.| Essa é a versão em uma frase. Vamos por partes.

A: {Curious, setting up} Antes, um desvio rápido: o que é prefill-decode disaggregation?

B: {Calm, confident explanation with natural pauses} A inferência de um modelo de linguagem tem duas fases. O prefill lê o prompt inteiro numa rajada pesada de computação. Depois, o decode gera a resposta um token por vez, mais dependente de memória. Disaggregation significa rodar essas fases em pools de GPU separados, para que cada uma escale com o próprio tráfego.

A: {Thoughtful} Certo. E onde entram a tokenização e a codificação?

B: {Explaining, patient} A tokenização quebra o texto em pedaços de palavras, e cada pedaço vira um ID numérico. Ela roda na CPU, antes de qualquer trabalho na GPU começar. A configuração padrão usa um único worker de tokenização, então uma requisição grande pode travar todas as que vêm atrás.

A: {Surprised} E as GPUs ficam paradas enquanto isso acontece?

B: {Calm} Isso. <short pause> A codificação é o lado das imagens. Um encoder de visão transforma cada imagem em embeddings, e ele precisa de memória da GPU para os pesos. Reservar essa memória em toda GPU de prefill faz com que ela fique quase ociosa, enquanto o KV cache encolhe.

A: {Curious, leaning in} Desvio rápido: o que é KV cache, e por que a gente ouve tanto falar nele?

B: {Calm, confident explanation with natural pauses} O KV cache, de key-value, guarda as chaves e valores intermediários do prefill, para que o modelo não precise recalculá-los a cada token novo. Isso torna o chat com várias voltas barato. Ele também disputa a memória da GPU com todo o resto.

A: {Thoughtful} Então o trabalho com imagens come espaço do cache. <short pause> Entendi.

B: {Explaining} |É.| E tem a parte de falhas. Um crash num encoder experimental pode derrubar um pod de prefill inteiro, e reiniciar um pod pode levar vários minutos.

A: {Sighing, mock dismay} Vários minutos? <sigh> Isso é um apagão longo.

B: {Calm} Por isso os autores separaram as etapas, para que cada uma possa ser escalada, ajustada e isolada.

A: {Upbeat, leaning in} Agora o roteamento, a segunda grande ideia. O que o load balancer faz, de fato?

B: {Explaining} Ele tokeniza a requisição inteira primeiro, o que é barato na CPU. Depois procura a maior sequência de páginas em cache a partir do início do prompt. Páginas são pedaços de tamanho fixo do cache, cada um identificado por uma cadeia de hashes.

A: {Curious} E ele sabe qual GPU tem essas páginas?

B: {Explaining} As páginas em cache podem estar em um pod, ou num armazenamento compartilhado chamado Mooncake. Um hit local é bem mais rápido do que uma leitura pela rede. O índice que acompanha tudo isso é eventualmente consistente.

A: {Puzzled} Desvio rápido: o que quer dizer eventualmente consistente?

B: {Calm} |Hum.| Atualizações levam um tempo para chegar a todas as cópias. Então o índice pode achar, por um instante, que uma página está em cache quando ela acabou de ser removida. O desenho falha rápido nesse caso e tenta de novo com um estado mais novo.

A: {Thoughtful} Então ele às vezes erra, mas é barato se recuperar.

B: {Warm} Exato. Agora a parte do encoder. O roteador calcula o tamanho da grade de cada imagem só pelas dimensões, sem decodificar os pixels. Aí ele confere o cache e pula a codificação de tudo o que já estiver coberto.

A: {Surprised, half laughing} Espera, dá pra calcular isso sem olhar a imagem?

B: {Explaining} Para esse modelo, dá. Uma imagem de mil e vinte e quatro por setecentos e sessenta e oito pixels vira uma grade de dezenove por vinte e cinco. Com os separadores, isso dá quatrocentas e noventa e seis posições de token. Os encoders então mandam os embeddings direto para a GPU de prefill.

A: {Curious, leaning in} Onde isso apareceria num sistema que um arquiteto projeta?

B: {Confident} Em qualquer plataforma compartilhada de modelos em que várias etapas se escondem atrás de um único número de latência. No teste com encoder, a configuração dividida chegou a cerca de quatro vezes a vazão de requisições da baseline, com trinta e duas requisições concorrentes, e codificou cerca de oitenta por cento menos imagens.

A: {Skeptical} Quatro vezes, com quatro GPUs a mais? <short pause> Não é uma comparação justa.

B: {Calm} |Ah.| Justo. Os autores colocam em cerca de três vezes por GPU ativa, então o ganho é real, só menor.

A: {Curious} E em produção?

B: {Calm, measured} Depois da troca, o time to first token mediano caiu para menos de um segundo, e a vazão de prompt subiu cerca de vinte e quatro por cento. Os autores dizem que as janelas de tráfego foram diferentes, então não é um experimento controlado.

A: {Upbeat, leaning in} Ok, agora o cuidado. Quais são as armadilhas?

B: {Explaining} A maior é o roteamento por session affinity. Os clientes mandam um ID de sessão para que a conversa caia sempre no mesmo pod. Um ID reutilizado ou errado pode sobrecarregar um pod com requisições não relacionadas.

A: {Thoughtful} Então o roteador deve usar o próprio cache, e não dicas do cliente.

B: {Explaining} |Uhum.| Exato. A outra armadilha são buffers sem liberação baseada em dono. Requisições que estouraram o tempo deixaram embeddings presos num buffer de quatro gigabytes, o que podia bloquear todas as novas requisições de imagem naquela GPU.

A: {Thoughtful, calm} Certo. <long pause> Resumo rápido. Etapas com gargalos diferentes ganham cada uma o seu pool. Tire do metadado tudo o que puder antes de fazer trabalho caro. E quando o roteamento depende de um índice distribuído, espere que ele erre às vezes e planeje a recuperação.

B: {Warm, quiet} Duas perguntas de revisão para você. <short pause> Primeira: o que o load balancer pode checar antes de chamar o encoder? Segunda: por que o buffer de transferência do encoder precisa de regras de liberação?
