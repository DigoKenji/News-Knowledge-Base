---
type: Article Summary
title: Como a Uber valida a resiliência de failover em produção
description: A Uber valida a capacidade de failover automatizando testes de carga com tráfego real, por serviço, em produção,
  com um controlador PID e verificações de segurança em camadas.
resource: https://www.uber.com/us/en/blog/validating-production-failovers
tags:
- cloud-infra
- traffic-drain
- service-mesh
- fault-tolerance
- cascading-failure
- load-balancing-backpressure
- availability-reliability
- observability
- blast-radius
- canary-deploy
- software-testing
generated:
  by: claude-haiku (Project_News daily run)
  at: '2027-01-01T06:47:00-03:00'
sources:
- resource: https://www.uber.com/us/en/blog/validating-production-failovers
  title: How Uber Validates Failover Resilience In Production
  author: Johan Mena, Tony He, Jingyu Cai
- resource: https://www.infoq.com/news/2026/12/uber-failover-testing/
  title: InfoQ news item that pointed to the post
status: stable
source_url: https://www.uber.com/us/en/blog/validating-production-failovers
source: Uber Engineering
source_type: blog
published: '2026-12-03'
domain: cloud-infra
concepts:
- traffic-drain
- service-mesh
- fault-tolerance
- cascading-failure
- load-balancing-backpressure
- availability-reliability
- observability
- blast-radius
- canary-deploy
- software-testing
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/448baf74172d814199a8f682898c84d2
lang: pt-br
translation_of: /notes/cloud-infra/2027-01-01-how-uber-validates-failover-resilience-in-production.md
---

## 🎯 Tese central
A resiliência de failover pode ser validada continuamente para serviços individuais, direcionando tráfego real de produção para eles sob controles de segurança automatizados, em vez de depender apenas de exercícios periódicos em toda a empresa.

## 🧭 Por que o autor escreveu o texto
Os testes de failover da Uber dependiam de exercícios em produção em toda a empresa, que eram difíceis de coordenar e raramente rodavam no pico de tráfego. Além disso, um incidente de outubro de 2020 mostrou que um failover que nunca é validado pode se tornar, por si só, uma interrupção. Se a tese se sustentar, cada serviço crítico poderá ser verificado com regularidade, para que a confiança no failover não se deteriore entre um exercício e outro.

## Visão geral
A visão geral afirma que a validação do failover dependia inteiramente de exercícios em toda a empresa, que eram difíceis de coordenar. A resposta da Uber é o Muttloader, um sistema que automatiza testes de carga em serviços individuais diretamente em produção, de modo que os serviços-chave possam ser verificados com segurança e de forma contínua. O benefício declarado é ter mais confiança de que os exercícios em toda a empresa darão certo.

### Resiliência de failover
Failover significa mover o tráfego para longe de um local com falha ou não saudável, como uma região de data center, e direcioná-lo para a capacidade que restou. Nesse sentido, resiliência diz respeito a saber se essa capacidade restante consegue absorver a carga deslocada no momento em que ela é necessária, que geralmente é o pico de tráfego. O artigo trata isso tanto como uma questão de capacidade quanto de corretude: um failover pode estar logicamente correto e ainda assim falhar porque o lado que recebe a carga não tem folga.

### Muttloader
Muttloader é o sistema descrito no artigo. Sua função é aplicar uma sequência planejada de drenagens de tráfego a um serviço, para que ele atinja uma carga-alvo, monitorando sua saúde e interrompendo o teste se ele degradar. O restante do artigo explica como ele planeja, executa, monitora e se protege.

## O problema de não testar a resiliência
O artigo começa com um incidente de outubro de 2020. Um cluster de banco de dados que rastreava pedidos de Delivery falhou em uma região de data center, e cerca de metade dos pedidos ficou sem entregador atribuído por horas, no período de maior movimento da semana. As equipes de plantão executaram um failover regional para desviar o tráfego do cluster com problema. A região restante já estava sob forte pressão por causa da alta demanda, sobrecarregou-se, e a mitigação acabou se transformando em uma interrupção própria.

A figura do artigo para essa configuração mostra o tráfego entrando na borda e dividido 50% para a região DCA e 50% para a região PHX. Cada região tem infraestrutura regional e várias zonas, e cada zona executa o conjunto completo de serviços. A DCA também tem uma zona canary.

A Uber já tinha um processo de testes de failover, mas o incidente mostrou duas coisas: a resiliência no pico de tráfego é necessária para a continuidade do negócio, e ela precisa ser validada continuamente, e não de tempos em tempos.

