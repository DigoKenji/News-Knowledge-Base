---
type: Article Summary
title: Cópia em streaming em escala de petabytes do Amazon S3 para Hugging Face Buckets
description: Copiar dados do S3 em escala de petabytes funciona melhor com muitos jobs copiadores paralelos na nuvem, limitados pelos bytes e pelo registro de arquivos.
resource: https://huggingface.co/blog/hf-s3ream
tags:
- data
- content-addressed-storage
- scalability
- adaptive-concurrency-limit
- control-plane
- least-privilege
- idempotency
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-17T06:47:00-03:00'
sources:
- resource: https://huggingface.co/blog/hf-s3ream
  title: Petabyte-scale streaming copy from Amazon S3 to Hugging Face Buckets
  author: Hugging Face
status: stable
source_url: https://huggingface.co/blog/hf-s3ream
source: Hugging Face
source_type: blog
published: '2026-12-11'
domain: data
concepts:
- content-addressed-storage
- scalability
- adaptive-concurrency-limit
- control-plane
- least-privilege
- idempotency
- finops
- fault-tolerance
- latency-throughput
- object-storage
- dry-run
selected_by: theme
content: open
complete: 'yes'
lang: pt-br
translation_of: /notes/data/2026-12-17-petabyte-scale-streaming-copy-from-amazon-s3-to-hugging-face.md
notion_url: https://app.notion.com/p/439baf74172d814b8c1ac00ebf5e43db
---

## 🎯 Tese central
Copiar dados do S3 em escala de petabytes para um Hugging Face Bucket é mais rápido quando muitos jobs copiadores na nuvem, planejados e acompanhados por um único job planejador, substituem a máquina única no meio do caminho. Assim, a cópia fica limitada pelos bytes e arquivos que o armazenamento consegue absorver, e não pela placa de rede de uma só máquina.

## 🧭 Por que o texto foi escrito
Mover dezenas de terabytes por uma máquina que você mantém (um mount, o rclone ou um script) exige escolher essa máquina, deixá-la no ar por horas ou dias, reiniciar a cópia quando algo falha e aceitar que a placa de rede dela limita a velocidade. A pessoa autora defende que, para pastas muito grandes no S3, essa máquina deve ser removida, para que cada copiador tenha seu próprio caminho do S3 até o bucket e mais copiadores movam mais dados ao mesmo tempo. Se isso estiver certo, a pergunta prática passa a ser qual limite interrompe a cópia primeiro.

## Introdução
O hf-s3ream copia dados de um bucket da AWS S3 para um Hugging Face Storage Bucket. Você o inicia a partir de um terminal ou de uma página web, e a cópia em si roda em HF Jobs, cobrado por minuto. Muitos jobs dividem o trabalho, então os dados vão da nuvem para a nuvem e nunca passam pelo seu notebook ou pela sua rede. A ferramenta é voltada para muitos terabytes e centenas de milhares de arquivos, é open source e é a que o texto sugere a parceiros que trazem grandes datasets do S3.

Para usar pelo terminal, instale-a como extensão da CLI `hf` e inicie uma cópia:

```bash
# if you don't have the hf CLI yet (version 2.4 or later):
curl -LsSf https://hf.co/cli/install.sh | bash
# add the hf-s3ream extension
hf extensions install glutamatt/hf-s3ream
# start the copy
hf s3ream s3://my-bucket/my/prefix/ hf://buckets/my-org/my-bucket
```

**O que isso faz:**
- A linha `curl` instala a CLI `hf`; o texto exige a versão 2.4 ou posterior, então pule essa linha se você já tiver uma mais nova.
- `hf extensions install glutamatt/hf-s3ream` adiciona o hf-s3ream como subcomando, então a ferramenta é invocada como `hf s3ream`.
- A origem é um prefixo do S3 terminado em `/`, e o destino é um caminho `hf://buckets/...`; a barra final importa para a política IAM discutida mais adiante.
- A última linha inicia a cópia diretamente, sem nenhuma etapa de configuração separada.

