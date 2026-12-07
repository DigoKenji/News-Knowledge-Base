---
type: Article Summary
title: Como a Ramp constrói com IA
description: A Ramp trata a IA como um sistema de engenharia economicamente gerido, roteando modelos e capacidade pelo custo, enquanto agentes e humanos
  compartilham a revisão de código e a responsabilidade.
resource: https://newsletter.pragmaticengineer.com/p/how-ramp-builds-with-ai
tags:
- software-engineering
- agent-harness
- ai-agent
- ai-gateway
- model-context-protocol
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-06T06:47:00-03:00'
sources:
- resource: https://newsletter.pragmaticengineer.com/p/how-ramp-builds-with-ai
  title: How Ramp builds with AI
  author: Gergely Orosz
status: stable
source_url: https://newsletter.pragmaticengineer.com/p/how-ramp-builds-with-ai
source: Pragmatic Engineer
source_type: blog
published: '2026-12-02'
domain: software-engineering
concepts:
- agent-harness
- ai-agent
- ai-gateway
- model-context-protocol
- prompt-engineering
- inference-tradeoffs
- local-inference
- embedding
- fine-tuning
- multi-agent-orchestration
- adversarial-review
- human-in-the-loop
- version-control-code-review
- ci-cd
- quantization
- caching
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/42ebaf74172d81c08a88c047cc3bec85
lang: pt-br
translation_of: notes/software-engineering/2026-12-06-how-ramp-builds-with-ai.md
---

## 🎯 Tese central
A Ramp trata a IA como um sistema de engenharia que precisa ser operado de forma econômica: distribui o trabalho entre modelos e capacidade para controlar custos, usa agentes para escrever e revisar código sob responsabilidade humana, e mede engenheiros pelo impacto no negócio, e não pela quantidade de pull requests.

## 🧭 Por que o autor escreveu
O deep dive escrito por Gergely Orosz tratou de como a Ramp construiu sua própria infraestrutura e seus produtos de IA. Este episódio, com o CTO Rahul Sengottuvelu e o chefe de IA aplicada, Veeral Patel, acrescenta o detalhe do dia a dia: como a empresa gasta, escolhe modelos, revisa código e contrata. Se a tese estiver certa, as partes difíceis da engenharia de IA são operacionais e econômicas tanto quanto são questões de qualidade do modelo.

## Notas de patrocinadores no início
A página abre com três mensagens de patrocinadores. A turbopuffer diz que empresas como Anthropic, Cognition e Notion a usam para infraestrutura de busca. O WorkOS Atlas permite que equipes criem apps internos com IA e os publiquem atrás do login corporativo, com SSO, controle de acesso por papéis e logs de auditoria. A Linear é uma ferramenta de desenvolvimento de produto, e o patrocinador cita a migração de mais de 3.000 engenheiros e 19.000 repositórios no GitHub da Zalando para ela. Essas são as afirmações dos próprios patrocinadores e não fazem parte da história da Ramp.

A página também diz que a transcrição do episódio fica no topo e as marcas de tempo ficam no final. A transcrição não está no texto fornecido, então esta nota não a cobre.

## Neste episódio
O episódio é um complemento do artigo escrito "Inside Ramp's AI transformation". Ele cobre os três sistemas nomeados da Ramp: Inspect, um coding harness; Laminar, uma plataforma de agentes gerenciada; e Ramp Router, para roteamento inteligente de modelos.

> 🔎 Contexto adicional: A fonte escreve "Ramo Router" uma vez e "Ramp Router" em outros trechos; esta nota usa "Ramp Router" para o roteador de modelos.

