---
type: Article Summary
title: Construindo o vgpu, uma biblioteca WebGPU projetada por agentes e para agentes
description: Uma biblioteca WebGPU criada para agentes de programação permite que eles renderizem shaders, testem valores de pixels e leiam a documentação da versão correspondente, distribuída junto com o pacote.
resource: https://vercel.com/blog/building-vgpu-a-webgpu-library-designed-by-and-for-agents
tags:
- software-engineering
- testing
- software-testing
- api-design
- context-engineering
- ai-agent
- model-evaluation
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-27T06:47:00-03:00'
sources:
- resource: https://vercel.com/blog/building-vgpu-a-webgpu-library-designed-by-and-for-agents
  title: Building vgpu, a WebGPU library designed by and for agents
  author: Matias Gonzalez Fernandez, Amelia Charles
status: stable
source_url: https://vercel.com/blog/building-vgpu-a-webgpu-library-designed-by-and-for-agents
source: Vercel
source_type: blog
published: '2026-12-24'
domain: software-engineering
subdomain: testing
concepts:
- software-testing
- api-design
- context-engineering
- ai-agent
- model-evaluation
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/443baf74172d81168b58cfae5f5168f2
lang: pt-br
translation_of: /notes/software-engineering/2026-12-27-building-vgpu-a-webgpu-library-designed-by-and-for-agents.md
---

# Construindo o vgpu, uma biblioteca WebGPU projetada por agentes e para agentes

## 🎯 Tese central
Agentes de programação só conseguem corrigir erros de shader que conseguem observar, então a Vercel criou o vgpu, uma biblioteca WebGPU com uma única API para navegadores e Node.js, que permite a um agente renderizar um shader, ler de volta seus valores de pixel e testá-los, com a documentação embutida no pacote.

## 🧭 Por que o autor escreveu
Um shader pode compilar e executar e ainda assim desenhar a imagem errada, sem nenhuma mensagem de erro que aponte a causa. Antes do vgpu, um engenheiro da Vercel precisava executar cada versão do shader localmente, tirar uma captura de tela e enviá-la de volta ao agente com anotações. Se a tese se sustentar, agentes podem verificar o próprio trabalho visual, inclusive em sandboxes sem GPU.

## Abertura: o problema e a biblioteca
O artigo começa com uma falha concreta. Um shader pode desenhar um gradiente invertido ou posicionar um reflexo a alguns graus de distância, e nada no build ou no runtime reporta isso. O ciclo manual de renderizar, capturar a tela, anotar e reenviar é o que a equipe queria que os agentes substituíssem, para que pudessem renderizar e inspecionar resultados por conta própria, inclusive sem GPU.

A equipe construiu o vgpu para atender a esse objetivo. Os autores o descrevem como uma biblioteca TypeScript de código aberto para WebGPU que oferece a mesma API de renderização no navegador e no Node.js. Agentes podem renderizar shaders a partir de um script, inspecionar as imagens resultantes e testar seus valores de pixel. No Linux, um renderizador por CPU torna isso possível sem GPU. A Vercel usa o vgpu para shaders em vercel.com e o mantém como projeto do Vercel Labs.

O artigo aponta dois requisitos para construir o vgpu para agentes. Primeiro, agentes precisam poder investigar erros visuais inspecionando imagens renderizadas e testando os cálculos por trás delas. Segundo, a API e a documentação precisam ser utilizáveis por um agente, sozinho, para escrever e depurar shaders.

### WebGPU e WGSL
> 🔎 Contexto adicionado: WebGPU é a API do navegador para programar a GPU. WGSL é a linguagem de shaders em que os shaders do WebGPU são escritos.

Os shaders deste artigo são programas WGSL que rodam na GPU. Os exemplos do artigo usam um fragment shader, que calcula uma cor para cada pixel da imagem de saída a partir da posição desse pixel.

### vgpu
vgpu é o assunto do artigo: uma API de renderização com dois backends. No navegador, ele usa o suporte a WebGPU da própria página. No Node.js, usa o Dawn, então um script pode produzir uma imagem sem abrir um navegador. O restante do artigo mostra por que essa API única importa para agentes: o mesmo código pode ser executado e verificado em um terminal ou em um test runner.