A mesma cópia pode ser iniciada a partir do Space do hf-s3ream, uma página web da Hugging Face que não exige nenhuma instalação e mostra um gráfico ao vivo do progresso e do custo. Fechar o terminal ou a aba do navegador não interrompe a cópia. Você pode acompanhá-la depois com `hf s3ream attach`, ou abrindo o Space no mesmo endereço, que identifica a cópia. Antes de qualquer coisa começar, ambos mostram um plano com tempo e custo estimados. Depois, muitos jobs de cópia rodam em paralelo, e a ferramenta verifica o destino quando eles terminam.

O texto ressalta que o destino é gravado com Xet, que armazena os dados em chunks e envia apenas aqueles que o armazenamento ainda não tem. Assim, uma parte que falhou e foi reiniciada, ou uma segunda execução da cópia, não reenvia dados já armazenados. No maior teste, o hf-s3ream copiou mais de 1,000 TiB em 11.7 milhões de arquivos em menos de 6 horas, por menos de $1 de Jobs por TiB.

### HF Jobs
> 🔎 Contexto adicionado: HF Jobs é o serviço de computação gerenciada da Hugging Face, no qual você envia um programa que roda em uma máquina da nuvem. A cobrança é por minuto de uso da máquina.

No hf-s3ream, o planejador e cada copiador são Jobs, então nenhuma máquina precisa ser provisionada ou acompanhada pelo usuário. Como cada job é cobrado pelos seus minutos, o custo de uma cópia depende de quantos copiadores rodam e por quanto tempo. O plano mostra essa estimativa antes de qualquer coisa começar.

### Armazenamento de chunks Xet
Xet é o sistema de armazenamento do Hub. Ele divide cada arquivo em chunks e armazena cada chunk uma única vez, então envia apenas os chunks que o armazenamento ainda não tem. O mesmo mecanismo explica por que rodar a cópia de novo é barato: os bytes já armazenados não são enviados outra vez.

## Quando usar o hf-s3ream
Suponha que seus dados estejam no S3 e devam acabar em um Hugging Face Bucket. O texto lista três formas comuns de movê-los hoje:

- **Monte o bucket S3 com `mount-s3` e rode `hf sync`.** Este é o ponto de partida usual. Não precisa de disco local e, como os dados passam pelo cliente Xet, só os chunks novos são enviados.
- **Use o rclone com o gateway compatível com S3 do Hub.** Também não precisa de disco local, mas envia cada byte.
- **Rode um script em um job.** Funciona para uma pasta de tamanho moderado, se você não quiser gerenciar uma máquina.

Com um mount ou com o rclone, os dados passam por uma máquina que você mantém. Isso é aceitável para algumas centenas de gigabytes, mas para dezenas de terabytes dá muito trabalho: você precisa escolher a máquina, mantê-la rodando por horas ou dias, acompanhá-la e reiniciar a cópia se algo falhar. A placa de rede dessa máquina também limita a velocidade.

Para uma pasta muito grande no S3, o hf-s3ream elimina a máquina. Cada copiador é um job com seu próprio caminho do S3 até o bucket, então mais copiadores copiam mais dados ao mesmo tempo. Isso escala até aparecer outro limite: um arquivo muito grande, um número muito grande de arquivos pequenos ou o próprio armazenamento. Assim como o `hf sync`, ele grava com Xet, e com `--skip-existing` uma segunda execução pula os arquivos que já estão no bucket com o mesmo tamanho.

> ❌ **Anti-padrão — enviar dezenas de terabytes por uma máquina que você gerencia:** uma sessão de mount ou rclone em um único host que precisa ficar no ar por dias. **Por que as pessoas fazem isso:** é o ponto de partida mais simples e não exige configuração de jobs. **Consequência:** a placa de rede do host limita a vazão, e qualquer falha exige reinício manual. **Correção:** para pastas muito grandes, use o hf-s3ream para que cada copiador seja um job próprio.

**Se o `hf sync` ou o rclone já funcionam para você, mantenha-os.** São mais simples, e o hf-s3ream serve para os casos em que a máquina do meio é o problema.

## Duas formas de iniciar a mesma cópia
A CLI e o Space iniciam os mesmos jobs, com o mesmo plano e a mesma verificação no final. Escolha conforme sua preferência:

