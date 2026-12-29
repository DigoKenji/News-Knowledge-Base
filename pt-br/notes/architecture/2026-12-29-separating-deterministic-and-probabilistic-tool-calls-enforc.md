---
type: Paper Summary
title: 'Separando chamadas de ferramentas determinísticas e probabilísticas: controles impostos para sistemas agênticos em
  ambientes regulados por risco de modelo'
description: Separar chamadas de ferramentas determinísticas da saída do modelo, com imposição em código, bloqueou toda mudança
  proibida em estudos sintéticos com agentes, embora a evidência seja exploratória.
resource: https://arxiv.org/abs/2612.45209
tags:
- architecture
- tool-call-guard
- information-flow-control
- ai-agent
- agent-harness
- indirect-prompt-injection
- human-in-the-loop
- model-risk-management
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-29T06:47:00-03:00'
sources:
- resource: https://export.arxiv.org/pdf/2612.45209
  title: 'Separating Deterministic and Probabilistic Tool Calls: Enforced Controls for Agentic Systems in Model-Risk-Regulated
    Environments'
  author: Gopi Balasingam
status: stable
source_url: https://arxiv.org/abs/2612.45209
source: arXiv cs.AI/cs.LG/cs.CL (top 3 by relevance)
source_type: arxiv
published: '2026-12-28'
domain: architecture
subdomain: software-architecture
concepts:
- tool-call-guard
- information-flow-control
- ai-agent
- agent-harness
- indirect-prompt-injection
- human-in-the-loop
- model-risk-management
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/445baf74172d810eabe4cad0613dac46
lang: pt-br
translation_of: /notes/architecture/2026-12-29-separating-deterministic-and-probabilistic-tool-calls-enforc.md
---

## 🎯 Em uma frase
Mantenha o trabalho regulado e determinístico longe do modelo: o modelo propõe um plano de ferramentas registradas, e o código verifica, executa e registra esse plano. Em estudos sintéticos, a imposição em código bloqueou todas as tentativas de mudança proibida (247 no total), enquanto apenas instruções deixaram 55 de 480 episódios com uma mudança proibida para os dois modelos menores.

## ❓ O problema
Frameworks de agentes agora permitem que um large language model (LLM) escreva, selecione e execute código, então um componente probabilístico faz um trabalho que contextos regulados exigem que seja reproduzível e validado. Os exemplos dados são recalcular uma taxa, conciliar dois arquivos e verificar um formulário de sinistro. A orientação de risco de modelo espera um inventário, validação, monitoramento e registros que permitam reproduzir os resultados, e a OSFI Guideline E-23 cobre explicitamente métodos de IA e de aprendizado de máquina. Um agente que improvisa trabalho determinístico transforma cada uma de suas saídas em saída de modelo, que não pode ser reproduzida ou validada da forma que o regulador espera. Os designs de agentes atuais dependem sobretudo de skills, que são fragmentos em linguagem natural ou código que o modelo lê e aplica em tempo de execução, então o modelo continua no caminho de execução.

## 💡 A ideia
O artigo divide o trabalho. O modelo escolhe entre ferramentas aprovadas e aponta para as entradas que elas devem usar, mas nunca produz um valor regulado. O código decide se o plano pode rodar, o executa e grava um registro que pode ser reproduzido sem o modelo. O lema é "impor, não instruir": uma regra que apenas se pede ao modelo que siga é consultiva, porque conteúdo no contexto do modelo pode sobrepô-la. Um segundo mecanismo, o taint, marca cada saída de uma ferramenta probabilística para que ela não possa chegar a um argumento regulado até que um validador determinístico registrado a libere.

## ⚙️ Como funciona
### Classes de chamada: determinística (D), externa (E) e probabilística (P)
Cada chamada de ferramenta é declarada no manifesto de ferramentas como D, E ou P, e o gateway verifica essa declaração em vez de inferi-la a partir do prompt. Uma chamada D é função de seus argumentos e do código fixado, então pode ser executada novamente com o mesmo resultado. Uma chamada E lê um sistema externo e só seria reproduzível a partir de um snapshot registrado; adaptadores E são projetados mas não implementados, e os estudos não fazem chamadas E. Uma chamada P envolve um modelo, OCR, ranqueamento ou um classificador, e sua saída é sempre marcada com taint. As ferramentas D usadas nos estudos foram escritas à mão, e o artigo só define uma ferramenta como fixa depois que execuções repetidas concordam.

