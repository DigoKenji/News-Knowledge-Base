---
type: Article Summary
title: Sua Arquitetura Aprovada Ainda É Válida? Gerenciando Dependências Além da Revisão de Arquitetura
description: Uma versão compartilhada de API não pode ser desativada apenas com base no tráfego; confirme primeiro todos os
  donos dependentes, o procedimento de recuperação e os pagamentos não resolvidos.
resource: https://www.architectureandgovernance.com/applications-technology/is-your-approved-architecture-still-valid-managing-dependencies-beyond-the-architecture-review
tags:
- architecture
- architecture-governance
- api-versioning
- architecture-options
- reconciliation
generated:
  by: claude-haiku (Project_News daily run)
  at: '2027-01-01T06:47:00-03:00'
sources:
- resource: https://www.architectureandgovernance.com/applications-technology/is-your-approved-architecture-still-valid-managing-dependencies-beyond-the-architecture-review
  title: Is Your Approved Architecture Still Valid? Managing Dependencies Beyond the Architecture Review
  author: Navid Esfahani
status: stable
source_url: https://www.architectureandgovernance.com/applications-technology/is-your-approved-architecture-still-valid-managing-dependencies-beyond-the-architecture-review
source: Architecture & Governance Magazine
source_type: blog
published: '2026-12-31'
domain: architecture
subdomain: architecture-governance
concepts:
- api-versioning
- architecture-governance
- architecture-options
- reconciliation
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/448baf74172d819097ecff1afcad45d0
lang: pt-br
translation_of: /notes/architecture/2027-01-01-is-your-approved-architecture-still-valid-managing-dependenc.md
---

## 🎯 Tese central
Uma aprovação de arquitetura cobre a migração, não a desativação: a API antiga deve continuar no ar até que cada aplicação dependente, cada caminho de recuperação aprovado e cada pagamento em andamento sejam confirmados como livres dela.

## 🧭 Por que o autor escreveu isso
O artigo começa numa sexta-feira de manhã, quando o dono de uma API compartilhada de pagamentos quer desativar a versão 1 quatro dias antes da data combinada, mesmo com a última aplicação já migrada e o gateway mostrando zero chamadas à v1. Se a tese estiver certa, uma decisão de desativação precisa verificar também o plano de recuperação aprovado, não apenas o tráfego atual, e o registro da aprovação precisa ser utilizável por alguém que não esteve na revisão.

## A proposta da sexta-feira
Os primeiros parágrafos preparam a cena. O dono da API quer desativar a v1 ao meio-dia de sexta. A última aplicação bancária migrou para a v2 na quinta, todas as equipes da lista de migração confirmaram, e o gateway não registrou nenhuma chamada à v1 desde a virada. O autor pede ao gerente de release que abra primeiro o plano de rollback. Pelo design aprovado, a operação pode iniciar um rollback até as 9h de segunda-feira, e a release anterior chama a v1. O comitê de revisão de arquitetura aprovou a migração com a condição de que a equipe de API mantenha a v1 disponível até terça-feira ao meio-dia. O autor recomenda manter a nova release em produção e recusar o desligamento antecipado, porque o comitê aprovou a migração com o entendimento de que a equipe poderia revertê-la, e a proposta de sexta elimina essa opção.

### Janela de rollback e compromisso de suporte
O artigo separa duas datas que são fáceis de confundir. A janela de rollback fecha às 9h de segunda-feira, que é quando a operação ainda pode começar a reverter para a release anterior. O compromisso de suporte vai até terça-feira ao meio-dia, que é quando a equipe de API prometeu que a v1 continuaria disponível. Uma desativação na sexta remove as duas, de modo que a opção de reversão do comitê desaparece antes que qualquer uma das datas seja alcançada.

### Zero chamadas não é a resposta completa
A contagem do gateway mostra que a release atual não chama mais a v1. O ponto do artigo é que esse sinal cobre apenas a release em execução. A release anterior, que um rollback restauraria, ainda chama a v1, então a contagem não diz nada sobre esse caminho.

