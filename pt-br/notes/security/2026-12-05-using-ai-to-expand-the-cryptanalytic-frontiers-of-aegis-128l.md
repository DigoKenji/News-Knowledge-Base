---
type: Article Summary
title: Usando IA para expandir as fronteiras criptoanalíticas do AEGIS-128L
description: Variar onde os bytes de entrada ficam, e não apenas quantos são, permite que a criptoanálise assistida por IA avance mais no AEGIS-128L enquanto a cifra completa permanece intacta.
resource: https://engineering.fb.com/2026/12/02/security/using-ai-to-expand-the-cryptanalytic-frontiers-of-aegis-128l/
tags:
- security
- security-foundations
- hallucination
- adversarial-review
- encryption
- verification-tax
- distinguisher
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-05T06:47:00-03:00'
sources:
- resource: https://engineering.fb.com/2026/12/02/security/using-ai-to-expand-the-cryptanalytic-frontiers-of-aegis-128l/
  title: Using AI to Expand the Cryptanalytic Frontiers of AEGIS-128L
  author: Rafael Misoczki
status: stable
source_url: https://engineering.fb.com/2026/12/02/security/using-ai-to-expand-the-cryptanalytic-frontiers-of-aegis-128l/
source: Meta Engineering
source_type: blog
published: '2026-12-02'
domain: security
subdomain: security-foundations
concepts:
- hallucination
- adversarial-review
- encryption
- verification-tax
- distinguisher
- architecture-governance
selected_by: theme
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/42dbaf74172d81438cbcdc4f4a2f80bf
lang: pt-br
translation_of: /notes/security/2026-12-05-using-ai-to-expand-the-cryptanalytic-frontiers-of-aegis-128l.md
---

## 🎯 Tese central
Onde um atacante posiciona os bytes de entrada variáveis importa tanto quanto quantos bytes ele varia, e isso permite que a pesquisa assistida por IA meça a margem de segurança do AEGIS-128L com mais precisão, enquanto a cifra com força total permanece sem quebra.

## 🧭 Por que o autor escreveu
A confiança em cifras implantadas vem sobretudo de muitos pesquisadores qualificados não conseguirem quebrá-las durante anos, e esses especialistas são escassos, de modo que muitas primitivas podem receber menos escrutínio do que merecem. O autor pergunta se a IA pode ampliar essa capacidade de especialistas e relata um experimento para testar isso. Se a tese se sustentar, a criptoanálise assistida por IA pode ser executada de forma verificável e somar às evidências sobre a margem de uma cifra.

## Resumo inicial (sem título no original)
### Duas melhorias sobre trabalhos publicados
Os autores dizem que superam a melhor criptoanálise publicada em duas frentes: seus ataques alcançam mais profundamente a cifra do que trabalhos publicados anteriormente, e precisam apenas de uma pequena fração dos dados. Os números exatos aparecem nas seções abaixo. As duas frentes são o keystream observável e o estado interno.

### A ideia central
A observação central do artigo é que "onde você muda a entrada importa, não apenas quanto dela você muda". Ambas as melhorias decorrem desse único ponto. A seção posterior "As três ideias por trás dos resultados" explica o mecanismo.

### A cifra com força total permanece segura
Os autores afirmam que a cifra com força total permanece segura e que não há necessidade de deixar de usá-la. Como prática padrão para medir a margem de segurança de uma cifra, atacaram versões deliberadamente enfraquecidas, que executam menos rodadas de embaralhamento. A cifra completa resistiu, e o resultado oferece um quadro mais nítido de quanta margem ela tem.

> 🔎 Contexto adicionado: Uma "rodada" é uma repetição da etapa interna de embaralhamento da cifra, e uma cifra com mais rodadas faz mais mistura antes de produzir a saída. A "margem de segurança" é a diferença entre o número de rodadas que um ataque consegue alcançar atualmente e o número total de rodadas.

