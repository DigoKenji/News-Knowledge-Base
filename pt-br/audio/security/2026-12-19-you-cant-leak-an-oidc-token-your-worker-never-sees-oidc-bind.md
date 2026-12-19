---
type: Narration
title: 'Você não consegue vazar um token OIDC que seu Worker nunca vê: bindings OIDC para Workers'
description: 'Episódio de áudio (cerca de 7 minutos) sobre a nota "You can''t leak an OIDC token your Worker never sees: OIDC bindings for Workers".'
narrates: /notes/security/2026-12-19-you-cant-leak-an-oidc-token-your-worker-never-sees-oidc-bind.md
lang: pt-br
order: 3
est_minutes: 7
style: dialogue
translation_of: /audio/security/2026-12-19-you-cant-leak-an-oidc-token-your-worker-never-sees-oidc-bind.md
notion_url: https://app.notion.com/p/43bbaf74172d81958790c773db4f4581
---
A: {Upbeat, curious, leaning in} O papo de hoje é um post da Cloudflare, "You can't leak an OIDC token your Worker never sees", de 16 de dezembro. <short pause> Por que um arquiteto deveria se importar?

B: {Calm, confident} A maioria de nós ainda entrega pro código segredos de longa duração: chaves de API, tokens de provedores. O post defende que uma aplicação pode chamar uma nuvem ou um provedor de IA externo sem nunca ter um desses segredos na mão.

A: {Skeptical, half laughing} Sem nunca ter? Como que isso funciona?

B: {Calm, explanatory} Um desvio rápido. Serverless quer dizer que você faz deploy de funções pequenas, a plataforma roda e escala elas, e você paga só pelo que roda. Os Workers da Cloudflare são um exemplo, e o truque é o que o post chama de binding.

A: {Curious} Me dá a grande ideia primeiro.

B: {Calm, measured} A tese: um Worker pode se autenticar em nuvens externas e provedores de IA de tal forma que nem o token de identidade nem a credencial do provedor entram na memória da aplicação. Tira o segredo do código, |Isso.| e o código não tem como vazar.

A: {Thoughtful} Então o teste é: o código consegue vazar o que nunca teve?

B: {Confident} Exato. Pensa num binding como uma alça que o runtime dá pro Worker. O código chama através dela, e a credencial fica com a plataforma. O post chama isso de capability binding.

A: {Curious} Então os bindings já cobrem storage e bancos de dados?

B: {Calm} Pros serviços da própria Cloudflare, sim. A lacuna era a borda da plataforma. No momento em que um Worker chamava uma nuvem externa ou um provedor de inferência, ou seja, uma empresa que atende chamadas de modelos de IA, a credencial voltava pro código.

A: {Concerned, leaning in} E a solução de contorno mais usada?

B: {Calm} Os times costumam usar um proxy de saída que injeta credencial, um servidor entre a carga de trabalho e a internet que adiciona a chave nas requisições de saída. <short pause> Melhor, mas a maioria ainda guarda chaves de longa duração. A fronteira muda de lugar; ela não some.

A: {Thoughtful} E a alternativa cloud-native é o OIDC, do título.

B: {Calm, explanatory} OpenID Connect é uma camada de identidade por cima do OAuth 2.0, o framework para tokens de acesso de vida limitada. A plataforma assina um token de curta duração dizendo quem é a carga de trabalho, e o provedor troca isso por uma credencial temporária. <short pause> Sem segredo guardado. Mas o post diz que dois segredos ainda ficam na memória.

A: {Skeptical} Dois? Quais?

B: {Calm} O token assinado pelo provedor de identidade, |Hum.| e a credencial temporária que o provedor devolve. Os dois são de curta duração, mas são sensíveis enquanto vivem.

A: {Half laughing} Curta duração parece um problema pequeno.

B: {Dry} Até alguma coisa logar. O post lista três caminhos de vazamento: log acidental, replay por redirect e exfiltração por supply chain ou prompt injection.

A: {Concerned} Explica essa última. <short pause>

B: {Calm} Ataques de supply chain atingem como o software é construído e distribuído: um pacote comprometido chega a todo time que o instala. Prompt injection indireto planta instruções em dados que um modelo lê depois, e o modelo não consegue distinguir de forma confiável essas instruções das do desenvolvedor. Nos dois casos, uma credencial na memória já basta pra ser mandada pra fora.

