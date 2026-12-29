---
type: Article Summary
title: 'Além do prefill-decode: escalando LLMs multimodais de pesos abertos com desagregação TEPD'
description: Separar a tokenização e a codificação de visão do prefill, com roteamento exato ciente do cache, reduziu o p95
  de TTFT da Cloudflare em 51.9% e aumentou a throughput em 24.2%.
resource: https://blog.cloudflare.com/tepd-disaggregation
tags:
- ai-ml
- prefill-decode-disaggregation
- kv-cache
- model-serving
- tokenization
- caching
- load-balancing-backpressure
- consistency-models
- open-weight-model
- kv-cache-aware-routing
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-29T06:47:00-03:00'
sources:
- resource: https://blog.cloudflare.com/tepd-disaggregation
  title: 'Beyond prefill-decode: scaling open-weight multimodal LLMs with TEPD disaggregation'
  author: Kaushik Chatterjee and Kevin Flansburg
status: stable
source_url: https://blog.cloudflare.com/tepd-disaggregation
source: Cloudflare
source_type: blog
published: '2026-12-23'
domain: ai-ml
concepts:
- prefill-decode-disaggregation
- kv-cache
- model-serving
- tokenization
- caching
- load-balancing-backpressure
- consistency-models
- open-weight-model
- kv-cache-aware-routing
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/445baf74172d81dfabe5d881d7396407
lang: pt-br
translation_of: /notes/ai-ml/2026-12-29-beyond-prefill-decode-scaling-open-weight-multimodal-llms-wi.md
---

## 🎯 Tese central
Separar a tokenização e a codificação de visão do pod de prefill em serviços independentemente escaláveis (desagregação TEPD), combinado com roteamento baseado em conhecimento exato do cache no nível de token, reduz o tempo até o primeiro token e aumenta a throughput no serving de LLMs multimodais.

## 🧭 Por que os autores escreveram
Modelos abertos agora aceitam imagens nativamente, e na Workers AI da Cloudflare o trabalho de tokenização na CPU e o do encoder de visão na GPU competem com o prefill no mesmo pod, inflando o TTFT e consumindo memória do cache KV. Se a tese se sustentar, cada etapa pode ser escalada, ajustada e ter falhas tratadas de forma independente, de modo que uma rajada de imagens grandes deixe de exigir mais GPUs de prefill, que são mais caras.

## Introdução
Workers AI hospeda endpoints serverless para LLMs de fronteira de pesos abertos, incluindo GLM 5.3, Inkling 2 Small, Gemma 4 26B e DeepSeek-V4.1-Flash-1214. A Cloudflare já havia adotado a desagregação prefill-decode (PD), que permite que o prefill, limitado por computação, e o decode, limitado por memória, escalem de forma independente conforme o tráfego real. O pipeline completo de inferência tem mais etapas do que isso. Antes que o prefill possa começar, a entrada precisa ser convertida em tokens, geralmente na CPU, e isso pode contribuir significativamente para o tempo até o primeiro token (TTFT) quando requisições grandes competem pelos recursos de tokenização. Modelos multimodais nativos acrescentam um segundo problema: o pré-processamento de imagens e os encoders de visão competem com o modelo de linguagem pela memória da GPU, o que reduz o cache KV e pode causar erros de falta de memória (out-of-memory) em entradas grandes.

A resposta dos autores é a desagregação tokenize-encode-prefill-decode (TEPD). Eles separam a tokenização e a codificação de visão em serviços independentemente escaláveis, planejam aplicar o design a todos os modelos do serviço e o implementaram e fizeram benchmark pela primeira vez no DeepSeek-V4.1-Flash-1214. O tokenizador roda inteiramente em CPUs, e quatro réplicas de encoder de GPU única sustentam todo o deploy de produção. A arquitetura também habilita roteamento ciente do cache KV sem dicas de afinidade de sessão, e pula o pré-processamento e a codificação redundantes de imagens em requisições com cache. Em produção, os autores relatam redução de 51.9% no p95 de TTFT e 24.2% mais tokens de prompt por segundo.

## Entendendo tokenização e codificação
Uma requisição que contém texto e imagens não pode ser alimentada diretamente ao modelo. Ambos precisam primeiro se tornar representações numéricas, chamadas embeddings, que o modelo consegue processar.

