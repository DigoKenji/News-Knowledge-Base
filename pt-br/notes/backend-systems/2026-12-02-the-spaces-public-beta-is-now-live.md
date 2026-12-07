---
type: Article Summary
title: A beta pública de Spaces já está no ar
description: Spaces do AT Protocol permitem que apps compartilhem dados com qualquer grupo escolhido, em vez de com a internet pública inteira, e a beta pública já está no ar.
resource: https://atproto.com/blog/the-spaces-public-beta-is-now-live
tags:
- backend-systems
- api-design
- distributed-system
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-02T06:47:00-03:00'
sources:
- resource: https://atproto.com/blog/the-spaces-public-beta-is-now-live
  title: The Spaces Public Beta is Now Live
  author: AT Protocol team
status: stable
source_url: https://atproto.com/blog/the-spaces-public-beta-is-now-live
source: Hacker News (100+ pts)
source_type: blog
published: '2026-12-01'
domain: backend-systems
concepts:
- api-design
- distributed-system
- data-model
selected_by: theme
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/42abaf74172d81f088bae4c341eb1dba
lang: pt-br
translation_of: /notes/backend-systems/2026-12-02-the-spaces-public-beta-is-now-live.md
---

## 🎯 Tese central
Os spaces do AT Protocol permitem que apps compartilhem dados com qualquer grupo escolhido de pessoas, em vez de com a internet pública inteira, e a beta pública agora permite que desenvolvedores os entreguem a pessoas com contas existentes.

## 🧭 Por que o autor escreveu
O artigo parte da observação de que a maior parte da vida online acontece em pequenos grupos privados, como famílias, comunidades locais, amigos e coleções pessoais, mas grandes plataformas capturaram essas experiências dentro de alguns apps orientados a engajamento. Ele anuncia os spaces do atproto, publicados em 2026-12-01, como a maior expansão do atproto desde o seu início. Se a tese se sustentar, os dados compartilhados de um grupo ficam dentro de uma fronteira em torno do grupo que define quem tem acesso, e muitos apps podem usá-los, em vez de ficarem trancados em um só.

## Abertura (sem título no artigo original)

### AT Protocol
O artigo descreve o AT Protocol como criado para resolver muitos dos problemas introduzidos pelas plataformas de redes sociais dominantes. Seu primeiro protocolo e seus apps miravam redes sociais que dão às pessoas controle sobre sua experiência online em escala de internet. Os spaces são apresentados como uma extensão desse mesmo protocolo, e não como um produto separado.

> 🔎 Contexto adicionado: O AT Protocol é o protocolo aberto por trás de apps como o Bluesky, que o artigo cita como apoiador dos spaces. O artigo usa "the Atmosphere" para a rede mais ampla de apps e contas do atproto; esta é minha leitura do uso.

### Aprisionamento em plataformas
O diagnóstico do autor é que a vida online das pessoas se compartilha em famílias, comunidades locais, grupos de amigos e coleções pessoais, mas essas experiências foram capturadas pelas mesmas grandes plataformas. Como resultado, "our communities, relationships, shared histories, and online lives" (nossas comunidades, relações, histórias compartilhadas e vidas online) ficam presos em um punhado de apps sociais. O artigo liga isso a plataformas que priorizam o engajamento acima de tudo, o que, segundo ele, restringe o que é possível online.

> ❌ **Antipadrão — Trancar a vida de grupos dentro de um único app:** Construir os dados, o histórico e as relações de uma comunidade dentro de uma única plataforma voltada para engajamento. **Por que as pessoas fazem isso:** o artigo não dá motivo; ele descreve isso como a norma das maiores plataformas. **Consequência:** a vida compartilhada do grupo fica trancada, e o que é possível para ele fica limitado. **Correção:** guardar os dados do grupo dentro de uma fronteira que seus membros possam usar em vários apps, que é para isso que servem os spaces.

### Spaces do atproto
O artigo chama os spaces da maior expansão do atproto desde o seu início. Um space é uma forma de construir aplicações em que qualquer pessoa pode compartilhar dados com qualquer grupo de pessoas, e não com a internet pública inteira. O autor diz que um space pode ser tão pessoal quanto um diário ou tão grande quanto uma comunidade de milhares ou até milhões de pessoas. O objetivo declarado é trazer o ethos de escolha e interoperabilidade do atproto para essa nova classe de apps, "prioritizing people, not platforms" (priorizando pessoas, não plataformas).

