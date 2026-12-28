---
type: Article Summary
title: Um framework para anonimizar dados não estruturados
description: A Meta reduz a identificabilidade de dados de texto para treinamento com um pipeline de seis etapas e, depois, certifica o risco residual de reidentificação
  contra um limite de 1%.
resource: https://engineering.fb.com/2026/12/16/security/a-framework-for-anonymizing-unstructured-data
tags:
- data
- fine-tuning
- large-language-model
- llm-as-a-judge
- model-evaluation
- threat-modeling
- threat-vulnerability-risk
- ai-security
- least-privilege
- data-governance-quality
- security-controls
- k-anonymity
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-24T06:47:00-03:00'
sources:
- resource: https://engineering.fb.com/2026/12/16/security/a-framework-for-anonymizing-unstructured-data
  title: A Framework for Anonymizing Unstructured Data
  author: Engineering at Meta
status: stable
source_url: https://engineering.fb.com/2026/12/16/security/a-framework-for-anonymizing-unstructured-data
source: Meta Engineering
source_type: blog
published: '2026-12-17'
domain: data
concepts:
- fine-tuning
- large-language-model
- llm-as-a-judge
- model-evaluation
- threat-modeling
- threat-vulnerability-risk
- ai-security
- least-privilege
- data-governance-quality
- security-controls
- k-anonymity
- agent-memory
- generative-models
selected_by: discovery
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/440baf74172d815b984ad768342fafbb
lang: pt-br
translation_of: /notes/data/2026-12-24-a-framework-for-anonymizing-unstructured-data.md
---

## 🎯 Tese central
Texto não estruturado não pode ser anonimizado com precisão perfeita, então a Meta o transforma para reduzir a identificabilidade e depois comprova, com um teste medido e baseado em invasor, que a reidentificação é muito improvável.

## 🧭 Por que o artigo foi escrito
A Meta quer que seus modelos generativos aprendam com posts de usuários, como perguntas em grupos do Facebook, mas esses posts costumam conter detalhes pessoais de quem postou, de seus amigos e de suas famílias, que os modelos não deveriam aprender. Os padrões do setor para anonimização foram criados para tabelas estruturadas, não para texto livre, imagens, áudio e vídeo. Se a tese do framework se sustentar, os dados de treinamento podem ser certificados contra um critério mensurável, em vez de serem limpos por remoções ad hoc.

## Introdução (abertura, sem título no artigo)
A postagem abre com um resumo em três pontos: anonimizar dados não estruturados é difícil para o setor; a Meta construiu transformações que tornam a reidentificação muito improvável, seja por um invasor externo, seja por tentativas internas de reverter o processo; e a postagem explica por que as técnicas foram criadas, como funcionam e como vão continuar melhorando.