Figura (diagrama, descrito a partir da imagem): uma requisição de chat (texto mais imagem) passa por um template de chat, que adiciona tags de papel e um marcador de imagem, e depois pelo tokenizador, que mapeia o prompt para IDs de token. O resultado é uma sequência de tokens do prompt composta por texto, slots de imagem e texto. A imagem também vai para um processador de imagens, que tem um cache de processador, e essa etapa informa à saída do tokenizador quantos slots de imagem reservar. Os tensores da imagem vão para o encoder de visão, que tem um cache de encoder. Um cache de prefixo KV permite que o prefill pule o prefixo já em cache. Os embeddings do prefill são texto, visão e texto.

O template de chat formata mensagens, definições de ferramentas e outros parâmetros da requisição em um único prompt de texto. Um tokenizador então quebra esse texto em tokens, que podem ser palavras, partes de palavras ou caracteres isolados, e atribui a cada token um ID numérico. Cada imagem é representada por um placeholder especial que marca sua posição no prompt.

### Tokenização
A tokenização divide o texto nas unidades que um modelo de linguagem lê e escreve, geralmente pedaços de subpalavras aprendidos a partir dos dados, e define o vocabulário de entrada do modelo. Cada token é mapeado para um inteiro ID, e o modelo busca um embedding aprendido para cada ID. Isso importa para o serving porque a etapa roda na CPU antes de qualquer trabalho na GPU começar, então adiciona latência que não aparece na utilização da GPU.

### Embeddings
Um embedding é um vetor aprendido de números que representa uma unidade de entrada. Para texto, o modelo de linguagem busca um embedding por token. Para imagens, o encoder de visão processa a imagem bruta e produz embeddings diretamente. Ambos produzem vetores da mesma dimensionalidade, o que permite inserir os embeddings de imagem em suas posições reservadas em uma única sequência.

### Atenção e o cache KV
Durante o prefill, o modelo usa atenção para descobrir como as partes da entrada se relacionam entre si. Enquanto faz isso, calcula e armazena chaves e valores intermediários no cache chave-valor (KV). Durante o decode, o modelo reutiliza essas chaves e valores armazenados para atender cada novo token sem reprocessar o prompt inteiro. O cache é o que torna o serving multi-turno barato, e também é o que compete com outros consumidores da memória da GPU.

### Oportunidades de cache
Imagine enviar um gráfico e fazer uma série de perguntas sobre ele. Cada requisição reenvia o gráfico e a conversa crescente, então o ideal é processar apenas as novas mensagens. Há três lugares onde é possível reutilizar trabalho anterior:

* **Cache de metadados de imagem:** evita redimensionar e normalizar a mesma imagem de novo.
* **Cache de embeddings de imagem:** evita passar a imagem pelo encoder de visão de novo.
* **Cache KV:** evita repetir o prefill da parte da conversa já processada.

A Cloudflare compartilha o cache KV entre os pods de prefill usando o Mooncake. Já os caches do processador de imagens e do encoder de visão são locais a cada pod. Antes da mudança, uma requisição roteada para outro pod podia repetir o pré-processamento e a codificação de imagens mesmo quando o histórico da conversa estava no cache KV distribuído. Para requisições com muitas imagens grandes, esse trabalho repetido podia aumentar significativamente o TTFT.

### Os desafios da inferência monolítica
O cache não resolve o problema de que tokenização, codificação e prefill em um mesmo pod criam outros quatro problemas.

#### Enfileiramento de requisições
A tokenização é intensiva em CPU. Com um único worker de tokenização, que é o padrão da maioria dos motores de inferência open source, como o vLLM, uma requisição grande pode atrasar todas as que estão atrás dela, mesmo que essas sejam pequenas. Enquanto a tokenização for o gargalo, as GPUs ficam ociosas esperando a CPU preparar o próximo batch.

> ❌ **Anti-padrão — worker de tokenização único e compartilhado:** rodar a tokenização no mesmo processo da inferência com um único worker. **Por que as pessoas fazem isso:** é a configuração padrão e funciona com carga baixa. **Consequência:** um prompt longo trava a fila e deixa as GPUs ociosas. **Correção:** dar à tokenização um pool de CPU próprio e escalável.

#### Uso de memória da GPU
O encoder de visão precisa de memória da GPU para seus pesos, ativações intermediárias e embeddings em cache. Reservar essa memória define o teto para os tamanhos de entrada de imagem suportados, mas reduz a memória restante para o cache KV. Em produção, requisições multimodais grandes chegam de forma esporádica a cada pod de prefill, então a memória dedicada do encoder fica quase sempre ociosa em média. O resultado é um trade-off entre suportar entradas maiores e manter memória para o cache KV.