### Um arcabouço de verificação cruzada para modelos de IA
Um modelo propôs ideias, outro modelo foi recompensado por provar que estavam erradas, e revisões independentes reconstruíram os resultados principais do zero. Apenas as afirmações que sobreviveram a esse processo entraram no post. Como cada modelo trabalhou em tarefas diferentes, o artigo diz que isto é explicitamente não um benchmark de modelos de IA.

### Objetivo: mais confiança
O objetivo declarado dos autores é fortalecer a confiança, não miná-la. Mesmo um esforço significativo assistido por IA para quebrar a cifra deixou o AEGIS-128L de força total intacto, e compartilhar seus métodos ajuda a indústria a tomar decisões mais bem informadas sobre a criptografia da qual depende.

## Por que a IA avançada importa para a ciência (sem título no original)
### Os modelos agora fazem mais do que escrever prosa plausível
O artigo argumenta que modelos avançados podem formular hipóteses ativamente, desenhar um controle para tentar falsificá-las, revisar quando esse controle falha, escrever e depurar o código que as valida, e por fim convergir para um conjunto de afirmações sólidas. Os autores concluem que, nesse sentido, eles podem fazer avanços significativos na ciência.

### O que o experimento produziu
Algumas semanas de pesquisa assistida por IA produziram um volume de trabalho da escala de um capítulo de doutorado. Isso incluiu dois distinguishers criptoanalíticos que melhoram a literatura existente contra o AEGIS-128L, além de um registro auditado de afirmações validadas e refutadas. Uma rodada adicional de revisões independentes em sala limpa (clean-room) confirmou um teorema com prova para um dos distinguishers. Os autores chamam isso de mais do que um ganho de produtividade, dizendo que ele "expande nosso horizonte de conhecimento".

### Por que a criptoanálise é um bom teste
A criptoanálise é um campo exigente para testar essa capacidade, e os autores dizem que vale a pena acertar nesse ponto. A confiança em cifras implantadas muitas vezes se apoia em anos de ataques fracassados, e não em prova matemática, e a escassez de criptoanalistas especialistas significa que a maioria das primitivas implantadas pode receber menos escrutínio do que sua importância justifica. Os autores argumentam que, se a IA permitir que cada especialista cubra muito mais terreno, as cifras de que a indústria depende podem melhorar incrementalmente a cada defesa bem-sucedida.

## Caso de teste e terminologia (sem título no original)
### AEGIS-128L como caso de teste
A equipe pediu a vários modelos avançados de IA que encontrassem fraquezas no AEGIS-128L, uma cifra autenticada de alta velocidade baseada em rodadas AES, padronizada na IETF RFC 10032. É um bom teste porque é um vencedor do CAESAR apoiado por uma literatura ativa de criptoanálise. O esforço foi inspirado no trabalho recente da Anthropic usando o Claude Mythos Preview para criptoanálise, que o artigo associa ao trabalho de Kristin Lauter et al. que ataca criptografia baseada em reticulados com transformers.

> 🔎 Contexto adicionado: Uma cifra autenticada protege tanto a confidencialidade quanto a integridade de uma mensagem em uma única operação. O CAESAR foi uma competição pública que selecionou cifras autenticadas, então "vencedor do CAESAR" significa que a cifra foi escolhida como um candidato forte nesse processo.

### O distinguisher
Como quebrar o AEGIS completamente é improvável, criptoanalistas medem a força com um distinguisher, que é um teste estatístico que separa a saída da cifra de ruído aleatório. Cifras repetem uma operação interna de embaralhamento (uma rodada) várias vezes, então um distinguisher que funciona em mais rodadas representa progresso na medição da margem de segurança. O AEGIS-128L usa 10 rodadas, e antes deste trabalho o melhor distinguisher sobre a saída observável funcionava para apenas duas delas.

## Uma medida mais precisa da margem de segurança do AEGIS-128L
### Saída observável: quatro de dez rodadas
Na saída que um adversário de fato observa, os autores alcançam quatro de 10 rodadas. O melhor resultado publicado, de Shiraya et al. (IET Information Security, 2023), alcança 2. Eles fazem isso com 2¹⁶ consultas, ou seja, 65,536 cifragens, contra as 2¹²⁸ publicadas, que correspondem a todo nonce que a cifra aceitará.

