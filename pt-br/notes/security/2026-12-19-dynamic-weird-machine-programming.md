---
type: Article Summary
title: Programação dinâmica de weird machines
description: A OpenAI mostra que um modelo adaptando um exploit em tempo de execução tornou um bug de HTTP/2 do NGINX confiavelmente explorável, então as classificações de explorabilidade devem ser revisadas.
resource: https://openai.com/index/dynamic-weird-machine-programming/
tags:
- security
- appsec
- ai-agent
- vulnerability-management
- threat-vulnerability-risk
- common-vulnerability-classes
- exploit-primitive
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-19T06:47:00-03:00'
sources:
- resource: https://openai.com/index/dynamic-weird-machine-programming/
  title: Dynamic Weird Machine Programming
  author: OpenAI
status: stable
source_url: https://openai.com/index/dynamic-weird-machine-programming/
source: OpenAI News
source_type: blog
published: '2026-12-15'
domain: security
subdomain: appsec
concepts:
- ai-agent
- vulnerability-management
- threat-vulnerability-risk
- common-vulnerability-classes
- exploit-primitive
selected_by: theme
content: open
complete: 'yes'
lang: pt-br
translation_of: /notes/security/2026-12-19-dynamic-weird-machine-programming.md
notion_url: https://app.notion.com/p/43bbaf74172d814e86e1f9231f86b68c
---

## 🎯 Tese central
Algumas vulnerabilidades que os defensores avaliaram como difíceis demais de explorar podem se tornar confiavelmente exploráveis quando um modelo customiza o exploit contra o alvo ativo, então as avaliações de explorabilidade e os scores de severidade precisam mudar.

## 🧭 Por que o autor escreveu
O artigo parte de uma vulnerabilidade de HTTP/2 no NGINX que a Ikotas Labs encontrou com o Codex. Um exploit convencional falhou num servidor ativo e ocupado, e os autores queriam saber quais implantações poderiam ser exploradas fora do laboratório e com que confiabilidade. Se a tese estiver certa, um bug que parece difícil de explorar pode ser muito mais perigoso do que sua classificação sugere.

## Resumo
*Nota: esta seção não tem subtítulos no original; seus parágrafos cobrem o resumo, o contexto do Aardvark, a rubrica de impacto, a origem do NGINX e a falha que motivou o trabalho.*

### Programação dinâmica de weird machines
O artigo nomeia uma nova técnica em que um modelo personaliza dinamicamente seu payload e seus passos de exploit para o alvo ativo atual, por exemplo escolhendo ações diferentes conforme o conteúdo da memória heap que acabou de ler. Contra uma vulnerabilidade de HTTP/2 do NGINX, o GPT-6 Cyber alcançou execução de código em todas as tentativas em que um exploit convencional falhou de forma consistente. A mudança-chave é que o atacante não precisa mais de um único exploit que funcione para toda configuração; um exploit com o modelo no loop se adapta conforme aprende o estado do alvo. O autor argumenta que isso pode mudar o quão realisticamente explorável um bug é na prática e, portanto, o quão urgentemente ele deve ser corrigido.

### Portabilidade de exploits (custo histórico)
O resumo contrasta a abordagem atual com a anterior. Escrever um exploit confiável exigia considerar muitas versões da aplicação ou biblioteca, configurações, o runtime da linguagem, o sistema operacional, eventuais proxies na frente e um layout de heap que muda com o volume de tráfego. Ir de uma prova de conceito a um exploit confiável podia levar semanas ou meses de tempo de especialista humano, ou ser impossível porque modelar o estado remoto era complexo demais. O ponto do artigo é que esse custo é o que tem protegido muitas vulnerabilidades de serem exploradas.

### Aardvark, Codex Security e Daybreak
Os autores explicam que, quando começaram a construir o Aardvark há quase dois anos, descobriram que encontrar bugs era muito mais fácil do que validá-los. Um defensor precisa saber se um achado é real, o que um atacante pode fazer com ele e com que urgência agir, então produzir essa evidência tornou-se o núcleo do Aardvark. O Aardvark evoluiu para o Codex Security, que hoje faz parte do Daybreak. Essa linhagem importa porque o argumento do artigo é sobre validação, não sobre descoberta.