O processo existente eram exercícios em toda a empresa executados diretamente em produção. O artigo diz que eles tinham alta fidelidade de resultado, mas rodavam raramente por três motivos: exigiam muita coordenação entre muitas equipes, nem sempre rodavam no pico de tráfego por causa do risco, e um único serviço subdimensionado podia abortar o exercício inteiro. Como os serviços são implantados continuamente, a confiança de que um failover seria seguro cai quanto mais tempo passa desde o último exercício. A pergunta que o artigo apresenta é como aumentar a confiança na resiliência do failover sem rodar um exercício completo todos os dias.

### Failover regional
Um failover regional move todo o tráfego de uma região para outra, o que é uma mudança grande e repentina de carga para o lado que recebe. Sua segurança depende da capacidade ociosa na região que sobrevive e de essa capacidade se sustentar quando a carga extra chegar. O artigo usa o incidente de 2020 para mostrar que um plano de failover que parece sólido no papel ainda pode sobrecarregar o destino.

> 🔎 Contexto adicional: um exercício é um ensaio planejado e em escala real de um failover, geralmente executado em produção para que os resultados sejam realistas.

> ❌ **Antipadrão - testar a resiliência em uma agenda:** executar a validação de failover apenas durante exercícios ocasionais, de modo que a confiança fique no máximo logo após um exercício e caia conforme os serviços mudam. **Por que as pessoas fazem isso:** exercícios completos são caros de coordenar e arriscados no pico. **Consequência:** o plano de failover continua sendo confiado muito depois de deixar de corresponder ao sistema em execução. **Correção:** validar cada serviço crítico continuamente, com testes automatizados que não exigem um exercício completo.

### Falha em cascata
Uma falha em cascata se espalha porque a reação a uma falha sobrecarrega outra coisa. No incidente de 2020, o failover foi a reação, e ele empurrou a região que sobrevivia além do que ela conseguia suportar. A lição do artigo é que a mitigação de uma falha precisa ser testada contra a carga que ela cria, não apenas contra a falha para a qual foi projetada.

## Carga simulada não basta
A resposta óbvia era copiar o cenário de failover para um ambiente de staging e testá-lo com carga sintética, de forma regular. O artigo argumenta que isso não funciona na escala da Uber, por cinco motivos:

- **Custo de configuração:** montar um staging com as dependências downstream corretas e payloads realistas é caro para uma equipe de serviço e muito difícil para uma equipe central.
- **Manutenção:** com milhares de serviços mudando continuamente, manter staging e produção sincronizados não é viável, e o tráfego sintético realista exige trabalho contínuo que excede a capacidade de qualquer equipe.
- **Ferramentas difíceis:** a Uber tinha ferramentas de teste de carga capazes de gerar tráfego sintético de failover, mas elas exigiam amplo conhecimento de infraestrutura para serem configuradas em cenários complexos de failover, então os engenheiros as adotaram apenas em pequena escala.
- **Baixa fidelidade:** o tráfego de produção muda organicamente ao longo do dia, as taxas de acerto de cache oscilam e os usuários se comportam de forma inesperada. O artigo acrescenta que até um único parâmetro em uma requisição pode alterar o caminho de execução de um serviço e distorcer os resultados.
- **Risco de efeitos colaterais:** capturar e reproduzir requisições reais, como faz o framework Ballast da Uber, serve bem para cargas de trabalho isoladas, mas garantir que requisições reproduzidas não causem efeitos colaterais em produção é difícil de fazer de forma centralizada, especialmente para escritas.

A conclusão é que, para validar a resiliência do failover de verdade, o teste precisa usar tráfego real. O resumo do dilema feito pelo artigo é: há apenas um problema, e ele é a produção.

### Teste de carga sintético em staging
Essa abordagem constrói uma cópia do ambiente do serviço, incluindo suas dependências downstream, e a alimenta com tráfego gerado que imita o de produção. Seu atrativo é ser seguro, porque nada real corre risco. Sua fraqueza, como explica o artigo, é que a cópia se afasta da produção e o tráfego deixa de se parecer com o que a produção recebe, de modo que o resultado diz cada vez menos a cada mês. O custo de manter as duas coisas atualizadas cresce com o número de serviços.

> ❌ **Antipadrão - testar apenas uma cópia em staging:** tratar um ambiente sintético como prova de que a produção aguenta a carga de failover. **Por que as pessoas fazem isso:** é seguro e fácil de explicar. **Consequência:** os resultados descrevem um ambiente que não corresponde mais à produção, e por isso dão falsa confiança. **Correção:** quando o risco pode ser limitado, testar o serviço real com tráfego real e depender de controles de segurança automatizados.

### Captura e reprodução de tráfego
Captura e reprodução registram requisições reais e as enviam de novo para um sistema sob teste. O artigo cita o framework Ballast da Uber como exemplo e diz que ele se adapta bem à validação de desempenho de cargas de trabalho isoladas. A dificuldade é que uma requisição reproduzida pode disparar escritas e outros efeitos colaterais, e garantir que nenhum deles chegue à produção é difícil quando o sistema é compartilhado por muitas equipes.