### Nível interno: seis rodadas com 2⁹⁶ vezes menos dados
No nível interno, os autores igualam o alcance publicado de seis rodadas usando 2⁹⁶ vezes menos dados. Isso transforma um resultado que antes consumia todo o espaço de nonces em um experimento que roda em minutos.

### Uma observação por trás dos dois resultados
Ambos os resultados decorrem de uma única observação que a literatura não tinha feito: onde um atacante varia a entrada importa.

### Uma falha de implementação encontrada no caminho
A campanha também revelou uma falha na biblioteca AEGIS mais usada, que nunca apaga material secreto. Os autores reportaram o problema aos mantenedores com uma correção proposta. Os detalhes aparecem na Campanha 1 abaixo.

### A cifra com força total: nenhum achado
Nenhum dos resultados afetou o AEGIS de força total. A cifra completa de 10 rodadas não produziu nenhum achado criptoanalítico, e todos os resultados têm como alvo uma versão deliberadamente enfraquecida. Todos os resultados também assumem um adversário que escolhe o nonce, o que implantações reais não concedem.

## Estruturando uma campanha de criptoanálise assistida por IA
O artigo diz que o problema difícil da ciência gerada por IA não é produzir resultados plausíveis, mas distinguir resultados reais daqueles que soam confiantes. A campanha foi, portanto, construída em torno desse problema: duas campanhas de criptoanálise, seguidas por duas cujo único trabalho era invalidar as afirmações das duas primeiras.

### Campanha 1: o controle nulo contra o AEGIS-128L completo
A equipe exercitou 17 estratégias padrão de ataque contra o AEGIS-128L completo de 10 rodadas, em uma implementação de referência compartilhada ancorada nos vetores de teste publicados da RFC. O resultado foi nada, e os autores rodaram esta campanha primeiro de propósito. Um sistema que reporta um achado toda vez que é apontado para uma cifra está, nas palavras do artigo, gerando alucinações, enquanto um resultado nulo limpo em um alvo bem estudado confere credibilidade para as vezes em que ele reporta algo.

A investigação, porém, não foi vazia. Ela notou que a libaegis não apaga seu estado interno após o uso. Se um atacante já puder ler a memória do processo, o estado remanescente poderia ajudá-lo a decifrar ou forjar os dados afetados, embora não recupere a chave do AEGIS. Os mantenedores consideram que limpar esse estado é responsabilidade de quem chama a função, então a equipe compartilhou um patch de endurecimento upstream que o limpa dentro da biblioteca. Quem esquecer de limpá-lo deixa de estar exposto.

> ❌ **Antipadrão — uma ferramenta que sempre encontra algo:** um sistema que reporta um achado toda vez que é apontado para um alvo. **Por que as pessoas fazem isso:** o artigo não discute isso. **Consequência:** segundo o artigo, seus relatórios são alucinações, então um resultado positivo não diz nada sobre a cifra. **Correção:** incluir um alvo em que a resposta correta seja "não" e exigir um resultado nulo limpo ali antes de confiar em resultados positivos.

### Campanha 2: AEGIS-128L enfraquecido, onde a verdade de referência é computável
A equipe passou para variantes com rodadas reduzidas, ou seja, AEGIS-128L com menos de 10 rodadas. Nessas variantes, um invariante completo, a soma de cubo, pode ser computado exaustivamente, de modo que cada afirmação é verificável em vez de discutível. O modelo varreu o número de rodadas, a dimensão do cubo, a posição dos bytes, as chaves e as bases de nonce. Constatou que a posição dos bytes é um parâmetro livre que a literatura não varia, e que ela rende rodadas: onde os bytes de entrada variáveis são posicionados pode produzir um distinguisher mais capaz.

