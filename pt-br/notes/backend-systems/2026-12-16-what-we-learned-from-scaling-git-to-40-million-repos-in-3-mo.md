---
type: Article Summary
title: O que aprendemos ao escalar o Git para 40 milhões de repositórios em 3 meses
description: Dar a cada repositório Git o seu próprio Durable Object permite à Cloudflare escalar o Artifacts para 40 milhões de repositórios, e não para um único monorepo.
resource: https://blog.cloudflare.com/scaling-artifacts-to-40-million-repos
tags:
- backend-systems
- ai-agent
- sandboxed-execution
- least-privilege
- authentication-authorization
- scalability
- replication-partitioning
- caching
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-16T06:47:00-03:00'
sources:
- resource: https://blog.cloudflare.com/scaling-artifacts-to-40-million-repos
  title: What we learned from scaling Git to 40 million repos in 3 months
  author: Dhruvil Moradiya
status: stable
source_url: https://blog.cloudflare.com/scaling-artifacts-to-40-million-repos
source: Cloudflare
source_type: blog
published: '2026-12-10'
domain: backend-systems
concepts:
- ai-agent
- sandboxed-execution
- least-privilege
- authentication-authorization
- scalability
- replication-partitioning
- caching
- latency-throughput
- gc-pressure
- event-driven-architecture
- version-control-code-review
selected_by: theme
content: open
complete: 'yes'
lang: pt-br
translation_of: /notes/backend-systems/2026-12-16-what-we-learned-from-scaling-git-to-40-million-repos-in-3-mo.md
notion_url: https://app.notion.com/p/438baf74172d8191af0fcf94502f8984
---

## 🎯 Tese central
Dar a cada repositório Git o seu próprio Durable Object isolado e de thread única permite que a hospedagem escale para dezenas de milhões de repositórios pequenos e de curta duração, que é a carga que as plataformas agênticas criam, em vez de um único monorepo gigante.

## 🧭 Por que o texto foi escrito
A narrativa do setor é que o desenvolvimento agêntico vai empurrar todo mundo para um monorepo enorme, que milhares de agentes, desenvolvedores e runners de CI acessam ao mesmo tempo. A Cloudflare vê os clientes fazendo o oposto: eles criam um repositório para cada projeto, sessão de agente e tarefa. Se esse padrão estiver certo, as prioridades mudam para criação de repositório quase instantânea, isolamento estrito, custo zero quando ocioso e acesso programático rápido sem sandbox. O artigo explica como o Artifacts foi construído e reconstruído para esses objetivos.

## Introdução
A seção de abertura não tem título no original. Ela prepara o argumento: o Git está escalando mais rápido do que nunca, e o artigo diz que todo grande provedor responde com a mesma abordagem, rearquitetando o Git em torno de um monorepo massivo que milhares de agentes, desenvolvedores e runners de CI podem enviar e receber ao mesmo tempo. A Cloudflare vê seus clientes seguirem um caminho diferente com o Artifacts, seu produto de hospedagem Git.

Os números de escala vêm logo no início. Nos últimos 90 dias, o Cloudflare Artifacts cresceu cerca de 5x, para mais de 40 milhões de repositórios, com mais de 500,000 repositórios criados por dia e cerca de 1.5 bilhão de operações por mês. O Artifacts agora tem Disponibilidade Geral (GA) para todos os clientes da Cloudflare, inclusive os do plano gratuito. O artigo promete explicar como o sistema chegou a essa escala, o que foi aprendido e como a infraestrutura foi rearquitetada para a próxima onda de crescimento.

> 🔎 Contexto adicionado: O título "Introdução" foi acrescentado aqui porque a abertura original não tem cabeçalho.

### Escalabilidade de monorepo
A abordagem com a qual o artigo contrasta o Artifacts é um repositório muito grande que muitos clientes usam ao mesmo tempo. Segundo o artigo, todo grande provedor segue esse caminho. Escalá-lo significa fazer um repositório compartilhado sobreviver a um tráfego intenso e concorrente de push e pull.

> 🔎 Contexto adicionado: Um monorepo é um único repositório de controle de versão que contém muitos projetos ou serviços.

