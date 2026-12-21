---
type: Paper Summary
title: 'USC AIHub: Projeto e Caracterização Empírica de Infraestrutura Compartilhada de IA Generativa para o Ensino Superior'
description: Quatro H100 podem servir a IA compartilhada de uma universidade para chat, APIs e RAG, mas
  agentes custam muito mais tempo e a latência do primeiro token aumenta com a concorrência.
resource: https://arxiv.org/abs/2612.06141
tags:
- cloud-infra
- rag
- ai-gateway
- ai-agent
- inference-tradeoffs
- latency-throughput
- local-inference
- open-weight-model
- llm-as-a-judge
- model-evaluation
- large-language-model
- answer-coverage
- abstention
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-04T06:47:00-03:00'
sources:
- resource: https://arxiv.org/abs/2612.06141
  title: 'USC AIHub: Design and Empirical Characterization of Shared Generative AI Infrastructure for Higher Education'
  author: Nathan Elger, Jun Zhou, Ben Torkian, Adam Frederiksen, Myk Milligan, Bob Doran, David Reddy, Paul Sagona et al.
status: stable
source_url: https://arxiv.org/abs/2612.06141
source: arXiv
source_type: arxiv
published: '2026-12-03'
domain: cloud-infra
concepts:
- rag
- ai-gateway
- ai-agent
- inference-tradeoffs
- latency-throughput
- local-inference
- open-weight-model
- llm-as-a-judge
- model-evaluation
- large-language-model
- answer-coverage
- abstention
- quantization
- model-serving
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/42cbaf74172d81bfabdbcf26035203c5
lang: pt-br
translation_of: /notes/cloud-infra/2026-12-04-usc-aihub-design-and-empirical-characterization-of-shared-ge.md
---

## 🎯 Em uma frase
Um serviço-piloto de IA universitária, executado em um servidor com quatro GPUs NVIDIA H100, atende cargas de chat, API, agente de programação, recuperação e imagem, e seu melhor modelo no MMLU alcança 92.7% de sucesso de tarefa de ponta a ponta. Mesmo assim, o artigo mostra que acurácia, cobertura, latência e custo de agentes se contrapõem entre si.

## ❓ O problema
Universidades querem IA generativa para ensino, pesquisa e trabalho com software. Manter uma implantação de modelo separada para cada grupo é difícil, enquanto depender apenas de APIs externas limita o controle sobre dados, uso e planejamento de capacidade. Um serviço de campus compartilhado pode reunir GPUs (processadores gráficos) caras e oferecer um único conjunto de interfaces, mas precisa servir vários modelos com tamanhos e motores de serving diferentes, tratar autenticação, manter tempos de resposta interativos aceitáveis e suportar cargas com necessidades de recursos muito diferentes. Duas medidas importam para os usuários e são fáceis de deixar passar despercebidas: a cobertura de respostas (com que frequência o modelo devolve uma resposta utilizável) e a latência de cauda (a extremidade lenta dos tempos de resposta, aqui reportada como o percentil 99, P99).

## 💡 A ideia
Os autores não propõem um novo modelo. Eles integram partes open source existentes (Open WebUI, LiteLLM, Ollama e vLLM) em um único serviço e então medem como quatro cargas representativas se comportam nesse hardware compartilhado. O ponto central é que um único número de acurácia esconde o que o usuário experimenta: um modelo pode ser preciso sempre que responde, mas ainda falhar com os usuários se frequentemente não devolver nada, e recuperação ou agentes podem elevar a qualidade ao mesmo tempo em que adicionam muito tempo e muitos tokens. Por isso o artigo reporta, lado a lado, correção, cobertura, latência, ancoragem (grounding) e abstenção. Os autores não usam nenhuma analogia.