Os tópicos do episódio, em ordem, são: como o CTO faz merge de centenas de pull requests, IA em formulários, menus suspensos (dropdowns) e nomes de estabelecimentos, como as equipes escolhem modelos, fine-tuning e capacidade ociosa de GPU, Laminar, Router e gastos com IA, onde os custos podem ser cortados, integração ao Inspect, agentes revisando o código uns dos outros, ajuda de on-call e rollbacks, vídeos antes e depois de correções de bugs narrados por IA, Glass (o espaço de trabalho com IA de toda a empresa da Ramp), não engenheiros contribuindo com código, líderes de engenharia que ainda programam, contratação de pessoas que sabem trabalhar com IA, criação de ferramentas internas para vender ao mercado, como o trabalho de engenharia está mudando e a confiança em IA.

### Agent harness (Inspect)
Um agent harness é o software em torno de um modelo de linguagem que o transforma em agente. Ele monta o contexto, expõe ferramentas, executa o loop, aplica regras e mantém o estado. O artigo chama o Inspect de coding harness da Ramp, e ele também é o ambiente de desenvolvimento em nuvem que os novos integrantes usam. Grande parte do trabalho com agentes do episódio passa por ele: PRs mesclados vindos de automações, agentes revisores e vídeos de correção de bugs. O Pragmatic Engineer tem um deep dive separado sobre por que a Ramp construiu o Inspect internamente, e o post vinculado "Why We Built Our Own Background Agent" é o relato da própria Ramp sobre o trabalho com agentes em background.

### AI gateway e roteamento de modelos (Ramp Router)
Um AI gateway é um proxy compartilhado entre aplicações e provedores de LLM. Ele centraliza em um só lugar o roteamento, a autenticação, o controle de custos, os limites de taxa, o cache, o logging e as políticas. O artigo descreve o Ramp Router como roteamento inteligente de modelos, e o episódio mostra uma decisão de roteamento em ação: o trabalho passa automaticamente para um tier flex mais barato quando se qualifica (conclusão 3). O episódio também cobre o acompanhamento dos gastos com IA, que é o papel de controle de custos de um gateway. O post vinculado "Introducing Router.com" é o anúncio de lançamento da Ramp.

### Plataforma de agentes gerenciada (Laminar)
Um agente de IA é um sistema em que um modelo de linguagem decide, passo a passo, quais ações tomar com ferramentas, observa os resultados e se adapta, dentro de limites definidos. Uma plataforma de agentes gerenciada executa esse loop como serviço, para que as equipes não precisem construir sozinhas o agendamento, o acesso às ferramentas e o tratamento de estado. O artigo nomeia o Laminar como a plataforma de agentes gerenciada da Ramp e vincula "Building Laminar: Ramp's Managed Agents Platform", que é o lugar para conferir o design dele. O artigo também vincula o Claude Managed Agents, um produto separado que o artigo não relaciona ao Laminar.

## Conclusões da conversa com Rahul e Veeral
O artigo lista doze conclusões que não estão no deep dive escrito. Elas são expandidas abaixo, na ordem original.

**Conclusão 1. O CTO faz merge de 100 a 300 PRs por mês.** Rahul diz que boa parte dos seus merges vem de automações do Inspect. O restante são tarefas que ele teria delegado a engenheiros antes da IA. Agora ele mesmo consegue fazê-las com o agente de codificação.

### Controle de versão e revisão de código
Controle de versão registra cada mudança no código, incluindo quem a fez, o que mudou, quando e por quê, para que as equipes possam trabalhar em paralelo e reverter alterações. A revisão de código acrescenta a verificação de um segundo engenheiro antes que a mudança seja mesclada. Neste episódio, a unidade de trabalho é o pull request, e tanto o volume de merges do CTO quanto o processo de revisão por agentes nas conclusões 7 e 8 se apoiam nele. Medir uma equipe pelo volume de PRs é o que a conclusão 12 rejeita.

**Conclusão 2. A Ramp combina inferência própria com provedores de IA.** A Ramp compra tokens dos grandes laboratórios e de vários provedores open source. Para modelos menores, ela roda a própria inferência, por exemplo para modelos de embedding, re-rankers e alguns LLMs menores servidos em SGLang ou vLLM. Essa inferência roda tanto em provedores de GPU gerenciados quanto em capacidade de GPU contratada dos grandes provedores de nuvem.

