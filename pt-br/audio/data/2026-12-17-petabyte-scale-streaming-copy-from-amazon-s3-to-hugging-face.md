---
type: Narration
title: Cópia em streaming de escala petabyte do Amazon S3 para o Hugging Face Buckets
description: Episódio em áudio (cerca de 7 minutos) sobre a nota "Petabyte-scale streaming copy from Amazon S3 to Hugging Face Buckets".
narrates: /notes/data/2026-12-17-petabyte-scale-streaming-copy-from-amazon-s3-to-hugging-face.md
lang: pt-br
order: 3
est_minutes: 7
style: dialogue
translation_of: /audio/data/2026-12-17-petabyte-scale-streaming-copy-from-amazon-s3-to-hugging-face.md
---
A: {Upbeat, curious, leaning in} O tema de hoje é um petabyte, que são mil terabytes, copiado do Amazon Simple Storage Service, ou S3, para um Hugging Face Bucket. A fonte é um post do blog da Hugging Face, publicado em onze de dezembro. <short pause> Por que um arquiteto deveria se importar?

B: {Calm, confident} Porque o post defende que a configuração usual, uma máquina no meio, é o verdadeiro gargalo. Tira ela do caminho, e a cópia passa a ser limitada pelo que o storage consegue absorver, e não por uma única placa de rede.

A: {Intrigued, half smiling} Então a pergunta de verdade é qual limite te para primeiro.

B: {Warm, matter-of-fact} Exato. |Isso.| A ferramenta se chama hf-s3ream, é open source, e foi feita pra muitos terabytes e centenas de milhares de arquivos.

A: {Curious} Me dá a grande ideia em palavras simples.

B: {Calm, explanatory} Muitos jobs de cópia na nuvem, cada um com seu próprio caminho do S3 até o bucket, fazem a movimentação dos dados. Um job planejador planeja e acompanha todos eles. <short pause> Mais copiadores movem mais dados ao mesmo tempo, até que alguma outra coisa se esgote.

A: {Checking, leaning back} Então, em uma frase: muitas faixas, um controlador de tráfego, e os bytes ou os arquivos decidem quando você termina. <short pause> Entendi certo?

B: {Quick, pleased} É, é isso mesmo.

A: {Skeptical} Tá, mas por que uma máquina no meio é um problema tão grande?

B: {Calm, explanatory} Pensa em mover dezenas de terabytes por um mount ou rclone em um único host. Você escolhe essa máquina, deixa ela no ar por dias, fica monitorando, e reinicia a cópia quando ela falha. E a placa de rede dela limita a sua velocidade.

A: {Wry, half laughing} Esse é um fim de semana que eu preferiria não ter.

B: {Calm} Pois é. <short pause> Para algumas centenas de gigabytes, porém, mantém o que funciona. O post chama de anti-padrão empurrar dezenas de terabytes por uma máquina que você gerencia.

A: {Curious, leaning forward} Espera, o que exatamente é o planejador?

B: {Calm, explanatory} Um desvio rápido: um plano de controle decide o que deve acontecer, enquanto o plano de dados faz o trabalho de fato. O planejador é o plano de controle. Ele lista a origem uma vez, corta a lista em partes chamadas faixas, inicia um copiador por faixa, e reinicia qualquer copiador que falhe.

A: {Thoughtful} Então os copiadores são o plano de dados.

B: {Calm} Isso. Cada copiador é dono de uma faixa do começo ao fim, então um copiador perdido custa só a sua própria faixa. |Uhum.| O planejador nunca toca nos dados.

A: {Curious, leaning in} E o destino? O post não para de mencionar o Xet.

B: {Calm, explanatory} Um desvio rápido: armazenamento endereçado por conteúdo significa que os dados são guardados sob um identificador derivado dos próprios bytes, então conteúdo idêntico pode ser reaproveitado com segurança. O Xet corta cada arquivo em chunks e guarda cada chunk uma única vez. <short pause> Então uma parte reiniciada, ou uma segunda execução, envia só os chunks que o storage ainda não tem.

A: {Surprised} Então rodar a cópia de novo é barato, não é um desastre.