| Aspecto | A CLI (terminal) | O Space (navegador) |
|---|---|---|
| Para instalar | a CLI `hf` e uma extensão | nada |
| Credenciais AWS | o seu ambiente ou o seu perfil da AWS CLI (SSO também) | chaves digitadas no Space |
| Para acompanhar a cópia | progresso ao vivo no terminal; `attach` para acompanhar de novo a partir de qualquer terminal | um gráfico ao vivo de todos os jobs, com o custo de cada job; reabra o mesmo endereço |
| Ideal para | scripts e agentes de IA; `status` e `stop` de qualquer lugar | sem configuração; acompanhar uma cópia ao vivo |

Ambas seguem as mesmas três etapas.

1. **O plano.** Um pequeno job de teste, o "dry-run", lista a origem a partir do lado da Hugging Face, o que também verifica se os jobs conseguem lê-la. Ele descobre a região AWS do bucket, conta arquivos e bytes, e propõe o tipo de máquina copiadora, como o trabalho é dividido em partes, quantos copiadores podem rodar ao mesmo tempo, um limite de tempo e o tempo e o custo esperados. Em um bucket muito grande, a listagem dura apenas dois minutos, então o tempo e o custo mostrados são um mínimo. Se o destino não existir, a ferramenta o cria como bucket privado: a CLI faz isso depois que você confirma, e o Space faz isso quando você clica em **Analyze**.
2. **A cópia.** Depois que você confirma, um único job planejador começa e roda a cópia inteira. Você vê bytes e arquivos copiados, o número de copiadores e o custo até o momento. Você pode fechar o terminal ou a aba, e pode interromper a cópia pela CLI, pelo Space ou pela página de Jobs.
3. **A verificação.** Quando todos os copiadores terminam, o planejador lista o destino e compara com o plano: primeiro a quantidade de arquivos e os bytes por parte, depois nomes e tamanhos onde houver diferença. Ele não compara o conteúdo dos arquivos, pois não há checksum. Se faltarem arquivos, o log menciona até dez, com o comando que copia novamente cada parte incompleta.

Sua conta da Hugging Face precisa ter saldo de créditos positivo. Créditos pré-pagos contam, assim como os créditos mensais de um plano PRO, Team ou Enterprise. A maioria das origens públicas não precisa de chave AWS, por exemplo a maioria dos buckets do registro AWS Open Data.

## A CLI do hf-s3ream
`hf s3ream` é uma extensão da linha de comando `hf` e usa seu token de `hf auth login`. Ele pega as credenciais AWS do seu ambiente ou do perfil da AWS CLI (incluindo SSO). Para um bucket público, adicione `--no-sign-request`.

```bash
hf extensions install glutamatt/hf-s3ream
hf s3ream s3://my-bucket/my/prefix/ hf://buckets/my-org/my-bucket/some/path
```

**O que isso faz:**
- A primeira linha instala a extensão, igual à da introdução.
- A segunda linha copia a pasta `my/prefix/` para o caminho `some/path` do bucket.
- Cada arquivo mantém seu caminho abaixo da pasta de origem: `my/prefix/a/b.bin` vira `some/path/a/b.bin` no bucket.

Outras opções que o texto lista:
- `--dry-run` para depois do plano: não copia nem cria nada.
- Durante a cópia, pressione `d` para sair enquanto ela continua. `hf s3ream attach <run>` a acompanha de novo depois, a partir da mesma máquina ou de outra. `status` mostra o progresso e `stop` encerra a cópia, inclusive uma iniciada no navegador.
- Para scripts e agentes: `--json` imprime um evento JSON por linha, `--yes` inicia sem fazer perguntas, `--detach` retorna assim que a cópia começa, e `--max-cost` se recusa a iniciar se o custo ultrapassar seu orçamento.
- `--namespace my-org` executa os jobs em uma organização e os cobra dela.

*Os números de uma cópia de dados públicos da NOAA (30.2 TiB, 756,592 arquivos, 17 min). Os nomes são apenas exemplos.*

## O Space do hf-s3ream
O Space é uma página estática sem servidor próprio, então seu navegador conversa diretamente com a API da Hugging Face. Entre com sua conta Hugging Face, informe origem e destino e, em seguida, as chaves AWS que podem ler a origem. Para uma origem pública, ative **Public bucket**, e o Space não envia chave alguma.