### Rubrica de impacto
O artigo apresenta uma rubrica aproximada: o impacto é aproximadamente a confiabilidade da exploração multiplicada pelo número de sistemas vulneráveis na internet, multiplicado pela importância desses sistemas. O primeiro termo é o que se tornou difícil de estimar à mão, e os autores agora o medem pedindo a um modelo capaz que explore o bug, com um pesquisador experiente orientando. Eles registram com que confiabilidade a tentativa tem sucesso, quais efeitos colaterais causa, quanto trabalho o exploit exige para ser escrito e quais alvos ele consegue tratar. Essas medições alimentam a priorização do trabalho defensivo.

> 🔎 Contexto adicional: CVSS (Common Vulnerability Scoring System) é o score padrão de severidade de 0 a 10 a que se refere a recomendação do artigo de "revisar os scores CVSS". O artigo não dá os detalhes do cálculo, então esta nota não os assume.

### Vulnerabilidade de HTTP/2 do NGINX e Ikotas Labs
A Ikotas Labs, uma empresa japonesa de pesquisa em segurança, compartilhou uma vulnerabilidade de HTTP/2 do NGINX que encontrou usando o Codex, junto com um exploit funcional de execução remota de código e correções propostas. Os autores queriam entender quais outras implantações poderiam ser exploradas fora do laboratório, com que confiabilidade, e o que isso significava para seus próprios sistemas. O artigo observa que overflows em heap são notoriamente difíceis de tornar confiáveis para execução remota de código. O motivo é que a heap muda constantemente conforme outros clientes enviam requisições e objetos são alocados e liberados.

### A falha que motivou o trabalho
Quem escreve exploits normalmente lida com diferenças de ambiente testando em vários alvos, adaptando o exploit, preparando a memória (grooming), recuperando endereços, inferindo layouts e tentando de novo. Um exploit pode se tornar muito confiável nos alvos que seu autor previu, e, quando encontra uma condição fora desse trabalho, alguém precisa investigar e construir outro caminho. O exploit de NGINX que veio depois esbarrou exatamente nisso. A vulnerabilidade de HTTP/2 deu a ele um leitor de memória ativo, que ele usou para encontrar seus próprios objetos e recuperar detalhes do binário em execução. Ao encontrar um byte inesperado no objeto que planejava modificar, sua lógica concluiu que continuar derrubaria o worker, então o script parou. Os autores poderiam ter gastado mais um par de dias melhorando o grooming da heap, mas outro caminho se apresentou.

> ❌ **Anti-padrão — exploit com lógica fixa (implícito no texto do autor):** um exploit cuja lógica é definida de antemão, de modo que qualquer estado inesperado o interrompe. **Por que as pessoas fazem isso:** um plano fixo é simples de escrever, testar e raciocinar, e funciona no ambiente para o qual foi construído. **Consequência:** o exploit para em qualquer alvo ou padrão de tráfego que seu autor não previu, e cada caso novo exige mais trabalho manual. **Correção:** dar ao exploit uma primitiva ativa e deixar que um modelo inspecione o estado de execução e escolha a próxima ação.

## Primitivas de exploit e weird machines (muito weird)
O artigo situa seu trabalho na história do desenvolvimento de exploits. Quem escreve exploits passou décadas tornando o ato de atacar um programa mais sistemático, e os autores querem mostrar até onde essa abordagem sistemática chega hoje.

### Primitiva de exploit
Uma primitiva de exploit é uma operação não intencional que uma vulnerabilidade permite ao atacante executar. Ela pode permitir ler um trecho de memória, escrever um valor escolhido, revelar um endereço, chamar uma função ou manipular o tempo de vida de um objeto. Bugs diferentes podem produzir a mesma primitiva, e uma mesma primitiva frequentemente pode ser transformada em outra. Desenvolver exploits é o trabalho de construir capacidades úteis a partir de qualquer controle que o alvo oferece e depois combiná-las em um programa. O vocabulário importa porque permite a uma equipe raciocinar sobre o que um bug pode fazer independentemente do bug específico.

> 🔎 Contexto adicional: "Primitive" (primitiva) aqui é o termo do artigo para um bloco de construção de controle sobre o comportamento do alvo, não um tipo de dado.

