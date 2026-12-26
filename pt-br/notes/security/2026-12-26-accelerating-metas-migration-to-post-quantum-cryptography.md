---
type: Article Summary
title: Acelerando a migração da Meta para criptografia pós-quântica
description: "A Meta argumenta que a criptoanálise recente assistida por IA justifica acelerar a migração para criptografia pós-quântica híbrida, abrangendo a autenticação e não apenas a criptografia."
resource: https://engineering.fb.com/2026/12/21/security/accelerating-metas-migration-to-post-quantum-cryptography/
tags:
- security
- security-foundations
- post-quantum-cryptography
- encryption
- cryptographic-agility
- authentication-authorization
- store-now-decrypt-later
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-26T06:47:00-03:00'
sources:
- resource: https://engineering.fb.com/2026/12/21/security/accelerating-metas-migration-to-post-quantum-cryptography/
  title: Accelerating Meta’s Migration to Post-Quantum Cryptography
  author: Rafael Misoczki, Forrest Mertens
status: stable
source_url: https://engineering.fb.com/2026/12/21/security/accelerating-metas-migration-to-post-quantum-cryptography/
source: Meta Engineering
source_type: blog
published: '2026-12-21'
domain: security
subdomain: security-foundations
concepts:
- post-quantum-cryptography
- encryption
- cryptographic-agility
- authentication-authorization
- store-now-decrypt-later
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/442baf74172d81899330e00c1e2a9a20
lang: pt-br
translation_of: /notes/security/2026-12-26-accelerating-metas-migration-to-post-quantum-cryptography.md
---

# Acelerando a migração da Meta para criptografia pós-quântica

## 🎯 Tese central
A Meta está acelerando sua transição da criptografia de chave pública apenas clássica para uma proteção pós-quântica validada, trazendo a autenticação para junto da criptografia, com as mitigações planejadas concluídas até o fim de 2027.

## 🧭 Por que o artigo foi escrito
A Meta começou o trabalho em pós-quântica há anos, mas a criptoanálise recente assistida por IA reduziu a margem de segurança dos algoritmos padrão já implantados, o que o texto lê como motivo para rever quanto tempo a migração pode levar. Se a tese estiver certa, um marco quântico distante não pode mais ser o único gatilho para agir, e as assinaturas e os sistemas de confiança precisam avançar no mesmo cronograma da criptografia.

## Resumo inicial
O artigo abre com uma lista curta de pontos que não tem título. A Meta está acelerando sua transição da criptografia de chave pública apenas clássica para uma proteção pós-quântica validada. As mitigações planejadas devem estar concluídas até o fim de 2027, com sistemas e produtos críticos tratados imediatamente. Parte do trabalho já está em produção: a conexão entre os apps do WhatsApp e os servidores de mensagens usa proteção pós-quântica híbrida na camada de transporte. Avançar mais rápido também significa tratar a autenticação junto com a criptografia, impedir novas dependências exclusivamente clássicas e testar o caminho de segurança completo com parceiros de produto e de infraestrutura em toda a Meta.

### Criptografia pós-quântica (PQC)
A criptografia de chave pública cumpre dois papéis: ajuda a estabelecer os segredos usados para criptografar dados e ajuda a verificar identidades e assinaturas. A criptografia pós-quântica é a família de algoritmos projetada para manter os dois papéis seguros contra um computador quântico suficientemente capaz. O artigo descreve esse computador como algo previsto para o futuro, não algo que existe hoje. A direção da Meta é usar PQC padronizada pelo NIST por meio de implementações híbridas revisadas. A palavra *vetted* (validada) no resumo importa: o objetivo é um algoritmo que tenha sido revisado, não simplesmente um mais novo.

### Proteção híbrida
Um híbrido combina um algoritmo clássico com um pós-quântico, de modo que a proteção sobreviva enquanto pelo menos um dos componentes continuar seguro. A conexão de transporte do WhatsApp é o exemplo trabalhado, e o artigo diz que a implantação também começou dentro da criptografia de ponta a ponta do WhatsApp. O termo se repete ao longo de todo o artigo, então seu significado deve ser fixado aqui. A preferência do artigo é implantar híbridos, com um único algoritmo pós-quântico usado sozinho apenas onde um híbrido não puder ser suportado.

### Dependências apenas clássicas
Uma dependência apenas clássica é qualquer coisa que ainda dependa somente de algoritmos clássicos de chave pública. O artigo cita impedir novas dependências como uma das três coisas que tornam a migração mais rápida possível. O plano de migração do artigo trata de aposentar os caminhos apenas clássicos que já existem, e impedir novos evita que essa lista continue crescendo.