> ❌ **Anti-padrão - desativar apenas com base no tráfego:** Tratar zero chamadas recentes no gateway como prova de que nada precisa da API antiga. **Por que as pessoas fazem isso:** o artigo não diz; a contagem do gateway é o único número disponível na manhã de sexta. **Consequência:** o caminho de rollback aprovado pelo comitê deixa de funcionar antes do fim da sua janela. **Correção:** comparar o design aprovado, os logs do gateway e a configuração de deploy do rollback antes de concordar em desligar a versão.

## Qual versão a aplicação usa?
O autor já viu, no setor bancário, como é fácil deixar de fora um consumidor de uma API compartilhada. Uma equipe usa o nome do serviço do catálogo de APIs, enquanto outra rotula a mesma chamada num diagrama com um termo de negócio. Mesmo quando os nomes coincidem, a versão atual no catálogo e a versão que um projeto escolheu podem ser diferentes. O método é cruzar o identificador e a versão da API em todos os designs e então colocar lado a lado três tipos de evidência. O design aprovado mostra o que a equipe concordou em usar. Os logs do gateway mostram qual versão a aplicação chamou na quinta-feira. A configuração de deploy do rollback mostra o que a aplicação poderia chamar no sábado. Mesmo que o dono da API mantenha a v1 em execução, o autor faz mais uma pergunta: a release anterior consegue informar a um cliente o que aconteceu com um pagamento enviado pela nova?

### Cruzando identificadores entre designs
Um consumidor é identificado tanto pelo identificador da API quanto pela versão. Um nome de serviço sozinho pode esconder uma divergência, porque o catálogo pode mostrar a versão atual enquanto um projeto foi construído com uma anterior. Cruzar os dois campos em todos os designs é o primeiro passo, antes de examinar qualquer evidência.

### Três fontes de evidência
Cada fonte responde a uma pergunta diferente. O design aprovado registra o acordo, os logs do gateway registram as chamadas reais, e a configuração de rollback registra o que poderia ser chamado se a release fosse restaurada.

> 🔎 Contexto adicional: um gateway de API é o componente que recebe chamadas das aplicações e as encaminha às APIs, então seus logs registram qual versão cada chamador usou. É nesses logs que o artigo procura o histórico de chamadas de quinta-feira.

## Acompanhe um pagamento através de um rollback
O autor propõe um ensaio em ambiente de teste. Um pagamento começa na nova release do app bancário, que salva uma referência única antes de enviar a instrução e inclui essa referência na requisição ao hub de pagamentos. O hub aceita o pagamento pela v2, mas a resposta é interrompida, e o app dá timeout. O hub guarda um registro do pagamento, e o cliente não tem confirmação. A equipe então restaura a release anterior da aplicação e mantém os registros de pagamento no lugar. O autor verifica o timestamp dos dados de teste. Uma equipe que restaurasse o snapshot do banco de ontem poderia executar um pagamento novo pela release antiga e relatar um rollback bem-sucedido, mas a transação em teste teria desaparecido dos registros do app.

> ❌ **Anti-padrão - ensaiar sobre um snapshot restaurado:** Restaurar o snapshot do banco de ontem, executar um pagamento novo pela release antiga e relatar um rollback bem-sucedido. **Por que as pessoas fazem isso:** o artigo não diz; um snapshot é um ponto de partida limpo e comum para um teste. **Consequência:** o teste passa, mas não prova nada sobre a transação que falhou, porque essa transação não existe mais. **Correção:** restaurar somente a release, manter os registros de pagamento criados pelo ensaio e verificar os timestamps dos dados de teste.

### Consulta de status por referência
A release restaurada precisa encontrar o pagamento usando a referência que salvou antes de enviar. Se a consulta da v1 puder usar essa referência para pedir o status, o app consegue resolver o resultado sem adivinhar. O artigo lista o que cada equipe deveria conseguir demonstrar.

