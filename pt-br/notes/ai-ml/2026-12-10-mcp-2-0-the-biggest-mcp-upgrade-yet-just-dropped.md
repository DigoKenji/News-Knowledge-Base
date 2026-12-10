---
type: Article Summary
title: 'MCP 2.0: a maior atualização do MCP até agora acaba de sair'
description: O MCP ganhou habilidades enviadas pelos servidores, tarefas em segundo plano e elicitação do usuário,
  tornando os servidores mais capazes e seguros para agentes.
resource: https://medium.com/ux-planet/mcp-2-0-the-biggest-mcp-upgrade-yet-just-dropped-e295e32b687a
tags:
- ai-ml
- model-context-protocol
- ai-agent
- human-in-the-loop
- context-engineering
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-10T06:47:00-03:00'
sources:
- resource: https://medium.com/ux-planet/mcp-2-0-the-biggest-mcp-upgrade-yet-just-dropped-e295e32b687a
  title: 'MCP 2.0: The BIGGEST MCP Upgrade Yet Just Dropped'
  author: Nick Babich
status: stable
source_url: https://medium.com/ux-planet/mcp-2-0-the-biggest-mcp-upgrade-yet-just-dropped-e295e32b687a
source: Medium save
source_type: medium
published: '2026-11-26'
domain: ai-ml
concepts:
- model-context-protocol
- ai-agent
- human-in-the-loop
- context-engineering
selected_by: saved-backlog
content: member-session
complete: 'yes'
notion_url: https://app.notion.com/p/432baf74172d81f2b3c6d297ded0203f
lang: pt-br
translation_of: /notes/ai-ml/2026-12-10-mcp-2-0-the-biggest-mcp-upgrade-yet-just-dropped.md
---

# MCP 2.0: a maior atualização do MCP até agora acaba de sair

## 🎯 Tese central
O MCP ganhou quatro capacidades (habilidades enviadas pelo servidor, tarefas em segundo plano, elicitação do usuário e upload direto de arquivos) que tornam os servidores MCP mais capazes e seguros para o trabalho de agentes, com o upload direto de arquivos anunciado, mas ainda não lançado.

## 🧭 Por que o autor escreveu
O MCP foi lançado mais de dois anos antes deste artigo, e o autor diz que as mudanças recentes são grandes o bastante para justificar chamá-lo de "MCP 2.0", disponível no Claude Code a partir da versão 2.1.331. Se a tese se sustentar, um servidor MCP deixa de ser um conjunto de funções que o modelo improvisa e passa a ser um pacote que também carrega instruções, trabalho de longa duração e pontos de aprovação.

> 🔎 Contexto adicional: MCP (Model Context Protocol) é um protocolo aberto para conectar aplicações de IA a ferramentas externas, fontes de dados e prompts. O rótulo "2.0" é o nome que o autor dá a essas mudanças, não um número de versão formal descrito no artigo.

## 1. Habilidades sobre MCP
### Habilidades
Uma habilidade é um conjunto de instruções dadas ao Claude para ajudá-lo a concluir certo tipo de tarefa. Até este lançamento, as habilidades eram complementos do ambiente regular do Claude. Agora um servidor MCP pode enviar suas próprias habilidades, para que o autor do servidor empacote orientações junto com a conexão. O artigo descreve o papel de uma habilidade dentro de um servidor como o mesmo que fora dele: ajuda o Claude a trabalhar com mais eficácia e previsibilidade, funcionando como um manual para a conexão MCP. O autor lista dois benefícios práticos. Primeiro, o usuário não precisa ensinar ao Claude como usar as habilidades que vêm com o servidor, porque o modelo aprende a usá-las automaticamente. Segundo, o mantenedor do servidor pode atualizar uma ferramenta e sua habilidade juntas, para que o manual acompanhe o comportamento da ferramenta.

