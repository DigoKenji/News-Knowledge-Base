---
type: Article Summary
title: Quem diria que o Git um dia seria substituído
description: O design distribuído do Git assumia o ritmo humano; agentes de IA em escala precisam mover o estado pesado para servidores, com clientes buscando os arquivos sob demanda.
resource: https://medium.com/@hackernews/who-knew-git-would-one-day-be-replaced-6989857cf34d
tags:
- software-engineering
- distributed-system
- version-control-code-review
- ai-agent
- ci-cd
- caching
- database-dbms
- data-model
- multi-agent-orchestration
- structured-decision-model
- model-evaluation
- latency-throughput
- economies-of-speed
- context-engineering
- content-addressed-storage
- optimistic-concurrency
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-10T06:47:00-03:00'
sources:
- resource: https://medium.com/@hackernews/who-knew-git-would-one-day-be-replaced-6989857cf34d
  title: Who knew Git would one day be replaced
  author: Cissy
status: stable
source_url: https://medium.com/@hackernews/who-knew-git-would-one-day-be-replaced-6989857cf34d
source: Medium save
source_type: medium
published: '2026-11-08'
domain: software-engineering
concepts:
- distributed-system
- version-control-code-review
- ai-agent
- ci-cd
- caching
- database-dbms
- data-model
- multi-agent-orchestration
- structured-decision-model
- model-evaluation
- latency-throughput
- economies-of-speed
- context-engineering
- content-addressed-storage
- optimistic-concurrency
selected_by: saved-backlog
content: member-session
complete: 'yes'
notion_url: https://app.notion.com/p/432baf74172d81a5a9bbd1b7c9b1a2ab
lang: pt-br
translation_of: /notes/software-engineering/2026-12-10-who-knew-git-would-one-day-be-replaced.md
---

# Quem diria que o Git um dia seria substituído

## 🎯 Tese central
O design distribuído do Git assumia desenvolvedores humanos trabalhando em ritmo humano. Quando agentes de IA escrevem e testam código o tempo todo, o estado pesado (histórico, conteúdo dos arquivos, lógica de merge) precisa migrar para servidores centrais, e cada trabalhador busca apenas os arquivos de que precisa.

## 🧭 Por que o autor escreveu
O artigo começa com a decisão, relatada, da Anthropic de substituir o Git no seu principal repositório de código, e pergunta por que uma ferramenta que atende programadores há mais de vinte anos está com dificuldades agora. Se a tese estiver certa, toda ferramenta construída em torno do trabalho em ritmo humano (controle de versão, CI, detecção de segredos, depuração de dados de simulação) precisará ser redesenhada para uma carga de muitos trabalhadores de IA sempre ativos. O autor acrescenta que, para a maioria das equipes, o Git continua sendo uma escolha perfeitamente adequada.

## Parte 1: o Git foi feito para humanos que ficam offline
### Controle de versão distribuído
O Git é um sistema de controle de versão distribuído: cada clone guarda uma cópia completa do repositório, incluindo todo o histórico. O artigo diz que Linus Torvalds criou o Git em 2005, pensando nos desenvolvedores do kernel Linux. Um desenvolvedor pode copiar o repositório para um laptop e continuar editando, fazendo commits e revisando sem nenhuma rede, e depois enviar as mudanças para todos quando voltar a ficar online. Para humanos, esse modelo é conveniente, e por isso se manteve.

### Agentes de IA efêmeros
Muitas tarefas da Anthropic agora são entregues a agentes de IA que ficam conectados o tempo todo em salas de servidores. Esses agentes frequentemente rodam em espaços de trabalho temporários, terminam um job em poucos minutos, e então o espaço é desmontado. O próximo job precisa configurar o código novamente do zero. A analogia do artigo: querer olhar um problema em um livro didático, mas ter de carregar antes a coleção inteira de livros. Uma pessoa fazendo isso de vez em quando não é problema. Dezenas de milhões de idas e voltas desse tipo, sim.