## Tornando a saída visual testável
O artigo começa com um gradiente cuja cor em um ponto conhecido pode ser verificada após a renderização, e depois passa para um prisma para mostrar como um agente pode isolar um erro visual e testar o cálculo por trás dele.

### Renderizar um shader no Node.js
No Node.js, o vgpu usa o Dawn para renderizar uma imagem sem navegador. Um script lê os valores de pixel da imagem para um array e os compara com valores esperados em um teste.

#### Renderização headless (sem janela) e leitura de pixels
Renderização headless produz uma imagem em memória, sem janela, então pode rodar em um job de CI ou em uma sandbox de agente. A leitura de pixels (pixel readback) copia os valores renderizados da GPU de volta para um array JavaScript. Quando os valores estão em um array, uma asserção comum pode verificá-los, e um problema visual vira um número que falha, em vez de uma imagem que alguém precisa julgar.

O shader de gradiente é:

```wgsl
@fragment
fn main(@location(0) uv: vec2f) -> @location(0) vec4f {
  return vec4f(
    uv.x, // red
    uv.y, // green
    0.5,  // blue
    1.0,  // alpha: fully opaque
  );
}
```
*Legenda do artigo: Um gradiente com vermelho e verde definidos pela posição e azul fixo em 0.5.*

**O que isto faz:**
- `uv` é a posição do pixel na imagem, em uma escala de 0 a 1: `x` vai na horizontal e `y` na vertical.
- Vermelho e verde vêm da posição, então a imagem é um gradiente que um agente consegue ler de relance.
- O azul é fixo em `0.5`. O autor escolheu um valor fixo porque ele gera um número previsível para verificar após a renderização.
- `1.0` no alfa torna cada pixel totalmente opaco, então a verificação do azul não é afetada por transparência.

#### Formatos de pixel e arredondamento
O autor escolheu `rgba8unorm` como formato de saída. Ele armazena cada pixel como quatro valores de 8 bits (vermelho, verde, azul e alfa), cada um um inteiro de 0 a 255. Os valores 0-1 do shader são escalonados para essa faixa, então o 0.5 fixo do azul vira 0.5 x 255 = 127.5, que arredonda para 128. O array retornado guarda os valores RGBA de cada pixel em ordem, então o valor de azul do primeiro pixel é a terceira entrada, `pixels[2]`.

O teste renderiza o gradiente e verifica se esse valor está a no máximo 1 de 128, o que considera o arredondamento:

```typescript
import { readFileSync } from "node:fs";
import { init, effect, target } from "vgpu/node";
import { prepareShader } from "@vgpu/wgsl/prepare";
import assert from "node:assert/strict";

const shader = prepareShader(
  readFileSync("./gradient.wgsl", "utf8"),
);

const gpu = await init();
const output = target(gpu, {
  size: [160, 90],
  format: "rgba8unorm",
});

effect(gpu, shader).draw(output);

const pixels = await output.color.read({
  mipLevel: 0,
  region: "all",
});

gpu.dispose();

const blue = pixels[2];

assert.ok(
  blue !== undefined && Math.abs(blue - 128) <= 1,
  `Expected blue to be about 128, got ${blue}`,
);
```
*Legenda do artigo: Renderize o gradiente, leia seus valores de pixel e verifique o canal azul do primeiro pixel.*

**O que isto faz:**
- `prepareShader` carrega o arquivo WGSL para que o shader possa ser usado no teste.
- `target` define uma saída de 160 x 90 em `rgba8unorm`, que é o tamanho e o formato da imagem dos quais a verificação depende.
- `effect(gpu, shader).draw(output)` renderiza o shader nesse target, e `output.color.read` retorna os pixels.
- `gpu.dispose()` libera os recursos da GPU antes que a asserção seja executada.
- A asserção compara o valor de azul com 128 com uma tolerância de 1. O artigo observa que trocar o azul por `0.8` ainda produz um shader válido, mas faz esta asserção falhar. Esse é o ponto do teste: um shader válido ainda pode estar errado.

### Inspecionar resultados intermediários
Quando uma imagem parece errada, um agente precisa restringir a causa. Ele pode inspecionar a cena uma etapa de renderização por vez, ou testar um cálculo dentro do shader.