> ❌ **Anti-padrão: uso improvisado de ferramentas:** o modelo lê os nomes dos métodos de um servidor e inventa o procedimento para cada chamada. **Por que as pessoas fazem isso:** é o padrão quando um servidor oferece apenas ferramentas, e o modelo costuma acertar ao adivinhar. **Consequência:** o resultado é o que o modelo achou certo, o que pode não ser a forma como você queria que a tarefa fosse tratada. **Correção:** envie o procedimento como habilidade junto com o servidor, para que o manual seja escrito uma vez por quem é dono da ferramenta.

O artigo lista três camadas que um servidor MCP agora pode oferecer ao Claude, que a próxima seção desta nota transforma em um modelo reutilizável. O Claude Code também permite acionar a habilidade de um servidor manualmente. Digite `/` e as habilidades aparecem no formato `servidor:habilidade`. O exemplo do artigo é:

```javascript
/docs:pdf report.pdf
```

**O que isso faz:**
- `/` abre a lista de comandos do Claude Code, onde as habilidades dos servidores são exibidas.
- `docs` é o nome do servidor MCP que fornece a habilidade.
- `pdf` é a habilidade dentro desse servidor, então o manual do servidor é executado em vez de um procedimento improvisado.
- `report.pdf` é o argumento passado à habilidade, aqui o arquivo a ser trabalhado.
- A nomenclatura `servidor:habilidade` mantém as habilidades de servidores diferentes separadas, para que dois servidores possam enviar uma habilidade com o mesmo nome.

## 2. Tarefas
### Tarefas em segundo plano
Com o MCP 2.0, o Claude pode entregar uma tarefa grande a um servidor MCP e continuar trabalhando na mesma sessão. O servidor executa o trabalho e informa quando ele termina, para que o usuário não precise esperar. O artigo apresenta isso como a principal forma de a mudança destravar trabalhos longos: a sessão fica livre enquanto o servidor faz o trabalho pesado.

### Fluxos agentivos dentro de um servidor
O artigo diz que isso torna possível para um servidor MCP executar fluxos de trabalho agentivos completos, e não apenas operações isoladas. Seu exemplo é uma pesquisa de mercado detalhada. O servidor pode precisar de 20 minutos para coletar e processar as informações, e nesse tempo o usuário pode continuar trabalhando em outras partes do projeto na mesma sessão. O número de 20 minutos é uma ilustração do artigo, não um benchmark medido.

## 3. Elicitação (também chamada de guardrails integrados)
### Elicitação
Elicitação é o mecanismo que permite a um servidor MCP pedir informações ao usuário enquanto uma tarefa está em execução. A afirmação principal do artigo é que o Claude pede sua confirmação antes de uma operação perigosa feita via MCP. O exemplo é um agente que envia um comando perigoso como "Delete this GitHub repository". Antes dessa mudança, a prevenção dependia do sistema de permissões do Claude e de salvaguardas embutidas no servidor. Com a elicitação, o próprio servidor pode pausar a operação e pedir explicitamente confirmação antes de continuar.

A elicitação não se limita a operações perigosas. Um servidor também pode usá-la para pedir informações de que precisa para concluir a tarefa. O exemplo do artigo é um servidor que pede que você confirme o custo de criar um serviço pago na nuvem quando espera que a operação seja cara. Depois da sua resposta, o servidor continua a tarefa original.

## 4. Upload direto de arquivos para servidores MCP
### Upload direto de arquivo
O artigo descreve isso como um recurso importante que a Anthropic anunciou, mas que ainda não foi lançado, ao contrário dos três recursos acima. O Claude enviaria arquivos pertencentes a uma conexão MCP, como PDFs, planilhas e imagens, diretamente ao servidor, sem carregar o conteúdo deles na janela de contexto do modelo. O autor espera que isso seja relevante quando o Claude não precisa analisar os dados por conta própria, mas precisa repassá-los a um serviço externo para processamento. O benefício declarado é menos uso desnecessário da janela de contexto e melhor eficiência de tokens.