> ❌ **Anti-padrão — memória estática do encoder nos pods de prefill:** reservar memória do encoder em cada GPU de prefill. **Por que as pessoas fazem isso:** o encoder roda ao lado do modelo, então parece a opção mais simples. **Consequência:** a memória reservada fica ociosa na maior parte do tempo e o cache KV encolhe. **Correção:** mover o encoder para um pool próprio, dimensionado para o tráfego de imagens.

#### Isolamento de falhas
O processamento de imagens adiciona modos de falha. A maioria dos erros afeta apenas uma requisição, mas uma falha fatal pode tirar um pod de prefill inteiro de serviço e interromper requisições não relacionadas. Isso aconteceu quando novas implementações de encoder foram implantadas para arquiteturas de modelo inéditas. Reiniciar um pod de prefill pode levar vários minutos para recarregar os pesos e inicializar o motor de inferência.

> ❌ **Anti-padrão — domínios de falha co-localizados:** deixar um encoder experimental compartilhar um processo com o prefill. **Por que as pessoas fazem isso:** evita um salto de rede e um deploy separado. **Consequência:** um crash no encoder derruba o prefill de requisições não relacionadas, e a recuperação custa minutos. **Correção:** isolar o encoder para que suas falhas fiquem restritas ao seu próprio pool.

#### Escalabilidade
Uma carga de prompts longos de texto precisa de capacidade de tokenização, mas não de encoder. Uma carga de muitas imagens de alta resolução precisa de muita capacidade de encoder. Quando as etapas rodam juntas, escalar qualquer uma delas significa escalar todas, incluindo as GPUs de prefill, que são caras.

Para enfrentar esses quatro desafios, os autores separaram a tokenização e a codificação de visão do prefill, para que cada etapa possa ser escalada, otimizada e isolada de forma independente.

## Habilitando a tokenização e a codificação desagregadas
Na nova arquitetura, um balanceador de carga escrito em Rust orquestra a tokenização, a codificação, o prefill e o decode.

Figura (diagrama, descrito a partir da imagem): uma requisição da API chega ao balanceador de carga, que calcula as grades de imagem e roteia as requisições. O balanceador envia texto e grades de imagem ao tokenizador (CPU), que devolve IDs de token. Ele envia os hashes de página ao KV Lookup, o índice do cache, que devolve os prefixos em cache. As imagens fora do prefixo em cache vão para o encoder de visão (GPU), que envia os embeddings de visão diretamente à GPU de prefill. IDs de token e posições de imagem vão tanto para o prefill quanto para o decode. O prefill troca dados KV com o Mooncake, o cache KV compartilhado, e passa o cache KV ao decode (GPU), que produz o texto gerado. O Mooncake e o prefill publicam eventos de cache no KV Lookup.

O serviço de tokenização roda o entrypoint `launch render` do vLLM. Ele faz o template de chat e a tokenização sem carregar os pesos do modelo nem iniciar um motor de inferência. Reutilizar o próprio pipeline de pré-processamento do vLLM mantém a tokenização consistente entre os serviços e evita manter uma implementação separada conforme o vLLM muda. O serviço devolve a sequência completa de IDs de token, além da posição e do tamanho de cada placeholder de imagem.

Para reservar o número certo de posições por imagem, o tokenizador precisa das dimensões da grade de features visuais da imagem. O vLLM oferece suporte a requisições de imagem somente com metadados para o DeepSeek-V4.1-Flash-1214, que substituem cada imagem pelas dimensões da grade e por um hash do seu conteúdo. Os autores estenderam isso ao renderizador standalone do vLLM para o serviço de tokenização.

Duas alternativas foram descartadas. Enviar a imagem ao tokenizador para pré-processamento duplicaria o trabalho e moveria payloads grandes. Obter a grade a partir do encoder significaria codificar antes de saber se um cache hit no KV torna a codificação desnecessária.

> ❌ **Anti-padrão — roteamento encode-first:** codificar cada imagem antes de decidir para onde a requisição vai. **Por que as pessoas fazem isso:** o encoder é o único componente que conhece o tamanho da grade. **Consequência:** o encoder faz trabalho mesmo quando o cache cobriria a imagem. **Correção:** derivar a grade a partir das dimensões da imagem no balanceador de carga, para que a verificação de cache aconteça antes da codificação.