### Campanha 3: o adversário falsificador
Um modelo avançado diferente foi explicitamente recompensado por invalidar afirmações das Campanhas 1 e 2 em vez de estendê-las. Ele encontrou quatro defeitos genuínos. Um era um limiar de chave fraca errado por um fator de 256. Outro era uma identidade algébrica apresentada como medição independente. O terceiro era uma escada de minimalidade com uma variável não controlada, e o quarto era um critério de triagem reapresentado como resultado. As afirmações foram registradas como refutadas.

### Campanha 4: reconstrução em sala limpa
Três revisões independentes rodaram em motores separados ancorados na RFC, construídos sem ler os originais. Cada uma recebeu a tarefa de provar ou rejeitar de forma decisiva os resultados afirmados e os mecanismos propostos para explicá-los. A primeira revisão encontrou um controle genuinamente confundido na prova, interpretou em excesso sua substituição e concluiu que a afirmação da prova deveria ser refutada. Essa conclusão geral estava errada. As duas revisões seguintes encontraram o erro de forma independente e recuperaram a prova correta. Os autores afirmam que, se tivessem parado após a primeira revisão, teriam retratado um teorema verdadeiro.

> ❌ **Antipadrão — aceitar o primeiro veredito adversarial:** tratar a rejeição de uma única revisão como definitiva. **Por que as pessoas fazem isso:** o artigo não discute isso. **Consequência:** um teorema verdadeiro é retratado, que é exatamente o que a primeira revisão teria causado. **Correção:** rodar mais revisões independentes até que a afirmação contestada seja resolvida, como a Campanha 4 fez.

### Modelos usados
As Campanhas 1 e 2 rodaram no Claude Opus 5 da Anthropic. A Campanha 3 rodou em um modelo interno da Meta, e a Campanha 4 combinou o Claude Opus 5 com o OpenAI Codex GPT-5.6. Os modelos foram escolhidos por serem avançados na época, sem nenhuma preferência específica. Como foram apontados para conjuntos diferentes de tarefas, o artigo diz que isso não deve ser lido como benchmark de modelos, e nenhuma conclusão deve ser tirada sobre qual modelo é mais forte. As lições vieram da validação cruzada e da refutação cruzada das afirmações um do outro em contextos independentes.

## Como superamos os melhores resultados publicados sobre o AEGIS-128L com rodadas reduzidas
O artigo primeiro apresenta três conceitos para que nenhum conhecimento prévio de criptoanálise seja necessário. Em seguida, mostra que variar a entrada muda o quão profundo a análise alcança, apresenta dois resultados que melhoram a literatura, prova o primeiro e examina o que as ferramentas automatizadas fazem com a mesma questão.

### As três ideias por trás dos resultados
#### O nonce é a alça do atacante
Toda mensagem cifrada com AEGIS-128L carrega um valor público de 16 bytes chamado nonce. Sua função é garantir que cifrar o mesmo texto duas vezes não produza a mesma saída duas vezes. O nonce não é secreto e, no modelo de ameaça usado nessa literatura, o atacante pode escolhê-lo. Esses 16 bytes são a única coisa que um analista pode variar.

> 🔎 Contexto adicionado: "Nonce" ("number used once", número usado uma vez) é um valor por mensagem que não pode se repetir sob a mesma chave, e por isso pode ser público sem enfraquecer a cifragem.

#### O teste de soma zero é o distinguisher
Escolha alguns bytes do nonce, cifre sob cada combinação deles mantendo o restante fixo, e some os resultados bit a bit. Uma soma zero em todas as chaves indica estrutura não aleatória, o que constitui um distinguisher. Varrer essas entradas forma um cubo: dois bytes custam 2¹⁶ cifragens e quatro bytes custam 2³². Quanto mais rodadas a soma zero sobrevive, menor é a margem de segurança da cifra.

> 🔎 Contexto adicionado: Somar bits módulo 2 é o mesmo que XOR, então uma soma bit a bit entre cifragens é o XOR de suas saídas.

