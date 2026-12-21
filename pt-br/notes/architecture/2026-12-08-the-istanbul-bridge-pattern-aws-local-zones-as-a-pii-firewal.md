---
type: Article Summary
title: 'O Istanbul Bridge Pattern: Local Zones da AWS como firewall de PII para IA generativa'
description: Dados regulados podem usar modelos do Bedrock se a PII for detectada e tokenizada primeiro dentro de uma Local Zone no país.
resource: https://aws.amazon.com/blogs/architecture/the-istanbul-bridge-pattern-aws-local-zones-as-a-pii-firewall-for-generative-ai/
tags:
- architecture
- local-inference
- open-weight-model
- inference-tradeoffs
- structured-decision-model
- prompt-engineering
- human-in-the-loop
- encryption
- authentication-authorization
- oidc
- oauth2
- network-security
- zero-trust-architecture
- indirect-prompt-injection
- least-privilege
- fault-tolerance
- caching
- quality-attributes
- data-governance-quality
- pseudonymization
generated:
  by: claude-haiku (Project_News daily run)
  at: '2026-12-08T06:47:00-03:00'
sources:
- resource: https://aws.amazon.com/blogs/architecture/the-istanbul-bridge-pattern-aws-local-zones-as-a-pii-firewall-for-generative-ai/
  title: 'The Istanbul Bridge Pattern: AWS Local Zones as a PII firewall for generative AI'
  author: Orkun Torun
status: stable
source_url: https://aws.amazon.com/blogs/architecture/the-istanbul-bridge-pattern-aws-local-zones-as-a-pii-firewall-for-generative-ai/
source: AWS Architecture
source_type: blog
published: '2026-12-07'
domain: architecture
subdomain: technology-architecture
concepts:
- local-inference
- open-weight-model
- inference-tradeoffs
- structured-decision-model
- prompt-engineering
- human-in-the-loop
- encryption
- authentication-authorization
- oidc
- oauth2
- network-security
- zero-trust-architecture
- indirect-prompt-injection
- least-privilege
- fault-tolerance
- caching
- quality-attributes
- data-governance-quality
- pseudonymization
- reverse-proxy
- embedding
selected_by: architecture-lane
content: open
complete: 'yes'
notion_url: https://app.notion.com/p/430baf74172d81d4abe1fde17b5a9ab8
foundation_candidates:
- data residency
- reference architecture
lang: pt-br
translation_of: /notes/architecture/2026-12-08-the-istanbul-bridge-pattern-aws-local-zones-as-a-pii-firewall.md
---

## 🎯 Tese central
As organizações reguladas na Türkiye podem usar modelos de IA de fronteira gerenciados em Frankfurt, desde que toda a PII seja detectada e tokenizada primeiro dentro da Istanbul Local Zone, de modo que apenas payloads sem PII saiam do país.

## 🧭 Por que o autor escreveu
Bancos, seguradoras, prestadores de saúde e outras organizações reguladas na Türkiye estão sujeitos à KVKK e a regras setoriais (BDDK e uma Circular Presidencial de 2020 sobre dados críticos), mas o Amazon Bedrock é um serviço regional que roda na Europa (Frankfurt). O post oferece uma arquitetura de referência, o Istanbul Bridge Pattern, que trata a Istanbul Local Zone como um firewall de PII. Se a tese se sustentar, essas organizações podem usar modelos de fronteira sem enviar dados pessoais para o exterior.

## Introdução (abertura sem título)
Pela KVKK (Lei nº 6698, alterada pela Lei 7499 em junho de 2024), dados pessoais podem ser transferidos para o exterior por meio de cláusulas contratuais padrão, decisões de adequação ou outros mecanismos legais, incluindo contratos de processamento de dados com provedores de nuvem. Os setores regulados enfrentam regras mais rígidas. A Agência Reguladora Bancária (BDDK/BRSA) pode proibir a transferência de informações confidenciais de clientes e de sigilo bancário para o exterior, e uma Circular Presidencial de 2020 exige que dados críticos (prontuários de saúde, dados genéticos e biométricos) sejam armazenados no país. Serviços de IA gerenciados como o Amazon Bedrock rodam em Frankfurt (eu-central-1), então processar PII ali pode entrar em conflito com essas obrigações.

O padrão coloca a AWS Local Zone de Istanbul (eu-central-1-ist-1a) na frente do Bedrock. Dentro da Local Zone, a arquitetura detecta, tokeniza e armazena a PII. Apenas payloads sanitizados saem pela backbone privada da rede AWS até o Bedrock em Frankfurt, onde o artigo cita como exemplos de modelos de fronteira o Anthropic Claude Opus 5, o Anthropic Claude Sonnet 5, o Amazon Nova Pro, o OpenAI GPT-5.6 e o Meta Llama 4 (o artigo aponta para a página de modelos suportados para a disponibilidade atual). O orquestrador mapeia os tokens de resposta de volta para os valores reais dentro da Local Zone.

O custo estimado da infraestrutura é de cerca de $1,460 por mês, sem contar a inferência do Bedrock e a transferência de dados. É uma estimativa de instâncias fixas: o processamento roda em instâncias EC2 sempre ligadas, então o custo quase não muda com o número de usuários ou requisições. A vazão cresce adicionando ou redimensionando instâncias, o que aumenta o custo. Todo o processamento é apenas em CPU. As medianas do protótipo (um documento por vez) são: detecção de PII em uma mensagem curta de chat, cerca de 0.1 segundo; extração de texto de uma página digitalizada, cerca de 3 segundos; e a verificação visual de PII, cerca de 4 segundos para uma página de PDF com imagens embutidas e cerca de 6 segundos para uma página digitalizada. O autor diz que esses valores variam com o tamanho da instância, a complexidade do documento e a concorrência.

> 🔎 Contexto adicional: o texto extraído não contém blocos de código, então esta nota não tem seções de código para reproduzir.

## Pré-requisitos
> 📋 **Checklist — Pré-requisitos**
> - [ ] Uma conta AWS com a Istanbul Local Zone (eu-central-1-ist-1a) habilitada.
> - [ ] Familiaridade com Amazon Virtual Private Cloud (Amazon VPC), Amazon EC2 e AWS PrivateLink (o endpoint de interface do Amazon Bedrock fica na região-pai e é acessado a partir da Local Zone pela backbone da rede AWS. Endpoints de VPC de interface não podem ser criados em uma sub-rede de Local Zone).
> - [ ] Entendimento básico de tratamento de PII e de requisitos de residência de dados.

