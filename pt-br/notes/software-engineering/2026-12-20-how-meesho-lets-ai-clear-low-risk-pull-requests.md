---
type: Article Summary
title: Como a Meesho deixa a IA aprovar pull requests de baixo risco
description: A revisão de código com IA ganha confiança ao verificar os próprios achados contra o código e ao encaminhar mudanças de maior risco para humanos.
resource: https://openai.com/business/customer-stories/meesho-code-review-codex
tags:
- software-engineering
- delivery
- ai-agent
- multi-agent-orchestration
- adversarial-review
- human-in-the-loop
- large-language-model
- version-control-code-review
- blast-radius
- software-testing
- verification-tax
- tautological-test
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-20T06:47:00-03:00'
sources:
- resource: https://openai.com/business/customer-stories/meesho-code-review-codex
  title: How Meesho lets AI clear low-risk pull requests
  author: OpenAI
status: stable
source_url: https://openai.com/business/customer-stories/meesho-code-review-codex
source: OpenAI News
source_type: blog
published: '2026-12-15'
domain: software-engineering
subdomain: delivery
concepts:
- ai-agent
- multi-agent-orchestration
- adversarial-review
- human-in-the-loop
- large-language-model
- version-control-code-review
- blast-radius
- software-testing
- verification-tax
- tautological-test
- architecture-governance
selected_by: theme
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/43cbaf74172d81cba156ee828f38f2d4
lang: pt-br
translation_of: /notes/software-engineering/2026-12-20-how-meesho-lets-ai-clear-low-risk-pull-requests.md
---

## 🎯 Tese central
Um revisor de código com IA só ganha confiança ao verificar os próprios achados contra o código e ao encaminhar mudanças de maior risco para humanos, de modo que a aprovação automática se aplique apenas a mudanças de baixo risco com todos os comentários resolvidos.

## 🧭 Por que o autor escreveu o texto
À medida que a IA escreve mais código, uma mudança pode parecer segura em um serviço e ainda assim quebrar os serviços que dependem dela. A Meesho construiu o mReview para detectar esses problemas enquanto os desenvolvedores ainda estão trabalhando em uma mudança, e o artigo argumenta que o teste certo para uma ferramenta assim é saber se os engenheiros agem sobre os comentários dela.

## Introdução (a abertura sem título do artigo)
### Confiança dos desenvolvedores como resultado medido
A Meesho é um marketplace indiano de e-commerce cujos clientes muitas vezes vivem fora das grandes cidades e compram online pela primeira vez. A empresa acompanha duas proporções do mReview: a parcela de bugs que o mReview encontra por conta própria e a parcela de comentários dele que os desenvolvedores resolvem. Para o principal engenheiro Vibin Reddy, a segunda medida é o sinal mais claro de confiança, nas palavras dele: "Sabemos que os desenvolvedores confiam na ferramenta só se eles estiverem resolvendo os comentários." A ideia é que um comentário só é útil se alguém agir sobre ele, então a resolução é um sinal melhor do que o volume.

### Impacto entre serviços
O ponto de partida do artigo é que uma mudança pode estar localmente correta e ainda assim quebrar um serviço dependente. Revisar apenas o diff deixa isso passar, porque o risco está nos chamadores e nos serviços a jusante. Esse é o problema que o raio de impacto (blast radius) de uma mudança descreve: o conjunto de consumidores afetados quando uma interface muda. O mReview é projetado em torno desse risco.

### GPT-6.1 Sol e o SDK do Codex
O mReview é construído com o GPT-6.1 Sol, o modelo, e com o Codex SDK, a ferramenta usada para conduzi-lo. A razão do artigo para escolher o modelo é que a Meesho pode fazê-lo raciocinar sobre problemas que atravessam grandes volumes de código.

> 🔎 Contexto adicional: um SDK é uma biblioteca que permite que um programa próprio chame as capacidades de um produto a partir do código, em vez de pela interface do usuário. O artigo não diz quais chamadas de SDK o mReview faz nem como elas estão conectadas.

## Verificar as evidências antes de sinalizar um bug
Os bugs mais difíceis de pegar em revisão costumam estar fora das linhas que um engenheiro alterou. Por isso, os agentes do mReview leem o código em torno de uma mudança, e não apenas a mudança em si. Três tipos de agentes trabalham em paralelo: um procura erros na forma como o código funciona, outro procura problemas de segurança e outro procura mudanças que possam deixar uma aplicação mais lenta.

### Revisão em múltiplos agentes com agentes especialistas
Cada especialista é um agente de modelo de linguagem com uma tarefa restrita, e os agentes rodam lado a lado em vez de funcionar como um revisor geral único. O artigo diz que os agentes de detecção sinalizam possíveis problemas mesmo quando não têm certeza, porque, nesta etapa, um bug perdido custa mais do que um alarme falso. O desenho aceita ruído na detecção e o remove depois.