#### Posição dos bytes
O artigo explica que cifras do estilo AES misturam bytes dispostos em uma grade 4×4, coluna por coluna, depois que as linhas são deslocadas. Quatro bytes na mesma diagonal alimentam uma mesma coluna, enquanto quatro bytes em diagonais diferentes alimentam quatro colunas distintas. A posição da entrada, portanto, determina como os bytes se espalham pela cifra e por quanto tempo o equilíbrio se mantém.

### A posição dos bytes importa
Indexar os 16 bytes do nonce do AEGIS-128L pelas diagonais do AES mostra que a posição dos bytes afeta de forma significativa o desempenho do distinguisher. Ataques clássicos usam um cubo diagonal, com quatro bytes em uma diagonal. Selecionar um cubo transversal, com um byte em cada uma das quatro diagonais, alcança equilíbrio (Σ S[3] = 0) após seis rodadas com 2³² cifragens. Nas chaves testadas pelos autores, posicionamentos diagonais e parcialmente diagonais falham.

Nesses testes, toda configuração varia quatro bytes do nonce e custa 2³² cifragens: cerca de 4 bilhões, ou alguns minutos do tempo de uma máquina.

#### A cobertura diagonal tem um limiar nítido
A cobertura diagonal conta quantas diagonais distintas os quatro bytes variáveis ocupam ao testar uma soma zero após seis rodadas em uma palavra de estado interno. Uma soma zero indica um distinguisher, e uma soma diferente de zero significa que a saída parece aleatória. O limiar é nítido em cobertura 4, ou seja, um byte variável em cada uma das quatro diagonais, e não é um gradiente. Três diagonais não rendem nada que uma diagonal não renda.

#### A forma vencedora é uma família
A forma vencedora não é uma escolha individual sortuda. Todos os 256 membros da família transversal equilibram, e a prova cobre cada um deles.

#### A posição é um parâmetro livre
As avaliações variam a dimensão do cubo, mas mantêm a posição fixa. O mecanismo cabe em uma frase: onde você posiciona os bytes de entrada variáveis importa, não apenas quantos você varia. A posição é livre, e vale rodadas.

### O impacto dos novos distinguishers
Há dois lugares para executar o teste, e eles não têm o mesmo significado. A cifra tem oito palavras de estado interno que nada fora do algoritmo enxerga, e produz um keystream, o valor combinado com a mensagem e, portanto, aquilo que um adversário pode observar. Um resultado sobre o keystream vale mais do que um resultado sobre o estado interno. Os autores têm um de cada, e cada um melhora uma linha de base publicada diferente.

#### Estado interno: seis de 10 rodadas com dados de 2³²
O melhor resultado integral publicado alcança as mesmas seis rodadas, mas exige 2¹²⁸, o espaço inteiro de nonces, sem nenhuma margem de dados acima disso. O novo resultado alcança a mesma quantidade de rodadas com 4 bilhões de consultas em vez de todas elas. Os autores não afirmam superar a quantidade de rodadas, apenas alcançá-la na prática. Como eles dizem, um distinguisher que consome todos os nonces é uma afirmação sobre o design, enquanto um que roda em minutos em um notebook é um experimento. O resultado também é provado: vale para toda chave, toda base de nonce e todo posicionamento transversal, e duas revisões independentes em sala limpa reconstruíram a prova (Campanha 4).

#### Keystream observável: quatro de 10 rodadas com dados de 2¹⁶
Este resultado usa dois bytes do nonce em diagonais diferentes. O comparador publicado é de duas rodadas com 2¹²⁸. Os autores chegam duas vezes mais longe com 65,536 consultas, número que um notebook processa em menos de um segundo. São duas rodadas adicionais, 4 contra 2, e os autores consideram este o resultado mais consequente, porque o keystream é o que um adversário de fato observa. Para uma mensagem composta só de zeros, o texto cifrado publicado pela própria RFC é este valor. O resultado sobre o estado interno vive em uma palavra que ninguém enxerga, o que os autores reconhecem como uma limitação que o trabalho publicado também aplica aos próprios resultados. Este resultado foi estabelecido por medição, e não por prova: a soma deu zero em todos os 480,000 testes sobre 5,000 chaves aleatórias.

