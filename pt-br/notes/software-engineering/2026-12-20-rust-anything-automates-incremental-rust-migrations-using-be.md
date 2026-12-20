---
type: Article Summary
title: Rust Anything automatiza migrações incrementais para Rust usando gravação e reprodução de comportamento
description: Gravar o comportamento real de uma aplicação legada e condicionar a implantação a uma reprodução com paridade exata torna seguras as migrações para Rust conduzidas por agentes.
resource: https://www.infoq.com/news/2026/12/automated-rust-transcoding
tags:
- software-engineering
- design
- ai-agent
- agent-harness
- model-context-protocol
- strangler-fig
- architecture-options
- software-testing
- latency-throughput
- differential-testing
- ffi
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-20T06:47:00-03:00'
sources:
- resource: https://www.infoq.com/news/2026/12/automated-rust-transcoding
  title: Rust Anything Automates Incremental Rust Migrations Using Behavioral Recording and Replay
  author: Olimpiu Pop
status: stable
source_url: https://www.infoq.com/news/2026/12/automated-rust-transcoding
source: InfoQ
source_type: blog
published: '2026-12-17'
domain: software-engineering
subdomain: design
concepts:
- ai-agent
- agent-harness
- model-context-protocol
- strangler-fig
- architecture-options
- software-testing
- latency-throughput
- differential-testing
- ffi
selected_by: theme
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/43cbaf74172d81858ae8f29a5bdfe4c8
lang: pt-br
translation_of: /notes/software-engineering/2026-12-20-rust-anything-automates-incremental-rust-migrations-using-be.md
---

## 🎯 Tese central
Reescritas automatizadas conduzidas por agentes se tornam seguras quando o comportamento real da aplicação antiga é gravado e a implantação fica bloqueada até que a nova implementação reproduza cada caso gravado.

## 🧭 Por que o autor escreveu o texto
Equipes que migram bases de código legadas travam em uma pergunta: como provar que um módulo reescrito mantém seu comportamento em casos de borda, através de runtimes dinâmicos e fronteiras de sistema. Se a tese se sustentar, agentes de programação podem fazer o trabalho de tradução enquanto um portão automatizado e objetivo decide quando o porte está pronto.

## O problema e a abordagem
O artigo parte de um gargalo recorrente nas migrações: provar a paridade, não escrever o código. O Rust Anything, um harness de verificação de código aberto e servidor Model Context Protocol, combina agentes de programação com um portão de gravação e reprodução. Ele evita explicitamente a transpilação em nível de sintaxe, então a pergunta muda de "isso traduz?" para "o código novo se comporta como o antigo, segundo as evidências gravadas?".

### Verificação por gravação e reprodução
A ferramenta captura entradas de produção, saídas, efeitos colaterais e modos de falha de uma aplicação existente, em doze linguagens. Essas gravações viram a especificação de trabalho, de modo que um porte candidato é julgado pelo comportamento observado, e não por uma leitura do código-fonte antigo. O portão do artigo exige 100% de paridade comportamental antes que a implantação seja permitida.

> 🔎 Contexto adicional: gravação e reprodução (record-and-replay) é uma ideia geral de teste: execuções reais são salvas e depois reproduzidas como testes de regressão. Aqui, as gravações servem como critérios de aceitação do porte.

## Agentes escrevem o código, o harness faz o resto
O Rust Anything não gera Rust por conta própria. Ele delega a geração de código a agentes de programação externos, citados como Claude Code, Codex, Cursor, Gemini CLI e OpenCode. O harness é responsável pelo trabalho ao redor: perfilamento, ponte de interface de função estrangeira (FFI) e verificação diferencial.

### Agente de programação como gerador
O agente recebe o código-fonte e as restrições do harness e produz o Rust. Como a saída é julgada pelas gravações, a escolha do agente importa menos do que a força do portão. O desenho aceita que o código gerado será imperfeito e torna a aceitação mecânica.

### Harness do agente
O harness é o software em torno do agente que executa o processo: ele faz perfilamento, grava, faz a ponte entre linguagens e verifica resultados. A descrição do artigo coloca a lógica de controle no harness, e não no modelo. Essa separação é o que permite que o mesmo portão funcione com qualquer um dos agentes listados.

### Otimização de uma única função
Para uma função quente, um desenvolvedor executa um fluxo de perfilamento. Ele identifica laços quentes, cria o esqueleto de bindings nativos (napi-rs para JavaScript e TypeScript, PyO3 para Python) e grava rastros de execução ao vivo. O porte então substitui apenas essa função, deixando o resto da aplicação intacto.