A motivação é o objetivo da Meta de uma "superinteligência pessoal" que funcione para todos. Isso exige modelos que lidem com mais idiomas e dialetos regionais, e que deem suporte a agentes como o [Muse](https://muse.ai/). Parte dos dados de treinamento mais eficazes vem dos apps da Meta, incluindo posts de grupos do Facebook com perguntas do dia a dia, desde como consertar um carro barulhento até como escolher presentes adequados para cada idade.

A restrição central da postagem aparece em negrito no original: **"Só queremos que nossos modelos aprendam padrões úteis desses dados, não detalhes pessoais dos nossos usuários."** Ao longo de mais de dois anos, a Meta desenvolveu técnicas para encontrar e remover informações de identificação pessoal (PII) antes do treinamento. Esta postagem trata de uma delas, um framework para *anonimização de dados não estruturados*, e dos trade-offs de aplicá-lo caso a caso.

## O que é anonimização de dados não estruturados?
Em muitas leis de privacidade, anonimizar significa transformar os dados de modo que uma pessoa não possa mais ser identificada por nenhum meio razoavelmente provável de ser usado, seja a partir dos próprios dados, seja combinados com outras informações disponíveis. A anonimização é consolidada em saúde e em finanças, mas a maioria das técnicas padrão pressupõe dados estruturados, como planilhas de folha de pagamento, tabelas de censo ou registros de clínicas.

### Dados não estruturados
Dados não estruturados são texto livre, imagens, áudio e vídeo, que é o que as plataformas da Meta armazenam. Seus atributos identificadores são mais variados, mais difíceis de detectar em escala e podem depender de um contexto não óbvio escondido no conteúdo. Por isso, não podem ser anonimizados com 100% de precisão; é preciso medir para mostrar que um invasor com acesso aos dados transformados não encontraria, de forma razoável, nenhuma PII.

### As duas partes do framework
O framework da Meta tem duas partes: (a) um conjunto de transformações que reduzem a identificabilidade mantendo os padrões úteis, e (b) um framework de medição que estima quão robusta é a saída à reidentificação após a transformação.

## O que é o framework e como ele funciona?
> 🔎 Contexto adicionado: as fórmulas desta nota foram transcritas das imagens de equações do artigo; as demais figuras são descritas a partir do texto ao redor.

O framework é um processo de seis etapas. Sua forma exata varia por tipo de dado e deve evoluir com a IA. O artigo foca em texto:

1. Remover metadados estruturados
2. Detectar possíveis identificadores
3. Avaliação de risco de identificabilidade
4. Remover ou substituir informações identificáveis
5. Medir a identificabilidade residual
6. Isolar (ring-fence) os dados anonimizados

### Remover metadados estruturados
Antes de qualquer texto ser transformado, toda informação estruturada que possa vincular o conteúdo a uma conta é removida, como nomes ou IDs de conta no Instagram ou no Facebook. O que sobra é conteúdo não estruturado, sem nenhum vínculo com os sistemas da Meta. Isso impede que mapeamentos internos de IDs ou outros metadados liguem os dados transformados a quem postou ou a outros usuários.

### Detectar possíveis identificadores
O conteúdo é varrido em busca de qualquer coisa que possa ajudar a identificar uma pessoa. **Identificadores diretos** identificam alguém sozinhos (nomes completos, números de telefone, endereços de e-mail). **Identificadores indiretos** não identificam sozinhos, mas podem identificar em combinação ou em contexto (nomes parciais, localizações imprecisas, datas de nascimento, idades). O exemplo do artigo marca oito identificadores diretos, além de indiretos como idade, empregador e localização imprecisa.

A detecção combina soluções de ML e soluções baseadas em LLM. A principal ferramenta interna é o **Privacy Named Entity Recognition (PriNER)**, um modelo [GLiNER](https://arxiv.org/abs/2311.08526) ajustado, com um backbone [mmBERT](https://arxiv.org/abs/2509.06888) (um modelo somente-encoder treinado em mais de 1.800 idiomas), que rotula trechos exatos de texto potencialmente identificador. Como lê o contexto ao redor, consegue decidir se um trecho corresponde a um identificador, em vez de apenas casar padrões fixos como formatos de número de telefone, e exige menos computação do que a inferência de um LLM.

Os dados de treinamento misturam texto real anotado por humanos com exemplos sintéticos, de modo que identificadores raros, como números de passaporte e de Social Security, são cobertos. Hoje a solução detecta 31 tipos granulares de identificadores em 63 idiomas, agrupados assim:

* **Nomes e dados de contato:** nomes completos; endereços de e-mail; números de telefone.
* **Contas e autenticação:** identificadores de produtos Meta; nomes de usuário e handles não Meta; segredos de autenticação (senhas, chaves de API, tokens de acesso).
* **Identificadores governamentais:** números de carteira de motorista; documentos emitidos pelo governo; números de identificação fiscal individual; números de passaporte; números de registro de residência (RRNs); números de Social Security.
* **Identificadores financeiros:** números de conta bancária; números de cartão de pagamento; códigos de roteamento bancário; identificadores de criptomoedas; IBANs.
* **Dispositivos e redes:** endereços IP; endereços MAC; IMEIs; MINs; UDIDs.
* **Endereços e veículos:** endereços postais; localizações GPS; placas de veículos; VINs.
* **Detalhes pessoais:** nomes parciais; idades; datas de nascimento.
* **Localizações gerais e detalhes de veículos:** localizações imprecisas, como uma cidade; identificadores gerais de veículo, como marca ou modelo.

Em conteúdo real de usuários do Facebook e do Instagram, o PriNER tem desempenho igual ou superior ao das principais ferramentas de detecção de identificadores na maioria dos idiomas e casos de uso. Ele faz parte de um sistema maior: uma versão ajustada do [OpenAI Privacy Filter (OPF)](https://openai.com/index/introducing-openai-privacy-filter/) treinada com dados da Meta, bibliotecas internas de expressões regulares e detectores baseados em LLM, combinados por tipo de dado e avaliados continuamente.

> ❌ **Anti-padrão — detecção apenas por padrões:** usar expressões regulares fixas como único detector. **Por que as pessoas fazem isso:** padrões são baratos, determinísticos e fáceis de auditar. **Consequência:** o detector não consegue usar o contexto para decidir se um trecho é um identificador, que é justamente a capacidade que o artigo atribui ao PriNER. **Correção:** usar um modelo de rotulação de trechos sensível ao contexto e tratar as expressões regulares como um sinal entre vários, como faz a Meta.

### Avaliação de risco de identificabilidade
Uma detecção só é útil se estiver correta, então cada uma é verificada. Há falsos positivos: o nome de um lugar público pode conter um nome de pessoa, como em "Aéroport de Paris-Charles de Gaulle". Algumas PII não identificam ninguém sozinhas, como um primeiro nome comum como "John" ou "um médico em Nova York".

A regra prática é que, se a combinação de identificadores puder reduzir alguém a **menos de 100 pessoas**, um identificador deve ser removido ou substituído. O limite foi escolhido para se alinhar à k-anonimidade em dados estruturados. O texto do artigo diz "menos de 100", enquanto a legenda da figura diz "alto risco = tamanho do grupo ≤ 100". Esta nota segue o texto; o caso limite de exatamente 100 é ambíguo na fonte.

Identificadores diretos, como nomes e dados de contato, sempre exigem remediação. Local de residência e emprego podem identificar uma pessoa em combinação, então também precisam de remediação. Depois que esses são removidos, detalhes genéricos como "Houston" e "34" podem permanecer. O framework também isenta informações que são públicas por natureza: (a) figuras públicas em contexto público, quando não há informação privada sobre elas, (b) mídia pública amplamente disponível, e (c) empresas. Se essa informação já é pública fora das plataformas da Meta, ela pode permanecer. O artigo cita detalhes de tribunais e clubes, incluindo endereço, telefone e e-mail, como informação pública de negócios.

A verificação é inerentemente imprecisa, porque tamanhos exatos de população para combinações abertas não podem ser medidos. Por isso a Meta usa LLMs para estimar o tamanho do grupo a partir do conteúdo completo e afirma que isso precisa ser testado continuamente em avaliações offline.

> ❌ **Anti-padrão — redigir tudo o que for detectado:** tratar todo trecho detectado como identificador, incluindo primeiros nomes comuns e nomes de lugares públicos. **Por que as pessoas fazem isso:** buscar recall perfeito parece seguro. **Consequência:** o artigo alerta que a sobrecorreção substitui entidades que não precisavam ser substituídas e reduz a utilidade dos dados para treinamento. **Correção:** aplicar o teste de tamanho de grupo e a isenção de informação pública antes de remediar.

### Remover ou substituir informações identificáveis
Informações marcadas como de alto risco normalmente são substituídas por dados sintéticos, embora também possam ser apagadas ou redigidas. A substituição é preferida porque mantém os dados realistas para treinamento e, se um pouco de PII escapar da avaliação, ela fica escondida entre valores sintéticos. Nenhuma PII real conhecida é usada como substituto, então qualquer sobreposição com pessoas reais é coincidência. Depois da substituição, o mapeamento de volta ao original é excluído, para que a mudança não possa ser revertida.

A substituição deve manter os padrões originais. Um nome masculino não pode virar um nome feminino, e a substituição não pode introduzir um erro factual que alimentaria desinformação no treinamento. As substituições são avaliadas em quatro eixos de qualidade:

| Eixo | O que é verificado | Por que importa |
| --- | --- | --- |
| Preservação de contexto | A substituição combina com o cenário; um endereço em Lagos continua com cara de Lagos, e "meu médico" não vira "meu professor". | A deriva para padrões genéricos impede que um modelo aprenda padrões regionais, idiomas e contextos culturais diversos. |
| Consistência semântica | Referências à mesma pessoa mudam juntas: nome, apelido, nome de usuário, pronomes. | Substituição inconsistente torna o texto sem sentido. |
| Factualidade | Datas, idades e lugares permanecem coerentes; fatos conhecidos não são trocados por fatos errados. | A anonimização deve remover quem alguém é, não corromper o que é publicamente conhecido. |
| Coerência | Gramática e tom permanecem intactos; um número de telefone ainda parece um número de telefone. | Texto mutilado aparece depois como saída travada ou malformada. |

> ❌ **Anti-padrão — substituição trecho a trecho:** substituir cada trecho detectado de forma independente. **Por que as pessoas fazem isso:** é o pipeline mais simples de construir. **Consequência:** o nome, o apelido e os pronomes de uma pessoa deixam de concordar, o que falha no eixo de Consistência semântica. **Correção:** agrupar todas as referências à mesma entidade e substituí-las juntas.

### Medir a identificabilidade residual
As quatro primeiras etapas são imperfeitas. Detectores perdem identificadores, LLMs erram em casos de borda, e substituições podem deixar algo passar ou produzir falsificações óbvias. Um teste independente verifica, então, que o **Risco Residual de Identificabilidade (RIDR)** esteja abaixo de um limite. O raciocínio tem duas partes: qualquer informação identificável que sobre torna os dados menos anônimos, e quanto mais ela estiver escondida entre informações falsas, mais segura ela está. Um conjunto de dados é considerado anônimo quando os identificadores reais restantes são raros o bastante, ou a proporção de falsos para reais é alta o bastante, para que encontrar até uma pessoa custe a um invasor muito mais do que vale a pena.

#### O modelo de invasor motivado
O RIDR modela como um invasor motivado pesquisaria os dados e com que frequência teria sucesso. O modelo é deliberadamente forte. O invasor tem o conjunto de dados anonimizado inteiro, quer identificar o maior número possível de pessoas reais e sabe que parte das informações é fabricada, mas não sabe qual. Seu comportamento é modelado assim:

* **Ordem:** sem nenhum sinal para priorizar, ele escolhe registros ao acaso e lê cada um por completo.
* **Tecnologia:** usa um LLM de fronteira, não revisão manual.
* **Julgamento:** para cada candidato, decide se é real ou uma substituição. Ambas as etapas são imperfeitas; ele deixa passar algumas informações reais e confunde algumas falsificações com dados reais.
* **Verificação:** tudo o que for julgado real precisa ser corroborado de fora do conjunto de dados, o que custa tempo ou dinheiro. Uma verificação que falha também é paga.
* **Paciência:** dentro de um registro, tolera apenas certo número de verificações falhas antes de passar adiante. No conjunto como um todo, abandona o ataque se a maioria dos registros se revelar falsa.
* **Detecção:** detecta todos os identificadores, reais ou falsos, e nunca marca outra coisa. O artigo chama isso de irrealista, mas conservador.

O escopo escolhido é um ataque em escala, com acesso razoável a fontes externas amplamente disponíveis, por um invasor que não é um investigador especializado, tem recursos finitos, não tem alvos predefinidos e depende principalmente de buscar identificadores, e não de inferir a partir do estilo de escrita. A Meta acredita que dados robustos a esse modelo muito provavelmente também são robustos a outros ataques, e planeja testar essa hipótese e ajustar o modelo. O artigo também observa que este é um dos vários modelos de invasor que poderia testar.

#### Medição do risco residual
O RIDR é o número de documentos identificáveis que o invasor encontra antes de esgotar a paciência, como proporção do conjunto de dados inteiro:

```text
RIDR = Extractable Prevalence × min(1, P / Patience Burn Rate)
```

Suas partes são:

* **Extractable Prevalence:** a fração de registros em que um invasor, examinando cada um, encontraria registros identificáveis.
* **Patience Burn Rate:** a fração de registros em que o invasor precisa gastar tempo e dinheiro caros verificando algo julgado real que se revela falso.
* **P:** a paciência máxima do invasor, expressa como fração do conjunto de dados. P = 20% significa que ele desiste quando tiver desperdiçado esforço de verificação em 20% dos registros.
* **A função min:** limita o efeito de P quando não há informação falsa suficiente para esgotar a paciência do invasor. Com P = 20%, mas uma taxa de consumo de apenas 10%, o invasor acabaria percorrendo o conjunto de dados inteiro.

#### Desdobrando a fórmula
Extractable Prevalence é a probabilidade média de extrair uma identidade real de um documento, e Patience Burn Rate é a probabilidade média de que um documento consuma paciência. Um documento pode conter várias identidades, e cada uma precisa de sua própria tentativa de verificação. O invasor tolera k tentativas falhas dentro de um documento antes de passar para o seguinte.

* **Pextract** é a chance de um documento render uma identidade real antes de k falhas.
* **Pburn** é a chance de todas as k tentativas falharem.
* **Pattempt** é a probabilidade de que um documento dispare pelo menos uma tentativa, correta ou não.
* **Pyield** é a probabilidade de que uma tentativa tenha sucesso.

```text
P_extract = P_attempt × [1 − (1 − P_yield)^k]
P_burn    = P_attempt × (1 − P_yield)^k
```

Estes são modelados como uma *corrida de Bernoulli*: cada tentativa é independente, com probabilidade de sucesso fixa. Um sucesso antes de k falhas rende uma identidade; k falhas primeiro consomem a paciência. A independência é uma aproximação, já que verificar uma falsificação a remove do conjunto de identificadores restantes. A aproximação é exata para k = 1, onde nada foi esgotado, e converge para a exatidão à medida que os registros contêm mais identificadores.

Pattempt e Pyield vêm das taxas observadas de instâncias identificáveis reais (nreal, instâncias não detectadas ou não substituídas) e sintéticas (nsynth, instâncias substituídas com sucesso), mais duas premissas: Areal, a taxa em que um invasor marca corretamente uma instância real como real, e Asynth, a taxa em que ele marca corretamente uma falsificação como falsa, sem verificação custosa.

```text
P_attempt = 1 − (1 − A_real)^n_real × A_synth^n_synth
P_yield   = (n_real × A_real) / (n_real × A_real + n_synth × (1 − A_synth))
```

Pyield usa contagens esperadas em vez de realizadas, uma aproximação plug-in que converge à medida que as contagens crescem. No total, o RIDR depende de seis variáveis: nreal, nsynth, Areal, Asynth, P e k. As últimas quatro são premissas sobre o invasor; nreal e nsynth precisam ser medidos nos dados.

#### Avaliação pelo juiz
nreal e nsynth são estimados amostrando os dados transformados e pedindo que um LLM juiz os avalie. O juiz é calibrado contra um "golden dataset" anotado por humanos, para corrigir vieses conhecidos em relação à verdade de referência humana. A amostragem torna viável usar o LLM de fronteira mais poderoso, que se aproxima de um revisor humano altamente informado. O juiz é informado do que já foi substituído, para não confundir dados sintéticos com identificadores reais remanescentes.

#### Sensibilidade e limites do RIDR
Um conjunto de dados é considerado anônimo apenas se o RIDR for de no máximo **1%**, que o artigo afirma ser o ponto em que um ataque bem-sucedido se torna impraticável. Na prática, esse limite garante que o recall nas etapas 2 a 4 seja alto o bastante. Maior recall significa menos identificadores reais restantes (nreal baixo) e mais falsificações (nsynth alto), portanto um RIDR menor.

O recall necessário para atender ao limite depende da prevalência, isto é, da fração de conteúdo identificável. Com prevalência baixa, um recall menor basta; com prevalência alta, é necessário um recall muito maior. A tabela do artigo, calculada com P = 20%, k = 1, Areal = 75% e Asynth = 75%, e com cerca de 3 instâncias identificáveis por registro que tenha ao menos uma (distribuição de Poisson), é esta:

| Fração identificável (prevalência) | Recall 90% | Recall 95% | Recall 97% | Recall 98% | Recall 99% | Recall implícito para o limite de 1% |
| --- | --- | --- | --- | --- | --- | --- |
| 10% | 1.3133% | 0.6801% | 0.4141% | 0.2781% | 0.1401% | 92.52% |
| 20% | 2.6265% | 1.3602% | 0.8281% | 0.5562% | 0.2802% | 96.36% |
| 30% | 3.9398% | 2.0403% | 1.2422% | 0.8343% | 0.4203% | 97.60% |
| 50% | 6.6667% | 3.1579% | 1.8557% | 1.2245% | 0.6061% | 98.36% |

A mensagem do artigo: 1% é um limite muito alto, que muitas vezes exige recall de 95% ou mais em prevalência alta. Células acima de 1% não atendem ao limite. O gráfico de sensibilidade do artigo mostra que o limite de recall continua alto sob outras configurações do invasor, e que reduzir a paciência não o diminui significativamente. Nesse gráfico, as curvas de 10% e 20% se estabilizam quando o orçamento de paciência limita a busca, enquanto a curva de 50% não se estabiliza no intervalo mostrado. As premissas fixas do gráfico foram Areal = 75%, Asynth = 75%, nenhum falso positivo, média de contagem de identificadores 3 e dispersão 1.5, com contagens de identificadores limitadas a 60.

O artigo também lista quatro motivos pelos quais o RIDR é conservador:

1. Ele supõe que o invasor identifica dados sintéticos com 75% de acerto antes da verificação, o que o artigo considera superestimar essa capacidade, especialmente para nomes.
2. Ele supõe recall perfeito de PII remanescente, embora o que sobra após a transformação seja o mais difícil de detectar.
3. Ele trata instâncias identificáveis como binárias, ignorando que uma instância pode revelar um grupo de até 100 candidatos que ainda precisam de verificação custosa.
4. Ele ignora se uma identidade pode ser explorada. Um nome real sem contexto privado não revela nada que possa causar dano, então o risco residual ponderado pelo dano é estritamente menor que o RIDR.

### Isolar (ring-fence) os dados transformados
Isoladamente, as substituições são irreversíveis. Os metadados estruturados desapareceram, então nenhum registro pode ser rastreado até seu autor ou grupo, e o mapeamento para as substituições foi excluído. A anonimização ainda pode ser desfeita consultando os dados originais mantidos nos sistemas da Meta, então dois riscos precisam de controles: o *processo* executado sobre os dados anônimos pode ser contaminado com originais, e *pessoas* com acesso poderiam consultar os originais.

Os controles são técnicos e baseados em política. Os dados de treinamento passam por uma plataforma de conformidade de dados que admite apenas conteúdo que atende às mitigações planejadas. Os dados só são admitidos depois de certificados como atendendo ao limite do RIDR, e dados que não o atendem são não conformes por padrão e não podem entrar no pool de treinamento. Verificações de linhagem de tabelas, direcionadas e feitas antes da ingestão, procuram junções que possam reconectar os dados transformados aos originais. As políticas de dados de usuários da Meta proíbem a reidentificação, e o acesso a todas as tabelas (originais, tabelas intermediárias e a saída anônima) é imposto por permissões de sistema e exige uma finalidade de negócio documentada e aprovação. Esses controles se somam às proteções de segurança de toda a Meta.

> ❌ **Anti-padrão — originais ao lado da cópia anonimizada:** manter os registros originais em sistemas que o pipeline e os usuários do conjunto anonimizado conseguem acessar. **Por que as pessoas fazem isso:** originais costumam ser retidos por outras finalidades. **Consequência:** a anonimização pode ser desfeita por uma consulta ou junção, independentemente da qualidade da transformação. **Correção:** separar o acesso aos originais, verificar a linhagem antes da ingestão e condicionar a admissão ao critério medido.

## Navegando pelos trade-offs de qualidade de dados
A detecção nunca é 100% precisa, e buscar a perfeição pode levar à sobrecorreção, substituindo entidades que não precisavam ser substituídas, o que prejudica a qualidade do treinamento. Toda forma de anonimização, portanto, equilibra o escopo da remoção de PII, a qualidade dos dados de treinamento e o custo de computação. A Meta aplica o framework ou uma de suas variantes conforme a probabilidade de dano. O artigo compara três técnicas:

| | Remoção de identificadores diretos (dados menos relevantes para privacidade) | Framework de anonimização (dados mais relevantes para privacidade) | Geração de dados sintéticos (dados mais relevantes para privacidade) |
| --- | --- | --- | --- |
| Etapas | Remoção estruturada, substituição de identificadores diretos, avaliação de risco | Adiciona substituição de identificadores indiretos e medição do RIDR | O conteúdo original não é usado; treinamento e avaliação são complementados com dados sintéticos |
| Impacto na qualidade dos dados de treinamento | Pequeno: raramente há perda de qualidade para pessoas não públicas; identificadores numéricos são fáceis de substituir | Médio: é mais difícil manter as substituições consistentes no contexto e na gramática; regressão de qualidade é típica quando a anonimização é aplicada | Alto: os conjuntos de dados apenas se parecem direcionalmente com os originais, com grandes desvios de distribuição |
| Custo de computação | Médio | Alto | Muito alto |

As saídas de exemplo do artigo para as três técnicas estão em uma figura que não consta nesta extração.

## O caminho à frente
O artigo conclui que a anonimização de dados não estruturados ainda é um problema difícil e que nenhum framework é perfeito. O framework foi projetado para evoluir conforme as capacidades dos modelos avançam, já que tanto as mitigações quanto os métodos de um invasor vão melhorar. A Meta continuará mudando a forma como mede o RIDR, como modela os ataques e onde define o limite. Ela também pretende aplicar o framework a imagens, áudio e vídeo, e compartilhar mais à medida que essas técnicas amadurecerem.

## Agradecimentos
O artigo agradece à equipe de anonimização, a uma lista de colaboradores nomeados, a parceiros nomeados que deram feedback e a líderes da Meta que apoiaram o trabalho. Não contém conteúdo técnico.

## 🧠 Modelos mentais
### Invasor motivado
**O modelo:** Presuma um atacante que tem o conjunto de dados inteiro, lê registros ao acaso com um LLM de fronteira e precisa pagar um custo real para verificar cada palpite.
**Como aplicar:** Avalie um conjunto de dados pela economia desse atacante, e lembre que o modelo é deliberadamente forte, então a estimativa resultante é conservadora.

### Camuflagem por falsificações
**O modelo:** Um identificador real escondido entre muitos sósias sintéticos é mais difícil de encontrar, então a proporção entre falsos e reais importa tanto quanto a contagem de sobras.
**Como aplicar:** Substitua de forma consistente e reporte a proporção junto com o número de identificadores reais restantes.

### Tamanho do grupo como teste
**O modelo:** Um identificador só é um problema se, junto com os outros, reduzir alguém a menos de 100 pessoas.
**Como aplicar:** Avalie combinações de detalhes, e não trechos isolados, e isente informações que já são públicas.

### Meça o que vaza, não a precisão do detector
**O modelo:** Presume-se que detectores são imperfeitos, então o sucesso é definido pelo risco residual que permanece após a transformação.
**Como aplicar:** Defina um critério de aprovação explícito para o risco residual e certifique os dados contra ele antes do uso, em vez de reportar apenas a precisão do detector.

## 🔑 Principais aprendizados
- Anonimato para texto livre é tratado como propriedade medida: os dados precisam passar por uma estimativa de risco residual sob um modelo explícito de atacante antes de entrar no treinamento.
- Um identificador só é remediado se, em combinação com outros detalhes, puder reduzir alguém a menos de 100 pessoas; informações de figuras públicas, mídia pública e empresas são isentas.
- A detecção usa rotulação de trechos sensível ao contexto (PriNER, com 31 tipos de identificadores em 63 idiomas) em vez de padrões fixos, e a Meta afirma que ele iguala ou supera as principais ferramentas na maioria dos idiomas e casos de uso.
- A substituição por dados sintéticos consistentes é preferida à exclusão, porque mantém os dados de treinamento realistas e esconde qualquer identificador real remanescente entre falsificações.
- O limite de 1% do RIDR exige recall muito alto: cerca de 92,5% com prevalência de 10% e cerca de 98,4% com 50%, de modo que a qualidade da detecção é a principal alavanca.
- Saída irreversível não basta por si só; originais mantidos na mesma organização precisam de controles de acesso, verificações de linhagem e um portão de certificação.
- O artigo considera sua estimativa de RIDR conservadora por quatro motivos (75% de acerto do invasor, recall perfeito, instâncias binárias, ausência de ponderação por dano), então o risco medido superestima o risco real.

## 🏛️ Para o Kenji
*Interpretação, não do artigo:* A parte transferível para um arquiteto é o portão: os dados são certificados contra um critério medido e aplicados por uma plataforma e por verificações de linhagem antes de entrar em um pool de treinamento, em vez de serem limpos uma única vez. A pergunta que isso levanta para você é qual seria o equivalente de um critério de risco residual para os repositórios de memória de agentes, onde o conteúdo recuperado é reutilizado em sessões posteriores e poderia carregar identificadores.

## 📚 Plano de leitura
### Do artigo
- [GLiNER](https://arxiv.org/abs/2311.08526) — o modelo-base do qual o PriNER é ajustado.
- [mmBERT](https://arxiv.org/abs/2509.06888) — o backbone encoder multilíngue por trás do PriNER.
- [OpenAI Privacy Filter](https://openai.com/index/introducing-openai-privacy-filter/) — o filtro externo de PII que a Meta ajustou com seus próprios dados.
### Para aprofundar
- k-anonimidade em dados estruturados — o limite de 100 pessoas foi escolhido para se alinhar a ela.
- Privacidade diferencial — uma garantia formal que limita o quanto os dados de qualquer indivíduo podem alterar uma saída.
- Modelos de invasor motivado para anonimização — o modelo de atacante no qual o RIDR se baseia.

## 🔗 Conceitos
- [Fine-tuning](/pt-br/concepts/ai-ml/fine-tuning.md)
- [Large language model e foundation model](/pt-br/concepts/ai-ml/large-language-model.md)
- [LLM-as-a-judge](/pt-br/concepts/ai-ml/llm-as-a-judge.md)
- [Avaliação de modelos e métricas](/pt-br/concepts/ai-ml/model-evaluation.md)
- [Modelagem de ameaças](/pt-br/concepts/security/threat-modeling.md)
- [Ameaça, vulnerabilidade e risco](/pt-br/concepts/security/threat-vulnerability-risk.md)
- [IA segura e aprendizado de máquina adversarial](/pt-br/concepts/security/ai-security.md)
- [Privilégio mínimo e defesa em profundidade](/pt-br/concepts/security/least-privilege.md)
- [Governança de dados e qualidade de dados](/pt-br/concepts/data/data-governance-quality.md)
- [Controles de segurança](/pt-br/concepts/security/security-controls.md)
- [k-anonimidade](/pt-br/concepts/security/k-anonymity.md)
- [Memória de agente](/pt-br/concepts/ai-ml/agent-memory.md)
- [Modelos generativos (VAE, GAN, difusão, autorregressivos)](/pt-br/concepts/ai-ml/generative-models.md)