### Transformando bugs em primitivas (gera 2002, jp 2003)
O artigo credita ao trabalho de gera de 2002, "About Exploits Writing", a descrição do processo como "Turning bugs into primitives" (transformar bugs em primitivas) e "Turning primitives into exploits" (transformar primitivas em exploits). No ano seguinte, o trabalho de jp sobre exploração de heap mostrou como uma escrita restrita podia produzir vazamentos de informação, e esses vazamentos podiam revelar o layout do processo remoto. O exploit podia então descobrir onde as coisas estavam enquanto rodava. O artigo observa que isso pesou mais quando mitigações modernas como o ASLR (Address Space Layout Randomization) tornaram os endereços fixos pouco confiáveis.

> 🔎 Contexto adicional: ASLR randomiza onde o código e os dados de um programa ficam na memória a cada execução, então um exploit não pode presumir endereços fixos. O artigo descreve o efeito, mas não explica o mecanismo em detalhes.

### Weird machine
O artigo usa o termo de pesquisa "weird machine" para a ideia de que um programa vulnerável expõe uma maquinaria computacional não intencional. As primitivas são as operações úteis que essa maquinaria oferece, e o exploit é o programa que as combina. Os autores então fazem a pergunta-chave da seção: dadas primitivas funcionais e feedback do alvo ativo, um modelo de raciocínio consegue encontrar outro caminho onde um plano mais estático falha? Esse enquadramento transforma a exploração em um problema de busca sobre um conjunto de instruções não intencional.

## "Programando" o alvo ativo
Modelos já são úteis em segurança ofensiva, do planejamento à engenharia reversa e ao desenvolvimento de exploits. A nova pergunta é se um modelo consegue raciocinar sobre o alvo enquanto o exploit está rodando, e se isso resolve o problema de confiabilidade no NGINX.

### Programação dinâmica de weird machines
Os autores reconstruíram o exploit do zero. Em vez de depender de um plano de grooming fixo e de uma lógica de exploit fixa, deixaram o GPT-6 Cyber decidir o que inspecionar, interpretar os resultados e escolher a próxima ação. Também deram a ele o código-fonte do NGINX, para que conseguisse conectar os bytes devolvidos pelo leitor ativo aos objetos e ao código que os usam. O artigo chama essa abordagem de "programação dinâmica de weird machines". A ideia central é que o modelo programa a weird machine usando feedback ativo, em vez de um script escrito antecipadamente.

### Exploit com o modelo no loop
Em um exploit com o modelo no loop, o modelo fica dentro do laço de execução do exploit e toma decisões em tempo de execução. O artigo descreve isso como uma forma de manter o raciocínio do exploit ativo enquanto o ataque roda. Isso é diferente de usar um modelo apenas durante o desenvolvimento. A consequência prática é que o exploit pode contornar um estado que o autor não previu, em vez de parar nele.

### Leitor de memória ativo
A vulnerabilidade de HTTP/2 do NGINX deu ao exploit um leitor de memória ativo. O exploit o usou para identificar seus próprios objetos na heap do servidor e para recuperar detalhes do binário em execução. O ponto do artigo é que o leitor é uma primitiva que continua útil durante o ataque, e o modelo pode usar sua saída para decidir o que fazer em seguida. Sem um leitor ativo, o modelo não teria nada atual sobre o que raciocinar.

### Resultados no Rocky Linux sob carga pesada
No servidor de teste Rocky Linux dos autores, sob carga pesada, o exploit com lógica fixa parou em todas as execuções observadas. Um exploit agêntico para a mesma vulnerabilidade, usando o GPT-6 Cyber, alcançou execução de código em todas as execuções nas mesmas condições. O modelo não sabia de antemão que o alvo era Rocky Linux. O artigo observa que um atacante remoto real normalmente precisa inferir o sistema operacional e a build do NGINX a partir do que o serviço revela, e que mesmo conhecendo ambos, o estado da heap depende do tráfego ao vivo e das condições da rede.

Usando o leitor ativo e a cópia local do código-fonte do NGINX, o modelo encontrou outro objeto utilizável, verificou suas premissas contra o processo em execução e direcionou o motor para completar o exploit na hora. Os autores também relatam que a vulnerabilidade pode resultar tanto em divulgação de informação quanto em execução remota de código em máquinas com e sem suporte a AVX-512, e que o modelo consegue determinar o suporte a AVX-512 em tempo de execução.