## ⚙️ Como funciona
### Implantação em dois planos (contribuição i)
Os usuários acessam uma máquina virtual leve de portal (4 vCPU, 7.5 GiB de RAM, sem GPUs), que executa nginx com TLS, Open WebUI, um gateway LiteLLM e Postgres. O portal autentica, contabiliza e roteia as requisições, e sua CPU fica cerca de 99% ociosa. O trabalho dos modelos roda em um plano de computação separado: um servidor Lenovo (NODE029) com quatro GPUs NVIDIA H100 de 80 GB, acessado por um enlace criptografado a partir do nó de login do HPC. Na configuração avaliada, a GPU 0 serve o GPT-OSS-20B pelo vLLM para programação e uso de API, as GPUs 1 e 2 hospedam modelos do Ollama (Qwen, Nemotron, Gemma e Llama), e a GPU 3 fica sem uso depois que a pilha de geração de imagens foi removida. Um escalonador que permite que tarefas do vLLM usem GPUs ociosas do cluster é apenas uma extensão proposta.

### Pilha de serving e roteamento
Open WebUI é a interface interativa: chat, predefinições de modelos personalizadas e coleções de Knowledge. O LiteLLM fica entre os clientes e os servidores de modelo, roteia as requisições e intermedeia as chaves de API; os autores dizem que ele está configurado para rastreamento de uso, orçamentos e controles de conteúdo, mas não auditaram essas funções. vLLM e Ollama são os motores que executam os modelos. O vLLM se baseia no PagedAttention, um método de gerenciamento de memória para serving de modelos. O artigo enfatiza que uma chamada de API a um modelo base não é o mesmo que uma requisição a uma predefinição do Open WebUI com Knowledge, que é intermediada pelo Open WebUI e não aparece como um ID de modelo do LiteLLM.

### Caminho de recuperação (RAG)
Geração aumentada por recuperação (*retrieval-augmented generation*, RAG) significa encontrar documentos relevantes no momento da pergunta e colocá-los no prompt do modelo, para que ele responda a partir desse texto, e não apenas da memória. Aqui, os documentos são divididos em trechos (chunks), convertidos em embeddings e armazenados em uma coleção do Open WebUI; a pergunta do usuário recupera os trechos correspondentes, e o modelo responde com base neles. No teste SciQ, a coleção continha apenas as passagens de apoio, com as perguntas e as chaves de resposta retidas. No teste de documentos institucionais, apenas os seis documentos de origem foram carregados. O endpoint de RAG devolve metadados da fonte em cada requisição, mas os autores observam que a presença de metadados não prova que as passagens eram relevantes nem que a resposta foi fiel a elas.

### Cargas de avaliação e métricas (contribuições ii a vi)
A avaliação faz quatro perguntas em nível de aplicação, além de um teste de carga no backend. O MMLU envia 50 perguntas de cada uma de seis disciplinas para cinco modelos implantados, com um prompt restrito de quatro alternativas. O HumanEval compara uma chamada direta ao GPT-OSS-20B com o Codex rodando sobre o mesmo modelo vLLM, em que o Codex pode ler arquivos, executar testes e revisar o código. O artigo define as métricas do MMLU da seguinte forma:

```text
answer accuracy = correct responses / valid responses
answer coverage = valid responses / all requests
task success    = correct responses / all requests
```

Válido significa que a resposta está bem formada e não está ausente nem falhou. O sucesso da tarefa é a métrica mais rigorosa, porque respostas malformadas, ausentes e com falha contam como não bem-sucedidas. Para o HumanEval, a métrica principal é:

```text
HumanEval pass rate = tasks passing all tests / 164
```

Cada tarefa é verificada com testes independentes em contêineres Docker restritos. Os autores também definem um acerto de documento esperado (o texto recuperado contém o identificador do documento SciQ correspondente), mas afirmam que se trata de um diagnóstico de recuperação, não de prova de que o modelo se apoiou na evidência.

