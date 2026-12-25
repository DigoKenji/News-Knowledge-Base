---
type: Narration
title: Construindo infraestrutura como código ciente de partição para a AWS European Sovereign Cloud
description: Episódio de áudio (cerca de 8 minutos) sobre a nota "Construindo infraestrutura como código ciente de partição para a AWS European Sovereign Cloud".
narrates: /notes/cloud-infra/2026-12-25-building-partition-aware-infrastructure-as-code-for-the-aws.md
lang: pt-br
order: 3
est_minutes: 8
style: dialogue
notion_url: https://app.notion.com/p/441baf74172d812481d5e70f79c0b72b
translation_of: /audio/cloud-infra/2026-12-25-building-partition-aware-infrastructure-as-code-for-the-aws.md
---
A: {Upbeat, curious, leaning in} Vamos falar de um problema que a maioria dos arquitetos ainda não enfrentou. Toda a sua configuração de nuvem é código, e de repente ela precisa rodar num lugar que parece AWS, mas não é bem igual. O que quebra? <short pause> A nota de hoje é "Construindo infraestrutura como código ciente de partição para a AWS European Sovereign Cloud", do AWS Architecture Blog, por Jonas Buerkel e Ben Freiberg.

B: {Calm, confident explanation with natural pauses} Isso. Infraestrutura como código significa descrever servidores, redes e bancos de dados em arquivos versionados, que uma ferramenta aplica por você. O detalhe é que esses arquivos assumem silenciosamente onde rodam.

A: {Curious, a little skeptical} Por que isso importa pra um arquiteto? Não é só mais uma região? <short pause>

B: {Serious, measured} Essa é a armadilha. A nuvem soberana é uma partição separada, com contas, organização, sistema de identidade e faturamento próprios. Um pipeline só-comercial quebra na primeira execução ali: nomes com prefixo comercial, uma role que não atravessa a fronteira, e uma imagem que ele não consegue puxar.

A: {Half laughing} Então o código tava bem, até não estar mais. <short pause> Um desvio rápido: o que é uma partição?

B: {Calm, explanatory} É o agrupamento de nível mais alto das Regiões da AWS. Identidades e a maioria dos recursos ficam dentro da própria partição. A comercial é aws, a soberana é aws-eusc, e elas não confiam nas identidades uma da outra. |Pois é.| Por isso valores fixos quebram.

A: {Thoughtful, pulling it together} Beleza. Então qual é a grande ideia?

B: {Calm, confident explanation with natural pauses} Uma base de código e um pipeline podem fazer deploy da mesma carga de trabalho nas duas partições. O código resolve os valores de partição na hora do deploy, decide quais serviços existem antes da implantação, dá a cada partição a sua própria identidade e promove artefatos em um único sentido.

A: {Brisk, checking} Então são quatro movimentos. Pegou?

B: {Amused, relaxed} |Uhum.| Vamos ver na ordem, começando pela partição em si.

A: {Upbeat, leaning in} Primeiro princípio: nunca escreva a partição. Como isso fica no código?

B: {Calm} Qualquer string literal arn:aws: é um defeito que só aparece numa segunda partição. Um ARN, Amazon Resource Name, é o ID único que a AWS dá a cada recurso, e o prefixo dele carrega a partição. No Cloud Development Kit, CDK, um helper chamado formatArn preenche a partição na hora do deploy. A mesma linha funciona nos dois lugares.

A: {Surprised, half laughing} Então você simplesmente para de digitar o prefixo. <chuckles> Legal.

B: {Amused, relaxed} Mais ou menos isso. O Terraform faz com data sources. O data source aws_partition retorna a partição da sua região de destino, e você monta o ARN da policy a partir desse valor.

A: {Thoughtful} Mas um grep no seu código-fonte pegaria esses literais, né? <short pause>

B: {Calm, explanatory} Só os que você digitou. Constructs de biblioteca e módulos de terceiros podem trazer literais que você nunca escreveu. Por isso o artigo varre a saída sintetizada com uma ferramenta chamada esc-preflight. Ela roda localmente e não manda o seu código pra lugar nenhum.

A: {Upbeat} Segundo princípio: decida a disponibilidade dos serviços no synth ou no plan. Por que não esperar o deploy falhar?

B: {Calm, confident explanation with natural pauses} Porque deploy que falha é caro. Cada alvo vira um objeto de configuração listando conta, região e features. O alvo comercial tem uma Lambda function URL, e o soberano não tem. A stack só constrói o que o alvo suporta. |Isso.| A diferença é dado, não uma segunda cópia da stack.

