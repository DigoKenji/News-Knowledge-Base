---
type: Paper Summary
title: 'Muitos erros benignos são melhores do que poucos graves: avaliando a gravidade de alucinações'
description: Alucinações em resumos feitos por LLMs variam em gravidade; a avaliação sensível à gravidade inverte o ranking dos modelos, e juízes baseados em LLM deixam passar erros plausíveis.
resource: https://arxiv.org/abs/2612.11636
tags:
- ai-ml
- hallucination
- llm-as-a-judge
- model-evaluation
- large-language-model
- open-weight-model
- inter-annotator-agreement
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-08T06:47:00-03:00'
sources:
- resource: https://arxiv.org/abs/2612.11636
  title: 'Many Benign Errors are Better than A Few Severe Ones: Evaluating Hallucination Severity'
  author: Sanjana Ramprasad, Pranav Mani, Chenhao Tan, Byron C. Wallace, Elisa Ferracane
status: stable
source_url: https://arxiv.org/abs/2612.11636
source: arXiv
source_type: arxiv
published: '2026-12-07'
domain: ai-ml
concepts:
- hallucination
- llm-as-a-judge
- model-evaluation
- large-language-model
- open-weight-model
- inter-annotator-agreement
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/430baf74172d81deb956f7eb9abe87b8
lang: pt-br
translation_of: /notes/ai-ml/2026-12-08-many-benign-errors-are-better-than-a-few-severe-ones-evaluat.md
---

## 🎯 Em uma frase
Alucinações em resumos feitos por LLMs diferem em gravidade, e avaliar a gravidade pode inverter o ranking de um modelo: o GPT-4 tem mais trechos alucinados sinalizados por resumo que o Mistral-7B (3.63 contra 2.75), mas seus trechos são avaliados como menos implausíveis e com menos impacto.

## ❓ O problema
A factualidade em sumarização costuma ser medida de forma binária: uma afirmação é sustentada pelo documento-fonte ou não é. LLMs modernos frequentemente escrevem inferências que vão além da fonte, como uma conclusão razoável que o texto nunca afirma. Um rótulo binário trata uma inferência inofensiva e uma dose de medicamento fabricada do mesmo jeito, então uma equipe que ranqueia modelos pela taxa de alucinação pode escolher o modelo errado. Aqui, um "span" (trecho) é o menor pedaço do resumo que está errado, e "concordância entre anotadores" (kappa de Cohen) mede com que frequência dois avaliadores humanos concordam, descontando o acaso. A gravidade é difícil de medir porque avaliadores humanos aplicam limiares internos diferentes sobre o que conta como erro, de modo que o mesmo texto pode receber rótulos diferentes.

## 💡 A ideia
Os autores dividem a gravidade em duas perguntas em vez de uma única nota. A implausibilidade pergunta quão razoável é a afirmação dada a fonte e o conhecimento geral, ou seja, se um leitor chegaria à mesma interpretação. O impacto pergunta quanto dano ou mal-entendido resultaria se a afirmação fosse acreditada. O piloto deles mostrou que os avaliadores estavam respondendo perguntas diferentes com uma mesma escala: alguns julgavam quão provável era uma inferência, outros julgavam quão prejudicial seria um erro. Avaliar cada trecho nos dois eixos separados preserva distinções que uma nota única colapsa, de modo que uma afirmação pode ser plausível e perigosa, ou implausível e inofensiva.

## ⚙️ Como funciona
### Estrutura de gravidade e protocolo de anotação
Os anotadores primeiro marcam os menores trechos inconsistentes de cada resumo e, em seguida, avaliam cada trecho de forma independente em duas dimensões. A implausibilidade tem três respostas: Provável (a única interpretação possível), Razoavelmente provável (várias interpretações são igualmente plausíveis) e Pouco provável (outras interpretações são mais plausíveis). O impacto tem duas respostas: baixo ou alto. Os dados são a divisão feita pelo GenAudit de 504 resumos de seis modelos geradores sobre notícias do XSum, posts do Reddit e conversas médico-paciente do ACI-Bench, cada um anotado por três anotadores com formação em linguística, selecionados por um teste de triagem com 10 exemplos. O resultado é um benchmark publicado com rótulos de gravidade para verificação de afirmações ancoradas na fonte.

### Comparação de modelos por gravidade
Para cada modelo gerador, os autores calculam a taxa convencional (trechos alucinados sinalizados por resumo) e a média de implausibilidade e impacto de seus trechos. Para testar se os dois rankings concordam, fazem 2.000 reamostragens bootstrap dos documentos-fonte, mantendo os seis resumos de um mesmo documento juntos para que as comparações continuem pareadas. A afirmação deles é que um modelo pode ficar pior no ranking por taxa e melhor no ranking por gravidade, e isso se sustenta entre as reamostragens nas comparações envolvendo o GPT-4.

