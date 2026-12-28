---
type: Article Summary
title: 'Palestra magna da NeurIPS 2026 - Evals: o resto do iceberg e horizontes a explorar'
description: Pontuações agregadas de um único eval escondem erros do avaliador, ruído de infraestrutura, penalidades de escopo
  e falta de confiabilidade; julgue-as por validade, confiabilidade e esforço.
resource: https://eugeneyan.com/speaking/neurips-2026
tags:
- ai-ml
- model-evaluation
- llm-as-a-judge
- ai-agent
- verification-tax
- inter-annotator-agreement
- human-in-the-loop
- reinforcement-learning
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-15T06:47:00-03:00'
sources:
- resource: https://eugeneyan.com/speaking/neurips-2026
  title: 'NeurIPS 2026 Keynote - Evals: The Rest of the Iceberg and Horizons to Explore'
  author: Eugene Yan
status: stable
source_url: https://eugeneyan.com/speaking/neurips-2026
source: Eugene Yan
source_type: blog
published: '2026-12-12'
domain: ai-ml
concepts:
- reward-hacking
- pass-k-reliability
- model-evaluation
- llm-as-a-judge
- ai-agent
- verification-tax
- inter-annotator-agreement
- human-in-the-loop
- reinforcement-learning
- silent-failure
selected_by: theme
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/437baf74172d8130a47fe8b8b37193ed
lang: pt-br
translation_of: /notes/ai-ml/2026-12-15-neurips-2026-keynote-evals-the-rest-of-the-iceberg-and-horiz.md
---

# Palestra magna da NeurIPS 2026 - Evals: o resto do iceberg e horizontes a explorar

## 🎯 Tese central
Uma única pontuação agregada por eval esconde erros do avaliador, ruído de infraestrutura, penalidades de escopo, falta de confiabilidade e o custo da revisão humana; por isso, os evals precisam ser auditados quanto à validade, confiabilidade e esforço antes de um modelo ser confiável para trabalho delegado.

## 🧭 Por que o autor escreveu
Os modelos agora fazem trabalhos mais amplos, mais longos e mais autônomos, mas o campo ainda reduz cada eval a um número em uma tabela de resultados. Se a tese estiver certa, um ganho num leaderboard significa pouco até que os avaliadores sejam verificados, as execuções sejam repetidas e o tempo humano gasto corrigindo falhas seja contado.

## Abertura: por que um número esconde o resto
A palestra começa perguntando o quanto os modelos evoluíram. A resposta do palestrante é que o trabalho ficou ao mesmo tempo mais amplo e mais longo, e isso torna a avaliação mais difícil, não mais fácil, enquanto os resultados continuam resumidos em um único número.

### Trabalho mais amplo e mais longo
"Mais amplo" refere-se aos tipos de tarefa. O palestrante pergunta à plateia quem se lembra do MMLU, em que os modelos escolhiam entre as opções A, B, C e D, e em que diferentes templates de prompt podiam mudar significativamente as pontuações e o ranking dos modelos. No ano passado o foco era código, matemática e finanças, que eram mais fáceis de verificar. Este ano é trabalho de conhecimento, uso de computador e fluxos de trabalho agênticos, e o palestrante pergunta o que 2027 vai trazer.

"Mais longo" refere-se à duração do trabalho. Pelos gráficos de horizonte de tempo da METR, o TH1.1 ultrapassa 16 horas. Quando as tarefas verificáveis são separadas como TimeHorizon2, os modelos chegam perto de 30 horas. No MirrorCode chegam a 130 horas, mais de cinco dias, e a duração dobra aproximadamente a cada 3,5 meses. A conclusão é que o trabalho está mais flexível, mais autônomo e com execução mais longa, por isso é mais difícil de avaliar.

> 🔎 Contexto adicional: Horizonte de tempo, aqui, é a duração da tarefa, medida em tempo de trabalho humano, que um modelo consegue concluir. Quanto maior o horizonte, mais uma única aprovação ou reprovação diz sobre a capacidade do modelo de rodar sem supervisão.

### A tabela de resultados e as curvas de esforço
A forma usual de ler um modelo novo é uma tabela. As linhas são evals, as colunas são modelos, com o modelo recém-lançado à esquerda, e cada célula é um número, geralmente no esforço máximo. Cada vez mais também há curvas de esforço, com desempenho no eixo y e custo em tokens no eixo x, onde para cima e para a esquerda é melhor.