### Inferência local
Inferência local significa rodar um modelo em hardware que você controla, em vez de chamar a API de um provedor, de modo que os dados permanecem naquela máquina. A versão do artigo sobre "inferência própria" é mais flexível: ela roda em provedores de GPU gerenciados e em capacidade de GPU na nuvem, não apenas em hardware que a Ramp possui. A principal razão para dividir o trabalho dessa forma é custo e controle para modelos pequenos o bastante para serem servidos a baixo custo.

### Embedding
Um embedding é uma lista aprendida de números, um vetor, que representa um item de forma que itens com significado semelhante fiquem próximos. Segundo o artigo, os modelos de embedding estão entre os modelos pequenos que a Ramp serve internamente. Eles normalmente alimentam recuperação e busca, em que o sistema compara vetores em vez de casar palavras exatas.

> 🔎 Contexto adicional: Um re-ranker é um modelo que reordena um conjunto de resultados recuperados por relevância. O artigo lista os re-rankers ao lado dos modelos de embedding, mas não dá mais detalhes.

**Conclusão 3. Tiers flex deixam os tokens de IA com cerca de metade do preço à noite e nos fins de semana.** OpenAI e Anthropic oferecem um tier flex sem tempo garantido até o primeiro token. Veeral diz que, fora dos horários de pico, esse tier tem o mesmo desempenho do tier padrão cerca de metade do tempo, então a Ramp muda para ele automaticamente.

### Vazão, latência e custo de inferência
Servir um modelo envolve um equilíbrio entre latência, vazão e custo. Tamanho de lote, hardware, quantização e cache cada um melhora um desses aspectos à custa de outro. O caso da Ramp é um tier que abre mão de uma garantia de serviço em troca de um preço menor. O preço menor vale fora dos horários de pico, quando o tier costuma ser tão rápido quanto o padrão.

> 🔎 Contexto adicional: Tempo até o primeiro token é o atraso antes que chegue o primeiro token de saída. Um tier sem garantia nesse ponto pode ser mais lento em alguns momentos, e o artigo diz que, fora dos horários de pico, ele é tão rápido quanto o padrão cerca de metade do tempo.

**Conclusão 4. Novas abstrações de API ajudam quase tanto quanto modelos mais inteligentes.** Rahul dá quatro exemplos. Chat completions fez as pessoas pensarem em agentes como assistentes, e não como completação de texto. O MCP deu aos componentes uma nova forma de se comunicar. As agent skills tornaram os prompts mais reutilizáveis e combináveis. A API de decisão da Jev é um bloco de construção de baixa latência e muito barato, e surpreendentemente confiável.

### Model Context Protocol (MCP)
O MCP é um protocolo aberto baseado em JSON-RPC que padroniza como aplicações de IA se conectam a ferramentas externas, fontes de dados e prompts. Qualquer cliente compatível pode usar um servidor que fale o protocolo, então uma equipe constrói a conexão uma vez só. O ponto do artigo é que esse tipo de conector teve tanta importância para a produtividade quanto um novo modelo. A especificação vinculada está em modelcontextprotocol.io.

### Prompt engineering e agent skills
Prompt engineering é o design das instruções, exemplos e contexto dados a um modelo para que ele produza a saída desejada sem alterar seus pesos. As agent skills, às quais o artigo vincula agentskills.io, empacotam prompts para que possam ser reutilizados e combinados. A afirmação do artigo é que isso tornou os prompts mais reutilizáveis e combináveis em todo o trabalho, que é o ganho de produtividade que Rahul descreve.

**Conclusão 5. O gasto com IA tem uma cauda longa.** Rahul diz que uma pequena porcentagem de pessoas, funcionalidades ou modelos responde pela maior parte do gasto, então um pequeno conjunto de intervenções corta muito os custos. O exemplo é o modelo Luna, da OpenAI, cerca de 50 vezes mais barato por tarefa do que o Astra, também da OpenAI. Centenas de usuários do Luna podem, portanto, gastar menos do que um punhado de usuários do Astra.