### Interface de função estrangeira (FFI)
A FFI permite que código em uma linguagem chame funções escritas em outra. Neste desenho, toda chamada que sai do runtime original para Rust passa por uma ponte que serializa argumentos e resultados. Essa ponte é a fonte tanto dos ganhos em trabalhos em lote quanto das perdas em chamadas isoladas, tratadas nas seções de benchmark abaixo.

## Ferramentas de CLI completas e serviços: a entrada strangler fig
Para CLIs inteiras e serviços HTTP, o sistema não substitui o ponto de entrada de uma vez. Ele coloca um binário Rust de entrada (front-door) na frente da aplicação.

### Padrão strangler fig
Batizado em referência à figueira que cresce em volta de uma árvore hospedeira e acaba por substituí-la, esse padrão migra um sistema uma funcionalidade por vez enquanto o sistema antigo continua rodando. Cada unidade migrada é ligada de forma incremental, em vez de passar por uma troca abrupta em um único lançamento. O tráfego se move gradualmente, então o código antigo permanece em serviço até que o novo tenha conquistado seu lugar.

### Binário de entrada (front-door)
O binário de entrada é dono do ponto de entrada da aplicação. Ele roteia requisições para os crates Rust já portados e recorre ao runtime original para os caminhos ainda não migrados. Os chamadores veem uma única aplicação; a divisão entre o antigo e o novo é uma decisão de roteamento interna.

### Rastreador de obrigações
À medida que as unidades migram, o rastreador mapeia cada interface exportada, flag de CLI, variável de ambiente, rota HTTP e caminho de erro intencional contra as evidências de teste gravadas. Isso transforma "tudo o que o sistema antigo prometia" em uma lista explícita e contável. Uma migração não está concluída enquanto qualquer obrigação não tiver evidência.

### Chave de desligamento (kill switch)
Cada unidade migrada mantém uma chave que reverte a execução para o runtime original se surgirem regressões. Isso preserva a opção de voltar atrás a baixo custo, de modo que um porte ruim é um rollback, e não um incidente. A abordagem corresponde à ideia de arquitetura como opções de comprar uma escolha reversível.

### Etapa de remoção (lift)
Quando o tráfego de fallback chega a zero e cada obrigação comportamental passa, uma etapa final de remoção elimina a dependência do runtime legado. A remoção é o único movimento irreversível, e o artigo a condiciona a evidências, e não a uma data no calendário.

## Evitando falsos positivos
Um portão de verificação só é tão bom quanto as suas entradas. Se os casos gravados forem estreitos, um porte pode passar e ainda falhar em produção. Por isso, o harness amplia e controla o que grava.

### Captura de entradas a partir de fuzzing e de suítes de testes existentes
O gravador captura entradas de fuzzing sintético e de suítes existentes como Jest ou pytest. O fuzzing cobre valores incomuns; os testes existentes codificam o que a equipe já acredita ser importante. Usar as duas fontes oferece cobertura mais ampla do que qualquer uma isoladamente.

### Relógio determinístico e fixação de aleatoriedade
A lógica que depende de datas ou de números aleatórios produziria saídas diferentes a cada execução, criando falhas falsas. O harness fixa o relógio e os geradores de números aleatórios nas pontes JavaScript e Python, de modo que a mesma entrada gravada produza a mesma saída.

### Interceptação de efeitos colaterais
Valores de retorno puros não bastam. O gravador direciona webhooks HTTP de saída e tráfego SMTP por proxies locais substitutos, de modo que efeitos externos são capturados e comparados. Ele também despeja o banco SQLite após cada requisição, o que verifica se as mudanças de estado correspondem às do original.

## O portão de verificação
Os quatro comandos do bloco abaixo mostram o fluxo: analisar o projeto, gravar o comportamento a partir de seus testes, executar a aplicação sob gravação e então aplicar o portão ao porte.

```bash
rust-anything analyze .
rust-anything record --from-tests -- npx jest
rust-anything go -- node server.js
rust-anything gate
```

**O que isso faz:**
- `analyze .` inspeciona o projeto para planejar a migração antes de qualquer código ser gerado ou gravado.
- `record --from-tests -- npx jest` captura entradas e saídas executando a suíte Jest existente sob o gravador.
- `go -- node server.js` executa a aplicação real sob gravação, de modo que tráfego semelhante ao de produção também é capturado.
- `gate` é o ponto de decisão: compara o porte com cada gravação e falha o build em qualquer divergência.

### Critérios de aprovação do portão
Um porte passa pelo portão apenas quando cada caso gravado coincide em stdout, stderr, códigos de saída e tipos de erro. Coincidir apenas no stdout deixaria passar regressões de caminhos de erro, então os critérios cobrem toda a superfície observável de cada execução.