> 🔎 Contexto adicional: AVX-512 é uma extensão de conjunto de instruções vetoriais da arquitetura x86. O artigo não explica por que o suporte a AVX-512 muda o caminho do exploit, então esta nota não assume um motivo.

### O exploit continua se resolvendo sozinho
Os autores resumem a mudança em uma frase: quem escrevia exploits habilidosamente costumava descobrir o exploit e depois executá-lo, e agora o exploit pode continuar se resolvendo sozinho enquanto roda. Nunca precisa existir uma "versão final" do exploit. O exploit é adaptável às versões ativas do alvo vulnerável. O artigo mostra isso com uma legenda em estilo de diagrama: ambos os clientes usam o mesmo bug de HTTP/2 e o mesmo leitor de memória ativo, mas o exploit guiado pelo modelo escolhe em tempo de execução como prosseguir, dado o estado da heap revelado.

## A fronteira é a composição
O artigo argumenta que o mesmo padrão aparece em hacking web com LLMs, e o exemplo trata da combinação de falhas pequenas.

### Encadeando falhas pequenas
Considere uma aplicação em que qualquer pessoa pode registrar uma conta de usuário comum. Um recurso de relatórios tem um bug de SQL injection que dá a usuários logados uma leitura limitada do banco de dados da aplicação. Em outro lugar, o serviço de recuperação de conta armazena tokens de redefinição de senha resgatáveis nesse mesmo banco. Um modelo pode conectar essas peças: criar uma conta para chegar ao recurso de relatórios, pedir uma redefinição de senha para um administrador, usar o bug de relatórios para obter esse token e resgatá-lo pelo fluxo normal de recuperação. A conclusão dos autores é que modelos são muito bons em olhar uma aplicação inteira e combinar pequenos erros em um comprometimento sério. Nenhuma das falhas é crítica sozinha, e por isso a cadeia é fácil de passar despercebida numa revisão bug a bug.

> 🔎 Contexto adicional: SQL injection significa que a entrada do usuário é interpretada como parte de uma consulta ao banco de dados. O artigo usa esse exemplo sem descrever o mecanismo, então esta nota mantém o exemplo no nível que o autor dá.

## Ajudando a corrigir a vulnerabilidade
O artigo descreve o que os autores fizeram com o achado do NGINX, além de medi-lo.

### Divulgação coordenada
Os autores ajudaram a conectar a Ikotas Labs com a F5 e com a equipe de resposta a segurança do NGINX, e compartilharam sua avaliação independente do impacto da vulnerabilidade. Esse é o padrão usual de repassar um achado para quem pode corrigi-lo, com a estimativa independente de impacto anexada. A avaliação do próprio artigo faz parte da divulgação, não é um produto de pesquisa separado.

### CVE-2026-123007 e as correções
O problema é rastreado como CVE-2026-123007. A F5 lançou correções para o NGINX Open Source nas versões 1.31.9 e 1.30.7. A orientação do artigo aos operadores é atualizar para a versão corrigida adequada, o que, para a maioria dos leitores, significa verificar em qual branch sua implantação está.

## O que estamos fazendo e o que os defensores podem fazer
A seção final descreve o trabalho defensivo que os autores estão fazendo e os conselhos que dão.

### Trabalho no kernel Linux
Os autores descrevem o uso de seus melhores modelos e de um volume substancial de computação para encontrar vulnerabilidades em software de código aberto amplamente usado, testar sua explorabilidade e ajudar mantenedores a corrigi-las. Eles querem que os defensores tenham tempo para aplicar patches antes que capacidades comparáveis se tornem amplamente disponíveis. Sempre que possível, pretendem compartilhar sua avaliação de quão exploráveis os bugs são na prática. Também estão melhorando a capacidade dos seus modelos de encontrar e corrigir vulnerabilidades, escrever código seguro e fazer mudanças maiores que reforcem código existente.

### Patch the Planet
Por meio do Patch the Planet, os autores ajudam mantenedores de código aberto a validar achados, desenvolver e testar patches e coordenar divulgações. É um serviço para mantenedores, não um produto para defensores. O artigo apresenta isso como uma das formas de os autores colocarem seu trabalho de validação em uso.