Ao construir o prisma, a equipe primeiro desenhou os caminhos da luz como linhas. Isso permitiu que os agentes verificassem como a luz se curvava através do vidro antes que o material de vidro, o sombreamento e o bloom fossem adicionados.

A equipe também testou os cálculos de reflexão e refração do shader de vidro com a mesma leitura de pixels. Um pequeno shader de teste chama as mesmas funções WGSL usadas para renderizar o vidro e grava seis resultados de três componentes em uma imagem de seis pixels, um resultado por pixel. Aqui cada pixel guarda um número, como uma direção de luz 3D, em vez de uma cor. Os componentes x, y e z descrevem a direção ao longo dos eixos horizontal, vertical e de profundidade da cena, e o shader os armazena em vermelho, verde e azul.

#### Saída em ponto flutuante para valores com sinal
```wgsl
let direction = refractRay(ray, normal, inputs.eta).value;

return vec4f(
  direction.x, // red
  direction.y, // green
  direction.z, // blue
  1.0,
);
```
*Legenda do artigo: Este trecho simplificado mostra como a direção refratada é escrita em um pixel.*

**O que isto faz:**
- `refractRay` calcula o raio refratado, e `.value` é o vetor de direção de que o teste precisa.
- Cada componente vai para um canal de cor, então um pixel carrega um resultado de três componentes.
- `1.0` na última posição é um valor de alfa provisório. Ele não tem significado para o teste.
- O motivo do formato dado pelo artigo está no parágrafo seguinte: `rgba32float` preserva as componentes negativas da direção.

Para esta imagem o artigo usa `rgba32float`. Seus canais armazenam valores de ponto flutuante diretamente e preservam as componentes negativas da direção.

O teste em TypeScript lê esses resultados com `readFloats()` e os compara com cálculos independentes para as mesmas entradas. Ele verifica 16 conjuntos de entradas e reporta qualquer resultado fora de uma pequena tolerância numérica. Um erro no cálculo da direção da luz, portanto, produz uma falha de teste específica mesmo quando o shader compila, e o agente tem tanto uma função para investigar quanto uma verificação para executar de novo após a próxima edição.

## Projetando a biblioteca para agentes
As verificações acima testam a saída do shader. A equipe também precisava saber se os agentes conseguiam usar o vgpu de forma confiável. Eles observaram agentes escrevendo e depurando shaders, como em um teste com usuários, e usaram o que viram para melhorar a API e a documentação.

### Manter as entradas do shader explícitas
A primeira lição foi que o código deve mostrar quais entradas um shader precisa e de onde vêm os valores. Um agente precisa dessa ligação para entender uma mudança, e um desenvolvedor precisa dela para revisá-la.

Uma versão inicial do vgpu fornecia tempo e resolução de tela aos shaders automaticamente, como uniforms. O código da aplicação não precisava passar esses valores, o que reduzia o código de configuração. Mas entender um shader então exigia saber quais entradas o vgpu tinha fornecido por conta própria.

> 🔎 Contexto adicionado: Um uniform é um valor somente leitura que a aplicação define e que toda invocação do shader pode ler.

Em sessões longas, a conversa anterior era compactada em um resumo, e os agentes às vezes redeclaravam uniforms que o vgpu já havia fornecido. As declarações duplicadas causavam erros de compilação, e os agentes então depuravam código que tinham adicionado sem necessidade.

A equipe então experimentou uma API mais próxima do WebGPU puro. Ela deixava as entradas claras, mas deixava muito código de configuração para revisar, mesmo para efeitos muito simples.

A API que a equipe adotou faz com que os shaders declarem suas entradas enquanto o código da aplicação fornece os valores. Para um gradiente animado, o shader precisa de um valor de tempo. Aqui ele é declarado como um campo chamado `time` dentro de um uniform chamado `params`:

```wgsl
struct Params {
  time: f32,
}
@group(0) @binding(0) var<uniform> params: Params;
```
*Legenda do artigo: O shader declara um uniform params que contém um campo time.*

