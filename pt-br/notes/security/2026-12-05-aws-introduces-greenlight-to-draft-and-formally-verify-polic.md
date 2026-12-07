---
type: Article Summary
title: AWS apresenta o Greenlight para redigir e verificar formalmente políticas para agentes de IA
description: O AWS Greenlight redige, verifica formalmente e aplica políticas de chamadas de ferramentas fora do agente, mas suas provas são mais restritas do que o material de lançamento sugere.
resource: https://www.infoq.com/news/2026/12/aws-greenlight-agents/
tags:
- security
- ai-security
- ai-agent
- agent-harness
- authentication-authorization
- human-in-the-loop
- ai-security
- automated-reasoning
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-05T06:47:00-03:00'
sources:
- resource: https://www.infoq.com/news/2026/12/aws-greenlight-agents/
  title: AWS Introduces Greenlight to Draft and Formally Verify Policies for AI Agents
  author: Daniel Dominguez
status: stable
source_url: https://www.infoq.com/news/2026/12/aws-greenlight-agents/
source: InfoQ
source_type: blog
published: '2026-12-04'
domain: security
subdomain: ai-security
concepts:
- ai-agent
- agent-harness
- authentication-authorization
- human-in-the-loop
- ai-security
- automated-reasoning
- idempotency
selected_by: theme
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/42dbaf74172d813f883bfc1a28e0c3a1
lang: pt-br
translation_of: /notes/security/2026-12-05-aws-introduces-greenlight-to-draft-and-formally-verify-polic.md
---

## 🎯 Tese central
O AWS Greenlight tira as regras de chamadas de ferramentas de um agente do system prompt e as coloca em políticas verificadas formalmente e aplicadas fora do agente, mas as provas cobrem menos do que o material de lançamento sugere.

## 🧭 Por que o autor escreveu
O artigo parte de um problema de desenvolvedor: uma regra como um teto de reembolso pode existir apenas em um prompt que o modelo pode ignorar. Ele relata a prévia de um serviço da AWS que redige, verifica e aplica essas regras, e acrescenta reações de testes práticos e de especialistas sobre o que as verificações realmente provam.

## O que é o AWS Greenlight
A AWS apresentou o AWS Greenlight, um serviço de raciocínio automatizado que redige políticas para as chamadas de ferramentas de um agente, verifica-as formalmente e aplica as que você aprovar fora do agente. Ele é distribuído como um power para o Kiro e como plugin para o Claude Code e o Codex, e implanta as políticas aprovadas no Amazon Bedrock AgentCore Gateway ou no Strands Box.

### Raciocínio automatizado
O raciocínio automatizado usa lógica e um solver para verificar um sistema contra uma propriedade declarada, em vez de executar uma amostra de casos de teste. O solver explora o espaço de possibilidades, então pode encontrar um caso que falha e que nenhum teste havia alcançado. Isso importa quando o número de sequências de ações possíveis é grande demais para enumerar manualmente. O Greenlight aplica essa técnica às chamadas de ferramentas, e por isso o artigo descreve um solver que pesquisa todas as sequências possíveis de chamadas em uma sessão.

### Pontos de aplicação
O artigo cita dois lugares onde as políticas aprovadas são executadas: o AgentCore Gateway e um Strands Box.

> 🔎 Contexto adicionado: Um gateway, aqui, é um serviço que fica entre o agente e as ferramentas que ele chama, de modo que cada chamada pode ser verificada no caminho. O artigo não explica o Strands Box além de citá-lo como ponto de aplicação.

## Tirar as regras do system prompt
O argumento para desenvolvedores é que uma regra como `deny any refund over $500`, uma das duas regras do agente de exemplo de reembolso da AWS, não precisa mais viver em um system prompt que o modelo pode ignorar. Um prompt como `govern my agent` inicia um ciclo de revisão. O Greenlight redige políticas a partir de procedimentos, regulamentações e traces registrados, incluindo regras não escritas, e então procura lacunas, conflitos e combinações arriscadas de acesso. Nada é aplicado até que uma pessoa aprove um conjunto de políticas. A aplicação ocorre no gateway ou na box, então o agente continua funcionando se o serviço do Greenlight estiver indisponível. Um gateway pode começar em modo somente log; um Strands Box não tem modo somente log.