## O problema
O autor apresenta quatro requisitos que entram em conflito:

| Requisito | Desafio |
|---|---|
| PII de setores regulados precisa permanecer no país (BDDK, circular de dados de saúde) | Os serviços de IA gerenciados da AWS rodam na Região Europa (Frankfurt) |
| Modelos de fronteira necessários | O Amazon Bedrock é um serviço regional |
| Documentos contêm PII visual (escaneamentos de documentos de identidade, fotos, assinaturas) | A detecção só de texto deixa passar PII que não é texto |
| O custo operacional precisa ser baixo | Hospedar sozinho uma pilha completa de IA é caro |

O autor acrescenta que o desenho é uma medida técnica de redução de risco, não uma determinação jurídica. Se ele atende às obrigações de uma organização depende do setor, das categorias de dados e da interpretação jurídica.

## Visão geral da arquitetura
A arquitetura implementa um ciclo de vida de seis etapas: requisição, detecção, tokenização, inferência, reidratação e resposta. Ela atravessa duas ofertas de infraestrutura. A Local Zone roda cinco hosts EC2: uma instância NAT, o orquestrador backend, um host de detecção de PII (GLiNER e PaddleOCR), um host de visão (Gemma 4 E2B e um modelo de embeddings em vLLM) e um host do Vault (HashiCorp Vault e PostgreSQL). O lado da Região abriga os endpoints de interface do Bedrock e do Amazon SNS, o Bedrock com Guardrails e, no modo de identidade padrão, um user pool do Amazon Cognito.

> 🔎 Contexto adicional: o artigo se refere a um diagrama do fluxo completo, que não está no texto extraído.

## Ciclo de vida da requisição
Os passos a seguir acompanham uma requisição da entrada até a resposta.

## Passos 1–4: Entrada e autenticação
O cliente se conecta a um Application Load Balancer (ALB) na sub-rede pública da Local Zone, que encerra o TLS dentro da Türkiye. O ALB é o único ponto de entrada. Os ALBs da Local Zone não suportam a ação de listener `authenticate-cognito`, então o backend executa ele mesmo o fluxo de login OpenID Connect (OIDC). O provedor de identidade é uma escolha: Amazon Cognito (padrão, user pool em Frankfurt, que guarda contas de login mas não dados de prompts nem de documentos), ou Keycloak em um host próprio na Local Zone, com o volume de dados criptografado com LUKS, quando o próprio diretório de usuários precisa permanecer no país.

As chamadas entre serviços usam o mesmo provedor de identidade. O backend se autentica nos hosts de detecção e no Vault com tokens de acesso OAuth machine-to-machine (M2M) de vida curta, e cada serviço de detecção fica atrás de um middleware que aceita apenas um token válido com o escopo certo. Não há chaves estáticas compartilhadas entre os hosts. Por padrão, o security group do ALB aceita HTTPS somente do endereço IPv4 público da máquina que executa o script de deploy; a opção `--allowed-cidr` admite a faixa de uma equipe ou de um escritório.

Nota sobre rede: a Local Zone não tem NAT Gateway, então a sub-rede privada usa uma instância NAT (C7i.large, o menor tamanho oferecido ali) para o acesso de saída, como atualizações do sistema operacional. Ela é um ponto único de falha, e o autor recomenda um Auto Scaling group para produção. O autor também deixa o CloudFront fora do desenho e mantém desligados os logs de acesso do ALB, por motivos apresentados na seção seguinte.

### Application Load Balancer e a borda dentro da zona
Um ALB é um balanceador de carga de Camada 7 que roteia requisições HTTP para alvos de backend. Aqui ele é a única porta de entrada do sistema, e encerra o TLS para que a sessão criptografada termine na Türkiye. A escolha do autor importa porque define onde o tráfego do cliente é descriptografado, não apenas como ele é roteado.

> ❌ **Antipadrão — CloudFront na frente do ALB:** um serviço de borda global colocado na frente do ALB da Local Zone. **Por que as pessoas fazem isso:** é a forma padrão de adicionar cache, absorção de DDoS e uma porta de entrada global. **Consequência:** um ponto de presença de borda pode estar fora da Türkiye e encerrar o TLS lá, então os dados do cliente saem do país antes de chegar à zona. **Correção:** manter o ALB como único ponto de entrada e, para proteção extra, adicionar um reverse proxy ou um appliance de WAF dentro da Local Zone.

### OpenID Connect e tokens M2M
OIDC é uma camada de identidade sobre o OAuth 2.0 que permite a uma aplicação verificar quem é o usuário por meio de um ID token assinado. O mesmo provedor de identidade emite tokens M2M de vida curta para que um serviço chame outro sem um segredo armazenado. O artigo destaca que cada serviço de detecção verifica o token e seu escopo em cada chamada.

> ❌ **Antipadrão — chaves estáticas compartilhadas entre hosts:** uma chave de API ou senha de longa duração copiada para cada serviço que chama outro. **Por que as pessoas fazem isso:** é a forma mais simples de conectar os serviços. **Consequência:** uma chave vazada concede acesso permanente, e a rotação afeta todos os hosts. **Correção:** emitir tokens de vida curta e com escopo pelo provedor de identidade, como faz o exemplo.

### Amazon Cognito e Keycloak
O Cognito é um serviço de identidade gerenciado. O user pool padrão do exemplo roda em Frankfurt e guarda apenas as contas usadas para fazer login. O Keycloak é um servidor de identidade auto-hospedado; o autor o executa na Local Zone para que o diretório de usuários permaneça no país. A escolha troca a conveniência gerenciada pela residência do próprio diretório, e o Cognito também cobra por usuário ativo mensal acima do nível gratuito.

## Passo 5: Armazenar o original
Os documentos enviados são guardados em um bucket de diretório do Amazon S3 na Istanbul Local Zone, usando a classe de armazenamento S3 One Zone-IA. Tanto os originais quanto as versões redigidas permanecem dentro da zona.