## 🧪 Evidências
| Cenário | Baseline | Este artigo | Métrica |
|---|---|---|---|
| MMLU, 300 requisições por modelo | GPT-OSS 20B: 91.3% de sucesso da tarefa, 0.62 s de latência mediana | Nemotron 33B: 92.7% de sucesso da tarefa, 1.38 s de latência mediana | Sucesso da tarefa; latência mediana da requisição |
| MMLU, acurácia em respostas válidas | Gemma 12B: 91.5% | Qwen 35B: 95.6% (mas 87.7% de sucesso da tarefa, 91.7% de cobertura) | Acurácia de resposta |
| HumanEval, 164 tarefas (contribuição iii) | Execução 1 do Codex: 68/164 (41.5%); execução 2: 78/164 (47.6%) | GPT-OSS-20B direto: 151/164 (92.1%) | Tarefas que passam em todos os testes |
| HumanEval, tempo de execução e tokens | Direto: 1.35 s de mediana, 752 tokens reportados por tarefa | Execução 1 do Codex: 23.0 s de mediana, 189,284 tokens reportados por tarefa | Tempo de execução; tokens reportados |
| SciQ, 99 perguntas cobertas (contribuição iv) | Qwen de baseline: 93/99 (93.9%), 2.58 s de mediana | RAG: 98/99 (99.0%), 1.59 s de mediana | Respostas corretas; latência |
| SciQ, 201 perguntas fora do corpus | Baseline: 195/201 (97.0%), 2.55 s de mediana | RAG: 195/201 (97.0%), 5.64 s de mediana | Respostas corretas; latência |
| SciQ, todas as 300 perguntas | Baseline: 288/300 (96.0%) | RAG: 293/300 (97.7%) | Respostas corretas |
| Documentos institucionais, 72 perguntas de documento único | Baseline: 2/72 (2.8%) | RAG: 38/72 (52.8%) | Respostas corretas (correção provisória por IA) |
| Documentos institucionais, 12 perguntas entre documentos | Baseline: 0/12 (0.0%) | RAG: 1/12 (8.3%) | Respostas corretas |
| Documentos institucionais, todas as 96 perguntas | Baseline: 14/96 (14.6%), 5.25 s de mediana | RAG: 51/96 (53.1%), 7.45 s de mediana | Sucesso da tarefa (abstenções corretas contam) |
| Visual sintético, com imagem (360 registros, contribuição v) | Sem imagem forçado: Qwen 35B 93/360 (25.8%); Gemma 12B 77/360 (21.4%) | Qwen 35B 360/360; Gemma 12B 360/360 | Respostas corretas |
| Visual sintético, pares contrafactuais (60 por modelo) | Não se aplica | Qwen 35B 60/60; Gemma 12B 60/60 | Ambas as variantes corretas |
| Backend vLLM, GPT-OSS-20B (contribuição vi) | Concorrência 1: 324.33 tokens de saída/s, 14.18 ms de TTFT mediano | Concorrência 64: 5,455.95 tokens de saída/s, 441.24 ms de TTFT mediano | Tokens de saída/s (16.8 vezes); tempo até o primeiro token |

A tabela do MMLU mostra por que uma única métrica não basta: o Llama 3.1 8B responde a todas as requisições (100.0% de cobertura), mas atinge apenas 47.7% de sucesso da tarefa. Nas demais cargas, a recuperação ajuda principalmente onde a baseline não tem o conhecimento. No SciQ, onde a baseline já passa em 96.0%, o RAG acrescenta pouco, enquanto em documentos institucionais recentes o sucesso da tarefa sobe de 14.6% para 53.1%. Os autores também reportam que o ganho de vazão de 16.8 vezes entre a concorrência 1 e 64 vem acompanhado de um aumento de 31.1 vezes no tempo mediano até o primeiro token; o texto dá 0.624 s para a latência do GPT-OSS-20B, onde a Tabela 1 mostra 0.62 s.

