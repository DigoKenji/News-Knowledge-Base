---
type: Article Summary
title: Observando o BGP durante uma interrupção do RPKI
description: O artigo defende que falhar aberto em NotFound é o desenho mais seguro para o RPKI, mostrado por um incidente com o certificado da RIPE NCC em novembro de 2026.
resource: https://blog.cloudflare.com/bgp-during-rpki-outage
tags:
- cloud-infra
- correlated-failure
- fault-tolerance
- availability-reliability
- distributed-system
- fail-open-validation
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-25T06:47:00-03:00'
sources:
- resource: https://blog.cloudflare.com/bgp-during-rpki-outage
  title: Observing BGP during an RPKI outage
  author: Bryton Herdes and Ties de Kock
status: stable
source_url: https://blog.cloudflare.com/bgp-during-rpki-outage
source: Cloudflare
source_type: blog
published: '2026-12-18'
domain: cloud-infra
concepts:
- correlated-failure
- fault-tolerance
- availability-reliability
- distributed-system
- fail-open-validation
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/441baf74172d81b18e36c1143e35b8e9
lang: pt-br
translation_of: /notes/cloud-infra/2026-12-25-observing-bgp-during-an-rpki-outage.md
---

## 🎯 Tese central
As redes que executam a validação RPKI devem falhar aberto em rotas NotFound e devem manter o estado da validação RPKI fora dos atributos de caminho do BGP, porque um único certificado de âncora raiz ainda não válido mostrou o quanto o roteamento depende de uma única âncora de confiança.

## 🧭 Por que o autor escreveu
Em 18 de novembro de 2026, o certificado da âncora de confiança da RIPE NCC foi publicado antes de se tornar válido, e as partes confiáveis que não conseguiam lidar com isso descartaram tudo o que estava abaixo dele em seus resultados de validação. Os autores usam dados dos coletores de rotas BGP para medir o efeito disso no roteamento, e concluem que falhar aberto e manter o estado da validação fora das rotas são os desenhos corretos.

## Introdução (sem título no original)
Em 18 de novembro de 2026, algo deu errado na renovação do certificado da âncora de confiança (TA) do RPKI da RIPE NCC. A RIPE NCC é o Registro Regional da Internet (RIR) para a Europa, o Oriente Médio e partes da Ásia Central. Um artigo da RIPE Labs de Job Snijders e Tim Bruijnzeels explicou o que aconteceu e mostrou como mudanças de protocolo, ou ações dos operadores como implantar implementações diversas de validadores, poderiam ajudar em incidentes semelhantes. Os autores observam que o RPKI costuma ser discutido como ferramenta de segurança de roteamento, mas o incidente mostrou o quanto ele também se tornou importante para a estabilidade do roteamento da Internet. Este artigo analisa o que aconteceu no BGP durante o incidente.

### RPKI (Resource Public Key Infrastructure)
O RPKI é o sistema que permite às redes verificar rotas contra declarações assinadas sobre quem pode anunciar quais prefixos IP. O artigo o trata como uma ferramenta de segurança de roteamento cuja falha também pode perturbar o próprio roteamento.
> 🔎 Contexto adicional: a validação de origem de rota RPKI (ROV) marca cada rota como Valid, Invalid ou NotFound, dependendo de haver ou não uma Autorização de Origem de Rota (ROA) assinada que a cubra. Uma rota NotFound não tem nenhuma ROA que a cubra.

## Propagação das informações do RPKI para as partes confiáveis (RPs)
> 🔎 Contexto adicional: os valores marcados como "o gráfico mostra" ou "lido do gráfico" nesta nota vêm das imagens do artigo e são aproximados.

Para entender o que os autores viram no BGP, eles primeiro observaram o momento da renovação do certificado. O certificado foi assinado com um período de validade começando às 14:25:43 UTC de 18 de novembro, mas entrou no processo de publicação às 14:10:02 UTC do mesmo dia.