### Agente verificador que exige evidência no código
Um agente separado verifica cada achado. Ele rastreia a mudança pelo código que a chama e pelos serviços com os quais ela interage. Se não conseguir apontar código que sustente o achado, o mReview deixa o achado de fora dos comentários do pull request. Trata-se de uma verificação adversarial: a tarefa de um segundo agente é encontrar a falha na afirmação do primeiro, e não repeti-la.

### Deduplicação e filtragem por severidade
Outro agente combina achados duplicados e seleciona os problemas mais importantes para publicar. Apenas bloqueadores e avisos chegam ao pull request. O artigo não define esses dois níveis em detalhe, então o leitor não deve presumir um significado exato além do fato de que são os únicos publicados.

> 🔎 Contexto adicional: "Blocker" e "warning" são rótulos de severidade de revisão. O artigo não descreve como o sistema os atribui, então trate os rótulos como termos do artigo.

> ❌ **Antipadrão — publicar achados não verificados:** enviar a saída de todo detector diretamente para o pull request. **Por que as pessoas fazem isso:** detectores que sinalizam problemas incertos parecem minuciosos, e cada comentário extra parece cobertura extra. **Consequência:** os revisores recebem muitos comentários que não apontam para código real, e deixam de confiar na ferramenta, o que o indicador de comentários resolvidos mostraria. **Correção:** colocar uma etapa de verificação entre a detecção e a publicação, e descartar qualquer achado que não consiga citar código de apoio.

O argumento de Vibin sobre custo explica por que esse desenho é prático. Ele diz que o GPT-6.1 Sol permite à Meesho "jogar problemas muito difíceis e também muitos dados nele, o que antes era muito caro e simplesmente não escalaria". Rodar vários agentes e um verificador só é viável se o modelo conseguir raciocinar sobre grandes volumes de código a um custo razoável.

## Pegando um ponto cego em um teste automatizado
Em um exemplo, um pull request acrescentou preços de produtos a um relatório analítico, junto com um teste que deveria verificar se cada preço continuava associado ao item certo na página. O teste, porém, dava a todos os itens o mesmo preço.

O mReview sinalizou o problema em um comentário que marcou como bloqueador. Trocar dois itens não mudaria o resultado, então o teste passaria mesmo se a ordem estivesse errada, e ele nunca verificava a qual item cada preço pertencia. O engenheiro deu a cada item o seu próprio preço, acrescentou a verificação que faltava e enviou a correção em poucos segundos, antes de a mudança ser mesclada.

### Um teste que não pode falhar
Um teste que não pode falhar dá falsa confiança. Sua asserção se mantém esteja o código certo ou errado, então o teste passa em verde enquanto o bug que deveria pegar continua ali. O ponto do artigo é que esse tipo de teste é fácil de deixar passar na revisão, porque nada quebra de forma visível. O exemplo mostra o mecanismo com clareza: quando todos os itens compartilham um único preço, um teste que verifica "preço corresponde ao item" se reduz a uma checagem que não distingue item nenhum.

> ❌ **Antipadrão — dados de teste que não distinguem resultados:** usar valores idênticos para todas as entradas, de modo que a asserção passa para qualquer saída com aparência correta. **Por que as pessoas fazem isso:** dados de fixture uniformes são rápidos de escrever e deixam a configuração parecer simples. **Consequência:** o teste passa quando a lógica está errada, como em uma ordem trocada, e não dá nenhum sinal. **Correção:** dar a cada caso dados distintos e verificar se uma implementação deliberadamente errada faz o teste falhar.

O artigo observa que detectar esses testes importa cada vez mais à medida que agentes de programação escrevem mais dos próprios testes. Isso se conecta ao imposto de verificação (verification tax), a parcela crescente do tempo de engenharia gasta na checagem de código gerado por IA. Testes escritos por agentes precisam do mesmo escrutínio que o código que cobrem.

## Reservar a revisão humana para mudanças de maior risco
O mReview também classifica o risco de cada pull request. Quando não tem certeza, atribui um nível de risco mais alto, para que um engenheiro possa olhar com mais atenção. O artigo descreve um portão de aprovação: o mReview aprova um pull request automaticamente apenas quando ele é classificado como de baixo risco e todos os comentários nele foram resolvidos.

A finalidade é direcionar a atenção escassa dos revisores. Mudanças de baixo risco andam mais rápido, e os revisores concentram o tempo em mudanças que possam afetar outros serviços. Observe que as duas condições precisam valer ao mesmo tempo: baixo risco sozinho não basta, e comentários resolvidos sozinhos também não.

