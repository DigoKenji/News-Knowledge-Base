---
type: Article Summary
title: Corrigindo o kernel Linux para inicializar o cache de build 99% mais rápido
description: Uma atualização rotineira do kernel Linux deixou mais lentas as montagens do cache de build da Vercel, e uma correção pontual no flush restaurou a velocidade e foi enviada para o upstream.
resource: https://vercel.com/blog/patching-the-linux-kernel-for-99-faster-build-cache-initialization
tags:
- cloud-infra
- performance-regression
- latency-throughput
- caching
- virtualization-containers
- observability
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-18T06:47:00-03:00'
sources:
- resource: https://vercel.com/blog/patching-the-linux-kernel-for-99-faster-build-cache-initialization
  title: Patching the Linux kernel for 99% faster build cache initialization
  author: Janos Szathmary, Eric Dodds
status: stable
source_url: https://vercel.com/blog/patching-the-linux-kernel-for-99-faster-build-cache-initialization
source: Vercel
source_type: blog
published: '2026-12-16'
domain: cloud-infra
concepts:
- performance-regression
- latency-throughput
- caching
- virtualization-containers
- observability
selected_by: theme
content: open
complete: 'yes'
lang: pt-br
translation_of: /notes/cloud-infra/2026-12-18-patching-the-linux-kernel-for-99-faster-build-cache-initiali.md
notion_url: https://app.notion.com/p/43abaf74172d8154ba8ee46c508faff8
---

## 🎯 Tese central
Uma lentidão de 2 segundos nas montagens do cache de build veio de uma mudança no kernel Linux que forçava flushes de disco desnecessários. Um patch pontual, que restaura o comportamento anterior, corrigiu o problema e foi aplicado no upstream.

## 🧭 Por que o autor escreveu
A Vercel passou 18 meses reduzindo o tempo de build e de deploy. Depois de uma atualização rotineira do kernel, as restaurações do cache de build passaram a levar segundos em vez de milissegundos. O artigo acompanha a investigação, do sintoma ao commit no kernel e ao patch no upstream. Se a tese se sustentar, quem roda um kernel que inclui a correção terá o mesmo ganho de velocidade ao anexar arquivos recém-escritos.

## Abertura: a meta de velocidade e a regressão
A Vercel diz estar "obcecada por velocidade", e os deploys de artefatos feitos pelo Vercel CLI são medidos em milissegundos. O argumento é que, quanto mais rápido o código vira uma URL no ar, mais rápido você e seus agentes conseguem verificá-lo e publicá-lo. Nos últimos 18 meses, a equipe reduziu em 45% o tempo de inicialização do build e em 75% a espera de I/O para escrita de arquivos. Mais 30% vieram da divisão do cache de build em partes, baixadas em paralelo, e os deploys ficaram até 7 segundos mais rápidos ao tirar trabalho do caminho crítico. A vitória mais recente veio de uma regressão no kernel Linux: uma atualização rotineira do kernel, aplicada para manter a infraestrutura de VMs segura, fez as restaurações do cache de build levarem segundos em vez de milissegundos.

### Restauração do cache de build
Um cache de build armazena os resultados de builds anteriores, para que um build posterior possa restaurá-los em vez de recalculá-los. Na Vercel, a restauração acontece no início de cada build, antes da instalação das dependências e da execução do build. Por isso, a velocidade dela soma diretamente ao tempo antes de o código do usuário começar a ser construído. Uma restauração lenta é fácil de passar despercebida, porque parece trabalho normal de preparação. O artigo mostra que o problema só ficou visível quando a equipe mediu cada etapa do build.

## Como encontramos a regressão no kernel
O pipeline de build da Vercel executa seis etapas para cada commit enviado: iniciar uma máquina de build isolada, buscar o código-fonte, restaurar o cache de build, instalar as dependências, executar o build e fazer o deploy da saída para uma URL no ar. A busca do código acontece em todo build, e, para um repositório grande, um clone novo pode levar dezenas de segundos. A equipe queria buscar apenas o commit novo, então fez um benchmark da execução completa, do commit até o comando de build. A etapa de código-fonte ficou muito mais rápida, o que destacou as outras etapas nos traces. A etapa 3, a restauração do cache, levava mais de dois segundos em todo build.

### Pipeline de build
O pipeline de build é o conjunto ordenado de estágios que transforma um commit enviado em um deploy no ar. Cada build roda em uma máquina isolada, então o custo de cada estágio é pago de novo a cada build. Os tempos por estágio nos traces mostram onde o tempo vai, e revelam o próximo gargalo assim que você acelera um estágio anterior. Neste caso, a etapa de código-fonte mais rápida expôs a restauração lenta. Medir estágio por estágio transformou um vago "os builds estão lentos" em um alvo específico.