> ❌ **Anti-padrão — cópia completa por job:** cada espaço de trabalho de curta duração começa copiando o repositório inteiro com todo o seu histórico. **Por que as pessoas fazem isso:** é o fluxo padrão do Git, e está correto para um humano com um único laptop. **Consequência:** os mesmos bytes são transferidos repetidamente, e o tempo de configuração domina um job que, em si, leva minutos. **Correção:** manter o histórico em um servidor e buscar apenas os arquivos que um job precisa, apoiado por caches próximos aos trabalhadores.

## Parte 2: os números de escala
O artigo cita números divulgados pela Anthropic. Em maio de 2026, em média cerca de 2.500 mudanças de código eram integradas por dia. Em setembro, esse número já ultrapassava 30.000. Cada mudança é verificada pelo sistema automatizado de testes, que extrai o código do repositório, e isso aconteceu cerca de 25 milhões de vezes por dia. O artigo chama isso de integração contínua (CI), que ele descreve como "correção automática de lições de casa".

O histórico da branch principal do repositório fica perto de 100 GB, e até uma cópia de trabalho compactada passa de 25 GB. Se uma cópia completa fosse buscada toda vez, o tráfego teórico ultrapassaria 600 PB por dia, mais de seiscentos milhões de GB. O artigo deixa explícito que esse é um número hipotético de "download completo a cada vez". A Anthropic já havia reduzido a carga baixando menos, buscando arquivos parciais, criando snapshots e adicionando servidores espelho. A sincronização repetida e a manutenção, mesmo assim, ficavam cada vez mais difíceis.

> 🔎 Contexto adicional: 25 GB multiplicados por 25 milhões de buscas dá cerca de 625 PB, o que é consistente com a estimativa do artigo de "mais de 600 PB". O ponto é que o tráfego cresce com o número de mudanças multiplicado pelo tamanho do repositório, então as duas curvas de crescimento se compõem.

### Integração contínua (CI)
O CI executa uma passagem automatizada de build e testes em cada mudança integrada, então o número de mudanças define o número de checkouts. No exemplo do artigo, escrever código mais rápido transforma o CI de um processo em segundo plano em um problema de tráfego e de capacidade. A etapa de checkout é a que se multiplica.

### Caches e espelhos em camadas
Caches e espelhos foram adicionados camada por camada, e o esquema de distribuição original ainda precisava de sincronização repetida. Cada camada extra adiciona trabalho de manutenção, mas não elimina o problema básico, que é cada trabalhador manter e atualizar a sua própria cópia do repositório inteiro.

## Parte 3: Scion, levando o trabalho pesado para o servidor
A Anthropic montou uma equipe de 7 pessoas que, com a ajuda do Claude, passou 5 meses construindo uma nova ferramenta chamada Scion, e concluiu a migração do repositório principal de código. A ideia central é simples: como a IA está sempre online, ela não deveria precisar carregar o repositório inteiro. Os registros de histórico e a lógica de merge migram para um servidor central. Do lado da IA, ficam apenas os arquivos necessários e um pequeno cache. Para saber a diferença entre duas versões, um trabalhador pergunta ao servidor, em vez de baixar o repositório inteiro antes.

### Histórico no servidor e arquivos sob demanda
Nesse design, o cliente é enxuto. O servidor é dono do histórico e do trabalho de merge, e o cliente busca arquivos individuais quando um job precisa deles. Um diff entre duas versões é uma pergunta ao servidor, não um motivo para clonar tudo. Isso é o inverso do modelo do Git, em que cada clone carrega o histórico completo.

### Registros de mudanças e armazenamento de conteúdo separado
O registro de mudanças do Scion informa quais arquivos mudaram em relação à versão anterior. O conteúdo dos arquivos em si é armazenado separadamente e localizado por meio de um identificador. O log de mudanças, portanto, continua pequeno, e o conteúdo volumoso fica em um armazenamento que pode ser lido sob demanda.