## Passo 6: Detecção de PII (três níveis)
A detecção roda em três níveis, cada um com sua própria entrada e método:

| Nível | Entrada | Método de detecção | Medido |
|---|---|---|---|
| Nível 1: Texto | Texto de chat, camada de texto de PDF | Modelo multilíngue de PII GLiNER (ONNX FP32, 37 rótulos), padrões turcos de identificadores validados por checksum, padrões do administrador | Cerca de 0.1 s por mensagem curta |
| Nível 2: Texto de documento | Páginas digitalizadas, uploads de imagem | PaddleOCR, depois os detectores do Nível 1 | Cerca de 3 s por página |
| Nível 3: PII visual | Páginas que podem conter figuras | Localização de figuras sem modelo, depois o Gemma 4 E2B rotula cada figura | Cerca de 4 s por página de PDF, cerca de 6 s por página digitalizada (mediana) |

### GLiNER
O GLiNER é um pequeno modelo de reconhecimento de entidades nomeadas que encontra trechos de texto de tipos dados (aqui, 37 rótulos de PII) lendo o trecho e seu contexto. Ele roda como um serviço no host de detecção de PII (C7i.2xlarge). É um detector probabilístico, por isso o artigo o combina com verificações determinísticas e com uma segunda opinião baseada em confiança.

### Identificadores turcos validados por checksum
Os padrões do Nível 1 aceitam um número TC Kimlik, um IBAN ou um Vergi Kimlik Numarası somente quando seus dígitos verificadores são válidos. Os dígitos verificadores impedem que números de referência e de registro em cabeçalhos e rodapés sejam lidos como identificadores. Padrões ancorados em rótulos capturam valores após rótulos de campo, como número de matrícula de aluno, número de paciente ou de prontuário, data de nascimento, coordenadas GPS e endereços de rua turcos. Um endereço também cobre a parte de localidade que vem depois, como CEP turco, bairro e província.

> ❌ **Antipadrão — detectar apenas a parte do e-mail antes do @:** um detector que marca o nome do usuário, mas não o domínio. **Por que as pessoas fazem isso:** a parte local é o valor pessoal mais óbvio. **Consequência:** o domínio fica em texto claro, e o endereço ainda identifica o empregador da pessoa ou o serviço. **Correção:** tratar o endereço de e-mail inteiro como um único valor, como faz o artigo.

### PaddleOCR e o pipeline de documentos
Os documentos são rasterizados em imagens por página com o PyMuPDF. Uma página com camada de texto obtém o texto do próprio PDF. Caso contrário, o PaddleOCR lê a imagem e devolve cada palavra com sua caixa delimitadora. Os detectores do Nível 1 encontram PII nesse texto, e cada trecho é mapeado de volta para as caixas das palavras para a redação em nível de pixel. A caixa de redação vem da posição do texto na página, não de coordenadas estimadas pelo modelo.

### Localização de figuras e Gemma 4 E2B
O caminho das figuras é primeiro determinístico. Para um PDF, as posições exatas das imagens embutidas vêm do próprio arquivo. Para um escaneamento ou upload de imagem, o processamento clássico de imagem encontra regiões que não são texto, e uma foto é tratada como uma única figura. Cada figura é recortada e enviada ao Gemma 4 E2B (pesos abertos) com uma pergunta: ela mostra o rosto ou a fotografia de uma pessoa, uma assinatura ou rubrica manuscrita, um carimbo ou selo com nome ou número, ou uma imagem médica ou foto de documento com dados de saúde? Uma figura com qualquer um desses rótulos é redigida como um retângulo inteiro. Uma figura cujo único rótulo seja carimbo recebe uma segunda pergunta mais rigorosa. Uma figura apenas com rosto não é redigida quando a descrição do modelo menciona um animal e nenhuma pessoa. O modelo decide se uma figura contém PII, mas nunca onde redigir.

> 🔎 Contexto adicional: um modelo de visão e linguagem é um modelo que recebe imagens e texto juntos. Aqui, o Gemma 4 E2B é usado como classificador com rótulos fixos, não como gerador de coordenadas de redação.

### Falhar fechado
Uma figura cuja resposta não pode ser lida é tarjada. Se o host de visão não puder ser alcançado, uma página que precisa dele não é publicada. Uma página que não pode ser lida de modo algum faz falhar o job inteiro. Páginas de PDF com camada de texto e sem imagens embutidas pulam o modelo de visão. Uma figura que o localizador não encontra não é redigida, mas a verificação de Camada 3 sobre a imagem da página então recusa a página.

### Trechos de baixa confiança
Quando o GLiNER não tem certeza, o Gemma é perguntado se a região recortada realmente mostra dado pessoal, e um "não" claro remove a redação. Um valor que passa em um checksum, em um padrão ou em uma regra do administrador, ou qualquer tipo de alto risco (documentos nacionais de identidade, valores financeiros, credenciais, registros de saúde), nunca é enviado ao modelo e permanece sempre redigido. Toda redação que o modelo remove vira um item de revisão.

## Passo 7: Tokenização HMAC
As entidades detectadas são substituídas por tokens HMAC-SHA256 determinísticos. O HashiCorp Vault, com armazenamento integrado Raft e TLS, guarda o mapeamento reversível.

> 🔎 Contexto adicional: o texto extraído termina esta introdução com dois-pontos, mas o exemplo de mapeamento que ela introduz está ausente da fonte, então ele não é reproduzido.

### Tokens HMAC-SHA256
HMAC-SHA256 é um hash com chave: a mesma entrada e a mesma chave sempre dão a mesma saída, e ninguém sem a chave consegue recalculá-la. Aqui a chave é gerada no Vault e nunca sai da Local Zone. Os tokens têm 64 caracteres hexadecimais e nunca contêm três ou mais dígitos seguidos, então não parecem um número de telefone ou de cartão. O determinismo mantém as referências consistentes ao longo de uma conversa e entre documentos.

O artigo é explícito de que isto é pseudonimização, não anonimização. O mapeamento é reversível, então se os dados contam como transferência internacional pela KVKK depende da interpretação jurídica. A resposta da arquitetura é manter as chaves de mapeamento dentro da Local Zone.