Esses resultados não estabelecem significância estatística nem causalidade. Os autores afirmam que o ganho de cinco perguntas no SciQ coberto não é estatisticamente significativo, e as amostras institucionais e visuais são pequenas (12 itens entre documentos, uma execução por cenário). A comparação do HumanEval mede uma única chamada contra um agente que pode executar testes, não uma comparação de modelos. As tarefas visuais são simples e baseadas em templates, e os autores dizem que provavelmente são fáceis demais para separar modelos de visão mais fortes.

## ⚠️ Limitações
- A comparação entre modelos está confundida por capacidade, quantização ou configurações de inferência, motor de serving, atribuição de GPUs e carga compartilhada.
- O teste MMLU cobre 300 perguntas em seis disciplinas por modelo e não mede a eficácia do ensino.
- O HumanEval pode subestimar o valor de agentes em repositórios maiores; existem apenas duas execuções completas do Codex (41.5% e 47.6%), e o estudo de repetição com sete tarefas é exploratório.
- O corpus do SciQ foi construído a partir das passagens de apoio do conjunto de teste, o que cria uma condição deliberadamente favorável; a correspondência de strings com o documento esperado pode deixar passar evidências alternativas adequadas.
- O benchmark de documentos recentes é pequeno e construído manualmente; suas notas são julgamentos provisórios do ChatGPT, não anotações humanas, e os rótulos de não respondível precisam de verificações independentes.
- O conjunto de dados visual é sintético e baseado em templates, com rótulos claros e perguntas simples de máximo ou de sequência; pontuações perfeitas sugerem um teto.
- O teste do vLLM é uma execução por cenário, usa prompts sintéticos de comprimento fixo e contorna o LiteLLM e o Open WebUI, portanto não é um desempenho de ponta a ponta.
- Não reportados: distribuições de latência por requisição, utilização de GPU, consumo de energia, teste de carga de um gateway de produção, resultados dos estudantes ou uma auditoria de segurança independente.
- 🔎 Contexto adicional: a linha entre documentos se apoia em 12 perguntas, então uma única resposta correta a mais muda a taxa em 8.3 pontos percentuais. Trate essas linhas como sinais a investigar, não como taxas estáveis.
- 🔎 Contexto adicional: o artigo conta uma abstenção como sucesso apenas para os itens designados como não respondíveis. Uma resposta errada e confiante e uma recusa errada têm custos diferentes para o usuário, e as métricas não atribuem preço a nenhum dos dois.

## 🏗️ O que isso significa para construir sistemas
Esta é uma interpretação, não uma afirmação dos autores. A ideia reutilizável é a separação entre um portal enxuto, apenas com CPU, que cuida de autenticação, contabilização e roteamento, e os backends de GPU por trás dele, que podem ser trocados ou escalonados; é aí que se encaixaria a extensão de inferência escalonada proposta pelos autores. Os custos são concretos: a recuperação elevou a latência mediana para documentos recentes de 5.25 s para 7.45 s, e o agente usou 189,284 tokens reportados por tarefa do HumanEval, contra 752 da geração direta. Antes de confiar em um serviço assim, você iria querer cobertura e latência de cauda reportadas ao lado da acurácia, avaliação humana cega das respostas, auditorias de recuperação que verifiquem se a passagem certa foi usada e um teste de carga repetido por toda a pilha do gateway.

## 🔑 Principais conclusões
- Avalie um serviço de IA compartilhado pela cobertura e pela latência, não apenas pela acurácia: o Qwen 35B tem 95.6% de acurácia de resposta, mas 87.7% de sucesso da tarefa, e o GPT-OSS-20B reporta 91.3% de sucesso da tarefa com mediana de 0.62 s.
- Programação com agentes é cara em tarefas pequenas: a primeira execução do Codex passou em 41.5% do HumanEval, contra 92.1% da geração direta, com tempo de execução mediano de 23.0 s contra 1.35 s.
- O RAG importa mais onde o modelo não tem o conhecimento: o sucesso da tarefa em documentos institucionais recentes subiu de 14.6% para 53.1%, enquanto no SciQ subiu apenas de 96.0% para 97.7%.
- A recuperação acrescenta latência: a mediana de resposta subiu de 5.25 s para 7.45 s em documentos institucionais e de 2.55 s para 5.64 s nas perguntas do SciQ fora do corpus.
- Concorrência compra vazão ao custo de responsividade: a vazão de saída no backend vLLM local subiu de 324.33 para 5,455.95 tokens/s (16.8 vezes) entre a concorrência 1 e 64, enquanto o tempo mediano até o primeiro token subiu de 14.18 ms para 441.24 ms.
- Dê aos modelos uma forma de se abster e meça isso separadamente: ambos os modelos multimodais devolveram NOT_VISIBLE em todas as 360 requisições sem imagem, e os autores afirmam que a abstenção deve ser pontuada à parte da correção factual.