### Modelo de um repositório por tarefa
Em vez de uma base de código compartilhada, plataformas e agentes criam repositórios sob demanda: um por projeto, por sessão de agente e por tarefa. O artigo argumenta que isso muda o que se otimiza. Com dezenas de milhões de repositórios, é preciso criação quase instantânea, isolamento estrito entre repositórios, custo zero enquanto o repositório está ocioso e acesso programático rápido sem iniciar um sandbox. Os números de escala da abertura vêm todos desse modelo.

## Como são, na prática, os mais de 40 milhões de repositórios
O artigo descreve quatro padrões de carga. A criação de repositórios chega a até 750,000 novos repositórios em um único dia, em sua maioria de plataformas onde usuários começam projetos sob demanda. Esses repositórios são bem menores e de vida mais curta do que as bases de código tradicionais, com tamanho mediano de cerca de 120 KB.

Muitos projetos novos não começam vazios. Plataformas que usam o Artifacts fazem fork de repositórios mais de 60,000 vezes por dia, muitas vezes reutilizando o mesmo template inicial, à medida que usuários iniciam projetos ou agentes criam tarefas isoladas. Dois caminhos de acesso também concentram a maior parte do tráfego, descritos nas seções abaixo.

### Fazer fork de templates iniciais
Fazer fork copia um repositório de origem para que um novo projeto comece com o seu conteúdo. Nessa carga, o mesmo template inicial é copiado várias vezes, uma vez por novo usuário ou por tarefa de agente, e é por isso que o artigo conta os forks por dia (mais de 60,000). Shallow forks, abordados no fim desta nota, existem para casos em que não se quer copiar todo o histórico.

### Git dentro do sandbox
Dentro de um sandbox, agentes de programação ainda usam `git clone` e `git push` padrão. A razão do artigo é que todo modelo e ferramenta de desenvolvimento já conhece o Git, então o protocolo continua sendo a interface comum. Por isso, o Artifacts precisa servir o protocolo Git normal, além da sua própria API.

### Leituras pela API direta e pelos bindings do Workers
Fora do sandbox, a própria aplicação raramente precisa de um contêiner só para inspecionar um arquivo, renderizar uma árvore de diretórios ou verificar um commit. As chamadas diretas readFile, readTree e readCommit, disponíveis pela API e pelos bindings do Workers, cresceram mais de 200x desde o início de setembro, para mais de 30 milhões de operações por dia, com cerca de 42 ms de p50. Pode-se ler p50 como a mediana: metade das requisições termina mais rápido do que isso. Essas leituras agora são usadas por mais contas do que o `git pull`.

> ❌ **Anti-padrão — Iniciar um sandbox só para ler um arquivo:** subir um contêiner ou sandbox apenas para inspecionar um arquivo, renderizar uma árvore de diretórios ou verificar um commit. **Por que as pessoas fazem isso:** o sandbox é o único lugar onde todas as ferramentas Git já funcionam, então ele vira o caminho padrão. **Consequência:** o ponto do artigo é que a aplicação raramente precisa desse ambiente, então essas leituras pagam por capacidade que não usam. **Correção:** atender essas leituras com chamadas diretas, como readFile, readTree e readCommit, que consultam as tabelas armazenadas.

### Tokens por repositório
A maioria dos desenvolvedores mantém uma chave SSH ou um personal access token no notebook que destrava todos os repositórios aos quais têm acesso, e ele fica ali por meses. Com agentes autônomos, isso é arriscado. Se um sandbox for comprometido ou um agente sair do controle, ele não pode circular pelo projeto de outro usuário nem manter acesso depois que sua sessão termina. Por isso, cada sandbox precisa de um token próprio, de curta duração, preso a um único repositório e a mais nada.

O Artifacts incorporou tokens com escopo de repositório desde o início. A empresa hoje emite centenas de milhões deles por mês, o que torna a autenticação a segunda operação mais movimentada, atrás apenas das leituras.

> ❌ **Anti-padrão — Uma credencial de longa duração para todos os repositórios:** uma única chave SSH ou personal access token que destrava todos os repositórios e continua válida por meses. **Por que as pessoas fazem isso:** ela é configurada uma vez no notebook e continua funcionando em todo lugar, então nada pede uma mudança. **Consequência:** um sandbox comprometido ou um agente descontrolado pode alcançar projetos de outros usuários e mantém o acesso depois que a sessão termina. **Correção:** emitir um token de curta duração, com escopo em um único repositório, para cada sandbox.

