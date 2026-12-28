---
type: Article Summary
title: O novo guia de SDLC do Google mostra por que o vibe coding não basta para a engenharia de IA de verdade
description: Vibe coding e engenharia agêntica usam a mesma IA; verificação e estrutura decidem se o software gerado é confiável.
resource: https://medium.com/code-like-a-girl/googles-new-sdlc-guide-reveals-why-vibe-coding-isn-t-enough-for-real-ai-engineering-be2a59f07347
tags:
- software-engineering
- agent-harness
- ai-agent
- context-engineering
- hallucination
- human-in-the-loop
- multi-agent-orchestration
- prompt-engineering
- software-architecture
- secure-software-development
- supply-chain-attack
- sdlc
- spec-driven-development
- software-testing
- version-control-code-review
- vibe-coding
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-09T06:47:00-03:00'
sources:
- resource: https://medium.com/code-like-a-girl/googles-new-sdlc-guide-reveals-why-vibe-coding-isn-t-enough-for-real-ai-engineering-be2a59f07347
  title: Google’s New SDLC Guide Reveals Why Vibe Coding Isn’t Enough for Real AI Engineering
  author: Code&future
status: stable
source_url: https://medium.com/code-like-a-girl/googles-new-sdlc-guide-reveals-why-vibe-coding-isn-t-enough-for-real-ai-engineering-be2a59f07347
source: Medium save
source_type: medium
published: '2026-11-18'
domain: software-engineering
concepts:
- agent-harness
- ai-agent
- context-engineering
- hallucination
- human-in-the-loop
- multi-agent-orchestration
- prompt-engineering
- software-architecture
- secure-software-development
- supply-chain-attack
- sdlc
- spec-driven-development
- software-testing
- version-control-code-review
- vibe-coding
- model-context-protocol
- data-model
selected_by: saved-backlog
content: member-session
complete: 'yes'
notion_url: https://app.notion.com/p/431baf74172d8192bcb5f0c76ebe05cc
lang: pt-br
translation_of: /notes/software-engineering/2026-12-09-googles-new-sdlc-guide-reveals-why-vibe-coding-isnt-enough-f.md
---

## 🎯 Tese central
Vibe coding e engenharia agêntica executam o mesmo tipo de agente de IA; o que separa um software confiável de uma demo é a estrutura e a verificação que envolvem o agente, e é nessa lacuna que estão as falhas de produção.

## 🧭 Por que o autor escreveu
O autor parte de um momento familiar: uma ferramenta de IA produz em menos de uma hora um app que parece funcionar, e a sensação de que está pronto é forte. O whitepaper de SDLC do Google de maio de 2026 transforma esse sentimento em uma pergunta mais precisa: o app está pronto para usuários reais? Se a tese estiver certa, equipes que tratam código gerado como acabado continuarão entregando sistemas frágeis, e engenheiros que conseguem especificar, testar e verificar a saída da IA se tornam a habilidade escassa.

## Abertura: o app de um prompt só

Você digita um prompt e, quarenta minutos depois, tem uma tela de login, um painel, um botão de pagamento e um banco de dados. O ponto do autor é que tudo isso parece e se sente acabado, e é exatamente por isso que a próxima pergunta importa. O artigo enquadra a questão central como saber se o que você construiu está de fato pronto para usuários reais.

Sua resposta curta, extraída do whitepaper do Google, é que vibe coding e engenharia agêntica não são tecnologias diferentes. São o mesmo agente de IA envolto em quantidades muito diferentes de estrutura, e a diferença entre elas é a verificação.

## 1. A armadilha do vibe coding

### O rastreador de despesas do fim de semana
O artigo usa uma história concreta: um desenvolvedor cria um rastreador de despesas em um fim de semana com uma ferramenta de IA. O login funciona, os gráficos funcionam, e a demo fluida é compartilhada com cinquenta amigos. Então o uso real expõe quatro problemas. Duas pessoas se cadastram com o mesmo e-mail e o app trava. Um webhook de pagamento dispara duas vezes e um usuário é cobrado duas vezes. Uma chave de API fica no código do frontend, onde qualquer pessoa com as ferramentas de desenvolvedor do navegador pode lê-la. E ninguém escreveu um teste, então ninguém sabe o que mais está quebrado.

O autor é claro: o desenvolvedor não foi negligente. A IA fez o que foi pedida. O pedido "crie um app para mim" é diferente de "crie um sistema confiável para mim", e só o primeiro foi feito. Gerar código hoje é barato; confiar nele não é.