### Concorrência otimista na versão principal compartilhada
Muitos trabalhadores de IA podem enviar mudanças ao mesmo tempo. Na hora de atualizar a versão principal compartilhada, o sistema verifica se a versão que está sendo atualizada ainda é a que quem enviou viu por último. Se outra pessoa já a alterou, o sistema não sobrescreve simplesmente o trabalho dela. Como a checagem acontece no momento do commit, nem todos os escritores precisam formar uma única fila longa do início ao fim.

> ❌ **Anti-padrão — sobrescrita cega de estado compartilhado:** um escritor atualiza a versão principal compartilhada sem verificar a base em que começou. **Por que as pessoas fazem isso:** é o caminho de código mais simples, e conflitos parecem raros quando há poucos escritores. **Consequência:** com muitos escritores concorrentes, uma atualização apaga em silêncio a de outro. **Correção:** registrar a versão-base em cada mudança, e rejeitar ou rebasear a atualização quando a base já não estiver atual.

### Dados de consulta para histórico e blame
Perguntas como "quem mudou esta linha" ou "como era este arquivo antes" são respondidas por dados de consulta separados. Parte deles é calculada antecipadamente e parte sob demanda. O sistema evita varrer o registro inteiro do zero a cada pergunta.

### Cache em três níveis e conteúdo imutável
O cache é consultado em três etapas: primeiro na mesma máquina, depois na mesma região, e só se o conteúdo realmente não existir o pedido vai para o backend. O conteúdo armazenado nunca é modificado de novo, então tarefas posteriores podem reutilizá-lo com segurança. O comunicado oficial relatou uma taxa de acerto de cache acima de 99%, ou seja, a maioria das leituras é atendida por dados próximos e já prontos.

Os resultados, segundo o artigo: em comparação com o esquema original de espelhamento do Git, os requisitos de CPU e memória da infraestrutura relacionada caíram para cerca de 1/200. A busca de código passou de minutos para segundos. A mudança liberou cerca de um quarto da capacidade de CPU do CI.

O artigo faz uma ressalva. O serviço central precisa se manter estável e online o tempo todo. O Scion foi construído sob medida para a combinação de IA escrevendo código com alta frequência e um repositório massivo, e, para a maioria das equipes, o Git continua sendo a escolha certa.

> 🔎 Contexto adicional: armazenamento endereçado por conteúdo significa que os dados são guardados e localizados por um identificador derivado do próprio conteúdo, e é por isso que conteúdo que nunca muda pode ser armazenado em cache sem necessidade de invalidação.

## Parte 4: BTTF, tornando consultáveis as formas de onda de chips
Antes de um chip ir para produção, engenheiros o simulam e registram quais sinais estão em 0 ou em 1 em cada momento. Plotado, isso vira um conjunto de formas de onda. O artigo chama isso de "livro-razão de execução" do chip, e, em projetos complexos, ele pode chegar a dezenas de GB, ou mesmo a um TB. Uma pessoa consegue examinar um gráfico e voltar e avançar nele. Uma IA não consegue ler o registro inteiro como se fosse um artigo, porque a quantidade que ela consegue manter de uma vez é limitada e enche rápido.

Pesquisadores de instituições como a Columbia University e o Google DeepMind propuseram o BTTF. A abordagem é organizar o registro primeiro em um banco de dados SQLite e então fazer a IA consultá-lo com perguntas específicas em SQL. A pergunta-exemplo do artigo é "entre os segundos 100 e 105, qual sinal teve um problema?". A IA transforma a pergunta em uma consulta, o banco devolve apenas o punhado de registros relevantes, e a IA decide o que checar a seguir. A analogia é procurar a nota de um aluno em vez de ler todas as provas da escola.

> ❌ **Anti-padrão — carregar o registro inteiro no contexto do modelo:** colar o log bruto de formas de onda no prompt e pedir ao modelo que encontre a anomalia. **Por que as pessoas fazem isso:** não exige infraestrutura extra e parece o caminho mais simples. **Consequência:** o contexto se enche rápido e o modelo não consegue raciocinar de forma confiável sobre o trace inteiro. **Correção:** indexar os dados em um banco de dados e deixar o modelo fazer perguntas restritas que devolvam apenas as linhas relevantes.