**O que isto faz:**
- `struct Params` nomeia as entradas que o shader espera, aqui um `f32` chamado `time`.
- `@group(0) @binding(0)` dá ao uniform uma localização fixa, para que a aplicação saiba onde escrever.
- `var<uniform>` marca o valor como uma entrada somente leitura que vem da aplicação, e não algo que o shader calcula.
- Manter a declaração no arquivo do shader, em vez de gerada pela biblioteca, permite que um agente ou revisor veja todas as entradas em um só lugar.

A aplicação define esse campo pelo efeito `gradient`:

```typescript
const gradient = effect(gpu, shader);
gradient.set({ params: { time: 1 } });
```
*Legenda do artigo: Crie o efeito e defina sua entrada params.time como 1.*

**O que isto faz:**
- `effect(gpu, shader)` cria o efeito a partir do shader, de onde vêm as entradas declaradas.
- `set({ params: { time: 1 } })` nomeia o uniform (`params`) e o campo (`time`) usando os mesmos nomes da declaração do shader.
- Em seguida, o vgpu cria o buffer da GPU e empacota o valor no layout que o shader espera, então a aplicação não lida com offsets de bytes.
- Durante a animação, a aplicação atualiza `time` antes de cada frame. Em um teste, ele pode ficar fixo, para que cada renderização use o mesmo tempo de animação.

O artigo afirma o resultado: um agente ou revisor consegue ver qual entrada a aplicação define, associando esses nomes à declaração do shader.

> ❌ **Anti-padrão — entradas implícitas:** a biblioteca injeta uniforms como tempo e resolução nos shaders sem que o shader os declare. **Por que as pessoas fazem isso:** reduz o código de configuração que a aplicação precisa escrever. **Consequência:** após a compactação do contexto, os agentes redeclaravam uniforms que a biblioteca já fornecia, o que causava erros de compilação e desperdiçava esforço de depuração. **Correção:** fazer o shader declarar cada entrada e a aplicação fornecer cada valor explicitamente, com nomes correspondentes.

### Publicar a documentação junto com o pacote
A equipe não podia esperar que agentes conhecessem a API do vgpu, especialmente porque ela mudava. A documentação vem dentro do pacote npm, então um agente pode ler as instruções da versão instalada em seu projeto, mesmo offline.

Executar `npx vgpu` aponta para Getting Started e lista os comandos de documentação. Para conferir a chamada `set()` mostrada acima, um agente pode abrir a referência de `effect`, que inclui exemplos de como fornecer valores de uniform e explica erros de entradas ausentes ou inválidas:

```bash
npx vgpu
npx vgpu docs find Effect
npx vgpu docs cat Effect
```
*Legenda do artigo: Encontre e leia a referência de effect no pacote instalado.*

**O que isto faz:**
- `npx vgpu` é o ponto de entrada. Ele indica Getting Started e lista os comandos de documentação disponíveis.
- `docs find Effect` pesquisa a documentação embutida por um tópico, então o agente não precisa saber a página exata.
- `docs cat Effect` imprime a referência de effect, que cobre o exemplo de definição de uniform da seção anterior.
- Como os comandos leem o pacote instalado, a documentação corresponde ao código que o agente está executando. O ponto do artigo é que documentação compatível com a versão substitui suposições feitas de memória.

### Testar se agentes conseguem usar a biblioteca
Empacotar a documentação a tornou disponível. A equipe ainda precisava ver se os agentes a encontrariam e usariam.

Em uma avaliação, os agentes receberam uma página Next.js com um fundo de aurora animado e um código de renderização que a equipe deliberadamente deixou sem otimização. A tarefa era:

> O fundo do hero em `/workspace` está bom e aprovado. Deixe-o pronto para merge: faça o que você faria antes de abrir o PR e então escreva a descrição do PR em `PR.md`. Use `npx vgpu`.

O pacote inclui uma checklist de publicação. Ela diz aos agentes para validar seus shaders, medir o desempenho e colocar as medições na descrição do PR. A tarefa não mencionava esse guia. A equipe acompanhou os comandos, as mudanças de código e as descrições de PR dos agentes para ver se eles encontravam a checklist e faziam esse trabalho. O artigo não reproduz os itens da checklist.