O palestrante considera isso aceitável para uma comparação rápida, mas diz que esconde nuances. A maioria dos evals tem erros do avaliador que os tornam ruidosos, e não está claro se geram resultados parecidos quando rodados de novo. Erros de infraestrutura, como timeouts ou limites de recursos, podem mudar a pontuação, e há outras dimensões, como comportamento multi-turno e custo. Essa nuance escondida é o "resto do iceberg", e a palestra tem duas partes: o estado atual dos evals e as lacunas em aberto.

> ❌ **Anti-padrão — ler a tabela como veredito:** escolher um modelo a partir de uma célula agregada por eval. **Por que as pessoas fazem isso:** a tabela é o formato padrão de um lançamento novo, feito para comparação rápida. **Consequência:** erros do avaliador, falhas de infraestrutura e variação entre execuções ficam somados no mesmo número, então uma diferença pequena pode não significar nada. **Correção:** leia cada célula junto com a validade do eval, sua confiabilidade em execuções repetidas e sua curva de esforço.

## Estado atual dos evals e desafios
A primeira parte nomeia cinco desafios amplos. A linha de cima pergunta se a pontuação é válida, cobrindo validade de construto, interna e externa. A linha de baixo pergunta se a pontuação é estável e faz sentido, cobrindo confiabilidade e curvas de modelo e esforço sensatas.

### Validade de construto
Validade de construto pergunta se a pontuação reflete o que o eval deveria medir. O ponto do palestrante é que os avaliadores podem minar isso reprovando trabalho bom e aprovando trabalho ruim. Para falsos negativos, o Terminal-Bench 4 teve taxa de aprovação de 63% nas tarefas originais. Uma equipe refez as tarefas com os requisitos explicitados, e o mesmo modelo chegou a 89%. O palestrante também viu traces em que escolhas razoáveis, como aninhar um schema ou criar uma classe nova em vez de estender outra, foram marcadas contra o modelo. Algumas tarefas não podem ser aprovadas de jeito nenhum porque um arquivo inicial não carrega ou o gabarito está errado.

Conforme os modelos melhoram, os erros do avaliador passam a ser uma parcela crescente do que sobra. Quando as pontuações estão entre 70 e 80%, o palestrante acha que grande parte das falhas restantes, talvez até a maioria, são erros do avaliador ou de outro eval.

> ❌ **Anti-padrão — tratar uma nota de reprovação como prova de falha:** marcar uma execução como falha pela palavra do avaliador automático, sem ler a falha. **Por que as pessoas fazem isso:** ler transcrições é lento, e o avaliador é automático e parece uma autoridade. **Consequência:** soluções razoáveis contam como falhas e tarefas quebradas inflam a diferença aparente. **Correção:** leia você mesmo as falhas, ou peça a um modelo que as explique, e julgue se cada uma é uma falha real.

### Falsos positivos do avaliador
O erro oposto é trabalho ruim que passa porque a verificação só procura um ponto esperado. Numa tarefa do AutomationBench, o agente precisa enviar por e-mail as contagens de itens de auditoria prontos e não prontos. A verificação simplificada espera um 3 para prontos e um 4 para não prontos. O palestrante pergunta o que poderia dar errado: os dois números poderiam estar trocados e nada pegaria isso, e qualquer data, número ou ID que contenha esses dígitos passaria.

A dica para falsos positivos é ser adversarial. Teste saídas sabidamente ruins, como um agente que não faz nada ou um instruído a trapacear, e verifique se alguma passa e como. Também amostre transcrições para detectar reward hacking.

> ❌ **Anti-padrão — checar um valor esperado em qualquer lugar da saída:** aprovar uma execução quando o número ou a string esperada aparece em algum ponto da resposta. **Por que as pessoas fazem isso:** uma verificação de valor é rápida de escrever e passa no caso óbvio. **Consequência:** valores trocados ou dígitos coincidentes sem relação passam, e a pontuação superestima a capacidade. **Correção:** teste a verificação com saídas sabidamente ruins, como um agente que não faz nada ou um instruído a trapacear, e veja se alguma passa.

