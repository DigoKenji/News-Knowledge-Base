---
type: Article Summary
title: Rodo o Qwen3.8–27B como meu agente pessoal local — e a experiência é incrível
description: Um modelo local de 27B sob um agent harness com memória pode dar conta da maior parte do trabalho diário
  de forma privada e com custo marginal próximo de zero.
resource: https://medium.com/@axdliu/i-run-qwen3-8-27b-as-my-local-personal-agent-and-it-feels-amazing-ddadf3179c9e
tags:
- ai-ml
- agent-harness
- agent-memory
- ai-agent
- hallucination
- human-in-the-loop
- inference-tradeoffs
- kv-cache
- quantization
- transformer
- large-language-model
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-02T06:47:00-03:00'
sources:
- resource: https://medium.com/@axdliu/i-run-qwen3-8-27b-as-my-local-personal-agent-and-it-feels-amazing-ddadf3179c9e
  title: I Run Qwen3.8–27B as My Local Personal Agent — And It Feels Amazing
  author: Arnold Liu
status: stable
source_url: https://medium.com/@axdliu/i-run-qwen3-8-27b-as-my-local-personal-agent-and-it-feels-amazing-ddadf3179c9e
source: Medium save
source_type: medium
published: '2026-08-17'
domain: ai-ml
concepts:
- agent-harness
- agent-memory
- ai-agent
- hallucination
- human-in-the-loop
- inference-tradeoffs
- kv-cache
- quantization
- transformer
- large-language-model
- local-inference
- linear-attention
- model-serving
selected_by: saved-backlog
content: member-session
complete: 'yes'
notion_url: https://app.notion.com/p/42abaf74172d81bc8a93e46bb5c33129
lang: pt-br
translation_of: /notes/ai-ml/2026-12-02-i-run-qwen3-8-27b-as-my-local-personal-agent-and-it-feels-am.md
---

## 🎯 Tese central
Um modelo local de 27B (Qwen3.8–27B, quantizado em 4 bits) rodando sob um [agent harness](/pt-br/concepts/ai-ml/agent-harness.md) com estado é bom o suficiente para atuar como um agente pessoal confiável no trabalho diário, de modo que tarefas rotineiras deixam de exigir chamadas pagas a APIs na nuvem.

## 🧭 Por que o autor escreveu
O autor vinha pagando chamadas de API na nuvem para trabalho rotineiro, como resumos, refatorações, itens de ação e rascunhos de respostas, algo em torno de \$40 a \$120 por mês e cerca de \$720 por ano. Além disso, sentia desconforto em enviar material privado de produto e de clientes a terceiros. Se a tese se sustentar, uma máquina de alta memória que ele já possuía pode dar conta da maior parte do trabalho diário com custo marginal próximo de zero e sem que os dados saiam do dispositivo.

## Introdução
O artigo começa dizendo que o Qwen3.8–27B é o primeiro modelo local em que o autor confia como agente pessoal para trabalho real, e não um brinquedo como os modelos locais anteriores. A afirmação se apoia em duas semanas de uso diário. O artigo não tem um título para este preâmbulo, então ele é rotulado aqui.

## Por que deixei de recorrer à API da nuvem

### Inferência local
Inferência local significa que o modelo roda em hardware que você controla, de modo que cada prompt é processado na sua máquina e não nos servidores de um provedor. As tarefas diárias do autor (resumir, refatorar, extrair itens de ação, rascunhar uma resposta) "não são ciência de foguetes", e ele diz que o modelo local se equipara à qualidade da nuvem nessas tarefas, mais ou menos. Depois que o hardware está pago, cada consulta extra custa apenas eletricidade, o que ele descreve como "custo marginal zero". Ele argumenta que a economia muda "quando o modelo local é bom o suficiente para 80% das tarefas diárias", e sugere que isso vale para um desenvolvedor solo ou uma equipe pequena.

> 🔎 Contexto adicionado: "Custo marginal zero" significa que o custo de mais uma consulta é quase nulo, porque o custo fixo do hardware já foi pago.

### Privacidade de dados
O autor trabalha com documentos de produto em estágio inicial, notas de clientes e código interno, e não quer enviá-los a uma API de terceiros apenas para obter um resumo. Com um modelo local, os dados nunca saem da máquina, então não há política de retenção para ler nem plano corporativo para negociar. Ele chama a privacidade de "ganho maior", à frente do custo. O ponto está em para onde os dados vão, e não apenas em quanto custa processá-los.