### Banco de dados como índice de um registro
Um banco de dados é um registro eletrônico construído para buscas rápidas, e SQL é a linguagem usada para fazer perguntas a ele. A abordagem funciona porque a IA não precisa manter os dados. Ela mantém a pergunta e as poucas respostas que voltam.

> 🔎 Contexto adicional: SQLite é um banco de dados embutido e pequeno que guarda um banco inteiro em um único arquivo, o que facilita distribuí-lo junto com um conjunto de dados de formas de onda.

### Um modelo de dados baseado em mudanças
Uma tabela registra como cada sinal se chama e a qual parte pertence. Outra registra quando ele mudou para qual valor. As duas tabelas são ligadas por um ID. Se um registro diz que o sinal passou a 1 em 10 segundos e a 0 em 20 segundos, então em 15 segundos ele continua em 1. Nenhum registro novo entre duas entradas significa nenhuma mudança. Isso não deve ser lido como dado ausente. O artigo também alerta que as consultas precisam combinar corretamente IDs de sinal, unidades de tempo e a versão do projeto do chip, para não puxar dados do registro errado.

### Distinguir "sem mudança" de "desconhecido"
Este é o ponto sutil para um modelo ou um engenheiro. A ausência de um registro é uma afirmação ("o valor se manteve"), e a ausência de dados é outra afirmação ("não sabemos"). Misturar as duas coisas produz respostas erradas com confiança, e por isso o artigo insiste nessa distinção.

### Papéis especializados de agentes
O BTTF divide o trabalho entre várias IAs. Uma decompõe a pergunta. Outra consulta o registro. Outra faz a checagem cruzada com o projeto do chip. Outra revisa em busca de erros, como consultar o tempo errado ou deixar de incluir resultados. Quando o estado de um sinal não está claro, o sistema volta no tempo para descobrir onde o problema começou.

### Resultados medidos
O artigo relata estes números experimentais. O banco de dados caiu de 1420 MB para 395 MB. O tempo de consulta caiu de cerca de 410,5 milissegundos para 94,8 milissegundos. A avaliação usou 4,2 GB de dados de formas de onda, 18.450 sinais e 150 perguntas anotadas por especialistas, e chegou a uma acurácia de execução de consultas de 95,33%.

> 🔎 Contexto adicional: "acurácia de execução de consultas" normalmente significa a parcela das consultas geradas que devolvem o resultado correto. O artigo não define o termo além disso, então trate a métrica exata como a definição dos autores.

## Parte 5: GitHub, um modelo estreito para detecção de segredos
Programas costumam usar chaves secretas, que funcionam como uma senha de acesso a um serviço. Se uma vaza, alguém pode se passar pelo dono. O GitHub precisa ajudar desenvolvedores a encontrar essas chaves que foram commitadas por acidente no código. A dificuldade é que uma string de aparência aleatória pode ser um segredo real, um exemplo de teste ou apenas um checksum.

O pipeline anterior primeiro procurava strings suspeitas pelo formato e depois pedia a um modelo de linguagem de uso geral que julgasse pelo contexto. Funcionava, mas, ao longo de um dia, o tempo de espera e os custos somavam algo significativo. O GitHub manteve a triagem baseada em formato e passou a etapa de julgamento para um modelo especialmente treinado chamado ModernBERT. O modelo analisa a string, os nomes de variáveis, a localização do arquivo e o código ao redor, e decide se ela parece uma chave secreta real. Ele não precisa escrever uma explicação palavra por palavra, como faria um modelo de chat.

> 🔎 Contexto adicional: o ModernBERT é um modelo de linguagem do tipo encoder, que produz uma classificação ou uma pontuação em vez de texto livre, e por isso se encaixa em uma decisão de sim ou não.

