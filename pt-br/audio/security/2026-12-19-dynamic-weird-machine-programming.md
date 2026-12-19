---
type: Narration
title: Dynamic Weird Machine Programming
description: Episódio de áudio (cerca de 7 minutos) sobre a nota "Dynamic Weird Machine Programming".
narrates: /notes/security/2026-12-19-dynamic-weird-machine-programming.md
lang: pt-br
order: 2
est_minutes: 7
style: dialogue
translation_of: /audio/security/2026-12-19-dynamic-weird-machine-programming.md
notion_url: https://app.notion.com/p/43bbaf74172d814e86e1f9231f86b68c
---
A: {Upbeat, curious, leaning in} Hoje o tema é do OpenAI, intitulado "Dynamic Weird Machine Programming", publicado em quinze de dezembro. Por que um arquiteto deveria se importar? <short pause> Porque o texto argumenta que um bug que você classificou como difícil de explorar pode ser bem mais fácil de explorar do que você imagina.

B: {Calm, confident explanation with natural pauses} Essa é a tese central. Algumas vulnerabilidades foram classificadas como difíceis demais de explorar. O artigo mostra que um modelo customizando um exploit contra o alvo em produção consegue tornar uma delas explorável de forma confiável. Então a forma como a gente calcula exploitability e severity talvez precise mudar.

A: {Skeptical, half smiling} Não é mais uma história do lado do atacante? <short pause>

B: {Serious, measured} Em parte. Mas exploitability é uma entrada das suas prioridades. |Uhum.| Se essa entrada estiver errada, a fila inteira fica errada.

A: {Thoughtful} Beleza. Me dá a tese em palavras simples.

B: {Calm, confident explanation with natural pauses} Durante anos, montar um exploit confiável exigia um trabalho especializado pesado. Você tinha que considerar muitas versões, muitas configurações, o runtime da linguagem, o sistema operacional, eventuais proxies na frente e um layout de heap que muda com o tráfego. Isso podia levar semanas ou meses, ou ser impossível. Esse custo protegeu silenciosamente muitos bugs. O argumento do artigo é que os modelos estão reduzindo esse custo.

A: {Restating, checking it landed} Então o custo era o escudo, e os modelos estão desgastando ele. <short pause> Certo?

B: {Confident} Certo. Esse é todo o argumento.

A: {Curious, leaning in} Beleza, me explica passo a passo, começando pelo próprio bug.

B: {Calm} O trabalho se apoia em uma vulnerabilidade de HTTP/2 do NGINX que a Ikotas Labs, uma empresa japonesa de segurança, encontrou usando o Codex. Eles compartilharam um exploit de remote code execution que funcionava. Mas um exploit convencional falhou num servidor real e movimentado. <short pause> Heap overflows são notoriamente difíceis de tornar confiáveis remotamente, porque o heap não para de mudar conforme outros clientes mandam requisições e objetos são alocados e liberados.

A: {Puzzled} Um desvio rápido: o que é heap? <short pause>

B: {Calm, confident explanation with natural pauses} É a memória que um programa usa para objetos cujo tamanho e tempo de vida são definidos em tempo de execução. Muitos clientes compartilham essa memória, então o layout nunca é fixo. Um heap overflow escreve além de um objeto e invade os vizinhos. Acertar isso remotamente é como mirar num alvo que não para de se mexer.

A: {Interested} A nota chama a tentativa que falhou de exploit hardcoded. O que estava hardcoded?

B: {Serious} A lógica era fixa de antemão. O exploit seguinte usava um leitor de memória ao vivo para encontrar os próprios objetos. Aí ele bateu num byte inesperado no objeto que planejava modificar. A lógica dele concluiu que continuar derrubaria o worker, então o script parou. |Ah.| Esse é o anti-pattern: cada estado inesperado para tudo.

A: {Half laughing} Então era um plano perfeitamente bom que simplesmente não conseguia se adaptar. <laugh>

B: {Calm} Exato. Cada surpresa vira um beco sem saída.

A: {Curious} Agora, dois termos que eu gostaria de ver definidos. Exploit primitive, e weird machine.

B: {Calm, confident explanation with natural pauses} Um exploit primitive é uma operação não intencional que um bug oferece ao atacante. Ler memória, escrever um valor, revelar um endereço, chamar uma função. Bugs diferentes podem produzir o mesmo primitive. Uma weird machine é a ideia de que um programa vulnerável expõe uma maquinaria computacional não intencional. Os primitives são as operações úteis que essa maquinaria oferece, e o exploit é o programa que combina essas operações.

A: {Thoughtful} Então explorar vira um problema de busca.

B: {Confident} Essa é a moldura. Dados os primitives funcionando e feedback ao vivo, um modelo de raciocínio consegue achar outro caminho onde um plano estático falha? O artigo também nota que a randomização de endereços, ASLR, torna endereços fixos pouco confiáveis, então vazar um endereço no meio do ataque ficou mais valioso. |Isso.|