### Verificações anticolagem
O portão também impõe qualidade ao Rust: execuções limpas de `cargo fmt`, `clippy` e `cargo test`. Varreduras automatizadas rejeitam blocos `unsafe` não verificados, funções com stub e tabelas de consulta fixas copiadas de respostas gravadas. Essas varreduras barram o atalho mais tentador: um porte que memoriza as respostas do teste em vez de implementar o comportamento.

> ❌ **Antipadrão — respostas de replay fixas no código:** um porte que devolve saídas gravadas a partir de uma tabela de consulta em vez de calculá-las. **Por que as pessoas fazem isso:** ele passa no portão rapidamente quando as gravações são o único alvo. **Consequência:** o porte falha na primeira entrada que não foi gravada. **Correção:** o portão varre o código, detecta esse padrão e o rejeita; o porte precisa implementar o comportamento.

### Teste de software como teste de aceitação
O portão é uma forma de teste de software aplicada em nível de sistema: as execuções gravadas são a suíte de aceitação, e o porte precisa passar nela por completo. A diferença em relação a testes comuns é que ninguém escreveu essas expectativas à mão para o código novo.

## Benchmarks: de onde vêm os ganhos de vazão
O artigo relata vários ganhos expressivos, e vale separar as causas.

Em uma carga de formatação com 59 arquivos, um porte parcial do Prettier para Rust coincidiu, byte a byte, em 17.224 de 17.224 execuções gravadas. O tempo de execução da CLI caiu de 3,63 segundos para 0,20 segundo, em grande parte por eliminar o custo de inicialização do Node.js. Boa parte do ganho vem de não iniciar um runtime a cada invocação.

Uma versão elevada do json-server passou em 514 casos HTTP gravados. A vazão com 50 conexões simultâneas subiu de 19.700 para 115.000 requisições por segundo. O porte da libavutil do FFmpeg em 10 crates coincidiu em 226.447 chamadas C gravadas.

### Custo de inicialização do Node.js
Em invocações curtas de CLI, o custo fixo de iniciar o runtime pode dominar o tempo total. Eliminar esse custo gera um ganho relativo grande mesmo quando o trabalho em si não muda. Trata-se de um tipo de ganho diferente de algoritmos mais rápidos.

### Agrupamento (batching)
O agrupamento é a técnica que faz as travessias de fronteira compensarem, como mostra a próxima seção. O trabalho é reunido em uma única chamada, de modo que o custo fixo da travessia é pago uma vez, e não por item.

## Benchmarks: onde atravessar a fronteira de linguagem custa
O mesmo conjunto de benchmarks documenta as ressalvas. Atravessar fronteiras de linguagem adiciona um custo mensurável.

Na biblioteca de máscara de entrada Maskito, agrupar 10.000 entradas numéricas deu um ganho de 30 vezes em todos os núcleos. Invocações de chamada única foram mais lentas do que o compilador just-in-time do V8: a correspondência de padrões de telefone rodou a 0,54 vez e a interpretação de datas a 0,59 vez da velocidade do V8. O artigo atribui a perda aos custos de serialização da FFI.

### Custo de serialização da FFI
Cada chamada paga para converter argumentos e resultados entre os dois runtimes. Quando o trabalho por chamada é pequeno, essa conversão pode exceder o tempo que o próprio trabalho leva. A lição é medir a unidade de travessia, e não apenas a velocidade do código portado.

### Vazão versus latência
O agrupamento melhora a vazão, o número de itens concluídos por unidade de tempo. Ele não melhora a latência de uma requisição, que pode piorar se ela esperar um lote se completar. Um porte deve ser escolhido com base na métrica pela qual o sistema é de fato avaliado.

> ❌ **Antipadrão — travessia de fronteira item a item (implícito nos benchmarks):** chamar o Rust uma vez para cada pequeno item vindo do runtime original. **Por que as pessoas fazem isso:** o ponto de chamada é simples e o porte parece correto isoladamente. **Consequência:** o custo de serialização pode tornar a chamada mais lenta do que o código original compilado com JIT, como mostram os resultados de 0,54 e 0,59. **Correção:** mover o laço para dentro da fronteira, de modo que muitos itens atravessem em uma única chamada.

## Recepção da comunidade
O artigo relata uma discussão mista depois que o projeto foi publicado na comunidade r/coolgithubprojects do Reddit. Vários profissionais elogiaram a arquitetura incremental strangler fig, as chaves de desligamento por unidade e o mock de efeitos colaterais como salvaguardas práticas para refatoração em sistemas legados (brownfield).

Outros engenheiros levantaram objeções. Programadores de sistemas questionaram a migração de bases maduras em C, nas quais o acesso a registradores de hardware ainda exige Rust unsafe. Outros observaram que espelhar as fronteiras de função legadas uma a uma pode manter uma estrutura orientada a objetos subótima, em vez de migrar para um Rust idiomático e orientado a dados.