### Fidelidade à produção
Fidelidade aqui significa o quanto um teste reproduz fielmente o que a produção realmente faz. A lista de problemas da simulação feita pelo artigo, como mudanças orgânicas de tráfego, taxas de acerto de cache oscilantes e comportamento imprevisível dos usuários, mostra por que o tráfego simulado pode parecer correto e ainda assim produzir resultados enganosos. O tráfego real é a única entrada que contém essas propriedades sem que seja preciso modelá-las.

## Muttloader: aumentando a carga redirecionando o tráfego real
Drenagens de tráfego são operações de mitigação. Elas usam o balanceador de carga da malha de serviços Muttley da Uber para mover requisições de produção para longe de instâncias não saudáveis. A drenagem tem um efeito colateral: as instâncias saudáveis restantes recebem mais carga. A Uber usou esse efeito colateral primeiro manualmente, executando testes de carga ad hoc em serviços críticos para reduzir o risco dos exercícios de failover, que são mais complexos e caros.

Esses testes manuais eram difíceis de executar bem. Vários engenheiros precisavam cronometrar e executar uma sequência de drenagens enquanto acompanhavam os dashboards de perto. Se o serviço degradasse, o teste falhava e alguém o abortava manualmente. Se o serviço atingisse a carga-alvo e a mantivesse pelo tempo necessário, o teste era bem-sucedido.

O Muttloader automatiza exatamente isso. Ele executa uma sequência de drenagens do Muttley para testes de carga e incorpora à plataforma o planejamento, a execução, o monitoramento e a segurança que antes um engenheiro fornecia manualmente. Ele recebe dois insumos principais: um serviço e uma meta de carga, que normalmente é um percentual de utilização de CPU. Durante o teste, ele move requisições reais para menos instâncias e tenta atingir a meta, mantendo essas instâncias saudáveis. Ele tem dois componentes principais: um shifter de tráfego e um monitor de saúde.

A figura do artigo para esses componentes mostra o shifter de tráfego, que usa um controlador PID para calcular os ajustes e um gateway de tráfego que redireciona o tráfego pela malha de serviços. Ele drena algumas instâncias para que as restantes recebam mais carga. O monitor de saúde coleta métricas em tempo real de recursos, erros, latência, alertas, anomalias da plataforma e SLAs, e aborta o teste se algum limite for ultrapassado.

### Drenagem de tráfego
Uma drenagem de tráfego retira algumas instâncias de um serviço de circulação, de modo que a parcela delas de requisições vai para as demais. Normalmente é uma mitigação para instâncias não saudáveis. O Muttloader reutiliza o mesmo mecanismo em instâncias saudáveis de propósito, o que transforma uma ferramenta de incidentes em uma ferramenta de teste. Como o mecanismo já existe e já é confiável em produção, o teste não precisa de uma nova forma de alterar o tráfego.

### Balanceamento de carga na malha de serviços
Uma malha de serviços transporta o tráfego entre serviços por uma camada de proxies, e, no caso da Uber, o balanceador de carga Muttley executa o redirecionamento. Como o redirecionamento acontece nessa camada, o Muttloader consegue deslocar carga sem alterar o código da aplicação. O artigo conta com isso para fazer do teste uma propriedade da plataforma, e não de cada serviço.

### Utilização de CPU como meta de carga
A utilização de CPU é o alvo usual porque mede diretamente o quanto as instâncias estão trabalhando. O exemplo do artigo define uma meta de 60% de CPU. Levar um serviço até esse número testa se as instâncias restantes conseguem carregar a carga deslocada em um nível realista de trabalho.

## Movendo o tráfego no piloto automático
No centro do Muttloader há um shifter de tráfego controlado por um controlador PID. O controlador roda um laço de controle em que cada iteração calcula a diferença entre a carga atual e a carga-alvo e então produz um percentual preciso de ajuste de tráfego para fechar essa diferença. Depois de atingir a meta de CPU, ele continua fazendo pequenos ajustes para mantê-la pelo tempo configurável, mesmo quando o tráfego de entrada muda organicamente. O artigo observa que isso importa porque o tráfego da Uber é altamente cíclico.

> 🔎 Contexto adicional: um controlador PID ajusta sua saída com base em três termos: um termo proporcional ao erro atual, um termo integral ao erro acumulado ao longo do tempo e um termo derivativo à velocidade com que o erro está mudando.

Ajustar um controlador PID costuma ser uma tarefa manual para cada serviço. O artigo diz que fazer isso para milhares de serviços, com capacidades e perfis de tráfego muito diferentes, é operacionalmente impossível. A abordagem da Uber é encontrar uma configuração padrão segura para a maioria dos serviços, sem ajuste, e expor alguns parâmetros para os serviços que precisam de algo diferente.