> ❌ **Anti-padrão — modelo de chat de uso geral como juiz de cada candidato:** enviar cada string suspeita a um LLM geral para um veredito em texto livre. **Por que as pessoas fazem isso:** é flexível e não exige treinamento. **Consequência:** o tempo de espera e o custo de servir o modelo crescem com o volume, e a saída é mais do que a decisão precisa. **Correção:** manter um filtro barato de formato à frente, e usar um modelo estreito que devolva uma decisão estruturada.

### Rede ampla, olhar atento, depois a decisão
O fluxo de varredura tem três etapas: lançar uma rede ampla em busca de pistas, examinar as pistas de perto e então decidir se emite um alerta ou ignora. Cada etapa é mais barata que a seguinte, então o modelo caro só vê os poucos candidatos que sobrevivem ao filtro.

### Resultados
Em testes offline, a medida de precisão dos relatórios melhorou 13%, e a medida de quantas chaves secretas reais são encontradas melhorou 19%. Em experimentos ao vivo, a mediana do tempo de varredura após o upload do código caiu 86%, e o custo de servir o modelo caiu mais de 98%.

> 🔎 Contexto adicional: o artigo não nomeia as duas métricas offline. Elas correspondem, de forma aproximada, a precisão (os alertas são reais?) e recall (quantas chaves reais são encontradas).

## Parte 6: o fio condutor
O artigo une as três histórias. Quanto mais rápido a IA escreve código, mais facilmente as etapas seguintes se tornam gargalos: buscar código, verificar problemas, rodar testes. Ferramentas projetadas para o ritmo do trabalho humano agora precisam lidar com um enxame de trabalhadores de IA que nunca param e trabalham em paralelo. Se o tempo economizado pelos programadores vira bom software entregue aos usuários ainda depende de o restante do pipeline conseguir acompanhar. Todo um conjunto de ferramentas familiares e centradas em humanos agora precisa ficar mais eficiente na era da IA.

## 🧠 Modelos mentais
### Busque a resposta, não a biblioteca
**O modelo:** um agente deve receber os poucos registros que respondem à sua pergunta, e não todo o corpo de dados de que ele possa precisar.
**Como aplicar:** ao projetar uma ferramenta que um agente vai chamar, pergunte qual é a menor resposta útil, e se os dados podem ser indexados para que a resposta seja barata de buscar.

### Conteúdo imutável pode ser armazenado em cache sem restrições
**O modelo:** conteúdo que nunca é modificado pode ser compartilhado e reutilizado sem invalidação, então os caches continuam corretos e as taxas de acerto continuam altas.
**Como aplicar:** armazene o conteúdo sob um identificador derivado dele, e mantenha o estado mutável (como o ponteiro para a versão principal atual) em um lugar separado e pequeno.

### Verifique a base antes de escrever
**O modelo:** muitos escritores concorrentes podem compartilhar um mesmo estado se cada escrita declarar a versão sobre a qual foi construída e for rejeitada quando essa versão estiver desatualizada.
**Como aplicar:** anexe a versão-base a cada atualização, e falhe ou rebaseie a atualização em caso de conflito, em vez de enfileirar todos os escritores atrás de um lock.

### Modelo estreito para uma decisão estreita
**O modelo:** um modelo pequeno treinado para uma decisão é mais barato e mais rápido do que um modelo geral solicitado a raciocinar sobre a mesma decisão a cada vez.
**Como aplicar:** coloque primeiro filtros determinísticos baratos, depois um classificador especializado, e reserve o modelo geral para os casos que o modelo estreito não consegue resolver.