Como o tamanho da grade do DeepSeek depende das dimensões da imagem e não do seu conteúdo, o balanceador de carga consegue reproduzir o algoritmo de dimensionamento de imagem do modelo e ler as dimensões do cabeçalho da imagem sem decodificar pixels. Por exemplo, uma imagem de 1024 × 768 produz uma grade de 19 × 25 features visuais, que ocupa 496 posições de token quando se incluem os separadores de linha e os delimitadores de imagem. Isso permite que o sistema tokenize a requisição inteira e determine o cache hit de KV antes de chamar o encoder.

### Roteamento ciente do cache KV
Com a sequência completa de tokens em mãos, o balanceador de carga pode estimar quanto do prompt cada GPU de prefill consegue reutilizar antes de rotear. Antes, ele usava uma contagem aproximada de tokens e a taxa média histórica de cache hit da conta para estimar o tempo de prefill. Uma grande fonte de erro eram clientes que migravam conversas longas para a Workers AI quando outro provedor ficava sem capacidade. Sem os tokens exatos e sem olhar o conteúdo do cache, o cache hit é muito difícil de prever.

#### Páginas e hashing
O vLLM organiza o cache KV em páginas de tamanho fixo. O balanceador de carga reproduz o algoritmo de hashing do vLLM, combinando os IDs de token de cada página, quaisquer identificadores de imagem e o hash da página anterior. O resultado é uma cadeia de hashes que identifica cada prefixo. Em seguida, o balanceador procura o maior prefixo em cache, ou seja, a maior sequência de páginas correspondentes desde o início do prompt.

#### Níveis de cache: L1, L2, L3
O cache tem dois lugares onde procurar. L1 e L2 são a memória da GPU e a DRAM do host em pods de prefill individuais. Para reutilizar essas páginas, a requisição precisa ir ao pod que as contém. L3 é o Mooncake, o cache KV distribuído. Qualquer pod de prefill pode ler dele, mas as páginas precisam ser copiadas pela rede para a memória da GPU.

Um hit em L1 economiza bem mais tempo do que apenas a transferência pela rede. Em um teste inicial de staging, a leitura mediana do Mooncake levou 8 ms. Mesmo assim, as requisições que precisavam de uma leitura levaram uma mediana de 486 ms da chegada até o agendamento, contra 11 ms para hits locais. O tempo extra veio de esperar quatro a cinco passos do scheduler de prefill em vez de um. Naquela versão do vLLM, o scheduler enviava a leitura ao worker com o próximo batch e só ficava sabendo da conclusão nos resultados de um batch posterior. A equipe ajustou o conector do Mooncake para iniciar a leitura assim que o vLLM alocar as páginas de destino, e o worker agora informa a conclusão diretamente ao scheduler, então leituras curtas podem terminar dentro do mesmo passo.

#### KV Lookup
Consultar todos os pods de prefill e o serviço de metadados do Mooncake para cada requisição seria lento. Em vez disso, os autores construíram o KV Lookup, um serviço em Rust que mantém um índice eventualmente consistente das páginas em cache. Ele se inscreve nos eventos ZeroMQ que o vLLM e o Mooncake publicam ao adicionar e remover páginas. Dados os hashes de página de uma requisição, ele devolve o tamanho do prefixo em cache em cada GPU e no Mooncake. Durante o rollout, cada réplica do KV Lookup acompanhava cerca de 745 milhões de chaves de cache do Mooncake em aproximadamente 10 GiB de RAM, usando hashes compactos de 64 bits, com latência de lookup p95 de 5 ms.

#### Estimando o tempo de prefill
Saber quantas páginas precisam ser buscadas no Mooncake ajuda a estimar o tempo de carregamento. Para estimar o prefill por pod, o sistema usa o tamanho exato do prompt e os cache hits previstos para cada GPU. Inspirado no DeepInfer, ele considera:

* O número de tokens em cache a carregar do Mooncake.
* O número de tokens não cacheados.
* O custo quadrático da atenção sobre o tamanho do contexto.
* O overhead de passo do scheduler, com base no tamanho do batch.
* Quaisquer requisições já na fila de prefill.

Comparar esses custos permite ao roteador minimizar o TTFT por requisição, distribuir o trabalho de forma uniforme e evitar formar filas dentro de pods de prefill individuais. Os clientes não precisam mais enviar cabeçalhos de afinidade de sessão para um roteamento eficiente.

> ❌ **Anti-padrão — roteamento por afinidade de sessão:** clientes enviam um ID de sessão para que toda a conversa caia em um único pod. **Por que as pessoas fazem isso:** é simples e não precisa de índice de cache. **Consequência:** um ID de sessão impreciso ou reutilizado pode mandar requisições não relacionadas para o mesmo pod e sobrecarregá-lo. **Correção:** rotear com base em hashes exatos de página, para que o roteador envie a requisição para onde seu prefixo já está em cache, sem dicas do cliente.