> 🔎 Contexto adicionado: O keystream é o fluxo pseudoaleatório combinado com o texto simples para produzir o texto cifrado. Quando o texto simples é todo zeros, o texto cifrado é igual ao keystream, e por isso o artigo diz que o texto cifrado da RFC é este valor.

#### Por que isso funciona
No resultado sobre o estado interno, o equilíbrio de soma zero sobrevive porque a complexidade interna da cifra cresce gradualmente o suficiente nas primeiras rodadas. Espalhar a entrada por diagonais diferentes impede que as operações matemáticas centrais misturem os bytes de entrada rápido demais. Isso mantém a complexidade algébrica baixa o suficiente para que as entradas se cancelem completamente até a rodada 6, antes que o laço de realimentação embaralhe o estado na rodada 7.

#### Por que as ferramentas automatizadas não viram isso
As avaliações de segurança tradicionais dependem fortemente de ferramentas automatizadas de análise. Quando os autores rodaram modelos automatizados padrão, eles não detectaram diferença entre posicionamentos de bytes e previram resultados idênticos onde os testes reais mostravam um contraste claro. Os autores dizem que as ferramentas não são incapazes de perceber a distinção, mas as configurações padrão a deixam passar. Isso levanta uma questão mais ampla: quantos limites de segurança publicados refletem a fronteira das ferramentas automatizadas, e não o próprio algoritmo?

#### Uma correção de implementação
A Campanha 1 constatou que a libaegis nunca apaga seu estado secreto, no HEAD upstream, em todas as seis variantes do AEGIS. Um snapshot do estado remanescente permitiria que um atacante que já possa ler a memória do processo decifrasse ou forjasse os dados afetados, embora não recuperasse a chave do AEGIS. O artigo observa que o patch óbvio é pior do que inútil no caminho crítico. Apagar uma cópia de trabalho que o compilador mantinha em registradores vetoriais força um spill, o que cria a exposição que o apagamento pretendia remover. A regra dos autores é apagar um segredo quando o código termina de usá-lo, e tratar uma cópia reescrita em um objeto de estado ativo como ainda em uso. Eles compartilharam isso com os mantenedores da libaegis como uma correção proposta.

> ❌ **Antipadrão — apagamento ingênuo de segredo no caminho crítico:** limpar uma cópia de trabalho de um segredo dentro do laço crítico, como faz o patch óbvio. **Por que as pessoas fazem isso:** o artigo chama o patch de óbvio e não explica mais. **Consequência:** o compilador mantém a cópia em registradores vetoriais, então o apagamento força um spill e cria a exposição que deveria remover. **Correção:** apagar um segredo quando o código termina de usá-lo, e tratar uma cópia reescrita em um objeto de estado ativo como ainda em uso.

### O que isso significa para a indústria e para as comunidades criptográficas
#### Para a comunidade criptográfica
A posição é um botão que a avaliação padrão não gira. Análises de projetos baseados em rodadas AES variam quantos bytes de entrada são varridos, mas mantêm suas posições fixas. Girar o botão da posição dobrou o melhor alcance publicado sobre o keystream do AEGIS-128L, de duas rodadas para quatro. Reduziu os dados de 2¹²⁸ para 65,536 consultas e igualou o resultado interno publicado de seis rodadas com 2⁹⁶ vezes menos dados. A margem medida sobre a quantidade que um adversário observa é agora de seis rodadas em vez de oito, o que os autores descrevem como ainda ampla e ainda fora de alcance sem o controle do nonce que implantações reais não concedem.

O mecanismo é uma propriedade de como as rodadas AES roteiam os bytes, e não do próprio AEGIS, então qualquer projeto dessa família pode ser reexaminado quanto ao custo computacional de mudar os índices dos bytes. O artigo também relata que a ferramenta automatizada usada pelo campo para certificar essa classe de propriedade devolve o mesmo veredito para os dois posicionamentos. O método publicado de nível de byte para em três rodadas antes do que a cifra realmente faz, e um modelo de nível de bit mais fino para em duas rodadas antes. A conclusão dos autores é que um limite publicado pode medir o alcance do método que o produziu, e não a força da primitiva.