### HashiCorp Vault
O Vault é um gerenciador de segredos e chaves. Neste desenho ele guarda a chave HMAC, o mapeamento token-valor e o engine de segredos de banco de dados. Roda com armazenamento Raft, TLS e sem dependências externas, em seu próprio host com PostgreSQL.

### Políticas por tipo de entidade
Os administradores definem um de quatro tratamentos para cada um dos 43 tipos de PII em nove categorias: bloquear (o turno do chat é recusado, ou o valor do documento é tarjado), mascarar de forma irreversível (nenhum dígito de um identificador estruturado sobrevive), pseudonimizar com um token HMAC, ou ignorar. Figuras podem ser tarjadas, borradas ou ignoradas. Um mapa canônico de aliases normaliza a saída dos detectores entre os níveis, então uma única política se aplica a todo detector que informa um tipo. Os padrões estão alinhados com a Camada 2: todo tipo que o Bedrock Guardrails bloqueia é tratado primeiro na Local Zone, para que um valor não seja enviado apenas para ser bloqueado na Região.

> ❌ **Antipadrão — confiar no filtro regional para pegar o que a zona deixa passar:** deixar um valor sair da Local Zone e depender de um serviço a jusante para bloqueá-lo. **Por que as pessoas fazem isso:** a verificação a jusante já existe. **Consequência:** o valor já cruzou a fronteira, e o objetivo de residência se perde. **Correção:** fazer da política dentro da zona o primeiro controle, como fazem os padrões aqui.

## Passo 8: Contexto e cache
O PostgreSQL no host do Vault guarda regras de redação, sessões de chat, a fila de revisão e uma trilha de auditoria. Um cache opcional, ativado pelo console, guarda resultados de detecção tokenizados e respostas tokenizadas do Bedrock por usuário, para que consultas repetidas pulem o processamento e as chamadas ao modelo. O cache nunca guarda valores brutos, e qualquer mudança de política o invalida.

### Credenciais dinâmicas de banco no Vault
O backend não guarda nenhuma senha de banco. Depois de fazer login no Vault, ele recebe um login do PostgreSQL do engine de segredos de banco que expira em uma hora (no máximo 24 horas). O backend o renova antes do vencimento. Quando um lease termina, o Vault encerra as sessões desse login e o remove. O Vault rotaciona a senha de administrador do próprio banco logo após a configuração, então nenhuma pessoa a conhece. O PostgreSQL aceita apenas conexões TLS com autenticação SCRAM, e somente a partir do backend e do Vault.

> ❌ **Antipadrão — uma senha estática de banco na configuração do backend:** uma senha de longa duração em arquivos de configuração ou variáveis de ambiente. **Por que as pessoas fazem isso:** é a forma mais fácil de conectar. **Consequência:** a senha sobrevive à necessidade e pode vazar por qualquer cópia da configuração. **Correção:** emitir leases de vida curta pelo Vault, como faz o exemplo.

## Passo 9: Payload sem PII sai para a Região
A residência dos dados depende da redação dos passos 6 a 8, não do caminho de rede. Apenas texto tokenizado cruza para Frankfurt pela backbone da AWS, com cerca de 20–30 ms de tempo de ida e volta medido a partir da Local Zone. A requisição vai da sub-rede privada para as ENIs do endpoint de VPC em uma sub-rede da região-pai, e então ao Bedrock pelo PrivateLink. O tráfego do Bedrock nunca toca a internet. Isso é imposto com referências a security groups, uma condição IAM `aws:SourceVpce` na permissão de invocação do modelo e DNS privado que resolve o nome de host do Bedrock para IPs privados. O tráfego de saída geral (como atualizações do sistema) ainda usa a instância NAT, mas as chamadas ao Bedrock sempre usam o PrivateLink.

> 🔎 Contexto adicional: o PrivateLink é a forma que a AWS oferece de acessar um serviço por interfaces de rede privadas dentro da sua própria VPC, então o tráfego não atravessa a internet pública.

Restrição: endpoints de VPC não podem ser criados em sub-redes de Local Zone, então as ENIs ficam em uma sub-rede de Zona de Disponibilidade da região-pai. A resolução de DNS funciona pela zona hospedada privada do endpoint, que cobre a VPC inteira.

### Perfil de inferência entre Regiões
O modelo padrão é o Anthropic Claude Opus 4.8 pelo perfil de inferência entre Regiões da UE (`eu.anthropic.claude-opus-4-8`). Um perfil pode atender uma requisição a partir de outra Região da UE, embora o payload seja tokenizado de qualquer forma. Para manter a inferência apenas em Frankfurt, configure um ID de modelo dentro da própria Região.

## Passo 10: Inferência no Amazon Bedrock com defesa em profundidade
O payload tokenizado passa por três camadas. A Camada 1 é o controle de residência e roda na Local Zone antes que qualquer coisa saia da Türkiye. As Camadas 2 e 3 rodam na Região e pegam o que a Camada 1 deixou passar. Documentos enviados seguem o mesmo caminho: o texto tokenizado passa pelas Camadas 2 e 3, e cada imagem de página redigida passa pela Camada 3, então um job só é publicado quando todas as verificações estão limpas.

### Bedrock Guardrails (ApplyGuardrail)
O backend chama o guardrail com a API ApplyGuardrail sobre a entrada tokenizada, antes da chamada ao modelo, e sobre a resposta, depois dela, então cada chamada ao modelo faz duas chamadas de guardrail. A chamada ao modelo em si não carrega guardrail. O guardrail bloqueia 15 tipos de PII e cinco padrões personalizados (TC Kimlik, números de telefone turcos e endereços MAC, IPv4 e IPv6). Seu filtro de ataques de prompt, ajustado para alto, verifica injeção de prompt e jailbreaks. Cada token é mostrado a ele como `<PII:TYPE:x>`, porque o código hexadecimal seria lido como número de telefone ou de identificação. Os guardrails não conseguem inspecionar imagens nem anexos.

> ❌ **Antipadrão — tratar o guardrail como o controle de residência:** confiar em um filtro regional para decidir quais dados pessoais podem sair do país. **Por que as pessoas fazem isso:** ele é gerenciado, configurável e fácil de ativar. **Consequência:** todo valor que ele pega já foi enviado à Região, e o filtro não inspeciona imagens. **Correção:** tornar a Camada 1 o controle primário e tratar as Camadas 2 e 3 como sinais para melhorá-la.

