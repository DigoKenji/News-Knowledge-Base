---
type: Article Summary
title: Vercel CDN adiciona regras de bypass de cache para frameworks
description: A Vercel permite que frameworks emitam regras declarativas de bypass de cache, e o Next.js as usa para contornar o cache apenas quando faltam metadados voltados a bots.
resource: https://vercel.com/changelog/vercel-cdn-adds-cache-bypass-rules-for-frameworks
tags:
- cloud-infra
- caching
- serverless
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-04T06:47:00-03:00'
sources:
- resource: https://vercel.com/changelog/vercel-cdn-adds-cache-bypass-rules-for-frameworks
  title: Vercel CDN adds cache bypass rules for frameworks
  author: Steven Salat
status: stable
source_url: https://vercel.com/changelog/vercel-cdn-adds-cache-bypass-rules-for-frameworks
source: Vercel
source_type: blog
published: '2026-12-03'
domain: cloud-infra
concepts:
- caching
- serverless
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/42cbaf74172d81dc8a18df911a7adf6c
lang: pt-br
translation_of: /notes/cloud-infra/2026-12-04-vercel-cdn-adds-cache-bypass-rules-for-frameworks.md
---

## 🎯 Tese central
Frameworks agora podem declarar regras de bypass de cache, e o Next.js as usa para contornar o cache para bots com HTML limitado somente quando uma página em cache não tem os metadados do `<head>`.

## 🧭 Por que o autor escreveu o texto
O artigo parte de uma lacuna de cache em páginas parcialmente pré-renderizadas. O Next.js contornava o cache para toda requisição vinda de bots com HTML limitado, porque esses bots precisam de metadados `<head>` completos e o framework não conseguia saber se a página em cache os incluía. Se a tese se confirma, o framework pode contornar o cache apenas quando os metadados estão de fato ausentes.

## O que mudou: regras de bypass de cache para frameworks
Frameworks agora podem adicionar regras `afterCacheBypass` à sua saída. Cada regra decide se uma página em cache é servida ou contornada, com base em cabeçalhos da requisição recebida, da resposta em cache, ou de ambos. O framework declara a condição, e a plataforma a aplica em cada requisição.

### Regra de bypass de cache
Uma regra de bypass de cache é uma condição declarativa anexada a uma página em cache. Quando uma requisição chega, a plataforma verifica a condição. Se ela bate, a plataforma ignora a cópia armazenada e executa a função que produz uma resposta nova. Se não bate, a cópia armazenada é servida normalmente. Como a condição pode examinar a resposta em cache, a regra pode fazer uma pergunta sobre o próprio cache, e não apenas sobre a requisição.

### Caching
Cache mantém uma cópia de uma resposta para que requisições posteriores possam ser atendidas sem gerar a resposta novamente. O benefício é menor latência e menos carga sobre a origem. O custo é que a cópia pode estar desatualizada ou ser inadequada para um determinado solicitante. Regras de bypass são uma forma de decidir, requisição por requisição, quando a cópia armazenada não é aceitável, mantendo o cache para todo o resto.

## Como frameworks declaram as regras
Regras de bypass são definidas pela Build Output API, que frameworks podem usar para produzir uma implantação na Vercel com recursos da plataforma, como Vercel Functions, roteamento e cache. Por isso, as regras pertencem à saída de build do framework, e não a uma configuração separada escrita à mão.

> 🔎 Contexto adicional: Uma implantação (deployment) é o conjunto de arquivos construídos e de configuração que a plataforma serve. Neste artigo, o framework escreve essa configuração, então a regra acompanha a versão do framework que a emite.

### Build Output API
A Build Output API é a interface pela qual um framework descreve o que construiu, para que a plataforma possa implantá-lo corretamente. O artigo cita três recursos da plataforma que a saída pode controlar: Vercel Functions, roteamento e cache. Como as regras de bypass ficam dentro dessa saída, um framework pode entregá-las como parte de seu lançamento normal. A equipe da aplicação não precisa escrever a regra em uma configuração de cache separada para obter o comportamento.

### Configuração de afterCacheBypass
O artigo traz este exemplo, que define uma regra:

```json
{  "version": 3,  "afterCacheBypass": [    {      "name": "HTML Limited Bots",      "hasAll": [        {          "type": "request.header",          "key": "user-agent",          "value": { "re": "Bingbot|Discordbot|Slackbot|Twitterbot|WhatsApp" }        },        {          "type": "cache.response.header",          "key": "x-has-head-metadata",          "value": { "eq": "0" }        }      ]    }  ]}
```

Contorna o cache para bots com HTML limitado quando a página em cache não tem metadados

