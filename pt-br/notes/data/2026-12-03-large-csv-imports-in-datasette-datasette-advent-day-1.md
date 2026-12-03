---
type: Article Summary
title: Importações de CSV grandes no Datasette (Datasette Advent, Dia 1)
description: O Datasette 1.0a46 permite importar arquivos CSV ou TSV de qualquer tamanho pelo navegador, lidos via streaming e enviados em lotes.
resource: https://simonwillison.net/2026/Dec/1/large-csv-imports-in-datasette-datasette-advent-day-1/
tags:
- data
- data-engineering
- batch-stream-processing
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-03T06:47:00-03:00'
sources:
- resource: https://simonwillison.net/2026/Dec/1/large-csv-imports-in-datasette-datasette-advent-day-1/
  title: Large CSV imports in Datasette (Datasette Advent Day 1)
  author: Simon Willison
status: stable
source_url: https://simonwillison.net/2026/Dec/1/large-csv-imports-in-datasette-datasette-advent-day-1/
source: Simon Willison
source_type: blog
published: '2026-12-01'
domain: data
subdomain: data-engineering
concepts:
- batch-stream-processing
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/42bbaf74172d818aa00fd8dad511c0bd
lang: pt-br
translation_of: /notes/data/2026-12-03-large-csv-imports-in-datasette-datasette-advent-day-1.md
---

## 🎯 Tese central
O Datasette 1.0a46 permite importar arquivos CSV ou TSV de qualquer tamanho para uma tabela pela ferramenta de upload do navegador, com o arquivo lido via streaming e processado no navegador, e enviado à API de inserção em lotes.

## 🧭 Por que o autor escreveu
O Datasette ganhou muitos recursos neste ano que o autor não explicou bem. Em dezembro, ele corrige isso com um vídeo curto por dia até o Natal, e este post apresenta o vídeo do Dia 1, que trata de um recurso lançado algumas horas antes.

## Entrada de link blog: o vídeo do Dia 1
O post é uma entrada de link blog datada de 1º de dezembro de 2026. Ele aponta para um vídeo do YouTube intitulado "Large CSV imports in Datasette (Datasette Advent Day 1)". A descrição da entrada diz que o autor acumulou "muitos recursos novos" no Datasette neste ano e não os explicou com clareza suficiente, por isso a solução é um calendário do Advent.

### Datasette
O artigo chama o Datasette de "my open source project" e diz que ele ganhou muitos recursos novos neste ano. Esses recursos são o tema da série. O motivo declarado pelo autor é que os recursos não foram bem explicados até agora.

> 🔎 Contexto adicionado: o Datasette é uma ferramenta de código aberto para explorar e publicar dados, em geral armazenados em bancos SQLite, com uma interface web para navegar e consultar tabelas. O "ecossistema de plugins" mencionado no artigo se refere a pacotes complementares que estendem a ferramenta.

### Série de vídeos do calendário do Advent
O formato é um vídeo curto por dia, "todos os dias até o Natal". Cada vídeo demonstra um recurso novo do Datasette ou um recurso do ecossistema de plugins do Datasette. O Dia 1 é o primeiro dessa sequência. O artigo não informa o número total de vídeos.

## Recurso: importações grandes de CSV no Datasette 1.0a46
O vídeo de hoje trata de um recurso que o autor incluiu no Datasette 1.0a46 "algumas horas atrás", antes da publicação do post. O recurso é a importação de CSV grandes. Agora é possível importar arquivos CSV ou TSV de qualquer tamanho para uma tabela do Datasette usando a ferramenta de upload do navegador. Os arquivos são lidos via streaming e processados no seu navegador, e depois enviados à API de inserção do Datasette em lotes.

### CSV e TSV
CSV (valores separados por vírgula) e TSV (valores separados por tabulação) são formatos de texto simples para tabelas, com um registro por linha e campos separados por vírgula ou tabulação. O recurso cobre os dois. A afirmação do artigo é sobre o tamanho: "any size", ou seja, a importação não se limita a arquivos pequenos. O artigo apresenta isso como a finalidade do recurso e não descreve um limite de tamanho.

> 🔎 Contexto adicionado: tabelas em texto simples como essas são exportações comuns de planilhas e bancos de dados, e por isso importá-las diretamente para um banco é uma tarefa frequente.

### Leitura em streaming no navegador
O arquivo é lido via streaming e processado no navegador, e não enviado inteiro e tratado no servidor. Streaming significa que o arquivo é lido de forma incremental, pedaço a pedaço, em vez de ser carregado de uma só vez. O artigo não diz quais APIs do navegador são usadas.

> 🔎 Contexto adicionado: o streaming mantém a memória necessária em cada momento limitada pelo tamanho de um pedaço, e não pelo tamanho do arquivo inteiro. É por isso que ele pode tornar viável a importação de arquivos muito grandes.

### Inserções em lote na API de inserção
As linhas processadas são enviadas à API de inserção do Datasette em lotes, ou seja, em grupos de linhas por requisição, e não uma requisição por linha. O artigo não informa o tamanho do lote nem como os lotes que falham são tratados.

### Lançamento do Datasette 1.0a46
O recurso faz parte da versão 1.0a46, e o post aponta para a entrada correspondente no changelog. A âncora do changelog está datada de 2026-12-01, a mesma data do post.

