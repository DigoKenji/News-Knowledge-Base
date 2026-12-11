---
type: Article Summary
title: Quanta água e eletricidade a IA usa?
description: Medido por consulta, o ChatGPT e o Codex usam pequenas quantidades de água e eletricidade, mas os números variam muito conforme a consulta, o escopo e o local.
resource: https://openai.com/index/how-much-water-and-electricity-does-ai-use
tags:
- cloud-infra
- training-vs-inference
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-11T06:47:00-03:00'
sources:
- resource: https://openai.com/index/how-much-water-and-electricity-does-ai-use
  title: How much water and electricity does AI use?
status: stable
source_url: https://openai.com/index/how-much-water-and-electricity-does-ai-use
source: OpenAI News
source_type: blog
published: '2026-12-09'
domain: cloud-infra
concepts:
- training-vs-inference
selected_by: theme
content: open
complete: 'yes'
lang: pt-br
translation_of: /notes/cloud-infra/2026-12-11-how-much-water-and-electricity-does-ai-use.md
notion_url: https://app.notion.com/p/433baf74172d81d18597ec810dd98c88
---

## 🎯 Tese central
A água e a eletricidade usadas para responder a uma consulta no ChatGPT ou no Codex são muito pequenas, mas qualquer número isolado só faz sentido quando seu escopo, sua dispersão entre consultas e sua localização forem informados.

## 🧭 Por que o autor escreveu
As estimativas públicas sobre o consumo de água e de energia da IA variaram de uma garrafa de água por e-mail de 100 palavras a cinco gotas de água por prompt típico, e o artigo parte desse desacordo. Se os números medidos estiverem corretos, usuários, comunidades e formuladores de políticas podem avaliar a pegada da IA a partir de uma referência única e baseada em dados, em vez de estimativas que medem coisas diferentes.

## As estimativas conflitantes
Estimativas iniciais sugeriam que gerar um único e-mail de 100 palavras usava o equivalente a uma garrafa de água, e que criar um vídeo de IA de cinco segundos usava tanta eletricidade quanto operar um micro-ondas por mais de uma hora. Números mais recentes de empresas de IA são bem menores, como cinco gotas de água por um prompt típico. A resposta do autor para "qual deles está certo?" é que estudos diferentes medem coisas diferentes, e cada estudo usa premissas, locais e fontes de energia distintos.

### Uso direto versus indireto
O uso direto é a água e a eletricidade necessárias para operar e resfriar um data center. O uso indireto inclui também a água que as usinas consomem para gerar a eletricidade. Um estudo que conta apenas o uso direto e outro que conta ambos vão informar totais diferentes para a mesma consulta, então seus números não são comparáveis como estão. O estudo do artigo informa os dois tipos.

> 🔎 Contexto adicionado: o artigo não diz por que as pessoas comparam esses números; o anti-padrão abaixo descreve o erro comum que ele alerta.

> ❌ **Anti-padrão — comparar números de destaque entre estudos:** colocar lado a lado a estimativa de "uma garrafa de água" e a de "cinco gotas" como se ambas medissem a mesma coisa. **Por que as pessoas fazem isso:** números de destaque são fáceis de citar sem o método. **Consequência:** a diferença parece uma divergência sobre a pegada da IA, quando parte dela é uma diferença de escopo. **Correção:** antes de comparar, verifique se cada número é direto ou indireto e quais locais e fontes de energia ele assume.

## Como a OpenAI mediu
A empresa estimou quanta água e eletricidade foram necessárias para responder a uma consulta no ChatGPT e no Codex em julho de 2026, usando solicitações reais e registros dos data centers que as atenderam. Ela afirma que este é o primeiro estudo do setor a informar tanto a água consumida nos data centers quanto a água consumida para gerar a eletricidade usada nas consultas de IA.

### A consulta como unidade de medida
Neste estudo, uma consulta é uma solicitação e tudo o que é necessário para respondê-la, incluindo várias etapas, buscas na web, imagens e áudio, além do resfriamento e dos equipamentos reserva necessários para atendê-la. A unidade importa porque refatorar código usa muito mais recursos do que pedir uma sugestão de receita. Os números descrevem uma consulta como o estudo a definiu, por isso não são uma propriedade universal de nenhum modelo específico.

## Como ler os números por consulta
O artigo informa três números para cada medida: a mediana, que representa uma consulta típica (metade usou menos, metade usou mais); a média; e o 90º percentil, que inclui algumas das maiores consultas. Cada mediana é um número separado, não uma parte da mesma consulta, então as medianas não devem ser somadas.

> 🔎 Contexto adicionado: o 90º percentil é o valor abaixo do qual ficam 90% das consultas.

> ❌ **Anti-padrão — somar as medianas:** somar as medianas de eletricidade, água e emissões para descrever uma consulta. **Por que as pessoas fazem isso:** as três colunas podem parecer partes de um único total. **Consequência:** a soma não descreve nenhuma consulta real, e por isso o artigo afirma que as medianas não devem ser somadas. **Correção:** informe cada medida com sua própria mediana, média e 90º percentil.