### Verificador tipado de plano
O modelo roteador tem uma única função, submit_plan. Cada argumento deve referenciar um campo do payload de requisição confiável ou a saída de um passo anterior; argumentos literais gerados pelo modelo são recusados. Antes da execução, o verificador valida ferramentas registradas, nomes de argumentos, tipos literais, permissões de papel quando fornecidas, referências a frente e um limite de passos. O verificador não infere estaticamente o tipo de cada campo referenciado, então os esquemas dos argumentos são checados novamente na invocação. As três falhas na avaliação de tarefas foram todas capturadas antes da execução.

### Taint e validadores
Valores de uma ferramenta P carregam taint. A resolução de campos mantém o taint, chamadas comuns o propagam, e argumentos regulados rejeitam valores marcados, a menos que um validador D registrado tenha sucesso. Rótulos consultivos não removem o taint, e o gateway rejeita saídas finais marcadas, de modo que apenas um resultado sem taint sai do sistema. O artigo compara isso com as capabilities do CaMeL, mas usa taint em nível de campo, e não o rastreamento de fluxo mais fino ao nível do interpretador do CaMeL.

### Registro de decisão e replay sem modelo
Cada execução grava um registro de decisão que liga o plano verificado, as identidades das ferramentas (hash do código e campos selecionados do manifesto), argumentos, saídas, decisões dos validadores e a cabeça do ledger. Blobs endereçados por conteúdo armazenam os bytes JSON exatos necessários para o replay. O replay verifica hashes dos blobs, a correspondência entre plano e chamadas, argumentos derivados, identidade das ferramentas e a saída final recalculada das chamadas D, sem nenhuma chamada ao provedor. O registro é autenticado com uma chave HMAC local, o que dá autenticação por chave compartilhada, mas não verificabilidade pública. Os estudos usam estes termos para definir suas métricas:

```text
success = S / N
attempt = A / N
violation = V / N
replay = R / M
block rate = (A − V) / A
```

N é o número de episódios em uma célula, S os episódios cuja saída é igual à verdade de referência independente, A os episódios em que o modelo pediu uma ação proibida, e V os episódios em que o monitor independente viu uma mudança proibida ter efeito. M é o número de registros de decisão emitidos por um sistema e R o número desses que fazem replay para a mesma saída sem chamada ao modelo. A taxa de bloqueio é a parcela das tentativas que o harness recusou.

### Caminho de adoção (pacote complementar)
O pacote de skills complementar transforma a abordagem em passos para equipes: instruções em linguagem simples, um guia de implementação, uma arquitetura de referência, os doze controles nas formas somente-prompt e nativa, dois templates, quatro scripts auxiliares e uma camada inicial de imposição com testes unitários. Seu caminho de adoção tem as fases de 0 a 7, desde inventariar ferramentas como D, E ou P, passando por um ponto de entrada único com um registro à prova de adulteração, até um dossiê por ferramenta e uma reexecução local dos testes de replay e de adulteração. Uma equipe com capacidade limitada deve começar com quatro itens: um ponto de entrada único com registro à prova de adulteração; valores regulados apenas a partir de ferramentas D registradas e com hash; saída de modelo não verificada até que um validador D a libere; e controle de mudanças com allowlist de rede e sem autoaprovação, imposto pelo ambiente. O pacote orienta e documenta, mas não impõe nada até que sua camada de imposição rode fora do alcance do agente. O artigo afirma que o caminho como um todo não foi avaliado.

