---
type: Narration
title: Como construímos uma camada clínica de dados composável na Merck & Co., Inc.
description: Episódio de áudio (cerca de 7 minutos) sobre a nota "Como construímos uma camada clínica de dados composável na Merck & Co., Inc.".
narrates: /notes/architecture/2026-12-18-how-we-built-a-composable-clinical-data-layer-at-merck-co-in.md
lang: pt-br
order: 1
est_minutes: 7
style: dialogue
translation_of: /audio/architecture/2026-12-18-how-we-built-a-composable-clinical-data-layer-at-merck-co-in.md
---
A: {Upbeat, curious, leaning in} O tema de hoje vem do AWS Architecture Blog, publicado em 17 de dezembro de 2026. É sobre como a Merck e a AWS construíram uma camada clínica de dados composável. <short pause> Por que um arquiteto deveria se importar? Porque é um processo regulado, de alto risco, que foi reconstruído em torno de reuso.

B: {Calm, setting the scene} Pensa num pipeline de dados de ensaios clínicos como milhares de pequenas operações. Formatação de datas, codificação médica, mascaramento, lógica específica de cada estudo. <short pause> Coloca tudo numa mesma aplicação, |Pois é.| e toda mudança pega o mesmo release train.

A: {Wry, half smiling} Então uma correção de data espera o release inteiro. Ai.

B: {Calm, confident explanation with natural pauses} Exato. E os desenvolvedores não conseguem achar o que já existe, |Uhum.| então refazem. A mesma lógica acaba espalhada em vários lugares.

A: {Curious, leaning in} Tá. Qual é a grande ideia?

B: {Confident, measured} Reuso depende de separar o que uma capacidade faz de onde e como ela é usada. <short pause> Aí capacidades independentes são compostas em workflows por meio de especificações.

A: {Checking, thoughtful} Então, em uma linha: construa as partes separadamente e descreva a combinação como dado. Ficou claro?

B: {Warm, simple} Ficou. É essa a tese toda.

A: {Curious, leaning in} Começa pela primeira ideia. O que é uma capacidade, na prática?

B: {Calm, explaining} Cada operação clínica reutilizável roda como sua própria função no AWS Lambda. Um parêntese rápido: Lambda é computação serverless. O provedor roda e escala os servidores, e você paga por execução. Isso permite que cada peça seja liberada de forma independente.

A: {Skeptical, half smiling} E quando uma capacidade cresce além do Lambda?

B: {Calm} Aí o mesmo código empacotado roda no AWS Fargate, que executa containers sem você gerenciar servidores. O código continua igual. Só muda o runtime.

A: {Skeptical} Uma nova versão não quebra quem depende da antiga?

B: {Calm, explaining} A meta do design diz que não. Um workflow construído na versão um deve continuar dando os mesmos resultados depois que a versão dois for lançada.

A: {Curious} Segunda ideia: como as equipes de estudo encontram essas capacidades?

B: {Calm} Por meio de metadados, que são dados sobre dados. Cada capacidade descreve suas entradas, saídas, domínios válidos e limites de permissão. Isso é enviado para o Amazon S3, que é armazenamento de objetos, e é indexado automaticamente no OpenSearch. OpenSearch é um mecanismo de busca.

A: {Intrigued} Terceira ideia, as especificações. O que as torna especiais?

B: {Explaining} São registros JSON versionados de intenção. Dizem o que deve acontecer, não como. Como são dados, o sistema consegue compará-los. Um processo agendado compara as variáveis de um estudo com as especificações de outros estudos e traz as correspondências mais próximas.

A: {Wait, really?} Então mapeamentos já comprovados são reutilizados, não refeitos.

B: {Calm} Isso. O compositor valida a spec, resolve as capacidades contra o registry e compila tudo em state machines do Step Functions. Um parêntese rápido: Step Functions é um serviço de workflow gerenciado. Seu modelo nativo é composição.

A: {Genuinely curious} Espera, como um workflow espera uma pessoa?

B: {Calm, explaining with natural pauses} Com task tokens. O workflow entrega um token a um sistema externo e suspende. |Ah.| Quando o papel responsável age na interface web, o token volta e o workflow retoma. A revisão humana vira só mais um passo.

A: {Half laughing} E aí vem a pergunta favorita do auditor. "O que produziu esse valor, a partir de quais entradas, aprovado por quem?"

B: {Calm} Aqui, essa pergunta vira uma consulta programática. Cada invocação registra sua função, sua versão e as entradas e saídas com versão carimbada. Esses registros passam pelo Amazon SQS, uma fila de mensagens, até o OpenSearch.

A: {Engaged} Então onde um arquiteto veria isso nos sistemas dele?

B: {Calm, explaining} Em qualquer lugar em que uma plataforma atenda muitas variantes de um processo regulado. O exemplo mais claro da nota é o motor SDTM dentro do database lock. Um parêntese rápido: o Study Data Tabulation Model, ou SDTM, é o formato que os reguladores exigem para dados clínicos submetidos. <short pause> O database lock congela um snapshot verificado dos dados para análise. Antes disso, os datasets vinham de double programming, e o lock era coordenado por passagens manuais.

A: {Impressed} E agora o primeiro pacote SDTM chega 7 dias depois da primeira infusão do paciente.

B: {Calm} A nota diz que isso transformou um marco que costumava atrasar num marco previsível. |É.| A produção de SDTM agora roda automaticamente a cada mudança nos dados de origem.

A: {Serious, leaning in} Certo, com o que devemos nos preocupar?

B: {Calm} Primeiro, o tamanho dos limites. Se for grosso demais, você recria o acoplamento dentro do registry. <short pause> Se for fino demais, a complexidade migra para a orquestração.

A: {Nodding} Então a granularidade é uma questão de julgamento.

B: {Explaining} Isso. Segundo, não junte todas as variantes do lock num único workflow configurável. Uma mudança em uma variante pode regredir as outras. Mantenha-as feitas sob medida, mesmo que compartilhem componentes.

A: {Half laughing} O template único para dominar todos. <chuckles> Tentador, pelo visto.

B: {Calm} Terceiro, um registry mantido só como documentação. Se nada impõe contratos, as capacidades não são reutilizáveis de forma confiável. O registry precisa dirigir a resolução e a validação.

A: {Warm, summarizing} Vamos recapitular. Reuso depende de separar o que uma capacidade faz de onde e como ela é usada. Capacidades são unidades independentes, e workflows são compostos a partir de especificações versionadas. Passos humanos são passos de primeira classe, e são auditados como todo o resto.

<long pause>

A: {Encouraging, a little playful} Duas perguntas para ruminar. Primeiro, quais são as três camadas, e qual delas um novo estudo deveria alterar? Segundo, por que a equipe manteve as variantes do lock como workflows separados, em vez de um único configurável?