## Spaces amplia as possibilidades da internet social aberta

### Beta pública
A beta pública já está no ar, então desenvolvedores podem construir, testar e lançar apps de spaces enquanto milhões de pessoas em toda a Atmosphere entram com suas contas existentes. O artigo é franco ao dizer que este é um protocolo totalmente novo e que a equipe continuará encontrando e corrigindo arestas com o ecossistema. A alpha foi lançada em agosto, e o autor diz que a beta ficou bem diferente por causa das objeções dos desenvolvedores e das perguntas difíceis.

### Implantação em toda a rede
O suporte a spaces está habilitado em toda a rede atproto, incluindo Bluesky, Self Hosted Social, Eurosky, Blacksky, Northsky e outros provedores de infraestrutura crítica. O artigo relata que mais de 1,300 hosts PDS tinham o suporte a spaces habilitado em até 24 horas após o lançamento. O autor apresenta este lançamento como o fim da fase de design e desenvolvimento inicial, e o começo de construir junto com o ecossistema.

### Recursos para desenvolvedores
O artigo lista o pacote de lançamento:
- Documentação, tutoriais e apps de exemplo já estão disponíveis em atproto.com
- O PDS de referência foi atualizado com suporte a spaces incluído
- SDKs em TypeScript e Go
- Um utilitário de spaces para o Jetstream

Os tutoriais cobrem o trabalho com dados de spaces, incluindo o novo mecanismo de sincronização. O artigo nomeia esse mecanismo, mas não explica como ele funciona.

> 🔎 Contexto adicionado: O Jetstream é um feed de registros do atproto em streaming. O artigo apenas cita o utilitário de spaces, então seu comportamento não é descrito neste post.

## O que é um space?

### Space como uma rede em miniatura
O autor descreve um space como uma versão em miniatura, leve e de baixa sobrecarga, da rede atproto global. Os dados continuam armazenados no PDS de cada pessoa, definidos por lexicons, exibidos por apps e reaproveitáveis em diferentes modalidades. Os spaces são feitos para apps sociais de qualquer tamanho, desde dados pessoais, como favoritos, até chats de família e grupos de amigos, passando por aplicações que crescem até o tamanho de uma metrópole. O artigo diz que os spaces são construídos para escalar.

### Fronteira de acesso
O atproto global foi pensado para acesso público, com recursos para verificação e retransmissão de dados. Um space, em vez disso, define um contexto social e uma fronteira em torno desse contexto, e a fronteira define quem tem acesso. Se uma pessoa ou app recebe acesso a um space, pode acessar todos os dados dentro dele. Portanto, o acesso é descrito no nível do space inteiro, e não por item.

### Personal Data Server (PDS)
Os dados de space continuam armazenados no PDS de cada pessoa, então o PDS segue sendo o lugar onde os dados vivem. O artigo usa os hosts PDS como a infraestrutura que carrega os spaces, e relata que mais de 1,300 deles habilitaram o suporte a spaces em um dia. O artigo não diz como os dados de space são replicados além do novo mecanismo de sincronização que menciona.

> 🔎 Contexto adicionado: Um PDS (Personal Data Server) é o servidor que guarda os dados da conta de um usuário do atproto. Um lexicon é um esquema compartilhado que nomeia os tipos de registro e os métodos de API que os apps usam, para que todos os apps leiam a mesma estrutura.

## Atmosphere Groups são spaces em ação

### Atmosphere Groups
Desenvolvedores do ecossistema se uniram para criar uma nova especificação para definir grupos sociais abertos no protocolo de spaces, chamada Atmosphere Groups. O autor diz que os grupos são sociais por padrão, podem incluir todos os tipos de dados, são interoperáveis em toda a rede e entre apps, e permitem que cada app defina como seus dados se comportam. O artigo indica ao leitor a especificação para os detalhes, e o app de compartilhamento de fotos Grain, que já tem Atmosphere Groups integrado.

### Portabilidade de grupos entre apps
O ponto principal do autor é que grupos online não estão mais restritos a um único aplicativo. Um grupo vai aparecer junto em apps diferentes pela Atmosphere. A comparação é com a portabilidade de contas: assim como um usuário pode entrar em serviços diferentes com uma única conta ou migrar para uma infraestrutura totalmente diferente, os grupos vão aparecer em vários apps.