### Imagem SquashFS do cache de build
Uma imagem SquashFS é um sistema de arquivos compactado e somente leitura, empacotado em um único arquivo. Ao contrário de um arquivo tar, ela não precisa ser descompactada antes, então montá-la normalmente leva apenas milissegundos. A Vercel anexa o arquivo de cache como um loop device, monta e lê os arquivos sob demanda. A equipe preferiu montar a descompactar porque um cache de build pode ter até 5 GB compactados, e descompactar custaria segundos em todo build. O artigo também observa que transmitir os arquivos de um tar e descompactá-los durante o download poderia dar desempenho parecido, então até uma montagem que custasse segundos anularia o objetivo.

### Amostragem de builds de produção
O benchmark inicial construía o mesmo projeto repetidamente, então a equipe passou a amostrar um conjunto maior de builds de produção. A maioria das montagens ainda terminava em milissegundos, mas uma parcela relevante levava um segundo ou mais. Dois padrões separavam as restaurações normais das lentas: o tempo de montagem crescia com o tamanho da imagem do cache, e a montagem só era lenta logo depois que o download terminava. Com tempo suficiente, imagens grandes montavam instantaneamente. Juntas, essas pistas apontavam para a forma como o arquivo é gravado em disco, e não para o download nem para o conteúdo do cache.

> ❌ **Anti-pattern — benchmark de um único caso repetido:** Medir construindo o mesmo projeto repetidamente. **Por que as pessoas fazem isso:** É simples de montar e produz números estáveis e comparáveis. **Consequência:** O resultado descreve um projeto em um único estado de cache e deixa de fora com que frequência a lentidão ocorre em produção. **Correção:** Amostrar um conjunto amplo de builds reais de produção para ver a distribuição real, como a Vercel fez.

> 🔎 Contexto adicionado: As linhas "por que as pessoas fazem isso" e "consequência" são a minha leitura do ponto do autor, e não afirmações feitas por ele.

## Buscando a origem do problema
A equipe examinou primeiro o próprio runtime de computação e não conseguiu confirmar uma regressão ali. O próximo suspeito era a camada abaixo do runtime, onde as imagens de cache eram gravadas e montadas dentro do sistema operacional da máquina de build. A hipótese era de que a montagem estava esperando escritas em disco. Uma prova de conceito que fazia flush da imagem para o disco durante o download, e esperava até que os dados sujos fossem limpos, reduziu o tempo de montagem de 2,58 segundos para 4 milissegundos. Isso confirmou que a lentidão vinha de dados sujos esperando na memória. O enigma era que o SquashFS é somente leitura e nada escreve na imagem, então não havia motivo para a montagem esperar. Verificar as atualizações recentes do kernel resolveu o caso: alguns meses antes, o kernel convidado nas VMs de build tinha passado do Linux 6.12 para o 6.18. Os agentes compararam o código do loop device nas duas versões e encontraram o commit que fazia com que anexar um arquivo sempre esperasse seus dados sujos chegarem ao disco. Como as máquinas de build anexam e montam em uma única chamada, a nova exigência aparecia como uma montagem lenta.

### Page cache e dados sujos
O Linux mantém os dados de arquivos na memória, no page cache, e os grava em disco em segundo plano. Dados que ainda não chegaram ao disco são chamados de "dirty" (sujos). Isso permite que um download termine sem esperar pelo disco, e que um leitor use os dados diretamente da memória. A pista de tempo se encaixa nesse modelo. Uma imagem baixada há pouco está majoritariamente suja, enquanto uma imagem baixada alguns minutos antes já foi gravada, e a lentidão desaparece.

## O que mudou no kernel
Um loop device permite que o Linux trate um arquivo comum como se fosse um disco. Depois que a imagem SquashFS é anexada dessa forma, o sistema de arquivos dentro dela pode ser montado e lido imediatamente, sem descompactar nada.

### Loop device
Um loop device expõe um arquivo comum como um block device, para que o kernel possa montar um sistema de arquivos armazenado dentro desse arquivo. A Vercel o usa para ler a imagem de cache compactada sob demanda. Anexar e montar são as etapas de configuração, e o custo dessa configuração é onde a regressão apareceu. O device pode ler seu arquivo de origem em um de dois modos, e a diferença entre eles é o ponto central da regressão.

### Direct I/O versus page cache
Por padrão, um loop device lê pelo page cache, então consegue enxergar dados sujos que ainda não chegaram ao disco. No modo direct I/O, ele ignora o page cache e lê direto do disco. Por isso, o direct I/O precisa esperar que os dados sujos sejam gravados antes de conseguir ler. As máquinas de build da Vercel usam o modo padrão, então nunca precisaram dessa espera.