## 🔑 Principais conclusões
- O modelo distribuído do Git assume humanos com conectividade ocasional. Fluxos de cópia completa por job quebram quando agentes de IA iniciam tarefas o tempo todo em espaços de trabalho de curta duração.
- Segundo os números da Anthropic citados no artigo, as mudanças integradas subiram de cerca de 2.500 por dia em maio de 2026 para mais de 30.000 em setembro, com cerca de 25 milhões de puxadas de código para CI por dia.
- O Scion move o histórico e o merge para um servidor central, mantém o cliente restrito aos arquivos necessários mais um pequeno cache, e relata uma taxa de acerto de cache acima de 99%.
- Conteúdo armazenado imutável e uma verificação de versão-base permitem que muitos escritores atualizem um estado compartilhado sem uma fila global.
- Indexar o log de simulação de um chip em SQLite permite que uma IA recupere alguns registros relevantes em vez de ler o registro inteiro. Em um experimento, o tempo de consulta caiu de cerca de 410,5 ms para 94,8 ms.
- O GitHub manteve o filtro barato de formato e substituiu o juiz LLM geral por um modelo estreito. O artigo relata uma queda de 86% no tempo mediano de varredura e uma queda de mais de 98% no custo de servir o modelo.

## 🏛️ Para o Kenji
Esta é a sua interpretação, não a do autor. O padrão a extrair daqui é que a unidade de custo muda quando quem produz o trabalho é um agente. Controle de versão, CI, busca e armazenamento de logs foram dimensionados para o ritmo humano, então cada um se torna candidato a estado no servidor, cache e modelos estreitos. Uma pergunta que isso levanta: nos sistemas que você governa, quais ferramentas foram dimensionadas para acesso em ritmo humano, e quem é dono da decisão de capacidade quando o tráfego de agentes chegar muitas vezes mais rápido?

## 📚 Plano de leitura
### Do artigo
- [Redesigning source control at Anthropic](https://www.anthropic.com/research/redesigning-source-control) — o relato principal do design e da migração do Scion, que o artigo resume.
- [GitHub: Detecting leaked secrets with a dedicated model](https://github.blog/ai-and-ml/githubs-model-for-secret-detection-finding-more-secrets-with-less-noise/) — a fonte do fluxo de triagem com ModernBERT e das suas métricas.
- [BTTF: A research paper on having AI query chip simulation waveforms](https://arxiv.org/abs/2610.06790) — o artigo por trás dos resultados com SQLite, multiagentes e acurácia.
### Para aprofundar
- Modelo de objetos interno do Git — como o conteúdo é armazenado e identificado, o que explica por que a separação entre registros de mudanças e conteúdo no Scion é um afastamento deliberado.
- Controle de concorrência otimista — como bancos de dados detectam escritas conflitantes no momento do commit, em vez de usar locks.
- Avaliação de sistemas text-to-SQL — como a acurácia de execução de consultas é medida em relação a perguntas anotadas por especialistas.

## 🔗 Conceitos
- [Sistema distribuído](/pt-br/concepts/backend-systems/distributed-system.md)
- [Controle de versão e revisão de código](/pt-br/concepts/software-engineering/version-control-code-review.md)
- [Agente de IA](/pt-br/concepts/ai-ml/ai-agent.md)
- [Integração contínua e entrega contínua (CI/CD)](/pt-br/concepts/software-engineering/ci-cd.md)
- [Cache](/pt-br/concepts/backend-systems/caching.md)
- [Banco de dados e SGBD](/pt-br/concepts/data/database-dbms.md)
- [Modelo de dados (relacional, documento, grafo)](/pt-br/concepts/data/data-model.md)
- [Orquestração multiagente](/pt-br/concepts/ai-ml/multi-agent-orchestration.md)
- [Modelo estruturado de decisão](/pt-br/concepts/ai-ml/structured-decision-model.md)
- [Avaliação de modelos e métricas](/pt-br/concepts/ai-ml/model-evaluation.md)
- [Latência, vazão (throughput) e latência de cauda](/pt-br/concepts/backend-systems/latency-throughput.md)
- [Economias de velocidade](/pt-br/concepts/software-engineering/economies-of-speed.md)
- [Engenharia de contexto](/pt-br/concepts/ai-ml/context-engineering.md)
- [Armazenamento endereçado por conteúdo](/pt-br/concepts/data/content-addressed-storage.md)
- [Concorrência otimista](/pt-br/concepts/data/optimistic-concurrency.md)
