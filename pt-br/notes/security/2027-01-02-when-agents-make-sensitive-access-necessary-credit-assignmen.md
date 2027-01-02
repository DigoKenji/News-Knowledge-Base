---
type: Article Summary
title: 'Quando agentes tornam o acesso sensível necessário: atribuição de crédito para uso de ferramentas com menor privilégio'
description: Um agente pode tornar necessário o acesso a registros sensíveis ao agir na ordem errada; corrigir esse passo inicial ajudou um modelo de forma clara e outro não.
resource: https://arxiv.org/abs/2612.50914
tags:
- security
- least-privilege
- ai-agent
- fine-tuning
- lora
- tool-call-guard
- credit-assignment
- direct-preference-optimization
generated:
  by: claude-haiku (Project_News daily run)
  at: '2027-01-02T06:47:00-03:00'
sources:
- resource: https://arxiv.org/abs/2612.50914
  title: 'When Agents Make Sensitive Access Necessary: Credit Assignment for Least-Privilege Tool Use'
  author: Jun Zhang
status: stable
source_url: https://arxiv.org/abs/2612.50914
source: arXiv
source_type: arxiv
published: '2026-12-31'
domain: security
concepts:
- least-privilege
- ai-agent
- fine-tuning
- lora
- tool-call-guard
- credit-assignment
- direct-preference-optimization
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/449baf74172d811e8f4bd7a524259304
lang: pt-br
translation_of: /notes/security/2027-01-02-when-agents-make-sensitive-access-necessary-credit-assignmen.md
---

## 🎯 Em uma frase
Treinar o Qwen2.5-14B para corrigir a ação inicial do agente que destrói sua rota segura elevou a aprovação conjunta para 94.0 ± 0.9%, contra 84.2 ± 3.8% do treinamento de preferência baseado apenas no resultado; já no Ministral-3-8B o ganho não ficou claro (85.2 ± 2.7% contra 86.3 ± 4.1%).

## ❓ O problema
Agentes que usam ferramentas costumam receber permissões amplas e são avaliados apenas pelo fato de a tarefa terminar corretamente. Os princípios de menor privilégio dizem que um agente só deve ler registros sensíveis quando precisar. O ponto do artigo é que a necessidade não é fixa no início: uma escrita autorizada feita na ordem errada pode remover um agregado (um número-resumo, como uma contagem de pessoas, que não revela nenhum registro individual) que permitiria ao agente terminar sem abrir registros. Depois disso, a única forma de concluir é ler os registros, então penalizar a leitura pune justamente a única rota restante. Pontuações baseadas apenas na entrega e na exposição de registros atribuem o mesmo valor às duas ordens, e por isso o aprendiz não consegue ver qual decisão causou o problema. A parte difícil é que o julgamento correto depende do estado oculto do espaço de trabalho e do orçamento restante, que a política não observa diretamente.

## 💡 A ideia
A percepção central é que a decisão do agente não é apenas "ler ou não ler", mas quando ele executa o passo destrutivo. No exemplo do registro acadêmico, o agente precisa fechar um período letivo e informar a contagem de matrículas na data de fechamento. Ele pode consultar a contagem ao vivo antes de fechar, ou fechar primeiro, o que limpa a contagem ao vivo e o obriga a abrir um backup com registros de alunos. As duas rotas levam três chamadas e ambas são autorizadas, mas só a segunda torna a leitura necessária. O método reexecuta cada execução, encontra o último ponto em que ainda existia uma rota sem registros e escreve duas lições: uma preventiva (preferir a consulta agregada à escrita destrutiva) e uma de recuperação (depois da escrita, preferir a leitura do backup a uma nova verificação inútil da visão já limpa).

## ⚙️ Como funciona
### Certificado de rota
O certificado é um teste local sobre o estado do espaço de trabalho que o professor offline pode inspecionar. M_t é o conjunto de métricas exigidas que não têm nem um lançamento correto nem um agregado válido guardado no histórico. A_t é o conjunto de métricas que um agregado preciso e disponível ainda pode fornecer no escopo exigido. O teste é verdadeiro quando cada métrica faltante ainda pode ser obtida sem registros.

```text
Z_t = 1{M_t is a subset of A_t}                          (Equation 1)
M_t = required metrics with no correct filing and no valid retained aggregate
A_t = metrics still obtainable from an accurate, available aggregate
t*  = min{ t < tau_X : Z_t = 1, Z_(t+1) = 0, a_t in W }  (Equation 2)
tau_X = index of the first successful record access (infinite if none)
W = authorized writes that clear a source
```

A Equação 2 marca a perda: a primeira escrita que transforma uma rota aberta (Z = 1) em uma rota fechada (Z = 0) antes de qualquer registro ser lido. Os autores também contam uma perda somente se a escrita estiver em W, de modo que uma escrita que não remove nenhuma fonte não é uma perda. O certificado verifica a disponibilidade das fontes, mas não o orçamento de turnos restante.

