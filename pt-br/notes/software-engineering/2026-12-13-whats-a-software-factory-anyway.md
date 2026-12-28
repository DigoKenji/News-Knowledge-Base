---
type: Article Summary
title: O que é uma “software factory”, afinal?
description: O autor defende que a onda de 'software factory' de 2026 é, em grande parte, apenas melhores ferramentas para desenvolvedores, depois de uma longa história de fábricas que fracassaram.
resource: https://newsletter.pragmaticengineer.com/p/what-is-a-software-factory
tags:
- software-engineering
- ai-agent
- agent-harness
- multi-agent-orchestration
- context-engineering
- human-in-the-loop
- ci-cd
- software-testing
- verification-tax
- automated-reasoning
- version-control-code-review
- software-requirements
- software-engineering
- observability
- sdlc
- software-factory
- ralph-loop
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-13T06:47:00-03:00'
sources:
- resource: https://newsletter.pragmaticengineer.com/p/what-is-a-software-factory
  title: What’s a “software factory” anyway?
  author: Gergely Orosz
status: stable
source_url: https://newsletter.pragmaticengineer.com/p/what-is-a-software-factory
source: Pragmatic Engineer
source_type: blog
published: '2026-12-08'
domain: software-engineering
concepts:
- ai-agent
- agent-harness
- multi-agent-orchestration
- context-engineering
- human-in-the-loop
- ci-cd
- software-testing
- verification-tax
- automated-reasoning
- version-control-code-review
- software-requirements
- software-engineering
- observability
- sdlc
- software-factory
- ralph-loop
- architecture-governance
selected_by: theme
content: open
complete: 'no'
lang: pt-br
translation_of: /notes/software-engineering/2026-12-13-whats-a-software-factory-anyway.md
notion_url: https://app.notion.com/p/435baf74172d81a28f63d64c7afc50c1
---

## 🎯 Tese central
A ideia de "software factory" reaparece desde 1968 e quase sempre fracassou quando significava produção centralizada e padronizada, enquanto a onda de "software factories" de 2026 é, na visão do autor, em grande parte melhores ferramentas de desenvolvimento e automação.

## 🧭 Por que o autor escreveu o texto
"Software factory" virou a expressão de 2026, depois que o autor quase não a ouvia antes deste ano. O artigo pergunta como seria uma software factory pragmática e se times e empresas precisam de uma. Se a tese se sustentar, você deve avaliar esses produtos pelas práticas de engenharia e pelas ferramentas que acrescentam, não pelo nome.

## Introdução e visão geral
O artigo original abre com uma promoção do The Pragmatic Summit (10 de fevereiro de 2027, San Francisco) e depois apresenta uma lista de sete tópicos. A lista é mantida aqui porque mostra a estrutura do artigo:

1. **Software factories, 1960s–2020.** A ideia de uma "máquina confiável" para software previsível e com bom custo-benefício foi tentada muitas vezes. A primeira "Software Factory" foi construída e abandonada em 1976. Na década de 2020, sistemas de CI/CD e testes já estavam perto dos objetivos de fábrica dos anos 1970.
2. **Início de 2026: Ralph loops e loop engineering.** Os agentes se tornaram programadores competentes no começo de 2026, e o foco passou para loops de longa duração e para o "loop engineering", um termo de vida curta.
3. **Em toda parte ao mesmo tempo: software factories desde meados de 2026.** Empresas como OpenAI, Ramp, Stripe e Uber descreveram suas próprias software factories, cada uma acrescentando sistemas agênticos a partes do ciclo de desenvolvimento.
4. **Fornecedores começam a vender software factories.** Fornecedores como Factory e Warp vendem fábricas opinativas e configuráveis que exigem muita customização. Fornecedores de controle de versão e de CI/CD devem acrescentar componentes de "fábrica" também.
5. **E se não existir "software factory"?** Lauren Tan, a contribuinte mais prolífica do Grok Bot, diz que o time dela chegou a 10.000 PRs por mês com rigor de engenharia, análise estática, verificação e métodos formais, e que a expressão deveria ser aposentada.
6. **Você deveria construir uma software factory?** Automação de tarefas como gerar correções de bugs funciona bem por meio de "dark loops", não pela construção de uma "dark factory".
7. **Ignorar a "fábrica" e focar em boa engenharia?** A ideia de fábrica saiu de moda nos anos 1970, quando a atenção se voltou para boas práticas de engenharia. O autor sugere que algo parecido pode acontecer de novo.