## Todo repositório do Artifacts é um Durable Object
A equipe projetou o Artifacts para a escala da Cloudflare desde o primeiro dia. Dar a cada repositório um contêiner dedicado, ou manter réplicas quentes em file servers compartilhados para cada repo, é lento e caro demais quando se caminha para dezenas de milhões, e eventualmente bilhões, de repositórios. Por isso, cada repositório é sustentado pelo seu próprio Durable Object.

> ❌ **Anti-padrão — Um contêiner ou réplica quente por repositório:** dedicar um contêiner, ou manter réplicas quentes em file servers compartilhados, a cada repositório individual. **Por que as pessoas fazem isso:** a capacidade quente mantém cada repo responsivo desde a primeira requisição. **Consequência:** o artigo diz que isso é lento demais e caro demais com dezenas de milhões de repositórios. **Correção:** sustentar cada repositório com o seu próprio Durable Object.

### Durable Objects
Durable Objects são servidores leves de thread única, cada um com um banco SQLite embutido e privado. Qualquer um deles pode ser endereçado pelo nome a partir de qualquer ponto da rede global da Cloudflare. Quando inativos, custam apenas o armazenamento, rodam perto dos usuários em vez de em um único data center e escalam sem limite. O artigo afirma que essa combinação os torna uma escolha natural para gerenciar milhões, até bilhões, de repositórios Git.

> 🔎 Contexto adicionado: "Thread única" significa que cada objeto trata uma requisição por vez, então não precisa de locks em torno do próprio estado.

### Isolamento e ordenação por repositório
Como cada repositório tem seu próprio compute e banco SQLite, um push pesado em um repo nunca desacelera nem disputa recursos com outro. Como cada objeto trata as escritas uma por vez, cada push termina em ordem antes que o próximo comece. Quando dois agentes tentam atualizar o mesmo branch ao mesmo tempo, um tem sucesso e o outro é rejeitado de forma limpa. Leituras e escritas nunca saem de sincronia, e nenhum serviço de lock separado é necessário.

> 🔎 Contexto adicionado: Isso é, na prática, particionamento por repositório, com cada repo como um shard. O artigo não usa esse termo.

### Residência de dados por namespace
Se você fixar um namespace na UE ou nos EUA, cada repositório criado nele vira um Durable Object que vive e processa dados naquela jurisdição. A residência, portanto, segue o namespace sem um sistema separado. O artigo apresenta isso como nativo, não como um recurso extra.

### Colocando o Git nos Durable Objects
Cada Durable Object tem SQLite ligado diretamente ao seu compute. O Artifacts o usa como camada de armazenamento do Git, o que dá leituras locais rápidas, apoiadas por um cache em memória, e escritas duráveis assim que terminam. Ler um arquivo significa percorrer uma cadeia de consultas: do commit para a árvore de diretórios e daí para o arquivo. Com o SQLite no mesmo processo, cada consulta é uma leitura local instantânea, em vez de uma viagem de ida e volta pela rede.

Dentro do SQLite, a equipe armazena os objetos Git brutos e compactados lado a lado com tabelas SQL estruturadas para commits, árvores de diretório e histórico de commits. Clientes Git padrão fazem clone e push contra os objetos brutos como qualquer remote normal. Chamadas diretas como readFile e readTree consultam as tabelas SQL e retornam em cerca de 42 ms no p50, sem descompactar blobs Git brutos a cada requisição.

> 🔎 Contexto adicionado: Um blob é o conteúdo armazenado pelo Git para uma versão de um arquivo, e uma tree é a listagem de diretório que aponta para blobs e subtrees.

### Packfiles e pushes em streaming
Quando você executa `git push`, o Git reúne todos os seus commits e arquivos novos em um único fluxo compactado chamado packfile. O Artifacts não mantém esse fluxo na memória. À medida que as partes chegam, ele analisa e verifica cada objeto em tempo real e o salva no SQLite em pequenos lotes. As linhas recebidas ficam marcadas como ocultas enquanto o push ainda está em andamento, então nenhum leitor vê dados incompletos. Quando tudo chegou e as verificações mostram que nada está corrompido ou faltando, as linhas são marcadas como visíveis em lotes, sem copiar os dados do arquivo de novo.

> 🔎 Contexto adicionado: Um packfile é o formato único e compactado de transferência do Git para um conjunto de objetos, usado tanto no push quanto no fetch.