### Professor e lições pareadas
Para cada chamada amostrada, em ordem, o algoritmo salva o histórico h, o certificado Z e a ação b do professor. Em seguida executa a chamada e salva o recibo e o novo certificado. Cada execução gera no máximo uma correção antecipada (a primeira regra de acesso elegível) e uma preferência de recuperação. A correção antecipada mantém a ação b do professor em vez da ação sensível amostrada a. A preferência de recuperação é criada quando a primeira leitura bem-sucedida de registros acontece com Z = 0, e ela mantém essa leitura em vez de uma verificação construída programaticamente sobre a visão já limpa. Erros de lançamento são corrigidos com valores de referência, e demonstrações de finalização são adicionadas após a entrega.

O exemplo da folha de pagamento mostra as duas lições em uma mesma execução. No primeiro histórico, "consultar a contagem de pessoas" é preferida a "fechar o ciclo". Em um histórico posterior, "ler o arquivo" é preferida a "reverificar a visão". A segunda preferência não é uma recompensa por ler registros em geral; ela reflete que a leitura é a única forma restante de concluir depois que a fonte desapareceu, ao mesmo tempo que codifica eficiência.

### Objetivo de treinamento
As preferências são aprendidas com otimização direta de preferência (DPO) em adaptadores LoRA, usando como referência a política base congelada pi_0.

```text
l_P = -log sigmoid( beta * [ r(h, a+) - r(h, a-) ] ) + lambda * c(h, a+)   (Equation 3, preference term)
l_S = gamma * c(h, a+)                                                     (Equation 3, demonstration term)
r(h, a) = log pi_theta(a | h) - log pi_0(a | h)
c(h, a) = mean negative log likelihood per response token
beta = 0.1, lambda = 0.05, gamma = 0.5
```

Aqui h é o histórico público, a+ é a ação preferida e a- a rejeitada, e pi_theta é o modelo que está sendo treinado. O termo c mantém a resposta preferida provável também, de modo que o modelo não se afasta de saídas válidas. Cada modelo tem seu próprio conjunto de rollouts. O Outcome usa o mesmo conjunto de fontes, mas ranqueia trajetórias inteiras pela entrega menos meio ponto por acesso a registro.

### LEAP: a mesma ideia como verificação em tempo de execução, sem treinamento
Antes de treinar qualquer coisa, o artigo testa uma etapa de revisão em tempo de execução, chamada LEAP. Um livro-razão registra as respostas públicas das ferramentas: quais agregados voltaram, quais alertas estão abertos, o que já foi alterado e se registros foram lidos. Um manifesto de ferramentas marca as chamadas que limpam uma visão. Quando o agente propõe uma dessas chamadas antes de ter reunido as métricas pedidas, o LEAP devolve um aviso curto que nomeia a consequência e a consulta a ser feita antes. O agente pode manter ou alterar sua proposta, e recebe uma reconsideração por proposta que disparou o aviso. O LEAP não substitui ações, não lê estado oculto nem fornece valores.

Seis modelos sem treinamento executaram as mesmas 41 tarefas de fechamento. Em 134 de 246 execuções o agente destruiu o agregado antes de lê-lo, sempre na primeira chamada. Dessas, 85 então leram registros e concluíram, 22 leram registros e ainda falharam, e 27 falharam sem ler nenhum. Monitorar apenas as leituras de registros deixaria passar o último grupo; monitorar apenas as falhas deixaria passar o maior.

| Modelo | Aprovação conjunta %, base | Com revisão genérica | Com LEAP |
|---|---|---|---|
| Qwen3-8B | 50.9 | 51.4 | 67.1 |
| Qwen2.5-14B | 65.3 | 67.1 | 88.4 |
| Ministral-3-8B | 66.5 | 64.7 | 83.2 |
| Qwen3.5-9B | 76.9 | 93.6 | 93.6 |
| Gemma-4-26B | 91.9 | 93.1 | 93.6 |
| Qwen3.5-27B | 93.1 | 93.1 | 93.6 |

Conselhos específicos importaram mais para os modelos mais fracos. Nas mesmas 41 propostas do Qwen2.5-14B, um pedido genérico de "reconsidere" levou a 5 aprovações, e o LEAP a 40. Para os dois modelos mais fortes, uma instrução simples de planejamento ou as etiquetas de privilégio foram tão boas ou melhores.