## Principais números de uma consulta
| Medida | Mediana | Média | 90º percentil |
|---|---|---|---|
| Eletricidade | 0.33 watt-hora (cerca de 15 segundos de TV) | 2.9 watts-hora (um pouco mais de dois minutos de TV) | 2.7 watts-hora (cerca de dois minutos de TV) |
| Água consumida no data center | 0.002 mililitro (uma gota do tamanho aproximado de uma semente de gergelim) | 0.97 mililitro (cerca de um quinto de uma colher de chá) | 1.0 mililitro (cerca de um quinto de uma colher de chá) |
| Água consumida para gerar eletricidade (apenas sites nos EUA) | 0.91 mililitro (cerca de um quinto de uma colher de chá) | 11 mililitros (um pouco mais de duas colheres de chá) | 11 mililitros (um pouco mais de duas colheres de chá) |
| Emissões (apenas sites nos EUA) | 0.15 grama de CO₂ equivalente (cerca de um carro a gasolina rodando dois pés, ou feet) | 1.5 grama (cerca de 20 pés, ou feet, de direção) | 1.5 grama (cerca de 20 pés, ou feet, de direção) |

### Por que médias e medianas divergem
A eletricidade mediana e a média ficam bem distantes porque uma pequena parcela de tarefas longas e exigentes usa muito mais energia do que a consulta típica. O exemplo do artigo é pedir ao Codex que selecione um candidato a fármaco líder com base em dados de laboratório. Essas tarefas puxam a média para cima, neste caso acima do 90º percentil: 2.9 watts-hora em média contra 2.7 watts-hora no 90º percentil.

### Resfriamento evaporativo e em circuito fechado
O consumo de água varia ainda mais, em parte porque os data centers do estudo usam sistemas de resfriamento diferentes. O resfriamento em circuito fechado recircula a mesma água, com um consumo contínuo de água muito baixo. O resfriamento evaporativo consome água, mas pode usar menos eletricidade. Os números informados refletem essa combinação de projetos.

## Tornando os números concretos
O autor converte os números em quantidades familiares. Essas comparações são por volume e não incluem a água usada para gerar eletricidade.

- Uma garrafa de meio litro de água: cerca de 250,000 consultas medianas, ou 500 no 90º percentil.
- Um banho (cerca de 60 litros): 30 milhões de consultas medianas, ou 60,000 no 90º percentil.
- Um dia de consumo doméstico de água de um americano médio (cerca de 310 litros): 155 milhões de consultas medianas, ou 310,000 no 90º percentil.
- Operar um micro-ondas por um minuto: 51 consultas medianas, ou cerca de 6 consultas médias.
- Preparar um bule de café: 364 consultas medianas, ou cerca de 40 consultas médias.
- Secar uma carga de roupa em uma secadora elétrica: 9,700 consultas medianas, ou cerca de 1,100 consultas médias.

O motorista americano médio dirige cerca de 22 milhas por dia, e esse trajeto produz cerca de tanto CO₂e quanto a geração da eletricidade para 58,000 consultas medianas, ou cerca de 5,800 consultas médias. Um cenário hipotético de um bilhão de consultas com a mesma composição usaria menos de 3% da eletricidade que as TVs das casas dos EUA consomem em um dia médio.

## O que o estudo não cobre
O artigo lista seus limites:

- **Amostra:** os dados cobrem pouco mais de um quarto da capacidade de inferência. Os data centers estudados são semelhantes ao restante da frota nas medidas verificadas, mas podem existir diferenças em outros lugares.
- **Geografia:** os dados de água e emissões da rede elétrica são apenas dos EUA, porque dados comparáveis da rede não estavam disponíveis em outros países.
- **Retrato instantâneo:** os números vêm de um único mês, e modelos, chips e uso mudam o tempo todo.
- **Incompletude:** os números de destaque excluem o treinamento, o tráfego de API, a construção de data centers e a fabricação de chips.
- **Consultas, não comunidades:** o estudo não mostra a pegada total da empresa nem como qualquer data center afeta o abastecimento de água ou a rede elétrica de uma comunidade. Como a empresa aluga capacidade em vez de construir a própria, não tem esses dados.

### Treinamento versus inferência
Treinamento é o momento em que os parâmetros de um modelo são aprendidos a partir dos dados, e inferência é quando o modelo treinado responde às consultas. Os números de destaque contam apenas a inferência. O artigo apresenta uma exceção para mostrar que a parcela excluída não é zero: para um modelo emblemático recente, o pré-treinamento equivale a cerca de 2.43 watts-hora por consulta até agora, número que cai conforme o modelo atende mais consultas.

### Emissões da rede versus compras de energia limpa
Os números de emissões refletem a rede elétrica local, não as compras de energia limpa. Para os sites do Google, diz o artigo, contar a energia renovável que os provedores compram reduz as emissões em 89%.

## A eficiência está avançando
De março a julho, a eletricidade média por consulta caiu 27% e a água média no data center caiu 49%, mesmo com as consultas usando mais tokens em média. O artigo afirma que a maior parte dessa queda veio de melhorias em seu software. O consumo total ainda pode crescer à medida que mais pessoas usam os produtos e fazem mais pedidos a eles.