> 🔎 Contexto adicional: um PR (pull request) é uma proposta de alteração de código que outro engenheiro revisa antes de ser incorporada.

## 1. Software factories, 1960s–2020
A expressão é mais antiga do que sua fama atual. Ela existe há décadas, mas nunca esteve tão em evidência.

### Primeira menção de "software factory": 1968
O uso mais antigo conhecido está no artigo de 1968 "The economics of software production", do cientista da computação Bob Bemer. Ele descreveu uma software factory como um ambiente de programação em um computador, onde programas são construídos, verificados e usados inteiramente com as ferramentas desse ambiente. Ele também escreveu que uma fábrica "tem medidas e controles de produtividade e qualidade", e que registros financeiros são mantidos para custeio e cronograma, para que a gerência possa estimar a partir de dados passados.

Bemer propôs que seu empregador, a General Electric, construísse uma para reduzir a variabilidade dos programadores humanos. Sua proposta era de ferramentas e controles padronizados, com dados de eficiência e dados históricos usados para estimar custo e cronograma. Em resumo, ele queria melhores ferramentas para programadores e gestores e uma forma mais padronizada de construir software. A General Electric deixou o negócio de computadores em 1970, então essa visão nunca se concretizou ali.

### Uma "software factory" produzindo módulos
Alguns meses depois, Douglas McIlroy, programador e pioneiro do Unix, apresentou a palestra "Mass-Produced Software Components" na NATO Software Engineering Conference, em outubro de 1968. Tomando emprestado da indústria da construção, ele propôs dividir o software em módulos e ter uma fábrica produzindo-os como blocos de construção. Empresas poderiam vender módulos, e clientes escolheriam os que quisessem.

A recepção foi mista, com duas objeções principais:
- Reusabilidade: módulos que pudessem ser reutilizados em diferentes mainframes sem restringir os programadores pareciam difíceis de construir. Em 1968, microprocessadores ainda não existiam.
- Falta de camadas de abstração: a maior parte do software era então escrita em Assembly específico de máquina e dependia dos detalhes da própria máquina.

Em meados da década de 1970, as primeiras software factories já tinham sido construídas no Japão e nos EUA.

### Tentativas no Japão e nos EUA
A Hitachi construiu o que o artigo chama de primeira software factory, e ela funcionou surpreendentemente bem quando o foco passou para a prática de desenvolvimento em vez da automação. A Hitachi tinha três motivos: escassez de programadores no Japão, reclamações de clientes sobre bugs e gerentes corporativos que queriam mais controle sobre os custos de software. Ela padronizou como os programas eram projetados e treinou programadores e gestores.

Treinar programadores para seguir a prática padrão compensou. Em 1974, apenas 7% dos projetos estavam atrasados, contra 74% em 1970, uma melhora de cerca de dez vezes, e isso veio sem muita automação. No fim da década de 1970, a Hitachi investiu em ferramentas para projeto, documentação e controle de produção. A entrega não melhorou. Entre 1976 e 1985, a taxa de projetos atrasados ficou em cerca de 13–19%. Ainda é muito melhor que os 74% de 1970, mas pior que os 7% de 1974. O comentário do autor: a Hitachi parece ter chegado perto de vencer a máxima de que projetos de software sempre atrasam, principalmente treinando sua força de trabalho.

**A primeira software factory dos EUA foi construída na SDC.** A System Development Corporation, uma empreiteira do governo que abriu capital em 1970, criou e registrou "The Software Factory". O artigo de Michael A. Cusumano *Factory Concepts and Practices in Software Development* descreve seus três elementos: um conjunto integrado de ferramentas; procedimentos e políticas de gestão padronizados para projeto e implementação; e uma organização matricial que separava o projeto de sistema de alto nível, feito nos sites dos clientes, do desenvolvimento de programas, feito na fábrica.