A: {Curious} E nada de condições do CloudFormation? <short pause>

B: {Calm} O artigo desaconselha. O recurso fica no template para os dois alvos, então quem revisa precisa descobrir o resultado de cabeça. Um if simples no CDK, ou count no Terraform, mostra exatamente o que cada alvo recebe.

A: {Thoughtful} De onde vêm as flags?

B: {Calm} Não de uma lista mantida à mão, que fica desatualizada. Varra a saída comercial com esc-preflight, e cada diferença reportada vira uma flag. No Terraform, rode o plan contra a região soberana, já que um plan comercial já tem ARNs comerciais.

A: {Upbeat, leaning in} O terceiro princípio é identidade. Eu esperaria que o modelo hub-and-spoke quebrasse aqui. <short pause>

B: {Serious} Quebra. Cada partição tem o próprio IAM, gerenciamento de identidade e acesso. Uma role numa não consegue assumir uma role na outra, então uma conta central de deploy comercial não alcança contas soberanas. |Hum.|

A: {Curious} Não dava pra só federar entre elas?

B: {Calm, confident explanation with natural pauses} O artigo desaconselha isso para deploys. Federação troca um token assinado por credenciais temporárias na outra partição. O acesso entre partições deveria partir do lado mais restritivo, e comercial para soberana vai no sentido oposto. Identidades separadas também mantêm as contas comerciais fora da sua cadeia de confiança soberana.

A: {Thoughtful} Então o que eles fazem no lugar?

B: {Calm} Uma identidade OpenID Connect separada em cada partição. OpenID Connect é uma camada de identidade sobre o OAuth 2.0. Um desvio rápido: o sistema de integração contínua, CI, apresenta um token, a nuvem verifica, e voltam credenciais de vida curta. Sem chaves de acesso armazenadas.

A: {Surprised} Sem chave armazenada? <gasp> Hã.

B: {Amused, relaxed} |Pois é.| E onde o pipeline roda também importa. Runners hospedados do GitHub ou do GitLab operam fora da partição soberana, o que conflita com a residência de dados. O artigo recomenda self-hosted runners dentro dela.

A: {Curious} Quarto princípio: promova imagens por digest, num sentido só. Por que digest e não tag?

B: {Calm, confident explanation with natural pauses} Um digest é um hash dos bytes da imagem, então o mesmo digest sempre significa o mesmo conteúdo. Uma tag, como um ID de commit do Git, pode ser movida para apontar para outros bytes. Por isso, depois da cópia, o digest de destino precisa ser igual ao da origem, ou o job falha.

A: {Thoughtful} E as assinaturas? Eu imaginaria que elas vêm junto. <short pause>

B: {Serious} Esse é o anti-padrão. Chaves e trust stores pertencem a uma partição. Então verifique na origem, reassine na partição soberana e criptografe com uma chave que fica lá.

A: {Curious, leaning in} Onde isso apareceria num sistema real? <short pause>

B: {Calm, explanatory} Um job de promoção num runner soberano puxa imagens comerciais com uma role somente de pull e sem chaves armazenadas. Um job de deploy varre o próprio alvo e guarda o relatório JSON como evidência. Quando você adapta código existente, os achados do scan se organizam em três níveis: correções que você aplica, propostas que você decide, e flags que alguém precisa assumir.

A: {Serious} O que dá errado com mais frequência?

B: {Calm} Três coisas. Strings de partição escritas à mão parecem certas até a segunda partição. Runners hospedados quebram a residência. E o drift de partição: se o lado soberano precisa rodar sozinho, faça merge das mudanças de volta no repositório de origem, não como imagens. Senão a próxima promoção não vai incluí-las.

A: {Half laughing} Então as imagens fluem num sentido só, mas as mudanças ainda precisam voltar.

B: {Calm} |Isso.| Exato. Force isso com uma role de pull em um repositório, sem confiança comercial no alvo, e uma resource control policy que negue a federação reversa.

A: {Warm, slower} <long pause> Vamos fechar. Partições soberanas são mundos separados, então resolva a partição em vez de escrevê-la. Decida a disponibilidade dos serviços antes do deploy, e dê a cada partição a sua própria identidade. Promova imagens por digest, num sentido só, e reassine-as onde chegarem.

B: {Warm, direct} Kenji, duas perguntas pra pensar. Por que o artigo copia imagens por digest e não por tag? E o que a promoção em um sentido só realmente impede?