**O que isso faz:**
- `"version": 3` define a versão do formato de configuração. O artigo usa o número sem explicar o esquema de versionamento, então trate o número como o formato que o exemplo exige.
- `"afterCacheBypass"` é o array que contém as regras. O exemplo tem uma regra, chamada "HTML Limited Bots".
- `"hasAll"`, pelo nome, exige que todas as condições da lista batam antes que a regra dispare. Aqui, isso significa que as duas condições devem valer ao mesmo tempo.
- A primeira condição lê o cabeçalho de requisição `user-agent` e o compara com uma expressão regular que lista Bingbot, Discordbot, Slackbot, Twitterbot e WhatsApp. É assim que a regra reconhece os bots.
- A segunda condição lê o cabeçalho `x-has-head-metadata` da resposta em cache e verifica se ele é igual a `"0"`. A legenda da própria regra diz que ela se aplica quando a página em cache não tem metadados, então o valor `"0"` é lido como o caso de ausência.
- Combinar as duas condições é a principal escolha de design. O bypass fica limitado ao tráfego de bots que receberia uma página em cache sem os metadados de que precisa.

## Como a Vercel avalia as regras
A Vercel verifica as regras em ordem. Se uma regra bate, a Vercel contorna o cache e invoca a função, e a resposta é servida com `x-vercel-cache: BYPASS`. Se nenhuma regra bate, a Vercel serve a página em cache. As regras se aplicam apenas a páginas pré-renderizadas, não a rotas de API nem a páginas renderizadas no servidor.

### Avaliação ordenada de regras
A avaliação é sequencial: a plataforma percorre a lista a partir da primeira regra. O artigo descreve uma correspondência como o gatilho para um bypass, e a ausência de correspondência como o gatilho para servir o cache. O padrão é, portanto, servir o cache, e uma regra existe apenas para nomear uma exceção. Cada regra deve ser escrita como uma exceção precisa, porque a resposta padrão da plataforma para qualquer requisição que não case com nenhuma regra é a página em cache.

### Páginas pré-renderizadas
> 🔎 Contexto adicional: Pré-renderizar significa gerar o HTML de uma página antecipadamente, no momento do build ou da revalidação, em vez de no momento da requisição. Uma página pré-renderizada, portanto, tem uma cópia armazenada que pode ser contornada.

O artigo limita as regras a páginas pré-renderizadas, então elas não afetam rotas de API nem páginas renderizadas no servidor. A fronteira importa ao desenhar uma regra: uma condição que depende da resposta em cache só faz sentido onde existe uma resposta em cache.

### x-vercel-cache: BYPASS
O artigo afirma que uma resposta servida após um bypass traz o cabeçalho `x-vercel-cache: BYPASS`. Isso dá um sinal visível na resposta de que o cache foi ignorado nesta requisição.

> 🔎 Contexto adicional: Usar esse cabeçalho para verificar uma regra em produção é uma leitura razoável do artigo, mas o próprio artigo não descreve um fluxo de depuração.

## Primeiro adotante: Next.js
O Next.js é o primeiro framework a usar essas regras. Antes, em páginas parcialmente pré-renderizadas, o Next.js contornava o cache para toda requisição de bots com HTML limitado, como Bingbot e Slackbot. Esses bots precisam de metadados `<head>` completos, e o Next.js não conseguia saber se a página em cache os incluía. O Next.js 16.5 contorna o cache apenas quando os metadados estão ausentes, sem nenhuma configuração além da atualização. No nextjs.org, mais de 70% dessas requisições agora são cache hits.

### Bots com HTML limitado
O artigo usa o termo bots com HTML limitado para rastreadores e bots de pré-visualização de links que leem o HTML do servidor e precisam que seus metadados estejam completos. Ele cita Bingbot e Slackbot como exemplos, e a regra do exemplo anterior lista cinco bots.

> 🔎 Contexto adicional: O `<head>` de um documento HTML contém os metadados que esses bots leem. O artigo não lista quais tags são obrigatórias, então os requisitos exatos devem ser verificados na documentação do Next.js vinculada.

> ❌ **Anti-padrão: contornar o cache para toda requisição de um bot conhecido:** Enviar todas as requisições de um rastreador conhecido para além do cache, independentemente do conteúdo da página em cache. **Por que as pessoas fazem isso:** O cache não consegue saber se a página em cache tem os metadados de que o bot precisa, então um bypass generalizado é a única opção segura. **Consequência:** Toda requisição de bot chega à função, que é o que o artigo descreve o Next.js fazendo antes dessa mudança. **Correção:** Incluir na regra o estado de metadados da resposta em cache, como faz a regra do Next.js, para que o bypass só dispare quando os metadados estiverem ausentes.

### Páginas parcialmente pré-renderizadas
> 🔎 Contexto adicional: Uma página parcialmente pré-renderizada mistura partes geradas antecipadamente com partes renderizadas por requisição. O problema do artigo está na parte estática, porque é ela que tem uma cópia armazenada para contornar ou servir.