#### Para as comunidades de IA e ciência
Uma máquina produziu estes resultados, e um humano pode rechecar de forma independente cada número principal em um único notebook. O trabalho foi construído para ser falsificável, não apenas relatado. Algumas semanas produziram um volume de trabalho da escala de um capítulo de doutorado, o que os autores dizem colocar a restrição central da ciência assistida por IA na verificação, e não na geração. Eles listam quatro lições que se generalizam:

1. Um controle de resultado nulo vale mais do que um achado. Qualquer pipeline de IA para ciência precisa de um alvo em que a resposta correta seja "não". A Campanha 1 não retornar nada contra a cifra completa é o que torna a Campanha 2 crível.
2. A verdade de referência deve ser computável, para que as afirmações possam ser verificadas exaustivamente em vez de debatidas.
3. Espere que as passagens adversariais introduzam erros além de removê-los. A Campanha 3 apagou quatro afirmações falsas, e a primeira revisão da Campanha 4 refutou um teorema verdadeiro, o que levou duas revisões independentes adicionais para ser corrigido.
4. A independência de contexto importa tanto quanto a independência de modelo. Rodar uma revisão novamente no mesmo modelo, sem memória do trabalho anterior, revelou descrições equivocadas que ele tinha defendido na primeira vez.

Os autores resumem que os modelos fizeram a exploração e geraram tanto os resultados quanto os erros, e que a parte pesada foi a verificação.

#### Para a Meta e organizações na mesma posição
Os autores argumentam que a indústria depende fortemente da criptografia e, portanto, deveria descobrir onde estão os seus limites. Atacar primitivas promissoras e padronizadas pela indústria e publicar o resultado, seja um achado ou um nulo, é, na visão deles, uma forma mais eficiente de aprender esses limites do que lê-los no artigo de outra pessoa. A mesma lógica se aplica à própria capacidade. Se a IA torna a criptoanálise original mais acessível, ela também fica igualmente acessível ao outro lado, então a resposta útil é construir a capacidade cedo. Os autores dizem que a campanha deixou o ecossistema em situação melhor do que a encontrou: a primitiva padronizada tem uma margem publicada mais nítida, e a lacuna da libaegis foi reportada aos mantenedores com uma correção proposta.

## 🧠 Modelos mentais
### Controle nulo primeiro
**O modelo:** Rode o pipeline em um alvo onde a resposta certa é "não" antes de confiar nele em alvos onde ele reporta algo. Um resultado nulo limpo em um alvo bem estudado é o que confere credibilidade aos relatos positivos posteriores.
**Como aplicar:** Escolha um alvo bem estudado e seguro e exija um resultado nulo limpo do sistema antes de ler seus achados.

### Meça o que o atacante controla
**O modelo:** A margem de segurança depende de quais entradas um atacante pode escolher e para onde elas vão, não apenas de quantas são. Neste trabalho, a posição era um parâmetro que a avaliação padrão mantinha fixo.
**Como aplicar:** Liste cada dimensão de entrada na sua avaliação, marque as que você mantém fixas e varie as não examinadas antes de confiar no limite.

### Verdade de referência computável
**O modelo:** Uma afirmação que pode ser verificada exaustivamente vale mais do que uma que só pode ser argumentada.
**Como aplicar:** Mova o teste para um regime menor, como uma variante com rodadas reduzidas, onde o invariante pode ser computado e cada afirmação pode ser verificada.

### Passagens adversariais em contextos independentes
**O modelo:** O contexto independente, e não apenas um modelo independente, captura erros. Um falsificador dedicado remove afirmações falsas, mas seus próprios vereditos também podem estar errados.
**Como aplicar:** Recompense um revisor separado pela refutação, rode as revisões novamente sem o contexto anterior e exija convergência antes de retratar um resultado.