## Por que estamos acelerando
O artigo apresenta dois gatilhos. O primeiro é a preocupação de longa data de que um computador quântico suficientemente capaz possa um dia quebrar os algoritmos clássicos de chave pública que cumprem os dois papéis descritos acima, e é por isso que a Meta começou o trabalho em PQC há anos. O segundo é mais recente: laboratórios de IA avançaram na compreensão do custo computacional de quebrar esses sistemas. O texto é cuidadoso quanto ao que isso significa. Nas palavras do artigo, "While this doesn't mean such strategies can currently break encryption" (algo como "isso não significa que essas estratégias possam quebrar a criptografia hoje"), os dois desenvolvimentos juntos são um motivo para rever quanto tempo reservar à migração, em vez de tratar um marco quântico distante como o único gatilho para agir.

### Criptografia de chave pública
A criptografia de chave pública usa um par de chaves, de modo que a metade pública pode ser compartilhada enquanto a metade privada permanece secreta. Na formulação do artigo, ela tem dois papéis, ambos em risco diante de um computador quântico futuro: estabelecer os segredos para a criptografia e verificar identidades e assinaturas. Como os dois papéis importam, o artigo argumenta que a criptografia sozinha não basta, como explicam as seções posteriores sobre autenticação.
> 🔎 Contexto adicionado: a descrição do par de chaves é contexto geral, não uma afirmação do artigo.

### Criptoanálise assistida por IA
> 🔎 Contexto adicionado: criptoanálise é o estudo de como quebrar sistemas criptográficos. Seus resultados afetam quanta margem de segurança um algoritmo mantém.

O artigo relata que laboratórios de IA fizeram progresso significativo na compreensão do custo computacional de quebrar esses sistemas, o que reduz a margem de segurança dos algoritmos criptográficos padrão já implantados. As respostas citadas no artigo apontam na mesma direção. A declaração conjunta de ONCD, NSA e CISA diz que essas questões "do not present an immediate and widespread threat to that cryptography" (algo como "não representam uma ameaça imediata e generalizada a essa criptografia"). A declaração conjunta Anthropic-OpenAI reconhece descobertas que afetam "some cryptography currently in use" (algo como "alguma criptografia atualmente em uso") e pede uma modernização mais rápida. A avaliação independente do CIRG sobre a pesquisa de reticulados da Anthropic conclui que o ataque quântico relatado é impraticável com os parâmetros atuais de ML-KEM e ML-DSA, e recomenda continuar a migração.

> ❌ **Antipadrão — um marco quântico distante como único gatilho:** programar a migração criptográfica apenas em torno da chegada de um computador quântico capaz. **Por que as pessoas fazem isso:** o artigo não diz; ele apresenta o marco como o padrão implícito. **Consequência:** o cronograma não responde quando a margem de segurança dos algoritmos atuais muda. **Correção:** rever quanto tempo a migração pode levar conforme surgem novas evidências, e começar o trabalho agora.

### PQC padronizada pelo NIST
A migração da Meta usa algoritmos pós-quânticos padronizados pelo NIST, entregues como implementações híbridas revisadas. O artigo cita dois deles: ML-KEM, que ajuda a estabelecer chaves de criptografia, e ML-DSA, que oferece assinaturas digitais. O ponto do artigo é que a direção não mudou; o que mudou foi o ritmo.

## Criptografia e autenticação precisam de atenção
A criptografia tem sido a prioridade até agora. A razão é que um atacante pode coletar tráfego criptografado hoje e tentar descriptografá-lo depois. O artigo também afirma que essa exposição não pode ser desfeita apenas atualizando o sistema depois que os dados foram registrados. Os desenvolvimentos recentes, porém, mostram que a autenticação também precisa de trabalho imediato.

### Armazenar agora, descriptografar depois (SNDL)
SNDL é um ataque em que um adversário registra o tráfego criptografado agora e o descriptografa quando uma capacidade futura permitir. A ameaça diz respeito a dados que já existem. Uma atualização futura do sistema não alcança o tráfego capturado antes dela. É por isso que o artigo coloca a criptografia em primeiro lugar. O SNDL se aplica a qualquer dado cuja confidencialidade precise durar mais do que os algoritmos clássicos que o protegem.

> ❌ **Antipadrão — atualizar depois do fato:** presumir que mover o sistema para uma criptografia nova, no futuro, protegerá dados já registrados sob os algoritmos antigos. **Por que as pessoas fazem isso:** o artigo não diz; isso está implícito em tratar a migração como um evento futuro. **Consequência:** o tráfego capturado antes da atualização continua exposto, e o artigo afirma que isso não pode ser desfeito. **Correção:** levar os caminhos de criptografia para a proteção híbrida cedo, já que dados registrados não podem ser protegidos retroativamente.

