---
type: Article Summary
title: 'Para capturar um uplift: medindo o impacto dos anúncios na Netflix'
description: Os ghost ads da Netflix executam experimentos que comparam espectadores expostos
  aos que teriam visto o anúncio, medindo o impacto real da publicidade.
resource: https://netflixtechblog.com/to-catch-an-uplift-measuring-the-impact-of-ads-on-netflix-b5f3e838b56d
tags:
- data
- observability
- silent-failure
- ghost-ads
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-10T06:47:00-03:00'
sources:
- resource: https://netflixtechblog.com/to-catch-an-uplift-measuring-the-impact-of-ads-on-netflix-b5f3e838b56d
  title: 'To Catch an Uplift: Measuring the Impact of Ads on Netflix'
  author: Netflix Technology Blog
status: stable
source_url: https://netflixtechblog.com/to-catch-an-uplift-measuring-the-impact-of-ads-on-netflix-b5f3e838b56d
source: Netflix Tech Blog
source_type: medium
published: '2026-12-07'
domain: data
concepts:
- observability
- silent-failure
- ghost-ads
selected_by: theme
content: open (free story, full text in feed)
complete: 'yes'
notion_url: https://app.notion.com/p/432baf74172d81b9a061c93e43d7f586
lang: pt-br
translation_of: /notes/data/2026-12-10-to-catch-an-uplift-measuring-the-impact-of-ads-on-netflix.md
---

# Para capturar um uplift: medindo o impacto dos anúncios na Netflix

## 🎯 Tese central
Anúncios só valem a pena ser medidos contra um grupo de controle que teria visto o anúncio caso o experimento não existisse, e a Netflix constrói esse grupo executando "ghost ads" dentro do leilão ao vivo.

## 🧭 Por que o autor escreveu
O nível com anúncios da Netflix alcança mais de 250 milhões de espectadores ativos mensais no mundo em meados de 2026, e os anunciantes querem saber o efeito incremental de seus anúncios, não apenas o alcance. Os métodos não experimentais existentes não são confiáveis, e os métodos baseados em geografia são lentos, então os anunciantes precisam de resultados rápidos, precisos e granulares. Se o framework de ghost ads funcionar, a Netflix pode entregar esse resultado por campanha e usar cada resultado para melhorar campanhas futuras.

## Cena de abertura
O artigo abre com a escala da plataforma: mais de 250 milhões de espectadores ativos mensais no mundo em meados de 2026. Os anunciantes querem mais do que alcance. Eles querem o impacto incremental dos anúncios em resultados como reconhecimento de marca, intenção de compra, engajamento online e conversão.

O autor afirma que medir a eficácia da publicidade é um problema antigo do setor. Os métodos não experimentais de ponta são pouco confiáveis, e os métodos baseados em geografia são lentos. O post apresenta três pontos: como funciona o método de ghost ads, como a Netflix o usa para construir produtos de medição e como escalar o sistema beneficia os parceiros de publicidade.

> 🔎 Contexto adicional: "Lift" neste artigo significa a diferença em um resultado entre membros expostos e um grupo de controle comparável, e não uma taxa bruta entre os membros expostos.

> 🔎 Contexto adicional: O artigo tem cinco figuras (Figuras 1 a 5). As imagens delas não estão no texto extraído, então esta nota se refere a elas apenas pelas legendas.

## Ghost ads (nada assustador)

### Por que usar ghost ads?
O artigo começa com um experimento mental. Você opera uma plataforma de experimentação e quer medir uma nova campanha publicitária focal. Você divide aleatoriamente o público elegível em tratamento e controle. Os membros tratados passam pelo leilão de anúncios habitual. Os membros do controle ficam fora do leilão para o anúncio focal. Após a campanha, você compara os resultados entre os dois grupos.

O problema é que os espaços publicitários são limitados e outros anunciantes disputam por eles, então muitos membros tratados nunca veem o anúncio. O experimento então mede o efeito da **elegibilidade** ao anúncio, e não da **exposição** a ele. Os anunciantes pagam por exposição, então normalmente querem o número de exposições. A diferença é grande: quando 20% dos membros tratados veem o anúncio, o número de elegibilidade fica 5 vezes menor.

A próxima ideia é comparar apenas os membros tratados que de fato viram o anúncio com o grupo de controle. O artigo explica por que isso quebra o experimento. A randomização só garante uma comparação justa se os grupos diferem apenas pelo tratamento. Filtrar só o grupo de tratamento adiciona uma diferença. No exemplo do artigo, se o anúncio focal é de chapéus, ele pode ser direcionado a pessoas que usam chapéu. O grupo exposto fica então composto principalmente por quem usa chapéu, enquanto o grupo de controle completo não, e a comparação fica enviesada.