```text
$ openssl x509 -in ripe-ncc-ta.cer -noout -text 
Certificate:
  Data:
    Version: 3 (0x2)
    Serial Number: 301 (0x12d)
    Signature Algorithm: sha256WithRSAEncryption
    Issuer: CN=ripe-ncc-ta
    Validity
      Not Before: Nov 18 14:25:43 2026 GMT
      Not After : Feb 18 14:25:43 2027 GMT
    Subject: CN=ripe-ncc-ta
```

**O que isso faz:**
- Executa `openssl x509` no arquivo do certificado da âncora de confiança e imprime seu conteúdo completo em forma de texto.
- `Version: 3` e `Serial Number: 301 (0x12d)` identificam o certificado e seu formato.
- `Issuer` e `Subject` são ambos `CN=ripe-ncc-ta`, o que marca o certificado como um certificado raiz autoemitido.
- `Not Before: Nov 18 14:25:43 2026 GMT` é o momento em que o certificado se torna válido, que é o carimbo de tempo que os autores comparam com o horário de publicação acima.
- `Not After: Feb 18 14:25:43 2027 GMT` é o fim do período de validade.

Isso significa que ele ficou visível para as partes confiáveis por até 15 minutos *antes* de se tornar válido.

### Processo de publicação
O processo de publicação tem várias etapas antes que os objetos RPKI fiquem visíveis para os roteadores. O diagrama do artigo mostra a configuração da RIPE NCC: o software da CA envia objetos para servidores de publicação em dois data centers mais um fora da rede da RIPE NCC, e via NFS para um servidor rsync. Balanceadores de carga e uma CDN então os servem ao software das partes confiáveis (como Routinator ou rpki-client) via HTTPS (RRDP, TCP/443) ou rsync (TCP/873).

### Parte confiável (RP)
Uma parte confiável começa seu processo de validação baixando o certificado da TA de cada âncora de confiança. O certificado da TA está disponível em uma URL conhecida indicada no arquivo Trust Anchor Locator (TAL). Para a RIPE NCC, esta é uma URL HTTPS, com rsync como alternativa.
> 🔎 Contexto adicional: uma parte confiável é o software que baixa e valida os dados do RPKI e depois alimenta os roteadores com os resultados. O TAL é o pequeno arquivo que informa a esse software onde buscar o certificado da âncora de confiança e sua chave pública.

### Comportamento em caso de falha de busca (RFC 9286)
Quando um manifesto é inválido ou incompleto em outra parte do RPKI, a RP deve continuar usando o manifesto mais recente que validou, junto com todos os objetos listados nele. Esse é o comportamento de "failed-fetch" definido na RFC 9286. O certificado da TA era o único objeto no RPKI para o qual nenhum comportamento desse tipo havia sido definido. Como ele fica na raiz da árvore, um problema com ele remove **tudo** o que está abaixo dessa âncora de confiança do resultado da validação.

> ❌ **Anti-padrão — falha rígida na raiz:** uma RP descarta a âncora de confiança inteira quando o certificado dela não pode ser usado, por exemplo quando ainda não é válido. **Por que as pessoas fazem isso:** o artigo não diz; os padrões simplesmente não tinham uma regra de failed-fetch para certificados de TA. **Consequência:** todos os objetos abaixo dessa âncora de confiança desaparecem da validação, como aconteceu em 18 de novembro. **Correção:** implementar as salvaguardas de desempate da RFC 10097, descritas a seguir no artigo.

### Certificado da âncora de confiança e rebaixamento de transporte
Nos padrões iniciais do RPKI, apenas o rsync era usado para buscar essas URLs. Isso deixava a porta aberta para atacantes trocarem um certificado por outro. O HTTPS foi adicionado em 2019 (RFC 8630), mas atacantes ainda podem forçar um rebaixamento para rsync.
> ❌ **Anti-padrão — rsync como alternativa para âncoras de confiança:** uma RP aceita qualquer transporte que o atacante force, incluindo o rsync. **Por que as pessoas fazem isso:** o artigo não dá motivo; o rsync era o transporte original e o único. **Consequência:** um atacante pode substituir um certificado. **Correção:** o artigo não indica uma correção completa. Ele observa que o HTTPS existe (RFC 8630), mas que um rebaixamento para rsync ainda é possível.