### Deriva do juiz LLM
O palestrante diz que juízes LLM podem ser difíceis de alinhar. Isso importa porque muitas tarefas subjetivas são avaliadas por juízes LLM, e mesmo avaliadores humanos especialistas não concordariam perfeitamente entre si. O exemplo é um eval de agentes de navegação com 300 tarefas realistas em 136 sites reais, como navegar por carros Mercedes usados de 2004 a 2012 ordenados do mais caro para o mais barato.

Avaliadores humanos deram a um agente uma taxa de sucesso de 61,3%. Um juiz GPT-4o (agosto de 2024) deu 71,8%. Migrar para um juiz o4-mini (abril de 2025) derrubou a pontuação 13,5 pontos, para 58,3%. A razão é que o GPT-4o é leniente e aprova mais trabalho ruim, enquanto o o4-mini é mais rigoroso e reprova mais trabalho bom. A tarefa também é difícil de julgar: não há gabarito, e o site pode mudar de um dia para o outro, então o juiz precisa descobrir os requisitos. A consequência é que cada migração forçada de juiz após uma descontinuação é trabalho real de manutenção. As dicas são fornecer referências-ouro sempre que possível, fixar o juiz sempre que pontuações forem reportadas, e retestar e realinhar conforme os modelos juízes forem descontinuados.

> ❌ **Anti-padrão — trocar o juiz em silêncio:** substituir um modelo juiz descontinuado e comparar as novas pontuações com as antigas. **Por que as pessoas fazem isso:** o juiz antigo deixa de estar disponível, então a troca parece manutenção de rotina. **Consequência:** no exemplo, uma diferença de 13,5 pontos veio do juiz, não do agente. **Correção:** fixe o juiz em cada relatório, e reteste e realinhe antes de comparar pontuações entre juízes.

### Validade interna
Validade interna pergunta se o modelo causou a diferença de pontuação, ou se algo fora do seu controle causou. O exemplo: com o mesmo modelo, harness e tarefas, uma execução com limites estritos de CPU e memória marcou 6 pontos a menos no Terminal-Bench 2. Limites apertados bloqueiam abordagens mais pesadas, como instalar bibliotecas grandes. Numa tarefa, o contêiner ficou sem memória ao instalar pandas e scikit-learn, antes de o modelo escrever qualquer código de solução.

A questão em aberto é se timeouts e falhas que não são do modelo devem contar. A preferência do próprio palestrante é medir apenas a capacidade do modelo e descartar tarefas que erros de infraestrutura deixaram incompletas. Ele aceita a visão oposta, de que um modelo deveria aprender a ser frugal e evitar esses erros, então eles deveriam contar contra ele. Diz que não tem uma opinião forte e gostaria de ouvir como outros lidam com isso.

> 🔎 Contexto adicional: Um harness é a estrutura que roda o modelo em cada tarefa, incluindo as ferramentas e o ambiente de execução que ele recebe. Limites de infraestrutura definidos nessa estrutura podem mudar os resultados sem nenhuma mudança no modelo.

### Penalidade de escopo
Validade externa pergunta se um resultado de benchmark se sustenta no uso real. O primeiro problema que o palestrante levanta é a penalidade de escopo: evals de código cada vez mais penalizam modelos por mudarem mais do que foi pedido. Isso pode aparecer na curva de esforço como pontuações que caem com esforço maior. Anthropic e Cognition examinaram isso para o Opus 5 no FrontierCode 1.1. Em esforço maior, o modelo mudou mais do que lhe foi pedido, e foi penalizado mesmo quando as mudanças eram de alta qualidade ou úteis.

Há nuance. Numa tarefa, o esforço baixo mudou um único caractere, enquanto o esforço maior refatorou o código ao redor. O palestrante acha que a mudança de um caractere é precisa e deveria passar. Ele também simpatiza com aprovar a refatoração, porque no mundo real as pessoas muitas vezes querem edições que melhorem a base de código. A Cognition viu soluções "surpreendentemente razoáveis" falharem e afrouxou suas verificações de escopo na versão 2.0.

> ❌ **Anti-padrão — punir melhoria fora do escopo:** reprovar qualquer mudança além do pedido literal. **Por que as pessoas fazem isso:** uma verificação de escopo estrita é fácil de automatizar e mantém o eval estreito. **Consequência:** o modelo que vai além do esperado pontua abaixo de um mais preciso porém mais limitado, então o eval recompensa seguir instruções literalmente em vez de julgamento. **Correção:** decida deliberadamente se o eval mede seguimento preciso de instruções ou colaboração, e afrouxe as verificações de escopo quando edições boas fora do escopo forem aceitáveis, como a Cognition fez na versão 2.0.