### Autenticação: certificados, credenciais e assinaturas de software
A autenticação decide em quem um sistema confia e quais ações ou atualizações ele aceita. Ela é carregada por certificados, credenciais e assinaturas de software. O ponto central do artigo é que proteger a troca de uma chave de criptografia não protege a identidade do outro lado. Uma conexão criptografada híbrida ainda pode depender de um certificado apenas clássico, de modo que o canal fica protegido, mas a identidade do par não.

> ❌ **Antipadrão — proteger a troca de chaves e parar por aí:** tratar uma conexão criptografada como totalmente protegida assim que a troca de chaves é híbrida. **Por que as pessoas fazem isso:** o artigo não diz; a camada de criptografia é a parte que ele nomeia como prioridade existente. **Consequência:** a identidade do outro lado continua apoiada em confiança apenas clássica. **Correção:** trazer a migração de assinaturas e de sistemas de confiança para junto da criptografia, como faz o plano do artigo.

### Âncoras de confiança em hardware de longa duração
Uma âncora de confiança embutida em um dispositivo pode ser muito mais difícil de trocar do que uma biblioteca em um serviço. O artigo dá atenção especial ao hardware de longa duração por esse motivo. Autoridades certificadoras, assinatura apoiada em hardware, distribuição de software e mecanismos de recuperação compartilham dependências, e o artigo diz que elas precisam ser tratadas cedo.

## Por que híbridos e agilidade continuam centrais
Híbridos ajudam a resistir ao enfraquecimento de um algoritmo, e a agilidade ajuda a agir sobre ele. O artigo descreve um híbrido revisado como aquele que combina algoritmos clássicos e pós-quânticos, de modo que a proteção sobreviva enquanto pelo menos um componente continue seguro. Para assinaturas compostas, os dois componentes precisam ser verificados. Quando um caso de uso não suporta um híbrido, o artigo diz que um algoritmo pós-quântico usado sozinho pode ser o caminho certo, e que isso pode ocorrer em algumas implantações de PKI.

### Agilidade criptográfica
Agilidade criptográfica significa projetar sistemas de forma que os algoritmos possam mudar sem reconstruir a aplicação inteira. O artigo lista os habilitadores: APIs compartilhadas, formatos versionados, consumidores compatíveis e rotação gerenciada de chaves. Essa flexibilidade também permite à Meta adotar algoritmos baseados em fundamentos matemáticos diferentes.

### HQC e SLH-DSA
O artigo cita mais dois esquemas. HQC é um esquema de estabelecimento de chaves não baseado em reticulados, selecionado pelo NIST para padronização contínua. SLH-DSA é um esquema de assinatura digital padronizado baseado em hash.
> 🔎 Contexto adicionado: um esquema de assinatura baseado em hash obtém sua segurança das propriedades das funções de hash, o que difere dos problemas de reticulados em que o ML-DSA se apoia.

## O que torna a migração mais rápida possível
O artigo diz que vários anos de trabalho das equipes de criptografia, de infraestrutura de desenvolvimento e de produto tornaram a migração viável na escala da Meta. O resultado declarado é que as equipes conseguem encontrar o que precisa mudar, adotar uma implementação revisada e verificar se a nova proteção está de fato em uso.

### Inventário de PQC
O inventário de PQC examina a base de código todos os dias em busca de novos usos de RSA e criptografia de curvas elípticas. Ele transforma achados acionáveis em tarefas de migração para as equipes responsáveis. Cada tarefa aponta para o código que precisa mudar e, quando existe uma substituição gerenciada, explica como migrar para um híbrido validado. O inventário mostra onde a criptografia aparece no código, enquanto o monitoramento criptográfico relatado no post de 2024 da Meta mostra como ela é usada em produção. Juntos, eles mostram o que ainda precisa migrar.

### Padrões pós-quânticos para novas chaves
Quando as equipes criam uma nova chave assimétrica para criptografia de chave pública ou assinatura no armazenamento interno de chaves, a configuração padrão agora seleciona um híbrido revisado. As equipes não precisam optar por isso nem escolher um algoritmo por conta própria.