### Flush na configuração
Um flush grava os dados sujos no disco. Antes do Linux 6.15, o driver de loop fazia flush na configuração apenas quando o device ia usar direct I/O. A partir da 6.15, ele faz flush toda vez que um arquivo é anexado, em qualquer modo. Assim, todo build da Vercel esperava sua imagem de cache chegar ao disco antes de montá-la, mesmo que nada precisasse desses dados no disco. O artigo acrescenta que as máquinas de build são descartadas após cada build, então gravar os dados no disco não traz benefício algum.

### Correção de deadlock por trás da mudança
A mudança foi feita por um motivo real. O verificador de locks do kernel reportou um possível deadlock quando o arquivo por trás de um loop device era trocado. Para trocar, o kernel pausa o device e faz flush do novo arquivo, mas esse flush precisava de um lock, e um sistema de arquivos podia segurar esse lock enquanto esperava enviar dados ao device pausado. O device precisava que o flush terminasse para poder retomar, o que fechava um ciclo. Fazer o flush antes de pausar remove o ciclo. O custo é que o flush passou a ser incondicional, então rodava nos dois modos. Um comentário no código, "We might switch to direct I/O mode" (podemos mudar para o modo direct I/O), mostra que a escolha foi deliberada, mas não levou em conta os devices no modo padrão, que nunca precisavam do flush.

> ❌ **Anti-pattern — tornar incondicional uma correção de segurança:** Aplicar um flush em todos os casos para fechar um caminho de deadlock, inclusive nos casos que nunca chegam a esse caminho. **Por que as pessoas fazem isso:** É a forma mais simples de garantir a ordem para todos os chamadores. **Consequência:** Loop devices no modo padrão, que nunca precisavam do flush, pagam por ele em todo anexo, e imagens grandes e recém-baixadas montam devagar. **Correção:** Limitar a nova exigência aos chamadores que precisam dela, como o patch da Vercel faz no caminho de configuração.

> 🔎 Contexto adicionado: A linha "correção" descreve o que o patch do artigo faz; ela não é apresentada pelo autor como uma regra geral.

## Aplicando o patch no kernel
A correção restaura a condição anterior ao 6.15: o driver de loop faz flush na configuração apenas quando o device vai usar o modo direct I/O. O patch tocou um único arquivo, adicionando sete linhas e removendo cinco. Loop devices que passam a usar direct I/O depois da configuração continuam recebendo flush, porque essa troca executa um flush próprio. O deadlock original não pode voltar, porque, na configuração, o device não está pausado, então o flush não tem nada para esperar.

### Flush de configuração direcionado
O flush de configuração agora é condicionado ao modo que o device vai usar. Devices no modo padrão pulam a espera, e devices que precisam de direct I/O mantêm a ordem que exigem. A troca de modo após a configuração é coberta pelo próprio flush, então nenhum caminho perde proteção. Esta é a mesma ideia de escopo da correção original, aplicada ao caso que precisa dela.

### Reprodução em sandbox
Para testar o patch, a equipe usou IA para montar uma VM de sandbox com um disco limitado em throughput e um arquivo recém-escrito, recriando as condições que causaram a lentidão. Com a correção, um arquivo de 512 MiB recém-escrito foi anexado a um loop device em menos de 0,1 segundo, ante cerca de 3,5 segundos antes. A suíte de testes da camada de block, o blktests, deu os mesmos resultados de antes do patch.

A equipe incluiu o patch no próprio build do kernel e o implantou nas máquinas de build em 3 de dezembro. A inicialização do build agora é 2,3 segundos mais rápida em média, 6,5 segundos mais rápida no P90 e 14 segundos mais rápida no P99. Para um pequeno backend em Python, a montagem do cache foi de 1,3 segundo para 3 milissegundos. Para um dos maiores sites de documentação em Next.js, foi de 8,6 segundos para 8 milissegundos.

> 🔎 Contexto adicionado: P99 é o percentil 99, o tempo que 99 de cada 100 builds conseguem superar. Um ganho de 14 segundos no P99 afeta, portanto, sobretudo os builds mais lentos.

## Enviando a correção para o upstream
A equipe enviou o patch aos mantenedores da camada de block do Linux logo depois de encontrar a causa raiz. Christoph Hellwig, que também revisara o commit original, revisou a correção em 30 de novembro. Jens Axboe a aplicou na árvore de block em 9 de dezembro, em fila para o Linux 7.5. Quando ela entrar, quem roda um kernel com a correção e anexa um arquivo recém-escrito terá o mesmo ganho de velocidade. O artigo termina com um convite para conversar com a equipe sobre contratações.