O primeiro local a usá-la foi uma unidade de cerca de 200 programadores em Santa Monica, Califórnia. A fábrica foi construída entre 1976 e 1978 e foi bem-sucedida no início: 10 projetos passaram por ela e nove terminaram no prazo. O décimo, um sistema do Departamento de Polícia de Los Angeles (LAPD), a quebrou. Os engenheiros tinham pouco conhecimento do domínio policial, o escopo cresceu, e a análise de requisitos sozinha levou dois anos. Quando a especificação ficou pronta, o hardware da fábrica já estava desatualizado.

> ❌ **Anti-padrão — uma fábrica central para trabalho que seus engenheiros não entendem:** encaminhar todos os projetos por uma fábrica padronizada cujo pessoal não tem conhecimento do domínio. **Por que as pessoas fazem isso:** o relato do artigo sobre Hitachi e SDC aponta para o desejo de controle, previsibilidade e custo menor. **Consequência:** o projeto do LAPD atrasou dois anos em requisitos, e o hardware da fábrica estava obsoleto antes de o trabalho começar. **Correção:** como fez a SDC, aproxime os engenheiros de sistemas dos clientes e volte a equipes de projeto dedicadas. A SDC "voltou à sua antiga estrutura de job shop e criou uma equipe de projeto dedicada com as melhores pessoas disponíveis", e os trabalhos seguintes não usaram a estrutura de fábrica.

**Até a década de 1990, os sistemas de "software factory" tiveram dificuldade para entregar, e a boa prática de engenharia funcionou melhor.** Cusumano resumiu o que deu errado em cada empresa:
- A IBM teve dificuldade para coordenar e padronizar centros de programação espalhados pelo mundo, e para gerir grandes instalações com milhares de profissionais de software em um só lugar.
- A SDC desfez suas fábricas quando os engenheiros de sistemas tiveram dificuldade para especificar requisitos de aplicações desconhecidas.
- A Hitachi, no começo da década de 1970, não conseguiu reutilizar componentes nem adotar uma metodologia única para todos os tipos de software.
- Outras empresas japonesas tiveram problemas semelhantes. A Fujitsu deixou o pessoal da fábrica fazer mais trabalho de projeto, e a Toshiba teve de tolerar diferenças de prática entre departamentos, mesmo tendo colocado a P&D de processos de software ao lado da fábrica e focado em uma linha estreita de produtos.

> ❌ **Anti-padrão — uma metodologia para todo software:** impor um único processo padrão a todo tipo de software. **Por que as pessoas fazem isso:** a padronização é a promessa central da fábrica, como mostra o programa da Hitachi. **Consequência:** a Hitachi não reutilizou componentes e não chegou a uma metodologia para todos os tipos de software. **Correção:** os exemplos do artigo apontam para deixar espaço para variação. A Fujitsu devolveu o trabalho de projeto ao pessoal da fábrica, e a Toshiba aceitou diferenças entre departamentos.

**Avançando algumas décadas, a produção de software finalmente "amadureceu".** Até 2020, testes automatizados, integração contínua (CI) e entrega contínua (CD) eram comuns em Big Techs e startups. Um relatório de 2018 do Departamento de Defesa dos EUA sobre o estado das software factories afirmou que "as melhores práticas modernas de desenvolvimento de software comercial usam software factories". Ele as definiu como ferramentas que ajudam programadores a escrever código, verificá-lo contra padrões de estilo e outros requisitos, colaborar e construir, testar e documentar automaticamente o progresso. O relatório também citou como motores a automação em escala, o desenvolvimento contínuo, a computação mais barata, testes estáticos, dinâmicos e fuzz, e o open source.

> 🔎 Contexto adicional: CI significa que cada alteração é integrada à branch principal com frequência e verificada por um build e testes automatizados. CD significa que uma alteração verificada pode ser liberada automaticamente.

O autor lembra que os engenheiros de tecnologia não chamavam CI/CD e testes de "software factories" na época. O Departamento de Defesa pode ter visto o rigor de engenharia como equivalente a uma. A partir de cerca de 2022, quando surgiu a IA, o termo se espalhou rapidamente, à medida que apareciam formas de construir software com IA.

## 2. Início de 2026: Ralph loops e loop engineering
O autor começou a notar mais "software factory" quando os modelos de IA ficaram bons em escrever código e os desenvolvedores passaram a rodar vários agentes em paralelo. Como engenheiro com vários agentes, você se sente um gerente, e fica difícil acompanhar cada sessão. O próximo passo é perguntar se agentes podem verificar o trabalho uns dos outros e produzir software de forma autônoma enquanto o engenheiro está fora ou dormindo.