B: {Calm, confident} Isso é idempotência na prática. Repetir uma operação tem o mesmo efeito de fazê-la uma vez só, o que torna as retentativas seguras.

A: {Practical} Como ele decide quantos copiadores rodar?

B: {Calm, explanatory} O planejador mede todos os copiadores a cada dois minutos, e só adiciona mais enquanto a cópia continua ficando mais rápida. Um desvio rápido: um limite de concorrência adaptativo se ajusta sozinho a partir do que observa, em vez de usar um número fixo ajustado à mão. <short pause> Em uma cópia de dados públicos de satélite, a contagem subiu de dezesseis para cinquenta e seis, mas a velocidade parou perto de quarenta e três gibibytes por segundo com cerca de quarenta e dois copiadores. Então voltou para quarenta e dois.

A: {Amused} O planejador sabe a hora de parar de empurrar.

B: {Calm} É. É uma subida de encosta (hill-climb) sobre a vazão medida, com um recuo (back-off) quando o storage responde com erros.

A: {Focused} Então o que define de fato o tempo de término?

B: {Calm, explanatory} Dois limites. Cada copiador enviou cerca de um vírgula um gibibyte por segundo, então os bytes definem o ritmo, enquanto mais copiadores ajudam. O destino registra cerca de mil arquivos por segundo por bucket. Com arquivos pequenos, esse é o teto fixo, e dez milhões de arquivos levam umas três horas.

A: {Surprised} Espera, então mais copiadores não ajudam com arquivos pequenos.

B: {Calm} Isso. |Hum.| O planejador conta arquivos, não só bytes, e o tempo total é aproximadamente o maior dos dois.

A: {Impressed} Alguém chegou a rodar um petabyte de verdade?

B: {Calm, confident} Chegou sim. Em dez de dezembro, o texto relata a cópia de um bucket do S3 com checkpoints de modelos de treinos anteriores. São cerca de onze vírgula sete milhões de arquivos e mil e dezessete tebibytes, em cinco horas e quarenta minutos. Os copiadores rodaram entre dezesseis e sessenta e quatro, com média de uns cinquenta gibibytes por segundo, nenhuma faixa falhou, e o resultado foi verificado contra a origem.

A: {Practical, leaning in} Onde isso aparece num sistema que um arquiteto projeta?

B: {Calm, explanatory} Em qualquer migração grande, arquivo histórico ou movimentação de dataset. As duas pontas são object storage, o que quer dizer objetos nomeados em buckets planos, e não uma árvore de diretórios. Antes de se comprometer, rode o dry run. Um desvio rápido: um dry run executa só a fase de planejamento, sem escritas, então tempo e custo são estimados primeiro.

A: {Serious, leaning in} Tá, o que a gente deve observar?

B: {Calm, explanatory} Credenciais primeiro. Menor privilégio significa que cada programa recebe só o acesso que sua tarefa precisa. O exemplo do post é uma chave somente leitura, limitada à pasta de origem, com validade curta.

A: {Wary} E do lado do token?

B: {Calm} Cada copiador recebe o token da Hugging Face, e esse token pode iniciar jobs e escrever tudo. Esses segredos persistem até o token expirar. <short pause> A correção é usar um token que não consegue iniciar jobs, rodando a ferramenta localmente.

A: {Half laughing} <chuckles> Então chave ampla é o anti-padrão. Entendi.

B: {Calm} Isso. |Ah.| Além disso, a ferramenta nunca apaga arquivos no destino, buckets com Requester Pays não funcionam, e buckets que aceitam só uma rede privada falham com erros 403. O dry run mostra esse último logo no começo.

A: {Reflective, slower} Resumindo. Muitos copiadores substituem a máquina única no meio, e um planejador acompanha e reinicia os copiadores. O Xet mantém as reexecuções baratas, e a cópia é limitada por aquilo que se esgotar primeiro, bytes ou arquivos. Então, numa mudança grande, meça os dois limites antes de escolher um desenho.

<long pause>

A: {Warm, challenging} Duas perguntas para você, Kenji. <short pause> Primeiro, na sua maior movimentação de dados, qual limite bateria primeiro, bytes ou arquivos? Segundo, como seria a credencial de menor privilégio para esse job?