> ❌ **Anti-padrão — estimativas aproximadas de cache:** estimar o tempo de prefill a partir de uma contagem aproximada de tokens e da taxa histórica de cache hit da conta. **Por que as pessoas fazem isso:** a tokenização exata parece cara no momento do roteamento. **Consequência:** conversas longas vindas de outros provedores quebram a estimativa, então as previsões de TTFT e a alocação ficam ruins. **Correção:** tokenizar primeiro, o que é barato na CPU, e depois verificar o conteúdo real do cache.

### Melhorando a codificação visual desagregada
Uma otimização-chave é pular a recodificação de imagens totalmente cobertas por um prefixo reutilizável do cache KV. O balanceador de carga envia as imagens restantes em paralelo ao serviço de encoder, que roda o vLLM no modo `--mm-encoder-only`. O transformer de visão do DeepSeek é uma parte autocontida do modelo, então pode ser servido em GPUs dedicadas sem carregar o modelo de linguagem.

O encoder não devolve os embeddings de visão ao balanceador de carga. Ele os transfere diretamente para a memória da GPU do pod de prefill selecionado, usando o EC Connector (Encoder Cache) do vLLM e o transporte RDMA (remote direct memory access) do Mooncake. O balanceador de carga atribui a cada imagem um ID de transferência único, para que o pod de prefill consiga associar os embeddings recebidos às suas requisições.

Em paralelo, o balanceador de carga envia uma requisição somente com metadados, contendo os IDs de token, as posições das imagens e as informações de transferência, aos pods de prefill e de decode. Isso evita tokenização e pré-processamento de imagem repetidos em qualquer um dos pods. Também permite que o prefill comece a carregar as páginas KV em cache e a processar o prompt sem esperar que todas as imagens terminem de ser codificadas.

A visão do KV Lookup é eventualmente consistente, então ele pode prever um cache hit de forma errada. Por exemplo, um prefixo em cache pode ser removido depois que o sistema já decidiu pular a codificação de uma imagem. Quando isso acontece, o pod de prefill detecta o embedding ausente e falha rapidamente. Em seguida, o balanceador de carga tenta a requisição de novo com uma visão mais atual do cache.

### Gerenciando o buffer de transferência do encoder
Cada GPU de prefill reserva um buffer de 4 GiB para embeddings de visão, que podem chegar antes de o vLLM agendar a requisição. Os testes revelaram um vazamento no EC Connector do Mooncake no vLLM. Se uma requisição expirasse enquanto esperava sua última imagem, os embeddings já recebidos podiam ficar no buffer indefinidamente. Com o tempo, o buffer podia encher e impedir a GPU de aceitar novas requisições de imagem. Os autores enviaram uma correção upstream que libera os embeddings quando a requisição termina, a menos que outra requisição ativa ainda precise deles.

> ❌ **Anti-padrão — buffers sem liberação baseada no dono:** manter os embeddings transferidos até um timeout ou para sempre. **Por que as pessoas fazem isso:** o buffer é compartilhado, então liberá-lo por requisição é fácil de esquecer nos caminhos de erro. **Consequência:** algumas requisições expiradas podem encher o buffer e bloquear todas as novas requisições de imagem naquela GPU. **Correção:** liberar os embeddings quando a requisição termina, a menos que outra requisição ativa ainda os referencie.

## Resultados
Os autores mediram o serviço de tokenização separadamente da inferência na GPU. Cada réplica de CPU rodou um worker de renderizador do vLLM com três vCPUs, e usou o fastokens 0.3.5, um tokenizador BPE (byte-pair encoding) em Rust, para reduzir o overhead de tokenização. Os prompts de teste eram prompts de 64K tokens extraídos de 16 livros de domínio público, distribuídos igualmente entre as réplicas.

### Desagregação da tokenização
A taxa de requisições foi aumentada até a fila começar a crescer, e então foram executados três testes de 60 segundos em uma taxa mais baixa. A throughput escalou quase linearmente, de 5.25 milhões de tokens de entrada por segundo com uma réplica para 29.13 milhões com seis.

Figura (tabela, lida a partir da imagem): throughput do tokenizador com 3 vCPUs por réplica.

| Réplicas | Tokens de entrada por segundo (milhões) |
|---|---|
| 1 | 5.25 |
| 2 | 9.97 |
| 4 | 18.90 |
| 6 | 29.13 |