> ❌ **Antipadrão — porte um a um:** traduzir diretamente para Rust cada função legada e sua fronteira. **Por que as pessoas fazem isso:** isso mantém simples o mapeamento de verificação e fácil de revisar o diff. **Consequência:** a arquitetura orientada a objetos antiga se transfere para o Rust, e o porte deixa de entregar os benefícios de desempenho e de design que deveria trazer. **Correção (sugestão dos críticos, não uma regra declarada no artigo):** manter o comportamento gravado como contrato, mas reprojetar a estrutura interna em torno de um Rust orientado a dados.

O projeto é distribuído sob licença MIT e está disponível pelo Cargo, npm, Homebrew, Scoop e Nix, de modo que equipes podem avaliar extensões nativas incrementais com pouca configuração.

## 🧠 Modelos mentais
### Comportamento como especificação
**O modelo:** as gravações de execuções reais são a especificação da migração, e o código novo está correto na medida em que as reproduz. Um revisor pergunta "qual caso gravado este código passa?" em vez de "isto parece com o código antigo?".
**Como aplicar:** antes de a migração começar, decida quais execuções gravar (testes, fuzzing, tráfego ao vivo) e trate esse conjunto como o contrato que o porte deve cumprir.

### Migração reversível
**O modelo:** migre uma unidade por vez atrás de uma entrada, mantenha uma chave de volta para o original em cada unidade e remova o runtime legado somente quando nenhum tráfego chegar a ele e cada obrigação estiver comprovada.
**Como aplicar:** torne cada troca reversível primeiro, e faça a remoção final depender do tráfego de fallback medido e de evidências, e não de uma data.

## 🔑 Principais conclusões
- O portão exige 100% de paridade comportamental em stdout, stderr, códigos de saída e tipos de erro, para cada caso gravado, antes da implantação.
- O Rust Anything delega a geração de código a agentes de programação externos e mantém perfilamento, FFI e verificação no harness.
- Aplicações completas migram por trás de um binário Rust de entrada que recorre ao runtime original para caminhos não portados.
- Cada unidade migrada mantém uma chave de desligamento, e o runtime legado só é removido depois que o tráfego de fallback chega a zero.
- Agrupar 10.000 entradas numéricas deu um ganho de 30 vezes, enquanto chamadas FFI isoladas rodaram a 0,54 e 0,59 vez da velocidade JIT do V8.
- Alguns dos maiores ganhos vêm da eliminação do custo de inicialização do runtime, e não de código mais rápido.
- Críticos argumentam que portes um a um levam designs legados orientados a objetos para o Rust, e que Rust unsafe ainda é necessário para o acesso a registradores de hardware em parte do código C.

## 🏛️ Para o Kenji
Esta é a sua interpretação, não a do autor. O padrão se encaixa no trabalho de um arquiteto em um parque brownfield: o portão de comportamento gravado é um controle reutilizável que poderia fazer parte de um processo de governança de modernização para qualquer mudança de linguagem, não apenas Rust. A questão que isso levanta para o seu trabalho de portfólio é quais das suas obrigações legadas (interfaces, rotas, caminhos de erro, efeitos colaterais) você realmente conseguiria enumerar e comprovar antes de aprovar uma migração.

## 📚 Plano de leitura
### Do artigo
- [Repositório do Rust Anything no GitHub](https://github.com/erkamyaman/rust-anything) — o código-fonte do harness, a documentação da CLI e dos benchmarks, para você julgar as afirmações por conta própria.
- [Discussão no Reddit em r/coolgithubprojects](https://www.reddit.com/r/coolgithubprojects/comments/1xygs6n/) — o debate entre profissionais sobre portes um a um e código unsafe em migrações de C.
### Para ir além
- Padrão strangler fig de migração — o padrão original e suas variantes para substituição incremental de sistemas legados.
- Teste diferencial — comparar implementações antiga e nova com as mesmas entradas, a técnica central por trás do portão.

## 🔗 Conceitos
- [Agente de IA](/pt-br/concepts/ai-ml/ai-agent.md)
- [Harness de agente](/pt-br/concepts/ai-ml/agent-harness.md)
- [Model Context Protocol (MCP)](/pt-br/concepts/ai-ml/model-context-protocol.md)
- [Migração strangler fig](/pt-br/concepts/architecture/strangler-fig.md)
- [Arquitetura como opções](/pt-br/concepts/architecture/architecture-options.md)
- [Teste de software](/pt-br/concepts/software-engineering/software-testing.md)
- [Latência, vazão e latência de cauda](/pt-br/concepts/backend-systems/latency-throughput.md)
- [Teste diferencial](/pt-br/concepts/software-engineering/differential-testing.md)
- [Interface de função estrangeira (FFI)](/pt-br/concepts/software-engineering/ffi.md)