### Controlador PID
Nesse projeto, o controlador recebe a diferença entre a CPU medida e a CPU-alvo e a transforma em um ajuste de tráfego. Cada passo corrige parte da diferença, e o laço se repete até que a meta seja atingida e mantida. A questão de projeto é o quão agressivas devem ser as correções. Agressivas demais, e o controlador ultrapassa o alvo e sobrecarrega o serviço. Passivas demais, e o teste demora tanto que deixa de ser útil.

### Configuração padrão
Por meio de simulação empírica, o artigo descobriu que o controlador se comporta bem quando os parâmetros proporcional (P) e derivativo (D) são definidos com valores fixos baixos, o que evita que a CPU ultrapasse o alvo. O parâmetro integral (I) é definido dinamicamente a partir de propriedades do serviço: sua capacidade e sua razão entre requisições por segundo e utilização de CPU. Ambos são derivados de métricas em tempo real antes de o teste começar. O resultado é que o controlador atinge a meta em um ritmo razoável, e o dono do serviço não precisa saber nada sobre o serviço testado.

O exemplo do artigo mostra um teste que rodou das 13:18 às 13:58. Valores lidos do gráfico, aproximados: a meta de CPU era 60%, e a utilização de CPU p99 subiu de cerca de 29% para 55-60% em degraus e depois foi mantida. As requisições por segundo na zona testada subiram de cerca de 8,5 mil para cerca de 22 mil, enquanto outras zonas caíram. Ambas voltaram à linha de base logo após o teste.

### Parâmetros de ajuste: duração do passo e limite de passos
Para os serviços que precisam de algo diferente, o artigo expõe dois parâmetros aqui. A duração do passo define a frequência com que o controlador PID executa uma iteração, o que altera indiretamente sua agressividade. O limite de passos restringe o número de passos que o sistema pode executar antes de desistir, de modo que um teste não rode indefinidamente enquanto não atinge a meta.

### Duração de soak
A duração de soak define por quanto tempo a meta final de carga precisa ser sustentada para que um teste seja considerado bem-sucedido. A razão, segundo o artigo, é que alguns problemas, como vazamentos de descritores de arquivo, só aparecem em certas cargas depois de algum tempo. Um teste curto na carga certa pode deixá-los passar.

O artigo então faz a transição essencial: o shifter de tráfego é um componente importante, mas só funciona enquanto o serviço continua saudável. Essa é a função do monitor de saúde.

## Segurança é o produto
Os riscos são altos quando testes rodam em produção. O artigo diz que o componente central que mantém os testes do Muttloader seguros é o monitor de saúde, que se divide em vários subcomponentes. Eles são tratados nas seções seguintes.

### Monitor de saúde
O monitor de saúde observa o serviço enquanto o teste roda e decide se o teste precisa parar. Ele é composto por três tipos de verificação: uma decisão de elegibilidade antes do teste, monitoramento contínuo de muitos sinais durante o teste e salvaguardas na própria plataforma. A ideia de projeto do artigo é que cada tipo de verificação pega um tipo diferente de risco, de modo que nenhuma verificação precisa ser perfeita.

## Elegibilidade do serviço
Filtrar serviços com pouca chance de concluir um teste de carga com segurança é descrito como primordial. O Validador de Elegibilidade é o componente de segurança que decide se um teste com tráfego real em um serviço candidato será seguro. Ele roda logo antes de o teste começar. O artigo lista quatro invariantes que ele verifica:

- **Capacidade:** a capacidade precisa estar distribuída adequadamente entre zonas e regiões, para que exista para onde enviar a carga deslocada.
- **Tráfego:** o tráfego precisa ser alto e consistente o suficiente, com baixa volatilidade, para atingir a meta de carga desejada.
- **Topologia:** a topologia precisa permitir um redirecionamento de tráfego rápido e seguro, para que problemas possam ser mitigados depressa caso surjam.
- **Escalabilidade:** a utilização de CPU precisa crescer de forma razoavelmente previsível com as requisições por segundo, para que o controlador PID funcione corretamente.

A figura do artigo para essa etapa mostra o validador verificando o volume de tráfego, a volatilidade do tráfego, a conformidade, a distribuição de capacidade, a topologia de rede e o perfil de escalabilidade. Os serviços elegíveis executam o teste, e os demais param aí.

O artigo aceita o custo: nem todos os serviços passam, e por isso eles não podem ser testados com carga com tráfego real. O raciocínio do autor é que a alternativa seria testar serviços que a Uber não consegue manter seguros.

### Validador de elegibilidade
O validador é uma barreira colocada antes do teste, e não um monitor que roda durante ele. Seu valor está em impedir que o sistema inicie um teste com pouca chance de ser seguro. Como a verificação roda logo antes de cada teste, ela reflete o estado atual do serviço, e não uma avaliação antiga.