A legenda da figura observa que uma linha tracejada mostra como a throughput escalaria se cada réplica adicionasse a mesma capacidade da primeira.

A API completa foi testada em seguida com quatro H200 para prefill e oito para decode. O roteamento ciente do cache foi desativado, e os caches da GPU foram aquecidos para que cada prompt precisasse de apenas cerca de 64 tokens de prefill. Cada requisição gerou oito tokens. Com prompts de 64K, dois renderizadores igualaram a throughput da tokenização local em 104 requisições por segundo, com espera p95 por um worker de renderizador abaixo de 1 ms. Adicionar mais réplicas não trouxe mais ganho de throughput.

Para prompts de um milhão de tokens a 4.5 requisições por segundo, o TTFT p50 subiu de 1.01 segundo com tokenização local para 1.43 segundo com dois renderizadores. Em um teste separado, um renderizador gastou em média 10 ms tokenizando um prompt de um milhão de tokens e 73 ms convertendo os IDs de token para JSON. O benefício em produção é que os IDs de token existem antes de a GPU de prefill ser escolhida, então cada requisição pode ir para uma GPU que já tem seu prefixo em cache.

### Desagregação do encoder
A equipe implantou o deploy PD de base ao lado da nova arquitetura TEPD. Ambos usaram um pod de prefill de 4xH200 e um pod de decode de 8xH200. A configuração TEPD acrescentou quatro réplicas de encoder de 1xH200 e quatro réplicas de tokenizador somente em CPU. O teste reproduziu 512 perguntas do MP-DocVQA, cada uma com quatro a seis páginas de documento, em níveis de concorrência de 4, 16 e 32. Cada nível rodou três vezes, com oito tokens de saída por requisição.

Figura (tabela, lida a partir da imagem): PD (12 GPUs) vs TEPD (16 GPUs), cache KV aquecido.

| Requisições concorrentes | PD req/s | TEPD req/s | PD p90 TTFT (s) | TEPD p90 TTFT (s) | Imagens codificadas PD | Imagens codificadas TEPD |
|---|---|---|---|---|---|---|
| 4 | 5.94 | 13.92 | 0.94 | 0.28 | 1,487 | 291 |
| 16 | 13.40 | 44.47 | 1.92 | 0.37 | 1,496 | 251 |
| 32 | 17.02 | 70.81 | 3.16 | 0.49 | 1,485 | 278 |

A figura cobre três execuções e 7,758 imagens enviadas por ponto, com o p90 de TTFT médio entre as execuções.

Com quatro requisições concorrentes, a TEPD entregou 2.3x a throughput de requisições da PD. Com 32, chegou a 4.2x, ou 3.1x por GPU ativa, já que a TEPD usou 16 GPUs contra as 12 da PD. O p90 de TTFT caiu 84%, de 3.16 segundos para 0.49 segundo. As duas configurações reutilizaram 99.36% dos tokens de prompt. Com 32 requisições concorrentes, a TEPD codificou 278 imagens em vez de 1,485, uma redução de 81%.

### Resultados do roteamento ciente do cache KV
O novo roteador foi comparado com o anterior no benchmark QuALITY, que tem 2,086 perguntas sobre 115 artigos, com várias perguntas por documento. Como o artigo vem antes de cada pergunta, todas as requisições sobre o mesmo artigo compartilham um prefixo exato. Isso torna as melhorias de cache hit fáceis de medir.

Figura (tabela, lida a partir da imagem): benchmark QuALITY com 48 requisições concorrentes.

| Métrica | Roteador anterior | Roteador ciente do cache KV | Variação relativa |
|---|---|---|---|
| Cache hits na GPU (L1), fatia dos tokens do prompt | 58.2% | 87.3% | +50.0% |
| Cargas do Mooncake (L3), fatia dos tokens do prompt (quanto menor, melhor) | 33.2% | 5.0% | -84.9% |
| Tempo médio de fila do motor | 83 ms | 13 ms | -84.3% |
| Tempo de prefill p90 | 593 ms | 448 ms | -24.5% |
| Tempo até o primeiro token p90 | 783 ms | 698 ms | -10.9% |

A figura observa que as cargas do Mooncake são uma fatia de todos os tokens do prompt, e que o TTFT p50 não mudou.

O conjunto de validação completo foi executado cinco vezes com 48 requisições concorrentes. O roteamento ciente do cache KV elevou a taxa de cache hit na GPU de 58.2% para 87.3%. Com mais tokens do prompt já na memória da GPU, apenas 5.0% precisaram vir do Mooncake, contra 33.2% antes. O tempo de fila do motor caiu 84%.