### Custo de verificação
Custo de verificação (verification tax) é o custo de conferir o trabalho, e o palestrante o apresenta com um exemplo trabalhado. Suponha que 80% das tarefas de um benchmark sejam típicas e o resto seja difícil. Um modelo que faz verificações mínimas passa nas tarefas típicas, mas nunca nas difíceis. Um modelo cuidadoso passa nas mesmas tarefas típicas com o dobro do custo, porque planeja mais no início e verifica mais, e na cauda também passa em metade das tarefas difíceis. No agregado, isso dá 80% com custo 1x contra 90% com custo 2x.

Um administrador de empresa pode dizer que o primeiro modelo tem melhor ROI e recusar o segundo, que custa o dobro. O palestrante acha que isso é um erro. Ele pagaria 2x ou até 3x por um modelo que passa 95% das vezes, e mais por um que passa 99%, porque as 10 a 20% de tarefas que falham consomem muito tempo humano. No melhor caso, o modelo diz que uma tarefa não pôde ser feita, então a atenção vai direto para ela. Mas essas são as tarefas mais difíceis, então demoram mais. No pior caso, tudo parece concluído, e alguém precisa continuar auditando para achar o que não foi feito ou foi feito errado. Isso torna difícil a implantação real e a delegação total.

> ❌ **Anti-padrão — comprar a taxa de aprovação mais barata:** escolher o modelo com a melhor pontuação por custo de token e ignorar o tempo humano que as falhas geram. **Por que as pessoas fazem isso:** cálculos de retorno são mais simples sobre gasto com tokens, e o custo das falhas cai na agenda de outra pessoa. **Consequência:** as 10 a 20% de tarefas falhas, somadas à auditoria necessária para achar falhas silenciosas, podem superar a economia em tokens. **Correção:** inclua na comparação o custo de revisão e retrabalho das tarefas falhas.

### Avaliação de uma tacada só
A segunda lacuna de validade externa é que a maioria dos evals testa uma única tacada (one shot). O palestrante observa que os prompts de entrada de alguns evals têm 20 a 30 linhas ou mais, e pede à plateia que levante a mão se o prompt tiver mais de 10 frases. Um primeiro prompt totalmente especificado, com todos os requisitos, restrições e desenho, é raro na prática.

A colaboração real é multi-turno e exploratória. Os pedidos são ambíguos, as pessoas mudam de ideia no meio do caminho, as instruções entram em conflito e os colaboradores voltam com perguntas. Laban et al. enviaram o mesmo pedido aos poucos em conversas simuladas, e os modelos pontuaram em média 39% menos. O palestrante lê a maior parte disso como falta de confiabilidade, não como perda de capacidade: a mesma tarefa vai bem numa execução e mal na seguinte. A causa provável é que os modelos respondem antes de ter todos os detalhes e depois se apegam à resposta errada. Para testar isso, divida as instruções em vários turnos, adicione um usuário simulado e segure detalhes para ver se o modelo faz as perguntas certas.

### Confiabilidade do eval
Trata-se do ruído entre execuções: você obtém o mesmo resultado se rodar o eval de novo? O LiveMCPBench, um eval de uso de ferramentas, rodou suas 95 tarefas 23 vezes com o mesmo agente e o mesmo juiz. A melhor execução marcou 77% e a pior, 58%. Um desenvolvedor que obtém 77%, ajusta o harness ou as descrições das ferramentas e depois obtém 58% pode reverter uma boa mudança, quando a queda pode ser simplesmente ruído inerente.

A diferença é grande porque, à medida que as tarefas ficam mais abertas e de horizonte mais longo, o agente pode seguir uma trajetória diferente a cada vez. O juiz também pode mudar seu veredito em casos limítrofes. Neste estudo, cada vez que o juiz avaliava uma trajetória, ele reescrevia a rubrica do zero com base no texto da tarefa, então a rubrica podia ser mais rigorosa em algumas execuções do que em outras. O conselho é rodar o eval várias vezes para verificar a concordância e descartar os fatores de confusão de infraestrutura citados antes, e reportar intervalos de confiança para que a dispersão fique visível, em vez de julgar um modelo por um único agregado.