## 📚 Plano de leitura
### A partir do artigo
- [Ollama](https://ollama.com) — o motor de hospedagem de modelos nas GPUs 1 e 2, que serve os modelos Qwen, Nemotron, Gemma e Llama.
- [LiteLLM](https://github.com/BerriAI/litellm) — o gateway que roteia as requisições e intermedeia as chaves de API à frente dos dois motores; leia para entender o que um gateway compartilhado faz.
- [Open WebUI](https://github.com/open-webui/open-webui) — a interface de chat e as coleções de Knowledge por trás dos resultados de RAG.
### Para se aprofundar
- PagedAttention, o método de gerenciamento de memória para serving de LLMs (Kwon et al., SOSP 2023) — a base do comportamento de vazão do vLLM.
- Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (Lewis et al., NeurIPS 2020) — a formulação original de RAG na qual o artigo se apoia.
- Evaluating Large Language Models Trained on Code (Chen et al., 2021) — o benchmark HumanEval e seu método de testes funcionais.
- Measuring Massive Multitask Language Understanding (Hendrycks et al., ICLR 2021) — o benchmark MMLU usado na comparação de modelos.
- Crowdsourcing Multiple Choice Science Questions (Welbl et al., 2017) — o conjunto de dados SciQ e suas passagens de apoio.
- Carolina Guide: A Multi-Agent RAG System with Institutional Guardrails (citado como referência 7) — um exemplo de aplicação que consumiria esse tipo de infraestrutura compartilhada.
- Designing Safety-Constrained LLM Systems for Public Health Information Access (Torkian and Zhou, 2026) — o trabalho sobre salvaguardas e controles operacionais que o artigo diz não medir.
- Hyperion: an AI-powered HPC cluster for sciences and humanities research (Zhou et al., 2026) — uma abordagem complementar de infraestrutura institucional do mesmo grupo.

## Conceitos
- [Geração aumentada por recuperação](/pt-br/concepts/ai-ml/rag.md)
- [Gateway de IA](/pt-br/concepts/ai-ml/ai-gateway.md)
- [Agente de IA](/pt-br/concepts/ai-ml/ai-agent.md)
- [Inferência: vazão/latência/custo](/pt-br/concepts/ai-ml/inference-tradeoffs.md)
- [Latência, vazão e latência de cauda](/pt-br/concepts/backend-systems/latency-throughput.md)
- [Inferência local](/pt-br/concepts/ai-ml/local-inference.md)
- [Modelo de pesos abertos](/pt-br/concepts/ai-ml/open-weight-model.md)
- [LLM-as-a-judge](/pt-br/concepts/ai-ml/llm-as-a-judge.md)
- [Avaliação de modelos e métricas](/pt-br/concepts/ai-ml/model-evaluation.md)
- [Grande modelo de linguagem e modelo de fundação](/pt-br/concepts/ai-ml/large-language-model.md)
- [Cobertura de respostas](/pt-br/concepts/ai-ml/answer-coverage.md)
- [Abstenção](/pt-br/concepts/ai-ml/abstention.md)
- [Quantização](/pt-br/concepts/ai-ml/quantization.md)

## 🔗 Conceitos
- [Model serving](/pt-br/concepts/ai-ml/model-serving.md)
