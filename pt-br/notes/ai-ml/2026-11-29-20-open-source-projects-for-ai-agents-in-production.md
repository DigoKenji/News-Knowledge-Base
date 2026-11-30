---
type: Article Summary
title: 20 projetos de código aberto para agentes de IA em produção
description: Agentes em produção precisam de limites explícitos para permissões, estado, isolamento, avaliação e gastos,
  e não apenas de um modelo melhor.
resource: https://medium.com/the-ai-brief/20-open-source-projects-for-ai-agents-in-production-6ce90c9b74a6
tags:
- ai-ml
- ai-agent
- model-context-protocol
- agent-memory
- ai-gateway
- sandboxed-execution
- durable-execution
- human-in-the-loop
- observability
- llm-as-a-judge
- model-evaluation
- knowledge-graph
- identity-access-management
- authentication-authorization
- oauth2
- idempotency
- least-privilege
- indirect-prompt-injection
- context-engineering
- mlops-llmops
- turn-detection
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-11-29T06:47:00-03:00'
sources:
- resource: https://medium.com/the-ai-brief/20-open-source-projects-for-ai-agents-in-production-6ce90c9b74a6
  title: 20 Open-Source Projects for AI Agents In Production
  author: Caspar Bannink
status: stable
source_url: https://medium.com/the-ai-brief/20-open-source-projects-for-ai-agents-in-production-6ce90c9b74a6
source: Medium save
source_type: medium
published: '2026-10-03'
domain: ai-ml
concepts:
- ai-agent
- model-context-protocol
- agent-memory
- ai-gateway
- sandboxed-execution
- durable-execution
- human-in-the-loop
- observability
- llm-as-a-judge
- model-evaluation
- knowledge-graph
- identity-access-management
- authentication-authorization
- oauth2
- idempotency
- least-privilege
- indirect-prompt-injection
- context-engineering
- mlops-llmops
- turn-detection
- calibration
selected_by: saved-backlog
content: member-session
complete: 'yes'
lang: pt-br
translation_of: /notes/ai-ml/2026-11-29-20-open-source-projects-for-ai-agents-in-production.md
notion_url: https://app.notion.com/p/427baf74172d8139be59d580aabe62c0
---

## 🎯 Tese central
Agentes de IA em produção precisam de infraestrutura deliberada para permissões, estado, isolamento, avaliação e gastos, e um modelo mais caro não elimina esses problemas de engenharia.

## 🧭 Por que o autor escreveu
A lista anterior do autor sobre ferramentas de código aberto para agentes em produção está desatualizada, então esta versão amplia para 20 projetos e vai além dos agentes de programação. Quando um agente sai da janela de chat, ele enfrenta problemas diferentes: sites feitos para humanos, memória que precisa permanecer precisa e chamadas de voz que precisam lidar com interrupções. Se a tese estiver certa, as equipes devem escolher infraestrutura para cada uma dessas tarefas, em vez de esperar que um modelo mais forte resolva tudo.

## Introdução
O autor apresenta a lista como um mapa de opções, não como uma lista de compras. Várias entradas são alternativas entre si, então uma equipe não deve instalar todas. O autor também separa duas decisões que são fáceis de confundir: se um projeto é de código aberto e se seu serviço hospedado custa dinheiro. Uma biblioteca de navegador pode ser aberta enquanto o navegador hospedado é pago, e a mesma separação aparece em infraestrutura de memória e de voz.

## Construa o agente
O autor começa com dois frameworks para construir o próprio agente, apresentados como escolhas que se sobrepõem.

### 1. Pydantic AI
Pydantic AI é um framework de agentes em Python baseado em dependências tipadas e saídas validadas, o que dá ao agente uma fronteira clara com o código de aplicação comum. Ele oferece ferramentas com aprovação obrigatória, nas quais uma chamada de ferramenta aguarda uma etapa de aprovação antes de agir, e integrações para execução durável, que permitem que um fluxo sobreviva a interrupções. O exemplo do autor é um assistente de reembolso: a saída deve ser um identificador de pedido e um valor em um esquema definido, seguido de uma aprovação separada antes de qualquer pagamento. A validação detecta saídas malformadas, enquanto a decisão de o cliente ter direito ao reembolso permanece em código que pode ser testado. O autor sugere o framework para equipes que já se sentem confortáveis com tipos em Python e injeção de dependências.

> 🔎 Contexto adicionado: Injeção de dependências significa que um componente recebe seus colaboradores de fora, em vez de criá-los, para que ferramentas e serviços possam ser substituídos em testes. Aprovação obrigatória significa que uma ação fica retida até que uma pessoa ou processo identificado a aprove.

> ❌ **Anti-padrão — prosa como decisão:** um parágrafo dizendo que um reembolso provavelmente é apropriado. **Por que as pessoas fazem isso:** texto livre é o que um modelo de linguagem produz por padrão, e ele parece pronto. **Consequência:** a aplicação não consegue validar, encaminhar nem auditar a decisão. **Correção:** exigir um esquema tipado para a decisão e manter a política em código testado.