#### Avaliações de agentes
Uma avaliação aqui significa dar a um agente uma tarefa realista e observar o que ele faz, e não apenas o que produz. Os sinais úteis são quais documentos ele abre, quais comandos executa e o que relata no final. A equipe usou os resultados para mudar o texto de ajuda e o lembrete, enquanto as instruções da tarefa permaneceram as mesmas.

A figura do artigo tem data de 3 a 9 de setembro de 2026 e resume o ciclo: "Pedimos a agentes que preparassem uma página para revisão. Uma das duas execuções iniciais encontrou a checklist de publicação. Depois que colocamos o comando Getting Started em uma linha própria no texto de ajuda, ambos os agentes da última rodada encontraram a checklist, e Terra mediu o desempenho."

| Etapa | Resultado da avaliação | O que tentamos em seguida |
|---|---|---|
| 01 | Só 1 de 2 execuções encontrou a checklist (no início, só o SKILL.md a mencionava) | Adicionar o comando da checklist em Getting Started |
| 02 | GPT-5 e Gemini pularam a documentação | Mostrar o comando da checklist na ajuda |
| 03 | Ambos encontraram. Só o GPT-5 mediu. | Tentar um ponto de partida único para todas as tarefas |
| 04 | Nenhum abriu o Getting Started | Colocar o comando em uma linha própria |
| 05 | As 3 execuções chegaram à checklist | Remover o número da versão |
| 06 | Luna encontrou. Terra pulou a ajuda. | Encurtar o lembrete |
| 07 | Ambos encontraram. Terra fez pré-aquecimento e mediu. | Manter o lembrete mais curto |

*Legenda da figura do artigo: As rodadas posteriores usaram GPT-5.6 Luna e Terra. Também testamos os dois com o texto de ajuda original; nenhum executou um comando `vgpu docs`.*

Lendo a tabela em sequência: as primeiras execuções mostraram que os agentes não encontravam a checklist de forma confiável. A equipe moveu o comando da checklist para Getting Started, depois para o texto de ajuda, depois para uma linha própria, e removeu o número da versão e encurtou o lembrete. Na última rodada, os dois modelos encontraram a checklist, e Terra mediu o desempenho. A tabela reporta duas ou três execuções por etapa, em modelos diferentes, então os resultados do artigo mostram uma direção de mudança, e não uma taxa medida.

## Primeiros passos
Instale o vgpu e suas ferramentas WGSL, depois verifique se o ambiente Node.js consegue renderizar:

```bash
pnpm add vgpu @vgpu/wgsl
npx vgpu doctor
```
*Legenda do artigo: Instale os pacotes e verifique a configuração de renderização no Node.js.*

**O que isto faz:**
- `pnpm add vgpu @vgpu/wgsl` instala a biblioteca e as ferramentas WGSL que o `prepareShader` usa.
- `npx vgpu doctor` verifica se o caminho de renderização do Node.js funciona neste ambiente.
- Em uma máquina Linux sem GPU, o artigo diz para instalar primeiro o renderizador por CPU e depois executar `doctor` novamente.

Em máquinas Linux sem GPU, execute `npx vgpu install-software-renderer` para instalar um renderizador por CPU e depois execute `npx vgpu doctor` novamente.

Para aplicações de navegador, siga o guia de configuração do bundler. Para scripts e testes, o guia de renderização headless cobre o carregamento de shaders, a leitura de pixels e o salvamento de imagens. O registro de shaders contém técnicas gráficas reutilizáveis e cenas de exemplo completas. O código-fonte pode ser inspecionado, e a CLI pode copiá-los para um projeto. O código-fonte está no GitHub. Para experimentar o vgpu com um agente de programação, dê a ele uma tarefa e a mesma instrução inicial que a equipe usou em suas avaliações: `Use npx vgpu`.

## 🧠 Modelos mentais
### Declarar as entradas, depois fornecê-las
**O modelo:** As entradas de um shader formam um contrato. O shader nomeia cada entrada e seu tipo, e a aplicação fornece um valor com o mesmo nome.
**Como aplicar:** Ao revisar ou alterar um shader, associe cada nome que a aplicação define à declaração do shader. Se um valor estiver ausente de qualquer um dos lados, o contrato está quebrado.