O artigo usa este caso para mostrar por que a regra precisou da resposta em cache, e não apenas da requisição. Somente a cópia armazenada pode revelar se os metadados do head estão presentes, então uma regra que olha apenas a requisição não consegue tomar a decisão correta.

### Cache hit
Um cache hit ocorre quando uma requisição é atendida a partir de uma cópia armazenada, sem executar a função. A estatística do artigo é que mais de 70% das requisições de bots com HTML limitado no nextjs.org agora são cache hits. Cada acerto evita uma invocação de função, e é por isso que restringir o bypass importa. O número se aplica ao nextjs.org especificamente, então deve ser lido como o resultado de um site, e não como uma taxa geral.

## Onde configurar
O artigo aponta para a documentação de `afterCacheBypass` para escrever uma primeira regra. Para usuários do Next.js, a mudança de comportamento não exige configuração além da atualização para a versão 16.5. A sintaxe de regras só é necessária quando um framework ou uma aplicação quer definir sua própria condição de bypass.

## 🧠 Modelos mentais
### Cache por padrão, bypass com evidência
**O modelo:** Uma resposta em cache é servida, a menos que a requisição ou a resposta em cache traga evidência de que ela não é adequada para este solicitante. A regra nomeia essa evidência, para que o padrão continue rápido.
**Como aplicar:** Quando uma decisão depende tanto da requisição quanto da resposta armazenada, escreva a condição dos dois lados, como faz a regra do Next.js no artigo.

### Restrinja o bypass ao caso que falha
**O modelo:** Contorne apenas o subconjunto de requisições que o cache não consegue servir corretamente, e não uma classe inteira de tráfego. A mudança do Next.js passou de toda requisição de bot para apenas as requisições de bot cuja página em cache não tem metadados.
**Como aplicar:** Pergunte qual propriedade da resposta em cache a torna errada para este solicitante, e coloque essa propriedade na condição da regra.

## 🔑 Principais conclusões
- Frameworks podem declarar regras de bypass de cache pela Build Output API, então as regras viajam como parte da saída de implantação do framework.
- Uma regra pode casar com cabeçalhos da requisição, da resposta em cache, ou de ambos. O exemplo do artigo combina uma expressão regular de user-agent de bot com uma verificação de metadados ausentes.
- A Vercel verifica as regras em ordem. Uma correspondência contorna o cache e invoca a função; nenhuma correspondência serve a página em cache.
- Regras de bypass se aplicam apenas a páginas pré-renderizadas, não a rotas de API nem a páginas renderizadas no servidor.
- O Next.js 16.5 contorna o cache para bots com HTML limitado somente quando a página em cache não tem metadados do head, sem configuração além da atualização.
- Antes dessa mudança, o Next.js contornava o cache para toda requisição de bot com HTML limitado em páginas parcialmente pré-renderizadas. No nextjs.org, mais de 70% dessas requisições agora são cache hits.
- Respostas contornadas trazem o cabeçalho `x-vercel-cache: BYPASS`.

## 🏛️ Para o Kenji
Esta é a sua interpretação, não a do autor. No trabalho de um arquiteto, o padrão é tirar uma decisão transversal de cache do código de cada rota e colocá-la em configuração declarativa que o framework controla. A mesma forma poderia se aplicar sempre que uma decisão de cache depender de quem pergunta, como rastreadores, pré-visualizações de links ou outros consumidores com requisitos específicos. A pergunta que ela levanta: como sua equipe verificaria que um bypass condicional dispara apenas quando previsto, quando o sinal é um cabeçalho de uma resposta em cache que o solicitante nunca vê?

## 📚 Plano de leitura
### Do artigo
- [Build Output API](https://vercel.com/docs/build-output-api) — o mecanismo que leva as regras de bypass até a implantação.
- [Next.js](https://nextjs.org/) — o primeiro framework a usar essas regras.
- [Bots com HTML limitado](https://nextjs.org/docs/app/api-reference/config/next-config-js/htmlLimitedBots) — o comportamento dos bots do qual a mudança depende.
- [Next.js 16.5](https://nextjs.org/blog/next-16-5) — a versão que mudou o comportamento.
- [Documentação de `afterCacheBypass`](https://vercel.com/docs/build-output-api/configuration#aftercachebypass) — a referência para escrever a primeira regra.

### Para se aprofundar
- Cabeçalhos de cache HTTP e chaves de cache — como os cabeçalhos de requisição e de resposta decidem o que um cache pode servir.
- Metadados para rastreadores e pré-visualização de links — o que os bots leem no head do documento, e o que acontece quando ele está incompleto.
- Pré-renderização parcial — como uma única página mistura partes estáticas e dinâmicas.

## Conceitos
- [Caching](/pt-br/concepts/backend-systems/caching.md)
- [Serverless](/pt-br/concepts/cloud-infra/serverless.md)
