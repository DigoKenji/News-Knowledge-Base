---
type: Narration
title: Corrigindo o kernel do Linux para inicialização do cache de build 99% mais rápida
description: Episódio de áudio (cerca de 7 minutos) sobre a nota "Corrigindo o kernel do Linux para inicialização do cache de build 99% mais rápida".
narrates: /notes/cloud-infra/2026-12-18-patching-the-linux-kernel-for-99-faster-build-cache-initiali.md
lang: pt-br
order: 2
est_minutes: 7
style: dialogue
translation_of: /audio/cloud-infra/2026-12-18-patching-the-linux-kernel-for-99-faster-build-cache-initiali.md
---
A: {Upbeat, curious, leaning in} A história de hoje parece um patch de kernel de nicho, mas todo arquiteto deveria ouvir. As restaurações do cache de build da Vercel foram de milissegundos para segundos depois de um upgrade de rotina do kernel Linux. <short pause> Por que devemos nos importar?

B: {Calm, confident explanation with natural pauses} Porque o sistema operacional por baixo da sua plataforma faz parte do contrato de performance dela. Ninguém mexeu no código da aplicação, e mesmo assim os tempos de build pioraram.

A: {Thoughtful} Então o kernel importa mesmo quando a aplicação não muda.

B: {Calm} Exato. O texto é "Patching the Linux kernel for 99% faster build cache initialization", publicado no blog da Vercel por Janos Szathmary e Eric Dodds.

A: {Curious} Me dá a grande ideia em palavras simples.

B: {Calm, confident explanation with natural pauses} Uma lentidão de dois segundos na montagem do cache de build veio de uma mudança no kernel que forçava escritas em disco desnecessárias. <short pause> Um patch estreito restaura o comportamento anterior, e ele foi para o upstream. |Isso.| Correção pequena, diagnóstico difícil.

A: {Relaxed} É essa parte que eu quero destrinchar. Começa pelo cenário. O que é um build cache?

B: {Calm} Ele guarda os resultados de builds anteriores, para que um build posterior possa restaurá-los em vez de recalculá-los. Na Vercel, essa restauração roda cedo, antes da instalação das dependências. Então a velocidade dela soma direto na espera antes de o seu código começar a buildar. <short pause> É fácil de passar despercebido, porque parece trabalho de setup normal.

A: {Curious, leaning in} Como eles acharam isso?

B: {Calm, confident explanation with natural pauses} Mediram o pipeline inteiro. Um parêntese rápido: um build pipeline é só a sequência de etapas que transforma um commit enviado num deploy ao vivo. Cada push roda seis etapas, desde iniciar uma máquina isolada até fazer o deploy da saída. <short pause> Buscar o código-fonte ficou bem mais rápido, o que fez as outras etapas se destacarem. A restauração do cache, a etapa três, levou mais de dois segundos em cada build.

A: {Puzzled} Espera, então a etapa mais rápida expôs a lenta?

B: {Calm} |Uhum.| Isso. Medir etapa por etapa transformou "builds estão lentos" num alvo específico.

A: {Curious} Por que o cache usa uma imagem SquashFS em vez de um arquivo comprimido?

B: {Calm, confident explanation with natural pauses} SquashFS é um sistema de arquivos comprimido e somente leitura, empacotado em um único arquivo. Você não precisa descompactá-lo antes, então montar leva milissegundos. <short pause> Descompactar um cache de até cinco gigabytes custaria segundos em cada build.

A: {Skeptical} Eles fizeram benchmark de um projeto só?

B: {Calm} No começo, sim, sempre o mesmo projeto. Depois amostraram builds reais de produção. A maioria das montagens foi instantânea, mas uma parcela considerável levou um segundo ou mais. <short pause> Dois padrões se destacaram. O tempo de montagem cresceu com o tamanho da imagem, e só era lento logo depois do download.

A: {Curious} Então qual era a causa?

B: {Calm, confident explanation with natural pauses} O Linux mantém os dados de arquivos na memória, no page cache, e os escreve no disco mais tarde. Dados que ainda não foram para o disco são chamados de "dirty". Uma imagem recém-baixada é majoritariamente dirty, o que combina com a pista do momento. <short pause> Uma prova de conceito fez o flush da imagem durante o download, e o tempo de montagem caiu de 2,58 segundos para 4 milissegundos.