| **Quem eu perguntaria** | **O que eu gostaria de ver** |
|---|---|
| **Equipe da aplicação** | A release restaurada consegue ler a referência original e usá-la para pedir o status do pagamento pela v1. |
| **Equipe do hub de pagamentos** | A consulta pela v1 encontra o pagamento enviado pela v2. O hub mostra uma única instrução aceita para essa referência. |
| **Operações de pagamento** | O app bloqueia novas tentativas automáticas enquanto o status for desconhecido. Um operador recebe o caso para reconciliação. |

## O que mudaria minha recomendação?
Suponha que a v1 espere uma referência gerada pelo hub e devolvida na confirmação. Se essa confirmação nunca chegou, o app tem apenas a sua própria referência. As duas versões da API podem estar saudáveis, e a release restaurada ainda não teria como encontrar o pagamento. O autor pediria a um operador que partisse da referência que o app tem e localizasse a instrução no hub. Se a reconciliação manual for o plano B, a equipe também precisa perguntar quantos pagamentos não resolvidos poderiam se acumular durante um rollback, e quantos ela conseguiria reconciliar dentro do tempo de recuperação acordado. Se nenhum dos dois caminhos funcionar, a decisão de recuperação deve ser reaberta imediatamente, porque, mesmo com a v1 no ar, o pagamento não pode ser recuperado com segurança.

### Reconciliação como alternativa
Reconciliação é o ato de cruzar registros mantidos por dois sistemas para liquidar uma transação cujo resultado é desconhecido. Aqui, um operador compara a referência do app com o registro do hub. O artigo trata isso como uma questão de capacidade: o número de casos abertos precisa caber dentro do tempo de recuperação que a equipe acordou.

## Quando a dependência realmente termina?
Suponha que o ensaio tenha dado certo. A equipe ainda precisa decidir quando a v1 pode ser desligada com segurança. Avance o relógio para a manhã de segunda-feira. Às 8h55, a operação inicia um rollback, cinco minutos antes de a janela fechar. O prazo das 9h governa quando um rollback pode começar, mas a release anterior ainda poderia estar atendendo clientes na terça-feira. Por isso, o autor põe uma condição no pedido de desativação. Quem agendar o desligamento talvez nunca tenha participado da revisão de arquitetura, então a condição precisa estar escrita no próprio pedido.

### Condição para a desativação
A condição é que a v1 só seja desativada depois que cada dono de aplicação afetado confirmar que nenhuma release em execução, nenhum procedimento de recuperação aprovado e nenhum pagamento não resolvido ainda a exige. O pedido de desativação deve vincular a revisão aprovada do design, o procedimento de rollback e o resultado do ensaio. Se alguma equipe ainda precisar da v1, o gerente de release e o dono da API devem acordar uma extensão ou escalar o conflito antes que o compromisso de suporte de terça-feira expire.

> ❌ **Anti-padrão - tratar o corte do rollback como fim do suporte:** Ler o prazo de rollback de segunda-feira às 9h como a data em que a v1 pode ser desligada. **Por que as pessoas fazem isso:** o artigo não diz; o prazo é a data mais próxima do plano. **Consequência:** a v1 é desligada enquanto a release anterior ainda pode estar atendendo clientes na terça-feira. **Correção:** condicionar a desativação à confirmação dos donos e ao compromisso de terça-feira ao meio-dia, não ao prazo do rollback.

## Uma pergunta para a próxima revisão
Um registro de aprovação é mais útil quando alguém de fora da reunião original consegue agir a partir dele. O autor sugere escolher uma dependência da qual a equipe depende, perguntar quem poderia alterá-la e então encontrar o lugar onde essa pessoa faria de fato a mudança. Neste caso, a pergunta pertence ao pedido de desativação da API: qual plano de recuperação aprovado falharia se desligássemos isto hoje?