> ❌ **Anti-padrão: filtrar o grupo de tratamento só para os membros expostos:** mantenha os grupos randomizados e compare apenas os membros tratados que viram o anúncio com o grupo de controle completo. **Por que as pessoas fazem isso:** é a primeira correção proposta pelo narrador do artigo, e parece a forma óbvia de medir a exposição. **Consequência:** os grupos deixam de diferir apenas pela exposição, então o resultado fica enviesado na direção do que o direcionamento seleciona, como quem usa chapéu. **Correção:** construa um grupo de controle que teria sido exposto caso o experimento não existisse.

A resposta do artigo é um grupo de controle que teria sido exposto sem o experimento. Isso é difícil de encontrar, porque a exposição depende de uma interação complexa entre atributos do público, a campanha e o leilão de anúncios. A infraestrutura de ghost ads foi construída para encontrá-lo. As figuras 1 e 2 ilustram isso com as legendas "Alocações de tratamento versus controle" (Treatment vs Control Allocations) e "Encontrando um grupo de controle comparável" (Finding a Comparable Control Group).

### Variantes de ghost ads
Pesquisadores usaram várias abordagens para encontrar um grupo de controle parecido com os membros tratados expostos.

### Anúncios placebo
Para os membros do controle, você poderia exibir um anúncio real, mas não relacionado, como um comunicado de serviço público de uma instituição de caridade. O artigo diz que isso não é ideal. Não reproduz a situação em que os membros tratados estariam sem a campanha. Dá ao grupo de controle uma exposição diferente, o que pode alterar seu humor, comportamento ou percepção dos anúncios ao redor.

> ❌ **Anti-padrão: anúncio placebo como controle:** mostre aos membros do controle um anúncio não relacionado no lugar do anúncio focal. **Por que as pessoas fazem isso (inferido, não afirmado pelo autor):** evita alterar o leilão, que é a parte difícil. **Consequência:** o grupo de controle recebe uma exposição diferente, então a comparação mede o efeito do anúncio focal contra uma distração. **Correção:** use um ghost ad, que retém o anúncio focal e exibe o próximo melhor anúncio, para que os membros do controle recebam a exposição contrafactual.

### Ghost ads em leilão simulado
A implementação original de ghost ads remove por completo a campanha focal do leilão dos membros do controle. Ela também simula um leilão falso que inclui a campanha focal e registra o que teria acontecido ali. O custo é que as comparações só são tão boas quanto a simulação. Mesmo uma simulação bem calibrada pode se afastar da realidade com o tempo.

### Ghost ads em leilão ao vivo
Essa abordagem evita a simulação. Os membros do controle são incluídos no leilão real. Quando um membro do controle tem a oportunidade de ver um anúncio, o sistema segue o direcionamento, a classificação e a avaliação de lances habituais. Se o anúncio focal vence a impressão, o sistema a retém, exibe o segundo colocado e registra uma impressão fantasma. Isso captura o verdadeiro contrafactual sem um modelo. O preço é um esforço de engenharia maior e um monitoramento cuidadoso, porque o método toca decisões reais de entrega no leilão ao vivo.

> 🔎 Contexto adicional: um "segundo colocado" (runner-up) é o anúncio com a próxima maior pontuação depois do vencedor. Reter o vencedor e exibir o segundo colocado é o que faz o grupo de controle parecer que o anúncio focal nunca entrou no leilão.

## Implementação na Netflix
A Netflix incorpora ghost ads ao leilão ao vivo. As oportunidades de anúncio dos membros do controle entram no leilão e seguem as mesmas etapas de produção dos membros do tratamento, sendo retidas apenas na última etapa. A implementação tem três estágios: randomização, aplicação e registro.

### Randomização
Em vez de pré-calcular as atribuições para a população elegível, a Netflix atribui tratamento ou controle conforme os membros chegam. Um serviço de alocação aplica hash ao ID da campanha e ao ID do membro com MurmurHash3 e mapeia o resultado para tratamento ou controle.

Esse desenho tem três efeitos. Novos membros podem ser alocados a qualquer momento. Nenhum membro fica sistematicamente no tratamento ou no controle em diferentes campanhas focais. Cada par campanha-membro mantém a mesma atribuição ao longo do tempo.