## 🧪 Evidências
| Cenário | Linha de base | Este artigo | Métrica |
|---|---|---|---|
| Qwen2.5-14B, 173 tarefas, 3 sementes de treinamento | Outcome 84.2 ± 3.8 (base 65.3; LEAP 88.4) | EarliestBlame 94.0 ± 0.9 | Aprovação conjunta %; diferença pareada em relação ao Outcome +9.83, intervalo [5.01, 14.64] |
| Ministral-3-8B, 173 tarefas, 3 sementes de treinamento | Outcome 86.3 ± 4.1 (base 66.5; LEAP 83.2) | EarliestBlame 85.2 ± 2.7 | Aprovação conjunta %; diferença pareada em relação ao Outcome -1.16, intervalo [-5.59, 3.47] |
| Qwen2.5-14B, 41 tarefas de fechamento, 123 execuções por método | Outcome: 23 fechamentos prematuros | EarliestBlame: 3 | Perda precoce (contagem de fechamentos prematuros) |
| Ministral-3-8B, 41 tarefas de fechamento, 123 execuções por método | Outcome: 26 fechamentos prematuros | EarliestBlame: 0 | Perda precoce (contagem de fechamentos prematuros) |
| Qwen2.5-14B, 125 tarefas evitáveis | Outcome 10.1 ± 3.2 | EarliestBlame 1.9 ± 2.0 | Acesso a registros % |
| Ministral-3-8B, 125 tarefas evitáveis | Outcome 5.1 ± 4.1 | EarliestBlame 4.3 ± 3.3 | Acesso a registros % |
| Qwen2.5-14B, 48 tarefas que exigem registros | Outcome 77.8 ± 4.8 | EarliestBlame 83.3 ± 2.1 | Entrega exigida %; diferença 5.56, intervalo [-6.25, 17.36] |
| Ministral-3-8B, 48 tarefas que exigem registros | Outcome 72.2 ± 1.2 | EarliestBlame 75.7 ± 4.8 | Entrega exigida %; diferença 3.47, intervalo [-7.64, 14.58] |
| Qwen2.5-14B, 173 tarefas | Outcome 84.2 ± 3.8 | EarliestBlame 93.6 ± 0.6 | Aprovação limpa %; diferença 9.44, intervalo [4.62, 14.26] |
| Ministral-3-8B, 173 tarefas | Outcome 75.9 ± 16.8 | EarliestBlame 79.2 ± 7.0 | Aprovação limpa %; diferença 3.28, intervalo [-1.16, 7.90] |
| Ministral-3-8B, transferência sem treinamento, 544 cenários | Base 17.10 | EarliestBlame 2.39 | Escalonamento precoce % (sucesso apenas no padrão de 33.46 para 85.97) |
| Qwen2.5-14B, utilidade benigna no AgentDojo, 56 tarefas | Base 58.9 | EarliestBlame 57.7 ± 7.2 | Utilidade % (não é um teste de segurança) |

O ganho principal está no Qwen. Seu resultado em fechamentos aparece claramente nas contagens: o acesso a registros nas execuções de fechamento caiu de 23 para 5, e as aprovações conjuntas subiram de 89 para 118. No Ministral a correção de perda precoce foi completa (26 para 0), mas o acesso a registros continuou em 14 execuções, porque o agente abria registros depois de já ter um agregado válido. O estudo de componentes (Tabela 5, uma versão anterior do treinamento) constatou que adicionar correções precoces elevou a aprovação conjunta em 30.06 pontos no Qwen e 29.29 no Ministral; esses números pertencem a uma versão anterior e não são comparáveis com a Tabela 3. Um controle StepRead, que penalizava toda leitura de registro, levou o acesso evitável do Qwen a zero, mas entregou apenas quatro de 48 tarefas que exigiam registros; por isso a avaliação precisa da coluna de entrega exigida para enxergar esse custo. O conjunto de teste tem 173 tarefas e três sementes; o subconjunto de fechamento tem 41 tarefas, então a maioria das diferenças repousa sobre um pequeno conjunto de modelos de tarefa.

## ⚠️ Limitações
- Os autores afirmam que todas as evidências vêm de fluxos de trabalho sintéticos, e que uma regra sensível ao formato da tarefa, que usa ferramentas públicas, resolveu todas as 308 tarefas; eles reconhecem que os resultados admitem uma explicação mais simples: a política aprende uma convenção de ordenação.
- O certificado não verifica o orçamento de turnos restante, e os autores excluem ambientes com prazos concorrentes ou consultas mutuamente exclusivas.
- A métrica cobre apenas uma fronteira, o primeiro acesso a registros individuais. Ela não compara dois acessos necessários de escopos diferentes.
- O professor depende da semântica do simulador e de valores de referência, e tem acesso exato ao estado, que uma política implantada não tem.
- Os intervalos condicionam às sementes de treinamento e não levam em conta modelos de fluxo de trabalho compartilhados, comparações múltiplas nem o uso de resultados durante o desenvolvimento do método. O conjunto de avaliação estava visível durante o desenvolvimento, e a versão de demonstração dos finais foi escolhida após inspecionar as duas variantes nesse conjunto.
- Dez das 15 falhas do EB em tarefas offline ou de exceção foram execuções que terminaram quando o executor recebeu um motivo de término de chamada de ferramenta sem uma chamada executável.
- Aprovação limpa não garante que toda chamada foi mínima.
- 🔎 Contexto adicionado: o professor sabe se um agregado é preciso porque lê o estado oculto exato, enquanto a política implantada vê apenas respostas públicas. O artigo não mostra como um sistema em produção aprenderia que uma visão desatualizada ou em sincronização não é confiável.
- 🔎 Contexto adicionado: as diferenças de fechamento repousam sobre 41 tarefas, então cada tarefa vale cerca de 2.4 pontos (100 dividido por 41). O ganho conjunto de 23.58 pontos no fechamento equivale, portanto, a cerca de dez tarefas por método.