## A configuração: Mac Studio M4 Max + Ollama + Letta

### Memória unificada
O autor não está operando um datacenter. Ele roda um Mac Studio com Apple M4 Max e 128GB de memória unificada, sem GPU discreta e sem CUDA. Os núcleos de GPU e a CPU compartilham um mesmo pool de memória, e ele afirma que isso "importa muito para um modelo de 27B". Nessa máquina, os pesos, o contexto longo, os embeddings e a maquinaria de memória do Letta podem coexistir com folga.

> 🔎 Contexto adicionado: Em uma placa com VRAM separada, os pesos do modelo precisam caber na memória própria da placa, que costuma ser bem menor que a RAM do sistema. Um pool compartilhado elimina essa divisão.

### Ollama
A pilha é uma lista curta: Ollama para servir o modelo localmente (Qwen3.8–27B, quantizado), Letta como harness de agente pessoal, builds MLX opcionais para runtimes nativos da Apple e aprovação humana para qualquer ação que escreva arquivos ou execute comandos de shell. O autor enfatiza o que não há: nenhum cluster vLLM, nenhum Kubernetes e nenhuma orquestração. A configuração é "um modelo na máquina e uma camada de agente que se lembra de quem eu sou".

> 🔎 Contexto adicionado: Ollama é uma ferramenta de código aberto que baixa e serve modelos locais por trás de uma API simples, para que outras ferramentas possam chamá-los.

## Quanto a memória de um 27B realmente custa
O autor dá tamanhos aproximados dos pesos de um modelo de 27 bilhões de parâmetros:

| Formato | Tamanho aproximado dos pesos | Observação do autor |
|---|---|---|
| BF16 / FP16 | ~56GB | Possível com 128GB de memória unificada, mas desperdício para o uso diário de agentes |
| Q8 | ~28GB | Não informado |
| Q5_K_M | ~18–20GB | Não informado |
| Q4_K_M | ~17GB | O que o autor usa no dia a dia |
| Q3_K_M | ~14GB | Utilizável, mas a queda de qualidade é mais evidente |

### Quantização
[Quantização](/pt-br/concepts/ai-ml/quantization.md) armazena os pesos em números de menor precisão, como 4 bits em vez de 16, para reduzir o uso de memória. O autor usa uma quantização da classe de 4 bits porque é o ponto ideal: a queda de qualidade em relação à precisão total é pequena para tarefas práticas, e a memória cabe com folga na M4 Max com espaço para o contexto. Larguras de bit menores reduzem ainda mais o arquivo, mas tornam a perda de qualidade mais visível, como mostra a linha Q3. O artigo também diz que o custo é real: em 4 bits, o autor às vezes percebe pequenos deslizes de lógica, então revisa com atenção as saídas de alto risco.

Para outros hardwares, o autor diz que Q4_K_M continua sendo o ponto ideal comum em uma placa NVIDIA de 24GB, mas o [KV cache](/pt-br/concepts/ai-ml/kv-cache.md) precisa ser monitorado de perto. Em uma máquina de 16GB, espere um contexto mais curto ou uma quantização mais agressiva. Ele conclui que o 27B "não é para qualquer máquina".

> 🔎 Contexto adicionado: Nomes como Q4_K_M são rótulos comuns de formatos de quantização nas ferramentas de modelos locais; o artigo não explica a nomenclatura.

## Contexto longo que não trava
O autor diz que esta parte foi a que mais o surpreendeu.

### Atenção híbrida
O Qwen3.8 usa um design de atenção híbrida. A maioria das camadas é Gated DeltaNet (atenção linear), e um conjunto menor usa atenção completa. A model card oficial, citada pelo autor, descreve uma divisão de 3:1 em 64 camadas. O autor credita esse design a um modelo denso de 27B que suporta nativamente um contexto de 262K tokens sem um KV cache de tamanho normal. O artigo não informa o tamanho exato do cache que é evitado.

> 🔎 Contexto adicionado: A atenção completa compara cada token com todos os outros, então seu custo cresce rapidamente com o comprimento. A atenção linear mantém um estado corrente de tamanho fixo, então seu custo cresce aproximadamente de forma linear com o comprimento.

### KV cache
O KV cache armazena as chaves e os valores de atenção já calculados para tokens anteriores, para que não precisem ser recalculados a cada passo. O alerta do autor sobre a placa NVIDIA de 24GB, para "observar o KV cache com cuidado", mostra que o contexto utilizável depende do cache tanto quanto dos pesos. É por isso que um modelo que cabe na memória ainda pode ficar sem espaço para prompts longos.