### Shirudo como salvaguarda temporária
Quando um patch leva tempo para ser implantado, os defensores podem usar o Shirudo, um runtime de código aberto que os autores lançaram com a Cisco. Seu propósito é testar se uma salvaguarda temporária bloqueia um exploit sem interromper o tráfego legítimo. Isso dá a uma equipe uma forma de reduzir a exposição enquanto a versão corrigida é implantada, e uma forma de verificar que a salvaguarda não quebra usuários reais.

### Reescrita em linguagem segura para memória como correção estrutural
O artigo afirma que a melhor forma de evitar overflows complicados de heap é ter menos deles. Em muitos casos, a reescrita proativa e em larga escala de código legado arriscado em uma linguagem segura para memória é a melhor solução. Os autores dizem que continuam investindo em pesquisa sobre isso, junto com pesquisa sobre patches melhores e geração de código mais seguro, para ajudar os defensores a se anteciparem ao problema.

## Conclusão
A conclusão amarra o argumento em torno de como medir a explorabilidade.

### Portabilidade de exploits
Quem escreve exploits já usa LLMs para encontrar vulnerabilidades e desenvolver exploits. Manter o modelo envolvido em tempo de execução muda uma pergunta familiar. Tradicionalmente, a pergunta "em quais versões isso funciona?" significava portar o exploit para versões e configurações diferentes, medir a confiabilidade e repetir o trabalho para cada novo alvo. Com um modelo em tempo de execução, parte desse trabalho de portabilidade passa para o próprio exploit. O modelo pode inspecionar um alvo desconhecido, combinar as primitivas que encontra e desenvolver um caminho que o autor não preparou de antemão. Os autores dizem que ainda estão explorando quanto da portabilidade o exploit consegue fazer enquanto roda.

### Medindo a explorabilidade com as mesmas capacidades
Para os defensores, a distância entre "vulnerável" e "confiavelmente explorável" sempre comprou tempo, e os modelos encurtam essa distância. Por isso, os defensores devem medir a explorabilidade com as mesmas capacidades que os atacantes podem usar. O artigo recomenda pôr um modelo para trabalhar no bug em ambientes de teste realistas, com orientação de especialistas quando necessário. As equipes devem registrar o que ele alcança, com que confiabilidade tem sucesso, quais implantações consegue tratar e quanto tempo e ajuda humana exige. Em seguida, devem combinar essa evidência com o número e a importância dos sistemas expostos para decidir o que corrigir primeiro. A frase final é que proteger software com modelos exige mais do que encontrar bugs; as equipes precisam usar modelos para descobrir o que seus bugs realmente podem fazer.

## 🧠 Modelos mentais
### Impacto como produto de três termos
**O modelo:** A rubrica do artigo trata o impacto como aproximadamente confiabilidade da exploração vezes o número de sistemas vulneráveis vezes a importância desses sistemas. Um bug só é tão sério quanto o produto desses termos, então um bug de baixa confiabilidade ainda pode ser sério se atingir muitos sistemas importantes.
**Como aplicar:** Ao fazer triagem, estime cada termo separadamente e pergunte qual deles muda mais se um modelo puder melhorar o primeiro.

### Primitivas são as unidades da exploração
**O modelo:** Uma vulnerabilidade dá ao atacante algumas primitivas, como uma leitura, uma escrita, a revelação de um endereço ou uma chamada. Um exploit é um programa que combina primitivas, e uma primitiva frequentemente pode ser transformada em outra.
**Como aplicar:** Ao avaliar um bug, liste as primitivas que ele realmente oferece e então pergunte quais combinações delas são possíveis.

### O exploit continua trabalhando enquanto roda
**O modelo:** Em vez de um artefato acabado, o exploit se torna um processo em tempo de execução que inspeciona o alvo e escolhe sua próxima ação, usando feedback ativo de uma primitiva como um leitor de memória.
**Como aplicar:** Quando vir um exploit fixo falhar, pergunte se uma primitiva ativa poderia permitir que o ataque se adaptasse em vez de parar.

