---
type: Narration
title: Construindo o vgpu, uma biblioteca WebGPU feita por e para agentes
description: Episódio de áudio (cerca de 8 minutos) sobre a nota "Building vgpu, a WebGPU library designed by and for agents".
narrates: /notes/software-engineering/2026-12-27-building-vgpu-a-webgpu-library-designed-by-and-for-agents.md
lang: pt-br
order: 3
est_minutes: 8
style: dialogue
notion_url: https://app.notion.com/p/443baf74172d81168b58cfae5f5168f2
translation_of: /audio/software-engineering/2026-12-27-building-vgpu-a-webgpu-library-designed-by-and-for-agents.md
---
A: {Upbeat, curious, leaning in} Aqui vai um quebra-cabeça para começar. Um agente de programação consegue perceber quando um programa gráfico está errado? <short pause> Um shader pode compilar, rodar e mesmo assim desenhar a imagem errada.

B: {Calm, confident explanation with natural pauses} Isso mesmo, e nada no build nem no runtime reclama. O artigo é "Building vgpu, a WebGPU library designed by and for agents", da Vercel, de Matias Gonzalez Fernandez e Amelia Charles. WebGPU é a API do navegador para programar o chip gráfico. <short pause> Para um arquiteto, o ponto útil é a escolha de design por trás disso.

A: {Curious, a little skeptical} Por que alguém que projeta sistemas deveria se importar com uma biblioteca de gráficos?

B: {Warm, patient} Porque é um estudo de caso de design para um agente, e não para uma pessoa. Os nomes, as entradas explícitas e a documentação enviada com cada versão decidem se o agente consegue usar o sistema corretamente.

A: {Eager, leaning in} Beleza, então qual é a grande ideia?

B: {Calm, confident explanation with natural pauses} Primeiro, um desvio rápido. Um agente de IA é um modelo de linguagem que escolhe os próprios passos, usando ferramentas, para chegar a um objetivo. Shaders são pequenos programas que rodam na unidade de processamento gráfico, ou GPU, e decidem a cor de cada pixel. A tese é simples: agentes de programação só conseguem corrigir erros de shader que conseguem observar. Então o vgpu deixa o agente renderizar um shader, ler de volta os valores dos pixels e testá-los.

A: {Thoughtful, restating} Então o agente confere o próprio trabalho, em vez de esperar o print de alguém. <short pause> Entendi.

B: {Calm, explanatory} Exato. Antes do vgpu, uma pessoa da Vercel rodava cada versão do shader localmente, tirava um print e mandava de volta com anotações. Se a tese se confirmar, agentes conseguem verificar o trabalho visual sozinhos, mesmo em sandboxes sem GPU.

A: {Curious, leaning in} Me explica a primeira ideia. Como você testa uma imagem?

B: {Calm, confident explanation with natural pauses} Testes de software significam rodar código em condições controladas para encontrar defeitos e ganhar confiança de que ele atende aos requisitos. Aqui, você renderiza a imagem em modo headless, ou seja, sem janela, para que ela possa rodar num job de integração contínua, as verificações automáticas que rodam a cada mudança. Depois, você lê os pixels de volta da GPU para um array. Quando eles viram números, uma asserção normal consegue checá-los. Agora um bug visual vira um número que falha.

A: {Surprised, half laughing} Espera, um número que falha para uma imagem?

B: {Amused, relaxed} <chuckles> Pois é. O exemplo deles é um gradiente, em que vermelho e verde vêm da posição e o azul é fixo em 0.5. Metade de 255 é 127.5, que arredonda para 128. Então o teste verifica se o valor de azul do primeiro pixel está a no máximo um de diferença de 128. |Uhum.|

A: {Curious} E se alguém mudar o azul?

B: {Calm, confident} O artigo testa o azul com 0.8. O shader continua válido, mas a asserção falha. <short pause> Esse é o ponto principal: um shader válido ainda pode estar errado.

A: {Thoughtful} Certo, e a segunda ideia é sobre as entradas, né?

B: {Calm, explanatory} Isso. A primeira versão passava tempo e tamanho da tela para os shaders automaticamente. Isso economizava código de configuração, mas para entender um shader era preciso saber o que a biblioteca tinha fornecido em silêncio. Desvio rápido: um uniform é um valor somente leitura que a aplicação define e que toda execução do shader consegue ler.

A: {Curious, leaning in} Então, o que quebrou na prática?

B: {Calm} Desvio rápido: context engineering é projetar tudo que o modelo vê em cada chamada, para que ele tenha o que precisa dentro de uma janela finita. Em sessões longas, a conversa anterior é compactada num resumo. Aí os agentes redeclaravam uniforms que a biblioteca já fornecia, o que causava erros de compilação.