A: {Thoughtful} Então tira o segredo da aplicação.

B: {Confident} É esse o desenho. O binding, federated_credentials, dá ao Worker uma chamada de fetch. O Worker passa uma URL simples, |Uhum.| e o runtime assina e envia.

A: {Curious, leaning forward} Mostra.

B: {Calm} A config declara um binding chamado ORDERS_AWS para uma role da AWS. O código chama com a URL de um bucket e sem header de authorization. O runtime adiciona a assinatura de requisição da AWS, chamada SigV4, usando credenciais temporárias. <short pause> O código vê a alça, nunca a role.

A: {Curious} O que ele checa antes de enviar?

B: {Calm, explanatory} Bastante coisa. Só aceita HTTPS, sem portas customizadas, e só os hosts permitidos do provedor. Ele faz cache de um token de cinco minutos. |Ah.| Depois remove as credenciais que o chamador mandou e bloqueia redirects.

A: {Thoughtful} Por que bloquear redirects com tanta força?

B: {Calm} A maioria dos clientes HTTP segue um redirect e reenvia os mesmos headers pro novo host. Um 302 vindo do upstream poderia mandar uma credencial viva pro domínio de um atacante. A correção é colocar o redirect como manual e checar o destino.

A: {Curious} E quem decide que a role da AWS aceita esse token?

B: {Calm} A trust policy. O post registra só o emissor federado da Cloudflare, o serviço que assina o token, e prende a role ao subject de um Worker específico. Tokens de outros Workers são recusados.

A: {Skeptical} E o binding de token bruto?

B: {Calm, measured} O segundo binding, oidc_tokens, devolve um token assinado bruto, útil pra provedores customizados. |Isso.| Então o post sugere um Worker gateway que guarda esse token. Os outros Workers chegam ao gateway por um Service binding, uma chamada direta a outro Worker na mesma conta, sem URL pública.

A: {Thoughtful} Então o gateway é o único ponto de controle pra allowlist, tratamento de tokens e log de auditoria.

B: {Confident} Isso. Expõe operações, tipo ler uma fatura, não um cliente HTTP genérico.

A: {Upbeat} Onde isso aparece pra quem trabalha com arquitetura?

B: {Calm} Em qualquer lugar em que o código chama provedores em nome dos usuários. Pega a execução em sandbox: rodar código gerado ou não confiável num ambiente isolado e com acesso limitado. Nenhum sandbox deveria ter uma chave. Um gateway é dono da credencial, e todo o resto recebe uma alça restrita.

A: {Curious} Então a pergunta real é quem tem a credencial.

A: {Serious, leaning in} Tá, os cuidados. Quais são as armadilhas?

B: {Calm} Primeiro, chaves estáticas de longa duração guardadas como segredos. Elas ficam na memória a cada requisição e continuam válidas até serem rotacionadas. A correção é usar o binding, passando o fetch dele pro SDK.

A: {Skeptical} Segundo?

B: {Calm, measured} Compartilhar um emissor entre os dois bindings. Aí alguém com um deploy token comprometido, a chave usada pra publicar código, pode adicionar um binding de token bruto e tirar credenciais de nuvem, até de produção. Registra só o emissor federado.

A: {Wry, half laughing} Essa é discreta. <short pause> Terceiro?

B: {Calm} Deploys de preview compartilhando a role de produção. Dá uma role própria pros previews, e casa o subject exatamente na política de produção, pra tokens de preview serem recusados.

B: {Wry, calm} Simples de falar, fácil de pular.

A: {Reflective, quieter} <long pause> A tese central do post é que um Worker que nunca recebe um token ou uma credencial de provedor não consegue vazar um. Os bindings de federated credentials cuidam da assinatura e da troca de token pra AWS, Google Cloud, Anthropic e OpenAI, então o código só faz chamadas de fetch. As trust policies presas ao emissor federado e ao subject exato do Worker fazem essa fronteira valer na nuvem, não só no código.

A: {Quiet, deliberate} Duas perguntas pra você, Kenji. <short pause> Cite as três formas pelas quais uma credencial de curta duração pode vazar. E por que registrar só o emissor federado impede um token bruto de funcionar?