### Escalonamento previsível de CPU para requisições
Um controlador PID que ajusta o tráfego com base na CPU precisa de uma relação entre CPU e requisições por segundo que seja razoavelmente previsível. Se a CPU subir de forma errática conforme as requisições aumentam, as correções do controlador não corresponderão ao resultado esperado. O artigo trata isso como um dos invariantes que um serviço precisa satisfazer.

> ❌ **Antipadrão - testar todos os serviços independentemente da adequação:** executar testes de carga em qualquer serviço que tenha uma meta e uma agenda. **Por que as pessoas fazem isso:** maximiza a cobertura e parece minucioso. **Consequência:** alguns testes rodam em serviços que não podem ser mantidos seguros, colocando a produção em risco por um ganho que não vale a pena. **Correção:** submeter cada teste a uma verificação de elegibilidade e aceitar que alguns serviços ficarão de fora. Esta é a escolha declarada do artigo.

## Detecção de anomalias e monitoramento de sinais
Depois que um serviço é considerado elegível, o artigo diz que sua segurança precisa ser garantida com alto grau de confiança. Durante um teste, o Muttloader observa continuamente centenas de sinais para decidir se deve parar. O conjunto de métricas monitoradas veio de executar e analisar dezenas de milhares de testes de carga e de experimentar vários algoritmos.

Todo serviço tem alertas de alta prioridade no sistema de alertas interno da Uber, definidos pelos engenheiros que são donos do serviço. O Muttloader se inscreve neles durante um teste, mas com sensibilidade maior, usando limites de aborto mais rígidos. O objetivo é detectar a degradação antes que os alertas disparem, para que os engenheiros de plantão não sejam incomodados e os SLAs do negócio sejam cumpridos.

O Muttloader consulta as métricas do serviço regularmente e aplica seus próprios conjuntos de regras para decidir se deve parar. O artigo diz que uma das melhores métricas de sobrecarga é a latência de processamento da fila de requisições, que sobe antes de a latência de resposta disparar, por isso ela é observada de perto como sinal de parada. A CPU e a memória dos contêineres são verificadas contra limiares estáticos, e a latência de resposta é comparada com linhas de base calculadas antes de cada teste. Qualquer saída inesperada de processo aborta o teste imediatamente, mesmo que a saída não tenha relação com o teste.

Algumas condições que param os testes são temporárias e não têm relação com o serviço testado, mas ainda assim afetam a segurança da produção. O artigo lista perda de pacotes de rede, aumento da latência entre zonas e dentro de uma zona, degradação de dependências-chave do Muttloader, como o plano de controle das drenagens de tráfego, e bloqueios de operações em toda a empresa.

### Condições de parada baseadas em alertas
O artigo descreve os alertas de duas maneiras. Os alertas dos donos são um sinal de problema real, mas disparam tarde. Por isso o Muttloader usa os alertas como uma inscrição e aperta seus limiares, para reagir mais cedo. O projeto aceita que limiares mais rígidos abortem mais testes.

> ❌ **Antipadrão - esperar que os alertas disparem:** tratar o alerta normal do serviço como sinal de parada de um teste de carga. **Por que as pessoas fazem isso:** os alertas já existem e são de responsabilidade da equipe do serviço. **Consequência:** a degradação só é percebida depois de já ter chegado aos engenheiros de plantão e talvez ter violado um SLA. **Correção:** monitorar os mesmos sinais com limiares mais sensíveis, para que o teste pare antes de o alerta disparar. Isso está implícito no projeto do artigo, e não é afirmado como advertência.

### Latência da fila de requisições como sinal antecipado
A latência de processamento da fila de requisições é o sinal de sobrecarga favorito do artigo, porque sobe antes de a latência de resposta disparar. Um sinal que se move primeiro é útil para uma regra de parada, porque o teste pode ser interrompido antes de o dano visível ao usuário começar. A escolha do artigo vem da análise de muitos testes, e não da intuição.

### Condições não relacionadas que param os testes
Algumas condições de parada vêm de fora do serviço, como perda de pacotes na rede ou latência maior entre zonas. O ponto do artigo é que essas condições podem tornar um teste inseguro mesmo quando o serviço em si parece saudável, por isso o teste também precisa parar por elas. Dependências do Muttloader, como o plano de controle das drenagens de tráfego, fazem parte da mesma categoria.

## Salvaguardas da plataforma
Elegibilidade e detecção reduzem o risco para os serviços durante um teste. O artigo também ressalta que o próprio Muttloader manipula a produção e que, ao longo dos anos de operação, a equipe aprendeu que um bug na plataforma pode ser tão danoso quanto um serviço sobrecarregado. As salvaguardas a seguir existem para tratar os problemas específicos encontrados no caminho.