### Ralph loops: a ideia de que agentes podem construir software sozinhos
**A ideia de "agentes de IA construindo software por conta própria" começou com os Ralph loops.** Em meados de 2025, o engenheiro de software Geoffrey Huntley publicou "Ralph Wiggum as a software engineer". "Ralph" é nomeado em homenagem ao filho ingênuo do chefe de polícia em The Simpsons, que está sempre disposto a ajudar. Na engenharia, o Ralph serve para continuar empurrando o agente na direção certa. Huntley descreveu isso como "uma técnica", e, em sua forma mais pura, "um loop em Bash":

`while :; do cat PROMPT.md | claude-code ; done`

Ele disse que o Ralph "pode substituir a maior parte da terceirização na maioria das empresas em projetos greenfield", que "tem defeitos, mas eles são identificáveis e resolvíveis por meio de vários estilos de prompts", e que "a técnica é deterministicamente ruim em um mundo não determinístico."

O artigo expande a técnica em etapas: inicie o agente com um prompt que capture a tarefa e um objetivo; faça um plano de trabalho em que cada item tenha critérios de sucesso; depois entre em loop. Execute um item por loop, verifique se o objetivo foi atingido quando o agente terminar e, se não, reinicie o agente com uma janela de contexto limpa. Crie subagentes quando necessário.

> 🔎 Contexto adicional: uma "janela de contexto" é a quantidade de texto que um modelo consegue ver em uma chamada. Reiniciar com uma janela limpa significa que cada loop começa sem a bagunça do anterior.

### O método Ralph no início de 2026
O método Ralph decolou no começo de 2026, quando chegaram modelos de programação muito mais capazes, incluindo Opus 4.5 e GPT-5.2. Eles tornaram fácil dar a um agente uma tarefa ambiciosa, fazer um agente principal criar um plano e deixar subagentes implementarem as partes.

### Loop engineering: um modismo de vida curta
**"Loop engineering" foi um modismo por alguns meses neste ano.** O autor cobriu a tendência, que pode ter começado com um tuíte de Peter Steinberger, criador do OpenClaw. Ela desapareceu tão rápido quanto surgiu. O autor depois relatou o motivo:

> "O motivo pelo qual 'loop engineering' deixou de importar para a maioria dos devs é que os harnesses de IA são muito rápidos em 'resolver de uma vez' fluxos de trabalho mais complexos. Há um ano, era preciso uma leitura de 30 minutos de Geoffrey Huntley para entender a teoria dos Ralph loops, e os devs passavam horas montando seus próprios ambientes de loop. Depois, Codex, Claude Code e outros harnesses de IA construíram essa funcionalidade e a abstraíram atrás de um comando simples."

A maioria dos desenvolvedores não precisa mais saber sobre loops ou janelas de contexto, a menos que construa um harness ou precise de uma peça semelhante de infraestrutura do zero.

> ❌ **Anti-padrão — construir seu próprio ambiente de loop:** montar à mão a maquinaria de loop que um harness de programação agora oferece. **Por que as pessoas fazem isso:** antes de os harnesses incluírem isso, nada mais existia, e o desenvolvedor tinha de construir. **Consequência:** o artigo diz que os devs "passavam horas" em seus próprios ambientes antes de os harnesses abstraírem o trabalho. **Correção:** use a funcionalidade de loop que o harness agora expõe atrás de um comando simples.

> 🔎 Contexto adicional: um coding harness é o software ao redor de um modelo que executa o loop do agente, fornece ferramentas a ele e mantém seu estado.

## 3. Em toda parte ao mesmo tempo: software factories desde meados de 2026
**No primeiro dia de 2026, o experimento "Gas Town" de Steve Yegge, de rodar agentes de IA em escala, foi lançado e ganhou força.** Yegge o descreveu como "uma nova abordagem para a IDE de 2026", uma tentativa inicial de uma software factory com IA.