### 2. LangGraph
LangGraph é voltado para fluxos que ficaram complicados. Ele oferece orquestração de baixo nível para agentes com estado, incluindo persistência e intervenção humana durante a execução, e sua estrutura de grafo torna explícita a passagem entre as etapas. O exemplo do autor é um agente de revisão de documentos que reúne evidências, solicita uma aprovação e então aguarda até o dia seguinte pela resposta. A aplicação deve saber exatamente em qual etapa chegou e ser capaz de inspecionar o estado salvo antes de retomar. O autor não reconstruiria o fluxo a partir da transcrição de uma conversa em uma nova sessão de modelo.

> 🔎 Contexto adicionado: Persistência aqui significa salvar o estado do fluxo a cada etapa, para que uma execução pausada ou interrompida possa ser retomada de um ponto conhecido.

> ❌ **Anti-padrão — retomar a partir de uma transcrição:** pedir a uma nova sessão de modelo que reconstrua em que ponto um fluxo estava a partir do histórico de chat. **Por que as pessoas fazem isso:** a transcrição é o único registro que elas pensam em manter. **Consequência:** o estado reconstruído pode estar errado quanto às etapas que já foram executadas. **Correção:** persistir o estado explícito do fluxo em cada etapa e retomar a partir dele.

Os dois frameworks se sobrepõem, então o autor normalmente começaria com um deles. Comportamento de agente tipado dentro de uma aplicação Python aponta para o Pydantic AI, enquanto um processo complexo, com ramificações, torna o LangGraph uma opção a considerar. Nenhuma das escolhas elimina a necessidade de tornar as ações externas seguras para repetição. O alerta do autor é direto: um fluxo recuperado não pode enviar a mesma fatura duas vezes.

> ❌ **Anti-padrão — repetir ações externas sem critério:** reexecutar um fluxo recuperado a partir da última etapa sem verificar o que já aconteceu. **Por que as pessoas fazem isso:** a recuperação é projetada como "refazer a etapa". **Consequência:** faturas, pagamentos ou mensagens duplicados. **Correção:** tornar cada ação externa idempotente, de modo que repeti-la tenha o mesmo efeito que executá-la uma vez.

## Leia a web
Os dois projetos aqui transformam páginas web em conteúdo que um agente pode usar, seja extraindo informações, seja controlando um rastreador.

### 3. Firecrawl
Firecrawl transforma páginas web em material que um agente pode ler, incluindo Markdown e extração estruturada. Ele serve a tarefas em que o agente precisa entender uma página, em vez de operar sua interface. O repositório é licenciado sob AGPL-3.0, e a documentação separa o projeto de código aberto das capacidades adicionais da nuvem. Para um agente de pesquisa que compara documentação de fornecedores, o autor extrairia primeiro as páginas relevantes e manteria suas URLs. O autor também mantém a página obtida ao lado dos campos extraídos, porque uma extração pode deixar de fora uma qualificação que muda a resposta.

> ❌ **Anti-padrão — fazer o modelo navegar pela página:** pedir a um agente que percorra visualmente cada parágrafo de um documento. **Por que as pessoas fazem isso:** parece a forma mais direta de ler um site. **Consequência:** um problema de informação vira um problema de interação com o navegador, que é mais lento e mais frágil. **Correção:** extrair o conteúdo relevante para uma forma estruturada e, em seguida, validá-lo.

> ❌ **Anti-padrão — confiar em uma extração bem arrumada:** tratar um objeto JSON limpo como prova de que todos os campos estão corretos. **Por que as pessoas fazem isso:** a saída estruturada parece autoritativa. **Consequência:** uma ressalva ausente, como uma restrição de produto ou uma condição de preço, passa despercebida. **Correção:** manter a evidência da fonte e permitir que o agente volte a ela.

### 4. Crawl4AI
Crawl4AI é a alternativa para equipes que querem mais controle sobre o rastreamento dentro do próprio ambiente Python. Ele oferece rastreamento assíncrono, carregamento de páginas com navegador e várias abordagens de extração. Seu código Apache-2.0 pode rodar dentro do pipeline de dados, em vez de chamar um serviço de rastreamento gerenciado. O exemplo do autor é uma tarefa recorrente de ingestão de documentação, em que os domínios permitidos e as páginas a atualizar são conhecidos e a limpeza precisa ser controlada antes da indexação. Estruturas de página estáveis podem usar extração determinística, reservando a extração baseada em modelo para páginas cuja estrutura realmente varia. O autor alerta que a hospedagem própria ainda precisa justificar seu custo total, porque a manutenção aparece como tempo de engenharia, além do custo de computação.

## Trabalhe com navegadores
Os dois projetos permitem que um agente atue em um navegador, mas diferem em quanto o modelo decide em tempo de execução.