> ❌ **Anti-padrão — Regras apenas no prompt:** um limite como um teto de reembolso escrito apenas como uma linha no system prompt. **Por que as pessoas fazem isso:** a forma mais simples de declarar uma regra é no prompt; o artigo não discute a motivação. **Consequência:** a regra vale apenas enquanto o modelo a seguir, e nada fora do agente a verifica. **Correção:** redija a regra como uma política, verifique-a e aplique-a no gateway ou na box.

### Portão de aprovação humana
Nesse desenho, uma pessoa fica entre a redação e a aplicação. O Greenlight pode propor políticas a partir de procedimentos e traces, mas nenhuma entra em vigor até que um revisor aprove o conjunto inteiro. A aprovação é, portanto, um passo deliberado, não um efeito colateral da saída do modelo. O artigo não diz quem deve aprovar nem como a revisão deve ser dimensionada.

### Modo somente log
Um gateway pode executar políticas em modo somente log, que registra decisões sem bloquear chamadas, como o nome sugere. O artigo não dá mais detalhes sobre ele. Um Strands Box não tem esse modo, então a aplicação ali é imediata assim que as políticas estiverem ativas.

## Como as políticas são escritas e verificadas
O Greenlight escreve as políticas em Dogwood, uma linguagem de código aberto que estende o Cedar com condições temporais sobre chamadas anteriores na mesma sessão. Segundo a AWS, um LLM redige as regras; em seguida, o raciocínio automatizado, a mesma família de técnicas usada no IAM Access Analyzer, traduz o conjunto para lógica formal, e um solver pesquisa todas as sequências possíveis de chamadas em uma sessão em busca de uma que quebre uma regra. Antes de um conjunto ser ativado, o Greenlight pode validar as políticas contra o schema das ferramentas, reproduzir chamadas registradas e executar property checks que retornam Verified, Not verified ou Inconclusive.

### Dogwood
O Dogwood é a linguagem de políticas em que o Greenlight escreve sua saída. Sua principal adição à linguagem base são as condições temporais, que permitem que uma regra dependa do que o agente fez antes na mesma sessão. O artigo a apresenta como código aberto.

> 🔎 Contexto adicionado: O Cedar é a linguagem de políticas da AWS para decisões de acesso. O IAM Access Analyzer é um serviço da AWS que raciocina sobre quem pode acessar o quê, que é a família de técnicas que o artigo compara ao raciocínio automatizado.

### Condições temporais
Uma condição temporal vincula uma regra a chamadas anteriores em uma sessão, e não apenas à chamada atual. No exemplo de reembolso, um reembolso depende de uma consulta prévia de pedido, e essa consulta precisa ser recente. Em um gateway do AgentCore, políticas temporais normalmente olham apenas 24 horas para trás dentro de uma sessão.

### Property checks
Um property check pergunta se uma propriedade declarada vale em todo o comportamento modelado do agente. Cada verificação termina como Verified, Not verified ou Inconclusive. Inconclusive é um terceiro resultado, e o artigo observa que as verificações podem expirar por tempo e retornar esse resultado.

## O que as provas não cobrem
Essas provas são mais restritas do que alguns posts de lançamento sugerem. As limitações oficiais dizem que o analisador trata as entradas das ferramentas como qualquer valor do seu tipo, não lê o IAM nem um diretório da empresa, e assume que qualquer retorno bem tipado de ferramenta é possível; portanto, um trace mostra que as políticas não bloqueariam uma sequência, e não que ela vai acontecer. As verificações podem expirar com resultado Inconclusive. Em um gateway do AgentCore, valores monetários são arredondados para quatro casas decimais, e as políticas temporais normalmente olham apenas 24 horas para trás dentro de uma sessão.

### Premissas por trás de uma prova
Uma prova é tão ampla quanto o seu modelo. Aqui, o modelo permite que qualquer valor do tipo certo represente uma entrada de ferramenta, ignora dados do IAM e de diretórios, e trata qualquer retorno bem tipado como possível. Sob essas premissas, uma verificação mostra o que as políticas não impediriam, não o que o agente vai fazer.

> ❌ **Anti-padrão — Ler uma prova como garantia:** tratar um resultado Verified como prova de que o agente não vai quebrar a regra. **Por que as pessoas fazem isso:** uma verificação aprovada soa como garantia, e posts de lançamento podem apresentá-la assim. **Consequência:** lacunas fora do modelo, como casos que as premissas excluem, passam despercebidas. **Correção:** liste as premissas do modelo e, em seguida, reproduza traces reais registrados contra o conjunto de políticas.