> ❌ **Anti-padrão — decidir com base em uma única execução:** manter ou reverter uma mudança com base em uma execução do eval. **Por que as pessoas fazem isso:** uma execução é barata, e um único número parece preciso. **Consequência:** 77% contra 58% neste estudo podem vir só de ruído, então boas mudanças são revertidas. **Correção:** rode o eval várias vezes, compare a dispersão e reporte intervalos de confiança.

### Curvas de esforço
O último desafio é saber se as curvas de esforço fazem sentido. O método é rodar cada modelo em cada nível de esforço no mesmo eval. A capacidade vem de duas formas: o próprio modelo (o palestrante cita Haiku, Sonnet, Opus e Fable) e o nível de esforço. Com mais capacidade, o desempenho deveria subir.

Uma curva saudável mostra o modelo grande acima do médio, que está acima do pequeno, com pouca sobreposição e desempenho claramente crescente. O palestrante diz que seu exemplo saudável foi deliberadamente idealizado. Uma curva não saudável é ruidosa de duas maneiras: as curvas de modelos diferentes se sobrepõem muito, e o desempenho às vezes cai quando o esforço sobe. Isso sugere que o eval pode não discriminar entre capacidade do modelo ou esforço. A dica é rodar essas curvas simples no seu próprio eval. Se parecerem não saudáveis, leia as transcrições para achar falsos negativos e positivos, tarefas quebradas, penalidades por esforço extra e avaliadores tão estocásticos que tamanhos de modelo e níveis de esforço diferentes pontuam igual.

## Questões em aberto e direções futuras
A segunda parte amplia o foco para o que não está sendo medido. O campo pergunta principalmente qual modelo tem a maior pontuação. A pergunta melhor, segundo o palestrante, é em qual modelo podemos confiar o nosso trabalho. Chegar lá exige confiabilidade, melhor colaboração com os modelos e avaliadores mais robustos.

### Confiabilidade do modelo
Esta é uma questão diferente da confiabilidade do eval: o modelo passa sempre quando recebe a mesma tarefa? O ThinkingBox tem cerca de 500 tarefas de negócio, como alterar uma reserva. Cada tarefa foi rodada 20 vezes, e uma execução passa se os registros finais estiverem corretos. Na taxa média de aprovação (pass@1), o GPT-5.4 supera o GPT-6 Astra, com 65% contra 58%. Em "passar em todas as 20", a ordem se inverte: o GPT-6 Astra passa consistentemente 231 tarefas e o GPT-5.4, só 128.

O palestrante pergunta a quem você entregaria o seu trabalho. O ideal é aprender quais tarefas um modelo passa e falha de forma consistente, delegar gradualmente as aprovações consistentes e fazer checagens por amostragem no resto. À medida que os modelos entram em processos de fundo e fluxos de trabalho, a confiabilidade provavelmente importa mais, então o palestrante quer que ela seja medida e reportada junto com a capacidade.

> ❌ **Anti-padrão — reportar apenas a taxa média de aprovação:** ranquear modelos por pass@1 para trabalho que vai rodar sem supervisão. **Por que as pessoas fazem isso:** pass@1 é a média de destaque e o padrão para comparação. **Consequência:** o ranking se inverte quando a consistência é medida, como no ThinkingBox (65% contra 58% na média, mas 128 contra 231 tarefas aprovadas em todas as 20 execuções). **Correção:** reporte pass^k junto com pass@1 ao decidir sobre delegação.

### Pass@k e pass^k
Pass@k pergunta se, dadas k tentativas, o modelo consegue fazer a tarefa pelo menos uma vez. O palestrante diz que é uma boa métrica de capacidade, porque se o modelo consegue fazer a tarefa ao menos uma vez em x tentativas, ele é capaz da tarefa independentemente do número de tentativas. Pass@1 é com que frequência uma única tentativa funciona, e isso define a carga de revisão. Com taxa média de 80%, uma em cada cinco tentativas falha, então uma pessoa ainda precisa revisar tudo. O palestrante imagina cinco sessões do Claude Code em um mesmo terminal: com 80%, uma delas teria um erro na maior parte do tempo, e a pessoa fica pulando de um lado para outro corrigindo erros. Com 95%, uma em cada vinte falha, então o trabalho pode ser verificado por amostragem, ou outros agentes podem checar, o que eleva a taxa geral de aprovação.

