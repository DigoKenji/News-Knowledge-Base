---
type: Article Summary
title: Especialistas defendem que arquitetos corporativos priorizem a agilidade criptográfica
description: Arquitetos corporativos devem projetar para agilidade criptográfica, para que substituir algoritmos de criptografia não exija redesenhar os sistemas dependentes.
resource: https://www.architectureandgovernance.com/applications-technology/experts-make-argument-for-enterprise-architects-to-prioritize-cryptographic-agility/
tags:
- architecture
- technology-architecture
- architecture-options
- quality-attributes
- software-architecture
- encryption
- authentication-authorization
- cryptographic-agility
- post-quantum-cryptography
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-19T06:47:00-03:00'
sources:
- resource: https://www.architectureandgovernance.com/applications-technology/experts-make-argument-for-enterprise-architects-to-prioritize-cryptographic-agility/
  title: Experts Make Argument for Enterprise Architects to Prioritize Cryptographic Agility
  author: Holt Hackney
status: stable
source_url: https://www.architectureandgovernance.com/applications-technology/experts-make-argument-for-enterprise-architects-to-prioritize-cryptographic-agility/
source: Architecture & Governance Magazine
source_type: blog
published: '2026-12-15'
domain: architecture
subdomain: technology-architecture
concepts:
- architecture-options
- quality-attributes
- software-architecture
- encryption
- authentication-authorization
- cryptographic-agility
- post-quantum-cryptography
selected_by: architecture
content: open
complete: 'yes'
lang: pt-br
translation_of: /notes/architecture/2026-12-19-experts-make-argument-for-enterprise-architects-to-prioritiz.md
notion_url: https://app.notion.com/p/43bbaf74172d81b7b9d0dd58efeffc41
---

## 🎯 Tese central
Arquitetos corporativos devem incorporar a [agilidade criptográfica](/pt-br/concepts/security/cryptographic-agility.md) em seus sistemas, para que algoritmos de [criptografia](/pt-br/concepts/security/encryption.md) possam ser substituídos sem redesenhar os sistemas que dependem deles, porque a migração para a criptografia pós-quântica não será um evento único.

## 🧭 Por que o texto foi escrito
Um apelo da U.S. National Security Agency por uma transição mais rápida para a [criptografia pós-quântica](/pt-br/concepts/security/post-quantum-cryptography.md) expõe um problema para arquitetos corporativos: como adaptar os ambientes tecnológicos a ameaças cibernéticas em mudança sem substituir a infraestrutura em larga escala. Se a tese estiver certa, o trabalho pós-quântico deixa de ser um projeto isolado de segurança e passa a ser uma questão de arquitetura, aquisições e roadmaps.

## Abertura: o apelo da NSA e a agilidade criptográfica
O artigo abre com o movimento da NSA por uma transição mais rápida para a criptografia pós-quântica e com pesquisadores de criptografia da Monash University, que afirmam que os avanços recentes em inteligência artificial e computação quântica tornam a modernização da cibersegurança mais urgente e tornam as arquiteturas tecnológicas flexíveis mais necessárias. A recomendação central deles é a agilidade criptográfica. Os pesquisadores fazem parte da equipe de Criptografia Pós-Quântica da Monash, que contribuiu para padrões desenvolvidos pelo U.S. National Institute of Standards and Technology (NIST).

### Agilidade criptográfica
A agilidade criptográfica é a capacidade de substituir algoritmos de criptografia e outros mecanismos criptográficos sem redesenhar fundamentalmente os sistemas que os usam. É uma propriedade da arquitetura, não de um algoritmo específico. Um sistema com agilidade pode trocar um criptossistema por outro quando uma fraqueza é encontrada ou um novo padrão surge. Um sistema sem essa propriedade precisa ser reconstruído a cada mudança, e por isso os autores tratam a agilidade como o verdadeiro objetivo, e não como a simples adoção de um novo padrão.

### Criptografia pós-quântica
> 🔎 Contexto adicionado: Criptografia pós-quântica refere-se a métodos de criptografia projetados para resistir a ataques de computadores quânticos suficientemente capazes. O artigo cita os padrões recomendados pelo NIST como base que as organizações devem adotar.

## Ainda mais urgência com a IA
A computação quântica há muito tempo é vista como uma ameaça à criptografia convencional. O novo ponto do artigo é que os avanços em IA acrescentam mais uma variável ao planejamento de cibersegurança.

### Criptoanálise acelerada por IA
> 🔎 Contexto adicionado: Criptoanálise é o estudo de como quebrar ou enfraquecer a criptografia.