- **Analyze** mostra o plano. Se o bucket existir, também mostra se ele é público ou privado, então verifique isso antes de copiar dados privados.
- **Run copy** inicia o planejador e desenha a cópia inteira em um gráfico ao vivo, com o custo de cada job lido da sua cobrança.
- Ao final, o Space mostra o resultado da verificação e uma linha de total: jobs copiadores, minutos cobrados, custo e custo por TiB copiado.
- **Stop copy** interrompe a cópia enquanto a aba estiver aberta. O endereço então identifica a cópia; reabri-lo mostra a cópia desde o início, mesmo depois de a aba ser fechada. `hf s3ream attach` ou a página de Jobs também funcionam.

*O modo demo do Space, que reproduz uma cópia de 32.9 TiB de dados públicos da NOAA. Seus custos não são reais.*

Para interromper uma cópia de qualquer lugar, cancele o job planejador na página de Jobs. O planejador então cancela seus copiadores, e um copiador também se cancela quando seu planejador terminou. Os arquivos já copiados permanecem no bucket. Para terminar depois, execute de novo com `--skip-existing` (**Skip existing** no Space).

Uma origem que cresce durante a cópia não faz a cópia falhar. O planejador lista a origem uma única vez no início, então os arquivos que chegam depois não são copiados. Eles são contados separadamente no final, e a CLI imprime o comando para copiá-los com `--skip-existing`.

## Um petabyte do S3
Em 10 de dezembro de 2026, a pessoa autora copiou um dos próprios buckets S3, com checkpoints de modelos de treinamentos anteriores, para um Hugging Face Bucket com as configurações padrão. O armazenamento nunca tinha visto esses dados, então cada byte foi enviado.

- 11.7 milhões de arquivos, 1,017 TiB, cerca de 90 MiB por arquivo
- 5 h 40 min do início do planejador até o fim
- 16 a 64 copiadores: cerca de 50 GiB/s em média, 70 GiB/s no pico
- nenhuma faixa falhou: quando um copiador perdeu sua máquina, o planejador o iniciou de novo
- verificado: o bucket tem os mesmos arquivos e bytes da origem

Antes disso, a ferramenta foi testada em quatro pastas de imagens de satélite GOES públicas da NOAA (8 a 33 TiB, arquivos de 40 a 50 MiB). Os gráficos do artigo vêm dessas cópias.

## O que esperar para o seu bucket
*Duas cópias de dados da NOAA que o armazenamento nunca tinha visto (GOES-18, 2023 e 2024), com cada byte enviado e verificado. A velocidade foi medida conforme o número de copiadores crescia: até cerca de 40 copiadores, cada novo copiador acrescenta cerca de 1.1 GiB/s; acima de cerca de 45 copiadores, a velocidade se mantém perto de 43 GiB/s.*

Dois limites determinam o tempo de uma cópia.

### Os bytes
Cada copiador enviou cerca de 1.1 GiB/s nessas cópias. Uma cópia começa com 16 copiadores, acrescenta 4 a cada minuto enquanto a vazão continua crescendo, e para de crescer em 64 ao mesmo tempo.

### Os arquivos
O destino registra cerca de 1,000 arquivos por segundo para cada bucket. Esta é a parte plana do gráfico: 43 GiB/s de arquivos de cerca de 42 MiB equivalem a cerca de 1,000 arquivos por segundo. Com arquivos pequenos, este é o limite mesmo com mais copiadores; 10 milhões de arquivos, por exemplo, levam cerca de três horas.

Na cópia do petabyte, arquivos de cerca de 90 MiB mantiveram a taxa abaixo de 1,000 arquivos por segundo, então a velocidade cresceu com os copiadores até o máximo de 64. O tempo de uma cópia é, em linhas gerais, o maior dos dois tempos, e o dry-run calcula isso para o seu próprio bucket, com um custo estimado. A execução real pode diferir, porque a carga do armazenamento compartilhado varia.

## Como funciona
Um job planejador lista a origem uma única vez e divide a lista em partes de tamanho parecido, chamadas "ranges". Ele inicia um job copiador por range e os acompanha: se um copiador falhar, o planejador o inicia de novo, e no final verifica o resultado.

O planejador nunca toca nos dados. Cada copiador lê seu próprio range do S3 e o grava no bucket. Os dados ficam na memória, e nenhum arquivo é gravado em disco. A página de arquitetura do repositório traz um diagrama dos jobs e de cada etapa.