### A armadilha do vibe coding
A armadilha é deixar um protótipo virar produto sem mudar a forma de trabalhar. O vibe coding continua sendo uma boa escolha para protótipos, experimentos de fim de semana e ferramentas descartáveis. O risco aparece no momento em que o protótipo passa a atender outras pessoas.

> ❌ **Anti-padrão — Protótipo promovido a produto:** Colocar em produção uma demo de fim de semana como sistema de produção, com o mesmo fluxo sem revisão e sem testes. **Por que as pessoas fazem isso:** a demo funciona e parece completa, e o custo do rigor fica invisível até que algo quebre. **Consequência:** cobranças duplicadas, falhas em entradas de borda, segredos vazados e nenhuma forma de saber o que mais está quebrado. **Correção:** manter o vibe coding para exploração e mover tudo o que outras pessoas dependem para um processo estruturado, com especificações, testes e revisão.

## 2. O que o Google realmente diz

### O whitepaper
O artigo descreve um whitepaper gratuito do Google, de cerca de 50 páginas, "The New SDLC With Vibe Coding", publicado em maio de 2026. Ele foi escrito por Addy Osmani, Shubham Saboo e Sokratis Kartakis, como parte do curso de Agentes de IA do Google no Kaggle. O resumo do autor sobre os números iniciais: cerca de 85% dos desenvolvedores profissionais usam regularmente agentes de codificação com IA, cerca de metade os usa diariamente, e estima-se que 41% do código novo seja hoje gerado por IA. O artigo apresenta esses dados como resumo do documento, então trate-os como os números do artigo, e não como dados verificados.

### A mudança de escrever para expressar intenção
O argumento central do whitepaper é que escrever código deixou de ser a parte difícil. Os autores descrevem a mudança como a passagem de escrever código para expressar intenção, e dizem que o novo ofício é verificar, julgar e direcionar.

### O espectro, não um sim ou não
O Google posiciona o desenvolvimento assistido por IA em um espectro com três pontos:

- **Vibe coding:** rápido e intuitivo, com supervisão mínima. Você pede, aceita, publica.
- **Codificação assistida por IA estruturada:** a IA gera código, mas dentro de regras, padrões e revisão deliberada.
- **Engenharia agêntica:** a IA trabalha dentro de um sistema de especificações, testes, contexto e governança que um humano projetou.

> 🔎 Contexto adicional: SDLC significa ciclo de vida do desenvolvimento de software, a sequência de atividades que vai dos requisitos à manutenção.

**Definição rápida (do artigo):** vibe coding significa pedir algo a uma IA, aceitar o resultado e julgar o sucesso pelo fato de parecer funcionar. Engenharia agêntica significa que a IA implementa código dentro de especificações projetadas por humanos, testes automatizados e ciclos de feedback, enquanto os engenheiros mantêm a responsabilidade pela arquitetura, pela corretude e pela qualidade.

O teste prático do whitepaper: um CTO que ouve "estamos fazendo vibe coding no sistema de pagamentos" deveria ficar alarmado, enquanto "usamos engenharia agêntica, com a IA construindo sob restrições projetadas por humanos" é uma conversa diferente.

## 3. Vibe coding versus engenharia agêntica

### O mesmo tipo de IA, disciplinas diferentes
A comparação do artigo é que a ferramenta é a mesma e a disciplina ao redor dela é que muda. O artigo inclui neste ponto uma figura comparativa, que o texto-fonte marca apenas como figura, sem o conteúdo.

### A curva de custo
O lado dos custos é onde o artigo fica mais interessante. O Google enquadra o vibe coding como custo inicial baixo e custo contínuo alto. A conta chega depois, por meio de ciclos de correção sobre saídas não verificadas, da dor de desembaraçar código de IA confuso meses depois e de correções de segurança que ficam mais caras quando as falhas chegam à produção.

A engenharia agêntica inverte a curva. Você investe mais no início em especificações, testes e contexto estruturado, e, em troca, cada nova funcionalidade fica mais barata de entregar e de manter.

O whitepaper resume isso em quatro palavras: **a estrutura escala, o vibe não.**