### Ataques de repetição e a RFC 10097
O risco representado por um certificado de âncora de confiança inválido foi divulgado aos desenvolvedores de RPs em fevereiro de 2022, junto com mitigações. Esse trabalho levou à RFC 10097, publicada em 18 de novembro, exatamente no dia do incidente. A RFC 10097 define regras de desempate que mitigam dois riscos: um ataque de repetição envolvendo um certificado antigo, e certificados ainda não válidos quebrando a validação do RPKI. A forma como as RPs reagiram em 18 de novembro dependeu de terem ou não implementado essas salvaguardas.
> 🔎 Contexto adicional: um ataque de repetição reutiliza um objeto antigo e legitimamente assinado no lugar de um mais novo, de modo que o atacante faz o sistema voltar a dados desatualizados.

### Medindo quais partes confiáveis foram afetadas
Para estimar quantas RPs foram afetadas, os autores usaram os logs de acesso do certificado da âncora de confiança. O número de partes confiáveis que buscavam o novo certificado, ainda não válido, cresce com o tempo. Eles também podem ver quando essas RPs voltaram a baixar o certificado, o que indica quando teriam recuperado os Validated ROA Payloads (VRPs) da RIPE NCC. O gráfico do artigo mostra essa contagem subindo após a publicação, atingindo o pico por volta do momento em que o certificado se tornou válido, e depois caindo com uma longa cauda.

Os autores compararam isso com a saída de validadores que já monitoravam para outros dois projetos, RPKI flutter e ReRPKI (medições de tempo de resposta a mudanças de ROA da TU Dresden), e constataram que os períodos afetados coincidiam com a janela vista nos logs do servidor web.

### Routinator e rpki-client
Outras implementações de partes confiáveis também podem ter sido afetadas, mas os autores se concentram no Routinator. O Routinator tem a maior participação de mercado e ainda não havia implementado a RFC 10097 na época do incidente. O segundo mais amplamente implementado, o rpki-client, havia sido corrigido desde a versão 9.1, lançada em junho de 2024.

Como resultado, quando o Routinator não conseguiu obter um certificado válido de TA da RIPE em 18 de novembro, a validação do RPKI quebrou para muitas redes que usam o software.

> ❌ **Anti-padrão — dependência de um único validador dominante:** muitas redes dependem do mesmo software validador, então uma lacuna de uma implementação afeta todas de uma vez. **Por que as pessoas fazem isso:** o artigo não diz; ele apenas observa que o Routinator tem a maior participação de mercado. **Consequência:** em 18 de novembro, a validação do RPKI quebrou para muitas redes ao mesmo tempo. **Correção:** implantar implementações diversas de validadores, como sugere o artigo da RIPE Labs.

## O impacto no BGP
Os autores analisaram dados BGP de todos os coletores do Routing Information Service (RIS). Para reconstruir quais peers estavam ativos, eles processaram cada mensagem BGP de todos os peers, incluindo mensagens de notificação e de mudança de estado. Os arquivos de atualização do RouteViews não contêm esses tipos de mensagem, então a análise usa apenas os feeds do RIPE RIS. Ela também usa apenas sessões BGP que foram estáveis durante todo o dia, para reduzir o ruído.

Os autores usaram um snapshot dos VRPs de antes do incidente para determinar o estado de validação de origem de rota RPKI (RPKI-ROV) dos prefixos ao longo do dia. Eles esperavam duas coisas para os prefixos cobertos por ROAs da CA da RIPE:
1. Rotas que antes eram RPKI *Invalid* passariam para o estado *NotFound*.
2. Rotas que antes eram RPKI *Valid* passariam para o estado *NotFound*.

