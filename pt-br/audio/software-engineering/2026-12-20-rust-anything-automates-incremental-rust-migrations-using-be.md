---
type: Narration
title: Rust Anything automatiza migrações incrementais de Rust usando gravação comportamental e replay
description: Episódio de áudio (cerca de 7 minutos) sobre a nota "Rust Anything automatiza migrações incrementais de Rust usando gravação comportamental e replay".
narrates: /notes/software-engineering/2026-12-20-rust-anything-automates-incremental-rust-migrations-using-be.md
lang: pt-br
order: 3
est_minutes: 7
style: dialogue
translation_of: /audio/software-engineering/2026-12-20-rust-anything-automates-incremental-rust-migrations-using-be.md
---
A: {Upbeat, curious, leaning in} Bora falar do tema de hoje: reescrever código legado em Rust, e a promessa é que agentes de IA façam a maior parte da tradução. <short pause> Mas por que um arquiteto deveria se importar?

B: {Calm, confident explanation with natural pauses} Porque migrações costumam travar numa pergunta, e não em escrever o código. A pergunta é provar que o módulo reescrito ainda se comporta como o antigo, principalmente nos casos de borda. Esse texto da InfoQ, escrito por Olimpiu Pop, descreve um jeito de responder isso com evidência.

A: {Curious, a little skeptical} Então o agente escreve o Rust, e aí?

B: {Calm, confident explanation with natural pauses} A ferramenta se chama Rust Anything. É um harness de verificação de código aberto e um servidor Model Context Protocol, o MCP, pra que agentes de código se conectem a ele. Claude Code, Codex, Cursor, Gemini CLI e OpenCode são citados. <short pause> O agente gera o código, e o harness cuida do resto.

A: {Thoughtful, slowing down} Certo. Qual é a grande ideia em uma frase?

B: {Calm, confident explanation with natural pauses} Reescritas automatizadas ficam seguras quando você grava como a aplicação antiga realmente se comporta, e bloqueia o deploy até o código novo reproduzir cada caso gravado.

A: {Satisfied} Então as gravações são a especificação. <short pause> O código novo só é tão correto quanto elas.

B: {Calm, confident explanation with natural pauses} Isso. Vamos por partes, começando pelas gravações. A ferramenta captura entradas e saídas de produção, efeitos colaterais e modos de falha, em doze linguagens. Um port candidato é julgado pelo comportamento observado, não pela leitura de alguém sobre o código antigo. O gate exige cem por cento de paridade comportamental antes do deploy.

A: {Curious, leaning in} Desvio rápido: o que é record-and-replay?

B: {Calm} É uma ideia geral de teste. Você salva execuções reais e depois as reexecuta como testes de regressão. Aqui, as gravações funcionam como critério de aceitação do port.

A: {Nodding} Pois é. <short pause> E quem escreve o Rust, afinal?

B: {Calm, confident explanation with natural pauses} Os agentes de código. O Rust Anything não gera Rust por conta própria. Ele passa a geração pra um agente externo e mantém a lógica de controle no harness. Essa separação é o que faz o mesmo gate funcionar com qualquer um dos agentes listados. O desenho aceita que o código gerado vai ser imperfeito, e torna a aceitação mecânica.

A: {Curious} Então bora falar do harness. Desvio rápido: o que é um agent harness?

B: {Calm, confident explanation with natural pauses} É o software ao redor de um modelo de linguagem que transforma ele num agente. Ele monta o contexto, expõe as ferramentas, roda o loop, aplica as regras e mantém o estado entre os passos. Aqui ele também faz profiling, grava, faz a ponte entre linguagens e checa os resultados.

A: {Thoughtful} Então o modelo escreve o código, e o harness decide se ele conta.

B: {Calm} Exatamente. Existem dois formatos de migração. Pra uma função quente, você faz profiling, acha os loops quentes, monta os bindings nativos e substitui só essa função. Os bindings saem pra JavaScript e TypeScript com napi-rs, e pra Python com PyO3.

A: {Curious, leaning in} Pra uma ferramenta ou serviço inteiro, isso é o strangler fig, né?

B: {Calm, confident explanation with natural pauses} Isso. A figueira cresce em volta de uma árvore hospedeira e acaba substituindo ela. Pra uma ferramenta de linha de comando inteira ou um serviço HTTP, você coloca um binário Rust de porta de entrada na frente da aplicação. Ele roteia as requisições pros crates portados e volta pro runtime original no que ainda não foi migrado. Quem chama vê uma aplicação só.

A: {Genuinely interested} Então o sistema antigo continua rodando. <short pause> O que impede um port ruim de causar estrago?

B: {Calm, confident explanation with natural pauses} Duas coisas. Cada unidade migrada tem um kill switch que reverte a execução pro runtime original se aparecerem regressões. Um port ruim vira um rollback, não um incidente. Segundo, um rastreador de obrigações mapeia cada interface exportada, flag de CLI, variável de ambiente, rota HTTP e caminho de erro intencional contra evidências gravadas. |Uhum.| Uma migração não está concluída enquanto alguma obrigação não tiver evidência.