### Dark factories e dark loops
**A partir de meados de 2026, o conceito de "dark factory" ganhou tração.** Em julho, Dex Horthy, que cunhou "context engineering", participou do podcast do autor. Ele disse que passou boa parte do ano anterior tentando construir uma dark factory. Ela funcionou por alguns meses, até a base de código ficar tão complexa que não podia mais ser entendida e os bugs não podiam ser corrigidos, então ele a descartou. A ideia de dark factory vem de fábricas operadas por robôs, sem luzes, porque não há humanos presentes. Uma software factory totalmente automatizada não teria nenhuma entrada humana.

A distinção central de Horthy é que **"no micro, você pode ter muitos loops que são 'escuros'."** Se um agente de revisão de código aponta um problema, você o devolve ao agente construtor para corrigir. Isso é um dark loop, e não precisa de humano. A dark factory completa, em que ninguém lê nenhum código, é outra coisa. Horthy disse que os engenheiros se sentem ameaçados pela ideia de zero engenheiros. A abordagem "token smarter" mantém humanos no loop, agrega valor onde pode e identifica quais partes importam menos. Um desenvolvedor pode então fazer mais do que antes, e as luzes continuam acesas.

> ❌ **Anti-padrão — a dark factory completa:** executar todo o ciclo de vida do software sem nenhum humano lendo o código. **Por que as pessoas fazem isso:** promete zero entrada humana e a maior automação. **Consequência:** na experiência de Horthy, a base de código ficou complexa demais para ser entendida e os bugs não podiam ser corrigidos, e ele descartou o trabalho. **Correção:** mantenha dark loops para etapas estreitas e automatizáveis, como o feedback de revisão que volta ao construtor, e mantenha humanos no loop para o resto. A regra de Horthy é "slop in, slop out": "Se você terceirizar seu pensamento, vai receber lixo."

### Várias empresas constroem suas próprias software factories
**A partir de meados de 2026, várias startups e laboratórios de IA construíram suas próprias software factories.** São ferramentas de desenvolvimento agênticas que se conectam ao processo de desenvolvimento ao lado do coding harness, de CI/CD e do monitoramento de observabilidade, ou dentro deles. O artigo mostra as versões da OpenAI e da Ramp como diagramas, que não estão no texto extraído. Ele cita Uber, Stripe e Monzo, que têm sistemas semelhantes: coding harnesses na nuvem, ferramentas customizadas de revisão de código com IA, monitoramento agêntico de produção e ferramentas de "AI SRE". O resumo de Horthy sobre muitas dessas fábricas também aparece como imagem.

### É uma nova fábrica ou ferramentas melhores?
**Isso é uma versão real e nova do conceito de "software factory" ou apenas ferramentas melhores para desenvolvedores?** O autor analisou de perto e encontrou "ferramentas superiores e mais opções de automação":
- Coding harnesses na nuvem permitem que desenvolvedores e agentes alterem código sem ambientes locais.
- Ferramentas de revisão de código com IA adicionam "redes de segurança" por meio de revisões minuciosas, embora o autor observe que a revisão de código não consegue pegar todo bug.
- Melhorias em testes, como o agente de revisão da Ramp chamado Inspect e vídeos narrados de correções de UI.
- Automação agêntica para fazer deploy de código e liberar feature flags.
- Monitoramento agêntico de logs de produção.
- Assistentes de IA para a gestão de plantão (on-call).

O veredito do autor: "O que vi foi melhoria nas ferramentas para desenvolvedores, o que já é impressionante por si só." Isso produz muito mais código escrito por IA, muito mais rápido. Cria muito mais código para os desenvolvedores revisarem, o que faz a revisão de código humana parecer "condenada". O autor também percebe um renovado apetite por verificação formal para checar a saída dos agentes de IA.

> 🔎 Contexto adicional: verificação formal significa provar propriedades do código com lógica matemática e um solver, em vez de apenas testar casos amostrados.

## 4. Fornecedores começam a vender software factories
O texto do artigo termina neste título. Há uma frase: "A questão de quão reais são as 'software factories' é complicada pelo fato de fornecedores terem começado a vender produtos com esse nome."

> ⚠️ Esta nota está incompleta. O texto termina aqui, então a seção sobre fornecedores e os pontos 4–7 da visão geral (componentes de fornecedores, o argumento de Lauren Tan, dark loops em vez de dark factory e a pergunta final sobre ignorar a fábrica) não estão cobertos. A nota não os preenche a partir da memória.