### 5. Stagehand
Stagehand é a entrada da lista curta do autor para fluxos de navegador que misturam código comum com ações guiadas por modelo. Ele combina operações no estilo Playwright com primitivas em linguagem natural para agir em uma página e extrair informações. Também oferece ações de autocorreção, pensadas para se recuperar quando a estrutura de uma página muda. No exemplo de fatura do autor, a navegação para uma URL conhecida continua determinística, enquanto encontrar uma fatura atrás de um menu que muda pode usar uma instrução semântica. Código comum então verifica o arquivo baixado. O SDK do Stagehand é licenciado sob MIT, e o Browserbase é uma opção de navegador hospedado separada, sobre a qual o autor decidiria de forma independente.

> 🔎 Contexto adicionado: No estilo Playwright significa uma API modelada na biblioteca de automação de navegador Playwright, com comandos explícitos para clicar, digitar e ler elementos.

> ❌ **Anti-padrão — redescobrir passos estáveis:** deixar o modelo descobrir novamente cada passo a cada execução. **Por que as pessoas fazem isso:** evita escrever o caminho determinístico. **Consequência:** custo maior e mais variação em passos que nunca mudaram. **Correção:** fixar os passos estáveis no código e usar o modelo apenas onde a página é imprevisível.

### 6. Browser Use
Browser Use é a opção mais orientada a tarefas para sites cujo caminho é menos previsível. Sua biblioteca de código aberto pode usar um modelo escolhido e se conectar a um navegador local ou na nuvem, de modo que o agente decide como navegar, em vez de seguir um roteiro fixo. O repositório separa três coisas: a biblioteca, os navegadores hospedados e uma API de agente totalmente hospedada. Com um navegador na nuvem, a equipe ainda é dona do código do agente, mas com a API de agente hospedada o serviço também executa o agente. O autor o usaria para encontrar informações em um portal desconhecido e depois restringir o resultado a um contrato claro. Em uma reserva, chegar à tela de confirmação deve ser uma etapa separada de pressionar o botão final. Cada usuário também precisa de uma sessão de navegador isolada.

> ❌ **Anti-padrão — login compartilhado:** uma única sessão de navegador com um único conjunto de credenciais atendendo a muitos usuários. **Por que as pessoas fazem isso:** é a configuração mais fácil de construir durante um protótipo. **Consequência:** usuários podem ver ou agir nas contas uns dos outros. **Correção:** dar a cada usuário uma sessão de navegador isolada, com suas próprias credenciais.

## Isole a execução de código
Os dois projetos executam, em um ambiente separado, o código que o agente gera, mas diferem quanto a onde esse ambiente fica e quem o opera.

### 7. E2B
E2B oferece ambientes isolados na nuvem para executar código gerado por agentes, controlados por SDKs em Python ou JavaScript. Seu repositório também documenta a hospedagem própria com Terraform, com AWS e Google Cloud listados como provedores suportados. Isso é uma escolha de implantação mais específica do que presumir que qualquer sandbox de código aberto roda sem alterações em um notebook sobrando. No exemplo de análise de dados do autor, o usuário envia uma planilha, o agente escreve código para inspecioná-la e a aplicação recupera o gráfico ou o arquivo limpo resultante. O código deve rodar longe das credenciais do servidor de aplicação e em um ambiente que possa ser descartado depois. Ambientes separados também ajudam workers de programação paralelos a manter seus próprios checkouts e dependências. O isolamento ainda exige limites de recursos e acesso de rede configurado deliberadamente.

> 🔎 Contexto adicionado: Um sandbox é um ambiente cujos recursos e permissões são restritos, de modo que o código dentro dele não consegue alcançar o sistema ao redor.

> ❌ **Anti-padrão — executar código gerado com credenciais do servidor:** rodar código escrito pelo agente no mesmo processo que os segredos da aplicação. **Por que as pessoas fazem isso:** é o caminho mais curto para um resultado que funciona. **Consequência:** um erro ou uma instrução injetada pode usar credenciais que nunca deveria ver. **Correção:** executar em um sandbox descartável, sem credenciais herdadas.

### 8. OpenSandbox
OpenSandbox serve a equipes que precisam rodar ambientes de agentes na própria infraestrutura. Ele expõe uma API de sandbox unificada sobre implantações locais com Docker e Kubernetes, com exemplos que cobrem execução de código e ambientes de navegador ou desktop. O projeto Apache-2.0 oferece políticas de rede de saída por sandbox. O autor gosta dele para uma equipe que já roda Kubernetes, já que uma tarefa de programação e uma tarefa de navegador podem usar imagens diferentes atrás da mesma interface. Isso dá a uma equipe de plataforma um único lugar para padronizar o ciclo de vida e os controles de acesso. A ressalva do autor é que o runtime escolhido determina a força do isolamento. Um contêiner básico não deve ser tratado como equivalente a uma microVM reforçada, então a fronteira deve ser testada separadamente de a tarefa do agente ser concluída ou não.

> ❌ **Anti-padrão — tratar isolamento de contêiner e de microVM como iguais:** presumir que qualquer sandbox oferece a mesma proteção. **Por que as pessoas fazem isso:** ambos são chamados de "sandboxes" e compartilham uma API. **Consequência:** código hostil pode encontrar uma fronteira mais fraca do que a equipe acredita. **Correção:** decidir que código hostil o sistema pode encontrar, escolher o runtime compatível e testar a fronteira de forma isolada.