### Prefixos RPKI Invalid tornando-se visíveis
Durante o incidente, algumas rotas antes Invalid tornaram-se visíveis para redes que dependiam de validadores que ainda não haviam implementado a RFC 10097.

O primeiro gráfico mostra o número de anúncios inválidos (pares prefixo mais origem) e o número de caminhos que o RIS vê até eles. Milhares de prefixos Invalid adicionais tornaram-se subitamente visíveis para os coletores de rotas do RIS. Lido do gráfico, as rotas Invalid visíveis sob a âncora de confiança da RIPE NCC subiram de cerca de 22.000 para cerca de 26.000, e os caminhos até elas de cerca de 70.000 para cerca de 255.000, enquanto as rotas Invalid sob outras âncoras de confiança permaneceram estáveis em cerca de 16.000.

Os autores também investigaram por que os prefixos eram Invalid, em termos do AS de origem ou do maxLength das ROAs. O texto diz que muitos desses prefixos são originados com o AS de origem BGP *correto*, mas com um maxLength *incorreto*.
> 🔎 Contexto adicional: o maxLength de uma ROA limita quão específico (quão longo, em termos de prefixo) um anúncio pode ser e continuar válido; assim, um maxLength errado torna Invalid um anúncio originado corretamente.

Alguns desses anúncios podem ser uma tentativa de engenharia de tráfego entre redes. Normalmente não se propagariam além, mas sem as VRPs relevantes poderiam se propagar. Outros podem simplesmente ser anúncios acidentais que a ROA que os cobre normalmente tornaria Invalid. Em todo caso, o processamento de Invalid estava quebrado durante o incidente, e muitos outros prefixos tornaram-se visíveis, quando normalmente ficariam ocultos do BGP. Os autores chamam isso de efeito colateral esperado de falhar aberto com o RPKI-ROV.

### Perda de visibilidade e churn para prefixos RPKI Valid
Os autores queriam entender a mudança de *Valid* para *NotFound*. Poderia-se supor que o roteamento não deveria mudar de forma alguma, porque os prefixos já são alcançáveis nos dois estados, já que o RPKI-ROV está em um estado permanente de implantação parcial. Eles testaram duas perguntas:
1. Algum prefixo antes Valid tornou-se inalcançável ao entrar no estado NotFound? Isso significaria que alguns provedores rejeitam prefixos NotFound em seus filtros voltados para clientes, em vez de aceitar tanto Valid quanto NotFound.
2. Houve aumento do churn de BGP envolvendo prefixos antes Valid? O churn de UPDATE pode ser causado quando uma rede marca o estado RPKI nos anúncios eBGP como atributos de caminho, como communities, e os prefixos mudam entre estados RPKI. O artigo observa que essa prática é desencorajada pela RFC 10102.
> 🔎 Contexto adicional: uma BGP community é uma tag anexada a uma rota, e eBGP é a sessão BGP entre redes diferentes. Atributos de caminho viajam com a rota, então uma tag definida por uma rede é vista por todas as redes pelas quais a rota passa.