## TEPD em produção
Depois que o tráfego de produção do DeepSeek-V4.1-Flash-1214 migrou para a TEPD, o TTFT p50 caiu para menos de um segundo. O p95 de TTFT caiu 51.9%, de 10.31 segundos para 4.96 segundos. A throughput de prompt subiu 24.2%, e o tempo de espera p99 na fila de prefill caiu pela metade, de 4.43 para 2.20 segundos.

Figura (tabela, lida a partir da imagem): produção, antes e depois da troca.

| Métrica | Antes | Depois | Variação relativa |
|---|---|---|---|
| Tempo até o primeiro token, p50, todas as requisições | 1.19 s | 0.92 s | -22.8% |
| Tempo na fila de prefill, p99, todas as requisições | 4.43 s | 2.20 s | -50.4% |
| Taxa de cache hit em L1 (memória da GPU) | 33.84% | 51.02% | +50.7% |
| Taxa de cache hit em L3 (Mooncake, em misses de L1) | 76.05% | 85.69% | +12.7% |
| Throughput de prompt, tokens por segundo | 5.34M | 6.63M | +24.2% |

A figura cobre o tráfego de produção da Workers AI em 9 e 10 de dezembro. A TEPD atendeu 0.8% das requisições antes da troca e cerca de 89% depois. A combinação de tráfego e o tamanho da frota diferiram entre as duas janelas, então a comparação não é um experimento controlado.

Com o roteamento ciente do cache KV, 51% dos tokens do prompt foram encontrados no cache local da GPU de prefill (L1), contra 34% antes. Para os tokens que erraram L1, 86% puderam ser reutilizados do Mooncake (L3), contra 76%. O sistema também evitou chamadas redundantes ao encoder em requisições multimodais cujos prefixos já estavam em cache, pulando 92.36% das codificações.

## Próximos passos
Os autores descrevem a TEPD como uma extensão da desagregação PD tradicional que melhora a throughput e a latência de cauda para modelos multimodais. Eles planejam desagregar a tokenização e a codificação, onde for aplicável, no restante do catálogo nas próximas semanas. Também trabalham em patches upstream para o vLLM sobre os problemas de scheduling e de carregamento de L3 do Mooncake descritos acima, e em levar mudanças upstream junto com a equipe do SGLang para que a TEPD possa rodar nessa engine de código aberto. Por fim, esperam escrever em breve sobre outras mudanças de balanceamento de carga inspiradas no DeepInfer.

## 🧠 Modelos mentais
### Separar por gargalo, escalar por gargalo
**O modelo:** cada etapa da inferência é limitada por um recurso diferente, como a CPU para a tokenização, a computação da GPU para o encoder e a largura de banda de memória para o decode. Quando as etapas estão acopladas, um pico em uma delas obriga a escalar todas, incluindo as GPUs caras.
**Como aplicar:** liste as etapas do pipeline com o recurso dominante de cada uma, dê a cada uma seu próprio pool e escale cada pool com seu próprio sinal, como réplicas de tokenizador para tráfego pesado em texto e réplicas de encoder para tráfego pesado em imagens.

### Derive o que for possível de metadados, não do conteúdo
**O modelo:** quando uma decisão depende apenas de um cabeçalho ou de um hash, tome-a antes de fazer trabalho caro sobre o conteúdo.
**Como aplicar:** reproduza a regra de dimensionamento do modelo no roteador para que ele leia as dimensões da imagem no cabeçalho, e use um hash de conteúdo como identidade de cache da imagem. Assim o roteador verifica o cache antes de codificar qualquer coisa.

### Falhe rápido com conhecimento desatualizado, depois tente de novo com estado mais recente
**O modelo:** um índice distribuído é apenas eventualmente consistente, então algumas previsões estarão erradas. O objetivo do design é tornar a previsão errada barata de detectar e segura para repetir.
**Como aplicar:** quando um pod de prefill encontrar um embedding ausente, ele falha imediatamente e o balanceador de carga tenta de novo com uma visão mais nova do cache. Aplique o mesmo padrão a qualquer índice de cache do qual decisões de roteamento dependam.