### Revisão no upstream
Mudanças no kernel vão para os mantenedores do subsistema afetado, aqui a camada de block. O revisor da mudança original também revisou a correção, o que é útil porque ele sabe por que o flush foi adicionado em primeiro lugar. A correção precisava atender tanto à preocupação com deadlock quanto à regressão de desempenho, então a revisão cobriu os dois pontos.

### Marcação para backport
A correção está marcada para backport em kernels stable, o que pede que ela seja levada também para os branches stable mantidos, além da próxima versão mainline.

> 🔎 Contexto adicionado: O backport é útil porque equipes que rodam kernels stable mais antigos podem receber a correção sem migrar para a próxima versão principal do kernel.

## 🧠 Modelos mentais
### Duas pistas para estreitar a camada
**O modelo:** Quando um sintoma cresce com uma variável (o tamanho da imagem) e diminui com o tempo desde um evento (o download), a causa costuma ser um estado compartilhado do qual ambos dependem, aqui os dados sujos esperando na memória.
**Como aplicar:** Plote o sintoma contra o tamanho e o tempo desde o evento antes de escolher uma camada para investigar, para que a busca se restrinja à camada que guarda esse estado.

### Provar a causa de forma barata
**O modelo:** Um experimento curto que força a condição suspeita a se limpar pode confirmar uma causa antes de a causa raiz ser totalmente entendida.
**Como aplicar:** Construa uma prova de conceito que remova a condição suspeita, como fazer flush durante o download, e verifique se o sintoma desaparece. Aqui, o tempo de montagem caiu de 2,58 segundos para 4 milissegundos.

### Restringir a correção ao caso que precisa dela
**O modelo:** Uma correção que fecha um caminho de risco pode impor custo a todos os caminhos, então o novo comportamento deve ser limitado aos casos em que o risco existe.
**Como aplicar:** Identifique quais chamadores podem chegar ao risco original, como devices pausados durante a troca de arquivo, e condicione o novo trabalho a essa situação, como faz o flush apenas na configuração.

## 🔑 Principais conclusões
- Montagens que cresciam com o tamanho da imagem e eram lentas apenas logo após o download apontavam para dados sujos esperando na memória.
- O Linux 6.15 fez o driver de loop dar flush a cada anexo, então devices no modo padrão esperavam o disco sem nenhum benefício.
- O kernel convidado das VMs de build passou do Linux 6.12 para o 6.18, o que trouxe a mudança e transformou uma atualização rotineira em uma montagem lenta.
- Uma prova de conceito que fazia flush durante o download reduziu o tempo de montagem de 2,58 segundos para 4 milissegundos, confirmando a causa.
- Um patch de sete linhas, em um único arquivo, que faz flush na configuração apenas para direct I/O, reduziu um anexo de 512 MiB de cerca de 3,5 segundos para menos de 0,1 segundo.
- Após a implantação em 3 de dezembro, a inicialização do build ficou 2,3 segundos mais rápida em média e 14 segundos mais rápida no P99.
- A correção foi aplicada na árvore de block em 9 de dezembro, em fila para o Linux 7.5, e marcada para backport em stable.

## 🏛️ Para o Kenji
Esta é a sua interpretação, não a do autor. Para um arquiteto, o caso mostra que as versões do SO e do kernel fazem parte do contrato de desempenho de uma plataforma, e que uma atualização de patch rotineira pode mudar a latência de cauda sem que ninguém altere o código da aplicação. A pergunta que fica: quais atualizações da camada de plataforma a sua equipe mede contra o P99 antes da implantação, e quem é responsável por essa verificação?

## 📚 Plano de leitura
### Do artigo
- Nenhum link é citado no artigo.
### Para ir além
- Código-fonte do driver de loop do Linux e sua lógica de configuração e flush: para ver de perto a mudança da 6.15 e o ramo de direct I/O.
- Page cache do Linux e writeback de páginas sujas: para entender quando os dados gravados realmente chegam ao disco.
- blktests, a suíte de testes da camada de block do Linux: para ver como as mudanças no block do kernel são validadas.

## 🔗 Conceitos
- [Regressão de desempenho](/pt-br/concepts/software-engineering/performance-regression.md)
- [Latência, throughput e latência de cauda](/pt-br/concepts/backend-systems/latency-throughput.md)
- [Caching](/pt-br/concepts/backend-systems/caching.md)
- [Virtualização e containers](/pt-br/concepts/cloud-infra/virtualization-containers.md)
- [Observabilidade (logs, métricas, traces)](/pt-br/concepts/cloud-infra/observability.md)
