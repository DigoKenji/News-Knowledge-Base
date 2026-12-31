---
type: Narration
title: "Desconstruindo o Lakebase"
description: "Episódio em áudio (cerca de 8 minutos) sobre a nota 'Deconstructing Lakebase'."
narrates: /notes/data/2026-12-31-deconstructing-lakebase.md
lang: pt-br
order: 3
est_minutes: 8
style: dialogue
notion_url: https://app.notion.com/p/447baf74172d8184aae9f55f24b7fa64
translation_of: /audio/data/2026-12-31-deconstructing-lakebase.md
---
A: {Upbeat, curious, leaning in} O destaque de hoje é "Deconstructing Lakebase", do David Wein na Databricks, adaptado de uma palestra de 2026 numa conferência de Postgres. Por que um arquiteto deveria se importar? Porque o texto defende que dá pra reconstruir um banco de dados em cima de um armazenamento compartilhado e conseguir coisas que normalmente são consideradas impossíveis.

B: {Calm, confident} Isso. O Lakebase é Postgres serverless, ou seja, você não gerencia servidores, e o armazenamento dele fica no data lake, e não num disco preso a uma única máquina. <short pause> Essa mudança já abre caminho pro resto.

A: {Surprised, half laughing} Postgres serverless morando no lake? Isso parece lento.

B: {Reassuring, steady} O texto diz o contrário. Novas instâncias são provisionadas em menos de um segundo, e o branching é instantâneo, sem copiar dado nenhum. |Uhum.|

A: {Thoughtful, slowing down} Então qual é a tese, em palavras simples?

B: {Calm, explaining} Separa o compute do Postgres do storage dele, e dá pra provisionar, criar branches e fazer autoscaling rápido. Aí os motores de lakehouse conseguem ler os dados do Postgres ao vivo, no lugar, sem nenhum extract, transform, load, ETL, pipeline no meio.

A: {Dry, checking} Então o banco deixa de ser um servidor fixo que os pipelines ficam alimentando. Entendi.

B: {Calm, explaining} Exato. Servidores tradicionais têm o compute e o disco local juntos. O Lakebase separa os dois, e uma camada de storage multi-tenant cuida do write-ahead log e constrói as páginas.

A: {Interrupting, curious} Antes, um parêntese: o que é write-ahead log?

B: {Patient, clear} Um registro append-only de cada mudança, escrito antes de o dado em si mudar. <short pause> Depois de uma queda, você reconstrói o estado reexecutando esse registro.

A: {Curious} Então, pra onde vai esse log?

B: {Calm} Pros Safekeepers, espalhados por três availability zones, que são domínios de falha fisicamente separados dentro de uma mesma região da nuvem. |Uhum.| Os Pageservers reexecutam esse log durável e transformam em páginas, que guardam como arquivos imutáveis no object storage, tipo o Amazon S3.

A: {Pushing back} Espera, o dado commitado fica no log, e as páginas ficam no S3?

B: {Calm} Isso. As transações ficam duráveis na camada dos Safekeepers, e as páginas ficam duráveis no object storage. Converter as linhas pra um formato colunar aberto no bucket é só um item do roadmap.

A: {Curious, leaning in} E as read replicas? Normalmente isso quer dizer copiar o banco inteiro.

B: {Explaining} O texto chama isso de anti-pattern. Aqui, um leitor se conecta ao storage compartilhado, então adicionar um leitor adiciona compute, não dado. <short pause> Os leitores atualizam só as páginas que já estão em cache, e cada um mantém um snapshot consistente de um ponto no tempo.

A: {Surprised, half laughing} Registros que não estão no cache simplesmente são descartados? <chuckles> Que ousado.

B: {Calm} O texto descreve esse comportamento sem se demorar nele.

A: {Curious} Me explica um commit, passo a passo.

B: {Calm} Um cliente altera uma linha e manda um COMMIT. O Postgres grava os registros de log correspondentes, transmitidos em paralelo para três Safekeepers. Assim que dois confirmam as gravações duráveis, a transação está commitada. <short pause> O terceiro alcança depois.

A: {Interrupting} Então o commit nunca espera pelo object storage?

B: {Emphatic} Isso. Ele espera um quórum de dois em três, não o S3. Esse é o ponto-chave.

A: {Skeptical} Então por que o texto alerta sobre benchmarks contra NVMe local, uma interface de drive de estado sólido rápida?

B: {Explaining} O NVMe local é rápido, mas a durabilidade dele fica num único nó. Perdeu esse nó, perdeu tudo que não foi replicado. |Ah.| Pra igualar a proteção contra falha de zona, é preciso replicação síncrona entre zonas, o que coloca de volta a latência entre zonas no caminho do commit. Então compare sistemas no mesmo nível de durabilidade.

A: {Half laughing} Então um nó só contra um serviço multi-zona é comparar banana com maçã. <chuckles>

B: {Dry} Exato. O sistema que parece mais rápido não tem a mesma proteção.

A: {Upbeat, moving on} Parte dois: shared buffers dinâmicos. Autoscaling parece simples, mais CPU e RAM. Qual é a pegadinha?