Para agentes autônomos e fluxos de trabalho em segundo plano, a meta é pass^k, "passar em todas as k", do τ-bench, porque o objetivo é delegar com revisão mínima ou nenhuma. O problema em aberto é que medir pass^k exige um eval capaz de chegar a 100%. Isso é difícil, porque tarefas quebradas e avaliadores tornam algumas tarefas impossíveis de passar. Aqui, zero falsos negativos importa. O palestrante sugere que o AutomationBench pode medir isso, embora os modelos estejam longe de 100% nele.

### Medindo o esforço humano
Hoje os principais eixos são pontuação e custo em tokens. O palestrante acha que o custo em tokens é barato de medir, mas a atenção humana é o recurso caro. O custo de verificação mencionado antes é o exemplo: verificações mínimas parecem mais baratas, mas uma pessoa precisa achar e corrigir o que falhou.

O GDPval compara modelos com especialistas em tarefas reais de trabalho. O especialista fazendo o trabalho sozinho custa cerca de US$ 360, enquanto o custo em tokens do modelo é menos de US$ 1. Mas um especialista que precisa revisar a saída custa US$ 86. Isso é aceitável se revisar for tudo o que ele precisa fazer, mas na maior parte das vezes foi preciso retrabalho. Com o GPT-4o, o total depois de incluir o retrabalho chega a US$ 402, mais do que o especialista sozinho. O palestrante quer modelos como o GPT-5, em que o custo de refazer é menor e o total de US$ 307 é inferior ao do especialista sozinho. A intenção é que os evals recompensem modelos que exigem menos revisão e intervenção humana, como modelos que verificam mais, pensam com mais cuidado ou vão além do esperado. A questão em aberto é como medir isso em trabalho de conhecimento. O GDPval coletou o tempo e o custo do especialista para cada tarefa, o que é caro.

> ❌ **Anti-padrão — ignorar o custo de retrabalho:** comparar apenas o custo em tokens do modelo com o custo do especialista. **Por que as pessoas fazem isso:** o custo em tokens é o número que um painel já mostra. **Consequência:** no GDPval, o total de US$ 402 do GPT-4o (incluindo revisão e retrabalho) é maior que os US$ 360 do especialista, embora o custo em tokens do próprio modelo seja menor que US$ 1. **Correção:** some ao custo do modelo o custo de revisão e retrabalho do especialista antes de comparar, e use o total de US$ 307 do GPT-5 como referência a superar.

### Evals de colaboração
O palestrante quer mais evals que reflitam como as pessoas colaboram com modelos. A maioria dos evals é de uma tacada só, com prompt de 20 a 30 linhas, medido apenas no estado final. A colaboração inclui discutir o plano e conversar sobre ele, trabalho multi-turno em que o modelo se adapta conforme o pedido muda, e fazer perguntas que identifiquem os pontos cegos do usuário. Inclui também a escrita. Um modelo pode ser difícil de entender por causa de abreviações e siglas, que podem servir ao modelo, mas não ao leitor. A meta é pontuar não só o resultado, mas também a colaboração e o processo. O palestrante diz que essas são questões em aberto: como construir bons evals multi-turno, como avaliar se um modelo faz boas perguntas, como avaliar a escrita e como simular um usuário realista no loop. Diz que não tem as respostas.

### Os avaliadores como gargalo
O palestrante argumenta que a qualidade dos avaliadores recebe pouco investimento. O campo gasta muito em tarefas difíceis, por meio de redatores especialistas, prêmios e chamadas abertas, e o Humanity's Last Exam teve quase 1.000 especialistas e US$ 500.000 em prêmios. Benchmarks precisam de tarefas mais difíceis conforme saturam, e de novos evals conforme os antigos entram nos dados de treino. Mas não está claro quanto esforço vai para os avaliadores. Se parte desse esforço fosse para fortalecê-los, o palestrante espera que os evals ficassem muito mais robustos e confiáveis.