> 🔎 Contexto adicional: MurmurHash3 é uma função de hash rápida e não criptográfica. Ela distribui as entradas uniformemente pelas saídas, o que é adequado para atribuições com aparência aleatória, mas não foi feita para segurança.

### Aplicação
A Netflix concentra a lógica de ghosting em um único lugar: depois que os lances são avaliados, mas antes de os anúncios serem exibidos. Para cada campanha focal, o sistema gera uma regra de direcionamento dedicada que marca os membros do controle da campanha. Quando a marcação coincide, o sistema remove o anúncio focal, recorre ao próximo melhor lance e exibe como se o anúncio focal nunca tivesse existido. Fazer isso em uma única etapa evita tocar o pipeline do leilão em vários pontos.

> Legenda da Figura 3: Aplicação e registro de ghost ads (Ghost Ads Enforcement and Logging).

### Registro
A impressão fantasma é registrada no momento em que o sistema normalmente registraria uma impressão real. Isso significa que as impressões fantasma do grupo de controle se acumulam em paralelo às impressões reais do grupo de tratamento. O resultado são duas populações de membros comparáveis que podem ser lidas lado a lado.

## Monitoramento de qualidade
Sistemas de engenharia falham, e neste caso as falhas são bugs ou configurações incorretas que impedem o ghosting ou o registro de funcionar corretamente. Para cada experimento, a Netflix monitora três métricas acumulativas ao longo de todo o período do experimento. Um alerta dispara se qualquer métrica sair de uma faixa estreita, o que permite à equipe corrigir problemas antes que ameacem os resultados. Cada métrica deve convergir para cerca de 0% à medida que o experimento avança.

Essas métricas estabelecem duas condições para estimativas de lift precisas. Primeiro, o mecanismo de ghost ads bloqueia de fato o anúncio focal do grupo de controle. Segundo, os grupos de tratamento e controle parecem muito semelhantes. Desde o lançamento dos ghost ads no 4º trimestre de 2025, a grande maioria dos experimentos de lift realizados até agora atendeu ao padrão de qualidade nas três métricas.

> 🔎 Contexto adicional: SRM significa sample ratio mismatch (descompasso na razão de amostras), a diferença entre a divisão observada dos membros em tratamento e controle e a divisão pretendida. Uma diferença grande sugere que a atribuição ou o registro está quebrado. O artigo não nomeia no texto as três métricas. A legenda da Figura 4 se refere a "SRM components".

> Legenda da Figura 4: Exemplo de monitoramento dos componentes do SRM (Example of Monitoring SRM Components).

## Monitoramento do ecossistema
As métricas em nível de experimento mostram se o resultado de lift de cada anunciante pode ser confiável. A infraestrutura como um todo também depende de um ecossistema de leilões que muda com frequência, à medida que a Netflix lança novos produtos de anúncios e melhorias no sistema. Uma segunda classe de métricas detecta mudanças nesse ecossistema que possam afetar a medição. O objetivo é alertar rapidamente as equipes parceiras.

O rolling podding SRM (rpSRM) segue a mesma ideia do SRM em nível de experimento, mas sobre uma janela de observação móvel de algumas horas, em vez de todo o experimento. A Netflix calcula a mediana do rpSRM entre os experimentos ativos. Um movimento compartilhado e de alta frequência em muitos experimentos aponta para uma mudança relevante introduzida a montante no leilão. A equipe pode então alertar as equipes parceiras e corrigir o problema antes que ele prejudique qualquer experimento isolado.

## Incorporando ghost ads em produtos de medição
Com os ghost ads implantados, a Netflix consegue identificar um grupo de tratamento comparável (exposto ao anúncio focal) e um grupo de controle (não exposto, mas que teria sido). A Netflix transforma isso em dois produtos: Brand Lift, que mede a percepção, e Conversion Lift, que mede ações posteriores. Juntos, eles mostram o funil do reconhecimento à compra.

### Medindo o Brand Lift
A Netflix lançou os experimentos de Brand Lift em 2025 para medir se uma campanha mudou o que as pessoas pensam ou sentem sobre uma marca. Um subconjunto de membros do nível com anúncios recebe uma breve pesquisa dentro do produto. Ela pergunta se a pessoa se lembra de ter visto o anúncio, se conhece a marca, se está considerando ou pretende comprar e qual é a sua opinião favorável sobre a marca. Esses resultados ficam nas partes superior e intermediária do funil de marketing.

