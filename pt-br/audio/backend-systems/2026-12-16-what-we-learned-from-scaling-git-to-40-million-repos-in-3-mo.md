---
type: Narration
title: O que aprendemos ao escalar o Git para 40 milhões de repositórios em 3 meses
description: Episódio de áudio (cerca de 7 minutos) sobre a nota "O que aprendemos ao escalar o Git para 40 milhões de repositórios em 3 meses".
narrates: /notes/backend-systems/2026-12-16-what-we-learned-from-scaling-git-to-40-million-repos-in-3-mo.md
order: 3
est_minutes: 7
style: dialogue
lang: pt-br
translation_of: /audio/backend-systems/2026-12-16-what-we-learned-from-scaling-git-to-40-million-repos-in-3-mo.md
---
A: {Upbeat, curious, leaning in} O episódio de hoje é sobre hospedagem de Git, e é mais interessante do que parece. A Cloudflare publicou um post chamado "What we learned from scaling Git to 40 million repos in 3 months", de Dhruvil Moradiya.

B: {Calm, confident} Os números são o gancho. O produto deles, o Artifacts, cresceu uns cinco vezes em noventa dias, passando de quarenta milhões de repositórios, com mais de meio milhão de repositórios novos criados todo dia.

A: {Half laughing, skeptical} Tá, mas por que um arquiteto deveria se importar com um host de Git? <short pause> A maioria de nós não roda um.

B: {Warm, direct} Porque a carga de trabalho está mudando. A história comum é um monorepo gigante, um único repositório com muitos projetos, que milhares de agentes acessam ao mesmo tempo. Os clientes da Cloudflare fazem o oposto. Eles criam um repo para cada projeto, cada sessão de agente, cada tarefa.

A: {Curious, leaning forward} Então o que muda quando você tem milhões de repos pequenos?

B: {Calm, confident explanation with natural pauses} As prioridades. Você precisa de criação de repo quase instantânea, isolamento estrito, custo zero enquanto um repo fica parado, e acesso rápido sem subir um sandbox. <short pause> Um sandbox é um ambiente isolado onde código não confiável ou gerado roda com acesso limitado.

A: {Thoughtful, slowing down} Me dá a tese em palavras simples.

B: {Calm, confident explanation with natural pauses} Dê a cada repositório o seu próprio Durable Object de thread única. É um servidor leve com um banco privado dentro, e ele trata uma requisição por vez. |Uhum.| Então, em vez de um repo compartilhado pelo qual todo mundo briga, você tem milhões de repos pequenos e isolados, cada um com seu dono.

A: {Checking that it landed} Então, um dono por repo, em vez de um lock que todo mundo disputa.

B: {Calm} Isso. Não é preciso um serviço de lock separado.

A: {Curious} Me mostra as ideias principais. Começa por onde os dados ficam.

B: {Calm, confident explanation with natural pauses} Dentro desse Durable Object fica o SQLite, um motor de banco pequeno que roda no mesmo processo do código. <short pause> Então uma leitura é uma busca local, não uma viagem pela rede. O Artifacts guarda ali os objetos Git brutos e compactados, ao lado de tabelas simples para commits, árvores de diretórios e histórico. SQL, sigla de structured query language, é como você faz perguntas a essas tabelas.

A: {Surprised} <gasp> Espera, então uma leitura não precisa descompactar os dados do Git toda vez?

B: {Calm, confident explanation with natural pauses} Isso, pro código da aplicação. Chamadas como readFile, readTree e readCommit consultam essas tabelas direto. Elas rodam em cerca de quarenta e dois milissegundos no p50, que é a mediana, então metade das requisições é mais rápida. |Uhum.| Essas leituras cresceram mais de duzentas vezes desde o início de setembro, para mais de trinta milhões por dia.

A: {Impressed} Trinta milhões por dia. <short pause> E é aí que entra o anti-pattern, né?

B: {Calm} Isso. Subir um sandbox só para ler um arquivo. O sandbox é o único lugar onde toda ferramenta Git funciona, então o pessoal usa por padrão, e aí paga por capacidade que nunca usa. A correção é a leitura direta.