## 🔑 Principais conclusões
- Com o worker de tokenização único padrão, uma requisição grande atrasa todas as que vêm depois, e as GPUs ficam ociosas enquanto a CPU alcança.
- A grade de imagem do DeepSeek depende só das dimensões, então o balanceador de carga pode tokenizar uma requisição e verificar o cache antes de chamar o encoder.
- O roteamento exato no nível de token elevou a taxa de cache hit na GPU de 58.2% para 87.3% no teste QuALITY com 48 requisições concorrentes, e cortou o tempo de fila do motor em 84.3%.
- Os encoders em GPUs separadas deram 4.2x a throughput de requisições da linha de base PD com 32 requisições concorrentes, e codificaram 81% menos imagens (278 em vez de 1,485).
- Em produção, a TEPD reduziu o p95 de TTFT em 51.9%, de 10.31 segundos para 4.96 segundos, e elevou a throughput de prompt em 24.2%, embora as janelas de tráfego tenham sido diferentes.
- Um índice de cache eventualmente consistente é aceitável quando previsões erradas falham rápido e a requisição pode ser repetida com um estado mais recente.
- Recursos compartilhados como o buffer de transferência do encoder precisam de regras explícitas de liberação, já que um vazamento em requisições expiradas poderia impedir uma GPU de aceitar novas requisições de imagem.

## 🏛️ Para o Kenji
Esta é uma interpretação, não uma afirmação dos autores. O caso mostra um caminho de requisição decomposto pelo gargalo de cada recurso, um padrão que se aplica quando uma plataforma de GPU ou de model serving compartilhada esconde vários custos atrás de um único número de latência. A passagem de estimativas aproximadas para sinais exatos e baratos de calcular na camada de roteamento também vale ser adotada em qualquer sistema em que decisões de alocação dependam de estado. A pergunta que isso levanta para o seu trabalho: quais etapas dos pipelines de serving ou de dados do seu time estão acopladas da mesma forma, e que métrica mostraria esse acoplamento antes de você separá-las?

## 📚 Plano de leitura
### A partir do artigo
- [Efficiently serve frontier LLMs with Workers AI](https://blog.cloudflare.com/workers-ai-large-models/) — o post anterior sobre serving de modelos grandes, que esta arquitetura estende.
- [High-performance LLMs: prefill-decode disaggregation](https://blog.cloudflare.com/high-performance-llms/#prefill-decode-pd-disaggregation) — o design de dois pools sobre o qual a TEPD se constrói.
- [vLLM PR 62802](https://github.com/vllm-project/vllm/pull/62802) — requisições de imagem somente com metadados, das quais o serviço de tokenização depende.
- [DeepInfer data-parallel load balancing](https://github.com/deepseek-ai/deepinfer/blob/a679bb86ce36e883a98a97733492b686e5b9a08e/doc/inference_deployment_qa.md#data-parallel-load-balancing) — as ideias de balanceamento de carga por trás da estimativa de tempo de prefill.
- [vLLM PR 72012](https://github.com/vllm-project/vllm/pull/72012) — a correção upstream para o vazamento do buffer de transferência do encoder.
- [Experimente no Workers AI](https://developers.cloudflare.com/workers-ai/models/deepseek-v4.1-flash-1214/) — o endpoint hospedado do DeepSeek-V4.1-Flash-1214 que roda a TEPD no vLLM.
### Para aprofundar
- Entrypoint `launch render` do vLLM — como o template de chat e a tokenização podem rodar sem carregar os pesos.
- Cache KV distribuído do Mooncake — o armazenamento compartilhado L3 e seu modelo de transferência RDMA.
- Conectores de Encoder Cache do vLLM — como as saídas do encoder chegam diretamente à memória de uma GPU de prefill.
- Índices eventualmente consistentes construídos a partir de streams de eventos — como o KV Lookup acompanha o estado do cache.
- Desagregação prefill-decode em geral — o contexto para dividir um pipeline de inferência em pools.

## 🔗 Conceitos
- [Desagregação prefill-decode](/pt-br/concepts/ai-ml/prefill-decode-disaggregation.md)
- [KV cache](/pt-br/concepts/ai-ml/kv-cache.md)
- [Model serving](/pt-br/concepts/ai-ml/model-serving.md)
- [Tokenização](/pt-br/concepts/ai-ml/tokenization.md)
- [Cache (caching)](/pt-br/concepts/backend-systems/caching.md)
- [Balanceamento de carga e contrapressão (backpressure)](/pt-br/concepts/backend-systems/load-balancing-backpressure.md)
- [Modelos de consistência](/pt-br/concepts/backend-systems/consistency-models.md)
- [Modelo de pesos abertos](/pt-br/concepts/ai-ml/open-weight-model.md)
- [Roteamento ciente do KV cache](/pt-br/concepts/ai-ml/kv-cache-aware-routing.md)