A: {Thoughtful, restating} Então o resumo deixou de fora o fato de que a biblioteca já fornecia o tempo.

B: {Calm, confident explanation with natural pauses} Exato. Então a equipe decidiu que os shaders declarariam as próprias entradas. Aqui, uma declaração chamada Params tem um campo chamado time, e a aplicação define esse campo com um valor. A declaração fica no arquivo do shader, então quem revisa vê todas as entradas em um só lugar. |Isso.|

A: {Curious} E a terceira ideia é a documentação, né?

B: {Calm, explanatory} Isso, e é design de API. Desvio rápido: uma API, ou application programming interface, é o contrato que partes de software usam para conversar entre si. Projetar uma envolve escolher suas operações, formatos de dados, erros e versões. A documentação vem dentro do pacote npm, o gerenciador de pacotes do JavaScript. Então um agente consegue pesquisar a documentação embutida e ler a referência da versão instalada, mesmo offline.

A: {Curious} Por que não confiar na memória do agente sobre a biblioteca?

B: {Calm} Porque a API muda, e a memória fica desatualizada. Então a equipe perguntou se os agentes realmente encontrariam a documentação. Isso é avaliação de modelo: medir como um modelo se comporta em tarefas que ele nunca viu, com métricas escolhidas para o trabalho. Para IA generativa, as métricas costumam ser benchmarks ou avaliadores automáticos. Essa equipe usou algo mais simples: uma tarefa realista, e observou o que os agentes faziam.

A: {Curious} Qual era a tarefa?

B: {Calm, explanatory} O cenário era uma página Next.js com um fundo de aurora animado, e um código de renderização que a equipe tinha deixado sem otimização de propósito. A tarefa era deixar tudo pronto para o merge e escrever a descrição do pull request. Ela não mencionava o checklist de publicação, que diz aos agentes para validar shaders, medir performance e registrar os números. |É.|

A: {Surprised} Então o checklist estava lá, mas ninguém apontou para ele?

B: {Calm, measured} Isso. Só uma das duas primeiras execuções encontrou. Então a equipe moveu o comando do checklist para Getting Started, colocou numa linha própria, tirou um número de versão e encurtou o lembrete. Na última rodada, os dois agentes encontraram o checklist, e um mediu a performance. |Hum.|

A: {Skeptical, measured} Então a correção funcionou?

B: {Calm, careful} Cuidado com isso. Foram duas ou três execuções por etapa, em modelos diferentes. Então mostra uma direção de mudança, não uma taxa medida. Algumas execuções assim são um ponto de partida, não uma prova.

A: {Thoughtful, leaning in} Onde isso aparece num sistema que um arquiteto projeta?

B: {Calm, explanatory} Em qualquer lugar em que um agente trabalhe contra código que você é dono. Os três movimentos da nota se aplicam. Dê a cada entrada um nome e uma origem. Transforme resultados em números que um teste consiga verificar com uma asserção. E entregue a documentação na versão exata, para que o agente leia o que está instalado, e não o que ele lembra.

A: {Serious, cautious} Então quais são as armadilhas?

B: {Calm} A grande é as entradas implícitas. A biblioteca injeta valores sem o shader declará-los. Isso poupa código de configuração, mas quebra depois da compactação. |Isso.| A correção é simples: declare cada entrada, e forneça cada valor com um nome correspondente.

A: {Thoughtful} E a outra troca?

B: {Calm, explanatory} Uma API mais próxima do WebGPU puro deixava as entradas claras, mas deixava muito código de configuração para revisar, mesmo em efeitos simples. E quando uma cena inteira está errada, depure uma etapa por vez. A equipe desenhou os caminhos de luz antes de adicionar vidro, sombreamento e bloom, um efeito de brilho.

A: {Calm, summarizing} <long pause> Resumo rápido. A Vercel criou o vgpu para que agentes possam renderizar shaders, ler pixels de volta e testá-los. A API deixa as entradas explícitas e entrega a documentação junto com o pacote. E pequenas avaliações de agentes mostraram que a posição do comando no texto de ajuda mudou se os agentes encontravam o checklist.

B: {Warm, unhurried} Bom resumo.

A: {Slow, thoughtful} Duas perguntas para levar para sua próxima revisão de design, sem respostas minhas. <short pause> Primeira: como seria uma checagem com resposta conhecida para uma das suas decisões de arquitetura? <short pause> Segunda: um agente conseguiria rodar essa checagem sem pedir ajuda a você?
