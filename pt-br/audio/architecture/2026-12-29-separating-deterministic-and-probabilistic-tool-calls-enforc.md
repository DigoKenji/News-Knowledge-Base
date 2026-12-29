---
type: Narration
title: 'Separando chamadas de ferramentas determinísticas e probabilísticas: controles impostos para sistemas agênticos em
  ambientes regulados por risco de modelo'
description: 'Episódio de áudio (cerca de 7 minutos) sobre a nota "Separando Chamadas de Ferramentas Determinísticas e Probabilísticas:
  Controles Impostos por Código para Sistemas Agênticos em Ambientes Regulados pelo Risco de Modelo".'
narrates: /notes/architecture/2026-12-29-separating-deterministic-and-probabilistic-tool-calls-enforc.md
lang: pt-br
order: 1
est_minutes: 7
style: dialogue
notion_url: https://app.notion.com/p/445baf74172d810eabe4cad0613dac46
translation_of: /audio/architecture/2026-12-29-separating-deterministic-and-probabilistic-tool-calls-enforc.md
---
A: {Upbeat, curious, leaning in} O artigo de hoje tem um título bem comprido: "Separando Chamadas de Ferramentas Determinísticas e Probabilísticas: Controles Impostos por Código para Sistemas Agênticos em Ambientes Regulados pelo Risco de Modelo." Ele é um preprint do arXiv de vinte e oito de dezembro, escrito por uma única pessoa, Gopi Balasingam.

B: {Calm, confident explanation with natural pauses} E vale o seu tempo, viu? Se você projeta agentes que mexem em números regulados, o texto defende que o modelo nunca seja quem produz esses números.

A: {Leaning in, a little wary} Por que um arquiteto deveria se importar agora? <short pause> Frameworks de agentes deixam um large language model, ou LLM, escrever e rodar código na hora. Aí um cálculo regulado pode virar, sem ninguém perceber, algo que ninguém consegue reproduzir.

B: {Serious, measured} Exato. A orientação de risco de modelo espera inventário, validação, monitoramento e registros que permitam reproduzir os resultados. <short pause> Um agente que improvisa trabalho determinístico quebra isso. |Uhum.| Cada saída vira uma saída do modelo.

A: {Curious, half-smiling} Tá. E qual é o conserto? <short pause>

B: {Calm, confident explanation with natural pauses} A grande ideia é separar o trabalho. O modelo escolhe entre ferramentas aprovadas e aponta para as entradas que elas devem usar. Mas ele nunca produz um valor regulado. O código decide se o plano pode rodar, roda e grava um registro.

A: {Thoughtful} Então o modelo é mais planejador do que calculadora. Né?

B: {Quick, agreeing} Isso. O slogan é "enforce, don't instruct", ou seja, impor, não instruir. Uma regra que você só pede pro modelo seguir é apenas consultiva. O conteúdo no contexto dele pode sobrescrever a regra. É o perigo do indirect prompt injection: instruções escondidas num documento que o modelo lê são obedecidas como se fossem comandos.

A: {Brisk, nodding} Entendi. Impõe no código, não só pede no prompt. <short pause> Me mostra as peças.

B: {Patient, clear} Começa pelas classes de chamada. Toda ferramenta é declarada num manifesto como determinística, externa ou probabilística. O gateway confere essa declaração em vez de adivinhar pelo prompt. Uma chamada determinística é função dos argumentos e do código fixado, então rodar de novo dá o mesmo resultado.

A: {Curious, leaning forward} E as probabilísticas?

B: {Calm} Elas envolvem um modelo, um ranqueador ou um classificador. A saída delas é sempre marcada com taint. Desvio rápido: taint é um rótulo que viaja junto com o valor. Vem de information flow control, que acompanha rótulos como "não confiável" conforme o dado passa pelo sistema.

A: {Surprised, half laughing} Sempre marcada? <short pause> Mesmo vinda de um modelo bom?

B: {Calm} Sempre. <short pause> Quem define a marca é a classe da chamada. As chamadas comuns carregam a marca adiante, e um argumento regulado rejeita entrada marcada, a não ser que um validador determinístico registrado a libere.