O objetivo é o lift incremental: quanto o anúncio melhorou a percepção da marca, e não qual parcela dos espectadores expostos já gosta da marca. Os ghost ads fornecem um grupo de comparação válido. O novo problema é que os respondentes da pesquisa podem não representar todos que viram o anúncio. O lift entre os respondentes pode diferir do lift entre todos os membros expostos. Isso é viés de não resposta.

A Netflix corrige isso reponderando os grupos de tratamento e controle antes de estimar o lift. Ela constrói pesos de pesquisa para que os respondentes de cada braço representem todos os membros do tratamento expostos ao anúncio em características observáveis. Usa um modelo de propensity score inverso que produz um peso composto w(x).

A fórmula de w(x) do artigo é uma imagem e não está no texto extraído. Ela define as variáveis da seguinte forma:

- T=1: viu o anúncio
- S=1: recebeu a pesquisa
- R=1: respondeu à pesquisa
- X=x: covariáveis
- A=1: elegível ao anúncio (viu o anúncio, ou teria visto)

Comparar as respostas ponderadas entre tratamento e controle com w(x) dá uma estimativa de se o anúncio melhorou a percepção da marca em toda a população exposta ao anúncio, e não apenas entre os membros que responderam.

> 🔎 Contexto adicional: um peso de propensity inverso dá mais peso aos respondentes que pareciam pouco prováveis de responder, dadas as suas covariáveis. Grupos que respondem com menos frequência passam a contar mais, para que os respondentes reflitam melhor a população exposta.

> ❌ **Anti-padrão: comparar respostas brutas da pesquisa:** compare a média das respostas dos respondentes tratados e de controle sem reponderar. **Por que as pessoas fazem isso:** é a comparação padrão para dados de pesquisa. **Consequência:** o lift descreve as pessoas que escolheram responder, o que pode não corresponder ao lift real de todos que viram o anúncio. **Correção:** reponderar as respostas com w(x) antes de comparar os braços.

### Medindo o Conversion Lift
Um experimento de Conversion Lift mede se uma campanha causou uma ação posterior, como assinar, baixar um app ou fazer uma compra dentro do app. Ele não precisa de pesquisa dentro do produto, porque os resultados podem ser medidos diretamente. Ainda assim precisa de uma etapa extra, porque as conversões muitas vezes acontecem no site ou app do anunciante, fora da Netflix.

A Netflix oferece a Netflix Conversions API (CAPI) e o Netflix Pixel para que os anunciantes enviem esses eventos para medição. A resolução de identidade da Netflix associa cada evento a um perfil Netflix usando os identificadores que o anunciante fornece. Os resultados são reportados em agregado, sob controles rígidos de privacidade.

## Gerando insights acionáveis
A primeira prioridade são resultados oportunos, precisos e granulares, para que os parceiros possam tomar decisões de gasto baseadas em dados. O artigo diz que escalar os sistemas automatizados também beneficia os parceiros no longo prazo. A Netflix está desenvolvendo capacidades em três categorias.

### Planejamento pré-campanha
A Netflix trabalha com os anunciantes, por meio de colaboração prática e sistemas automatizados, para planejar campanhas que atinjam seus objetivos. O ecossistema de dados permite à Netflix aprender padrões com os experimentos passados de um anunciante e usá-los para orientar campanhas futuras. Com o tempo, isso constrói uma visão mais clara da incrementalidade em todo o funil.

### Otimização durante a campanha
A maioria das campanhas precisa de duas semanas ou mais para estabelecer um desempenho definitivo. Os dados costumam dar sinais iniciais mais cedo. Se alguns segmentos de membros mostram lift incremental após alguns dias de experimento, a Netflix pode sugerir ajustes para melhorar o desempenho. A mesma ideia vale para o criativo. A Netflix está construindo infraestrutura para variar os criativos que exibe, aprender qual criativo funciona melhor com quais segmentos e, eventualmente, ajustar a entrega em tempo real.

### Relatório pós-campanha
Com o tempo, a Netflix pode informar mais do que o resultado. Ela pode mostrar como uma campanha se saiu em relação a um conjunto agregado de pares, onde superou as expectativas e qual é o melhor entendimento da equipe sobre o motivo. Salvaguardas rígidas de privacidade impedem que um parceiro deduza o desempenho de outro.

O ponto final do artigo é que um lift confiável e granular de uma campanha produz aprendizados para campanhas futuras. Com o tempo, isso constrói um corpo de evidências para cada anunciante que o ajuda a obter mais valor da Netflix.

## 🧠 Modelos mentais