## Lembre-se de contexto útil
Dois sistemas de memória são abordados, um para preferências e outro para relações que mudam com o tempo.

### 9. Mem0
O Mem0 está incluído porque o contexto persistente muda o que um produto de agente pode fazer. É uma camada de memória para reter e recuperar informações relevantes entre interações, oferecida como biblioteca de código aberto e servidor auto-hospedado, junto com uma plataforma gerenciada. O repositório principal é licenciado sob Apache-2.0. No exemplo de assistente de clientes do autor, o usuário não deve precisar explicar de novo, toda manhã, o mesmo problema em aberto. Uma camada de memória guarda preferências e decisões anteriores e recupera apenas a pequena quantidade necessária para a conversa atual. Isso é mais útil do que anexar todo o histórico da conversa a cada chamada do modelo. Dados autoritativos da conta continuam pertencendo ao banco de dados da aplicação. O benchmark publicado pelo Mem0 se refere à sua plataforma gerenciada, incluindo otimizações proprietárias, então o autor não transferiria esses resultados para a implantação de código aberto.

> ❌ **Anti-padrão — tratar afirmações lembradas como fatos:** tomar como verdade atual uma informação guardada de que uma assinatura foi cancelada. **Por que as pessoas fazem isso:** a memória parece um registro confiável. **Consequência:** o agente age com base em informação desatualizada ou equivocada. **Correção:** verificar qualquer memória com consequências contra o sistema autoritativo, como o de cobrança.

> ❌ **Anti-padrão — anexar o histórico completo:** enviar a conversa inteira ao modelo a cada chamada. **Por que as pessoas fazem isso:** é mais simples do que selecionar o que é relevante. **Consequência:** mais custo e mais distração em relação à tarefa atual. **Correção:** recuperar apenas as memórias relevantes para o pedido atual.

> 🔎 Contexto adicionado: Resultados de benchmark de um serviço gerenciado descrevem as otimizações desse próprio serviço, então dizem pouco sobre uma configuração auto-hospedada do mesmo projeto.

### 10. Graphiti
O Graphiti é relevante quando as relações entre fatos, e os períodos em que esses fatos foram verdadeiros, mudam a resposta. Ele constrói grafos de contexto temporais com proveniência até o material de origem. Novas informações podem atualizar o grafo preservando o histórico de fatos substituídos. O exemplo do autor é um assistente de contas cujo cliente trocou o contato de compras: uma busca de memória simples pode retornar tanto o contato antigo quanto o atual, porque ambos são relevantes. O assistente deve entender quem ocupava o papel quando uma compra aconteceu e quem deve receber a próxima mensagem. O autor usa o Mem0 para a recuperação simples de preferências e recorre ao Graphiti quando relações em mudança dominam. O Graphiti é distinto do serviço gerenciado da Zep, e operar o motor de código aberto significa fornecer você mesmo o armazenamento e a infraestrutura de aplicação ao redor.

## Ferramentas e permissões
Três projetos tratam de como um agente alcança ferramentas, como essas ferramentas são governadas em uma equipe e como as permissões são verificadas.

### 11. FastMCP
O FastMCP é um framework em Python para construir servidores e clientes MCP. O MCP oferece ao agente uma forma consistente de descobrir e chamar ferramentas, e o FastMCP torna relativamente simples expor funções comuns de aplicação. Seu código é licenciado sob Apache-2.0. O conselho do autor é começar com uma operação restrita, como consultar o status de entrega de um pedido, em que o servidor valida a requisição e devolve apenas os campos relevantes. Isso é muito mais fácil de revisar do que uma credencial geral de banco de dados combinada com uma instrução para se comportar com bom senso. Ler um pedido e alterar seu destino devem ser operações separadas, com a autorização verificada dentro do serviço que faz a mudança.

> 🔎 Contexto adicionado: MCP, o Model Context Protocol, é um padrão aberto baseado em JSON-RPC para conectar aplicações de IA a ferramentas, fontes de dados e prompts.

> ❌ **Anti-padrão — credencial de banco de dados ampla:** dar ao agente acesso geral ao banco de dados e confiar no seu julgamento para que ele fique dentro dos limites. **Por que as pessoas fazem isso:** expor uma função por operação parece dar mais trabalho. **Consequência:** o agente pode alcançar registros que nenhuma tarefa exigiu. **Correção:** expor operações restritas, com entradas validadas e campos retornados mínimos.

### 12. ToolHive
O ToolHive trata do lado operacional do MCP. Ele executa servidores em contêineres isolados e oferece uma plataforma para descobrir e gerenciá-los. Quando configurado com uma fonte de autenticação, pode impor política de identidade e acesso por requisição, e oferece suporte a observabilidade e implantação em Kubernetes. O autor considera isso relevante quando uma equipe já passou de algumas ferramentas configuradas individualmente. Um registro compartilhado pode definir quais servidores são aprovados, enquanto a política de implantação determina o que cada servidor pode alcançar. Um funcionário que instala uma integração útil não deve criar silenciosamente uma nova rota para dados sensíveis da empresa. O autor usa o FastMCP para escrever uma ferramenta interna e o ToolHive para governar o acesso a ela em toda a equipe. Nenhum dos dois elimina o dever da própria ferramenta de verificar se um determinado usuário pode alterar um determinado registro.

