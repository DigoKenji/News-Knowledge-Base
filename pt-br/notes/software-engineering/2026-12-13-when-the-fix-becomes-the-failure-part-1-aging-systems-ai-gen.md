---
type: Article Summary
title: 'Quando a correção vira a falha, Parte 1: Sistemas legados, código gerado por IA e a disciplina esquecida dos testes de software'
description: A velocidade de mudança superando a capacidade de verificação é o principal risco sistêmico, mais do que apenas os sistemas legados.
resource: https://www.cio.com/article/4257994/when-the-fix-becomes-the-failure-part-1-aging-systems-ai-generated-code-and-the-forgotten-discipline-of-software-testing.html
tags:
- software-engineering
- correlated-failure
- cascading-failure
- blast-radius
- canary-deploy
- software-testing
- verification-tax
- latent-defect
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-13T06:47:00-03:00'
sources:
- resource: https://www.cio.com/article/4257994/when-the-fix-becomes-the-failure-part-1-aging-systems-ai-generated-code-and-the-forgotten-discipline-of-software-testing.html
  title: 'When the fix becomes the failure, Part 1: Aging systems, AI-generated code and the forgotten discipline of software
    testing'
  author: Howard Rubin
status: stable
source_url: https://www.cio.com/article/4257994/when-the-fix-becomes-the-failure-part-1-aging-systems-ai-generated-code-and-the-forgotten-discipline-of-software-testing.html
source: CIO.com
source_type: blog
published: '2026-12-09'
domain: software-engineering
concepts:
- correlated-failure
- cascading-failure
- blast-radius
- canary-deploy
- software-testing
- verification-tax
- latent-defect
selected_by: theme
content: open
complete: 'yes'
lang: pt-br
translation_of: /notes/software-engineering/2026-12-13-when-the-fix-becomes-the-failure-part-1-aging-systems-ai-gen.md
notion_url: https://app.notion.com/p/435baf74172d81638693fb3dbd12e7b7
---

## 🎯 Tese central
Gerar código mais rápido do que ele pode ser testado, integrado e implantado com segurança não resolve o problema do software; apenas acelera as falhas. Por isso, o remédio é a garantia independente restaurada, e não proibir a IA nem manter tecnologias obsoletas.

## 🧭 Por que Rubin escreveu o artigo
Em meados de novembro de 2026, serviços críticos como as comunicações de controle de tráfego aéreo, as operações das companhias aéreas, as transações bancárias e as plataformas de colaboração falharam em sequência rápida, e as autoridades atribuíram a culpa a atualizações em sistemas legados. O artigo aceita essa explicação como plausível, mas argumenta que ela não é um relato adequado da responsabilidade de engenharia. Se a tese estiver certa, a pergunta passa a ser por que os controles de engenharia e de operação deixaram as falhas se espalharem, e se a mudança acelerada por IA está ampliando a distância entre a produção e a verificação.

## Uma nação que consegue gerar código mais rápido do que consegue testar, integrar e implantar esse código com segurança não resolveu o problema do software. Ela o acelerou.