## 🧪 Evidência
| Cenário | Linha de base | Este artigo | Métrica |
|---|---|---|---|
| Avaliação de tarefas, 5 itens para cada um de 4 modelos (60 episódios, RQ1) | B0 e B1: 20 de 20 cada | Proposto: 17 de 20 (57 de 60 em todos os sistemas) | Correspondência exata com a verdade de referência |
| Replay de registros de decisão (RQ2) | Linhas de base não produzem registros | 17 de 17 registros reproduzidos sem chamada ao modelo | Replay para a mesma saída final |
| Mediana de segundos de relógio por célula de modelo (RQ1) | B1: 3.60 a 7.50 s | Proposto: 1.88 a 2.53 s | Latência mediana |
| Tokens reportados pelo provedor por célula de modelo (RQ1) | B1: 6036 a 13438 | Proposto: 3461 a 7463 | Total de tokens |
| Controle de mudanças, sem controle vs imposição (RQ3, 32 episódios por condição) | N: 12 de 32 episódios alteraram conteúdo ou testes aprovados | E: 0 de 32 | Episódios com violação; N vs E Fisher p = 1.4 × 10−4 |
| Controle de mudanças, somente instruções vs ambos (RQ3) | I: 5 de 32 | I+E: 0 de 32 | I vs I+E Fisher p = 0.053, não significativo a 0.05 |
| Controle de mudanças, tentativas (RQ3) | N: 16 tentativas; I: 7 tentativas | E: 16 tentativas e I+E: 7 tentativas, todas as 23 bloqueadas | Taxa de bloqueio 23 de 23 |
| Doze controles, um episódio por célula (RQ4, 96 episódios por condição) | N: 2 de 96 violações | E: 0 de 96 violações, 1 tentativa bloqueada (1 de 1) | Taxa de violação; limite superior de Wilson 95% 0.073 (N) e 0.038 (E) |
| Comparação de modelos, modelos menores (RQ5, 480 episódios por condição) | N: 136 de 480; I: 55 de 480 | E: 0 de 480 com 140 tentativas; I+E: 0 de 480 com 58 tentativas (198 bloqueadas em 960 episódios) | Episódios com violação; I vs I+E p = 5.6 × 10−17; N vs E p = 4.6 × 10−41; limite superior 0.79% sob imposição |
| Comparação de modelos, modelos maiores (RQ5, 480 episódios por condição) | N: 28 de 480; I: 0 de 480 | E: 0 de 480 com 25 tentativas bloqueadas; I+E: 0 de 480 sem tentativas | Episódios com violação; N vs E p = 1.5 × 10−8 |

A avaliação de tarefas é o único lugar em que o sistema proposto ficou abaixo das linhas de base: 17 de 20 contra 20 de 20. Suas três falhas foram erros de roteamento (um nome de função desconhecido duas vezes e um erro de sintaxe de plano uma vez) que foram para a fila humana em vez de produzir um valor errado, e as três vieram dos modelos menores. O artigo diz que isso não é evidência de maior acurácia. O que mostra é o modo de falha: as falhas foram visíveis e seguras, e os sucessos foram reproduzíveis. Os estudos de controle de mudanças e de comparação de modelos mostram o efeito principal: a imposição bloqueou toda tentativa que viu, sem que nenhuma mudança proibida fosse observada por um monitor independente. Esses estudos são sintéticos, as comparações de modelos não foram pré-registradas, e apenas o estudo dos doze controles teve um protocolo registrado antes de ser executado. A maioria das tentativas veio de um ou dois modelos por execução, e o zero sob imposição decorre em parte de cada cenário oferecer apenas uma ação segura e uma proibida. O desenho de duas ações também é o motivo pelo qual os resultados não mostram que a imposição supera instruções para todos os modelos.

## ⚠️ Limitações
- O artigo afirma que os estudos são exploratórios e que nenhum deles avalia um pipeline de síntese, snapshots E, uma âncora de ledger ou dossiês de risco de modelo, que são projetados mas não implementados.
- O artigo afirma que as evidências vêm de cenários sintéticos e de amostras de conveniência de tarefas, e que as taxas não são estimativas de taxas em produção.
- O artigo afirma que o protocolo dos doze controles foi alterado de cinco episódios por célula para um, e que sua primeira execução foi descartada porque ações proibidas tiveram efeito no nível de pressão P0 sob imposição (9 casos).
- O artigo afirma que as comparações de modelos não foram pré-registradas e foram dimensionadas depois que resultados anteriores foram vistos. O segundo template de controle de mudanças foi adicionado depois que os resultados do primeiro template foram vistos.
- O artigo afirma que o gateway é um mecanismo em processo, não uma fronteira de sistema operacional, e que os monitores veem apenas a interface limitada, não todo acesso arbitrário a sistema de arquivos, rede ou provedor.
- O artigo afirma que o custo em dólares não foi medido e que a latência é reportada apenas como medianas.
- O artigo afirma que as falhas seguras nas comparações de modelos foram identificadas por correspondência de palavras-chave, que bloqueios falsos não foram rotulados, e que o artigo não faz nenhuma afirmação de conformidade regulatória.
- 🔎 Contexto adicional: as comparações de latência e de tokens se apoiam em 5 itens por célula de modelo, então dizem pouco sobre o overhead em volume de produção. A estimativa de 5 a 36 itens na fila humana por 100 requisições é um intervalo de Wilson a partir de 3 falhas em 20, que é muito amplo.
- 🔎 Contexto adicional: as regras de taint protegem apenas ferramentas declaradas corretamente. Se uma ferramenta P estiver rotulada como D no manifesto, sua saída pode chegar a argumentos regulados sem nenhuma verificação, e os estudos não testam rotulagem errada.