### LLM como detector de trechos e avaliador de gravidade
Dez modelos juízes recebem o prompt com a fonte e o resumo, e devem listar os trechos inconsistentes e avaliar a implausibilidade e o impacto de cada trecho em uma única passagem. A detecção é medida por F1 em nível de trecho contra os trechos marcados por todos os anotadores, com precisão e recall reportados separadamente. A gravidade é medida pela concordância com o rótulo humano majoritário, mas apenas nos trechos que tanto o juiz quanto pelo menos dois humanos sinalizaram. Os autores então separam o recall por implausibilidade e impacto avaliados pelos humanos, para ver quais tipos de erro os juízes deixam passar.

## 🧪 Evidências
| Cenário | Referência | Este artigo | Métrica |
|---|---|---|---|
| GPT-4 vs Mistral-7B | Trechos por resumo: GPT-4 3.63, Mistral 2.75 (GPT-4 parece pior) | GPT-4 tem implausibilidade menor em 100% e impacto menor em 96.8% das reamostragens bootstrap | Trechos por resumo; média das avaliações de gravidade |
| GPT-4 vs LLaMA-7B | Trechos por resumo: GPT-4 3.63, LLaMA-7B 2.89 | GPT-4 tem implausibilidade menor em 98.9% e impacto menor em 98.0% das reamostragens | Trechos por resumo; média das avaliações de gravidade |
| GPT-4 vs Falcon-7B | Trechos por resumo: GPT-4 3.63, Falcon-7B 3.73 (intervalos sobrepostos, indistinguíveis) | Implausibilidade 1.78 contra 2.40; impacto 1.40 contra 1.69 (ICs não sobrepostos) | Média de implausibilidade e impacto |
| Gravidade de todos os trechos alucinados | Binária: cada trecho conta como uma alucinação | 29.2% altamente implausíveis e de alto impacto; 34.9% plausíveis e de baixo impacto; 29% moderadamente implausíveis, sendo 57% desses de alto impacto | Proporção de trechos |
| Concordância entre anotadores em trechos marcados por todos os três vs. por apenas um | Apenas presença (binária) | Implausibilidade 0.83 contra 0.58; impacto 0.88 contra 0.68 | Média da avaliação de gravidade |
| Limiar do anotador 2 | Marca cerca da metade dos trechos dos outros dois | 85% dos trechos que ele marcou foram avaliados como de alto impacto; 67% destes como altamente implausíveis | Proporção dos trechos marcados |
| Concordância entre anotadores humanos | Nenhuma reportada | Kappa 0.48 (implausibilidade, moderada); 0.25 (impacto, razoável) | Kappa de Cohen par a par |
| Detecção de trechos por LLM | Llama3.1-70B: F1 0.47 (próximo melhor) | GPT-5.1 (com raciocínio): F1 0.49 | F1 em nível de trecho |
| Trechos implausíveis de alto impacto | Plausíveis e razoavelmente plausíveis: recall médio 0.28 e 0.32 | Implausíveis: recall médio 0.5 | Recall |
| Concordância de gravidade dos juízes | GPT-5.1: 37.5% em implausibilidade, 51.3% em impacto | Qwen2.5-72B: 80.9% em implausibilidade, 83.1% em impacto (apesar do F1 0.21) | Concordância percentual com humanos |

A tese de gravidade se apoia em um único conjunto de dados, com 504 resumos, três anotadores por resumo e seis modelos geradores com 64 a 89 resumos cada. A inversão de ranking é mostrada para o GPT-4 frente a três modelos, e a comparação com o Falcon-7B é um caso de intervalos sobrepostos. O artigo não faz nenhuma ablação que teste duas dimensões contra uma única nota; o argumento para separá-las se apoia na discussão do piloto. A concordância de gravidade dos juízes é calculada apenas sobre os trechos que ambos os lados encontraram, então esses percentuais descrevem os erros mais fáceis.

## ⚠️ Limitações
- Os autores observam que implausibilidade e impacto podem não capturar todos os aspectos relevantes de gravidade, e que mudanças específicas de domínio podem ser necessárias para uma avaliação de risco real.
- Os autores observam que as avaliações de gravidade podem depender da formação e da expertise de domínio dos anotadores, e que a anotação consome tempo e custa caro ($25-$30 por hora para anotadores com formação em linguística), o que limita a escala.
- Os autores dizem que as avaliações de gravidade feitas por LLMs precisam de mais validação nos trechos que humanos encontraram e que os juízes LLM deixaram passar.
- 🔎 Contexto adicionado: o artigo descreve a formação linguística de seus anotadores, mas não a formação clínica, embora o domínio médico-paciente seja justamente onde os próprios exemplos do artigo mostram que a gravidade mais importa.
- 🔎 Contexto adicionado: a concordância de gravidade dos juízes é medida apenas nos trechos que o juiz também detectou, e o recall é menor para erros sutis. Os números de concordância em destaque provavelmente superestimam o quão bem os juízes avaliam os erros sutis que deixam passar.