> ❌ **Anti-padrão — Pagar o custo depois:** Pular especificações e testes porque parecem lentos, e pagar depois em retrabalho. **Por que as pessoas fazem isso:** o trabalho prévio não gera resultado visível, enquanto o prompt gera código imediatamente. **Consequência:** cada nova funcionalidade custa mais que a anterior, e falhas de segurança aparecem em produção. **Correção:** antecipar especificações, testes e contexto estruturado para que cada funcionalidade seguinte fique mais barata.

## 4. O modelo não é o sistema inteiro

### Culpar o modelo
Quando um agente faz algo errado, o primeiro impulso é culpar o modelo. O whitepaper, segundo o artigo, contesta isso. Um modelo cru não é um agente. Ele passa a ser um agente quando envolvido por um harness: as ferramentas, regras, memória e verificações que transformam um preditor de texto em algo capaz de executar trabalho real com segurança.

A fórmula é **Agente = Modelo + Harness.**

### Engenharia de harness
O artigo lista cinco partes do harness:

- **Instruções:** arquivos de regras como [AGENTS.md](http://AGENTS.md) ou [CLAUDE.md](http://CLAUDE.md), que definem o papel, os objetivos e os limites do agente.
- **Ferramentas:** exatamente o que o agente pode chamar, incluindo servidores MCP, sandboxes e ambientes de execução.
- **Contexto:** o conhecimento certo no momento certo, como documentação, notas de arquitetura, exemplos e memória do projeto. O whitepaper argumenta que a qualidade do contexto importa mais do que uma formulação engenhosa do prompt.
- **Barreiras de proteção (guardrails):** restrições rígidas e verificações determinísticas em pontos-chave, como bloquear ações inseguras ou fazer um build falhar.
- **Ciclos de feedback:** resultados de testes, logs e evals que devolvem as falhas ao agente para que ele possa se corrigir.

> 🔎 Contexto adicional: MCP (Model Context Protocol) é um protocolo aberto que padroniza a forma como aplicações de IA se conectam a ferramentas externas e fontes de dados.

### Por que o harness importa
O harness é a parte que você controla. O artigo relata, por meio de resumos do whitepaper, que uma equipe levou um agente de codificação de fora do top 30 para o top 5 no Terminal Bench 2.0 mudando apenas o harness, sem trocar de modelo. Outro estudo relatou um ganho de 13,7 pontos apenas ao ajustar o prompt de sistema, as ferramentas e o middleware ao redor de um modelo fixo.

> 🔎 Contexto adicional: o Terminal Bench 2.0 é um benchmark que avalia agentes em tarefas de terminal; o artigo traz apenas a mudança de posição no ranking, não a lista de tarefas.

A lição prática é incômoda e útil. Muitas falhas de agentes vêm de ferramentas ausentes, instruções pouco claras, contexto ruim e barreiras de proteção fracas, e não só do modelo. Depurar o harness deveria fazer parte de depurar o agente.

> ❌ **Anti-padrão — Culpar apenas o modelo:** Concluir que um agente "não é inteligente o bastante" sem inspecionar suas ferramentas, instruções, contexto e guardrails. **Por que as pessoas fazem isso:** o modelo é a parte visível e nomeada do sistema, e é fácil de trocar. **Consequência:** as mesmas falhas se repetem em um novo modelo, e a correção real nunca é aplicada. **Correção:** auditar o harness primeiro (o que o agente pode chamar, quais regras ele lê, que contexto ele vê, quais verificações são executadas) antes de trocar de modelo.

## 5. Por que o código gerado por IA ainda quebra

### Os erros mudaram de forma
Se os modelos são tão bons, por que o código de IA ainda quebra em produção? A resposta do artigo é que os erros mudaram de forma. Antes, os bugs eram erros de sintaxe que impediam a compilação. Agora, os bugs são **falhas conceituais**: o código parece correto, roda, pode passar em um teste básico, mas se apoia em uma premissa errada sobre a lógica de negócio.

### Padrões de falha a observar
- **Bugs escondidos à vista de todos.** O caminho feliz funciona. O caminho estranho, como um carrinho vazio, um timeout ou uma requisição duplicada, não funciona.
- **Problemas de segurança.** Segredos fixos no código, validação de entrada ausente, autenticação fraca e padrões inseguros aparecem com frequência quando ninguém revisa a saída.
- **APIs e pacotes alucinados.** A IA pode, com muita confiança, chamar uma função que não existe ou sugerir um pacote que não é real. Atacantes podem registrar nomes de pacotes falsos que os modelos tendem a inventar, um truque que o artigo chama de slopsquatting.
- **Arquitetura ruim.** Cada funcionalidade funciona sozinha, mas juntas formam uma base de código emaranhada, difícil de mudar seis meses depois.
- **Falta de testes de casos de borda.** Sem testes, ninguém sabe o que a IA quebrou silenciosamente ao adicionar algo novo.

> ❌ **Anti-padrão — Confiar no caminho feliz:** Aceitar código gerado porque o fluxo principal roda. **Por que as pessoas fazem isso:** a demo funciona e o caminho estranho não é testado. **Consequência:** cobranças duplicadas, falhas com entrada vazia ou repetida. **Correção:** escrever testes de falha e de casos de borda antes de aceitar o código.

> ❌ **Anti-padrão — Confiar em imports:** Aceitar um nome de pacote ou de API sugerido pelo modelo sem verificar se ele existe. **Por que as pessoas fazem isso:** a sugestão parece plausível e o build pode continuar passando. **Consequência:** uma dependência faltando, na melhor das hipóteses, e, na pior, um pacote malicioso registrado com um nome que o modelo inventou. **Correção:** confirmar que todo import é um pacote real e confiável e que toda chamada de API existe na documentação.

> 🔎 Contexto adicional: Slopsquatting é o termo do artigo para atacantes registrarem nomes de pacotes que modelos de IA tendem a alucinar; assim, um desenvolvedor que instala o nome sugerido puxa código do atacante.

### O problema dos 80%
O Google chama isso de **problema dos 80%**. Agentes conseguem produzir cerca de 80% de uma funcionalidade muito rapidamente. Os últimos 20% cobrem casos de borda, tratamento de erros, pontos de integração e corretude sutil, e essa parte exige um contexto profundo que os modelos muitas vezes não têm.

### Verificação da realidade sobre velocidade
O whitepaper cita um estudo da METR em que desenvolvedores experientes que usaram assistentes de IA levaram 19% a mais em certas tarefas, em grande parte por causa do tempo gasto verificando e corrigindo a saída. O artigo observa que isso vem de um estudo específico de 2025 com desenvolvedores experientes em repositórios que já conheciam. Não prova que a IA torna todo desenvolvedor mais lento, mas mostra como revisão e correção podem anular os ganhos de velocidade esperados.

A conclusão: a IA não elimina o trabalho. Ela move o trabalho da escrita para a revisão.

## 6. O novo fluxo de trabalho de engenharia de IA

### O gerente de fábrica
A resposta do Google é deixar de se ver como a pessoa que escreve código e passar a se ver como a pessoa que projeta o sistema que produz código. A analogia do artigo é a de um gerente de fábrica, que não monta cada peça à mão, mas projeta a linha de montagem e é responsável pelo controle de qualidade.

O artigo apresenta um fluxo de trabalho de seis passos construído sobre essa ideia.

### Passo 1: Definir os requisitos
Escreva o que o software deve fazer, para quem ele é e o que significa "pronto". Inclua os casos de insucesso: pagamentos recusados, entradas inválidas, redes lentas.

### Passo 2: Criar as especificações
Transforme os requisitos em especificações claras, cobrindo modelos de dados, contratos de API, restrições e critérios de sucesso. Dê ao agente critérios de sucesso, e não microgerenciamento passo a passo. Comece um arquivo de regras como [AGENTS.md](http://AGENTS.md) com cerca de dez linhas sobre sua stack, convenções e regras rígidas, e acrescente uma nova regra sempre que o agente cometer um erro que você não quer que se repita.

### Passo 3: Deixar os agentes implementarem
Delegue a construção de acordo com a especificação. É aqui que a IA brilha, e onde você pode ficar fora do caminho em tarefas bem definidas, como correções de bugs, migrações e geração de testes.

### Passo 4: Executar testes automatizados
Escreva testes e evals antes ou junto com a geração. O whitepaper os trata como o contrato com a IA. Uma demo prova que o agente consegue ter sucesso uma vez; uma suíte de evals prova que ele tem sucesso de forma confiável.

### Passo 5: Revisar e verificar
Leia o que vai para produção. Confira se cada import é um pacote real. Confirme que o tratamento de erros cobre falhas realistas. Revise a arquitetura, e não apenas se a tela carrega.

> 📋 **Checklist — Itens de revisão do passo 5 (conforme descritos no artigo)**
> - [ ] Todo import é um pacote real
> - [ ] O tratamento de erros cobre falhas realistas
> - [ ] A arquitetura é revisada, e não apenas se a tela carrega

### Passo 6: Publicar com aprovação humana
Mantenha um humano no ciclo para a liberação final, especialmente para qualquer coisa que envolva dinheiro, dados de usuários ou segurança. A automação leva o trabalho até a linha de chegada; uma pessoa decide se ele deve cruzá-la.

O ponto do artigo é que o vibe coding pula os passos 1, 2, 4 e 5, enquanto a engenharia agêntica mantém todos os seis.

> ❌ **Anti-padrão — Pular a especificação:** Pedir uma funcionalidade sem definir o que significa "pronto" ou quais são os casos de insucesso. **Por que as pessoas fazem isso:** escrever o prompt parece ser o próprio trabalho. **Consequência:** o agente otimiza para o caminho feliz, e os casos de borda chegam à produção. **Correção:** escrever uma especificação de uma página com critérios de sucesso e casos de falha antes do primeiro prompt.

> ❌ **Anti-padrão — Microgerenciar o agente:** Ditar cada passo de implementação em vez de declarar os critérios de sucesso. **Por que as pessoas fazem isso:** parece mais seguro e mais controlado. **Consequência:** a especificação vira um script frágil que quebra no primeiro estado inesperado. **Correção:** descrever o resultado e as verificações que ele deve passar, e deixar o agente escolher os passos.

## 7. 7 habilidades que desenvolvedores deveriam aprender em seguida

A afirmação do artigo é que nenhuma dessas habilidades fica desatualizada quando o próximo modelo é lançado, e por isso valem o tempo investido.

### 1. Design de sistemas
Quando a IA escreve o código, cabe a você decidir o formato do sistema: como serviços, bancos de dados, filas e APIs se encaixam e como os projetos falham em escala. Esboce a arquitetura antes de abrir a ferramenta de IA.

### 2. Escrita de especificações
Especificações claras são agora o principal gargalo do ciclo de vida. Quanto melhor você descrever comportamento, restrições e casos de borda, melhor será o desempenho de cada agente. Pratique escrever uma especificação de uma página antes de cada funcionalidade.

### 3. Depuração
A IA pode gerar uma bagunça mais rápido do que você consegue lê-la. Você precisa rastrear uma falha por meio de logs, estado e premissas, sem adivinhar. Depurar é como você prova que a saída da IA está errada.

### 4. Testes automatizados
Testes unitários, testes de integração e evals formam a camada de verificação que separa engenharia de vibes. Aprenda a escrever testes primeiro e a projetar evals que peguem os erros conceituais que a IA tende a cometer.

### 5. Revisão de código
Revisar é agora uma habilidade central de produção. Pratique ler pull requests gerados por IA em busca de erros de lógica, padrões inseguros, pacotes falsos e complexidade desnecessária.

### 6. Orquestração de agentes
Divida um objetivo em tarefas, atribua-as a agentes, devolva as falhas e combine os resultados. Isso inclui escolher quando trabalhar diretamente e quando delegar em segundo plano, e direcionar modelos grandes para problemas difíceis e modelos mais baratos para tarefas rotineiras.

### 7. Segurança
Tratamento de segredos, autenticação, validação de entrada, segurança de dependências e limites de permissão. Um agente que pode executar comandos precisa de barreiras de proteção, e alguém precisa projetá-las.

## 8. A conclusão real

A visão do artigo é que a geração de código continuará ficando mais barata e deixou de ser a vantagem competitiva. A vantagem vai para os engenheiros que conseguem **construir software confiável com IA e provar que ele funciona.**

Os três princípios do whitepaper:

1. **A estrutura escala, o vibe não.** A lacuna entre "parece funcionar" e "funciona em todas as condições" é onde moram as interrupções.
2. **A IA amplifica sua cultura de engenharia.** Bons hábitos de teste ficam mais fortes; hábitos fracos produzem um caos mais rápido.
3. **O papel humano evolui, não diminui.** Especificação, avaliação e julgamento arquitetural ficam mais valiosos.

A regra final: use vibe coding para exploração, use engenharia agêntica para tudo o que outras pessoas vão depender, e seja honesto sobre qual dos dois você está fazendo. O artigo termina com um convite para acompanhar mais análises práticas e com uma sugestão para o próximo projeto: escreva os testes antes de deixar o agente escrever o código.

## Perguntas frequentes (do artigo)

### Qual é a diferença entre vibe coding e engenharia agêntica?
Vibe coding é pedir algo a uma IA e aceitar o resultado com base em parecer funcionar. Engenharia agêntica usa a mesma IA dentro de especificações formais, testes automatizados, guardrails e revisão humana. A diferença real está em como a saída é verificada, e não em usar ou não IA.

### O que é o whitepaper "The New SDLC With Vibe Coding" do Google?
Um whitepaper gratuito de cerca de 50 páginas, publicado pelo Google em maio de 2026 e escrito por Addy Osmani, Shubham Saboo e Sokratis Kartakis. Ele explica como a IA muda o ciclo de vida do desenvolvimento de software e como as equipes podem passar de prompts ad hoc para engenharia agêntica.

### Vibe coding é ruim?
Não. Ele se adequa a protótipos, experimentos e projetos pessoais em que a velocidade importa e as apostas são baixas. Torna-se arriscado quando a mesma abordagem é usada em sistemas de produção sem testes, revisão ou verificações de segurança.

### O que é um harness em engenharia de agentes de IA?
Tudo o que envolve o modelo e o torna um agente funcional: instruções, ferramentas, contexto, guardrails e ciclos de feedback. O whitepaper argumenta que o harness, e não apenas o modelo, determina o quão confiável é um agente.

### Quais habilidades preciso para me tornar um engenheiro de IA?
Design de sistemas, escrita de especificações, depuração, testes automatizados, revisão de código, orquestração de agentes e segurança. Elas permitem direcionar a IA e verificar o que ela produz.

## 📚 Plano de leitura

### A partir do artigo
- [AGENTS.md](http://AGENTS.md) — a convenção de arquivo de regras que o artigo recomenda para instruções de agentes; comece com cerca de dez linhas de stack, convenções e regras rígidas.
- [CLAUDE.md](http://CLAUDE.md) — a mesma ideia de arquivo de instruções, citada pelo artigo como exemplo de regras para agentes.

### Para ir além
- "The New SDLC With Vibe Coding" (whitepaper do Google, maio de 2026, Addy Osmani, Shubham Saboo, Sokratis Kartakis) — a fonte primária do espectro, do harness e do fluxo de trabalho; leia-o para conferir os resumos do artigo.
- Curso de Agentes de IA do Google no Kaggle — o curso sob o qual o whitepaper foi publicado.
- Estudo da METR sobre desenvolvedores experientes que usam assistentes de IA (2025) — a fonte do número de 19% de lentidão; leia-o para avaliar até onde o resultado pode ser generalizado.
- Terminal Bench 2.0 — o benchmark por trás do salto de ranking obtido apenas com o harness; leia-o para entender como o agente é avaliado.
- Desenvolvimento orientado a especificações e design de evals — as duas práticas em que o artigo mais se apoia para transformar vibes em engenharia.

## 🔗 Conceitos
- [Agent harness](/pt-br/concepts/ai-ml/agent-harness.md)
- [Agente de IA](/pt-br/concepts/ai-ml/ai-agent.md)
- [Engenharia de contexto](/pt-br/concepts/ai-ml/context-engineering.md)
- [Alucinação](/pt-br/concepts/ai-ml/hallucination.md)
- [Human-in-the-loop](/pt-br/concepts/ai-ml/human-in-the-loop.md)
- [Orquestração multiagente](/pt-br/concepts/ai-ml/multi-agent-orchestration.md)
- [Engenharia de prompt](/pt-br/concepts/ai-ml/prompt-engineering.md)
- [Arquitetura de software](/pt-br/concepts/architecture/software-architecture.md)
- [Desenvolvimento seguro de software (SSDLC)](/pt-br/concepts/security/secure-software-development.md)
- [Ataque à cadeia de suprimentos](/pt-br/concepts/security/supply-chain-attack.md)
- [Ciclo de vida do desenvolvimento de software (SDLC)](/pt-br/concepts/software-engineering/sdlc.md)
- [Desenvolvimento orientado a especificações](/pt-br/concepts/software-engineering/spec-driven-development.md)
- [Teste de software](/pt-br/concepts/software-engineering/software-testing.md)
- [Controle de versão e revisão de código](/pt-br/concepts/software-engineering/version-control-code-review.md)
- [Vibe coding](/pt-br/concepts/software-engineering/vibe-coding.md)
- [Model Context Protocol (MCP)](/pt-br/concepts/ai-ml/model-context-protocol.md)
- [Modelo de dados (relacional, documento, grafo)](/pt-br/concepts/data/data-model.md)