**Conclusão 6. Novos integrantes não configuram mais ambientes de desenvolvimento locais.** Os novos integrantes usam o Inspect, o ambiente de desenvolvimento em nuvem da Ramp. Os engenheiros trabalham pela interface web, pela CLI ou pelo Slack, então não há configuração local.

**Conclusão 7. A profundidade da revisão é um trade-off com o custo.** O artigo diz que é possível gastar dezenas de milhares de dólares em uma revisão completa de um único PR, fazendo agentes debaterem entre si. Ele chama isso de um exemplo extremo que mostra que a profundidade da revisão costuma ser trocada por tokens gastos.

### Revisão adversarial
A revisão adversarial usa um agente ou revisor separado, cujo trabalho é tentar refutar uma mudança proposta antes que ela seja aceita. O agente revisor do artigo debate a mudança com o agente que a escreveu. Sua força é que autor e revisor não compartilham os mesmos pontos cegos. Seu custo é que cada rodada extra de contestação gasta tokens, e é por isso que a conclusão 7 trata a profundidade como uma decisão de orçamento.

**Conclusão 8. Review Buddy e Stamp Buddy são o mesmo agente com configurações diferentes.** O Review Buddy faz a revisão de código por IA. O Stamp Buddy decide se é preciso um revisor humano. Ambos são sessões do Inspect, configuradas de formas diferentes e executadas em sessões independentes.

### Orquestração multiagente
Orquestração multiagente coordena vários agentes com papéis diferentes, decidindo quem age e quando, e como eles passam o trabalho adiante e compartilham estado. O Review Buddy e o Stamp Buddy são um pequeno exemplo: dois papéis no fluxo de revisão, um verificando o código e outro decidindo sobre a participação humana. O artigo não descreve em detalhes o mecanismo de coordenação, então o padrão é mostrado aqui apenas no nível que o artigo oferece.

**Conclusão 9. A Ramp testa PRs que vão para produção sem envolvimento humano.** Isso ainda não está em produção. A ideia é que, quando o Review Buddy e o Stamp Buddy forem confiáveis, certas mudanças com risco garantidamente baixo possam chegar à produção sem humanos no circuito.

### Human-in-the-loop
Human-in-the-loop é uma prática de governança em que uma pessoa designada revisa ou aprova a saída da IA antes que uma ação seja tomada. O plano da Ramp na conclusão 9 reduz o papel humano para mudanças classificadas como de baixo risco. O artigo liga isso à responsabilização: a discussão sobre on-call e rollback no episódio trata de quem responde quando uma mudança conduzida por agente falha.

### Integração contínua e entrega contínua (CI/CD)
Integração contínua verifica cada mudança com builds e testes automatizados. Entrega contínua mantém o código pronto para ser lançado, de modo que ele possa chegar à produção por um pipeline automatizado. O experimento da Ramp trata de um PR que vai do merge à produção sem nenhuma etapa humana, então depende de a verificação no pipeline ser confiável para aquela classe de mudança.

**Conclusão 10. A Ramp deixou em grande medida de fazer fine-tuning de modelos.** A visão da Ramp é que o fine-tuning é uma aposta contra as melhorias de escala dos modelos. São dados três motivos. Primeiro, o trabalho se repete a cada nova versão do modelo, que pode ser bem melhor e tornar o fine-tuning inútil. Segundo, com centenas de funcionalidades e muito fine-tuning, é difícil saber quais dados entraram no modelo. Terceiro, um modelo ajustado pode se comportar de forma estranha. A Ramp ainda faz fine-tuning raramente, em casos de uso de alto volume em que a equipe tem certeza de que uma vantagem duradoura é possível.

