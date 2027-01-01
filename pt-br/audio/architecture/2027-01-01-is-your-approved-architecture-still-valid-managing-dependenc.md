---
type: Narration
title: Sua arquitetura aprovada ainda é válida? Gerenciando dependências além da revisão de arquitetura
description: Episódio de áudio (cerca de 7 minutos) sobre a nota "Is Your Approved Architecture Still Valid? Managing Dependencies
  Beyond the Architecture Review".
narrates: /notes/architecture/2027-01-01-is-your-approved-architecture-still-valid-managing-dependenc.md
lang: pt-br
order: 1
est_minutes: 7
style: dialogue
notion_url: https://app.notion.com/p/448baf74172d819097ecff1afcad45d0
translation_of: /audio/architecture/2027-01-01-is-your-approved-architecture-still-valid-managing-dependenc.md
---

A: {Upbeat, curious, leaning in} O episódio de hoje vem da Architecture & Governance Magazine, escrito por Navid Esfahani. O título é "Is Your Approved Architecture Still Valid? Managing Dependencies Beyond the Architecture Review." <short pause> Por que quem trabalha com arquitetura deveria se importar? Porque uma aprovação pode parecer concluída muito depois de deixar de ser verdadeira.

B: {Calm, confident, a little wry} O artigo começa numa sexta de manhã. Alguém quer desativar a versão um de uma API de pagamentos compartilhada, quatro dias antes do previsto. A última aplicação já migrou, e o gateway mostra zero chamadas pra ela. <chuckles> Parece seguro, né?

A: {Skeptical, half smiling} Zero chamadas parece prova. <short pause> Mas o texto diz que não.

B: {Calm, confident explanation with natural pauses} A grande ideia é esta: uma aprovação de arquitetura cobre a migração, não a desativação. A versão antiga precisa continuar no ar até que toda aplicação dependente, todo caminho de recuperação aprovado e todo pagamento em andamento estejam confirmados como livres dela. |Uhum.|

A: {Checking, restating} Então aprovação quer dizer que a gente pode migrar, não que pode desligar. É essa a versão em uma frase?

B: {Brief, agreeing} É. Exatamente isso.

A: {Curious, leaning forward} Ok, primeira ideia. Por que zero chamadas não basta?

B: {Calm, explanatory} Porque o gateway só conta a release que está rodando agora. Um API gateway recebe chamadas das aplicações e as encaminha, então os logs mostram qual versão cada cliente usou. Mas um rollback restaura a release anterior, e essa release ainda chama a versão um. |Isso.| A contagem fica em silêncio sobre esse caminho.

A: {Surprised, half laughing} Então a rede de segurança é invisível no painel.

B: {Calm} Exato. O artigo chama isso de desativar só com base no tráfego, e é a armadilha a evitar. Pra corrigir, verifique primeiro o design aprovado, os logs do gateway e a configuração de rollback.

A: {Thoughtful, slowing down} Um desvio rápido, porém. Por que um desligamento antecipado importa pro comitê?

B: {Calm, confident} O comitê aprovou a migração entendendo que o time podia reverter. É isso que opções de arquitetura significam: ver a arquitetura como a compra do direito, mas não da obrigação, de mudar de rumo depois, a um custo conhecido. <short pause> Desligar a versão um na sexta remove a opção da qual a aprovação dependia.

A: {Interested, sharp} De quais datas depende a reversão? São duas que são fáceis de confundir.

B: {Calm, explanatory} A janela de rollback fecha às nove da manhã de segunda-feira, quando a operação ainda pode começar a reverter. O compromisso de suporte vai até o meio-dia de terça, quando o time da API prometeu que a versão um continuaria no ar. Desativar na sexta mata as duas antes que qualquer uma seja alcançada.

A: {Curious, leaning in} Como você confirma qual versão uma aplicação realmente usa?

B: {Calm, explanatory} Não confie em uma única fonte. Um nome de serviço pode esconder uma divergência, já que um time pode ter construído contra uma versão anterior. Então confira o identificador da API e a versão em todos os designs. <short pause> Depois, coloque lado a lado três evidências. O design aprovado mostra o que foi combinado. Os logs do gateway mostram o que foi chamado na quinta. A configuração de rollback mostra o que poderia ser chamado no sábado. |Uhum.|