## Um teste inicial de primeiras impressões
Em uma análise de primeiras impressões, Fabio Douek executou o exemplo de reembolso da AWS na própria conta. O teto de $500 foi verificado, mas a regra de consulta prévia não: o primeiro rascunho só procurava a resposta da consulta, então um pedido logo fora da janela de 24 horas ainda contava. Depois que uma quarta política exigiu que o próprio pedido estivesse dentro da janela, as verificações passaram. Quando ele perguntou se o conjunto bloqueava um segundo reembolso do mesmo pedido, o serviço mostrou que "nunca mais de $500" não significa "nunca reembolsar um pedido duas vezes". Segundo ele, a maior parte do tempo foi gasta na configuração da prévia, e não no próprio Greenlight.

### Regra de consulta prévia
Uma regra de consulta prévia exige que uma consulta de pedido aconteça antes de um reembolso, dentro de uma janela de tempo. O primeiro rascunho verificava apenas que existia uma resposta de consulta, então um pedido enviado logo depois da janela de 24 horas ainda passava. A correção foi uma quarta política exigindo que o próprio pedido estivesse dentro da janela. O caso mostra que o limite de tempo precisa se vincular à ação verificada, e não apenas ao passo anterior.

### Lacuna de ação duplicada
Cada regra pode passar na própria verificação enquanto o conjunto ainda deixa escapar um caso. O teto de $500 limita o valor, mas não impede que o mesmo pedido seja reembolsado duas vezes.

> 🔎 Contexto adicionado: Reembolsar o mesmo pedido duas vezes é uma questão de idempotência, a propriedade de que repetir uma operação tem o mesmo efeito que executá-la uma vez. O artigo não usa esse termo.

## Dúvidas de fora da AWS
André Platzer, professor do Karlsruhe Institute of Technology, fez um ponto semelhante na IEEE Spectrum, dizendo:

> There is no formal way to go from the informal to the formal, so you're never really sure whether the informal natural English language was rendered correctly in logic.
> *Tradução livre:* Não existe um caminho formal do informal para o formal, então você nunca tem certeza se a linguagem natural informal em inglês foi representada corretamente em lógica.

Separadamente, o engenheiro de plataforma Aditya Aggarwal comentou no X:

> AWS says Greenlight checks every tool call and enforces the policy outside the harness, on AgentCore Gateway or Strands Box. Does that mean it sees the bash command, or the API call the command turns into? An agent with a shell can reach the same action ten ways.
> *Tradução livre:* A AWS diz que o Greenlight verifica cada chamada de ferramenta e aplica a política fora do harness, no AgentCore Gateway ou no Strands Box. Isso significa que ele enxerga o comando bash, ou a chamada de API em que o comando se transforma? Um agente com shell pode chegar à mesma ação de dez maneiras.

### Tradução de linguagem natural para lógica
O ponto de Platzer é que nenhum método formal verifica o passo entre uma regra informal e uma fórmula lógica. Uma política verificada, portanto, prova a fórmula, não que a fórmula diz o que a regra em inglês queria dizer. As equipes precisam revisar a tradução além do resultado do solver.

### Cobertura de ações
A pergunta de Aggarwal é se uma política enxerga o comando de shell ou a chamada de API em que o comando se transforma. Uma mesma ação pode ser alcançada de muitas maneiras, então uma regra escrita para uma ferramenta pode deixar passar outro caminho para o mesmo efeito. O artigo levanta isso como questão em aberto e não responde.

## Onde o Greenlight se encaixa na pilha da AWS
O Greenlight fica sobre o AgentCore Policy, que já autoriza chamadas de ferramentas no gateway com Cedar e, desde agosto, com Dogwood. As checagens do Amazon Bedrock Guardrails Automated Reasoning avaliam o que um modelo diz, não se uma chamada de ferramenta pode prosseguir. Equipes que escrevem políticas à mão podem usar a CLI do Dogwood ou motores mais gerais, como o Open Policy Agent. O NVIDIA NeMo Guardrails adota uma abordagem programável, em grande parte com o modelo no ciclo, em vez de um solver sobre todas as sequências de chamadas.

### AgentCore Policy
O AgentCore Policy é a camada que decide a autorização de chamadas de ferramentas no gateway, usando Cedar e, desde agosto, Dogwood. O Greenlight acrescenta redação e verificação por cima. Na divisão do artigo, o AgentCore Policy autoriza as chamadas, enquanto o Greenlight produz e verifica as políticas.