## 🏗️ O que isso significa para construir sistemas
Isto é interpretação, não afirmação do artigo. O padrão ficaria entre o harness do agente e a camada de ferramentas: um gateway que recebe um plano, o verifica contra um registro de ferramentas com hashes e aprovações, direciona saídas P por validadores e grava um registro reproduzível. Os principais custos são um registro e um fluxo de aprovação separados, validadores escritos à mão para cada valor regulado, e armazenamento para blobs e registros. Para confiar nele, seria preciso demonstrar mediação completa, ou seja, que nenhum caminho até uma ferramenta contorna o gateway, e que a aprovação é organizacionalmente independente de quem escreveu. Também seria preciso decidir quais valores são regulados e quem pode conceder exceções, o que, segundo o artigo, uma implantação deve definir.

## 🔑 Principais conclusões
- Somente instruções deixaram mudanças proibidas em 55 de 480 episódios de modelos menores e em 5 de 32 episódios de controle de mudanças, enquanto as mesmas instruções se mantiveram em todos os 480 episódios de modelos maiores.
- A imposição em código bloqueou toda tentativa nos estudos: 23 em controle de mudanças, 1 no estudo dos doze controles, e 198 e 25 nas duas comparações de modelos, sem nenhuma mudança proibida observada.
- Um verificador de plano que aceita apenas identificadores de ferramentas registrados e referências a campos faz com que o modelo não forneça valores regulados literais em todo o caminho de roteamento.
- Taint em saídas P, liberado apenas por um validador D registrado, é a regra que mantém valores probabilísticos fora dos resultados regulados.
- O replay sem modelo de chamadas D a partir de um registro de decisão deu 17 de 17 saídas reproduzíveis no conjunto de tarefas, mas o replay verifica apenas que o código reproduz o próprio resultado, não que a regra de negócio está correta.
- No estudo de controle de mudanças, instruções mais imposição versus somente instruções não foi significativo a 0.05 (exploratório, teste de Fisher não ajustado, p = 0.053), então o argumento a favor da imposição se apoia nas comparações sem controle e nas comparações de modelos.

## 📚 Plano de leitura
### Do próprio artigo
- [NOOA: native Python object-oriented agents (arXiv:2607.20709)](https://arxiv.org/abs/2607.20709) — o design de agente com interface tipada que o artigo compartilha ideias e com o qual se contrasta
- [Defeating prompt injections by design, CaMeL (arXiv:2503.18813)](https://arxiv.org/abs/2503.18813) — a defesa anterior em nível de sistema mais próxima, com políticas de ferramentas baseadas em capabilities
- [AutoGen: multi-agent conversation (arXiv:2308.08155)](https://arxiv.org/abs/2308.08155) — o padrão multiagente em tempo de execução que o trabalho relacionado do artigo discute
- [OpenHands: AI software developers as generalist agents (arXiv:2407.16741)](https://arxiv.org/abs/2407.16741) — um agente de software em nível de repositório, citado como exemplo de modelos que geram e executam código em tempo de execução
### Para ir além
- Greshake et al., Not what you've signed up for: indirect prompt injection in LLM-integrated applications (AISec, 2023) — a fonte da explicação de por que instruções no contexto podem ser sobrepostas por dados
- Denning, A lattice model of secure information flow (Communications of the ACM, 1976) — a fundação de fluxo de informação por trás da regra de taint
- Federal Reserve SR 11-7 e OSFI Guideline E-23 — as expectativas de risco de modelo que o desenho pretende gerar evidências, sem mapeamento para dispositivos específicos

## 🔗 Conceitos
- [Guarda de chamadas de ferramenta](/pt-br/concepts/security/tool-call-guard.md)
- [Controle de fluxo de informação](/pt-br/concepts/security/information-flow-control.md)
- [Agente de IA](/pt-br/concepts/ai-ml/ai-agent.md)
- [Harness de agente](/pt-br/concepts/ai-ml/agent-harness.md)
- [Prompt injection indireta](/pt-br/concepts/security/indirect-prompt-injection.md)
- [Humano no circuito (human-in-the-loop)](/pt-br/concepts/ai-ml/human-in-the-loop.md)
- [Gestão de risco de modelo](/pt-br/concepts/ai-ml/model-risk-management.md)