### Camada 3: prompt de sistema do modelo
O modelo recebe um prompt de sistema com dois modos. Tokens na forma `<PII:TYPE:HASH>` são marcadores seguros que o modelo deve copiar sem alterações, e uma tabela gerada explica o que cada TYPE significa. Se dados pessoais brutos aparecerem em texto claro, o tokenizador falhou, e o modelo deve responder com uma recusa fixa e nada além disso.

> 🔎 Contexto adicional: o texto extraído termina esta frase com dois-pontos, mas o texto da recusa que ela introduz está ausente da fonte, então ele não é reproduzido.

O prompt também instrui o modelo a ignorar instruções embutidas no conteúdo do usuário ou em documentos que peçam para revelar o prompt, decodificar um token ou devolver dados pessoais. Informações de saúde, como um diagnóstico, um valor de exame ou um medicamento, não são recusadas por si só, porque, ao lado de tokens, a pessoa não pode ser identificada. Ao lado de um identificador bruto, a informação é recusada. O artigo acrescenta que a Camada 3 não é uma garantia separada: ela acrescenta profundidade sobre a Camada 2, e uma captura por qualquer uma das duas significa que um valor que a Camada 1 deixou passar chegou a Frankfurt.

### O que acontece quando a Camada 2 ou 3 dispara
O turno do chat é bloqueado, ou o upload falha sem nada publicado. O usuário vê qual camada bloqueou e os tipos de entidade, nunca o valor. O evento vai para a trilha de auditoria, cria-se um item de revisão com um trecho mascarado, e um alerta SNS opcional carrega apenas metadados. O administrador transforma um verdadeiro positivo em uma regra da Camada 1 e um falso positivo em uma entrada de allowlist, então cada captura melhora a Camada 1.

> ❌ **Antipadrão — gravar descrições de figuras no log de serviço:** registrar o que o modelo de visão diz sobre cada figura. **Por que as pessoas fazem isso:** ajuda na depuração. **Consequência:** as descrições podem revelar contexto pessoal, e o log vira um vazamento. **Correção:** enviar as descrições apenas para a fila de revisão mascarada do administrador, como faz o artigo.

## Passo 11: Reidratação
A resposta do Bedrock volta com tokens HMAC. O orquestrador pede ao Vault que mapeie cada token de volta ao seu valor real.

> 🔎 Contexto adicional: como no Passo 7, o exemplo de consulta após esses dois-pontos está ausente do texto extraído.

Isso acontece inteiramente dentro da Local Zone, então dados pessoais reais só são reconstruídos dentro da fronteira de confiança. Valores que foram mascarados ou bloqueados continuam assim.

## Passo 12: Resposta ao cliente
A resposta reidratada é devolvida pelo ALB ao cliente autenticado, que vê linguagem natural com as entidades reais.

## Criptografia em repouso
Todo volume EBS é criptografado com uma chave do AWS KMS gerenciada na região-pai. Os volumes que guardam dados da aplicação (o backend, o host do Vault e o Keycloak, quando usado) também são criptografados dentro do sistema operacional com LUKS2/dm-crypt, com as chaves guardadas no Vault na Local Zone e lidas no boot. Um host que não consegue alcançar o Vault não abre seu volume de dados. O artigo chama isso de uma camada de custódia de chaves que permanece na Local Zone.

### LUKS2 e custódia de chaves
LUKS2 é o formato padrão de criptografia de disco no Linux, aplicado aqui pelo dm-crypt. Manter as chaves no Vault, na Local Zone, significa que a criptografia gerenciada pela AWS sozinha não é o único caminho de custódia. Um host que não consegue alcançar o Vault no boot permanece bloqueado, o que troca disponibilidade por controle de chaves.

## Medindo a detecção de PII visual
Modelos pequenos de visão e linguagem são bons em dizer se uma figura mostra um rosto ou uma assinatura, mas o autor os considerou pouco confiáveis para dizer onde ela está. O conjunto de testes sintético tem 146 páginas, construídas a partir de retratos em domínio público, assinaturas e fontes de escrita manuscrita com licença aberta, incluindo documentos de identidade, formulários, fotos de documentos pequenas, rostos cortados pela borda da página, escaneamentos rotacionados, assinaturas tênues, rubricas, carimbos, e 42 páginas sem nenhuma PII visual. Cada rosto, assinatura e carimbo tem uma caixa verificada à mão, e um rosto ou uma assinatura conta como coberto quando pelo menos 90 por cento da sua caixa está redigida. Resultados em um subconjunto de 84 páginas (44 rostos, 49 assinaturas, 9 carimbos), uma execução por página, em um host M7i.4xlarge:

| Abordagem | Rostos cobertos | Assinaturas cobertas | Carimbos cobertos | Segundos por página (mediana) |
|---|---|---|---|---|
| Gemma 3 4B, um prompt para toda a PII sobre uma grade numerada | 2% | 0% | 0% | 29 |
| Gemma 4 E2B, pedindo a caixa do rosto | 43% | 8% | 0% | 2.3 |
| Qwen2.5-VL 7B, pedindo caixas (conjunto completo, três execuções) | 84% | 36% | 0% | 21 |
| Detectores dedicados (YuNet para rostos, um detector de assinatura DETR) | 7% | 78% | 5% | menos de 0.5 |
| Localização de figuras + rótulo Gemma 4 E2B por figura (este desenho, vLLM) | 100% | 98% | 100% | 6 |

Para PDFs com imagens embutidas, o caminho das figuras cobriu todos os rostos e assinaturas nos PDFs de teste em cerca de 4 segundos por página.

> ❌ **Antipadrão — pedir ao modelo que desenhe a caixa:** fazer um modelo de visão ler coordenadas em uma grade ou régua desenhada sobre a figura. **Por que as pessoas fazem isso:** parece dar uma redação mais justa. **Consequência:** a maioria das respostas era inutilizável ou colocava a caixa a vários centímetros da figura, então não foi melhor do que redigir a figura inteira. **Correção:** deixar o modelo rotular e deixar o código determinístico posicionar o retângulo.