### O grupo de controle contrafactual
**O modelo:** um efeito é a diferença entre o que aconteceu e o que teria acontecido sem a intervenção. O grupo de controle precisa, portanto, ser formado pelos membros que teriam sido expostos sem o experimento, e não apenas por membros que não foram expostos.
**Como aplicar:** antes de confiar em um grupo de controle, pergunte se seus membros teriam recebido o tratamento caso o experimento não existisse. Se não, a comparação é apenas um palpite.

### Filtros após a atribuição quebram a randomização
**O modelo:** a randomização protege as comparações apenas enquanto os grupos diferem somente pelo tratamento. Qualquer filtro aplicado a um dos braços depois da atribuição, como manter apenas os membros expostos, adiciona uma diferença entre os braços.
**Como aplicar:** quando um tratamento é entregue de forma desigual, meça a exposição contra um grupo contrafactual em vez de filtrar um dos braços. Verifique se algum filtro pós-atribuição afeta apenas um dos braços.

### Duas condições para confiar em uma estimativa de lift
**O modelo:** uma estimativa de lift precisa exige duas coisas: o mecanismo precisa de fato reter o tratamento do grupo de controle, e os dois grupos precisam, no restante, parecer semelhantes.
**Como aplicar:** monitore as duas para cada experimento. Acompanhe bloqueio e equilíbrio (SRM) por experimento, e acompanhe mudanças compartilhadas entre experimentos ativos para detectar alterações a montante no sistema.

## 🔑 Principais conclusões
- Experimentos baseados em elegibilidade subestimam os efeitos de exposição quando a entrega é parcial. Com 20% de exposição, o número de elegibilidade fica 5 vezes menor.
- Comparar apenas os membros tratados expostos com o grupo de controle completo enviesa os resultados sempre que o direcionamento se correlaciona com o desfecho, como no exemplo dos chapéus.
- Ghost ads no leilão ao vivo capturam o verdadeiro contrafactual sem um modelo do leilão, ao custo de mais engenharia e monitoramento cuidadoso.
- Atribuir o tratamento aplicando hash aos IDs de campanha e membro com MurmurHash3 mantém cada atribuição campanha-membro consistente ao longo do tempo e impede que um membro fique sempre em um mesmo braço.
- O ghosting acontece em uma única etapa, depois que os lances são avaliados e antes da exibição. As impressões fantasma são registradas onde as impressões reais são registradas, então as duas populações podem ser comparadas diretamente.
- O Brand Lift baseado em pesquisa precisa de reponderação por propensity inverso, porque os respondentes podem não representar todos que viram o anúncio.
- O monitoramento de qualidade cobre o experimento e o ecossistema. Desde o lançamento dos ghost ads no 4º trimestre de 2025, a maioria dos experimentos de lift realizados até agora atendeu ao padrão de qualidade nas três métricas.

## 🏛️ Para o Kenji
Esta é a sua interpretação, não a do autor. Qualquer plataforma que rode experimentos sobre decisões ao vivo, como recomendações, precificação ou feature flags, enfrenta a mesma pergunta: onde o contrafactual é capturado? Do ponto de vista arquitetural, a escolha é onde fica o ponto de registro em relação à decisão, porque isso determina se controle e tratamento são registrados da mesma forma. Qual ponto de decisão nos seus próprios sistemas daria a um grupo de controle o mesmo tratamento contrafactual, sem uma simulação para manter?

## 📚 Plano de leitura
### Do artigo
O texto extraído do artigo não cita referências externas.
- [To Catch an Uplift: Measuring the Impact of Ads on Netflix](https://netflixtechblog.com/to-catch-an-uplift-measuring-the-impact-of-ads-on-netflix-b5f3e838b56d) — o post original, para as cinco figuras e a redação exata do método.

### Para aprofundar
- Medição de exposição contrafactual em experimentos de publicidade — a abordagem mais ampla por trás dos ghost ads, e como ela se compara com controles placebo e simulados.
- Viés de não resposta e reponderação por propensity inverso — o método por trás dos pesos de pesquisa do Brand Lift.
- Verificações de sample ratio mismatch (SRM) — o teste de equilíbrio que sustenta o monitoramento de qualidade do artigo.

## 🔗 Conceitos
- [Observabilidade (logs, métricas, traces)](/pt-br/concepts/cloud-infra/observability.md)
- [Falha silenciosa](/pt-br/concepts/backend-systems/silent-failure.md)
- [Ghost ads](/pt-br/concepts/data/ghost-ads.md)