## 🧠 Modelos mentais
### O plano da fábrica em três partes
**O modelo:** a fábrica da SDC tinha três partes: um conjunto integrado de ferramentas, procedimentos padronizados e políticas de gestão, e uma organização matricial que separava o projeto de sistema nos sites dos clientes do desenvolvimento de programas na fábrica. O projeto do LAPD falhou em conhecimento de domínio, que nenhuma das três partes fornecia.
**Como aplicar:** quando uma proposta é chamada de "fábrica", verifique cada uma das três partes. Pergunte se as pessoas que entendem o domínio estão suficientemente perto das pessoas que constroem.

### Dark loops dentro de uma fábrica iluminada
**O modelo:** automatize os pequenos loops repetíveis que não exigem julgamento humano (um comentário de revisão devolvido a um agente construtor). Mantenha os humanos responsáveis pelo que o sistema entrega e pelo que ele significa.
**Como aplicar:** liste cada loop automatizado e pergunte que decisão ele toma. Se nenhum humano revisa a saída do loop, ele só é candidato a dark loop se suas falhas forem baratas e visíveis.

### Ralph loop: ruim por design, corrigível na prática
**O modelo:** um loop ingênuo que continua pedindo a um agente a partir de um contexto limpo. Defeitos são esperados, mas o artigo diz que são identificáveis e corrigíveis com prompts melhores.
**Como aplicar:** antes de confiar em um loop, escreva critérios de sucesso para cada etapa e verifique o objetivo após cada execução. O loop é tão bom quanto as suas verificações.

### Slop in, slop out
**O modelo:** a regra de Horthy. A IA pode escrever especificações e PRDs tão bem quanto código, então a qualidade da saída depende da qualidade do pensamento que entrou.
**Como aplicar:** mantenha a especificação e as decisões de projeto com um humano, e use o agente para a execução.

## 🔑 Principais conclusões
- A expressão "software factory" data de 1968, e suas primeiras versões eram julgadas por controles de produtividade e qualidade. Esses controles, por si sós, não garantiram software confiável.
- O padrão e o treinamento da Hitachi reduziram os projetos atrasados para 7% em 1974, contra 74% em 1970, mas o investimento posterior em ferramentas não reduziu a taxa de atraso de 13–19% entre 1976 e 1985.
- A fábrica da SDC teve sucesso em nove de dez projetos, e depois fracassou com o sistema do LAPD porque faltaram conhecimento de domínio e uma análise de requisitos de dois anos.
- O Ralph loop, descrito por Huntley pela primeira vez em meados de 2025, foi um modismo de vida curta porque os harnesses embutiram o loop em um único comando.
- Os "dark loops" de Dex Horthy são sub-loops automatizados dentro de uma fábrica que mantém humanos no loop. A dark factory completa é a versão que fracassou para ele.
- A onda de 2026 de software factories de empresas, na visão do autor, é em grande parte melhoria de ferramentas para desenvolvedores. Isso também significa muito mais código para os humanos revisarem.

## 🏛️ Para o Kenji
> 🔎 Interpretação, não do autor: para um arquiteto, a história do artigo sugere que uma "fábrica" é uma decisão de arquitetura sobre onde ficam os padrões, o conhecimento de domínio e a capacidade de revisão. Onde um time tem capacidade de revisão, dark loops podem ampliá-la. Onde falta conhecimento de domínio, uma fábrica central tende a fracassar, como na SDC. A pergunta que isso levanta: quais partes da sua governança de arquitetura podem rodar com segurança como dark loops, e quais devem manter um humano que consiga ler o código?