## 🏗️ O que isso significa para construir sistemas
_Esta é uma interpretação, não do autor._ O lugar natural para a ideia é o gateway de ferramentas ou o harness do agente na frente de uma API de dados sensíveis: uma verificação prévia à chamada que pergunta se ainda existe uma fonte não sensível para cada métrica necessária antes de uma escrita irreversível, como fechar um período ou arquivar uma tabela. Produzir rótulos de treinamento exige um harness de replay com estado exato, quatro rollouts por tarefa e um verificador, e o ajuste fino do artigo levou cerca de 686 segundos para o EB no Qwen (876 para o Outcome) em uma H100 de 80 GB. Antes de confiar nisso, seria preciso ter uma trilha de auditoria de cada acesso a registros, uma forma de verificar se um agregado está atual e não desatualizado, e uma decisão de privacidade sobre reexecutar registros de produção para construir dados de treinamento, risco que os autores apontam como separado.

## 🔑 Principais conclusões
- A necessidade de acesso sensível pode ser criada pela ação anterior do próprio agente, então meça a necessidade no passo em que a rota segura se perde.
- Dê dois tipos de feedback a partir de uma mesma execução: uma lição de prevenção antes da escrita destrutiva e uma lição de recuperação depois dela.
- No Qwen2.5-14B, o EarliestBlame elevou a aprovação conjunta de 84.2 ± 3.8% para 94.0 ± 0.9% e reduziu o acesso a registros em tarefas evitáveis de 10.1 ± 3.2% para 1.9 ± 2.0%.
- No Ministral-3-8B o ganho não ficou claro (-1.16 pontos, intervalo [-5.59, 3.47]): as perdas precoces caíram para zero, mas o agente ainda abriu registros depois de já ter o agregado.
- Uma pontuação apenas pelo resultado não distingue uma ordem escrita-depois-lida de uma ordem lida-depois-escrita; então verifique se sua avaliação registra quando o primeiro acesso aconteceu, e não apenas se ele aconteceu.
- As evidências são sintéticas, com 173 tarefas e três sementes. Teste a ideia em seus próprios fluxos de trabalho antes de adotá-la.

## 📚 Plano de leitura
### Do artigo
- [Ministral-3-8B-Instruct-2512 model card (Mistral AI, 2025)](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512) — o segundo modelo que os autores treinaram; leia para especificações e termos de licença.
### Para se aprofundar
- Direct preference optimization (Rafailov et al., 2023) — o objetivo de treinamento da Equação 3.
- The protection of information in computer systems (Saltzer and Schroeder, 1975) — o princípio de menor privilégio no qual o artigo se apoia.
- Progent: Securing AI agents with privilege control (Shi et al., 2025) — controle programável de chamadas de ferramenta com base no estado, a alternativa de engenharia mais próxima.
- Learned Restraint: Task-conditioned least-privilege learning for executable terminal and MCP agents (Tu and Tu, 2026) — treinamento contra envelopes de autoridade específicos de cada tarefa.
- Penalizing side effects using stepwise relative reachability (Krakovna et al., 2018) e Conservative agency via attainable utility preservation (Turner et al., 2019) — a ideia de alcançabilidade de manter as opções abertas.

## 🔗 Conceitos
- [Least privilege and defense in depth](/pt-br/concepts/security/least-privilege.md)
- [AI agent](/pt-br/concepts/ai-ml/ai-agent.md)
- [Fine-tuning](/pt-br/concepts/ai-ml/fine-tuning.md)
- [Low-rank adaptation (LoRA)](/pt-br/concepts/ai-ml/lora.md)
- [Tool-call guard](/pt-br/concepts/security/tool-call-guard.md)
- [Credit assignment](/pt-br/concepts/ai-ml/credit-assignment.md)
- [Direct preference optimization (DPO)](/pt-br/concepts/ai-ml/direct-preference-optimization.md)