### 13. OpenFGA
O OpenFGA é um motor de autorização de granularidade fina e código aberto, para modelar e verificar permissões. Uma aplicação de agente pode chamá-lo antes de devolver um documento ou de permitir que uma ferramenta atue sobre ele. O autor separa as duas etapas: a autenticação estabelece quem é o chamador, e a autorização determina o que essa identidade pode fazer. Para um assistente de documentos, o documento específico deve ser verificado contra o usuário solicitante antes que seu conteúdo entre no contexto do modelo. O OpenFGA não fornece tudo o que a autenticação de agentes exige, porque conexões OAuth e a renovação de tokens ainda pertencem a uma camada de identidade ou de integração. A aplicação também precisa chamar a verificação no ponto certo. O autor considera que a infraestrutura extra vale a pena quando as relações de permissão ficam complexas demais para ser mantidas em condicionais espalhadas.

> ❌ **Anti-padrão — credencial de busca em todo o sistema:** deixar o assistente buscar com uma credencial que enxerga tudo. **Por que as pessoas fazem isso:** uma conta de serviço única torna a indexação e a busca fáceis de construir. **Consequência:** o assistente de cada usuário vira, na prática, um administrador. **Correção:** verificar o acesso do usuário solicitante a cada documento antes que o conteúdo chegue ao modelo.

> 🔎 Contexto adicionado: A autorização de granularidade fina decide o acesso por objeto e relação, como "este usuário pode ver este documento", em vez de por papel amplo.

## Controle os gastos com modelos
Esta seção trata de um único projeto, um gateway que centraliza o acesso aos modelos.

### 14. LiteLLM
O LiteLLM oferece a uma aplicação um gateway comum para vários provedores de modelos, com roteamento e controles de gastos. Seu proxy oferece chaves virtuais e orçamentos, para que diferentes agentes ou equipes tenham acesso controlado sem que cada componente guarde as credenciais reais dos provedores. Algumas capacidades ficam em um nível empresarial separado. O autor o considera valioso quando a escolha do modelo se torna uma decisão operacional. Uma tarefa de extração em segundo plano pode usar uma rota mais barata, enquanto uma tarefa de raciocínio difícil recebe uma rota mais cara, e trocar uma rota não deve exigir editar cada integração de agente. Os fallbacks, porém, precisam ser testados com as chamadas de ferramenta reais da aplicação, porque um formato de requisição compatível não garante um comportamento equivalente.

> ❌ **Anti-padrão — presumir que um fallback compatível serve:** direcionar requisições a um modelo substituto só porque sua API aceita o mesmo formato. **Por que as pessoas fazem isso:** o formato da requisição coincide, então nada parece quebrado. **Consequência:** o substituto pode mudar o significado de um argumento de ferramenta, e o fluxo falha silenciosamente enquanto a API continua respondendo. **Correção:** testar cada fallback com as chamadas de ferramenta reais da aplicação antes de depender dele.

> ❌ **Anti-padrão — chaves de provedor espalhadas:** cada agente guarda as próprias credenciais de provedor. **Por que as pessoas fazem isso:** é o padrão quando uma aplicação é conectada a um provedor pela primeira vez. **Consequência:** os gastos são difíceis de enxergar, e trocar uma rota significa mexer em cada integração. **Correção:** centralizar o acesso atrás de um gateway com chaves virtuais e orçamentos.

## Avalie o comportamento real
Três projetos ajudam uma equipe a testar o que um agente realmente fez, e não apenas o que ele disse.

### 15. Langfuse
O Langfuse torna a execução do agente inspecionável. Sua plataforma de código aberto registra chamadas de modelo e etapas da aplicação, e conecta essa observabilidade a conjuntos de dados e fluxos de avaliação. O núcleo é licenciado sob MIT, com termos separados para seus diretórios empresariais. O autor quer rastrear o caminho do pedido do usuário até a ação final. Quando um assistente seleciona a conta errada, a resposta final pode revelar pouco, enquanto um trace pode mostrar qual registro foi recuperado e o que o modelo recebeu antes de escolher uma ferramenta. A redação de dados sensíveis precisa de uma decisão antes que o rastreamento amplo seja ativado. Uma interface de depuração que guarda todo prompt e todo documento se torna um segundo banco de dados de informações sensíveis, então o autor quer evidências suficientes para explicar uma falha e um motivo para tudo o que for armazenado.

> 🔎 Contexto adicionado: Um trace é a sequência registrada de etapas de uma execução, incluindo chamadas de modelo, chamadas de ferramenta e suas entradas e saídas.