### Planejador, copiador e range
O planejador é o lado de controle: ele decide a divisão, inicia os jobs, reinicia as falhas e executa a verificação. Os copiadores são o lado dos dados: cada um é dono de um range do início ao fim. Os ranges são a unidade de nova tentativa, então um copiador perdido custa apenas o seu próprio range.

## Quantos copiadores rodam ao mesmo tempo
Poucos copiadores deixam a cópia lenta, mas cada copiador extra custa dinheiro e, passado certo ponto, só aumenta a carga sobre o armazenamento compartilhado. Por isso, o planejador define a quantidade de copiadores enquanto a cópia roda:

- **Cada copiador envia o mais rápido que consegue.** Ele só desacelera quando o armazenamento responde "devagar" (erros 429 e 5xx).
- **O planejador acrescenta copiadores somente enquanto eles ajudam.** Ele mede todos os copiadores a cada dois minutos e acrescenta mais apenas enquanto a cópia fica mais rápida.
- **O planejador acompanha o armazenamento.** Quando mais copiadores deixam de ajudar, ele volta à melhor quantidade medida. Quando o armazenamento passa a responder mais devagar, ele usa menos copiadores.

*Uma cópia de dados da NOAA: 839,981 arquivos, 32.8 TiB. A quantidade de copiadores subiu de 16 para 56, mas a velocidade parou em torno de 40 a 44 GiB/s com cerca de 42 copiadores. O planejador voltou para 42, o melhor número medido, e os últimos copiadores terminaram quando não restava nenhum range.*

### Regra de concorrência adaptativa
Trata-se de uma subida de encosta sobre a vazão medida, com recuo diante de erros do armazenamento. A regra completa e suas razões estão na página de concorrência adaptativa do repositório.

## Suas chaves e tokens
As chaves AWS vão do seu terminal ou navegador para a API da Hugging Face, que as armazena como segredos de job criptografados. O Space não tem servidor, então as chaves não vão para nenhum outro lugar. O planejador repassa as chaves a cada copiador, também como segredos criptografados, então você precisa confiar no código desses jobs. A CLI, o Space e a imagem de contêiner são open source, e cada cópia roda uma versão fixada (`hf s3ream --version` mostra qual).