### Endurecendo sistemas que ainda não podem trocar
Alguns sistemas não podem migrar para PQC híbrida imediatamente, como um navegador, um módulo de hardware ou um serviço de parceiro que ainda não suporta a substituição. Quando faz sentido, a Meta move esses sistemas de curvas elípticas menores, como P-256, para maiores, como P-384. Isso eleva o custo computacional dos ataques clássicos conhecidos, mas o artigo diz que não se trata de uma solução de longo prazo.

> ❌ **Antipadrão — curvas clássicas maiores como estado final:** passar de P-256 para P-384 e tratar o sistema como protegido. **Por que as pessoas fazem isso:** o artigo não diz; é um passo prático para sistemas que ainda não podem adotar PQC híbrida. **Consequência:** o custo dos ataques clássicos conhecidos sobe, mas o artigo não considera isso uma solução de longo prazo. **Correção:** usar a curva maior apenas onde a PQC híbrida ainda não é possível, e migrar para um híbrido assim que a substituição tiver suporte.

### Mudanças de algoritmo durante a rotação de chaves
Para os usos suportados, as equipes podem trocar de algoritmo pelo mesmo fluxo que usam para rotacionar uma chave, em vez de construir uma implantação separada. Elas podem testar a nova chave com um conjunto selecionado de chamadores antes de passar todos para ela.

### Orientação em agentes de código e revisão de código
Agentes de código com IA recebem orientação de PQC enquanto desenvolvem sistemas novos. Revisores de código sinalizam nova criptografia de chave pública apenas clássica quando uma mudança é enviada para revisão. Eles apontam para alternativas híbridas gerenciadas e, quando aplicável, sugerem mudanças de código e explicam como fazer a troca.

> ❌ **Antipadrão — novo código de chave pública apenas clássico:** introduzir criptografia de chave pública clássica nova em um sistema novo. **Por que as pessoas fazem isso:** o artigo não diz por quê. **Consequência:** o artigo trata essas dependências como algo a ser evitado, porque cada uma adiciona trabalho de migração depois. **Correção:** escrever o código novo sobre um híbrido gerenciado, que agentes de código e revisores estão configurados para sugerir.

### Proteção híbrida já em produção
A Meta revisou a criptografia de chave pública clássica em uso e definiu um plano de migração em fases com base no risco de exploração, no dano irreversível e nas dependências. As equipes agora atualizam os serviços que criptografam, descriptografam, assinam ou verificam com essas chaves, para que possam adotar a proteção híbrida validada e aposentar os caminhos apenas clássicos que ela substitui. A conexão de mensagens do WhatsApp já é híbrida na camada de transporte. A implantação da criptografia de ponta a ponta híbrida começa com mensagens individuais em celular e na web, com mais superfícies e plataformas previstas para o primeiro semestre de 2027.

## Um modelo de longo prazo para proteger nossos serviços
O artigo chama a habilitação de PQC apenas do primeiro marco de uma abordagem em fases para proteger os sistemas e serviços da Meta. Ele também observa que a Meta é apenas parte da infraestrutura digital que sustenta a vida moderna.

### Proteção em fases
O artigo baseia seu plano de migração em fases no risco de exploração, no dano irreversível e nas dependências. Ele não lista o conteúdo de cada fase, e apresenta a abordagem como um modelo de longo prazo, e não como um projeto único.

### Órgãos de padronização e parceiros da indústria
A Meta continuará trabalhando com órgãos de padronização e parceiros da indústria para destravar a adoção e tornar a proteção pós-quântica híbrida mais fácil de implantar. Um exemplo é seu trabalho com a Post-Quantum Cryptography Alliance (PQCA), da Linux Foundation, que a Meta patrocina desde 2024.

## 🧠 Modelos mentais

### Híbrido como seguro contra o enfraquecimento de um algoritmo
**O modelo:** híbridos nos ajudam a resistir ao enfraquecimento de um algoritmo, porque a proteção sobrevive enquanto pelo menos um componente continua seguro.
**Como aplicar:** em novas proteções, combine um algoritmo clássico com um pós-quântico, e verifique os dois componentes de assinaturas compostas.

### Agilidade como capacidade de agir
**O modelo:** a agilidade nos ajuda a agir diante de um enfraquecimento, porque os algoritmos podem mudar sem reconstruir a aplicação inteira.
**Como aplicar:** construa APIs compartilhadas, formatos versionados, consumidores compatíveis e rotação gerenciada de chaves, para que o algoritmo possa ser trocado quando necessário.

### A troca de chaves não é identidade
**O modelo:** proteger a troca de uma chave de criptografia não protege automaticamente a identidade do outro lado.
**Como aplicar:** revise certificados, credenciais e chaves de assinatura com a mesma urgência do caminho de criptografia, e dê atenção especial às âncoras de confiança em hardware de longa duração, por serem mais difíceis de trocar.