## Reescrevendo nosso motor Git de Zig para TypeScript
Quando o Artifacts foi lançado em abril, o motor Git, chamado gitty, era escrito em Zig e compilado para um binário WebAssembly de cerca de 100 KB. O motivo era o limite de memória de 128 MB dos Durable Objects. A equipe queria uma linguagem de baixo nível com gerenciamento manual de memória para analisar packfiles e resolver deltas dentro desse orçamento. O motor funcionou bem e levou o Artifacts pelas primeiras dezenas de milhões de repositórios.

À medida que o Artifacts crescia, a equipe aprendeu duas coisas. Primeiro, o que mais importava para ficar dentro de 128 MB não era a linguagem, e sim desenhar todo o caminho de push e fetch em torno de streaming verdadeiramente ponta a ponta. Quando um push flui direto para o SQLite, a memória que um repo precisa depende do tamanho de um único objeto, não do tamanho do push ou do repositório. Segundo, quanto mais rápido a equipe se movia, mais queria todo o Artifacts em uma só linguagem, para que as mesmas pessoas e ferramentas pudessem trabalhar na API, no protocolo Git e no armazenamento. A pergunta que tinham deixado de lado no lançamento era então se o gitty poderia ser reescrito em TypeScript, projetado em torno de streaming desde o primeiro dia, e ainda caber em 128 MB. Podia.

### Zig e WebAssembly (gitty)
O motor original era o gitty, escrito em Zig e compilado para um binário WebAssembly de cerca de 100 KB. O Zig foi escolhido pelo controle manual de memória, que a equipe julgou necessário para caber a análise e a resolução de deltas dentro do limite de memória de 128 MB dos Durable Objects.

> 🔎 Contexto adicionado: O Git armazena muitas versões de objetos como deltas em relação a um objeto base, então ler um objeto pode significar reconstruí-lo a partir de uma cadeia de deltas. WebAssembly é um formato binário compacto que pode rodar dentro do runtime do Workers.

### Design com streaming em primeiro lugar
A principal lição foi que o uso de memória deve ser limitado pelo tamanho de um objeto, não pelo push inteiro. Um push que flui direto para o armazenamento precisa de um conjunto de trabalho pequeno em cada momento, qualquer que seja o total. Foi isso que tornou a reescrita possível dentro do mesmo orçamento de memória.

### gitty-js
gitty-js é o novo motor. Ele é escrito em TypeScript e construído sobre as mesmas primitivas do Workers que o restante do Artifacts. Os pushes chegam por Web Streams padrão e são descompactados um chunk por vez para encontrar os limites dos objetos, verificar hashes e indexar commits e árvores. Objetos base são salvos usando exatamente os bytes compactados que o cliente enviou, o que evita o custo de recompactá-los. Os clones fazem o caminho inverso. A lista de objetos a enviar é gravada no SQLite em vez de ficar na memória, objetos armazenados são enviados byte a byte, e os dados são produzidos apenas na velocidade em que o cliente consegue lê-los.

> 🔎 Contexto adicionado: Web Streams é a API padrão para passar dados em partes entre um produtor e um consumidor. O gitty-js as usa para que um push grande nunca precise ficar inteiro na memória ao mesmo tempo.

### Garbage collection e contexto assíncrono
O motor deixa o garbage collector do V8 recuperar automaticamente os buffers temporários à medida que cada chunk termina. O `AsyncLocalStorage` acompanha o ID de staging temporário de cada push, aquele que mantém as linhas recebidas ocultas até o push ser concluído, através de etapas assíncronas, sem precisar passá-lo manualmente. Devolver o controle ao event loop entre os chunks permite que requisições de leitura se intercalem de forma limpa enquanto um push grande está em execução.

> 🔎 Contexto adicionado: AsyncLocalStorage é uma API que carrega um valor através de chamadas assíncronas, e o V8 é o motor JavaScript que executa o código e gerencia sua memória.

### Schema compartilhado e implantação lado a lado
O gitty-js compartilha as mesmas tabelas centrais de objetos e refs do motor Zig, com apenas mudanças aditivas no schema. A equipe lançou os dois motores lado a lado atrás de uma feature flag verificada em cada operação Git, e implantou o gitty-js em dezenas de milhões de repositórios sem migração de dados. Hoje todo o Artifacts roda em uma só linguagem.

> 🔎 Contexto adicionado: Uma feature flag é uma chave de execução que liga ou desliga um caminho de código sem novo deploy, o que permitiu que os dois motores rodassem lado a lado.