### Open Policy Agent
> 🔎 Contexto adicionado: O Open Policy Agent é um motor de políticas de propósito geral, ao qual serviços consultam para decisões de allow ou deny. O artigo o cita apenas como opção para equipes que escrevem políticas à mão.

### Guardrails com o modelo no ciclo
O NeMo Guardrails é descrito como uma abordagem programável em que um modelo fica em grande parte no ciclo. O artigo o contrapõe ao solver do Greenlight, que pesquisa todas as sequências possíveis de chamadas de ferramentas. As duas abordagens respondem a perguntas diferentes: o que o modelo diz, versus se uma chamada de ferramenta pode prosseguir.

## 🧠 Modelos mentais
### Aplicar fora do ciclo
**O modelo:** uma regra que o agente pode ler e ignorar é um conselho. Uma regra verificada e aplicada por um componente fora do controle do agente é um portão.
**Como aplicar:** mantenha limites rígidos, como um teto de reembolso, no gateway ou na box, e use o prompt apenas como orientação.

### Uma prova responde à pergunta para a qual foi feita
**O modelo:** um resultado Verified vale para as entradas, tipos e retornos modelados. Ele não diz nada sobre o comportamento fora desse modelo.
**Como aplicar:** antes de confiar em uma verificação, anote as suas premissas e, em seguida, teste cada política contra um trace registrado que tente os casos que o modelo deixou de fora.

## 🔑 Principais conclusões
- O Greenlight redige políticas a partir de procedimentos, regulamentações e traces registrados, e nada é aplicado até que uma pessoa aprove o conjunto.
- A aplicação ocorre no AgentCore Gateway ou em um Strands Box, então não depende da conformidade do próprio agente.
- O Dogwood estende o Cedar com condições temporais sobre chamadas anteriores em uma sessão, então as regras podem se referir a sequências.
- Os três resultados de verificação são Verified, Not verified e Inconclusive, e Inconclusive pode vir de um timeout.
- Passar em cada regra não significa que o conjunto cobre todos os casos: o teto de reembolso não impediu um segundo reembolso do mesmo pedido.
- Traduzir uma regra informal para lógica é um passo que nenhuma verificação formal confirma, então a tradução precisa de revisão.
- O Greenlight fica sobre o AgentCore Policy, que já autoriza chamadas de ferramentas com Cedar e Dogwood.

## 🏛️ Para o Kenji
Em trabalho de arquitetura, isso se encaixa em governança de agentes: onde vivem as regras de acesso a ferramentas, quem as aprova e onde são aplicadas. Uma pergunta útil de design é como o conjunto de políticas aprovado se mantém atualizado conforme procedimentos e traces mudam, e quem é responsável pela lacuna entre a redação em inglês de uma regra e a sua codificação formal. Esta é a sua interpretação, não a do autor.

## 📚 Plano de leitura
### A partir do artigo
- [AWS Introduces Greenlight to Draft and Formally Verify Policies for AI Agents](https://www.infoq.com/news/2026/12/aws-greenlight-agents/) — a notícia de origem, para a redação exata das citações e as limitações declaradas.

### Para aprofundar
- Linguagem de políticas Cedar — a linguagem base que o Dogwood estende; leia-a para ver o que as condições temporais acrescentam.
- IAM Access Analyzer — o serviço da AWS cuja família de raciocínio o artigo compara ao Greenlight.
- Open Policy Agent — um motor de políticas de propósito geral, a alternativa citada no artigo para políticas escritas à mão.
- NVIDIA NeMo Guardrails — o contraste com o modelo no ciclo em relação a um solver sobre chamadas de ferramentas.
- Raciocínio automatizado e a lacuna entre informal e formal — o problema central que Platzer levanta.

## Conceitos
- [Agente de IA](/pt-br/concepts/ai-ml/ai-agent.md)
- [Harness de agente](/pt-br/concepts/ai-ml/agent-harness.md)
- [Autenticação vs autorização](/pt-br/concepts/security/authentication-authorization.md)
- [Human-in-the-loop](/pt-br/concepts/ai-ml/human-in-the-loop.md)
- [Segurança de IA e aprendizado de máquina adversarial](/pt-br/concepts/security/ai-security.md)
- [Raciocínio automatizado](/pt-br/concepts/software-engineering/automated-reasoning.md)
- [Idempotência](/pt-br/concepts/backend-systems/idempotency.md)