B: {Calm} RAM extra não dá ao Postgres um cache maior. Os shared buffers são dimensionados no boot. <short pause> Então os buffers precisam ser redimensionados online, senão o scale-up vai pro lixo.

A: {Curious} Redimensionar memória com queries rodando ao vivo parece perigoso.

B: {Explaining} Diminuir é a direção difícil. Um parêntese rápido: um pin marca uma página que um backend está usando agora, então ela não pode ser removida. O Postgres remove as páginas sem pin, espera os pins liberarem, e só então libera a memória. |Certo.|

A: {Curious} E a tabela de lookup que mapeia páginas pra buffers?

B: {Calm} É uma hash table de uso geral, difícil de encolher. A Databricks criou o DynaTable, que alinha cada slot do hash com o índice do seu buffer, então encolher significa só diminuir um limite. Os microbenchmarks deles mostram inserts cerca de duas vezes e meia mais rápidos, e deletes cerca de seis vezes mais rápidos.

A: {Dry} Microbenchmarks, né. E em cargas reais?

B: {Calm} A Databricks diz que o efeito varia. Num teste que cresceu de quatro pra sessenta e quatro gigabytes e depois voltou, a throughput caiu pra uns noventa e quatro por cento da baseline durante o crescimento, e a redução não mostrou degradação clara. Os patches estão propostos, não mergeados.

A: {Upbeat} Parte três: Lake Transactional/Analytical Processing, LTAP. Qual é a ideia central?

B: {Calm} As páginas ficam no object storage compartilhado, então o Postgres ao vivo e o compute do lakehouse acessam os mesmos dados. Nada é empurrado por pipelines de ingestão.

A: {Curious, leaning in} Como os times carregam dados do lake no Postgres hoje?

B: {Explaining} Normalmente o Spark roda COPY em paralelo direto no primário ao vivo. Isso compete com o tráfego de produção, então as cargas esperam as janelas fora de pico.

A: {Pushing} Então qual é a virada?

B: {Explaining} O Spark monta as páginas do Postgres por conta própria e grava os arquivos no object storage. Aí o Lakebase registra esses arquivos e troca os dados da tabela ao vivo de forma atômica, com attach e detach partition. O primário só publica o estado.

A: {Surprised} Um terabyte em quatro minutos, em vez de oito horas?

B: {Emphatic} Esse é o benchmark interno. Uma carga de bilhão de linhas de um cliente de produção caiu de mais de oito horas pra dez minutos, sem nenhum impacto no Postgres ao vivo.

A: {Curious} E o contrário: a analytics consegue ler páginas ao vivo?

B: {Explaining} O Lakehouse//RT, o engine de data warehouse em tempo real da Databricks, lê as páginas do Postgres no lugar. Normalmente você precisaria de change data capture, CDC, que transmite as mudanças commitadas como eventos, adicionando lag.

A: {Skeptical} Ler páginas ao vivo poderia devolver linhas não commitadas, não?

B: {Calm} Por isso o multi-version concurrency control, MVCC, importa. Um parêntese: ele mantém várias versões de cada linha, e cada leitor enxerga só as que estão visíveis pro seu snapshot. <short pause> O engine faz um handshake de metadados e depois aplica as regras completas de visibilidade do Postgres.

A: {Thoughtful} Então sem pipeline de sincronização, e os resultados continuam consistentes.

B: {Calm} No TPC-H, um benchmark padrão de analytics, as páginas do Postgres ao vivo levaram cerca de três vírgula três vezes o tempo de query das tabelas Delta Lake nativas. O Postgres puro ficou uns trinta e três vezes mais lento. |Certo.| Esses são os números da Databricks, numa carga só.

A: {Curious, leaning in} Onde isso aparece num sistema que você projetaria?

B: {Explaining} Em qualquer lugar onde você rodaria um sync noturno ou um serving store separado. Os exemplos do texto: um subconjunto da camada gold carregado pra lookups em milissegundos, e branches efêmeros pra desenvolvimento ou migrações de schema.

A: {Serious, slowing down} Cuidado. Quais erros o texto aponta?

B: {Calm} Escalar o host sem o cache, então a RAM extra fica ociosa. Comparar latência com durabilidade desigual. E fazer bulk load pelo primário ao vivo.

A: {Curious} E espelhar dados operacionais no warehouse?

B: {Explaining} Esse é outro. Cria uma segunda cópia e lag de replicação. O texto oferece ler as páginas compartilhadas no lugar como alternativa ao CDC, não como regra universal.

A: {Warm, summarizing} <long pause> Rapidinho, o resumo. Separar compute de storage dá ao Lakebase provisionamento rápido, branches instantâneos e scale to zero. Os shared buffers dinâmicos tornam o compute elástico, e o LTAP tira os pipelines entre o lake e os dados ao vivo. O resultado é um banco operacional que você consegue escalar e analisar sem copiar.

A: {Encouraging, slowing down} Duas perguntas pra pensar. Por que um commit espera dois de três Safekeepers, e não o object storage? E por que a redução espera pelos pins, e o que o DynaTable muda nisso?