### 16. Promptfoo
O Promptfoo é a ferramenta de avaliação que o autor escolheria para uma suíte repetível que roda localmente ou em CI. Sua configuração declarativa compara modelos e prompts, e suas asserções e testes de red team verificam o comportamento além de a resposta soar plausível. O projeto é licenciado sob MIT. O exemplo do autor é um agente de suporte que segue uma instrução escondida em um documento recuperado. O caso é preservado e afirmado para que o agente nunca chame a ferramenta sensível, e o teste roda sempre que o prompt de sistema muda ou uma nova rota de modelo é adicionada. Uma falha conhecida se torna uma verificação de release, em vez de uma anedota em um canal de chat. O autor recomenda combinar verificações semânticas e determinísticas, e prefere uma asserção exata quando a questão é se uma ação não autorizada aconteceu.

> ❌ **Anti-padrão — anedotas no lugar de testes:** lembrar uma falha em um chat da equipe sem preservá-la como teste. **Por que as pessoas fazem isso:** a correção parece concluída assim que alguém percebe o problema. **Consequência:** a mesma falha volta após a próxima mudança de prompt ou de modelo. **Correção:** adicionar o caso que falhou à suíte de avaliação como uma asserção.

### 17. DeepEval
O DeepEval é um framework de avaliação orientada a código, para execuções completas de agentes e para cada uma de suas etapas. Ele oferece métricas de correção de ferramentas e de conclusão de tarefa, junto com avaliação de recuperação e de conversas, e seu fluxo de testes em Python se encaixa em uma equipe que já roda testes automatizados. Para um agente de agendamento de consultas, o autor verificaria mais do que a última frase: a execução deve usar a agenda pretendida e produzir uma reserva compatível com o horário aprovado. Uma mensagem confiante dizendo que tudo está combinado deve falhar se a ação subjacente estiver errada. O autor observa que o DeepEval e o Promptfoo se sobrepõem, então a escolha deve seguir o fluxo de trabalho da equipe, e não instalar os dois. Qualquer juiz baseado em modelo precisa ser calibrado com exemplos revisados por uma pessoa.

> ❌ **Anti-padrão — avaliar a frase:** dar nota a um agente pelo quão convincente soa sua mensagem final. **Por que as pessoas fazem isso:** a resposta é a saída mais visível. **Consequência:** uma reserva ou ação incorreta passa na revisão. **Correção:** fazer asserções sobre a ação tomada, como a agenda usada e o horário reservado.

> 🔎 Contexto adicionado: Um modelo juiz é um segundo modelo de linguagem solicitado a avaliar a saída de outro modelo segundo uma rubrica. Suas notas são medições com erros próprios e precisam ser conferidas com o julgamento humano.

## Dê voz aos agentes
Dois frameworks de voz em tempo real são comparados aqui, e ambos tratam o tempo como parte da conversa.

### 18. Pipecat
O Pipecat é um framework de código aberto em Python para agentes de voz e multimodais em tempo real. Ele coordena o pipeline da conversa entre serviços de fala e chamadas de modelo, com integrações de transporte incluindo serializadores para Telnyx e Twilio. O autor o vê como a camada de software para produtos que precisam falar e ouvir, e não apenas trocar texto. Um agente de voz precisa gerenciar o tempo: quando o interlocutor interrompe, o agente deve parar de falar e considerar a correção, e um serviço lento não deve deixar a pessoa do outro lado se perguntando se a linha caiu. Chamadas telefônicas também exigem um provedor de telefonia, e a integração do Pipecat com a Telnyx usa streaming de mídia. A conta na operadora e a conectividade telefônica continuam separadas do framework. O autor começaria com um fluxo de entrada restrito, como responder perguntas sobre serviços e encaminhar as chamadas não resolvidas para uma pessoa.

> 🔎 Contexto adicionado: Um serializador converte áudio e mensagens de controle entre o formato de transmissão de um provedor de telefonia e o formato interno do framework.

### 19. LiveKit Agents
O LiveKit Agents é o outro projeto de voz na lista curta do autor. Ele constrói agentes em tempo real que participam das sessões do LiveKit como participantes programáveis, com agendamento de jobs integrado e uma pilha de telefonia para chamadas de entrada e saída. Também oferece detecção semântica de turnos, para ajudar a decidir quando um falante terminou. O autor se interessa por casos em que uma mesma conversa precisa funcionar entre uma aplicação web, um cliente móvel e uma conexão telefônica. O agente entra no sistema em tempo real, enquanto a aplicação cuida do fluxo do produto em torno da sessão. Os dois frameworks são alternativas na camada do agente, embora o Pipecat possa usar o LiveKit como transporte. O autor os compararia usando as chamadas que o produto realmente espera, já que uma mudança de consulta interrompida é um teste mais revelador do que uma saudação roteirizada. O framework Agents é licenciado sob Apache-2.0, seus modelos de detecção de turnos têm uma licença de modelo separada, e o LiveKit Cloud é uma escolha de hospedagem à parte.

## Deixe os agentes pagarem
Esta seção trata de um único projeto, uma ferramenta de pagamento criada para agentes, e dos controles que o autor colocaria ao redor dela.