### Fine-tuning
Fine-tuning é continuar o treinamento de um modelo pré-treinado com um conjunto de dados menor e específico para uma tarefa. Ele altera os pesos do modelo, então o resultado precisa ser refeito quando o modelo base muda, que é o problema do trabalho repetido descrito no artigo. O custo é um modelo cujo comportamento é mais difícil de rastrear até os dados. Ele faz sentido quando a tarefa é restrita, o volume é alto e o ganho deve durar.

> ❌ **Anti-padrão — fine-tuning para suprimir uma classe de erros:** treinar um modelo para evitar um erro específico. **Por que as pessoas fazem isso:** a primeira correção costumeira para um erro é uma instrução que diz ao modelo qual erro não cometer, e o artigo não diz mais sobre a motivação. **Consequência:** o artigo alerta que o modelo pode sair da distribuição e começar a agir sobre a "correção" de maneiras inesperadas. **Correção:** faça fine-tuning apenas onde a equipe espera uma vantagem duradoura em alto volume, e verifique efeitos colaterais antes de depender dele.

**Conclusão 11. A Ramp não tem o papel de gerente de engenharia, e nunca teve.** Veeral diz que a Ramp nunca contratou gerentes de engenharia que não programassem ou que não soubessem programar, e que a empresa sempre acreditou no modelo "player/coach". O artigo chama isso de surpresa.

### Modelo player/coach
No modelo player/coach, o líder ainda faz o trabalho técnico que espera dos demais, ao mesmo tempo em que orienta. O artigo apresenta a versão da Ramp como o motivo de não ter uma camada de gestão que deixe de programar. É tanto uma regra de contratação quanto uma escolha de organograma.

**Conclusão 12. Para avaliações de desempenho, o impacto no negócio pesa mais do que a quantidade de PRs.** A Ramp foca no impacto para o negócio e para o cliente, não no número de pull requests. Os PRs não são ignorados; apenas não são uma métrica principal. O artigo relaciona isso a uma discussão anterior de podcast sobre promoções e avaliações de desempenho na Anthropic, com Katelyn Lesse.

## Os deep dives do Pragmatic Engineer relevantes para este episódio
O artigo lista estes como deep dives relacionados e não oferece resumos, então esta nota não os expande:
- Por que a Ramp construiu seu próprio agente de codificação interno, o Inspect
- Inside OpenAI's agentic software factory
- How building software is changing at Anthropic
- What's the ROI of software engineers' spending on AI?
- Inference engineering for software engineers
- AI SRE: what is it, how could it change on-call and does it work?
- How Uber uses AI for development: inside look
- AI Engineering in the real world
- Software factories and code reviews with Harjot Gill
- Uber's AI infra, from the inside

## Marcas de tempo
Os horários abaixo são posições no episódio, não no artigo.

| Horário | Trecho |
|---|---|
| 00:00 | Abertura |
| 02:50 | Como Veeral e Rahul entraram na Ramp |
| 04:51 | Como o CTO da Ramp faz merge de centenas de PRs em um mês |
| 10:13 | Colocando IA em formulários, menus suspensos e nomes de estabelecimentos |
| 13:42 | Ramp Labs e como as equipes escolhem modelos |
| 20:15 | Fine-tuning, inferência e capacidade ociosa de GPU |
| 27:22 | Laminar, a plataforma de agentes gerenciada da Ramp |
| 34:38 | Ramp Router e acompanhamento dos gastos com IA |
| 40:20 | Onde a Ramp procura cortar custos de IA |
| 43:32 | Integração e trabalho com o Inspect |
| 47:59 | Como agentes revisam o código uns dos outros |
| 51:21 | Ajuda de on-call, rollbacks e responsabilidade humana |
| 56:03 | Vídeos antes e depois de correções de bugs narrados por IA |
| 1:00:20 | Glass, o espaço de trabalho com IA de toda a empresa da Ramp |
| 1:04:42 | Como não engenheiros contribuem com código e compartilham sessões de agentes |
| 1:08:50 | Líderes de engenharia que ainda programam |
| 1:10:27 | Contratação e avaliação de engenheiros que trabalham com IA |
| 1:18:43 | Criação de ferramentas internas e como levá-las ao mercado |
| 1:25:46 | Como os agentes estão mudando o trabalho de engenharia |
| 1:27:06 | Construir confiança em IA e o que vem depois |
| 1:32:05 | Recomendação de livro |
| 1:33:16 | Conclusões finais |