Muhammed Esgin, pesquisador da Monash, afirma que a IA está acelerando a pesquisa sobre as fraquezas de sistemas criptográficos. A consequência, segundo ele, é que as organizações podem ter de trocar criptossistemas rapidamente no futuro, e essa é a razão para construir a agilidade agora. Ron Steinfeld, também da Monash, aponta melhorias no raciocínio matemático dos modelos de IA como um fator que torna avanços criptoanalíticos mais prováveis. Steinfeld recomenda adotar os padrões pós-quânticos recomendados pelo NIST, garantindo ao mesmo tempo que os sistemas consigam acomodar mudanças futuras. Ele afirma diretamente: as organizações devem prever a agilidade criptográfica, ou seja, a substituição rápida por criptossistemas alternativos. O artigo observa que essa recomendação vai além da segurança e alcança as dependências de aplicações, a modernização da infraestrutura, as aquisições e a manutenibilidade de longo prazo.

## Lidando com os riscos da arquitetura legada
Amin Sakzad, professor associado da Monash, afirma que mecanismos convencionais de chave pública, incluindo a criptografia RSA, são vulneráveis a computadores quânticos suficientemente avançados.

### Criptografia de chave pública e RSA
Criptografia de chave pública usa um par de chaves, uma pública e outra privada, para proteger dados e estabelecer confiança entre as partes. RSA é o exemplo citado pelo artigo. Como esses mecanismos sustentam grande parte da comunicação segura atual, uma quebra deles afeta muitos sistemas ao mesmo tempo. O artigo trata esses mecanismos como o elemento exposto que os arquitetos precisam ser capazes de substituir.

### Colher agora, descriptografar depois
Este é um padrão de ataque em que dados sensíveis criptografados são coletados hoje, com a expectativa de que avanços futuros os tornem legíveis. O risco, portanto, existe antes de qualquer computador quântico existir. Dados com longa vida de confidencialidade são os mais expostos, porque são roubados agora e lidos depois.

### Autenticação e confiança
Outra preocupação levantada pelo artigo é o possível comprometimento dos mecanismos de autenticação digital e de confiança. Esgin observa que a autenticação controla o acesso aos sistemas corporativos e também valida o software instalado nos dispositivos. Uma fraqueza aqui afeta quem e o que pode ser confiável, e não apenas o que é secreto.

### Hardware e integração com sistemas legados
O artigo diz que o desafio é maior quando a criptografia está embutida em hardware ou fortemente integrada a aplicações legadas. Sakzad alerta que comprar hardware sem proteção quântica adequada pode criar vulnerabilidades de longo prazo e, eventualmente, exigir uma substituição custosa.

> ❌ **Anti-padrão — comprar hardware desprotegido:** adquirir dispositivos com criptografia fixada no hardware e sem proteção resistente a computadores quânticos. **Por que as pessoas fazem isso:** a compra é avaliada com base nos requisitos atuais e no custo unitário. **Consequência:** a vulnerabilidade persiste durante toda a vida útil do dispositivo, e a substituição se torna a única correção. **Correção:** tornar os requisitos resistentes a computação quântica parte dos critérios de aquisição.

### Corporativo como um todo, não isolado
A conclusão do artigo para as equipes de arquitetura é que o trabalho pós-quântico não deve ser tratado como uma iniciativa de segurança isolada, mas como um desafio de arquitetura em toda a empresa. O artigo lista cinco prioridades que decorrem dos riscos legados:

> 📋 **Checklist — Prioridades de arquitetura corporativa para a mudança criptográfica**
> - [ ] Identificar dependências criptográficas entre aplicações, infraestrutura e serviços de terceiros.
> - [ ] Avaliar a capacidade dos sistemas legados de acomodar algoritmos criptográficos alternativos.
> - [ ] Incorporar requisitos resistentes a computação quântica nas aquisições de tecnologia.
> - [ ] Garantir que a infraestrutura tenha poder de processamento, memória e capacidade suficientes para suportar futuros padrões criptográficos.
> - [ ] Desenvolver roadmaps de modernização que levem em conta a complexidade da migração criptográfica.

> ❌ **Anti-padrão — iniciativa de segurança isolada:** tratar o trabalho pós-quântico como um projeto sob responsabilidade exclusiva da equipe de segurança. **Por que as pessoas fazem isso:** a ameaça parece ser um problema de segurança. **Consequência:** as dependências de aplicações, hardware e aquisições continuam ocultas, então a migração fica cara e tardia. **Correção:** tratá-lo como um programa de arquitetura que abrange aplicações, infraestrutura, aquisições e roadmaps.