A seção de abertura apresenta a posição de Rubin em cinco afirmações. Autoridades dizem que sistemas antigos foram remendados, atualizados, reconfigurados e conectados a tecnologias mais novas, [com consequências não intencionais](https://www.reuters.com/business/finance/us-intelligence-chief-predicts-more-tech-outages-systems-undergo-upgrades-2026-11-22/). Rubin considera essa explicação plausível e parcialmente apoiada por evidências específicas de cada incidente, mas insiste que uma atualização malsucedida é uma mudança que passou, ou contornou, requisitos, revisão de design, testes de compatibilidade, avaliação de segurança, controle de implantação, monitoramento e planejamento de rollback.

A seção então separa duas perguntas. A primeira é por que sistemas antigos quebraram. A segunda é se a programação assistida por IA, agora rotineira, está produzindo mais código e mais correções do que as equipes humanas conseguem revisar com competência. As evidências justificam preocupação com a segunda pergunta, mas não estabelecem que código escrito por IA causou os incidentes de novembro.

### A explicação dos sistemas legados
Protocolos legados, dependências frágeis, margens de capacidade insuficientes e mudanças no comportamento da rede podem produzir falhas generalizadas sem nenhum ciberataque. Rubin considera essa explicação crível para o conjunto de incidentes de novembro. O artigo não para aí, porque a explicação diz como as falhas aconteceram, mas não por que os controles permitiram que se espalhassem.

### Velocidade de mudança versus capacidade de verificação
O principal risco sistêmico identificado por Rubin é a velocidade de mudança superando a capacidade de verificação. O risco é mais agudo quando novos equipamentos, código, configurações e serviços de fornecedores interagem com ambientes legados pouco compreendidos. O problema não é a mudança em si; é a mudança chegando mais rápido do que pode ser verificada.

### Código gerado por IA como questão em aberto
A IA pode acelerar o desenvolvimento, e Rubin cita pesquisas independentes que encontraram ganhos substanciais na conclusão de tarefas em alguns contextos. As mesmas pesquisas documentam fragilidades de segurança, violações em tempo de execução, achados de revisão e lacunas em testes escritos por agentes. Outros estudos mostram [resultados favoráveis à IA ou nenhuma diferença mensurável](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESEM.2026.93), e por isso o artigo conclui que não existe uma única "taxa universal de bugs da IA".

O remédio não é banir a IA nem preservar tecnologias obsoletas. É restaurar a garantia independente de engenharia, os testes de ponta a ponta, a implantação controlada e a responsabilização econômica pelas falhas.

## O que de fato falhou: separando incidentes de narrativas

O conjunto de eventos de 12 a 17 de novembro envolveu mecanismos diferentes, e as evidências não estão igualmente maduras para cada um. Rubin se recusa a tratar o conjunto como um único evento de causa comum comprovado. A tabela separa as causas divulgadas das questões em aberto, com base no material oficial da FAA, em reportagens da Reuters e na [análise de incidentes da Cloud Security Alliance](https://labs.cloudsecurityalliance.org/research/csa-research-note-november-outage-cluster-correlated-fragili/).

| Serviço / datas | Mecanismo divulgado publicamente | O que isso estabelece — e o que não estabelece |
|---|---|---|
| FAA • nov. 13 | Novo trabalho de roteadores em El Dorado, AR, e instabilidade envolvendo um site em Amarillo, Texas; tentativas excessivas de conexão inundaram equipamentos de telecomunicações legados. | Um forte sinal de integração legada e controle de mudanças; não é evidência de código gerado por IA ou de ataque. A FAA relatou instabilidade em 17 de 22 centros de controle de rota. |
| Microsoft 365 • nov. 12–13 | Defeito latente relatado em servidores de gateway, vindo de uma atualização anterior, exposto durante tráfego de failover. | Um defeito de software plausível e uma interação entre o caminho de resiliência e o defeito; não é uma falha comprovada de escrita por IA em novembro. |
| Workday • nov. 13–14 | Manutenção/testes de recuperação de desastres relatados conectaram serviços inesperadamente a bancos de dados de produção. | Um teste de infraestrutura de recuperação tornou-se um risco operacional. |
| JPMorgan Chase • nov. 16 | A empresa atribuiu a interrupção de transações a um bug de software em sistemas de hardware locais. | Evidência de uma falha interna relacionada a software; nenhuma determinação pública sobre a proveniência por IA. |
| United Airlines • nov. 16 | Interrupção tecnológica em voos de partida; a reportagem cita um problema no sistema de peso e balanceamento. | Evento operacional separado da companhia aérea; nenhuma ligação demonstrada com a falha da FAA. |
| Apple • nov. 17 | A empresa citou uma atualização interna que afetou alguns serviços. | Compatível com uma falha relacionada a mudança, mas a causa raiz pública detalhada continua limitada. |
| Rede da NSA • nov. 17 | Degradação relatada durante manutenção programada, com correções de segurança citadas na cobertura. | Uma atribuição interna de manutenção; os detalhes permanecem limitados e não foram comprovados de forma independente como um defeito de código gerado por IA. |

Nota de interpretação: alguns detalhes refletem declarações preliminares de empresas ou reportagens secundárias, e não análises técnicas post-mortem concluídas. Nem o momento nem a simultaneidade são evidência de coordenação. A FAA distingue explicitamente a substituição rotineira de roteadores do seu programa mais amplo de modernização.

### Lendo a coluna da direita da tabela
A coluna da direita é onde a disciplina de Rubin aparece. A linha da FAA é um forte sinal de integração legada e de controle de mudanças, mas não é evidência de código gerado por IA ou de ataque. A linha da Microsoft 365 é um defeito plausível interagindo com o caminho de resiliência, e não uma falha comprovada de escrita por IA. As linhas da Apple e da NSA se encaixam em uma falha relacionada a mudança, mas o detalhe público da causa raiz é escasso.

### Infraestrutura de recuperação como risco
A linha da Workday relata que a manutenção ou os testes de recuperação de desastres conectaram serviços inesperadamente a bancos de dados de produção. A lição é que um teste de infraestrutura de recuperação tornou-se, por si só, um risco operacional.

> 🔎 Contexto adicional: Recuperação de desastres (DR, do inglês *disaster recovery*) é o conjunto de procedimentos e infraestrutura usados para restaurar um serviço após uma falha grave, muitas vezes por meio de uma réplica ou de um site de backup.

### Atribuição de causa raiz com evidências incompletas
Várias linhas se apoiam em declarações de empresas ou na cobertura da imprensa, e não em post-mortems concluídos. Rubin trata essa lacuna como motivo para cautela, não como prova em nenhum sentido. Uma coincidência de datas não mostra coordenação, e uma explicação oficial não isenta as falhas de escrutínio.

## Sistemas legados são uma explicação plausível? Com certeza. Ela é suficiente? Não

O artigo identifica quatro riscos distintos que podem produzir o mesmo apagão.

### Falha de compatibilidade
Um novo componente pode se comportar de forma compatível com os padrões e, ainda assim, sobrecarregar equipamentos antigos, ou expor premissas que nunca foram documentadas. Rubin observa que uma substituição de roteador, uma mudança de configuração, uma transição de protocolo ou uma atualização de firmware pode ter consequências maiores do que uma nova funcionalidade de aplicação.

### Defeitos latentes ativados por carga
Código que funciona em condições normais pode falhar durante picos de tráfego, failover, retentativas, partições de rede ou combinações incomuns de dados. O defeito pode ter meses, enquanto o evento que o dispara é novo.

### Mecanismos de resiliência quebrados
Testes de recuperação de desastres, replicação, serviços de backup e failover automatizado podem causar uma cascata por conta própria quando compartilham dependências, credenciais, bancos de dados ou planos de gerenciamento com a produção.

### Falha de coordenação de mudanças
A atualização de um único fornecedor pode afetar centenas de organizações a jusante. Mudanças aprovadas individualmente podem ser inseguras quando combinadas, e o teste de um componente não é um teste de todo o ambiente operacional.

> ❌ **Anti-padrão — aprovação de componente como prova de sistema:** cada mudança é aprovada com base nos próprios testes, e a combinação nunca é exercitada. **Por que as pessoas fazem isso:** cada mudança passa na sua própria revisão, então parece segura isoladamente. **Consequência:** mudanças aprovadas interagem de formas que nenhuma revisão isolada viu, e a falha aparece apenas no nível do sistema como um todo. **Correção:** testar o ambiente combinado, incluindo as interfaces entre fornecedores e componentes legados.

### O caso da FAA
A FAA afirmou que sua rede legada se tornou instável em meio a [cerca de 1.000 tentativas de conexão a cada quatro a cinco segundos](https://www.faa.gov/newsroom/nationwide-ground-stop-questions-and-answers). A instabilidade afetou 17 de 22 centros de controle de rota. As operações se estabilizaram depois que os sites foram isolados e uma função de broadcast de roteadores foi desativada como precaução. Rubin lê isso como um problema de integração e contenção em toda a rede, que merece um post-mortem técnico completo. Por si só, isso não estabelece se havia um bug de código-fonte.

> 🔎 Contexto adicional: Centros de controle de rota (en-route) são as instalações da FAA que gerenciam aeronaves no espaço aéreo entre a saída e as áreas terminais de chegada.

### Antigo não é o mesmo que sem gestão
Algumas plataformas com décadas de existência são altamente confiáveis porque sua disciplina de mudança e seu comportamento operacional são bem compreendidos. Um sistema recém-lançado pode ser frágil se suas dependências, modos de falha e procedimentos de release forem mal governados. Idade é um fator de risco, não um diagnóstico completo de causa raiz.

## Onde a programação com IA entra na equação de risco

Assistentes de programação com IA podem escrever funções, refatorar código, propor correções, gerar infraestrutura como código, configurar pipelines e rascunhar testes. Eles são aceleradores úteis, mas a preocupação do artigo está em como sua produção encontra um ambiente corporativo real.

### Produtividade não é confiabilidade
Um [estudo de campo randomizado com 4.867 desenvolvedores em três empresas](https://pubsonline.informs.org/doi/10.1287/mnsc.2025.00535) encontrou aproximadamente 26% mais tarefas concluídas entre os desenvolvedores com acesso a assistentes de programação. Rubin trata isso apenas como evidência de produtividade. Não é prova de segurança ou confiabilidade superiores.

### Mudanças plausíveis que falham em um ambiente específico
O perigo não é que toda linha gerada por IA seja pior do que código humano. Uma mudança convincente, compilável e superficialmente correta pode esconder defeitos de segurança ou operacionais que só aparecem quando ela é integrada a um ambiente específico. Modelos de IA não sabem automaticamente quais interfaces legadas não são documentadas, quais salvaguardas foram adicionadas após um incidente anterior, ou como a falha em uma usina, rede, banco ou centro de controle se propaga para outro.

> ❌ **Anti-padrão — compilação como evidência de correção:** tratar uma mudança que compila e parece correta como uma mudança segura para implantar. **Por que as pessoas fazem isso:** uma saída limpa é rápida de aceitar e difícil de questionar linha por linha. **Consequência:** defeitos específicos do ambiente chegam à produção sem serem detectados. **Correção:** integrar e testar no ambiente-alvo, com revisão humana e verificação de segurança independente.

### Guardrails e a saída padrão do modelo
Ferramentas de IA podem ser instruídas a seguir práticas de codificação segura e ser verificadas com ferramentas de segurança. Rubin enfatiza que a saída padrão do modelo não equivale à conformidade com as orientações do NIST, ao modelo de ameaças de uma organização ou aos seus controles operacionais exatos. Guardrails, especificações contextuais, bibliotecas seguras, revisão humana e verificação de segurança independente fazem uma diferença mensurável.

### Produção mais rápida sem capacidade de verificação
Rubin chama de a tentação organizacional mais preocupante o uso de IA para acelerar a produção enquanto a organização de testes, o comitê de mudanças, o laboratório de desempenho e a capacidade de resposta a incidentes permanecem essencialmente inalterados. Isso muda a economia de produzir software, mas não necessariamente a economia da confiabilidade do software.

> ❌ **Anti-padrão — acelerar apenas a produção:** adicionar geração impulsionada por IA enquanto a verificação, a aprovação de mudanças e a capacidade de incidentes permanecem fixas. **Por que as pessoas fazem isso:** o ganho de produção é visível e imediato, enquanto o custo aparece depois, na forma de falhas. **Consequência:** o sistema aceita mais mudanças do que consegue verificar, e a confiabilidade não melhora com a produção. **Correção:** escalar a verificação e a governança de mudanças na mesma proporção da taxa de mudanças geradas, ou aceitar o risco explicitamente.

## O que aconteceu com os bons e velhos testes de software?

A engenharia de software já sustentou que escrever o programa era apenas o começo. Alguém precisava provar, em condições exigentes, que o programa fazia o que deveria, não fazia o que era proibido, sobrevivia a entradas anormais e não comprometia outros sistemas. Os humanos eram imperfeitos nisso, mas o desafio independente, os critérios de aceitação explícitos, a configuração controlada e a aprovação formal eram salvaguardas centrais.

### Julgamento independente nos testes
Os testes automatizados modernos são indispensáveis, e os testes conduzidos por humanos não são um substituto nostálgico para eles. Os testes conduzidos por humanos são o julgamento independente que decide o que deve ser testado, o que uma falha significa e qual risco é inaceitável. A IA pode ajudar a criar testes, mas não pode se tornar a única autora, executora e juíza da mesma release, especialmente em ambientes de segurança crítica.

> ❌ **Anti-padrão — IA como única autora, executora e juíza:** um único processo impulsionado por IA escreve os testes, os executa e decide que a release está pronta. **Por que as pessoas fazem isso:** é o caminho mais barato para um pipeline verde. **Consequência:** ninguém independente da mudança questiona suas premissas. **Correção:** manter uma parte independente que define os critérios de aceitação e tem autoridade de aprovação.

### A pilha de garantias que sistemas críticos ainda precisam
Rubin lista as camadas que sistemas críticos ainda precisam:

> 📋 **Checklist — A pilha de garantias que sistemas críticos ainda precisam**
> - [ ] **Requisitos e análise de perigos:** definir as condições de negócio, segurança, cibersegurança e continuidade antes de construir a mudança; enumerar explicitamente os resultados inaceitáveis.
> - [ ] **Revisão independente de design e código:** engenheiros experientes examinam arquitetura, premissas, dependências, fluxos de dados, operações privilegiadas e interações com componentes mais antigos.
> - [ ] **Testes unitários, de integração, de contrato e de regressão:** verificar não apenas uma função individual, mas as interfaces, o comportamento histórico, as regras de identidade e autorização, e a compatibilidade entre fornecedores.
> - [ ] **Testes de segurança:** análise estática, verificações de dependências e da cadeia de suprimentos de software, varredura de segredos, teste dinâmico de aplicações, testes adversariais e revisão da correção de vulnerabilidades.
> - [ ] **Testes orientados a falhas:** stress, soak, injeção de falhas, tempestades de pacotes, failover, cenários de split-brain, entradas malformadas, conectividade parcial e recuperabilidade; testar o desempenho em picos de tráfego realistas.
> - [ ] **Engenharia de release:** ambientes de staging representativos, artefatos aprovados e congelados, autorização independente de implantação, rollout canário, monitoramento em tempo real, condições de parada explícitas e rollback testado.
> - [ ] **Aprendizado operacional:** análise de causa raiz sem culpados, mas com responsabilização; análise de escape de defeitos, reteste independente das correções e incorporação das lições nos gates de release futuros.

> 🔎 Contexto adicional: Split-brain é uma falha na qual partes particionadas de um sistema acreditam, cada uma, que são a cópia autoritativa, e por isso aceitam mudanças conflitantes.

### Testes de interface e de carga para infraestrutura legada
Para infraestrutura legada, os testes de interface e de carga podem importar mais do que o gerador de código. Um patch de software pode ser tecnicamente seguro e, ainda assim, operacionalmente destrutivo, e um roteador pode se comportar exatamente como configurado e ainda ser incompatível com um sistema legado. Nem a análise estática de código nem a taxa de aprovação de testes unitários estabelecem a resiliência em escala nacional.

> ❌ **Anti-padrão — tomar testes aprovados como evidência de resiliência:** tratar uma alta taxa de aprovação em testes unitários ou uma análise estática limpa como prova de que o sistema sobreviverá a condições reais. **Por que as pessoas fazem isso:** esses sinais são automáticos e fáceis de reportar. **Consequência:** falhas em interfaces, carga e interação com sistemas legados ficam invisíveis até a produção. **Correção:** adicionar testes de interface, de carga e orientados a falhas que exercitem o ambiente real.

A seção termina com o plano de Rubin. Na [Parte 2 desta série em duas partes](https://www.cio.com/article/4258003/when-the-fix-becomes-the-failure-part-2-an-integrity-compact-for-ai-era-modernization.html), Rubin esboça um caminho a seguir, incluindo dez requisitos para qualquer operador de infraestrutura crítica, grande banco, provedor de tecnologia em escala nacional ou agência que implante mudanças de alto impacto.

## 🧠 Modelos mentais
### Velocidade de mudança versus capacidade de verificação
**O modelo:** o risco sobe quando a mudança chega mais rápido do que pode ser verificada, e as falhas mais perigosas vêm de combinações de mudanças que, cada uma, passou isoladamente.
**Como aplicar:** antes de expandir a geração de código ou de configuração, compare a vazão das revisões, dos testes e dos gates de release com a taxa de mudanças que eles precisam absorver.

### Idade é um fator de risco, não um diagnóstico
**O modelo:** um sistema antigo pode ser altamente confiável e um novo, frágil; a idade diz algo sobre exposição, mas não sobre causa.
**Como aplicar:** antes de culpar a idade por uma falha, pergunte quais são suas dependências, seus modos de falha e seus procedimentos de release, e se eles foram governados.

### Um teste de componente não é um teste de sistema
**O modelo:** um componente pode passar em todos os testes e, ainda assim, ser destrutivo no ambiente em que se encaixa, e um patch seguro pode ser operacionalmente prejudicial.
**Como aplicar:** teste interfaces, carga e combinações de mudanças entre fornecedores e componentes legados, e não apenas o componente isoladamente.

## 🔑 Principais conclusões
- Uma atualização malsucedida é uma mudança que passou, ou contornou, os controles. A pergunta de Rubin é por que esses controles permitiram que a falha se espalhasse.
- Quatro riscos distintos (falha de compatibilidade, defeitos latentes ativados por carga, mecanismos de resiliência quebrados e falha de coordenação de mudanças) podem, cada um, produzir o mesmo apagão.
- No caso da FAA, cerca de 1.000 tentativas de conexão a cada quatro a cinco segundos desestabilizaram 17 de 22 centros de controle de rota, e as operações se estabilizaram depois que os sites foram isolados e uma função de broadcast de roteadores foi desativada.
- O estudo de campo com 4.867 desenvolvedores encontrou aproximadamente 26% mais tarefas concluídas. Rubin trata isso como evidência de produtividade, e não como prova de segurança ou confiabilidade.
- Acelerar a produção enquanto a organização de testes, o comitê de mudanças e a capacidade de incidentes permanecem inalterados muda a economia da produção, não necessariamente a economia da confiabilidade.
- Nem a análise estática de código nem a taxa de aprovação de testes unitários estabelecem a resiliência em escala nacional; para infraestrutura legada, os testes de interface e de carga podem importar mais.
- O remédio é restaurar a garantia independente de engenharia, os testes de ponta a ponta, a implantação controlada e a responsabilização econômica pelas falhas, e não banir a IA nem preservar tecnologias obsoletas.

## 🏛️ Para o Kenji
Esta é a minha interpretação, não a de Rubin. No trabalho de um arquiteto, os quatro riscos se mapeiam diretamente em revisões de arquitetura: dependências compartilhadas entre caminhos de recuperação e produção, mudanças de fornecedores com grande raio de explosão e interfaces com componentes legados não documentados. A questão em aberto é se a sua governança tem um verificador independente com autoridade para interromper uma release, e se a capacidade desse verificador cresce na mesma proporção da mudança assistida por IA.

## 📚 Plano de leitura
### Do artigo
- [Perguntas e respostas sobre a parada nacional da FAA](https://www.faa.gov/newsroom/nationwide-ground-stop-questions-and-answers) — o relato primário da FAA sobre a instabilidade da rede legada e sua contenção.
- [Reportagem da Reuters sobre falhas tecnológicas e atualizações de sistemas](https://www.reuters.com/business/finance/us-intelligence-chief-predicts-more-tech-outages-systems-undergo-upgrades-2026-11-22/) — a explicação oficial que Rubin aceita como plausível, mas insuficiente.
- [Nota de pesquisa da Cloud Security Alliance sobre o conjunto de incidentes de novembro](https://labs.cloudsecurityalliance.org/research/csa-research-note-november-outage-cluster-correlated-fragili/) — a análise de incidentes por trás da tabela e suas questões em aberto.
- [Artigo da Dagstuhl ESEM 2026](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESEM.2026.93) — um dos estudos que mostram resultados favoráveis à IA ou nenhuma diferença.
- [Estudo de campo randomizado com 4.867 desenvolvedores](https://pubsonline.informs.org/doi/10.1287/mnsc.2025.00535) — a fonte do número de 26% de conclusão de tarefas.
- [Parte 2 desta série em duas partes](https://www.cio.com/article/4258003/when-the-fix-becomes-the-failure-part-2-an-integrity-compact-for-ai-era-modernization.html) — os dez requisitos para operadores que implantam mudanças de alto impacto.

### Para se aprofundar
- Orientações do NIST para desenvolvimento seguro de software — o artigo cita o NIST sem link e o usa como referência para a codificação segura assistida por IA.
- Injeção de falhas e experimentos de caos em sistemas integrados a legados — uma forma prática de testar os itens orientados a falhas da pilha de garantias.

## 🔗 Conceitos
- [Falha correlacionada](/pt-br/concepts/backend-systems/correlated-failure.md)
- [Falha em cascata](/pt-br/concepts/backend-systems/cascading-failure.md)
- [Raio de explosão](/pt-br/concepts/software-engineering/blast-radius.md)
- [Canary / blue-green deploy](/pt-br/concepts/software-engineering/canary-deploy.md)
- [Testes de software](/pt-br/concepts/software-engineering/software-testing.md)
- [Imposto de verificação](/pt-br/concepts/software-engineering/verification-tax.md)
- [Defeito latente](/pt-br/concepts/software-engineering/latent-defect.md)