A Uber submete cada implantação de código no Muttloader a testes de carga automatizados de ponta a ponta. Esses testes rodam em serviços de produção sintéticos e de baixa prioridade, que a equipe do Muttloader mantém apenas para validar o próprio Muttloader. Os testes verificam invariantes de produção que testes unitários e de integração têm dificuldade de checar. Os invariantes são: o laço do controlador PID converge para as cargas-alvo, os testes param quando os serviços mostram sinais de sobrecarga, e nenhuma carga extra permanece nos serviços quando os testes terminam. Se um invariante falhar, o código é revertido e um humano o revisa.

### Gating no estilo canary das releases do Muttloader
Cada mudança no Muttloader é exercitada contra serviços de teste dedicados antes de chegar à frota, de modo que uma release quebrada seja detectada em um lugar onde o custo de uma falha é baixo. O artigo relaciona isso aos invariantes que testes unitários e de integração não conseguem verificar por completo. O gate é automatizado, e a reversão é a resposta padrão a uma falha.

### Particionamento de ambientes e implantação em níveis
O Muttloader rodou primeiro em um único ambiente de produção que testava todos os serviços. Um bug em uma release causou um incidente em um serviço que tinha um teste semanal agendado logo depois da implantação do bug. Em resposta, a Uber particionou o ambiente pela criticidade do serviço testado. Código novo precisa primeiro amadurecer em um ambiente que roda apenas serviços de baixa prioridade. Depois de alguns dias, ele é promovido a um ambiente que pode rodar em qualquer serviço, de modo que os serviços de alta prioridade fiquem protegidos contra código que ainda não foi comprovado.

### Detecção de testes de carga esquecidos
O artigo descreve uma falha que os autores previram cedo: o sistema poderia deixar de remover a carga depois que um teste terminasse, deixando os serviços de produção em um estado permanente de teste de carga. Como muitos casos extremos poderiam causar isso, a Uber construiu um sistema de detecção separado. Toda movimentação de tráfego precisa definir um tempo de expiração esperado. Um segundo sistema verifica continuamente se há operações expiradas e aciona a equipe de plantão quando encontra alguma.

## Desafios do Muttloader
O Muttloader continua evoluindo enquanto a equipe enfrenta vários desafios de engenharia. O artigo apresenta cinco deles.

## Contenção do raio de impacto
Quanto maior o escopo do teste, mais realista ele é, e maior o impacto se algo der errado em produção. Ao longo dos anos, a Uber reduziu o escopo de seus testes até o menor tamanho que ainda dá confiança razoável nos resultados.

### Raio de impacto
Raio de impacto, aqui, significa a quantidade de produção afetada quando um teste dá errado. A abordagem do artigo é equilibrar realismo com esse risco, mantendo cada teste o menor possível e ainda assim produzindo uma resposta útil.

## Sistemas stateful
O Muttloader aumenta a carga redirecionando requisições, o que pressupõe que qualquer instância de um serviço pode atender qualquer requisição. Sistemas stateful, como camadas de armazenamento, quebram essa premissa, porque as requisições precisam chegar às instâncias que guardam os dados. O tráfego deles não pode simplesmente ser movido para menos nós. Hoje a Uber cobre esses sistemas de forma indireta, testando a carga dos serviços stateless que ficam na frente deles. Validar diretamente os sistemas stateful ainda é um desafio em aberto.

### Serviços stateful
Um serviço stateful mantém dados em instâncias específicas, por isso não pode ser tratado como capacidade intercambiável. Isso limita a abordagem de drenagem de tráfego. A solução alternativa do artigo é indireta: testar a camada stateless que depende da stateful e aceitar que a própria camada stateful ainda não está coberta.

## Alertas ruidosos
Quando um alerta dispara durante um teste, nem sempre fica claro se ele indica uma degradação real, uma condição que já estava presente ou ruído. O Muttloader prioriza a segurança, então aborta os testes quando os alertas disparam. Isso significa que a taxa de sucesso dos testes de carga depende da qualidade dos alertas de cada serviço. Os donos dos serviços podem relaxar o monitoramento de segurança excluindo alertas que sabem ser ruidosos.

### Qualidade dos alertas como dependência
Como os abortos seguem os alertas, um alerta ruidoso reduz o número de testes que conseguem ser concluídos. O artigo transforma isso em um compromisso que os donos dos serviços controlam: eles podem excluir alertas ruidosos, o que aumenta o sucesso dos testes, mas também reduz a cobertura de monitoramento durante o teste.

## Diversidade de hardware
Na escala da Uber, o hardware de duas zonas, ou mesmo dentro de uma única zona, não pode ser considerado homogêneo. Quando o pior caso importa, o Muttloader executa uma análise de regressão em tempo real sobre o serviço candidato para identificar a zona mais lenta, e roda o teste ali.