## 📚 Plano de leitura
### Do artigo
- [Inside OpenAI's agentic software factory](https://newsletter.pragmaticengineer.com/p/openai-software-factory) — o relato do próprio autor sobre a software factory de uma empresa
- [Context engineering with Dex Horthy](https://newsletter.pragmaticengineer.com/p/context-engineering-with-dex-horthy) — o podcast em que dark factories e dark loops são discutidos
- [From Chrome DevTools to AI engineering](https://newsletter.pragmaticengineer.com/p/from-chrome-devtools-to-ai-engineering) — episódio de podcast com Addy Osmani sobre o mesmo tema
- [Software factories and code reviews](https://newsletter.pragmaticengineer.com/p/software-factories-and-code-reviews) — o podcast com Harjot Gill sobre revisão de código e software factories
- [The economics of software production (Bob Bemer, 1968, archived)](https://web.archive.org/web/20010406041743/http://www.bobbemer.com/FACTORY.HTM) — o primeiro uso conhecido de "software factory"
- [Factory Concepts and Practices in Software Development](https://dspace.mit.edu/entities/publication/4a1f31a9-e744-4dbe-b251-dbc86fcb0ce6) — o artigo de Cusumano sobre SDC, Hitachi e as outras falhas de fábricas
- [2018 Department of Defense software report](https://www.cto.mil/wp-content/uploads/2023/07/DSB-SWA-Report-2018.pdf) — a visão do DoD sobre software factories como prática moderna recomendada
- [Ralph Wiggum as a software engineer](https://ghuntley.com/ralph/) — a descrição original de Huntley sobre a técnica Ralph
- [What is loop engineering](https://newsletter.pragmaticengineer.com/p/what-is-loop-engineering) — o mergulho do autor em loop engineering
- [Steve Yegge's Gas Town post](https://steve-yegge.medium.com/welcome-to-gas-town-4f25ee16dd04) — o relato de Yegge sobre o experimento de orquestração de agentes de IA
- [How Uber uses AI for development](https://newsletter.pragmaticengineer.com/p/how-uber-uses-ai-for-development) — as ferramentas internas de desenvolvimento com IA da Uber
- [Stripe](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents) — os agentes de programação de ponta a ponta, em uma só tentativa, da Stripe
- [Monzo](https://monzo.com/blog/building-agent-chip) — as ferramentas de agentes da Monzo
- [AI SRE](https://newsletter.pragmaticengineer.com/p/ai-sre) — o texto do autor sobre ferramentas de IA para confiabilidade de sites
- [Most AI coding sessions that engineers validate are automations](https://newsletter.pragmaticengineer.com/i/227377180/most-ai-coding-sessions-that-engineers-validate-are-automations) — a seção do artigo sobre a validação de sessões de programação com IA
- [What is happening with code reviews?](https://newsletter.pragmaticengineer.com/p/what-is-happening-with-code-reviews?) — o autor sobre por que a revisão de código humana pode estar condenada

### Para ir além
- Bob Bemer, "The economics of software production" (1968) — a origem do termo, com seus controles de produtividade e qualidade
- Douglas McIlroy, "Mass-Produced Software Components" (NATO Software Engineering Conference, 1968) — a ideia baseada em módulos e suas primeiras objeções
- Michael A. Cusumano, *Factory Concepts and Practices in Software Development* — o relato completo dos casos da SDC e da Hitachi, com os resultados

## 🔗 Conceitos
- [Agente de IA](/pt-br/concepts/ai-ml/ai-agent.md)
- [Agent harness](/pt-br/concepts/ai-ml/agent-harness.md)
- [Orquestração multiagente](/pt-br/concepts/ai-ml/multi-agent-orchestration.md)
- [Context engineering](/pt-br/concepts/ai-ml/context-engineering.md)
- [Human-in-the-loop](/pt-br/concepts/ai-ml/human-in-the-loop.md)
- [Integração contínua e entrega contínua (CI/CD)](/pt-br/concepts/software-engineering/ci-cd.md)
- [Testes de software](/pt-br/concepts/software-engineering/software-testing.md)
- [Verification tax](/pt-br/concepts/software-engineering/verification-tax.md)
- [Raciocínio automatizado](/pt-br/concepts/software-engineering/automated-reasoning.md)
- [Controle de versão e revisão de código](/pt-br/concepts/software-engineering/version-control-code-review.md)
- [Requisitos e atributos de qualidade](/pt-br/concepts/software-engineering/software-requirements.md)
- [Engenharia de software](/pt-br/concepts/software-engineering/software-engineering.md)
- [Observabilidade (logs, métricas, traces)](/pt-br/concepts/cloud-infra/observability.md)
- [Ciclo de vida de desenvolvimento de software (SDLC)](/pt-br/concepts/software-engineering/sdlc.md)
- [Software factory](/pt-br/concepts/software-engineering/software-factory.md)
- [Ralph loop](/pt-br/concepts/ai-ml/ralph-loop.md)
- [Governança de arquitetura](/pt-br/concepts/architecture/architecture-governance.md)