### 20. Stripe Link CLI
O Link CLI da Stripe é uma ferramenta licenciada sob MIT que permite a agentes concluir compras online comuns. Ele obtém credenciais de pagamento de uso único de uma carteira Link, incluindo cartões virtuais para formulários de checkout padrão. Também pode rodar como servidor MCP local, para que um agente solicite um pagamento sem armazenar o número real do cartão do cliente. O autor separaria a escolha de um produto da autorização do pagamento. O agente poderia encontrar um carregador de reposição e preparar o pedido, mas o comerciante e o valor final precisam de aprovação antes do checkout, e o Link envia essa solicitação de aprovação pelo seu aplicativo. A aplicação então verifica a confirmação do pedido antes de considerar a compra concluída. Um cartão virtual ainda é uma credencial de pagamento. O autor escreveria seus dados em um arquivo local restrito, mantendo-os fora do histórico de conversa do modelo e dos traces de depuração, e os entregaria apenas ao componente de checkout. Se o comerciante alterar o total aprovado, a aplicação deve parar em vez de perguntar ao modelo se a diferença parece razoável. O cliente de código aberto depende do serviço Link hospedado pela Stripe, e o acesso atualmente se limita a contas Link dos Estados Unidos, então não é um recurso padrão para um público global. O autor começaria no modo de teste, com aprovações explícitas de compra.

> ❌ **Anti-padrão — o modelo como aprovador:** perguntar ao agente se um total alterado é razoável antes de continuar. **Por que as pessoas fazem isso:** o modelo já está no fluxo e pode produzir uma resposta plausível. **Consequência:** um valor não aprovado é pago com base no julgamento do modelo. **Correção:** interromper a transação quando o valor aprovado mudar e exigir uma decisão humana.

> 🔎 Contexto adicionado: Modo de teste é uma configuração de pagamento em sandbox na qual nenhum dinheiro real é movimentado, o que permite à equipe exercitar o fluxo completo com segurança.

> ❌ **Anti-padrão — número de cartão na transcrição:** deixar os dados completos do cartão passarem pelo contexto do modelo ou pelos logs. **Por que as pessoas fazem isso:** a saída mais simples da ferramenta inclui tudo. **Consequência:** credenciais de pagamento vazam para o histórico, os traces ou a saída de depuração. **Correção:** manter os dados em um arquivo restrito que só o componente de checkout lê.

## Comece com um fluxo de trabalho
O conselho final do autor é tratar os 20 projetos como um mapa de opções, não como uma arquitetura inicial. Uma equipe deve escolher um fluxo de trabalho valioso, definir as ações que ele pode executar e adicionar apenas as peças necessárias para concluí-lo e avaliá-lo com confiabilidade. Para um assistente de documentos, isso significa recuperação consciente de permissões e um conjunto de avaliação antes da autonomia no navegador. Para um produto de voz, significa uma conversa restrita que faça um encaminhamento limpo antes de os pagamentos serem adicionados. A memória pertence aos pontos em que a continuidade melhora o produto, com regras explícitas sobre o que ela pode lembrar e o que precisa ser verificado contra dados autoritativos. A primeira versão deve permitir que a equipe explique uma execução que falhou e interrompa uma ação perigosa sem pedir permissão ao modelo. Ampliar as responsabilidades do agente só é razoável depois que isso funciona. O autor se apresenta como Caspar Bannink, fundador técnico solo que desenvolve o HomeScout, um produto de fluxo de trabalho para aluguel com IA.

## Fontes
O autor lista as fontes pelo nome do projeto, sem URLs: Pydantic AI, LangGraph, Firecrawl, Crawl4AI, Stagehand, Browser Use, E2B, OpenSandbox, Mem0, Graphiti, FastMCP, ToolHive, OpenFGA, LiteLLM, Langfuse e seus ativos de marca, Promptfoo, DeepEval, Pipecat e sua integração com a Telnyx, LiveKit Agents e seus ativos de marca, e Stripe Link CLI. Cada entrada registra o aspecto em que o autor se baseou, como limites de licenciamento, escopo do serviço hospedado ou suporte à implantação. A lista é útil como checklist para verificar licenças e termos de hospedagem antes da adoção.

## 🧠 Modelos mentais
### Código aberto não é o mesmo que o serviço hospedado
**O modelo:** a licença de um projeto, sua opção auto-hospedada e seu serviço gerenciado são três decisões separadas, com custos separados. **Como aplicar:** antes de adotar qualquer ferramenta, verifique a licença do código, quais partes são hospedadas e o que a versão hospedada acrescenta.

### Autenticação não é autorização
**O modelo:** a identidade estabelece quem está chamando; a permissão decide o que essa identidade pode tocar. **Como aplicar:** verifique primeiro o chamador e, no ponto em que o agente está prestes a usar um recurso, verifique o objeto específico e a ação.

### Escolher uma ação é diferente de autorizá-la
**O modelo:** o agente pode propor uma ação, mas uma etapa de aprovação separada decide se ela acontece. **Como aplicar:** separe em etapas distintas a proposta, a aprovação e a verificação do resultado, e pare quando os parâmetros aprovados mudarem.