### Alucinação
O autor colou no contexto uma transcrição de PDF de 40 páginas, e o modelo ainda acompanhou o que foi dito na página 3 quando perguntado sobre a página 38. Em um teste com uma especificação de produto de cerca de 28K tokens, ele pediu que o modelo encontrasse contradições entre a seção inicial de arquitetura e a seção posterior de API. O modelo encontrou duas, ambas reais, e ambas que o autor tinha deixado passar. Ele contrasta isso com modelos locais mais antigos, que "alucinavam, perdiam o fio ou davam um resumo vago". A evidência são os testes do próprio autor, não um benchmark.

## Letta: por que o modelo sozinho não basta
O autor roda o Qwen3.8–27B sob o Letta, e não como um loop de chat puro. Um modelo local forte, segundo ele, é metade da história; um agente pessoal também precisa de memória que sobreviva de um dia para o outro.

> ❌ **Antipadrão — Loop de chat puro:** Executar o modelo como um loop de chat simples, sem camada de memória ou ferramentas ao redor. **Por que as pessoas fazem isso:** É a configuração mais simples para começar, um modelo e uma janela de chat (🔎 interpretação; o artigo não diz por que as pessoas fazem isso). **Consequência:** O modelo esquece você entre as sessões; o autor chama isso de "um chatbot local muito bom", e não de agente pessoal. **Correção:** Colocar um agent harness com memória persistente na frente do modelo, como o autor faz com o Letta.

### Agent harness (Letta)
Um agent harness é o software ao redor de um modelo de linguagem que o transforma em agente: ele monta o contexto, expõe ferramentas, executa o loop e aplica regras. O Letta é um harness de código aberto para agentes com estado e de longa duração, e nasceu da linha de trabalho do MemGPT. No Letta, o agente gerencia o próprio contexto, mantém memória durável e pode melhorar com o tempo, em vez de esquecer o usuário a cada sessão. O autor usa o Letta com um backend local, então o estado do agente fica na máquina dele e nenhuma conta na nuvem é necessária para o caminho local. Ele aponta o Letta para o Ollama como provedor de modelo com `connect ollama`, de modo que a inferência continua local.

### Memória de agente
A [memória de agente](/pt-br/concepts/ai-ml/agent-memory.md) é informação que um agente mantém fora do modelo e recupera em etapas ou sessões posteriores. No Letta, o autor usa blocos de memória e o MemFS, uma memória versionada em git que o agente pode ler e editar, de modo que preferências e fatos do projeto persistam. Ele também usa o dreaming, ou reflexão em tempo de "sono", que roda passes em segundo plano consolidando conversas recentes em uma memória mais limpa, sem que ele precise intervir a cada turno. O efeito que relata após uma semana é que o agente lembra como ele gosta que os commits sejam escritos, quais repositórios importam neste mês e o que ele decidiu na última terça-feira.

> ❌ **Antipadrão — Lixo na memória:** Despejar tudo nos blocos de memória sem curadoria. **Por que as pessoas fazem isso:** Salvar mais parece mais seguro do que decidir o que importa (🔎 interpretação). **Consequência:** O agente "vai lembrar fielmente do lixo", então as respostas seguintes herdam fatos ruins ou desatualizados. **Correção:** Auditar a memória regularmente e escrever notas deliberadas, usando auditorias no estilo `/doctor` e notas deliberadas com `/remember`, como faz o autor.

## A chamada de ferramentas ainda importa
O Qwen3.8–27B suporta chamada de função no formato que o Ollama e os frameworks de agentes esperam. Pelo Letta, o autor expõe quatro ferramentas:

- `read_file(path)` — ler um arquivo local
- `write_file(path, content)` — escrever ou sobrescrever
- `run_shell(cmd)` — executar um comando de shell e retornar o stdout
- `web_search(query)` — só funciona quando a internet volta

O modelo escolhe a ferramenta certa quase sempre. Quando perguntado "verifique o que mudou no arquivo de configuração desde ontem", ele chama `git diff`, lê a saída e explica a mudança.

### Chamada de ferramentas
A chamada de ferramentas permite que o modelo solicite uma função nomeada com argumentos, em vez de apenas escrever texto. O harness executa a função e devolve o resultado ao modelo, que então raciocina sobre ele. O exemplo do autor é um `git diff` seguido de uma explicação da mudança.