## 🔑 Principais conclusões
- A direção da Meta não mudou: PQC padronizada pelo NIST por meio de implementações híbridas revisadas, com ML-KEM para estabelecer chaves e ML-DSA para assinaturas.
- A autenticação avança junto com a criptografia, porque uma conexão criptografada híbrida ainda pode depender de um certificado apenas clássico.
- Armazenar agora, descriptografar depois significa que o tráfego registrado hoje pode ser descriptografado depois, e o artigo afirma que atualizar o sistema depois não desfaz essa exposição.
- A agilidade criptográfica, por meio de APIs compartilhadas, formatos versionados e rotação gerenciada de chaves, é o que permite trocar um algoritmo sem reconstruir aplicações.
- As ferramentas de migração da Meta combinam um inventário diário de PQC, padrões pós-quânticos para novas chaves, trocas de algoritmo via rotação e orientação para agentes de código e revisão.
- Passar de P-256 para P-384 eleva o custo dos ataques clássicos conhecidos, mas o artigo não considera isso uma solução de longo prazo.
- Uma avaliação independente do CIRG conclui que o ataque quântico relatado é impraticável com os parâmetros atuais de ML-KEM e ML-DSA, e ainda recomenda continuar a migração.

## 🏛️ Para Kenji
*Esta é uma interpretação, não a do artigo.* Para quem trabalha com arquitetura, o ponto sobre autenticação transforma as âncoras de confiança (certificados, chaves de assinatura, raízes de dispositivos e caminhos de recuperação) tanto em um problema de inventário e governança quanto em um problema de criptografia. A pergunta que surge: qual das suas âncoras de confiança de longa duração levaria mais tempo para ser substituída se um algoritmo fosse enfraquecido?

## 📚 Plano de leitura

### Do artigo
- [trabalho de migração para PQC](https://engineering.fb.com/2026/04/16/security/post-quantum-cryptography-migration-at-meta-framework-lessons-and-takeaways/) — o framework e as lições anteriores da Meta, sobre os quais esta aceleração se apoia.
- [trabalho em PQC há anos](https://engineering.fb.com/2024/05/22/security/post-quantum-readiness-tls-pqr-meta/) — o post de 2024 sobre o trabalho da Meta em prontidão pós-quântica para TLS.
- [declaração conjunta de ONCD, NSA e CISA](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/) — a resposta do governo americano aos avanços recentes em criptografia.
- [declaração conjunta da indústria](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography) — o apelo da indústria para aceitar a necessidade de acelerar a migração para PQC.
- [declaração conjunta Anthropic-OpenAI](https://openai.com/index/joint-statement-recent-advances-cryptography/) — reconhece descobertas que afetam parte da criptografia em uso.
- [PQC padronizada pelo NIST](https://csrc.nist.gov/projects/post-quantum-cryptography) — os padrões sobre os quais a migração da Meta é construída.
- [avaliação independente do CIRG sobre a pesquisa de reticulados da Anthropic](https://cirg.org/statements/1/) — conclui que o ataque relatado é impraticável com os parâmetros atuais de ML-KEM e ML-DSA.
- [monitoramento criptográfico](https://engineering.fb.com/2024/11/12/security/how-meta-built-large-scale-cryptographic-monitoring/) — como a Meta monitora o uso da criptografia em produção.
- [Post-Quantum Cryptography Alliance (PQCA), da Linux Foundation](https://pqca.org/) — a aliança que a Meta patrocina desde 2024.

### Para se aprofundar
- Design de agilidade criptográfica — como APIs compartilhadas, formatos versionados e rotação gerenciada de chaves tornam as trocas de algoritmo rotineiras.
- Modelagem de ameaças de armazenar agora, descriptografar depois — por que o tempo exigido de confidencialidade dos dados importa ao planejar a migração.
- Padronização pós-quântica do NIST (ML-KEM, ML-DSA, HQC, SLH-DSA) — as famílias de algoritmos citadas no artigo e seus diferentes fundamentos matemáticos.

## 🔗 Conceitos
- [Criptografia pós-quântica](/pt-br/concepts/security/post-quantum-cryptography.md)
- [Criptografia](/pt-br/concepts/security/encryption.md)
- [Agilidade criptográfica](/pt-br/concepts/security/cryptographic-agility.md)
- [Autenticação vs. autorização](/pt-br/concepts/security/authentication-authorization.md)
- [Armazenar agora, descriptografar depois](/pt-br/concepts/security/store-now-decrypt-later.md)