> 🔎 Contexto adicionado: um token é um pedaço de texto, como uma palavra ou parte dela, que um modelo lê e escreve.

## Escolhas de design e trade-offs
Para cada data center, a abordagem da empresa em relação à água reflete as condições locais, incluindo resfriamento em circuito fechado ou de baixo consumo de água quando isso faz sentido. O artigo observa um trade-off: o resfriamento sem água pode consumir mais eletricidade, o que gasta água em outro lugar. É por isso que ele mede o uso direto e o indireto. Em energia, a empresa afirma que paga pelas melhorias de rede e pelos serviços elétricos que seus projetos exigem, e trabalha com as concessionárias para que os consumidores locais não arquem com esses custos.

## Compromissos para futuros data centers
Pelo Compromisso Nacional com as Comunidades, todo futuro data center que a empresa possuir e operar terá um plano hídrico personalizado, e a empresa informará publicamente a água que de fato utiliza. Alguns campi têm como meta repor mais água do que consomem. Em Milam County, Texas, a OpenAI e a SB Energy pretendem se tornar positivas em água nos primeiros cinco anos de operação, apoiando a conservação e a restauração hídricas locais. No Project Lighthouse, em Port Washington, Wisconsin, a Oracle e a Vantage tentam fazer o mesmo.

### Positivo em água
Um campus positivo em água repõe mais água do que consome. Os dois exemplos do artigo definem isso como meta nos primeiros anos de operação. O artigo não informa como essa meta será verificada além da divulgação pública descrita acima.

## Argumento final
O artigo defende que as pessoas têm razão em perguntar o que é necessário para operar a IA. Ao medir o que consome e o que emite, a empresa espera tomar decisões melhores e dar a usuários, comunidades e formuladores de políticas as informações necessárias para fazer o mesmo.

## 🔑 Principais conclusões
- A eletricidade mediana por consulta é de 0.33 watt-hora e a água mediana no data center é de 0.002 mililitro, enquanto as médias são de 2.9 watts-hora e 0.97 mililitro.
- Neste estudo, a eletricidade média por consulta fica acima do 90º percentil, porque algumas poucas tarefas longas e exigentes puxam a média para cima.
- Comparações de destaque dependem do escopo: se a água é direta ou indireta e qual design de resfriamento os data centers usam.
- Os números de água para eletricidade e de emissões cobrem apenas sites nos EUA, porque dados comparáveis da rede não estavam disponíveis em outros lugares.
- Os números de destaque excluem o treinamento e o tráfego de API, e a amostra cobre pouco mais de um quarto da capacidade de inferência.
- De março a julho, a eletricidade média por consulta caiu 27% e a água média dos data centers caiu 49%, principalmente por mudanças de software.

## 🧠 Modelos mentais
### Reporte a dispersão, não um único número
**O modelo:** um número por consulta esconde uma faixa ampla, porque a maioria das consultas é pequena e algumas são muito grandes. O artigo informa a mediana, a média e o 90º percentil para cada medida.
**Como aplicar:** peça os três valores antes de comparar dois sistemas ou dois períodos.

### Defina o limite antes de comparar
**O modelo:** um número depende do que ele conta: a consulta com seu resfriamento e equipamentos reserva, a água direta ou indireta e a rede elétrica local.
**Como aplicar:** escreva o limite ao lado de cada número antes de citá-lo ou de definir uma meta com base nele.

### Traduza para unidades do cotidiano
**O modelo:** watts-hora e mililitros são difíceis de imaginar, então o artigo os converte em segundos de TV, colheres de chá e milhas rodadas de carro.
**Como aplicar:** converta seus próprios números em uma unidade familiar e diga se ela exclui a água indireta, como o artigo faz nas comparações de volume.

## 🏛️ Para o Kenji
Sua interpretação, não a do autor: um número de recurso por requisição deve informar seu limite, sua distribuição e sua unidade antes de entrar em um plano de capacidade ou em um relatório de sustentabilidade. Aqui a média fica acima do 90º percentil, então um orçamento baseado em solicitações típicas subestimaria as pesadas. A pergunta que isso levanta: para suas cargas de trabalho de IA, o orçamento deve ser definido a partir da mediana, da média ou do 90º percentil?

## 📚 Plano de leitura
### Do artigo
- [How much water and electricity does AI use?](https://openai.com/index/how-much-water-and-electricity-does-ai-use) — o post original; ele leva a um relatório técnico completo, que o texto extraído não inclui.
### Para aprofundar
- Uso direto versus indireto de água na geração de eletricidade — para verificar os números indiretos que o artigo informa para os sites dos EUA.
- Resfriamento de data centers: designs em circuito fechado versus evaporativos — para entender o que impulsiona a grande variação no consumo de água.
- Avaliação do ciclo de vida para energia e emissões em computação — para comparar estudos que traçam seus limites de forma diferente.

## 🔗 Conceitos
- [Treinamento vs inferência](/pt-br/concepts/ai-ml/training-vs-inference.md)