> 🔎 Contexto adicionado: Function calling é o termo genérico para esse padrão de solicitação e resultado; o artigo usa o mesmo conceito.

### Human-in-the-loop
[Human-in-the-loop](/pt-br/concepts/ai-ml/human-in-the-loop.md) significa que uma pessoa designada revisa ou aprova as ações do agente antes que elas tenham efeito. O autor mantém uma etapa de aprovação em `write_file` e `run_shell`: o modelo propõe a ação, ele pressiona Enter e só então ela é executada. Ele não quer que um agente apague arquivos ou execute comandos arbitrários enquanto ele está pegando um café. Diz que isso importa mais do que as pessoas imaginam.

> ❌ **Antipadrão — Execução autônoma sem controle:** Deixar um agente executar ferramentas de escrita e de shell sem supervisão. **Por que as pessoas fazem isso:** Execuções sem supervisão parecem mais rápidas e convenientes (🔎 interpretação; o artigo não diz por que as pessoas fazem isso). **Consequência:** Nas palavras do autor, "execução autônoma sem controle é como acontecem os acidentes", como arquivos apagados ou comandos arbitrários. **Correção:** Exigir aprovação humana para ferramentas de escrita e de shell, como faz o autor.

A chamada de ferramentas não é totalmente confiável. O autor percebe JSON malformado ou um argumento estranho em cerca de 1 chamada a cada 10. Uma nova tentativa com "você devolveu um JSON inválido, corrija" normalmente resolve.

## Os limites honestos
O autor diz não querer vender o modelo além do que ele entrega. Ele lista cinco limites:

- **Não é de nível de fronteira em raciocínio mais difícil.** Provas matemáticas complicadas ou quebra-cabeças de SQL com funções de janela o derrubam. Os modelos de fronteira na nuvem ainda vencem nesses casos.
- **A quantização tem custo.** Em 4 bits ele às vezes percebe pequenos deslizes de lógica que provavelmente não ocorreriam com precisão total. Para código e escrita isso é aceitável; para análises de alto risco, ele revisa.
- **A velocidade não é a da nuvem.** A decodificação com contexto curto no Apple Silicon costuma ser mais lenta do que uma configuração NVIDIA 4090 aquecida, e relatos da comunidade para Macs da série M costumam ficar na faixa de 10 a 19 tokens por segundo, dependendo do runtime e da quantização. Loops de ferramentas do Letta e prompts mais longos deixam tudo mais lento. Trabalho em lote com centenas de documentos se acumula.
- **A chamada de ferramentas não é infalível.** Cerca de 1 chamada em cada 10 sai malformada, como descrito acima.
- **Gerenciar memória ainda exige critério.** Lixo na memória é lembrado fielmente (veja o antipadrão acima).

### Trade-offs de inferência
Servir um modelo troca latência, throughput e custo entre si, e a quantização e as escolhas de hardware deslocam esse equilíbrio. A troca do autor é clara: o chat interativo "ainda parece bom" na máquina local, mas ele aceita um throughput menor do que o de hardware de nuvem. Para processamento em lote, a lentidão importa, porque o tempo se acumula ao longo de muitos documentos. A inferência local é, portanto, mais adequada a trabalho interativo e privado do que a grandes jobs em lote.

## Para que eu realmente uso
Toda semana, o Qwen3.8–27B com o Letta faz estas coisas para o autor:

- Resumir threads longas do Slack e transcrições de reuniões
- Rascunhar respostas a e-mails de clientes (ele edita antes de enviar)
- Esboçar funções em Python e TypeScript
- Revisar diffs do git e explicar o que mudou
- Extrair itens de ação de anotações
- Responder perguntas sobre os próprios documentos com contexto longo
- Carregar preferências de projeto de um dia para o outro sem precisar explicar a configuração de novo

Nenhuma dessas tarefas exige raciocínio de modelos de fronteira. Todas costumavam custar chamadas de API e agora são gratuitas, privadas e persistentes, nas palavras do autor.

## Conclusão
O conselho final do autor, para quem tem uma máquina local de alta memória e ainda paga APIs na nuvem para tarefas rotineiras, é um teste de cinco passos:

> 📋 **Checklist — Testando um agente pessoal local**
> - [ ] Instale o Ollama e baixe o Qwen3.8–27B (quantização da classe de 4 bits).
> - [ ] Coloque o Letta na frente como harness de agente pessoal, com backend local.
> - [ ] Conecte o Ollama, ative a memória e mantenha a aprovação humana para ferramentas de escrita e de shell.
> - [ ] Use por uma semana no seu trabalho diário.
> - [ ] Mantenha a chave de API para o que é difícil.

O autor espera que, como ocorreu com ele, cerca de 80% do trabalho diário não precise do que é difícil. Ele encerra com: "O futuro da IA pessoal não é uma conta maior na nuvem. É um modelo que vive na sua mesa e um agente que lembra por que você perguntou."

## 🔑 Principais conclusões
- Um modelo de 27B em Q4_K_M (cerca de 17GB de pesos) cabe em um Mac Studio de 128GB com espaço sobrando para contexto longo, embeddings e memória de agente ao mesmo tempo.
- A atenção híbrida do Qwen3.8, com a maioria das camadas como Gated DeltaNet, permite que um modelo denso de 27B suporte 262K de contexto nativo sem um KV cache de tamanho normal, segundo a model card citada pelo autor.
- O modelo sozinho não basta: a memória persistente do Letta ao longo de dias é o que transforma um bom chatbot local em um agente pessoal.
- Mantenha aprovação humana em `write_file` e `run_shell`; o autor diz que execução autônoma sem controle é como acontecem os acidentes.
- Local não é um ganho de velocidade gratuito: a decodificação no Apple Silicon costuma ser mais lenta do que uma configuração NVIDIA 4090 aquecida, e cerca de 1 em cada 10 chamadas de ferramenta sai malformada.
- A quantização traz pequenos deslizes de lógica em 4 bits, então saídas de alto risco ainda precisam de revisão.
- O trabalho rotineiro passa a rodar localmente, e a API na nuvem fica para raciocínio difícil, já que o autor espera que cerca de 80% das tarefas diárias não precisem de um modelo de fronteira.

## 🏛️ Para o Kenji
Esta é a sua interpretação, não a do autor. Para um arquiteto, a parte útil é a separação de responsabilidades: o modelo é um componente, e o harness (memória, ferramentas, portões de aprovação) é onde fica a governança. A pergunta que isso levanta para as suas equipes é quais tarefas rotineiras de IA poderiam migrar para um modelo local, e quais controles de higiene de memória e de aprovação precisariam existir antes que essas tarefas rodem sem supervisão.

## 📚 Plano de leitura
### No artigo
- [https://docs.letta.com/](https://docs.letta.com/) — Documentação do Letta, para o agent harness sob o qual o autor roda o modelo.

### Para aprofundar
- Linha de trabalho do MemGPT — a linhagem de pesquisa da qual o Letta nasceu, sobre como agentes gerenciam o próprio contexto e a própria memória.
- Atenção linear e Gated DeltaNet — o mecanismo por trás da atenção híbrida do Qwen3.8, e como ela troca a atenção completa por um estado corrente de tamanho fixo.
- Dimensionamento de KV cache para modelos locais — como a memória do cache limita o tamanho do contexto em uma máquina de memória fixa.
- Formatos de quantização como Q4_K_M — o que significa a nomenclatura e como o tamanho se troca pela qualidade.
- Documentação do Ollama — como funcionam o serviço de modelos locais e a configuração de provedores.

## 🔗 Conceitos
- [Agent harness](/pt-br/concepts/ai-ml/agent-harness.md)
- [Memória de agente](/pt-br/concepts/ai-ml/agent-memory.md)
- [Agente de IA](/pt-br/concepts/ai-ml/ai-agent.md)
- [Alucinação](/pt-br/concepts/ai-ml/hallucination.md)
- [Human-in-the-loop](/pt-br/concepts/ai-ml/human-in-the-loop.md)
- [Throughput/latência/custo de inferência](/pt-br/concepts/ai-ml/inference-tradeoffs.md)
- [KV cache](/pt-br/concepts/ai-ml/kv-cache.md)
- [Quantização](/pt-br/concepts/ai-ml/quantization.md)
- [Transformer e atenção](/pt-br/concepts/ai-ml/transformer.md)
- [Modelo de linguagem de grande porte e modelo de fundação](/pt-br/concepts/ai-ml/large-language-model.md)
- [Inferência local](/pt-br/concepts/ai-ml/local-inference.md)
- [Atenção linear](/pt-br/concepts/ai-ml/linear-attention.md)
- [Model serving](/pt-br/concepts/ai-ml/model-serving.md)