### Hardware heterogêneo
Hardware misto significa que o mesmo percentual de CPU pode representar quantidades diferentes de trabalho em lugares diferentes. Testar na zona mais lenta é a escolha conservadora: se o serviço se sustentar ali, é provável que se sustente em outros lugares. O artigo usa a análise de regressão ao vivo para fazer essa escolha por serviço, em vez de assumir uma zona fixa.

## Agendamento de testes
O tráfego de produção muda ao longo do dia, e às vezes um serviço não recebe tráfego real suficiente para que o Muttloader o leve até a meta. Os testes também podem afetar serviços upstream e downstream, então o Muttloader precisa garantir que testes simultâneos não agravem falhas ao longo de uma cadeia de dependências.

### Agendamento de testes e cadeias de dependência
Um teste adiciona carga ao serviço testado e pode alterar a carga de seus vizinhos. Dois testes seguros isoladamente podem ser inseguros juntos se compartilharem uma dependência. O artigo lista isso como um desafio: o Muttloader precisa garantir que testes simultâneos não agravem falhas ao longo de uma cadeia de dependências.

## Impacto e resultados
Nos últimos cinco anos, o Muttloader executou dezenas de milhares de testes de carga em produção, sem supervisão humana. Hoje ele executa 2.000 testes de carga por mês em quase 500 serviços únicos. O artigo destaca três resultados.

Primeiro, a segurança do failover melhorou. Testes automatizados validam a segurança de capacidade dos serviços críticos, sem configuração manual e sem monitoramento humano ativo. As equipes cujos serviços são testados têm confiança contínua de que esses serviços conseguem suportar a carga de failover, o que torna os exercícios de failover menos arriscados em datas-chave. No fim de 2025, os testes do Muttloader encontraram e corrigiram 39 serviços críticos que não conseguiriam suportar a carga de failover prevista durante os períodos de feriado de alto movimento. Em uma grande interrupção em 2026, nenhum serviço que roda testes do Muttloader relatou problemas de sobrecarga de capacidade.

Segundo, a eficiência dos serviços melhorou. Conhecer os limites operacionais de um serviço permite que os autoscalers provisionem capacidade com menos margem. Os resultados do Muttloader alimentam diretamente o autoscaler stateless centralizado da Uber. Em uma frota grande, margens menores somam dezenas de milhões de dólares em economia de computação. Desde 2025, diversas iniciativas devolveram mais de 125.000 núcleos de CPU.

Terceiro, a mudança de tráfego se mostrou reutilizável além dos testes de carga. O mesmo mecanismo alimenta testes de segurança de bibliotecas, que fazem canary de novas releases de bibliotecas antes de chegarem à main e encontraram 75 regressões no fim de 2025. Ele também alimenta testes A/B de desempenho que comparam novos algoritmos de balanceamento de carga, e testes de condições de corrida que revelam bugs visíveis apenas em condições reais de produção.

### Margens dos autoscalers
Um autoscaler adiciona capacidade quando a carga sobe. Sua margem de segurança, ou buffer, é um palpite, a menos que o limite real do serviço seja conhecido. Os limites medidos pelo Muttloader permitem que o autoscaler mantenha uma margem menor, e é daí que vêm as economias do artigo.

### Mudança de tráfego reutilizável
O shifter de tráfego é um mecanismo geral para mover uma parcela controlada do tráfego real. O artigo mostra que ele é reutilizado para fazer canary de releases de bibliotecas, comparar algoritmos de balanceamento de carga e expor condições de corrida. Cada uso depende da mesma maquinaria de segurança, então o investimento em monitoramento de saúde se paga mais de uma vez.

## Conclusão
Os exercícios de failover em toda a empresa validam se uma frota de milhares de serviços consegue suportar a carga de failover, mas exigem muita coordenação, o que impede que sejam executados com frequência. O Muttloader os complementa ao permitir que a equipe valide serviços individuais com frequência e segurança. Diferentemente das ferramentas tradicionais de teste de carga, que rodam em ambientes de não produção, o Muttloader roda diretamente em produção. Ele concentra a carga em um subconjunto das instâncias de um serviço e aborta automaticamente ao primeiro sinal de degradação. A conclusão do artigo é que testes de carga frequentes em produção tornaram os exercícios em toda a empresa menos arriscados e melhoraram a eficiência da frota inteira.

### Exercício de failover como validação de último recurso
O artigo apresenta o exercício como a verificação de fidelidade total, e o Muttloader como a verificação frequente que impede que o exercício seja a única evidência. Juntos, eles cobrem a lacuna que existe quando os exercícios são raros. Nenhum substitui o outro nesse projeto.

## 🧠 Modelos mentais
### A confiança decai com o tempo desde o último teste
**O modelo:** em um sistema que continua sendo implantado, a confiança de que um failover vai funcionar cai à medida que aumenta o tempo desde o último teste. O artigo afirma isso diretamente para os exercícios.
**Como aplicar:** definir uma idade máxima para a última validação de failover de cada serviço crítico, e tratar um resultado expirado como ausência de resultado.