## Referências
- Veeral Patel: site https://veeralpatel.com/, X https://x.com/vral, LinkedIn https://www.linkedin.com/in/patelveeral/. O artigo não traz links para Rahul Sengottuvelu.
- Livro: Roll the Calls, de Ari Emanuel, recomendado por Veeral Patel: https://www.penguinrandomhouse.com/books/835662/roll-the-calls-by-ari-emanuel/. O artigo não dá motivo além da recomendação.

## Links
- Aquisição da Cohere.io pela Ramp: https://ramp.com/blog/welcome-cohere. O artigo cita a aquisição e vincula o anúncio da Ramp.
- Why We Built Our Own Background Agent: https://engineering.ramp.com/post/why-we-built-our-background-agent. Post de engenharia da Ramp sobre o agente em background.
- Building Laminar: Ramp's Managed Agents Platform: https://builders.ramp.com/post/building-laminar. Post da Ramp sobre a plataforma Laminar.
- How we built OCA, our AI on-call assistant: https://builders.ramp.com/post/how-we-built-oca-our-ai-on-call-assistant. Post da Ramp sobre seu assistente de on-call com IA.
- Introducing Router.com: https://ramp.com/blog/router-launch/. Post de lançamento do Router da Ramp.
- Introducing Glass: Learn things once: https://ramp.com/blog/introducing-glass. Post de lançamento do Glass.
- Ramp AI Index: https://ramp.com/data/ai-index#adoption#overall. Índice de IA da Ramp, que aponta para seus dados de adoção.

## Tecnologias, ferramentas e fornecedores
- Ramp Inspect: https://inspect.com. Coding harness e ambiente de desenvolvimento em nuvem da Ramp, tratado acima.
- Ramp Router: https://router.com/. Roteador de modelos da Ramp, tratado acima.
- Ramp Glass: https://ramp.com/glass. Espaço de trabalho com IA de toda a empresa da Ramp.
- Ramp Labs: https://labs.ramp.com/. Citado nas marcas de tempo do artigo como o lugar onde as equipes escolhem modelos.
- Jev AI: https://jevai.net/. Origem da API de decisão elogiada na conclusão 4.
- Gong: https://www.gong.io/. Citado sem mais contexto.
- CodeRabbit: https://www.coderabbit.ai/. Citado sem mais contexto.
- NVIDIA NeMo Switchyard: https://github.com/NVIDIA-NeMo/Switchyard. Citado sem mais contexto.
- Modal Labs: https://modal.com/. Citado sem mais contexto.
- OpenCode: https://opencode.ai/. Citado sem mais contexto.
- Modal Sandboxes: https://modal.com/docs/guide/sandbox. Citado sem mais contexto.
- Cloudflare Workers: https://developers.cloudflare.com/workers/. Citado sem mais contexto.
- Claude Managed Agents: https://platform.claude.com/docs/en/managed-agents/overview. Citado sem mais contexto.
- SGLang: https://github.com/sgl-project/sglang. Um servidor de inferência; o artigo roda LLMs menores nele.
- vLLM: https://vllm.ai/. Um servidor de inferência; o artigo roda LLMs menores nele.
- Model Context Protocol (MCP): https://modelcontextprotocol.io/. O protocolo tratado na conclusão 4.
- OpenAI Structured Outputs: https://platform.openai.com/docs/guides/structured-outputs. Citado sem mais contexto.
- Agent Skills: https://agentskills.io/. A forma de empacotar prompts reutilizáveis tratada na conclusão 4.