### Registro de aprovação como ferramenta operacional
O artigo trata a aprovação não como uma decisão encerrada, mas como um instrumento vivo. Suas datas, condições e direitos de reversão só importam se estiverem anexados ao pedido que de fato desliga a versão.

## 🧠 Modelos mentais
### Checagem de três fontes
**O modelo:** um consumidor só é confirmado quando o design aprovado, o registro de tráfego e a configuração de rollback concordam. Cada um responde a uma pergunta diferente: o que foi acordado, o que foi chamado e o que poderia ser chamado.
**Como aplicar:** coloque as três lado a lado para cada consumidor antes de aceitar uma desativação, e trate qualquer divergência como uma questão em aberto.

### O prazo governa o início
**O modelo:** um prazo de rollback limita quando um rollback pode começar. Ele não diz por quanto tempo a versão antiga precisa continuar disponível para os clientes.
**Como aplicar:** leia cada data de uma aprovação como um compromisso separado: início do rollback, fim do suporte e qualquer tráfego de clientes que ainda possa depender da versão antiga.

### A opção aprovada
**O modelo:** o comitê aprovou a migração com o entendimento de que a equipe poderia revertê-la, então um desligamento antecipado remove a opção da qual a aprovação dependia.
**Como aplicar:** quando uma proposta fecha uma alternativa antes da data acordada, pergunte se a aprovação ainda se sustenta sem essa alternativa.

## 🔑 Principais conclusões
- Zero chamadas ao gateway para a v1 desde a virada não resolvem a questão, porque a release anterior no rollback aprovado ainda chama a v1.
- A janela de rollback vai até as 9h de segunda-feira e a equipe de API concordou em manter a v1 até terça-feira ao meio-dia, então um desligamento na sexta ao meio-dia remove a opção de reversão em que o comitê se apoiou.
- Cruze o identificador e a versão da API entre o design aprovado, os logs do gateway e a configuração de rollback antes de aceitar um consumidor como migrado.
- Um ensaio de rollback precisa manter os registros de pagamento que criou, porque restaurar um snapshot antigo remove a transação em teste.
- A release restaurada precisa encontrar um pagamento usando uma referência que de fato possui. Se a referência do hub nunca chegou, a reconciliação por operador vira o plano B e precisa caber no tempo de recuperação acordado.
- Desative a v1 somente depois que cada dono de aplicação afetado confirmar que nenhuma release em execução, nenhum procedimento de recuperação aprovado e nenhum pagamento não resolvido ainda precisa dela.
- Vincule o pedido de desativação à revisão aprovada do design, ao procedimento de rollback e ao resultado do ensaio, para que quem agenda o desligamento veja as condições.

## 🏗️ Lente de arquitetura
| Aspecto | Neste artigo |
|---|---|
| Domínios TOGAF | Aplicação (a API de pagamentos compartilhada, suas versões, as releases do app bancário e do hub de pagamentos, o rollback); Tecnologia (logs do gateway e a configuração de deploy do rollback); Dados (registros de pagamento e o snapshot restaurado do banco); Negócio apenas levemente (operações de pagamento tratando casos e o compromisso de suporte) |
| Escopo | Segmento ou capacidade: uma API de pagamentos compartilhada e as aplicações que a consomem. O artigo discute os consumidores de uma única API, não uma mudança em toda a empresa. |
| Stakeholders e preocupações | Dono da API (data de desativação, compromisso de suporte); gerente de release (plano de rollback); equipes de aplicação (capacidade de rollback, resultados para os clientes); equipe do hub de pagamentos (uma instrução aceita por referência); operações de pagamento (novas tentativas bloqueadas, reconciliação); comitê de revisão de arquitetura (condições de aprovação); quem agenda o desligamento (pode não ter participado da revisão) |
| Frameworks e notações | nenhum citado |