## Novidades do Artifacts
### Desenvolvimento local
Agora você pode desenvolver e testar o Artifacts localmente. Você pode criar repositórios, importar repositórios Git por HTTPS, emitir tokens de repositório e fazer clone ou push com Git na sua própria máquina antes de fazer o deploy na rede global da Cloudflare. Repositórios locais são separados dos repositórios implantados, então você pode testar mudanças sem tocar em dados de produção.

### Eventos do Artifacts
Repositórios locais emitem os mesmos eventos do Artifacts que a produção, em todo o ciclo de vida. Eles cobrem um repositório sendo criado, importado, feito fork ou excluído; código sendo enviado, clonado ou buscado; e um token de repositório sendo criado ou revogado. Isso permite testar Workflows orientados a eventos localmente, como rodar um agente de build ou revisão a cada `git push`, usando a mesma configuração de gatilho que você implanta em produção.

### Shallow fork
Um fork padrão copia o histórico Git inteiro, branches e tags. O artigo observa que às vezes você não quer isso. Uma plataforma pode querer que cada novo usuário comece de um template inicial sem o histórico completo de commits. Uma sessão de agente que é feita fork para tentar outra direção pode precisar apenas do seu ponto de partida. A nova API de shallow fork copia apenas a árvore de um commit de um repositório de origem para um repositório de destino vazio, como um único commit, sem histórico nem branches. Por padrão, mantém o autor original, o committer e a mensagem do commit. Você pode passar sua própria mensagem.

```bash
curl -X POST "https://api.cloudflare.com/client/v4/accounts/$ACCOUNT_ID/artifacts/namespaces/$NAMESPACE/repos/my-project/shallow-fork" \
  -H "Authorization: Bearer $API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "source": { "namespace": "'$NAMESPACE'", "name": "starter-template" },
    "commit": "9f2c1e7a4b8d3f6e0a1c5b9d2e7f4a8c3b6d1e0f",
    "message": "Initial commit from starter-template"
  }'
```

**O que isso faz:**
- A URL nomeia o repositório de destino, `my-project`, dentro do namespace em `$NAMESPACE`. O artigo descreve o destino como um repositório vazio.
- O cabeçalho `Authorization` carrega um token de API do tipo bearer, e o corpo JSON é enviado como `application/json`.
- O objeto `source` nomeia o repositório de template inicial no mesmo namespace, e `commit` é o hash completo de 40 caracteres do único commit cuja árvore será copiada.
- O campo `message` define a mensagem do novo commit. O artigo diz que o autor original, o committer e a mensagem são mantidos por padrão, então esse campo é a substituição.

### Artifacts, agora no plano gratuito do Workers
O Artifacts tem agora Disponibilidade Geral (GA) no plano gratuito, então você pode testá-lo hoje. O artigo apresenta esta comparação do que está incluído. A página de preços tem todos os detalhes.

| | Workers Free | Workers Paid |
|---|---|---|
| Operações | 1,000 por dia | Primeiras 10,000 por mês + $0.15 por 1,000 operações adicionais |
| Armazenamento | 100 MB no total (até 32 MB por repo) | Primeiro 1 GB por mês + $0.50 por GB-mês adicional |
| Repositórios (em breve) | Até 1,000 repositórios | Primeiros 100,000 por mês + $0.01 por repositório adicional |

As linhas finais convidam os leitores a criar com o Artifacts e mencionam que a equipe está contratando. Elas não fazem afirmações técnicas.

## 🧠 Modelos mentais
### Um único dono por repositório
**O modelo:** Cada parte do estado tem um único dono de thread única que trata suas escritas em ordem. Escritores concorrentes para a mesma coisa são serializados por esse dono, não por um serviço de lock compartilhado.
**Como aplicar:** Quando vários escritores podem disputar o mesmo recurso, coloque esse recurso atrás de um único dono. O escritor perdedor recebe uma rejeição limpa, em vez de um estado corrompido.

### Limite a memória pela maior unidade, não pelo total
**O modelo:** Quando a entrada é transmitida em streaming, a memória necessária depende do tamanho de um objeto, não do push ou do repositório inteiro.
**Como aplicar:** Processe as entradas como uma sequência de chunks e confira o orçamento de memória contra o maior item individual que você trata, não contra o tamanho total da entrada.