O volume total de UPDATEs de BGP durante o incidente esteve muito acima da carga das horas vizinhas e muito acima do volume usual dos 10 dias antes e depois. Esses UPDATEs incluem prefixos Invalid, Valid e NotFound, então incluem a convergência em torno de prefixos Invalid que passaram a NotFound e se tornaram visíveis, e o [path hunting](https://blog.cloudflare.com/going-bgp-zombie-hunting) subsequente para rotas recém-visíveis, à medida que as redes atualizavam seus VRPs.

Olhando apenas para prefixos Valid, os autores constataram que alguns prefixos antes Valid tinham ficado invisíveis, o que significa que uma rede upstream os filtrou porque rejeita rotas no estado NotFound. Para encontrá-los, eles buscaram rotas visíveis uma hora antes do incidente que desapareceram durante ele. No máximo 85 prefixos Valid tornaram-se invisíveis ao entrar no estado NotFound. O gráfico situa esse pico por volta das 14:35 UTC, com quase todos os prefixos de volta por volta das 15:05.

> ❌ **Anti-padrão — rejeitar rotas NotFound:** uma rede upstream filtra rotas cujo estado RPKI é NotFound e aceita apenas as Valid. **Por que as pessoas fazem isso:** o artigo não dá o motivo. **Consequência:** no máximo 85 prefixos antes Valid desapareceram da visão durante o incidente. **Correção:** aceitar rotas Valid e NotFound. O artigo explica que rejeitar NotFound é arriscado, porque uma falha do RPKI, ou algo tão simples quanto sessões RTR (RPKI-to-Router) caindo nos roteadores, derrubaria o tráfego dos clientes. A maioria dos operadores não está disposta a correr esse risco, e falhar aberto com NotFound é a prática mais comum.
> 🔎 Contexto adicional: uma sessão RTR transporta dados RPKI validados do validador para os roteadores. Se ela cai, um roteador perde seus dados validados, e um roteador que rejeita rotas NotFound então perde rotas que de outra forma manteria.

Olhando especificamente para os UPDATEs de BGP que alteram as tags de community de estado RPKI em prefixos antes Valid, os autores constataram um nível surpreendentemente alto de churn. Na primeira onda (vermelha), os prefixos perdem a community BGP que algumas redes usam para representar um estado RPKI Valid. Na segunda onda (azul), os prefixos recuperam as communities quando voltam a ser Valid. O gráfico mostra um pico de cerca de 497.000 atualizações por minuto na primeira onda e cerca de 452.000 na segunda.

Os autores conseguiram atribuir parte dessas atualizações às redes que as definiam, mostradas em um gráfico por número de AS e pelo horário de seus UPDATEs. Os dois maiores são AS35280 (F5) e AS51706 (o route server do France-IX Paris), com cerca de 770.000 e 710.000 rotas alteradas, e vários dos outros também são route servers de pontos de troca de tráfego. O artigo chama isso de exemplo perfeito de redes armazenando o estado de validação RPKI no BGP, o que cria churn desnecessário.

> ❌ **Anti-padrão — armazenar o estado de validação RPKI em communities BGP:** uma rede marca cada rota com o resultado da sua validação RPKI e propaga a rota marcada para vizinhos externos. **Por que as pessoas fazem isso:** o artigo não dá o motivo. **Consequência:** cada mudança de estado RPKI, mesmo uma que não deveria causar mudança de roteamento, envia mensagens UPDATE pela Internet. **Correção:** seguir a RFC 10102 (BCP 250) e parar de armazenar o estado RPKI em rotas propagadas para vizinhos eBGP.

## Lições aprendidas
Os autores já analisaram como implementar a RFC 10097 e implantar implementações diversas de validadores podem reduzir os efeitos de incidentes semelhantes. O incidente também ensina lições sobre filtragem de rotas BGP durante uma interrupção do RPKI.

Os prefixos RPKI Invalid cobertos pela CA da RIPE que vieram à tona mostram o valor real do RPKI-ROV. As redes são protegidas pelo RPKI, e erros de origem ou tentativas maliciosas de sequestro ficam ocultos das redes que validam rotas. Neste incidente, os prefixos Invalid tornaram-se mais amplamente visíveis como prefixos NotFound, que a maioria das redes aceita, como projetado durante uma interrupção do RPKI.

Para os prefixos BGP que se tornaram totalmente invisíveis, os autores dizem que falhar aberto ainda é a forma mais segura de implementar a validação baseada em RPKI. Se o resultado da validação de um prefixo for NotFound, o prefixo deve ser aceito e não rejeitado, porque isso evita uma interrupção completa de prefixos que entram no estado NotFound. Para evitar essa interrupção, as redes devem falhar aberto ao executar o RPKI-ROV, aceitando prefixos RPKI Valid **e** NotFound.

Armazenar estados de validação RPKI em atributos BGP transitivos, como communities, é prejudicial ao roteamento da Internet. Durante este incidente, prefixos que passaram de Valid para NotFound deveriam ter causado zero churn. Como algumas redes marcaram o estado de validação no BGP e propagaram essas rotas para fora, houve muito churn desnecessário. Os autores recomendam que as redes sigam a RFC 10102 (BCP 250) e parem de armazenar o estado RPKI em rotas propagadas para vizinhos eBGP.

### Validação fail-open
A regra do artigo: aceitar prefixos Valid e NotFound ao executar o RPKI-ROV, para que uma falha do validador não se transforme em uma interrupção para o prefixo.

## 🧠 Modelos mentais
### Falhar aberto em NotFound
**O modelo:** um validador que não consegue dar uma resposta definitiva não deve transformar "desconhecido" em "inalcançável". Como NotFound significa ausência de ROA cobrindo, uma falha do validador pode produzir NotFound para prefixos perfeitamente legítimos.
**Como aplicar:** aceite rotas Valid e NotFound em seus filtros. Reserve a rejeição para resultados que você possa provar errados, e não bloqueie por NotFound.

### Último estado conhecido bom (failed-fetch)
**O modelo:** quando um objeto recém-buscado está quebrado, continue usando a versão mais recente que validou, junto com tudo o que estiver listado nela.
**Como aplicar:** verifique onde seus próprios pipelines substituem um artefato que funcionava por um quebrado, e decida o que o sistema deveria continuar servindo no lugar. O comportamento da RFC 9286 é a referência para manifestos RPKI, e o artigo diz que o certificado da TA não tinha essa regra.

### Raio de impacto de uma raiz
**O modelo:** a âncora de confiança fica na raiz da árvore RPKI. Uma falha ali remove tudo o que está abaixo dela de uma vez, e não um objeto por vez.
**Como aplicar:** para qualquer raiz de confiança compartilhada, descubra o que desaparece quando ela falha e se existe uma regra de contingência para isso.

## 🔑 Principais conclusões
- Em 18 de novembro de 2026, o certificado da âncora de confiança da RIPE NCC entrou em publicação às 14:10:02 UTC, antes do início de sua validade às 14:25:43 UTC, então as partes confiáveis podiam vê-lo até 15 minutos antes.
- Nenhum comportamento de failed-fetch estava definido para certificados de âncoras de confiança, então uma RP que não conseguia usar o novo certificado perdia tudo abaixo da âncora de confiança. A RFC 10097, publicada no dia do incidente, adiciona regras de desempate para esse caso.
- O Routinator, com a maior participação de mercado, não havia implementado a RFC 10097, então a validação do RPKI quebrou para muitas redes que o usam. O segundo validador mais amplamente implementado, o rpki-client, havia sido corrigido desde a versão 9.1 (junho de 2024).
- Milhares de prefixos Invalid adicionais tornaram-se visíveis, muitos por causa de um AS de origem correto com um maxLength incorreto. Isso é um efeito colateral esperado de falhar aberto.
- No máximo 85 prefixos antes Valid tornaram-se invisíveis porque algumas redes upstream rejeitam rotas NotFound. A maioria dos operadores aceita NotFound, e os autores dizem que falhar aberto é a abordagem mais segura.
- Armazenar o estado RPKI em communities BGP causou churn desnecessário de UPDATE pela Internet, o que a RFC 10102 (BCP 250) desencoraja.

## 🏛️ Para o Kenji
*Interpretação, não dos autores:* No trabalho de um arquiteto, o mesmo padrão se aplica a qualquer raiz de confiança compartilhada (certificados, provedores de identidade, chaves de assinatura) cuja falha remove tudo o que depende dela, e a qualquer validador que precise decidir entre falhar aberto e falhar fechado. Uma pergunta que isso levanta: para nossas próprias raízes de confiança e caminhos de validação, qual é a contingência quando a raiz fica temporariamente indisponível, e ela também mantém metadados que outros sistemas então propagariam?

## 📚 Plano de leitura
### Do artigo
- [RFC 10097](https://www.rfc-editor.org/info/rfc10097/) — as regras de desempate que mitigam falhas de repetição e de certificados ainda não válidos.
- [RFC 10102](https://www.rfc-editor.org/info/rfc10102/) — por que o estado RPKI não deve ser armazenado em rotas enviadas a vizinhos eBGP.
- [RFC 9286](https://www.rfc-editor.org/info/rfc9286/) — o comportamento de failed-fetch que protege os manifestos RPKI.
- [RFC 8630](https://www.rfc-editor.org/info/rfc8630/) — o transporte HTTPS para certificados de âncoras de confiança, e por que rebaixamentos para rsync continuam possíveis.
- [Artigo da RIPE Labs de Job Snijders e Tim Bruijnzeels](https://labs.ripe.net/author/job/engineering-for-continuity-in-rpki-certification/) — o relato da própria RIPE NCC sobre o incidente e as medidas de resiliência propostas.
- [Routinator](https://nlnetlabs.nl/projects/routinator/about/) — o validador com a maior participação de mercado, que ainda não havia implementado a RFC 10097.
- [rpki-client](https://www.rpki-client.org/) — o segundo validador mais amplamente implementado, corrigido desde a versão 9.1.
- [Apresentação do RPKI flutter](https://ripe89.ripe.net/presentations/76-rpki-flutter-ripe89-emileaben.pdf) — uma das iniciativas de monitoramento de validadores com as quais os autores compararam.
- [ReRPKI](https://rerpki.rpki.net/) — medições de tempo de resposta a mudanças de ROA da TU Dresden.
- [RIPE RIS](https://www.ripe.net/analyse/internet-measurements/routing-information-service-ris/) — os dados dos coletores de rotas sobre os quais a análise BGP é construída.
- [Path hunting e zombie hunting no BGP](https://blog.cloudflare.com/going-bgp-zombie-hunting) — o comportamento de convergência que os autores observaram para rotas recém-visíveis.
- [Visão geral do RPKI da RIPE](https://www.ripe.net/manage-ips-and-asns/resource-management/rpki/what-is-rpki/) — contexto sobre o que é o RPKI.
- [Validação de origem BGP](https://www.ripe.net/manage-ips-and-asns/resource-management/rpki/bgp-origin-validation/) — como o RPKI é aplicado às decisões de roteamento.
- [Engenharia de tráfego entre redes (NANOG 98)](https://nanog.org/events/nanog-98/content/5843/) — a prática de engenharia de tráfego que os autores mencionam para alguns anúncios Invalid.
### Para ir além
- Validação de origem de rota RPKI (ROV) — os estados Valid, Invalid e NotFound, e por que os operadores escolhem falhar aberto.
- Communities e atributos de caminho do BGP — por que marcar rotas com estado local espalha o churn para além da rede que a definiu.
- Âncoras de confiança e design fail-open versus fail-closed — padrões gerais para raízes de confiança compartilhadas.

## 🔗 Conceitos
- [Falha correlacionada](/pt-br/concepts/backend-systems/correlated-failure.md)
- [Tolerância a falhas e redundância](/pt-br/concepts/backend-systems/fault-tolerance.md)
- [Disponibilidade e confiabilidade](/pt-br/concepts/backend-systems/availability-reliability.md)
- [Sistema distribuído](/pt-br/concepts/backend-systems/distributed-system.md)
- [Validação fail-open](/pt-br/concepts/backend-systems/fail-open-validation.md)
