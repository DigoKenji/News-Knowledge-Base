---
type: Narration
title: Especialistas defendem que arquitetos empresariais priorizem a agilidade criptográfica
description: Episódio em áudio (cerca de 8 minutos) sobre a nota "Experts Make Argument for Enterprise Architects to Prioritize Cryptographic Agility".
narrates: /notes/architecture/2026-12-19-experts-make-argument-for-enterprise-architects-to-prioritiz.md
lang: pt-br
order: 1
est_minutes: 8
style: dialogue
translation_of: /audio/architecture/2026-12-19-experts-make-argument-for-enterprise-architects-to-prioritiz.md
notion_url: https://app.notion.com/p/43bbaf74172d81b7b9d0dd58efeffc41
---
A: {Upbeat, curious, leaning in} Bora falar de criptografia, e por que um arquiteto empresarial deveria se importar com isso agora mesmo. Este episódio é baseado num artigo da revista Architecture and Governance Magazine, escrito por Holt Hackney e publicado em 15 de dezembro.

B: {Calm, confident, slight smile} O argumento é mais surpreendente do que parece. O texto diz que arquitetos deveriam priorizar a agilidade criptográfica, que significa construir sistemas de forma que a criptografia possa ser trocada depois.

A: {Curious, half-smiling} Trocada? <short pause> Não é o objetivo escolher a criptografia mais forte e pronto?

B: {Patient} O algoritmo mais forte hoje pode não continuar sendo o mais forte amanhã. Então o objetivo real é quão fácil você consegue mudar isso.

A: {Intrigued, leaning forward} Por que a urgência agora? A computação quântica finalmente chegou?

B: {Calm, explanatory} O artigo não afirma isso. Ele diz que a Agência de Segurança Nacional dos EUA (NSA) está pressionando por uma migração mais rápida para a criptografia pós-quântica, e pesquisadores da Monash University acrescentam que os avanços em inteligência artificial e computação quântica tornam a modernização da cibersegurança mais urgente.

A: {Thoughtful} Então a grande ideia é projetar para substituição, em vez de planejar uma grande atualização de uma vez só?

B: {Calm, confident, natural pauses} Exato. Agilidade criptográfica é a capacidade de trocar algoritmos de criptografia e outros mecanismos criptográficos sem redesenhar fundamentalmente os sistemas que os usam. <short pause> É uma propriedade da arquitetura, não de um algoritmo específico. Um sistema assim consegue trocar um criptossistema por outro |É.| quando aparece uma fragilidade ou chega um padrão novo.

A: {Amused} Então é tipo trocar a lâmpada sem mexer na fiação da casa.

B: {Relaxed} Mais ou menos. Sem isso, cada mudança exige uma reconstrução.

A: {Curious} Me explica a primeira ideia principal. Por que a IA muda o cenário?

B: {Calm, explanatory} Um desvio rápido: a criptografia embaralha dados legíveis com um algoritmo e uma chave, e a descriptografia desfaz isso. Criptoanálise é o estudo de quebrar ou enfraquecer a criptografia. Muhammed Esgin, da Monash University, diz que a IA está acelerando essa pesquisa. A conclusão dele é que as organizações talvez precisem trocar os criptossistemas com rapidez no futuro, e por isso a agilidade importa agora.

A: {Skeptical, half-laughing} Como a IA se conecta com a matemática?

B: {Patient} Ron Steinfeld, também da Monash University, aponta para o raciocínio matemático cada vez melhor dos modelos de IA, o que torna avanços na criptoanálise mais prováveis. Ele recomenda adotar os padrões de criptografia pós-quântica recomendados pelo Instituto Nacional de Padrões e Tecnologia dos EUA, o NIST, mas deixando espaço para mudanças futuras.

A: {Thoughtful} Então adotar os padrões novos, mas também construir para poder trocá-los?

B: {Calm} Isso. Um desvio rápido: criptografia pós-quântica é a criptografia projetada para resistir a ataques de computadores quânticos suficientemente capazes. O texto diz que isso vai além da segurança, chegando às dependências de aplicações, à infraestrutura, às aquisições e à manutenibilidade de longo prazo. |Uhum.|

A: {Concerned, quieter} Agora o risco do legado. Quais sistemas estão expostos?

B: {Serious, calm} Amin Sakzad, professor associado na Monash University, diz que os mecanismos de chave pública convencionais, incluindo a criptografia RSA, são vulneráveis a computadores quânticos suficientemente avançados. <short pause> Um desvio rápido: a criptografia de chave pública usa uma chave pública e uma chave privada para proteger dados e estabelecer confiança. |Ah.| Como isso sustenta grande parte da comunicação segura de hoje, uma única quebra atinge muitos sistemas ao mesmo tempo.