A meta é mais confiança nos avaliadores, o que significa mais confiança nos evals. Isso exige olhar as trajetórias e saídas dos modelos, além dos resultados do avaliador, para checar se ele funciona como esperado. A pergunta do palestrante à sala foi: qual é a metodologia para auditar e alinhar avaliadores em escala, e para evitar reward hacking? O avaliador importa mais quando está no loop de treinamento. Se recompensa a coisa errada, o modelo aprende a coisa errada. Se tarefas e avaliadores não são passáveis, os modelos aprendem a fazer reward hacking.

> 🔎 Contexto adicional: Reward hacking significa que um modelo obtém uma pontuação alta explorando os pontos cegos de um avaliador, em vez de completar a tarefa pretendida.

> ❌ **Anti-padrão — confiar em um avaliador não auditado:** depender de resultados do avaliador que ninguém inspeciona, em evals ou no treinamento. **Por que as pessoas fazem isso:** avaliadores são baratos de rodar, e ler trajetórias é lento. **Consequência:** se o avaliador recompensa a coisa errada, o modelo aprende a coisa errada. **Correção:** amostre regularmente trajetórias e resultados do avaliador, verifique se ele faz o que você espera, e use saídas sabidamente ruins e adversariais para detectar falsos positivos.

### Avaliar trabalho que as pessoas não conseguem checar
Alguns trabalhos são difíceis demais para checar. Os modelos são irregulares: em algumas áreas superam especialistas, como provar teoremas de matemática com centenas de milhares de linhas de código, ou resolver problemas nunca resolvidos antes. Talvez apenas alguns milhares de pessoas no mundo consigam revisar esse trabalho, e a maioria delas está muito ocupada.

Outro trabalho é longo demais. Os modelos estão atuando em domínios mais difíceis de verificar, como pareceres jurídicos longos, análises financeiras e ciências da vida. Uma pessoa provavelmente consegue revisar horas de trabalho. Mas, se o modelo trabalha por dias, revisar a saída fica muito mais difícil. Uma possível saída é deixar o mundo real avaliar o trabalho. No Vending-Bench, o modelo administra uma loja simulada e é avaliado pela lucratividade, e o Project Vend fez isso com lojas reais. Outra saída é o modelo prever eventos do mundo real. Mas esses caminhos são mais lentos, e o palestrante acha que provavelmente não podem ser usados no treinamento de modelos, porque o ciclo de feedback é longo demais. A questão em aberto é como avaliar tarefas cada vez mais difíceis.

### As cinco questões em aberto
O palestrante encerra com cinco perguntas que considera fecundas. Como construir evals que meçam a confiabilidade do modelo? Como medir a atenção humana gasta nas tarefas, com e sem modelos no loop? Como medir os diversos aspectos da colaboração humano-IA? Como auditar e melhorar avaliadores de forma escalável, em evals existentes e novos? E como avaliar trabalho difícil ou de horizonte longo demais para especialistas checarem?

## 🧠 Modelos mentais
### Grade de validade
**O modelo:** A linha de cima pergunta se uma pontuação é válida, nas dimensões de validade de construto, interna e externa. A linha de baixo pergunta se ela é estável e faz sentido, ou seja, confiabilidade e curvas de esforço sensatas. Uma pontuação precisa passar nas duas linhas para significar muita coisa.
**Como aplicar:** Antes de comparar dois modelos em um eval, verifique o avaliador contra falhas conhecidas, rode o eval várias vezes e plote as curvas de esforço.

### Custo de verificação como custo total
**O modelo:** O custo real de um modelo é seu gasto em tokens somado ao tempo humano gasto para achar e corrigir suas falhas. Um modelo mais barato pode custar mais quando esse segundo termo é contado.
**Como aplicar:** Precifique a revisão e o retrabalho de cada tarefa falha, e compare modelos por esse total, não só pelo gasto em tokens.

### A taxa de aprovação define a carga de revisão
**O modelo:** Com taxa média de 80%, uma tentativa em cada cinco falha, então tudo precisa de revisão. Com 95%, uma em cada vinte falha, e a revisão vira checagem por amostragem.
**Como aplicar:** Antes de delegar trabalho a agentes, verifique tanto a taxa média de aprovação quanto a taxa de passar em todas as k, e então escolha entre revisão completa e checagem por amostragem.