### Decisões e trade-offs
- **Desativação antecipada da v1 na sexta versus manter a v1 até a data aprovada:** A proposta de sexta desativa a v1 quatro dias antes. O autor recomenda recusá-la e manter a nova release em produção. O custo é que a v1 fica em serviço por mais tempo e a equipe de API mantém seu compromisso de suporte até terça-feira ao meio-dia.
- **Janela de rollback até segunda-feira às 9h:** O design aprovado permite que a operação inicie um rollback até então. O custo é que a v1 precisa permanecer disponível durante essa janela, e a release anterior ainda pode atender clientes na terça-feira.
- **Ensaio com dados preservados versus snapshot restaurado:** O autor testaria com os registros de pagamento mantidos no lugar. O custo é que a equipe precisa proteger os dados de teste e verificar seus timestamps.
- **Consulta de status por referência versus reconciliação manual:** A rota preferida é uma consulta de status pela v1 usando a referência do app. A alternativa é a reconciliação por operador, que bloqueia novas tentativas automáticas enquanto o status for desconhecido. O custo é que pagamentos não resolvidos podem se acumular durante um rollback e precisam ser resolvidos dentro do tempo de recuperação; se nenhuma rota funcionar, a decisão de recuperação é reaberta.
- **Desativação por confirmação dos donos versus por data:** O autor só desativa a v1 depois que cada dono afetado confirmar. O custo é o esforço de coordenação, e possivelmente uma extensão ou uma escalada antes que o compromisso de terça-feira expire.

### Fundamentos em que se apoia
- [Arquitetura de Solução](/pt-br/foundations/solution-architecture.md) - a unidade do artigo é uma migração e sua desativação, o que se encaixa bem no escopo de projeto ou release único desta definição.
- [Arquitetura de Aplicações](/pt-br/foundations/application-architecture.md) - a interação entre o app bancário, o hub de pagamentos e a API compartilhada é a estrutura em discussão.
- [Arquitetura de Tecnologia](/pt-br/foundations/technology-architecture.md) - o gateway e a configuração de deploy do rollback são os serviços de tecnologia de onde vêm as evidências.
- [Arquitetura de Dados](/pt-br/foundations/data-architecture.md) - os registros de pagamento e o snapshot do banco são os ativos de dados que o ensaio precisa preservar.
- [Arquitetura](/pt-br/foundations/architecture.md) - o artigo usa "arquitetura aprovada" para um registro de aprovação e suas condições de reversão, um uso mais amplo do que a definição de estrutura e design.

## 🏛️ Para o Kenji
_Esta é uma interpretação, não do autor._ Num papel de governança, o movimento útil é transformar as condições de reversão de uma aprovação em um portão para o pedido de desativação, que é a mesma lógica por trás da governança de arquitetura no MBA. A pergunta que isso levanta para você: qual aprovação atual nomeia uma alternativa cuja data de fim ninguém é responsável por acompanhar?

## 📚 Plano de leitura
### Do artigo
- O artigo não cita links.
### Para aprofundar
- Raio de impacto (blast radius) - o conjunto de consumidores afetados quando uma interface compartilhada muda, que é a pergunta que este artigo faz antes da desativação.
- Versionamento de API (API versioning) - manter versões lado a lado até que os clientes migrem, que é a situação por trás da desativação da v1.
- Governança de arquitetura - como comitês de revisão anexam condições a aprovações e lidam com exceções.
- Opções de arquitetura - tratar um caminho de reversão como uma opção com custo conhecido e prazo limitado.

## 🔗 Conceitos
- [Versionamento de API](/pt-br/concepts/backend-systems/api-versioning.md)
- [Governança de arquitetura](/pt-br/concepts/architecture/architecture-governance.md)
- [Arquitetura como opções](/pt-br/concepts/architecture/architecture-options.md)
- [Reconciliação](/pt-br/concepts/backend-systems/reconciliation.md)