### O menor raio de impacto que ainda dá confiança
**O modelo:** o escopo de um teste em produção deve ser o menor que ainda produza uma resposta útil, porque o impacto de um erro cresce com o escopo.
**Como aplicar:** começar por uma única zona ou um subconjunto de instâncias, e ampliar somente quando os resultados justificarem.

### Parar antes do alerta
**O modelo:** uma verificação de segurança que espera o alerta do próprio serviço chega tarde demais para evitar o dano que o alerta descreve. Sinais antecipados, como a latência da fila, dão tempo para agir.
**Como aplicar:** para cada teste, identificar uma métrica que se move antes da latência visível ao usuário e definir seu limiar mais rígido do que o alerta de produção.

### Excluir um serviço é uma escolha de segurança válida
**O modelo:** o artigo aceita que alguns serviços não podem ser testados com segurança com tráfego real, e trata a exclusão deles como o resultado correto, e não como uma lacuna a esconder.
**Como aplicar:** colocar uma barreira de elegibilidade explícita antes de qualquer teste arriscado em produção, e registrar quais serviços ela exclui e por quê.

## 🔑 Principais conclusões
- Exercícios de failover têm alta fidelidade, mas são raros, então a confiança no failover decai entre eles, e a resposta da Uber é um teste contínuo por serviço.
- Ambientes simulados falham em escala porque se afastam da produção, custam caro para manter e deixam passar propriedades como o comportamento do cache e os parâmetros no nível da requisição.
- O Muttloader reaproveita drenagens de tráfego, um mecanismo de mitigação em que a Uber já confia, para mover requisições reais para menos instâncias até atingir uma meta de CPU.
- Um controlador PID com valores proporcional e derivativo fixos e baixos, e um termo integral definido dinamicamente, atinge as metas sem ajuste por serviço.
- Verificações de elegibilidade, limiares mais rígidos que os alertas, um sinal de parada pela latência da fila e implantações com gating e particionadas são o que torna aceitável testar em produção.
- Autoscalers podem operar com margens menores quando os limites operacionais reais são medidos, o que o artigo associa a economias de dezenas de milhões de dólares.
- O mesmo mecanismo de mudança de tráfego foi reaproveitado para canary de bibliotecas, comparações de balanceamento de carga e testes de condições de corrida, o que amplia seu valor.

## 🏛️ Para o Kenji
_Esta é uma interpretação, não do autor._ A jogada central do artigo é tratar a resiliência como uma propriedade que precisa ser medida de novo continuamente, com barreiras de segurança explícitas, e não como uma propriedade que um exercício periódico possa certificar. No trabalho de um arquiteto, isso pode se aplicar a qualquer plano de failover, capacidade ou recuperação de desastres que seja validado uma vez por ano. A pergunta que ele levanta é: quais dos seus serviços críticos falhariam em um failover amanhã, e o que avisaria você antes de um incidente fazer isso?

## 📚 Plano de leitura
### Do artigo
- [Ballast](https://www.uber.com/us/en/blog/introducing-ballast-an-adaptive-load-test-framework/) - o framework de teste de carga baseado em replay que o artigo contrapõe aos testes com tráfego real.
- [Controlador PID (proporcional-integral-derivativo)](https://en.wikipedia.org/wiki/PID_controller) - o projeto do laço de controle por trás do shifter de tráfego do Muttloader.
### Para aprofundar
- Exercícios de failover e seus custos de coordenação - para entender o que os exercícios do artigo tentam alcançar.
- Planejamento de capacidade e margens de autoscaler - para avaliar quanta folga um limite de serviço medido pode remover com segurança.
- Releases canary e implantação em níveis - para aplicar as ideias de gating do artigo ao seu próprio pipeline de releases.

## 🔗 Conceitos
- [Drenagem de tráfego](/pt-br/concepts/backend-systems/traffic-drain.md)
- [Malha de serviços (service mesh)](/pt-br/concepts/cloud-infra/service-mesh.md)
- [Tolerância a falhas e redundância](/pt-br/concepts/backend-systems/fault-tolerance.md)
- [Falha em cascata](/pt-br/concepts/backend-systems/cascading-failure.md)
- [Balanceamento de carga e backpressure](/pt-br/concepts/backend-systems/load-balancing-backpressure.md)
- [Disponibilidade e confiabilidade](/pt-br/concepts/backend-systems/availability-reliability.md)
- [Observabilidade (logs, métricas, traces)](/pt-br/concepts/cloud-infra/observability.md)
- [Raio de impacto](/pt-br/concepts/software-engineering/blast-radius.md)
- [Deploy canary / blue-green](/pt-br/concepts/software-engineering/canary-deploy.md)
- [Testes de software](/pt-br/concepts/software-engineering/software-testing.md)