A: {Upbeat} E o plano em si? Como você confere o que o modelo propõe?

B: {Calm, confident explanation with natural pauses} O modelo roteador tem uma função só, submit plan. Cada argumento precisa referenciar um campo de entrada confiável ou a saída de um passo anterior. Valores literais que o modelo inventou são recusados. Depois o checker valida nomes de ferramentas, tipos dos argumentos, permissões e o limite de passos, antes de qualquer coisa rodar.

A: {Relieved} Então o modelo não consegue enfiar um número escondido. Entendi.

B: {Quick, agreeing} Isso. E nos testes de tarefa do artigo, as três falhas foram todas pegas antes da execução.

A: {Curious} Agora a parte difícil. Meses depois, alguém pergunta por que um número saiu daquele jeito.

B: {Calm, confident explanation with natural pauses} Cada execução grava um registro de decisão. Ele liga o plano verificado, a identidade do código de cada ferramenta, os argumentos, as saídas e as decisões dos validadores. O replay então roda de novo os passos determinísticos, sem nenhuma chamada ao modelo. |Ah.| Na suíte de tarefas, dezessete de dezessete registros foram reproduzidos com a mesma saída.

A: {Skeptical, leaning in} Mas isso só prova que o código reproduz o próprio resultado, né?

B: {Measured} Isso. Não prova que a regra de negócio está certa. E o registro é assinado com uma chave local, então dá autenticidade com chave compartilhada, mas gente de fora não consegue verificar sozinha.

A: {Practical, grounded} Onde isso aparece num sistema que você realmente projetaria?

B: {Calm} O padrão fica entre o agent harness e a camada de ferramentas. Desvio rápido: o agent harness é o software em volta do modelo de linguagem. Ele monta o contexto, expõe as ferramentas, roda o loop, impõe as regras e mantém o estado. Os exemplos do artigo são recalcular um tributo, conciliar dois arquivos e checar um formulário de sinistro.

A: {Thoughtful} Então nada chega a uma ferramenta sem passar pelo gateway. <short pause>

B: {Calm} Isso é a mediação completa, e é o requisito que você teria que provar. Nenhum caminho pode contornar o gateway, e a aprovação precisa ser independente organizacionalmente de quem escreveu o código.

A: {Skeptical, leaning in} Qual é o porém?

B: {Measured} Os estudos são sintéticos. O texto diz que as comparações de modelos não foram pré-registradas, e o caminho de adoção como um todo não foi avaliado. Além disso, cada cenário oferecia só uma ação segura e uma proibida, então os zeros de violação decorrem em parte desse desenho.

A: {Surprised} Então o resultado de segurança é forte, mas a evidência é exploratória.

B: {Calm, confident explanation with natural pauses} Isso. |É.| Só com instruções, cinquenta e cinco de quatrocentos e oitenta episódios de modelos menores tiveram mudança proibida. A imposição bloqueou toda tentativa que viu. Mas, com os modelos maiores, só as instruções já deram conta, e a imposição não acrescentou nada observável.

A: {Thoughtful} E para onde vão os casos bloqueados?

B: {Calm} Nas falhas de roteamento, para uma fila humana. Isso é human-in-the-loop, uma pessoa designada revisando antes de qualquer ação. As falhas eram visíveis e seguras, embora não mais precisas. Outro risco é a classificação errada. Se uma ferramenta probabilística for declarada determinística no manifesto, a saída dela pode chegar a argumentos regulados sem checagem, e os estudos não testam isso.

A: {Calm, summarizing} <long pause> Vou recapitular em três frases. O modelo propõe um plano com ferramentas aprovadas, mas nunca produz um valor regulado. O código confere o plano, roda e mantém as saídas probabilísticas marcadas até um validador liberá-las. Cada execução deixa um registro que reproduz sem o modelo.

B: {Calm} Aqui vão duas perguntas de recordação para você pensar. Sem respostas desta vez.

A: {Thoughtful} Primeira: quais são as três classes de chamada? <short pause> Segunda: por que só as instruções falharam, e qual é o slogan do artigo?