A: {Impressed} Então "tudo o que o sistema antigo prometia" vira uma lista contável.

B: {Calm} Isso. O último passo é o lift. Quando o tráfego de fallback chega a zero e todas as obrigações passam, o runtime legado é removido. É o único movimento irreversível, e depende de evidência, não de uma data no calendário.

A: {Skeptical} Mas as gravações só valem o que valem as entradas, né?

B: {Calm, confident explanation with natural pauses} Exatamente. Gravações estreitas deixam um port passar e ainda falhar em produção, então o harness amplia o que grava. Ele pega entradas de fuzzing sintético, que cobre valores incomuns, e de suítes existentes como Jest ou pytest, que codificam o que o time já acredita que importa. <short pause> Também fixa o relógio e os geradores de números aleatórios, pra mesma entrada dar a mesma saída. E intercepta efeitos colaterais. Webhooks de saída e e-mails passam por proxies locais de substituição, e o banco SQLite é despejado depois de cada requisição.

A: {Surprised, half laughing} Despejar o banco inteiro depois de cada requisição? <chuckles> Isso é bem minucioso.

B: {Calm} É o único jeito de checar se as mudanças de estado batem com o original. Valor de retorno puro não basta.

A: {Upbeat} Onde isso aparece num sistema que você desenha?

B: {Calm, confident explanation with natural pauses} Pensa num cenário brownfield, um conjunto legado que você moderniza em volta. O gate de comportamento gravado é um controle reutilizável. Ele poderia estar num processo de governança de modernização pra qualquer mudança de linguagem, não só Rust. O gate é um teste de aceitação em nível de sistema, em que as execuções gravadas formam a suíte, e ninguém escreveu essas expectativas à mão pro código novo.

A: {Thoughtful} E a porta de entrada e o kill switch são a mesma ideia, comprar opções reversíveis.

B: {Calm} Isso, é a ideia de arquitetura como opções. Torne cada corte reversível primeiro.

A: {Serious, leaning in} Agora as ressalvas, porque os benchmarks parecem enormes. Um workload de formatação de cinquenta e nove arquivos, com um port parcial do Prettier em Rust, foi de três vírgula sessenta e três segundos pra cerca de um quinto de segundo.

B: {Calm, confident explanation with natural pauses} A maior parte disso veio de não iniciar o Node.js a cada invocação. Em execuções curtas de linha de comando, o custo fixo de subir o runtime pode dominar. É um ganho de tipo diferente de algoritmos mais rápidos.

A: {Curious} E o custo de atravessar a fronteira?

B: {Calm, confident explanation with natural pauses} Essa é a parte preocupante. Na biblioteca Maskito, de máscara de entrada, agrupar dez mil entradas numéricas deu um ganho de trinta vezes em todos os núcleos. Mas as chamadas individuais rodaram a cerca de metade da velocidade do V8, o compilador just-in-time do motor JavaScript, em padrões de telefone e parsing de data. O artigo culpa a serialização. Cada chamada converte argumentos e resultados pela foreign function interface, ou FFI, e quando o trabalho por chamada é pequeno, essa conversão custa mais que o trabalho em si.

A: {Surprised} Então um port pode ser mais lento por chamada que o código que ele substitui.

B: {Calm} Isso. A correção é levar o loop pra dentro da fronteira, pra que muitos itens cruzem numa chamada só. Agrupar melhora a vazão, o número de itens por unidade de tempo. Não melhora a latência de uma requisição, que pode piorar enquanto espera o lote encher. <short pause> Então escolha o port pela métrica pela qual o sistema é realmente julgado.

A: {Thoughtful} Última ressalva. As críticas.

B: {Calm, confident explanation with natural pauses} Alguns praticantes elogiaram o desenho incremental, os kill switches por unidade e o mock de efeitos colaterais. Outros fizeram dois pontos. Espelhar as fronteiras das funções legadas uma a uma leva a estrutura orientada a objetos antiga pro Rust, e isso perde os benefícios de design. A sugestão deles, que não é uma regra do artigo, é manter o comportamento gravado como contrato, mas redesenhar a estrutura interna em torno de Rust orientado a dados. |Isso.| E o acesso a registradores de hardware em código C maduro ainda precisa de Rust unsafe.

A: {Skeptical} Então o gate não resolve essa parte.

B: {Calm} Não. É um limite real, e as varreduras rejeitam blocos unsafe sem verificação, então alguém ainda precisa justificar cada um.

<long pause>

A: {Warm, summarising} Três frases pra recapitular. O Rust Anything trata o comportamento real gravado como contrato, e o gate bloqueia o deploy até cada caso gravado bater. A migração acontece uma unidade por vez atrás de uma porta de entrada, com um kill switch em cada unidade, e o runtime antigo só sai quando o tráfego some e todas as obrigações têm evidência. Os ganhos são reais, mas boa parte vem de remover o custo de inicialização e de agrupar atravessando a fronteira, não de mágica.

A: {Reflective, slowing down} Duas perguntas pra você pensar. <short pause> Primeiro, o que o gate compara em cada caso gravado? <short pause> Segundo, por que agrupar ajuda a vazão mas não a latência de uma requisição?