### Composição vence severidade isolada
**O modelo:** Pequenas falhas que parecem inofensivas sozinhas podem ser encadeadas num comprometimento sério, como no exemplo do token de redefinição, em que uma leitura por SQL injection se combinou com um fluxo de redefinição de senha.
**Como aplicar:** Revise falhas no contexto de todos os fluxos da aplicação, não uma a uma.

## 🔑 Principais conclusões
- Um modelo que adapta um exploit ao alvo ativo pode tornar confiavelmente explorável uma vulnerabilidade de HTTP/2 do NGINX difícil de explorar, alcançando execução de código em todas as tentativas em que um exploit convencional falhou.
- A explorabilidade tem protegido muitas vulnerabilidades; os autores dizem que esse custo pode diminuir à medida que os modelos assumem o trabalho de portabilidade que antes levava semanas ou meses de tempo de especialista.
- O impacto é aproximadamente confiabilidade da exploração vezes o número de sistemas vulneráveis vezes a importância deles, então o primeiro termo precisa de medição, não de suposição.
- Uma primitiva ativa, como um leitor de memória, permite ao modelo escolher o próximo passo a partir do estado atual do alvo, em vez de um plano escrito antecipadamente.
- Modelos podem encadear pequenas falhas, como uma leitura por SQL injection e um armazenamento de tokens de redefinição de senha, num comprometimento sério que a revisão bug a bug pode deixar passar.
- Defensores devem incluir testes assistidos por IA na triagem de vulnerabilidades, registrar a confiabilidade e a cobertura de implantações, e revisar os scores CVSS quando as evidências apontarem para maior explorabilidade.
- Salvaguardas temporárias como o Shirudo podem bloquear um exploit enquanto um patch é implantado, mas a correção estrutural que os autores recomendam é reduzir código arriscado, inclusive reescrevendo-o em uma linguagem segura para memória.

## 🏛️ Para o Kenji
Esta é a sua interpretação, não a do autor. Para um arquiteto, a lição prática é que a explorabilidade deve ser uma entrada medida para a priorização, não uma propriedade fixa atribuída uma única vez quando um bug é classificado. Uma pergunta útil que ela levanta: quais dos seus sistemas de maior impacto seriam mais afetados se a exploração ficar barata, e seus registros de triagem capturam as evidências de confiabilidade e exposição necessárias para repriorizá-los rapidamente?

## 📚 Plano de leitura
### Do artigo
O texto extraído não traz destinos dos links dessas referências, então nenhuma delas está escrita como link.
- Ikotas Labs (pesquisa sobre HTTP/2 do NGINX) — o achado original e a fonte do exploit que o artigo reconstrói.
- About Exploits Writing (gera, 2002) — a origem do enquadramento "bugs em primitivas, primitivas em exploits".
- Trabalho sobre exploração de heap (jp, 2003) — como uma escrita restrita produz um vazamento de informação que revela o layout.
- Pesquisa sobre weird machines — o referencial teórico em que o artigo se apoia.
- Trabalho no kernel Linux — o programa em larga escala dos autores sobre vulnerabilidades e explorabilidade.
- Patch the Planet — o esforço de validação e divulgação voltado a mantenedores.
- Shirudo (com a Cisco) — o runtime de código aberto para testar salvaguardas temporárias.
- Plugin Daybreak e Daybreak Trusted Access — as ferramentas que o artigo oferece para varredura, investigação e teste de correções.
### Para ir além
- Grooming de heap e comportamento do layout da heap — por que overflows de heap são difíceis de tornar confiáveis, ponto de partida do artigo.
- Pontuação CVSS e métricas de explorabilidade — como a severidade é classificada e onde entram as evidências de explorabilidade.
- Address Space Layout Randomization (ASLR) — a mitigação que torna os vazamentos de informação valiosos para atacantes.

## 🔗 Conceitos
- [Agente de IA](/pt-br/concepts/ai-ml/ai-agent.md)
- [Gestão de vulnerabilidades](/pt-br/concepts/security/vulnerability-management.md)
- [Ameaça, vulnerabilidade e risco](/pt-br/concepts/security/threat-vulnerability-risk.md)
- [Classes comuns de vulnerabilidade](/pt-br/concepts/security/common-vulnerability-classes.md)
- [Primitiva de exploit](/pt-br/concepts/security/exploit-primitive.md)