> 🔎 Contexto adicionado: o "a" em um rótulo de versão como 1.0a46 indica, por convenção, uma pré-versão alfa. O artigo não diz isso explicitamente.

## O que o vídeo demonstra
No vídeo, o autor importa 26.000 linhas de dados de observação do iNaturalist "em apenas alguns segundos". Em seguida, o vídeo mostra facetamento (faceting) para analisar os dados e uma nova interface para selecionar e reordenar as colunas de uma tabela. Essas são as três coisas que o vídeo mostra, conforme o artigo descreve.

### Dados de observação do iNaturalist
O conjunto de dados de exemplo são dados de observação do iNaturalist, usados na demonstração da importação. O artigo informa a quantidade de linhas, 26.000, e o tempo, "apenas alguns segundos". Ele não descreve as colunas do conjunto de dados.

> 🔎 Contexto adicionado: o iNaturalist é uma plataforma online em que as pessoas registram observações de plantas, animais e outros seres vivos, e esses registros costumam ser publicados como dados.

### Facetamento
O vídeo mostra o facetamento (faceting) para analisar os dados importados. O artigo não explica como o facetamento funciona no Datasette.

> 🔎 Contexto adicionado: facetamento costuma significar filtrar uma tabela pelos valores distintos de uma ou mais colunas e mostrar quantas linhas caem em cada valor.

### Interface de seleção e reordenação de colunas
O vídeo mostra "uma nova interface para selecionar e reordenar as colunas de uma tabela". O artigo não traz mais detalhes da interface.

## Artigos recentes
A barra lateral do post lista quatro posts anteriores do blog. Eles são navegação, e não parte do argumento do Dia 1, por isso não são expandidos. Seus títulos e datas são mantidos aqui:

- [Lenny's Podcast: Coding is solved—now what do we do?](https://simonwillison.net/2026/Nov/29/lennys-podcast/) - 29 de novembro de 2026
- [Code-driven AI illustrations are more useful than images from dedicated image models](https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations/) - 28 de novembro de 2026
- [Three LLM inflection points in twelve months](https://simonwillison.net/2026/Nov/24/llm-inflection-points/) - 24 de novembro de 2026
- [Ladybird's first alpha release](https://simonwillison.net/2026/Nov/23/ladybird/) - 23 de novembro de 2026

## 🔑 Principais conclusões
- O Datasette 1.0a46 importa arquivos CSV ou TSV de qualquer tamanho pela ferramenta de upload do navegador.
- O arquivo é lido via streaming e processado no navegador, e as linhas são enviadas à API de inserção em lotes.
- No vídeo, o autor importou 26.000 linhas de dados de observação do iNaturalist em apenas alguns segundos.
- O recurso foi lançado no Datasette 1.0a46 algumas horas antes do post, datado de 1º de dezembro de 2026.
- O mesmo vídeo mostra o facetamento para análise e uma nova interface para selecionar e reordenar as colunas das tabelas.
- O post inaugura um calendário do Advent diário de vídeos curtos, cada um demonstrando um recurso do Datasette ou de um plugin, até o Natal.

## 🏛️ Para o Kenji
Esta é a sua interpretação, não a do autor. O desenho move o processamento para o cliente e transforma uma grande transferência em muitas requisições limitadas, um padrão de ingestão em massa que se encaixa no trabalho de arquitetura sobre carga de dados e design de APIs. O artigo não trata de falhas, então uma pergunta que ele levanta é: se uma importação em lotes falhar no meio, como o sistema sabe quais lotes já foram aplicados, e inserções idempotentes tornariam as novas tentativas seguras?

## 📚 Plano de leitura
### Do artigo
- [Large CSV imports in Datasette (Datasette Advent Day 1)](https://www.youtube.com/watch?v=_M0VqicJWqA) - a própria demonstração em vídeo, que a entrada escrita não reproduz.
- [Datasette 1.0a46](https://docs.datasette.io/en/latest/changelog.html#a46-2026-12-01) - as notas de versão da release que incluiu o recurso.
- [iNaturalist](https://www.inaturalist.org/home) - a origem dos dados de observação usados na demonstração.
- [Lenny's Podcast: Coding is solved—now what do we do?](https://simonwillison.net/2026/Nov/29/lennys-podcast/) - um post anterior do mesmo blog, listado na barra lateral.
- [Code-driven AI illustrations are more useful than images from dedicated image models](https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations/) - um post anterior do mesmo blog, listado na barra lateral.
- [Three LLM inflection points in twelve months](https://simonwillison.net/2026/Nov/24/llm-inflection-points/) - um post anterior do mesmo blog, listado na barra lateral.
- [Ladybird's first alpha release](https://simonwillison.net/2026/Nov/23/ladybird/) - um post anterior do mesmo blog, listado na barra lateral.

### Para aprofundar
- Documentação e changelog do Datasette - para ver como os recursos de importação e inserção se encaixam na ferramenta como um todo.
- Formatos de arquivo CSV e TSV - para entender aspas, delimitadores e codificação antes de importar arquivos grandes.
- APIs de streaming de arquivos no navegador - para ver como uma página pode ler um arquivo grande pedaço a pedaço.
- Carga em lote em bancos de dados - para comparar tamanhos de lote e estratégias de nova tentativa em inserções grandes.

## Conceitos
- [batch-stream-processing](/pt-br/concepts/data/batch-stream-processing.md)