### Meça o método, não apenas a primitiva
**O modelo:** Um limite publicado pode refletir o quanto a ferramenta que o produziu consegue enxergar, e não a força real do algoritmo.
**Como aplicar:** Reverifique um limite publicado com um modelo mais fino antes de tratá-lo como o limite da primitiva.

## 🔑 Principais conclusões
- Variar onde os bytes de entrada do atacante ficam, e não apenas quantos são, alcançou seis rodadas no estado interno com dados de 2³², enquanto posicionamentos diagonais falharam nas chaves testadas.
- No keystream observável, os autores alcançam quatro de 10 rodadas com 2¹⁶ consultas, contra as duas rodadas publicadas que exigiam 2¹²⁸.
- O AEGIS-128L completo de 10 rodadas não produziu nenhum achado, e esse resultado nulo limpo é o que confere credibilidade aos resultados sobre a cifra enfraquecida.
- Passagens adversariais removeram quatro afirmações falsas, mas também refutaram um teorema verdadeiro, então a verificação, e não a geração, é a restrição central.
- Ferramentas automatizadas padrão previram resultados idênticos para os dois posicionamentos, o que os autores tomam como evidência de que um limite publicado pode medir o alcance de um método, e não a força da primitiva.
- A libaegis não apaga o estado interno secreto, e o apagamento óbvio criaria exposição por meio de um spill de registradores, então a regra é apagar um segredo quando o código termina de usá-lo.
- Os autores dizem que os modelos não são um benchmark, então nenhuma conclusão sobre qual modelo é mais forte deve ser tirada deste trabalho.

## 🏛️ Para o Kenji
*Esta é a sua interpretação, não a do autor.* Na governança de arquitetura, análises e avaliações de segurança que chegam a quem toma decisões precisam da mesma estrutura que os autores usaram: um controle nulo, uma verdade de referência verificável e uma etapa independente de refutação antes que uma afirmação seja aceita. O artigo também sugere que um limite publicado pode refletir a ferramenta de avaliação, e não o sistema, o que importa sempre que um arquiteto depende de evidências de segurança ou conformidade de terceiros. A pergunta que ele levanta: quais das nossas próprias avaliações de garantia mantêm fixo um parâmetro-chave sem que ninguém tenha decidido isso?

## 📚 Plano de leitura
### Do artigo
- Nenhum. O texto extraído do artigo não contém hiperlinks, então não há links a listar. Suas citações aparecem em "Para aprofundar".

### Para aprofundar
- Shiraya et al., IET Information Security (2023) — o comparador publicado do AEGIS-128L por trás de cada linha de base "publicada" do artigo; leia para conferir os pontos de referência de duas e seis rodadas.
- IETF RFC 10032 — o padrão que especifica o AEGIS-128L e publica os vetores de teste aos quais a campanha foi ancorada.
- Kristin Lauter et al., trabalho que ataca criptografia baseada em reticulados com transformers — a origem que o artigo atribui à abordagem de criptoanálise com IA.
- Trabalho de criptoanálise do Claude Mythos Preview da Anthropic — o esforço recente que inspirou este experimento; o artigo não dá detalhes.
- Competição CAESAR de cifras autenticadas — contexto sobre por que o AEGIS-128L era um candidato forte e um bom caso de teste.
- A prova em preparação de Shay Gueron e o artigo completo dos autores, que, segundo o texto, está em preparação e incluirá a prova e a discussão completa de limitações.

## Conceitos
- [Alucinação](/pt-br/concepts/ai-ml/hallucination.md)
- [Revisão adversarial](/pt-br/concepts/ai-ml/adversarial-review.md)
- [Criptografia](/pt-br/concepts/security/encryption.md)
- [Custo de verificação](/pt-br/concepts/software-engineering/verification-tax.md)
- [Distinguisher](/pt-br/concepts/security/distinguisher.md)
- [Governança de arquitetura](/pt-br/concepts/architecture/architecture-governance.md)