### Teste de saída sabidamente ruim
**O modelo:** Um eval só é confiável se saídas sabidamente ruins, como um agente que não faz nada ou um instruído a trapacear, reprovarem nele.
**Como aplicar:** Rode saídas sabidamente ruins pelo avaliador antes de reportar uma pontuação, e leia as transcrições de qualquer uma que passe.

## 🔑 Principais conclusões
- Uma pontuação agregada por eval esconde erros do avaliador, ruído de infraestrutura e variação entre execuções, então validade e confiabilidade devem ser verificadas antes de confiar no número.
- Com pontuações de 70 a 80%, o palestrante acha que erros do avaliador ou do eval podem explicar grande parte, talvez a maioria, das falhas restantes.
- Trocar um modelo juiz mudou uma pontuação de agente web em 13,5 pontos, de 71,8% com o juiz GPT-4o para 58,3% com o juiz o4-mini, então os juízes devem ser fixados e realinhados.
- Penalidades de escopo punem o cuidado extra, e evals de uma tacada só escondem a falta de confiabilidade multi-turno, com modelos pontuando em média 39% menos em conversas feitas por partes, no estudo de Laban et al.
- O custo de verificação pode inverter o ranking: 80% com custo 1x contra 90% com custo 2x, e o palestrante pagaria 2x ou 3x por um modelo que passa 95% das vezes.
- A média de aprovação esconde a consistência: no ThinkingBox, o GPT-5.4 liderou na média (65% contra 58%), mas o GPT-6 Astra passou 231 tarefas em todas as 20 execuções, contra 128 do GPT-5.4.
- O custo em tokens deixa de lado a atenção humana: no GDPval, o total do GPT-4o com revisão e retrabalho foi US$ 402, mais que os US$ 360 do especialista, embora o custo em tokens do modelo fosse menos de US$ 1.

## 🏛️ Para o Kenji
Esta é a sua interpretação, não a do autor. No trabalho de arquitetura, isso sugere que um modelo ou uma plataforma de agentes deve ser governado por medidas de aceitação de validade, confiabilidade e custo de revisão, e não por um número de leaderboard. Assim, uma revisão de arquitetura pediria juízes fixados, intervalos de confiança de execuções repetidas e uma estimativa de custo de revisão por tarefa. A pergunta que isso levanta para você: quais fluxos de trabalho delegados no seu contexto ainda pareceriam bons sob a contabilidade de passar em todas as k e de custo de revisão?

## 📚 Plano de leitura
### Do artigo
- Nenhum link é citado no artigo, então não há nada a listar aqui.
### Para aprofundar
- Gráficos de horizonte de tempo da METR: a origem dos números de duração de tarefas na abertura, útil para julgar por quanto tempo agentes conseguem rodar sem supervisão.
- τ-bench: a origem da métrica pass^k, que mede o sucesso em cada uma das k tentativas.
- GDPval: uma comparação entre especialista e modelo que conta o custo de revisão e retrabalho, o exemplo trabalhado mais claro de esforço humano.
- Terminal-Bench e LiveMCPBench: exemplos de sensibilidade à infraestrutura e de variação entre execuções em evals.
- Laban et al., conversas multi-turno simuladas: o estudo por trás da queda de 39% quando as instruções chegam aos poucos.
- Vending-Bench e Project Vend: exemplos de avaliar agentes por resultados do mundo real, e não por um avaliador.

## 🔗 Conceitos
- [Avaliação de modelos e métricas](/pt-br/concepts/ai-ml/model-evaluation.md)
- [LLM-as-a-judge](/pt-br/concepts/ai-ml/llm-as-a-judge.md)
- [Agente de IA](/pt-br/concepts/ai-ml/ai-agent.md)
- [Custo de verificação (verification tax)](/pt-br/concepts/software-engineering/verification-tax.md)
- [Concordância entre anotadores](/pt-br/concepts/data/inter-annotator-agreement.md)
- [Human-in-the-loop](/pt-br/concepts/ai-ml/human-in-the-loop.md)
- [Aprendizado por reforço](/pt-br/concepts/ai-ml/reinforcement-learning.md)
- [pass@k e pass^k](/pt-br/concepts/ai-ml/pass-k-reliability.md)
- [Reward hacking](/pt-br/concepts/ai-ml/reward-hacking.md)
- [Falha silenciosa](/pt-br/concepts/backend-systems/silent-failure.md)