A: {Puzzled} Mas SquashFS é somente leitura. Por que uma montagem esperaria por escritas?

B: {Calm} Boa pergunta. Verificar os upgrades de kernel respondeu. O kernel convidado das máquinas de build passou do Linux 6.12 para o 6.18. Um parêntese rápido: um kernel convidado é o núcleo do sistema operacional dentro de uma máquina virtual, a VM, que divide um host físico com outras VMs.

A: {Surprised} Ah, então um upgrade de rotina causou isso.

B: {Calm} |É.| Isso. Agora, o que é um loop device? Ele permite que o Linux trate um arquivo comum como um disco, para que o sistema de arquivos dentro dele possa ser montado e lido imediatamente.

A: {Curious} E o direct I/O? Esse é o outro modo da nota.

B: {Calm, confident explanation with natural pauses} I/O quer dizer entrada e saída. Por padrão, um loop device lê pelo page cache, então enxerga dados dirty. O direct I/O pula o cache e lê direto do disco, então precisa esperar que os dados dirty sejam escritos antes. <short pause> As máquinas de build usavam o padrão, então nunca precisaram dessa espera.

A: {Half laughing, exasperated} Então a mudança fez cada attach esperar, sem motivo nenhum.

B: {Calm} Isso. Antes do Linux 6.15, o flush acontecia só para direct I/O. A partir da 6.15, roda em todo attach. As máquinas de build são descartadas após cada build, então gravar esses dados no disco não trazia ganho nenhum.

A: {Curious} Por que o kernel faria isso, afinal?

B: {Calm, confident explanation with natural pauses} Havia um motivo real. O verificador de locks do kernel sinalizou um possível deadlock quando o arquivo por trás de um loop device era trocado. <short pause> Fazer o flush antes de pausar fechou esse ciclo, mas o flush virou incondicional. Essa é a lição: uma correção de segurança pode espalhar seu custo para casos que nunca precisaram dele.

A: {Thoughtful} Onde isso aparece num sistema que um arquiteto projeta?

B: {Calm} Em qualquer lugar em que uma camada de plataforma fica sob o seu app. Caching, containers e máquinas virtuais dependem de camadas inferiores que podem mudar sem nenhuma alteração na aplicação. <short pause> O exemplo da nota é um patch de rotina que mexeu na latência de cauda.

A: {Serious} Certo, o que devemos observar?

B: {Calm, confident explanation with natural pauses} Duas coisas. Primeiro, delimite a correção. Limite o novo requisito aos chamadores que precisam dele. Segundo, meça a cauda, não só a média. |Hmm.| O ganho no P99, o 99º percentil, foi de catorze segundos. A média do ganho foi 2,3.

A: {Upbeat} Ah, então os builds mais lentos tiveram a maior vitória.

B: {Calm} Sim, e esse é o grupo que os usuários mais sentem.

A: {Curious} O que aconteceu depois da correção?

B: {Calm, confident explanation with natural pauses} Implantaram em 3 de dezembro. A inicialização do build ficou 2,3 segundos mais rápida em média. Num sandbox, um arquivo de 512 mebibytes foi anexado em menos de 0,1 segundo, contra cerca de 3,5 antes. <short pause> A correção foi aplicada à block tree em 9 de dezembro, enfileirada para o Linux 7.5 e marcada para backport no stable.

A: {Calm, reflective} <long pause> Vamos recapitular. Um upgrade de kernel de rotina deixou as montagens de cache mais lentas. A causa foi um flush pelo qual todo attach agora espera, e a correção estreita restaura o comportamento anterior. Camadas de plataforma fazem parte do seu contrato de performance.

B: {Calm} |Isso.| E essa é a conclusão.

A: {Thoughtful} Duas perguntas para pensar. <short pause> Quais upgrades de plataforma no seu sistema poderiam mexer na latência de cauda, e você perceberia antes do rollout? E quando uma correção de segurança adiciona custo, como você limitaria isso aos caminhos que precisam dele?