A: {Alarmed, half-laughing} Então são muitos sistemas para consertar.

A: {Wary} Mas isso não significa que a ameaça ainda está no futuro?

B: {Calm} Não totalmente. "Harvest now, decrypt later" é um ataque em que dados criptografados sensíveis são coletados hoje, na expectativa de que avanços futuros os tornem legíveis. Então o risco existe antes de qualquer computador quântico. Dados de longa duração são os mais expostos.

A: {Curious} O artigo também menciona autenticação. Isso é um problema separado?

B: {Explaining} Está relacionado. Pois é. Um desvio rápido: autenticação prova uma alegação de identidade, enquanto autorização decide o que essa identidade pode acessar. Esgin observa que a autenticação também valida softwares instalados em dispositivos, então uma fragilidade afeta quem e o que pode ser confiável.

A: {Concerned, leaning in} Onde isso pega mais forte?

B: {Calm} Onde a criptografia está embutida no hardware ou muito amarrada a aplicações legadas. Sakzad alerta que comprar hardware sem proteção resistente a computação quântica pode criar vulnerabilidades de longo prazo e, eventualmente, uma substituição cara.

A: {Curious, unhurried} O artigo também tem um cronograma, né? Existe um prazo?

B: {Calm, factual} A Australian Signals Directorate recomenda um plano de transição até o fim de 2026, e o abandono da criptografia de chave pública tradicional até o fim de 2030. <short pause> Já o Esgin é cuidadoso. Nenhuma informação pública sugere uma ameaça imediata, mas uma transição completa pode levar anos.

A: {Thoughtful} Então planejar agora, em vez de esperar uma emergência?

B: {Calm, confident} Isso. Incorpore a modernização criptográfica na governança, nos investimentos e nos roadmaps antes que a urgência force a mudança. Abordagens híbridas, que combinam mecanismos baseados em premissas matemáticas diferentes, podem ajudar onde a substituição rápida é impraticável. O artigo as apresenta como uma opção, não como um requisito.

A: {Quietly intrigued} E a última ideia, a parte da mudança contínua?

B: {Explaining} Migrar para a criptografia pós-quântica não deveria ser uma modernização única. Novos padrões e pesquisas impulsionadas por IA vão continuar chegando, então as organizações podem enfrentar mais transições. O objetivo é reduzir o custo e o risco de substituir a criptografia, não apenas adotar uma criptografia mais forte.

A: {Practical, focused} Então onde isso aparece num sistema que um arquiteto projeta?

B: {Calm} Comece com um inventário das dependências criptográficas entre aplicações, infraestrutura e serviços de terceiros. <short pause> Depois verifique se os sistemas legados aceitam algoritmos alternativos, e se a infraestrutura tem capacidade de processamento, memória e espaço para padrões futuros. As aquisições também devem exigir recursos resistentes à computação quântica.

A: {Serious, slower} O que as pessoas devem evitar?

B: {Direct} Três erros aparecem com frequência. Primeiro, tratar isso como um projeto de segurança que pertence só à equipe de segurança. Dependências ocultas tornam a migração cara e tardia.

A: {Wincing, half-laughing} Ai. E o segundo?

B: {Calm} Esperar uma ameaça clara para começar a planejar. A ameaça não é imediata, mas uma migração que pode levar anos acaba acontecendo sob pressão.

A: {Nodding} E o terceiro, a ideia de que está acabado quando a migração termina?

B: {Confident} Isso. Tratar a migração como o fim do trabalho faz com que o próximo padrão ou a próxima quebra force outra transição cara. Trate a substituibilidade como uma propriedade contínua, financiada e revisada. |É.|

A: {Warm, reflective} <long pause> O artigo defende que a agilidade criptográfica, ou seja, substituir a criptografia sem redesenhar os sistemas dependentes, deve ser prioridade para arquitetos empresariais. A IA está acelerando a pesquisa sobre fragilidades, e a criptografia em sistemas legados e embarcados são os casos mais difíceis. Então a migração pós-quântica é um trabalho contínuo, em toda a empresa, e não um projeto pontual.

A: {Encouraging, slower} Kenji, duas perguntas para pensar, sem respostas. Qual é a diferença entre agilidade criptográfica e simplesmente adotar o padrão mais novo? E por que "harvest now, decrypt later" significa que o risco existe antes de qualquer computador quântico?