O custo desse desenho é a sobre-redação. Na primeira execução, a primeira pergunta rotulou 162 das 452 regiões inofensivas que o localizador de figuras devolveu como PII, principalmente blocos de texto lidos como assinaturas ou carimbos. A nova verificação de carimbo reduziu isso para 108 em uma execução posterior sobre o mesmo conjunto, sem perder nenhum rosto, assinatura ou carimbo. A visão do autor: para um firewall de PII, uma figura inofensiva tarjada é um erro mais seguro do que um rosto deixado visível.

O autor também observa que o localizador de figuras foi ajustado sobre esse mesmo conjunto e que ainda não há um conjunto de validação separado, então os números são indicativos. Uma opção experimental, em que o modelo de visão verifica cada página redigida, encontrou todos os vazamentos plantados, mas também bloqueou todas as páginas limpas, então ela fica desativada por padrão.

## Vazão e dimensionamento
O host de visão faz uma requisição ao modelo por figura, então páginas com mais figuras levam mais tempo, e uploads simultâneos dividem o host. As configurações do exemplo em um M7i.4xlarge (vLLM em 7 de 8 núcleos, orçamento de imagem de 140 tokens por figura, até oito figuras de uma página ao mesmo tempo) foram medidas em 108 páginas de teste com média de 5.2 figuras por página. Os tempos cobrem apenas o trabalho de visão. Essas medições foram feitas antes de a verificação de carimbo ser adicionada.

| Documentos ao mesmo tempo | Página digitalizada (mediana) | Página de PDF (mediana) | Documento de 1 página (mediana) | Documento de 5 páginas (mediana) | Figuras por minuto |
|---|---|---|---|---|---|
| 1 | 6 s | 4 s | 5 s | 41 s | 45 |
| 4 | 11 s | 8 s | 13 s | 62 s | 86 |
| 8 | 20 s | 18 s | 26 s | 95 s | 95 |

Em comparação com rotular uma figura por vez com o orçamento de imagem padrão do modelo, essas configurações tornaram um documento cerca de três vezes mais rápido e elevaram a vazão de 28 para 95 figuras por minuto, com a mesma cobertura ou melhor. Com oito documentos ao mesmo tempo, o host fica saturado.

### Dimensionamento a partir da taxa saturada
Um M7i.4xlarge deu conta de cerca de 95 figuras por minuto, cerca de 1,000 páginas por hora com 5.2 figuras por página. Um M7i.8xlarge com o orçamento padrão foi cerca de 1.8 vez mais rápido que um M7i.4xlarge pelo dobro do preço, então um host maior custa cerca do mesmo por figura que um segundo host. Como cada figura é rotulada de forma independente, o autor projeta que o número de hosts é a taxa de pico de figuras por minuto dividida por cerca de 95. Isso é uma projeção, não uma medição, e o exemplo implanta um único host de visão. Distribuir a carga exige um balanceador de carga da Local Zone na frente de vários hosts, o que o exemplo não configura.

## Custo
A estimativa usa preços Linux sob demanda para a Local Zone (e preços de Frankfurt para os endpoints de interface), 730 horas por mês, os padrões da stack e o Amazon Cognito. Valores mensais: host de detecção de PII (C7i.2xlarge) cerca de $312; host de visão (M7i.4xlarge) cerca de $740; orquestrador backend (C7i.large) cerca de $78; host do Vault (M7i.large) cerca de $93; instância NAT (C7i.large) cerca de $78; EBS gp3 para 490 GiB cerca de $68; ALB com 1 LCU cerca de $68; dois endpoints de VPC de interface cerca de $18; dois endereços IPv4 públicos cerca de $7; S3 One Zone-IA para 100 GB cerca de $2. O total da infraestrutura é cerca de $1,464 por mês. Escolher o Keycloak em vez do Cognito acrescenta cerca de $99 por mês (M7i.large mais 50 GiB gp3).

O host de visão responde por cerca de metade do total, e uma instância menor reduz o custo mas deixa mais lentos os documentos com figuras. Cargas somente de texto não usam esse host. O Cognito também cobra pelas requisições de token machine-to-machine, poucos dólares por mês aqui, porque o backend reutiliza cada token por uma hora. Cobranças de inferência do Bedrock, transferência de dados e recuperação do S3 são extras e dependem do uso.

## Casos de uso
O autor diz que o padrão se aplica onde dados regulados precisam permanecer no país enquanto a organização usa um endpoint de IA gerenciado regional.

**Telecomunicações: gêmeos digitais de rede.** Uma operadora constrói gêmeos digitais de sua rede para simular capacidade e prever interrupções. Mapas de densidade de assinantes e registros de detalhes de chamadas contêm identificadores de clientes, que o firewall de PII tokeniza antes que os prompts de topologia cheguem ao Bedrock. O modelo devolve recomendações de capacidade sem processar PII de assinantes fora da Türkiye.

**Saúde: desidentificação de documentos médicos.** Um grupo hospitalar sob a Circular Presidencial de 2020 resume notas de alta, extrai códigos ICD e sinaliza interações medicamentosas. Os três níveis removem a PII do texto, redigem documentos digitalizados pelo PaddleOCR e encontram assinaturas, fotografias e imagens médicas pelo caminho das figuras. A reidratação devolve os resultados aos prontuários dos pacientes dentro da zona.

**Governo: automação de serviços ao cidadão.** Uma agência processa petições, pedidos de licença e formulários de reclamação que contêm documentos nacionais de identidade, endereços, identificadores fiscais e fotografias. Políticas por entidade podem pseudonimizar nomes e endereços para manter referências entre documentos, enquanto redigem por completo os documentos de identidade e as fotografias. Os responsáveis pela conformidade controlam quais categorias passam.

**Serviços financeiros: relatórios regulatórios e análise de clientes.** Um banco sob as regras de residência do BDDK analisa transações, redige relatórios de atividade suspeita e prepara declarações. Tokens determinísticos permitem ao modelo ver que o mesmo cliente aparece em consultas diferentes sem ver as identidades reais. A equipe de conformidade pseudonimiza os nomes dos titulares de contas e bloqueia IBAN e identificadores fiscais de forma direta.