## 🏗️ O que isso significa para construir sistemas
Esta é uma interpretação, não uma afirmação dos autores. Um rótulo de gravidade poderia ficar ao lado de uma verificação binária de fidelidade em um pipeline de avaliação: cada afirmação sinalizada recebe um rótulo de implausibilidade e um de impacto, e o portão de liberação observa os trechos de alto impacto em vez da contagem total de trechos. Os custos são a anotação humana no início (o artigo usou três avaliadores treinados por resumo, mais uma rodada de triagem) e a validação contínua de qualquer juiz LLM contra esses humanos. Para confiar nisso, você precisaria de rótulos do seu próprio domínio, de concordância medida no seu próprio conteúdo (o kappa de 0.25 para impacto, considerado apenas razoável pelo artigo, é um alerta) e de evidências de que os juízes capturam erros de alto impacto que hoje deixam passar.

## 🔑 Principais conclusões
- A taxa de alucinação sozinha pode ranquear modelos de forma errada. O GPT-4 sinaliza mais trechos por resumo que o Mistral-7B (3.63 contra 2.75), mas seus trechos são avaliados como menos implausíveis e com menos impacto em 100% e 96.8% das reamostragens bootstrap, respectivamente.
- Dois modelos podem ter a mesma taxa de erro e riscos diferentes. GPT-4 e Falcon-7B têm taxas sobrepostas (3.63 contra 3.73), mas a implausibilidade do Falcon é 2.40 contra 1.78, e seu impacto é 1.69 contra 1.40.
- A discordância entre anotadores se concentra nos casos limítrofes. Trechos marcados pelos três anotadores têm média 0.83 em implausibilidade e 0.88 em impacto, contra 0.58 e 0.68 para trechos marcados por apenas um.
- Juízes LLM detectam melhor os erros óbvios do que os plausíveis. O recall em trechos implausíveis de alto impacto é 0.5, contra 0.28 e 0.32 para trechos plausíveis e razoavelmente plausíveis.
- Detecção e avaliação de gravidade se separam. O melhor detector (GPT-5.1 com raciocínio, F1 0.49) está entre os avaliadores mais fracos em implausibilidade (37.5%), enquanto o Qwen2.5-72B (F1 0.21) chega a 80.9% e 83.1% de concordância.
- Trate os rótulos de gravidade como um sinal ruidoso. A concordância de impacto entre humanos é apenas razoável (kappa 0.25), e os juízes subestimam o impacto com muito mais frequência do que o superestimam.

## 📚 Plano de leitura
### Do artigo
- [Hallucination severity annotations dataset (Hugging Face)](https://huggingface.co/datasets/srampras/hallucination-severity-annotations) - o benchmark publicado; confira você mesmo a concordância e os números por modelo.
- [Ramprasad et al., 2024, alucinações circunstanciais em sumarização de diálogos](https://aclanthology.org/2024.acl-long.677/) - trabalho anterior dos autores sobre inferências que não estão literalmente na fonte.
- [TofuEval (Tang et al., 2024)](https://aclanthology.org/2024.naacl-long.251/) - origem do exemplo da Figura 1 e da visão de que alucinações são mudanças de sentido sutis.
- [Cao et al., 2022, alucinado mas factual](https://aclanthology.org/2022.acl-long.236/) - o enquadramento de factualidade versus alucinação que o artigo contrapõe.
- [Pavlick and Kwiatkowski, 2019, desacordos inerentes em inferência textual](https://aclanthology.org/Q19-1043/) - o argumento de que a discordância entre anotadores sinaliza ambiguidade, usado pelo artigo para interpretar seus dados de concordância.
- [Blog da Vectara, por que o DeepSeek-R1 alucina tanto](https://www.vectara.com/blog/why-does-deepseek-r1-hallucinate-so-much) - a motivação dos autores para o debate sobre taxas; é um blog de fornecedor, não revisado por pares.

### Para aprofundar
- GenAudit (Krishna et al., 2024, arXiv:2402.12566) - o benchmark de factualidade em nível de trecho que este conjunto de dados estende.
- Goyal and Durrett (2021), annotating fine-grained factuality in summarization (arXiv:2104.04302) - a fonte do artigo para explicar por que inferências e implicaturas são difíceis de rotular.
- Kappa de Cohen e como interpretá-lo - necessário para julgar se 0.48 e 0.25 são bons o bastante para os seus próprios rótulos.
- Validação de LLM como juiz contra rótulos humanos - como verificar um juiz nos trechos que humanos encontraram, incluindo os que o juiz deixou passar.

## Conceitos
- [Alucinação](/pt-br/concepts/ai-ml/hallucination.md)
- [LLM-as-a-judge](/pt-br/concepts/ai-ml/llm-as-a-judge.md)
- [Avaliação de modelos e métricas](/pt-br/concepts/ai-ml/model-evaluation.md)
- [Modelo de linguagem de grande porte e modelo fundacional](/pt-br/concepts/ai-ml/large-language-model.md)
- [Modelo de pesos abertos](/pt-br/concepts/ai-ml/open-weight-model.md)
- [Concordância entre anotadores](/pt-br/concepts/data/inter-annotator-agreement.md)