## 🧠 Modelos mentais
### Verificar antes de publicar
**O modelo:** a saída de um detector é uma hipótese, não um achado, até que um segundo processo a rastreie até um código que a sustente. Achados sem evidência são descartados.
**Como aplicar:** em qualquer revisor ou scanner automatizado, acrescente uma etapa que precisa citar o caminho de código por trás de cada achado, e conte os achados que falham nessa etapa como um sinal de qualidade.

### Medir aceitação, não volume
**O modelo:** a medida útil de uma ferramenta de revisão é se os comentários dela são postos em prática, como resolvê-los, e não quantos comentários ela escreve.
**Como aplicar:** acompanhe a parcela de comentários resolvidos e a parcela de bugs encontrados antes do merge, e trate um aumento na contagem de comentários com a taxa de resolução estagnada como um alerta.

### Condicionar a autonomia a risco e resolução
**O modelo:** um sistema automatizado só pode aprovar uma mudança quando o risco é baixo e todos os seus achados estão fechados. Incerteza sobre o risco conta como alto risco.
**Como aplicar:** encaminhe mudanças ambíguas para revisão humana por padrão e exija as duas condições antes de qualquer aprovação automática.

## 🔑 Principais conclusões
- A Meesho mede o mReview pela parcela de comentários que os desenvolvedores resolvem, porque a resolução mostra que os engenheiros confiam na ferramenta.
- Os agentes do mReview leem o código em torno de uma mudança, já que os bugs mais difíceis estão fora das linhas alteradas.
- Os agentes de detecção sinalizam possíveis problemas mesmo quando não têm certeza, e um agente separado descarta qualquer achado que não consiga ligar a código de apoio.
- Apenas bloqueadores e avisos chegam ao pull request, depois que duplicatas são mescladas e os problemas mais importantes são selecionados.
- Um teste que dá a todos os itens o mesmo preço não consegue detectar itens trocados, e o mReview o sinalizou como bloqueador antes do merge.
- O mReview eleva o nível de risco quando tem dúvida, e só aprova automaticamente pull requests de baixo risco com todos os comentários resolvidos.

## 🏛️ Para o Kenji
Esta é a sua interpretação, não a do autor. O padrão se aplica diretamente à governança de arquitetura: um controle de revisão que verifica o raio de impacto entre serviços e encaminha mudanças incertas para pessoas é um mecanismo de governança, e não apenas uma escolha de ferramenta. Seu trabalho em governança de IA poderia definir o padrão de evidência que um achado automatizado precisa atender antes de contar. A questão que isso levanta para você é qual limite de evidência e qual classificação de risco a sua própria organização aceitaria antes de deixar um agente aprovar uma mudança sem um humano.

## 📚 Plano de leitura
### Do artigo
- [Meesho](https://www.meesho.com/) — a empresa e o contexto de seus clientes, para entender a escala dos sistemas envolvidos.
- [GPT-6.1 Sol](https://openai.com/index/introducing-gpt-6-1-sol/) — o modelo com que o mReview raciocina sobre grandes bases de código.
- [Codex SDK](https://developers.openai.com/codex/sdk/) — o SDK usado para construir os agentes de revisão.
### Para ir além
- Revisão adversarial — o padrão em que um segundo agente tenta refutar um achado antes que ele seja aceito.
- Raio de impacto de mudanças de interface — como medir quais consumidores uma mudança pode afetar.
- Imposto de verificação — quanto tempo de engenharia é gasto na checagem de código e testes escritos por IA.

## 🔗 Conceitos
- [Agente de IA](/pt-br/concepts/ai-ml/ai-agent.md)
- [Orquestração multiagente](/pt-br/concepts/ai-ml/multi-agent-orchestration.md)
- [Revisão adversarial](/pt-br/concepts/ai-ml/adversarial-review.md)
- [Humano no circuito (human-in-the-loop)](/pt-br/concepts/ai-ml/human-in-the-loop.md)
- [Grande modelo de linguagem e modelo de fundação](/pt-br/concepts/ai-ml/large-language-model.md)
- [Controle de versão e revisão de código](/pt-br/concepts/software-engineering/version-control-code-review.md)
- [Raio de impacto (blast radius)](/pt-br/concepts/software-engineering/blast-radius.md)
- [Teste de software](/pt-br/concepts/software-engineering/software-testing.md)
- [Imposto de verificação (verification tax)](/pt-br/concepts/software-engineering/verification-tax.md)
- [Teste tautológico](/pt-br/concepts/software-engineering/tautological-test.md)
- [Governança de arquitetura](/pt-br/concepts/architecture/architecture-governance.md)