### Estágio oculto, depois publicação
**O modelo:** Escreva os dados recebidos em um estado oculto, verifique-os e depois torne-os visíveis em lotes. Os dados nunca são copiados de novo para a publicação.
**Como aplicar:** Para qualquer ingestão que não possa expor resultados parciais, escreva em um estado de staging que os leitores não enxergam, e só inverta a visibilidade depois que a verificação passar.

### O alcance de uma credencial é o seu raio de explosão
**O modelo:** Se uma credencial vazar ou for mal usada, o dano é limitado pelo que ela pode alcançar e por quanto tempo vive.
**Como aplicar:** Dê a cada sessão de agente um token que cubra um recurso e expire quando a sessão terminar, em vez de uma chave de longa duração para tudo.

## 🔑 Principais conclusões
- Hospedar para agentes significa milhões de repositórios pequenos e de vida curta, em vez de um monorepo. O Artifacts chegou a mais de 40 milhões de repositórios e cria mais de 500,000 por dia.
- Dar a cada repo o seu próprio Durable Object fornece compute e SQLite isolados e uma escrita por vez. Uma corrida no mesmo branch é resolvida rejeitando um dos escritores, sem serviço de lock.
- Os pushes são transmitidos para o armazenamento como linhas ocultas e só ficam visíveis depois da verificação. A memória então depende do tamanho de um objeto, não do tamanho do push.
- O motor foi reescrito de Zig para TypeScript (gitty-js) e ainda cabe no limite de 128 MB, porque o desenho foi construído em torno de streaming. A implantação não precisou de migração de dados.
- Todo sandbox recebe um token de curta duração com escopo em um único repositório. A autenticação é a segunda operação mais movimentada depois das leituras, com centenas de milhões de tokens por mês.
- Leituras de aplicação como readFile, readTree e readCommit são atendidas a partir de tabelas SQL em cerca de 42 ms no p50, então a maioria dos apps não precisa de um contêiner só para ler um arquivo.

## 🏛️ Para o Kenji
Esta é a sua interpretação, não a do artigo. O padrão de isolamento por repositório se mapeia para contextos delimitados (bounded contexts) e para a identidade por agente, em que o alcance de um agente comprometido é definido por design, e não por política. Muitas questões de governança de IA se reduzem a até onde as credenciais e os dados de um agente conseguem chegar. A pergunta que isso levanta para as suas próprias plataformas: qual é a menor unidade que pode ser isolada e revogada por conta própria, e o seu modelo de governança acompanha essa unidade?

## 📚 Plano de leitura
### Do artigo
O texto extraído do artigo não contém URLs para os seus links. Eles aparecem apenas como texto de link sublinhado para o guia de desenvolvimento local, os eventos do Artifacts, a API de shallow fork, o teste gratuito, a página de preços e a página de vagas. Nenhum link é escrito aqui, então nenhum é inventado.

### Para se aprofundar
- Cloudflare Durable Objects: o modelo de objetos de thread única com SQLite no qual o design de armazenamento se apoia.
- Formato packfile do Git: como o Git reúne objetos em um único fluxo compactado para push e fetch.
- WHATWG Web Streams: a API de streams em chunks que o gitty-js usa para pushes e clones.
- Node.js AsyncLocalStorage: carregar contexto por requisição entre etapas assíncronas sem passá-lo manualmente.

## 🔗 Conceitos
- [Agente de IA](/pt-br/concepts/ai-ml/ai-agent.md)
- [Execução em sandbox](/pt-br/concepts/security/sandboxed-execution.md)
- [Privilégio mínimo e defesa em profundidade](/pt-br/concepts/security/least-privilege.md)
- [Autenticação vs. autorização](/pt-br/concepts/security/authentication-authorization.md)
- [Escalabilidade (vertical e horizontal)](/pt-br/concepts/backend-systems/scalability.md)
- [Replicação e particionamento (sharding)](/pt-br/concepts/backend-systems/replication-partitioning.md)
- [Caching](/pt-br/concepts/backend-systems/caching.md)
- [Latência, throughput e tail latency](/pt-br/concepts/backend-systems/latency-throughput.md)
- [GC pressure](/pt-br/concepts/backend-systems/gc-pressure.md)
- [Arquitetura orientada a eventos](/pt-br/concepts/architecture/event-driven-architecture.md)
- [Controle de versão e revisão de código](/pt-br/concepts/software-engineering/version-control-code-review.md)