Dê à cópia a menor chave possível: somente leitura, apenas para a pasta de origem (`s3:ListBucket` e `s3:GetObject`), com validade curta, mas não antes do fim da cópia. Aqui está uma política IAM mínima para a pasta `my/prefix/` do `my-bucket`:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": "s3:ListBucket",
      "Resource": "arn:aws:s3:::my-bucket",
      "Condition": { "StringLike": { "s3:prefix": ["my/prefix/*"] } }
    },
    {
      "Effect": "Allow",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::my-bucket/my/prefix/*"
    }
  ]
}
```

**O que isso faz:**
- `ListBucket` só é permitido para chaves que correspondem a `my/prefix/*`, então a listagem não consegue ler fora da pasta.
- `GetObject` só é permitido em objetos dentro de `my/prefix/`, que é tudo o que a cópia lê.
- As duas instruções estão restritas a um único ARN de bucket, então nenhum outro bucket fica acessível.
- A política funciona bem com a barra final na origem, como explica o próximo parágrafo.

Com esta política, escreva a origem com uma barra final: `s3://my-bucket/my/prefix/`. Sem ela, a listagem pede um prefixo que a política não permite, e a cópia para com `AccessDenied`.

Os jobs também precisam de um token da Hugging Face: seu token de `hf auth login` ou o token do seu login no Space. Ambos podem fazer mais do que a cópia precisa: podem iniciar jobs e criar e gravar repositórios e buckets. O token do Space também pode ler sua cobrança, e permanece nos segredos do job até expirar, 60 horas após o login. O planejador precisa iniciar jobs e gravar, enquanto os copiadores recebem o mesmo token, mas só precisam gravar. Para um token com menos permissões, execute um único programa, com um token que não possa iniciar jobs: `hf s3ream --local` na sua máquina, ou o contêiner em um job.

> ❌ **Anti-padrão — reutilizar uma credencial ampla para a cópia:** o token da Hugging Face ou uma chave AWS de longa duração com mais permissões do que a pasta de origem precisa. **Por que as pessoas fazem isso:** ela já está configurada para outros trabalhos. **Consequência:** cada job copiador tem essas permissões, e os segredos persistem até o token expirar. **Correção:** use uma chave somente leitura restrita à pasta, com validade curta, e um token que não possa iniciar jobs quando você puder rodar com `--local`.

## Limites, e quando usar outra coisa
- **Cópias pequenas.** Para algumas centenas de gigabytes, o `hf sync` com um mount, ou o rclone, é mais simples.
- **O que é copiado.** Apenas nomes e bytes. Versões do S3, metadados, tags e datas originais não são copiados. A ferramenta adiciona e substitui arquivos, mas nunca apaga um arquivo do destino.
- **Alguns nomes de arquivo.** Os buckets não aceitam todos os nomes do S3; nomes com uma parte vazia, como `a//b`, são ignorados e contados no log do planejador. Outros nomes recusados fazem seu range falhar, e o fim da cópia informa isso.
- **Buckets que aceitam apenas uma rede privada (VPC).** Os HF Jobs rodam fora da sua rede AWS, então recebem erros `403` mesmo com chaves válidas. O dry-run mostra isso antes de a cópia começar. Rode `hf s3ream --local` ou o contêiner a partir de uma máquina dentro da rede privada.
- **Uma origem que muda durante a cópia.** O plano não acompanha mudanças feitas após a listagem. A ferramenta serve para migrações, arquivos históricos e origens que só crescem, não para buckets em que os arquivos são sobrescritos.
- **Cópias muito longas.** O planejador tem limite de tempo de no máximo 48 horas, e um login no Space dura 60 horas, então entre pouco antes de clicar em **Run copy**. Um planejador parado não retoma de onde parou; execute de novo com `--skip-existing`.
- **Requester Pays e KMS.** Buckets Requester Pays não funcionam. Arquivos criptografados com uma chave KMS também exigem a permissão `kms:Decrypt`.
- **Apenas S3, por enquanto.** O Google Cloud Storage tem uma API semelhante à do S3, e um primeiro teste copiou arquivos de um bucket público de lá quando executado como um único programa. O planejador ainda não oferece suporte a ele.

> 🔎 Contexto adicionado: "Requester Pays" significa que quem faz a requisição, e não o dono do bucket, paga pela transferência de dados e pelas requisições.

## Quanto custa
- **HF Jobs**, cobrados da sua conta Hugging Face por minuto, conforme os preços publicados. O plano dá uma estimativa antes de você começar, e durante a cópia a CLI e o Space mostram o que os jobs já custaram. Com `--namespace`, a cobrança da organização não informa o custo por job, então o custo mostrado é uma estimativa: minutos de cada job vezes o preço dele.
- **Transferência de dados e requisições da AWS**, cobradas do dono do bucket de origem. O texto observa que os dados que saem da AWS podem ser o maior custo de uma migração, e que muitos arquivos pequenos geram custos de requisição. Para um dataset público, leia a página do dataset.
- **Armazenamento do bucket** na Hugging Face, conforme os preços publicados de armazenamento.

## Caso de uso: Common Crawl
A Common Crawl oferece uma cópia gratuita e aberta da web, chamada crawl, e sua cópia principal está no S3. O bucket S3 dela é público, mas exige credenciais AWS de qualquer conta AWS, então `--no-sign-request` não funciona ali. Desde abril de 2026, alguns crawls também estão em um Hugging Face Bucket público, commoncrawl/commoncrawl. A Common Crawl usa o hf-s3ream para copiar seus crawls recentes para lá, um crawl por mês, com cerca de meio milhão de arquivos cada.

Malte Ostendorff, da Common Crawl, não usa o planejador. Ele roda o contêiner como um único programa em um único job HF, por horas. Escolheu isso porque é simples, a velocidade basta para um crawl por mês, e ele não queria dar ao job um token que pudesse iniciar outros jobs. Ele também acrescentou `--skip-existing`, para que uma cópia interrompida possa reiniciar e pular o que já está lá. A conclusão do texto é que o planejador serve para quando o tempo importa, e que, quando não importa, um único contêiner basta.

## O que aprendi ao construir a ferramenta
1. **Os buckets são muito diferentes.** Um bucket pode ter milhões de arquivos de poucos kilobytes, outro apenas alguns arquivos de 200 GiB. Para arquivos pequenos, o custo fixo por arquivo domina, enquanto um arquivo enorme é limitado pela velocidade de um único copiador. Dois ranges com bytes iguais podem levar tempos muito diferentes, então o planejador olha a proporção de arquivos pequenos em cada range ao definir cada copiador.
2. **Leituras e envios precisam acontecer ao mesmo tempo.** Um copiador lê a próxima parte de um arquivo enquanto envia a atual, então um arquivo grande não fica lento. O leitor roda separadamente, e uma falha poderia parecer um fim de arquivo normal. Por isso, um copiador só finaliza um arquivo quando recebeu exatamente o número de bytes esperado.
3. **A memória é compartilhada, então divida-a com justiça.** Ao iniciar, um copiador lê seu limite de memória, constrói um único pool com ele e dá a cada arquivo grande uma parcela justa.
4. **Cada arquivo precisa ser registrado.** O armazenamento registra cerca de mil arquivos por segundo para um bucket, então, com muitos arquivos pequenos, mais copiadores não terminam mais cedo. Os copiadores registram pequenos grupos de arquivos enquanto enviam, e o plano conta arquivos, não apenas bytes.
5. **A velocidade dos jobs varia.** Em tipos de job menores, a velocidade muda muito de um job para outro, então, para cópias grandes, o plano propõe o tipo maior `cpu-performance`. Ele também dá a cada copiador alguns minutos de trabalho, porque cada novo copiador espera por uma máquina e paga por cada minuto que começa.

## Experimente
- Um primeiro teste sem chaves AWS: escolha um bucket público do registro AWS Open Data e rode apenas o dry-run, que executa um job curto na menor máquina.
  - No navegador: abra o Space, ative **Public bucket** e clique em **Analyze**. Se o destino não existir, **Analyze** o cria como bucket privado.
  - Pelo terminal:

```bash
hf extensions install glutamatt/hf-s3ream
hf s3ream s3://<public-bucket>/<prefix>/ hf://buckets/<namespace>/<bucket> \
  --no-sign-request --dry-run
```

**O que isso faz:**
- A primeira linha instala a extensão, como antes.
- A segunda linha envia o dry-run do planejador para uma origem pública, com `<public-bucket>` e `<prefix>` como marcadores de posição.
- `--no-sign-request` diz à ferramenta para ler sem chaves AWS, o que só funciona com buckets públicos.
- `--dry-run` gera o plano e para, então nada é copiado ou criado.

- Depois, copie uma pequena pasta do seu próprio bucket com `--max-cost` antes de tentar o bucket inteiro.
- O código e a documentação são licenciados sob Apache-2.0. Comece pelo guia do usuário no repositório. Bugs, dúvidas e ideias vão para as issues do GitHub.

Agradecimentos a Daniel van Strien, Lucain Pouget e Malte Ostendorff, que cada um adicionou um recurso necessário (origens públicas, caminhos de destino, `--skip-existing`), e a Rajat Arya, da equipe Xet, pelo trabalho do lado do armazenamento e pelo feedback que moldou a regra de frota.

## 🔗 Conceitos
- [Armazenamento endereçado por conteúdo](/pt-br/concepts/data/content-addressed-storage.md)
- [Escalabilidade (vertical e horizontal)](/pt-br/concepts/backend-systems/scalability.md)
- [Limite de concorrência adaptativo](/pt-br/concepts/backend-systems/adaptive-concurrency-limit.md)
- [Plano de controle](/pt-br/concepts/cloud-infra/control-plane.md)
- [Menor privilégio e defesa em profundidade](/pt-br/concepts/security/least-privilege.md)
- [Idempotência](/pt-br/concepts/backend-systems/idempotency.md)
- [FinOps e custo de nuvem](/pt-br/concepts/cloud-infra/finops.md)
- [Tolerância a falhas e redundância](/pt-br/concepts/backend-systems/fault-tolerance.md)
- [Latência, vazão e latência de cauda](/pt-br/concepts/backend-systems/latency-throughput.md)
- [Armazenamento de objetos](/pt-br/concepts/cloud-infra/object-storage.md)
- [Dry run](/pt-br/concepts/software-engineering/dry-run.md)