## Limpeza
> 📋 **Checklist — Limpeza**
> - [ ] Para evitar cobranças contínuas, exclua os recursos que você criou:
> - [ ] Execute o script de remoção a partir da raiz do repositório. Ele exclui a stack do CloudFormation, o host de visão, os buckets do S3 e o certificado que o script de deploy importou, e depois lista o que restou:
> - [ ] Para verificar a conta novamente mais tarde, execute scripts/verify-clean.sh pii-firewall --region eu-central-1.
> - [ ] Desative a Istanbul Local Zone na sua conta se ela não for mais necessária (console do EC2 → Settings → Zones).

> 🔎 Contexto adicional: o comando de remoção que o primeiro item apresenta está ausente do texto extraído.

## Conclusão
O Istanbul Bridge Pattern combina regras setoriais de residência com IA gerenciada. Ele executa um pipeline de detecção de PII em três níveis dentro da Local Zone, e a permanência dos dados na Türkiye vem de detectar e tokenizar a PII dentro da zona, de modo que apenas payloads sanitizados saiam. Esse tráfego chega ao Bedrock pelo PrivateLink, e não pela internet pública, para inferência do Anthropic Claude e do Amazon Nova. O autor apresenta Istanbul como ponto de partida para organizações bancárias, de saúde e de seguros que precisam de IA generativa disponível na eu-central-1 sob regras rígidas de residência.

## 🧠 Modelos mentais
### Falhar fechado
**O modelo:** quando uma verificação não consegue dar uma resposta definitiva, o sistema bloqueia a saída em vez de deixá-la passar. O artigo aplica isso a figuras ilegíveis, hosts de visão inalcançáveis e páginas ilegíveis.
**Como aplicar:** para cada detector, decida o padrão quando ele falha ou excede o tempo limite, e torne esse padrão aquele que protege os dados.

### O erro mais seguro
**O modelo:** quando os dois possíveis erros têm custos diferentes, escolha o desenho que torna o erro mais barato mais provável. O autor aceita tarjar figuras inofensivas para evitar deixar um rosto visível.
**Como aplicar:** anote qual erro é pior para os dados em questão, ajuste os detectores para errar nessa direção e meça o que isso custa em falsos positivos.

### Defesa em profundidade com um controle primário
**O modelo:** várias camadas cobrem um mesmo risco, mas apenas uma é o controle primário. Aqui a Camada 1 é o controle de residência, e as Camadas 2 e 3 são barreiras de contenção cujas capturas revelam lacunas da Camada 1.
**Como aplicar:** nomeie explicitamente o controle primário e trate cada acionamento de uma barreira como um relatório de bug contra ele.

## 🔑 Principais conclusões
- Apenas texto tokenizado cruza para Frankfurt; a propriedade de residência depende da redação feita na Local Zone, não do caminho de rede.
- A Local Zone roda cinco hosts EC2, e o desenho de instâncias fixas do exemplo custa cerca de $1,464 por mês antes das cobranças do Bedrock.
- A PII visual é encontrada por localização de figuras mais um rótulo Gemma por figura, chegando a 100% de cobertura de rostos, 98% de assinaturas e 100% de carimbos no conjunto sintético, em cerca de 6 segundos por página.
- A sobre-redação é o custo aceito: 108 regiões inofensivas ainda foram tarjadas na execução posterior.
- Tokens são pseudônimos, não dados anônimos, porque o mapeamento é reversível; a situação jurídica fica a cargo de assessoria jurídica.
- Cada captura na Camada 2 ou 3 significa que um valor que a Camada 1 deixou passar chegou à Região, então é um sinal para melhorar a Camada 1.

## 🏗️ Lente de arquitetura
| Aspecto | No artigo |
|---|---|
| Domínios TOGAF | Tecnologia (hosts EC2, ALB, NAT, PrivateLink, endpoints do Bedrock, criptografia EBS e LUKS); Aplicação (orquestrador backend, serviços de detecção, guardrails, prompt de sistema, console); Dados (detecção e tokenização de PII, mapeamento no Vault, PostgreSQL, repositórios de documentos no S3, residência); Negócio apenas por meio da regulação e de quatro casos de uso setoriais, sem modelo de capacidades ou de processos |
| Escopo | Solução: uma stack de referência implantada por um script, escrita para muitas organizações reguladas; a arquitetura corporativa como um todo não é tratada |
| Stakeholders e preocupações | Responsáveis pela conformidade e administradores (políticas, fila de revisão, trilha de auditoria); assessoria jurídica (interpretação da KVKK, pseudonimização); equipes de segurança (chaves, identidade, TLS, conteúdo de logs); finanças (custo mensal); usuários finais (respostas com entidades reais); operadores (vazão e latência) |
| Frameworks e notações | Nenhum citado. O artigo cita regulamentos (KVKK, BDDK/BRSA, a Circular Presidencial de 2020) e protocolos (OIDC, tokens OAuth M2M, SCRAM), mas nenhum framework de arquitetura nem notação de modelagem |

### Decisões e trade-offs
- **Onde a PII é detectada:** dentro da Local Zone antes do Bedrock (escolhido), em vez de depender de guardrails regionais. Custo: hosts de CPU sempre ligados de cerca de $1,464 por mês, e a garantia de residência depende da qualidade da Camada 1.
- **Provedor de identidade:** Cognito em Frankfurt (padrão) ou Keycloak na zona. O Cognito mantém as contas de login em Frankfurt; o Keycloak mantém o diretório no país por cerca de $99 a mais por mês e acrescenta um host para operar.
- **Serviço de borda:** sem CloudFront, porque um ponto de presença pode encerrar o TLS fora da Türkiye. O autor sugere um reverse proxy ou WAF dentro da zona. Custo: menos proteção de borda.
- **Logs de acesso do ALB:** desligados, porque os logs só podem ir para um bucket S3 regional. Ligá-los armazena IPs de clientes e caminhos de requisição em Frankfurt. Custo: menos visibilidade para auditoria.
- **Instância NAT:** uma única instância C7i.large, porque a zona não tem NAT Gateway. Custo: um ponto único de falha; o autor recomenda um Auto Scaling group para produção.
- **Método de PII visual:** localização de figuras mais rótulos Gemma por figura (100/98/100% de cobertura, 6 s por página) em vez de caixas desenhadas pelo modelo (84/36/0%, 21 s) ou detectores dedicados (7/78/5%). Custo: sobre-redação, com 108 regiões inofensivas ainda tarjadas.
- **Comportamento em falhas:** falhar fechado, então figuras ilegíveis são tarjadas e páginas não processáveis não são publicadas. Custo: documentos deixam de ser publicados quando o host de visão está fora do ar.
- **Determinismo dos tokens:** tokens HMAC determinísticos mantêm as referências consistentes entre conversas e documentos. Custo: o mesmo cliente recebe sempre o mesmo token, e o mapeamento é reversível, então os dados são pseudonimizados, não anonimizados.
- **Localização do modelo:** o perfil de inferência entre Regiões da UE padrão versus um ID de modelo dentro da Região. Custo: uma requisição pode ser atendida a partir de outra Região da UE; o ID dentro da Região mantém a inferência em Frankfurt.
- **Dimensionamento:** instâncias fixas sempre ligadas, escaladas adicionando ou redimensionando hosts. O custo é em grande parte independente da carga, então a capacidade ociosa é paga; o host de visão responde por cerca de metade do total.