> 🔎 Contexto adicional: a janela de contexto é a quantidade de texto que um modelo pode considerar em uma chamada. Conteúdo carregado nela custa tokens e compete com as instruções e o histórico que o modelo também precisa.

O artigo inclui uma figura para cada uma das quatro seções. Elas não são reproduzidas nesta nota.

## Quer dominar o Claude Code?
O artigo termina com uma promoção do guia pago do autor sobre o Claude Code, que, segundo ele, é atualizado semanalmente e aborda a integração do Claude Code em um processo de design. É uma oferta do autor, não parte do argumento, e esta nota não a avalia.

## 🧠 Modelos mentais

### Três camadas de um servidor MCP
**O modelo:** um servidor MCP pode fornecer três camadas ao Claude. Ferramentas definem o que o Claude pode fazer, recursos definem a que informações o Claude pode acessar, e habilidades definem como o Claude deve concluir uma tarefa específica.
**Como aplicar:** ao desenhar ou revisar um servidor MCP, pergunte se cada uma das três camadas está presente. Um servidor que tem apenas ferramentas deixa o procedimento por conta da improvisação do modelo.

### Pausar antes do passo perigoso
**O modelo:** um servidor pode interromper uma operação em execução e perguntar ao usuário antes de continuar. O mesmo mecanismo serve a dois propósitos: aprovação de ações arriscadas e coleta de informações faltantes.
**Como aplicar:** para qualquer ferramenta que exclua, gaste dinheiro ou altere estado compartilhado, decida em que ponto da operação a confirmação deve acontecer, e torne isso responsabilidade do servidor, em vez de depender apenas das permissões do cliente.

## 🔑 Principais conclusões
- Servidores MCP agora podem enviar habilidades, de modo que o procedimento de uma ferramenta é empacotado com ela, em vez de ser improvisado pelo modelo.
- Habilidades e ferramentas podem ser atualizadas juntas pelo mantenedor do servidor, o que mantém o manual alinhado ao comportamento da ferramenta.
- Um servidor pode executar um trabalho agentivo longo em segundo plano enquanto o usuário continua trabalhando na mesma sessão do Claude.
- A elicitação permite que um servidor pause uma tarefa e peça confirmação antes de uma ação perigosa, ou a informação de que precisa para continuar.
- A elicitação também pode pedir informações faltantes, como confirmar o custo de uma operação cara.
- Uploads diretos de arquivos para servidores MCP foram anunciados, mas ainda não lançados, então a afirmação do artigo sobre economia de contexto ainda não é testável.

## 🏛️ Para o Kenji
Sua interpretação, não a do autor: para um arquiteto, essas mudanças movem parte do comportamento do agente do prompt e do cliente para o contrato do servidor. Isso afeta quem é dono de um procedimento, onde ficam os pontos de aprovação e como as versões de uma ferramenta são gerenciadas. A pergunta que isso levanta é quais operações dos seus próprios sistemas deveriam exigir uma pausa no servidor para aprovação, e quais devem ficar com o modelo de permissões do cliente.

## 📚 Plano de leitura
### Do artigo
- [babich.gumroad.com](http://babich.gumroad.com) — o guia pago, atualizado semanalmente, do autor sobre o Claude Code para designers de produto; uma continuação prática, não necessária para entender o artigo.
### Para aprofundar
- A especificação oficial do Model Context Protocol — para verificar quais dos quatro recursos (habilidades, tarefas, elicitação, uploads de arquivos) estão na especificação e quais são específicos de um cliente.
- Pontos de aprovação humana em fluxos de agentes — para comparar a elicitação com outras formas de manter uma pessoa no circuito antes de uma ação.

## 🔗 Conceitos
- [Model Context Protocol (MCP)](/pt-br/concepts/ai-ml/model-context-protocol.md)
- [Agente de IA](/pt-br/concepts/ai-ml/ai-agent.md)
- [Human-in-the-loop](/pt-br/concepts/ai-ml/human-in-the-loop.md)
- [Engenharia de contexto](/pt-br/concepts/ai-ml/context-engineering.md)