## Para o Kenji
Interpretação, não do autor: na sua atuação como arquiteto, o padrão da Ramp coloca roteamento de modelos, acompanhamento de gastos e agentes revisores atrás de plataformas compartilhadas, o que se alinha ao desenho de gateways e de governança. A questão que ele levanta é esta: no seu próprio portfólio, qual pequeno conjunto de cargas de trabalho concentra a maior parte do gasto com IA, e quem decide quando essas cargas passam para um tier mais barato?

## 📚 Plano de leitura
### Do artigo
- [Why We Built Our Own Background Agent](https://engineering.ramp.com/post/why-we-built-our-background-agent) — o raciocínio por trás do agente em background do Inspect.
- [Building Laminar: Ramp's Managed Agents Platform](https://builders.ramp.com/post/building-laminar) — o design da plataforma de agentes gerenciada.
- [How we built OCA, our AI on-call assistant](https://builders.ramp.com/post/how-we-built-oca-our-ai-on-call-assistant) — como um sistema de IA apoia o trabalho de on-call.
- [Introducing Router.com](https://ramp.com/blog/router-launch/) — o lançamento do roteador de modelos.
- [Introducing Glass: Learn things once](https://ramp.com/blog/introducing-glass) — como a Ramp mantém seu espaço de trabalho com IA para toda a empresa.
- [Ramp's acquisition of Cohere.io](https://ramp.com/blog/welcome-cohere) — a aquisição citada no artigo.
- [Ramp AI Index](https://ramp.com/data/ai-index#adoption#overall) — os dados da Ramp sobre adoção de IA.
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) — o protocolo por trás da conclusão 4.
- [Agent Skills](https://agentskills.io/) — empacotamento reutilizável de prompts, da conclusão 4.
- [Modal Sandboxes](https://modal.com/docs/guide/sandbox) — uma das ferramentas de sandbox citadas no artigo.
- [Roll the Calls](https://www.penguinrandomhouse.com/books/835662/roll-the-calls-by-ari-emanuel/) — o livro que Veeral recomenda.

### Para ir além
- Tiers flex ou de precificação em lote dos grandes laboratórios de IA — para verificar a garantia de latência que se abre mão por um preço menor.
- Revisão multiagente e revisão adversarial — para desenhar um orçamento de revisão compatível com o risco de cada mudança.
- Fine-tuning versus prompting e recuperação — para decidir quando um modelo customizado vale o seu custo de repetição.
- Liderança de engenharia no modelo player/coach — para comparar o modelo sem gestores da Ramp com as estruturas em que você trabalha.

## Conceitos
- [Agent harness](/pt-br/concepts/ai-ml/agent-harness.md)
- [AI agent](/pt-br/concepts/ai-ml/ai-agent.md)
- [AI gateway](/pt-br/concepts/ai-ml/ai-gateway.md)
- [Model Context Protocol (MCP)](/pt-br/concepts/ai-ml/model-context-protocol.md)
- [Prompt engineering](/pt-br/concepts/ai-ml/prompt-engineering.md)
- [Vazão, latência e custo de inferência](/pt-br/concepts/ai-ml/inference-tradeoffs.md)
- [Inferência local](/pt-br/concepts/ai-ml/local-inference.md)
- [Embedding](/pt-br/concepts/ai-ml/embedding.md)
- [Fine-tuning](/pt-br/concepts/ai-ml/fine-tuning.md)
- [Orquestração multiagente](/pt-br/concepts/ai-ml/multi-agent-orchestration.md)
- [Revisão adversarial](/pt-br/concepts/ai-ml/adversarial-review.md)
- [Human-in-the-loop](/pt-br/concepts/ai-ml/human-in-the-loop.md)
- [Controle de versão e revisão de código](/pt-br/concepts/software-engineering/version-control-code-review.md)
- [Integração contínua e entrega contínua (CI/CD)](/pt-br/concepts/software-engineering/ci-cd.md)
- [Quantização](/pt-br/concepts/ai-ml/quantization.md)
- [Cache (caching)](/pt-br/concepts/backend-systems/caching.md)