A: {Upbeat, leaning in} Então, o que eles mudaram de fato?

B: {Calm, confident explanation with natural pauses} Eles reconstruíram o exploit. Em vez de um plano fixo, o modelo decide o que inspecionar, interpreta os resultados e escolhe a próxima ação. Também deram a ele o código-fonte do NGINX, para que ele conectasse os bytes do leitor ao vivo aos objetos que os usam. O artigo chama isso de dynamic weird machine programming. O modelo programa a weird machine a partir do feedback ao vivo, em vez de seguir um script escrito de antemão.

A: {Surprised} E o leitor ao vivo é o que torna isso possível.

B: {Calm} Isso. Sem um leitor ao vivo, o modelo não tem nada atual para raciocinar.

A: {Curious} Aguentou sob pressão? <short pause>

B: {Calm, confident explanation with natural pauses} No servidor de teste Rocky Linux dos autores, sob carga pesada, o exploit hardcoded parou em todas as execuções que observaram. O exploit agêntico, usando o GPT-6 Cyber, alcançou execução de código em todas as execuções nas mesmas condições. O modelo não sabia de antemão que o alvo era Rocky Linux. Um atacante real normalmente precisa inferir o sistema operacional e a build do NGINX a partir do que o serviço revela, e o heap ainda depende do tráfego ao vivo.

A: {Genuinely impressed} Todas as execuções. <short pause> É um resultado forte, embora seja um único ambiente de teste.

B: {Calm} Justo. O artigo reporta isso e não generaliza além disso.

A: {Thoughtful} O artigo também argumenta que esse padrão aparece em aplicações web. Como assim?

B: {Calm, confident explanation with natural pauses} Imagine que qualquer pessoa pode criar uma conta comum. Uma funcionalidade de relatórios tem uma falha de SQL injection, ou seja, a entrada do usuário é tratada como parte de uma consulta ao banco, e ela dá a usuários logados uma leitura limitada do banco. Em separado, tokens de redefinição de senha ficam nesse mesmo banco. Um modelo pode encadear tudo: se registrar, pedir uma redefinição para um administrador, ler esse token pela falha de relatórios e usá-lo. Nenhuma das falhas é crítica sozinha, e é exatamente por isso que a revisão bug a bug deixa passar a cadeia.

A: {Hmm, reflective} Então composição vence severidade isolada.

B: {Confident} Esse é o modelo mental em uma linha.

A: {Calm, leaning back} Vamos para a prática. Onde isso aparece num sistema que você projeta?

B: {Calm, confident explanation with natural pauses} Principalmente na triagem. Exploitability deveria ser uma entrada medida, não uma propriedade fixa atribuída uma vez, quando o bug é classificado. A regra prática do artigo é que o impacto depende da confiabilidade da exploração, vezes o número de sistemas vulneráveis, vezes a importância deles. O primeiro termo costumava ser difícil de estimar à mão. Os autores agora medem isso pedindo a um modelo capaz que explore o bug, com um pesquisador experiente orientando, e registrando a taxa de sucesso, os efeitos colaterais, o esforço e quais alvos ele consegue lidar.

A: {Skeptical} E as defesas? Aplicar o patch é a resposta óbvia.

B: {Calm} É a correção. O problema do NGINX está registrado como CVE-2026-123007, e a F5 liberou correções nas versões one point three one point nine e one point three zero point seven. Para um patch que demora para ser implantado, o Shirudo, um runtime open source lançado com a Cisco, consegue testar se uma proteção temporária bloqueia o exploit sem atrapalhar o tráfego legítimo. |É.|

A: {Half laughing} Então um paliativo compra tempo.

B: {Serious} Isso. A correção estrutural é ter menos heap overflows. O artigo diz que reescrever por completo o código legado arriscado em uma linguagem com segurança de memória costuma ser a melhor solução.

A: {Thoughtful} Cuidado para não tratar o paliativo como a correção. <short pause> E a pontuação. O artigo recomenda revisar os scores CVSS, a escala padrão de severidade de zero a dez, quando as evidências sustentam uma exploitability maior.

B: {Calm} Sim. O artigo não dá os detalhes da pontuação, então não presuma. Mas a direção é clara.

<long pause>

A: {Calm, summing up} Aqui vai o resumo. Um modelo que adapta um exploit ao alvo real pode transformar um bug que parecia difícil num confiável. A exploitability vinha protegendo muitas vulnerabilidades, e esse custo está diminuindo. Então meça a exploitability com as mesmas capacidades que atacantes podem usar, e registre confiabilidade e exposição, não só o score.

A: {Reflective} Duas perguntas para pensar. <short pause> Quais dos seus sistemas de maior impacto seriam atingidos com mais força se explorar ficasse barato? E os seus registros de triagem capturam as evidências de confiabilidade e exposição de que você precisaria para repriorizá-los rapidamente?