A: {Curious} Agora os pushes. O que acontece quando um push grande chega?

B: {Calm, confident explanation with natural pauses} O Git junta os commits novos num único fluxo compactado, chamado packfile. Um parêntese rápido: esse é o formato de transferência único do Git para um conjunto de objetos, usado tanto no push quanto no fetch. O Artifacts não segura o fluxo inteiro na memória. <short pause> Ele faz o parse e verifica cada objeto conforme ele chega, e salva em lotes pequenos, marcados como ocultos. |Isso.| Quando tudo está certo, as linhas viram visíveis, sem uma segunda cópia dos dados.

A: {Half laughing} Então ninguém vê meio push.

B: {Calm} Exato. Escreva onde os leitores não conseguem ver, verifique, e então publique. Esse padrão funciona muito além do Git.

A: {Serious} Vamos falar de segurança. Tokens com escopo de repositório.

B: {Calm, explanation} A maioria de nós guarda uma chave SSH, sigla de secure shell, ou um personal access token no notebook. Ela destrava todo repo que você alcança, e fica lá por meses. Um agente que sai do controle, ou um sandbox comprometido, pode entrar no projeto de outra pessoa. Então cada sandbox recebe um token de vida curta, preso a um único repositório. O Artifacts emite centenas de milhões desses por mês, o que faz da autenticação a segunda operação mais movimentada, atrás das leituras.

A: {Curious} E a mudança do engine? A equipe foi de Zig para TypeScript.

B: {Calm, confident explanation with natural pauses} O primeiro engine foi escrito em Zig e compilado para WebAssembly, um formato binário compacto que roda dentro do runtime. O Zig dava controle manual de memória, necessário para caber o parsing no limite de cento e vinte e oito megabytes do Durable Object. <short pause> A equipe aprendeu que o ganho real era o streaming. Agora a memória depende do tamanho de um objeto, não do push inteiro. Foi isso que permitiu que uma reescrita em TypeScript, o gitty-js, coubesse no mesmo orçamento.

A: {Surprised} Então o design importou mais que a linguagem.

B: {Calm} |Isso.| O orçamento de memória veio do design. E o rollout rodou os dois engines lado a lado atrás de uma feature flag, um interruptor em tempo de execução, sem nenhuma migração de dados.

A: {Curious} Onde isso aparece em um sistema que você projetaria?

B: {Calm} A nota dá três exemplos. Primeiro, forks: plataformas copiam um template inicial várias vezes, e um fork raso copia só a árvore de um commit, sem histórico, então um usuário novo não herda o log inteiro. Segundo, residência: fixe um namespace na UE ou nos EUA, e cada repo dentro dele permanece nessa jurisdição. Terceiro, sandboxes para agentes, cada um com seu token de escopo próprio.

A: {Serious} Agora os trade-offs. O que pesa mais?

B: {Calm} A credencial de vida longa. Uma chave para todos os repos, válida por meses. A segunda é a réplica quente por repositório. <short pause> Dedicar um container, ou réplicas quentes, a cada repositório soa responsivo, mas o artigo diz que isso é lento demais e caro demais com dezenas de milhões de repos.

A: {Thoughtful} Então o trade-off é responsividade contra custo, nessa escala.

B: {Calm} Isso. |Uhum.| A resposta do artigo é um Durable Object por repo, que não custa nada enquanto está parado, além do armazenamento.

A: {Calm, summarizing} <long pause> Vamos fechar. Hospedagem de Git para agentes significa milhões de repos pequenos e de vida curta, não um monorepo. Cada repo tem seu próprio Durable Object, os pushes entram no armazenamento e ficam ocultos até serem verificados, e cada sandbox tem um token preso a um único repositório. A lição é que o design de isolamento e de streaming importa mais do que a linguagem que você escolhe. Duas perguntas pra pensar. Qual é a menor unidade da sua plataforma que você conseguiria isolar e revogar sozinha? E o seu modelo de governança acompanha essa unidade, ou só a equipe que é dona dela?