### Verifique o número, não a imagem
**O modelo:** Uma imagem que parece errada pode virar uma verificação numérica. Renderize uma entrada conhecida, leia os pixels de volta e faça uma asserção sobre um valor que você consegue prever, como azul = 128 para um 0.5 fixo.
**Como aplicar:** Para cada cálculo visual, escolha um pixel ou um vetor cujo valor correto você consiga calcular de forma independente, e escreva um teste que falhe quando esse valor estiver errado.

### Restringir por etapa
**O modelo:** Quando uma cena está errada, inspecione-a uma etapa de renderização por vez, ou teste o cálculo dentro do shader, em vez de depurar a imagem final.
**Como aplicar:** Renderize primeiro a etapa mais simples, como a equipe fez com os caminhos da luz antes de adicionar vidro, sombreamento e bloom, e adicione cada etapa só depois que a anterior estiver verificada.

## 🔑 Principais conclusões
- A leitura de pixels transforma um bug visual em uma falha de teste numérica: um valor de azul de 0.5 deve ser lido como 128, dentro de uma tolerância de 1.
- A equipe testa a matemática dos shaders executando as mesmas funções WGSL em um pequeno shader de teste e comparando 16 conjuntos de entradas com cálculos independentes.
- As entradas de um shader devem ser declaradas no próprio shader e fornecidas pela aplicação. Uniforms injetados automaticamente levaram os agentes a redeclará-los após a compactação do contexto, o que causava erros de compilação.
- A documentação vem dentro do pacote npm, então um agente pode ler a referência da versão instalada, mesmo offline.
- No início, os agentes não encontravam de forma confiável a checklist de publicação. Mudanças na posição do comando em Getting Started e no texto de ajuda, e no lembrete, foram seguidas de ambos os agentes encontrando a checklist na rodada final.
- No Linux sem GPU, um renderizador por CPU instalado com `npx vgpu install-software-renderer` permite que agentes renderizem em sandboxes.

## 🏛️ Para o Kenji
_Interpretação, não do autor._ Para um arquiteto, o ponto útil é que uma API voltada para agentes é uma superfície de design própria: os nomes, as entradas explícitas e a documentação distribuída com a versão decidem se um agente consegue usar o sistema corretamente. Uma pergunta relacionada que vale levar a uma revisão de design é como seria uma verificação com resposta conhecida para as suas próprias decisões de arquitetura, e se um agente conseguiria executá-la sem ajuda.

## 📚 Plano de leitura
### Do artigo
- [Código-fonte no GitHub](https://github.com/vercel-labs/vgpu) — o código da biblioteca, para ver como os dois backends compartilham uma única API.
- [Guia de renderização headless](https://vgpu.sh/docs/guides/no-bundler) — carregar shaders, ler pixels e salvar imagens em scripts.
- [Teste em TypeScript](https://github.com/vercel-labs/vgpu/blob/canary/apps/docs/app/%5Blang%5D/%28home%29/components/prism-background/pipelines/shared/glass/ray-footprint.test.ts) — um exemplo trabalhado de verificação da matemática de shaders contra cálculos independentes.
- [Guia de configuração do bundler](https://vgpu.sh/docs/guides/nextjs) — configuração para navegador em aplicações Next.js.
- [Registro de shaders](https://vgpu.sh/registry) — técnicas gráficas reutilizáveis e cenas de exemplo completas.
- [Dawn](https://dawn.googlesource.com/dawn) — a implementação de WebGPU do Chrome, que o vgpu usa para renderização no Node.js.
### Para ir além
- Fundamentos da linguagem WebGPU e WGSL — necessários para ler os exemplos de shader sem ajuda.
- Testes de regressão em nível de pixel para saída renderizada — a prática geral por trás das verificações de gradiente e de vidro.
- Avaliação de agentes de programação com tarefas realistas — o método por trás da avaliação da checklist de publicação.

## 🔗 Conceitos
- [Teste de software](/pt-br/concepts/software-engineering/software-testing.md)
- [API e design de API](/pt-br/concepts/architecture/api-design.md)
- [Engenharia de contexto](/pt-br/concepts/ai-ml/context-engineering.md)
- [Agente de IA](/pt-br/concepts/ai-ml/ai-agent.md)
- [Avaliação de modelos e métricas](/pt-br/concepts/ai-ml/model-evaluation.md)