## Estabelecendo um framework de governança para a migração
O artigo relata que a Australian Signals Directorate recomenda preparar um plano de transição até o fim de 2026 e abandonar a criptografia de chave pública tradicional até o fim de 2030. Esgin alerta contra interpretar os desenvolvimentos recentes como prova de uma ameaça imediata: nenhuma informação pública sugere uma ameaça imediata aos sistemas atualmente implantados. Ele acrescenta, porém, que uma transição completa pode levar anos, dependendo do tamanho e da complexidade do ambiente digital da organização.

### Governança antes da urgência
O cronograma sustenta que a modernização criptográfica deve ser incorporada à governança, ao planejamento de investimentos e aos roadmaps tecnológicos antes que uma migração urgente seja imposta à organização.

> ❌ **Anti-padrão — adiar até a urgência:** esperar por uma ameaça clara para planejar a migração. **Por que as pessoas fazem isso:** a ameaça atual não é imediata e os orçamentos são limitados. **Consequência:** uma migração que pode levar anos passa a ter de ser feita sob pressão. **Correção:** planejar a transição agora, com marcos vinculados às datas do regulador.

### Abordagens criptográficas híbridas
As organizações também podem precisar de abordagens híbridas que combinem mecanismos baseados em pressupostos matemáticos diferentes. Isso é especialmente relevante quando a substituição rápida dos sistemas existentes é impraticável. O artigo apresenta os híbridos como uma opção possível, e não obrigatória.

## Projetando para a mudança contínua
A implicação mais significativa do artigo é que migrar para a criptografia pós-quântica não deve ser uma modernização única. A IA continuará acelerando a pesquisa, e novos padrões continuarão surgindo, então as organizações podem enfrentar mais transições ao longo da vida operacional de seus ativos tecnológicos. O objetivo arquitetural, portanto, é reduzir o custo, a complexidade e o risco operacional de substituir a criptografia, e não apenas adotar uma criptografia mais forte.

### Migração como exercício único
> ❌ **Anti-padrão — migração única:** tratar a mudança para a criptografia pós-quântica como o fim do trabalho. **Por que as pessoas fazem isso:** um projeto de migração concluído é fácil de reportar e de financiar. **Consequência:** o próximo padrão ou a próxima quebra força outra transição cara. **Correção:** tratar a substituibilidade como uma propriedade arquitetural contínua, financiada e revisada ao longo do tempo.

Sakzad coloca de forma direta: a migração para a criptografia pós-quântica não deve ser a única linha de chegada, e poder trocar ferramentas de forma ágil deve ser o verdadeiro objetivo em sistemas do mundo real. O artigo termina dizendo que essa distinção ajuda a moldar uma abordagem resiliente que prioriza a adaptabilidade junto com a proteção.

## 🧠 Modelos mentais
### Agilidade criptográfica como uma peça substituível
**O modelo:** tratar cada mecanismo criptográfico como um componente substituível atrás de uma interface estável, de modo que o algoritmo possa mudar sem mudar os sistemas que o chamam.
**Como aplicar:** ao revisar um sistema, pergunte quanto tempo levaria para substituir seu algoritmo de criptografia e se essa mudança forçaria um redesenho.

### Migração como processo contínuo
**O modelo:** a mudança criptográfica é uma atividade operacional recorrente, e não um projeto com data de término.
**Como aplicar:** inclua a substituição criptográfica no roadmap como uma capacidade recorrente, com orçamento e responsável definidos, em vez de um programa único.

## 🔑 Principais conclusões
- A recomendação central do artigo é a agilidade criptográfica: substituir algoritmos sem redesenhar os sistemas que dependem deles.
- A IA está acelerando a pesquisa em criptoanálise, então as organizações podem precisar trocar criptossistemas rapidamente no futuro.
- "Colher agora, descriptografar depois" significa que dados sensíveis criptografados hoje podem estar em risco antes de qualquer computador quântico existir.
- Hardware e aplicações legadas com criptografia embutida são o caso mais difícil, e comprar hardware desprotegido pode forçar uma substituição cara.
- A Australian Signals Directorate recomenda um plano de transição até o fim de 2026 e o abandono da criptografia de chave pública tradicional até o fim de 2030.
- Uma transição completa pode levar anos, então a governança e o planejamento de investimentos devem começar antes que uma migração urgente seja imposta.
- A migração pós-quântica é um desafio de arquitetura corporativa e não deve ser tratada como um evento único nem como um projeto de segurança isolado.