A: {Eager, counting on fingers} Três fontes, e qualquer divergência é uma questão em aberto.

B: {Calm} Isso. Enquanto elas não baterem, o consumidor não está confirmado.

A: {Skeptical, leaning in} Como um ensaio testa um rollback?

B: {Calm, explanatory} O teste inicia um pagamento na release nova. Essa release salva uma referência única antes de enviar a instrução. O hub aceita o pagamento pela versão dois, mas a resposta é cortada e a aplicação dá timeout. <short pause> Agora o time restaura a release antiga e mantém os registros de pagamento.

A: {Surprised, half laughing} Por que não restaurar o snapshot do banco de ontem? Fica mais limpo.

B: {Calm} Porque a execução pode reportar sucesso enquanto o pagamento que falhou some dos registros da aplicação. Então restaure só a release e confira os timestamps dos dados de teste.

A: {Curious} E aí a release restaurada precisa encontrar esse pagamento.

B: {Calm, explanatory} Isso, pela referência que ela salvou. Se a consulta de status da versão antiga aceitar essa referência, a aplicação resolve o resultado sem adivinhar. O artigo lista o que cada time deve mostrar. O time da aplicação consegue ler a referência original e pedir o status pela versão um. O time do hub mostra uma instrução aceita para essa referência. A operação de pagamentos acompanha a aplicação bloqueando as retentativas automáticas enquanto o status é desconhecido, e uma pessoa da operação recebe o caso.

A: {Thoughtful, slowing down} E se a referência do hub nunca chegou?

B: {Calm, explanatory} Então a aplicação segura só a referência dela, e não consegue achar o pagamento, mesmo com as duas versões saudáveis. |Ah.| A alternativa é a reconciliação. <short pause> Um desvio rápido: reconciliação é casar registros mantidos por dois sistemas pra fechar uma transação cujo resultado é desconhecido. Uma pessoa da operação compara a referência da aplicação com o registro do hub.

A: {Dry, half smiling} Trabalho manual. E quantos casos isso pode dar?

B: {Calm} Essa é uma questão de capacidade. Os casos abertos precisam caber dentro do tempo de recuperação combinado. Se não couberem, a decisão de recuperação é reaberta imediatamente.

A: {Upbeat, thinking aloud} Então onde isso aparece num sistema que a gente projeta?

B: {Calm, explanatory} No pedido de desativação. Quem agenda o desligamento pode nunca ter participado da revisão de arquitetura, então as condições precisam estar escritas no próprio pedido. |É.| Um desvio rápido: governança de arquitetura é a prática de revisão que decide quais decisões recebem escrutínio e como as exceções são tratadas. As condições da aprovação fazem parte dessa governança, então elas precisam acompanhar o pedido.

A: {Thoughtful, agreeing} Senão o direito de reversão simplesmente desaparece em silêncio.

B: {Calm, explanatory} Exato. E o erro que as pessoas mais cometem é ler o prazo de segunda como data final. Nove da manhã de segunda só define quando um rollback pode começar. A release anterior ainda pode estar atendendo clientes na terça.

A: {Dry, half smiling} Então segunda é o começo, não o fim. Entendi.

B: {Calm} Isso, e a correção tem um custo. A desativação espera a confirmação de todos os responsáveis, e o time pode precisar de uma extensão antes que o compromisso de terça expire.

A: {Skeptical} Parece lento. <short pause> Vale a pena?

B: {Confident} Vale. A confirmação dos responsáveis é o que mantém a opção de reversão do comitê real.

A: {Warm, slowing down} <long pause> Resumo rápido. Uma aprovação cobre a migração, não a desativação. Zero chamadas não provam que nada ainda precisa da versão antiga, e cada data de um plano controla algo diferente. Então desative só quando todos os responsáveis confirmarem, com o design, as evidências e o ensaio anexados ao pedido.

B: {Calm, reflective} Boa pra refletir.

A: {Curious, gently} Duas perguntas pra pensar no seu trajeto, Kenji. Primeira: quais duas datas de um plano são fáceis de juntar, e o que cada uma controla? Segunda: antes de desligar uma API compartilhada, quais três fontes de evidência devem concordar?