## O trabalho que vem pela frente

### Processo de design aberto
O autor diz que a equipe vem trabalhando nos spaces durante a maior parte deste ano e tentou conduzir o design da forma mais aberta possível. O artigo admite que isso foi bagunçado em alguns momentos, mas permitiu uma participação sem precedentes do ecossistema de desenvolvedores. O autor credita o feedback, as perguntas, as discussões e as contribuições dos desenvolvedores pelo resultado final.

### Próxima fase: apps do ecossistema
O autor chama a beta pública de "the starting gun, not the finish line" (o tiro de largada, não a linha de chegada) de uma longa corrida rumo a uma internet social mais forte, mais resiliente, mais estranha e mais maravilhosa. A equipe tem ideias sobre os tipos de apps que podem ser construídos, mas diz que os apps que ninguém consegue imaginar ainda são o que mais a empolga. O plano é trabalhar com todos para torná-los realidade.

## 🧠 Modelos mentais
### Um space é uma rede em miniatura
**O modelo:** Um space é uma versão em miniatura, leve e de baixa sobrecarga, da rede atproto global. Ele mantém o mesmo armazenamento, os mesmos lexicons e o mesmo modelo de apps, mas atende a um contexto social delimitado.
**Como aplicar:** Para uma funcionalidade que atende a um grupo delimitado, reutilize as convenções da rede para armazenamento e esquemas, em vez de inventar um modelo de dados privado.

### A fronteira é a regra de acesso
**O modelo:** A fronteira em torno do contexto social de um space decide quem pode acessá-lo, e uma concessão de acesso cobre todos os dados dentro do space.
**Como aplicar:** Defina primeiro o grupo e seus membros, depois verifique se algum dado interno precisa de uma fronteira mais restrita, já que o padrão do artigo é tudo ou nada dentro de um space.

## 🔑 Principais conclusões
- Spaces permitem que apps compartilhem dados com qualquer grupo escolhido de pessoas, e não com a internet pública inteira.
- A beta pública está no ar, então desenvolvedores podem entregar apps de spaces a milhões de pessoas usando contas existentes.
- Os dados de space ficam nos hosts PDS das pessoas e são definidos por lexicons, então o modelo de armazenamento do protocolo se mantém.
- A fronteira de um space define o acesso, e uma pessoa ou app que recebe acesso pode alcançar todos os dados dentro dele.
- Atmosphere Groups é uma especificação compartilhada para grupos sociais que os apps podem exibir em toda a rede, tendo o app de fotos Grain como exemplo.
- Mais de 1,300 hosts PDS habilitaram o suporte a spaces em até 24 horas após o lançamento, e o autor chama a beta do início de uma longa corrida.
- O design foi conduzido de forma aberta com o ecossistema de desenvolvedores, a quem o autor credita as mudanças entre a alpha e a beta.

## 🏛️ Para o Kenji
Esta é a sua interpretação, não a do autor. Para um arquiteto, o artigo torna a fronteira do grupo a principal unidade de design: é o grupo, e não a plataforma, que decide quem pode alcançar os dados compartilhados, o que se parece com contextos delimitados e governança de acesso em sistemas corporativos. A questão em aberto é se uma concessão tudo ou nada por space basta para grupos que precisam de permissões mais finas por item, ou se uma segunda fronteira precisa existir dentro do space.

## 📚 Plano de leitura
### Do próprio artigo
- [The Spaces Public Beta is Now Live](https://atproto.com/blog/the-spaces-public-beta-is-now-live) — o post original, com os detalhes do lançamento e a lista de recursos.

### Para aprofundar
- Especificação de Atmosphere Groups — a especificação aberta para grupos sociais em spaces, para a qual o artigo direciona o leitor.
- Guia e tutoriais de spaces do atproto — como o novo mecanismo de sincronização funciona para dados de spaces.
- App de compartilhamento de fotos Grain — um exemplo em funcionamento de Atmosphere Groups integrado.
- Utilitário de spaces do Jetstream e os SDKs em TypeScript e Go — as ferramentas que o artigo lista para construir apps de spaces.

## 🔗 Conceitos
- [API e design de API](/pt-br/concepts/architecture/api-design.md)
- [Sistema distribuído](/pt-br/concepts/backend-systems/distributed-system.md)
- [Modelo de dados (relacional, documento, grafo)](/pt-br/concepts/data/data-model.md)