## 🏗️ Lente de arquitetura
| Aspecto | Neste artigo |
|---|---|
| Domínios do TOGAF | Aplicação e Tecnologia são os principais domínios (dependências de aplicações, aplicações legadas, hardware, capacidade de processamento). Dados são tocados por meio de informações sensíveis criptografadas em risco por ataques do tipo colher agora. Negócio é tocado apenas indiretamente, por meio de governança, planejamento de investimentos e roadmaps. |
| Escopo | Corporativo como um todo. O artigo chama o trabalho pós-quântico de um "desafio de arquitetura em toda a empresa" e se dirige às equipes de arquitetura corporativa. |
| Stakeholders e preocupações | Equipes de arquitetura corporativa (dependências, complexidade de modernização); aquisições (requisitos resistentes a computação quântica, custo do ciclo de vida do hardware); responsáveis por segurança e confiança (autenticação, validação de software); responsáveis por governança e investimento (cronogramas, financiamento). |
| Frameworks e notações | Nenhum citado como framework de arquitetura. NIST (padrões criptográficos) e a Australian Signals Directorate (cronograma de transição) são citados, mas não são notações de arquitetura. |

### Decisões e trade-offs
- **Agilidade criptográfica versus adotar apenas os padrões do NIST:** o artigo recomenda ambos, com a agilidade como propriedade arquitetural que permite que os sistemas mudem novamente no futuro. O custo é o esforço de design e o trabalho de abstração em sistemas que ainda não oferecem suporte a isso.
- **Abordagens criptográficas híbridas:** o artigo sugere combinar mecanismos baseados em pressupostos matemáticos diferentes quando a substituição rápida é impraticável. O custo é a complexidade adicional, que o artigo não quantifica.
- **Requisitos resistentes a computação quântica em aquisições versus comprar hardware como está:** o artigo recomenda exigi-los. O custo é um requisito de compra mais alto agora, contraposto à substituição custosa que o artigo alerta para depois.
- **Começar governança e roadmaps agora versus esperar pela urgência:** o artigo recomenda começar antes que a urgência force o trabalho. O custo é o investimento antes de a ameaça ser imediata, o que Esgin diz que as evidências públicas ainda não mostram.

### Fundamentos nos quais se apoia
- [Arquitetura Empresarial](/pt-br/foundations/enterprise-architecture.md) — o artigo aplica um pensamento de escopo empresarial a um tema de segurança, o que estende o foco do fundamento em estratégia e mudança.
- [Arquitetura](/pt-br/foundations/architecture.md) — a visão do artigo sobre a agilidade como propriedade do design e da evolução combina com o fundamento sobre "princípios de seu projeto e evolução".
- [Domínio de Arquitetura](/pt-br/foundations/architecture-domain.md) — as preocupações do artigo se mapeiam nos domínios de Aplicação e Tecnologia.
- [Arquitetura de Aplicações](/pt-br/foundations/application-architecture.md) — a preocupação do artigo com dependências de aplicações e aplicações legadas.
- [Arquitetura de Tecnologia](/pt-br/foundations/technology-architecture.md) — a preocupação do artigo com hardware, capacidade de processamento, memória e capacidade.

## 🏛️ Para o Kenji
> Esta é a sua interpretação, não a visão de quem escreveu o artigo. A agilidade criptográfica é uma questão de design que você pode levantar em qualquer revisão de arquitetura: quais algoritmos estão fixos no código, quais fornecedores controlam a criptografia e quanto custaria uma substituição. Considerando que hoje é 19 de dezembro de 2026, o marco do plano de transição de fim de 2026 está quase chegando, o que pode valer a pena checar contra qualquer roadmap sob sua responsabilidade. Pergunta: como você mostraria a um comitê de direção o custo da agilidade que você está pedindo?

## 📚 Plano de leitura
### Do artigo
- Nenhum link é citado no corpo do artigo.
### Para ir além
- Padrões de criptografia pós-quântica do NIST — os padrões de base que o artigo recomenda adotar e o que eles especificam.
- Crypto-agility como propriedade de arquitetura — como projetar interfaces para que algoritmos possam ser trocados.
- Criptografia híbrida — como combinar dois esquemas funciona e quando vale o custo.

## 🔗 Conceitos
- [Arquitetura como opções](/pt-br/concepts/architecture/architecture-options.md)
- [Atributos de qualidade e trade-offs](/pt-br/concepts/architecture/quality-attributes.md)
- [Arquitetura de software](/pt-br/concepts/architecture/software-architecture.md)
- [Criptografia](/pt-br/concepts/security/encryption.md)
- [Autenticação vs autorização](/pt-br/concepts/security/authentication-authorization.md)
- [Agilidade criptográfica](/pt-br/concepts/security/cryptographic-agility.md)
- [Criptografia pós-quântica](/pt-br/concepts/security/post-quantum-cryptography.md)