### Determinístico onde é estável, guiado por modelo onde é variável
**O modelo:** use código comum para os passos que nunca mudam e reserve o modelo para os passos que mudam. **Como aplicar:** associe cada passo de um fluxo a uma dessas duas categorias e teste o caminho determinístico separadamente.

### Teste a ação, não a frase
**O modelo:** um resumo fluente pode esconder um efeito errado. **Como aplicar:** faça asserções sobre as chamadas de ferramenta, os registros e as mudanças de estado que um agente produziu, e avalie sua prosa apenas como verificação secundária.

## 🔑 Principais conclusões
- Um modelo mais forte não elimina os problemas de engenharia que surgem quando um agente sai da janela de chat, como permissões, estado e verificação.
- Vários dos 20 projetos são alternativas entre si, então uma equipe deve escolher um por tarefa, em vez de adotar todos.
- Repetir ações externas exige idempotência, porque um fluxo recuperado não pode enviar a mesma fatura duas vezes.
- A recuperação para memória deve ser seletiva, e fatos autoritativos, como uma assinatura cancelada, devem ser verificados no sistema de origem.
- O isolamento depende do runtime escolhido: um contêiner básico e uma microVM reforçada oferecem proteções diferentes, e cada fronteira precisa de seu próprio teste.
- O caminho de pagamento deve parar quando o valor aprovado mudar, e os dados do cartão nunca devem entrar no contexto do modelo.
- Um bug visto uma vez deve virar um teste automatizado, para que mudanças de prompt e de modelo não o reintroduzam silenciosamente.

## 🏛️ Para o Kenji
Esta é a sua interpretação, não a do autor. Para um Staff Architect, a lente útil é a fronteira: quais partes do comportamento de um agente pertencem ao modelo, quais ao código da aplicação e quais a um motor de políticas, como um serviço de autorização. A abordagem do autor se mapeia diretamente para a revisão das permissões, da cobertura de avaliação e do isolamento de uma capacidade de IA antes de aprová-la. Uma questão que ela levanta é como a sua organização decidiria quais ações do agente exigem aprovação humana como regra arquitetural permanente, em vez de um julgamento caso a caso.

## 📚 Plano de leitura
### A partir do artigo
- O artigo não contém URLs no corpo do texto, então nenhum link é apresentado aqui. Comece pelos nomes de projetos listados em Fontes, verificando a licença e os termos de hospedagem de cada um no site do próprio projeto antes da adoção.

### Para aprofundar
- Especificação do Model Context Protocol — para entender o protocolo por trás do FastMCP e do ToolHive.
- Modelos de autorização de granularidade fina (controle de acesso baseado em relações) — para avaliar quando um motor de permissões como o OpenFGA vale o custo.
- Grafos de conhecimento temporais — para ver como fatos com períodos de validade diferem de armazenamentos de memória planos.
- Defesas contra injeção de prompt para agentes que usam ferramentas — para projetar os testes que suítes no estilo Promptfoo exigem.
- Execução durável e design de fluxos de trabalho idempotentes — para tornar seguro repetir fluxos de agentes recuperados.

## Conceitos
- [Agente de IA](/pt-br/concepts/ai-ml/ai-agent.md)
- [Model Context Protocol (MCP)](/pt-br/concepts/ai-ml/model-context-protocol.md)
- [Memória de agentes](/pt-br/concepts/ai-ml/agent-memory.md)
- [Gateway de IA](/pt-br/concepts/ai-ml/ai-gateway.md)
- [Execução em sandbox](/pt-br/concepts/security/sandboxed-execution.md)
- [Execução durável](/pt-br/concepts/backend-systems/durable-execution.md)
- [Humano no loop](/pt-br/concepts/ai-ml/human-in-the-loop.md)
- [Observabilidade (logs, métricas, traces)](/pt-br/concepts/cloud-infra/observability.md)
- [LLM-as-a-judge](/pt-br/concepts/ai-ml/llm-as-a-judge.md)
- [Avaliação e métricas de modelos](/pt-br/concepts/ai-ml/model-evaluation.md)
- [Grafo de conhecimento](/pt-br/concepts/data/knowledge-graph.md)
- [Gestão de identidade e acesso (IAM)](/pt-br/concepts/security/identity-access-management.md)
- [Autenticação vs. autorização](/pt-br/concepts/security/authentication-authorization.md)
- [OAuth 2.0](/pt-br/concepts/security/oauth2.md)
- [Idempotência](/pt-br/concepts/backend-systems/idempotency.md)
- [Privilégio mínimo e defesa em profundidade](/pt-br/concepts/security/least-privilege.md)
- [Injeção indireta de prompt](/pt-br/concepts/security/indirect-prompt-injection.md)
- [Engenharia de contexto](/pt-br/concepts/ai-ml/context-engineering.md)
- [MLOps e LLMOps](/pt-br/concepts/ai-ml/mlops-llmops.md)
- [Detecção de turnos](/pt-br/concepts/ai-ml/turn-detection.md)
- [Calibração](/pt-br/concepts/ai-ml/calibration.md)