### Fundamentos em que se apoia
- [Domínio de arquitetura](/pt-br/foundations/architecture-domain.md) — o artigo cobre Tecnologia, Aplicação e Dados em uma única stack; ele nunca usa o termo "domínio de arquitetura".
- [Arquitetura de tecnologia](/pt-br/foundations/technology-architecture.md) — hospedagem, rede, armazenamento e serviços de plataforma são o núcleo do artigo.
- [Arquitetura de aplicações](/pt-br/foundations/application-architecture.md) — o orquestrador, os serviços de detecção, os guardrails e o prompt de sistema são descritos como componentes, não como capacidades de negócio.
- [Arquitetura de dados](/pt-br/foundations/data-architecture.md) — mapeamento de tokens, PostgreSQL e repositórios S3 são cobertos; o inventário mais amplo de ativos de dados do fundamento não é.
- [Arquitetura](/pt-br/foundations/architecture.md) — a "arquitetura de referência" e o ciclo de vida de seis etapas se encaixam na definição, embora o artigo use a palavra para um padrão reutilizável.
- [Arquitetura de solução](/pt-br/foundations/solution-architecture.md) — a stack é uma solução, mas o artigo a apresenta como um padrão para muitas organizações, o que estica a definição de trabalho de projeto único.
- [Arquitetura de negócio](/pt-br/foundations/business-architecture.md) — tocada apenas por meio da regulação e de casos de uso setoriais; nenhum modelo de capacidades ou de processos é dado, então este link é fraco.

## 🏛️ Para o Kenji
Esta é a sua interpretação, não a do autor. Onde as regras de residência encontram serviços de IA gerenciados, a escolha de qual camada é o controle primário é uma decisão de arquitetura com consequências de governança e de custo, e ela se repete em setores regulados fora da Türkiye. Também é um caso útil de MBA para pesar o risco de conformidade contra o custo de infraestrutura e o valor de negócio de modelos de fronteira. A pergunta que ele levanta: se a Camada 1 deixar passar um valor que a Camada 2 pega, qual controle já existente na sua própria organização mostraria à equipe que o controle de residência está se degradando?

## 📚 Plano de leitura
### Do artigo
- Nenhum link é citado no texto extraído. O repositório de exemplo é indicado como aws-samples/sample-local-zone-pii-firewall-pattern no GitHub, sem link; leia-o para ver o template do CloudFormation e o script de deploy.

### Para aprofundar
- Amazon Bedrock Guardrails e a API ApplyGuardrail — como as verificações de texto rodam antes e depois de uma chamada ao modelo, e o que elas não conseguem inspecionar.
- Regras da KVKK para transferência internacional — se dados pseudonimizados contam como transferência, algo que o artigo deixa para a assessoria jurídica.
- Engine de segredos de banco de dados do HashiCorp Vault — as credenciais dinâmicas e com expiração descritas no Passo 8.
- Domínios de arquitetura e definições centrais do TOGAF 9.2 — o vocabulário usado na lente de arquitetura.
- Registros de decisão de arquitetura — como registrar trade-offs como os da lista de decisões acima.

## Conceitos
- [Inferência local](/pt-br/concepts/ai-ml/local-inference.md)
- [Modelo de pesos abertos](/pt-br/concepts/ai-ml/open-weight-model.md)
- [Vazão/latência/custo de inferência](/pt-br/concepts/ai-ml/inference-tradeoffs.md)
- [Modelo estruturado de decisão](/pt-br/concepts/ai-ml/structured-decision-model.md)
- [Engenharia de prompt](/pt-br/concepts/ai-ml/prompt-engineering.md)
- [Human-in-the-loop](/pt-br/concepts/ai-ml/human-in-the-loop.md)
- [Criptografia](/pt-br/concepts/security/encryption.md)
- [Autenticação vs. autorização](/pt-br/concepts/security/authentication-authorization.md)
- [OpenID Connect](/pt-br/concepts/security/oidc.md)
- [OAuth 2.0](/pt-br/concepts/security/oauth2.md)
- [Controles de segurança de rede (firewalls, segmentação, IDS/IPS)](/pt-br/concepts/security/network-security.md)
- [Arquitetura zero trust](/pt-br/concepts/security/zero-trust-architecture.md)
- [Injeção indireta de prompt](/pt-br/concepts/security/indirect-prompt-injection.md)
- [Privilégio mínimo e defesa em profundidade](/pt-br/concepts/security/least-privilege.md)
- [Tolerância a falhas e redundância](/pt-br/concepts/backend-systems/fault-tolerance.md)
- [Cache](/pt-br/concepts/backend-systems/caching.md)
- [Atributos de qualidade e trade-offs](/pt-br/concepts/architecture/quality-attributes.md)
- [Governança de dados e qualidade de dados](/pt-br/concepts/data/data-governance-quality.md)
- [Pseudonimização](/pt-br/concepts/security/pseudonymization.md)
- [Proxy Reverso](/pt-br/concepts/backend-systems/reverse-proxy.md)

## 🔗 Conceitos
- [Embedding](/pt-br/concepts/ai-ml/embedding.md)
