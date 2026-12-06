# CARTILHA — o que mais importa num card

Gerada por `python3 -m nebli.banco_exemplares cartilha` do banco (não editar à mão: mudar `familias.jsonl`). **Negrito** = `**`, sublinhado = `__`. Exemplar inteiro, com tudo o que Davi disse: `python3 -m nebli.banco_exemplares ver <nid>`; por assunto: `buscar <termo>`; a família: `familia <id>`.

Regra de uso: todo autoral é comparado com um exemplar. Lacuna e negrito não se justificam por escrito: têm de existir e ser tão bons quanto os do Modelo.

## 1. O que mais pesa (conferir em todo card)

### 1.1 imagem · `imagem-focal-mostra-o-alvo` · voltou 3×
Conceito visual tem figura real, focal e coerente com o verso, que mostra exatamente a relação cobrada pela lacuna (estrutura, seta, nome, sexo e vista certos). Figura genérica do tema, esquema desenhado ou captura de texto não servem; abrir cada candidata e conferir o recorte final.
> “uma boa imagem tem pouca informação, mas direcionada em específico para o card”
- ✓ Modelo 1790981521328: A artéria **pancreaticoduodenal inferior** é o primeiro ramo da artéria {{c1::**mesentérica superior**}}
  verso: It anastomoses with the superior pancreaticoduodenal arteries (celiac trunk) / / [figura nebli-moore-fig-5-54.png]
- ✗ Anti 1792440398245: Forame interventricular
  verso: Plexo corióideo do terceiro ventrículo passa por ele e se une ao do **ventrículo lateral**
  Davi disse deste: “ERRADA A SETA”

### 1.2 explica · `escrita-uma-relacao-clara` · voltou 3×
Linguagem simples e concreta de livro, em ordem natural (contexto, agente ou atributo observável, nome no fim), uma relação por frente; sem ponto e vírgula, jargão vago, fórmula no lugar de frase ou duas frases independentes. Comando de escrita se cumpre mudando a estrutura da frase.
> “não fica claro o que quer explicar. isso é um bom card, mas mal escrito”
- ✓ Modelo 1791631347467: **HDAC inhibitors** prevent histones from being {{c2::__deacetylated__}}, maintaining genes such as tumor suppressors being {{c2::__transcribed__}}
  verso: [figura a4794dc612338ff62357e1a81d0dea71.jpg] / / - Approved for some lymphomas and multiple myeloma
- ✗ Anti 1795223752442: Blocking PD-L1 does nothing where the tumor shows it __by chance__ and {{c1::never induced}} a response: each mechanism carries its own **weight** in each tumor
  verso: Not every mechanism is present in every tumor / First **induce** a response, then release the brake
  Davi disse deste: “mal escrito!!!!! NÃO CONSIGO COMPREENDER!!”

### 1.3 imagem · `imagem-grande-e-legivel` · voltou 3×
A figura é grande o bastante para ler no celular (390 px) com o zoom de 60% de Davi e cabe sem precisar rolar muito: margem branca recortada, largura útil, painéis empilhados em vez de lado a lado, tabela com letra grande.
> “NO GERAL USO AUMENTO EM 60% NO ANKI, SAIBA DISSO PARA AJUSTAR TAMANHO DE IMAGEM E TEXTO SEMPRE”
- ✓ Modelo 1793199692880: **Warthin-Finkeldey giant cells** result from **measles virus** __{{c2::**surface F (fusion)**}} proteins__ acting on {{c1::**lymphocytes**::cell type}}
  verso: Measles F protein promotes fusion of neighboring lymphoid cells, producing multinucleated Warthin–Finkeldey giant cells in lymphoid tissue. These differ from the epithelial syncytia also produced by …
- ✗ Anti 1794746565229: Escavação retouterina
  Davi disse deste: “AUMENTAR IMAGEM NESSES CASOS, AINDA TÁ PEQUENA. NO GERAL USO AUMENTO EM 60% NO ANKI”

### 1.4 verso · `verso-porque-da-resposta` · voltou 2×
O verso responde por que a resposta da lacuna é aquela: mecanismo, consequência, vizinho que confunde, termo explicado ou exemplo clássico, algo que a frente não tem. Não repete a frente, não fica genérico, não solta nome nem fala do tema ou de fármaco fora da aula.
> “um bom comentário explicaria o porquê ao invés de só falar que deriva”
- ✓ Modelo 1791625434983: **Tregs** constitutively express {{c1::**CTLA-4**}}, which strips B7 from antigen-presenting cells
  verso: Without B7, APCs cannot activate effector T cells
- ✗ Anti 1792753633641: The oral **Sabin** vaccine replicates in the gut but cannot reach the {{c1::**CNS**}}, so it causes no paralysis
  verso: A few mutations changed where it can go, and thus its virulence.
  Davi disse deste: “genérico, faltou pq on comentário”

### 1.5 negrito · `negrito-resposta-e-pista` · voltou 2×
O destaque dirige o olhar para o que faz acertar, e tem de sair assim do pipeline. A resposta vai em negrito dentro de toda lacuna, inclusive de índice novo. Fora dela, sublinhar a pista curta: palavra ou sintagma nominal curto que, lido sozinho, puxa a resposta (pode ser um verbo isolado), nunca oração nem verbo com objeto. Negrito fora da lacuna só no termo que separa o card do vizinho (qualificador, ou o nome da estrutura quando ela distingue). No organizador, o título nomeia o eixo e cada linha tem a própria pista, sublinhada (1795111511021) ou em negrito quando é o qualificador (1791625427907). O assunto nunca é o único destaque. Teste: lendo só os destaques, sabe-se do que o card trata e qual é a pista.
> “o negrito deve direcionar o meu olhar para aquilo que me ajuda a acertar o card mais fácil, que não é o que tem sido feito”
- ✓ Modelo 1794322622946: An **imperforate anus** can result when the {{c1::**anal membrane**}} __persists__ or when the **urorectal septum** divides the cloaca abnormally.
  verso: A persistent membrane obstructs the **anal opening**. In a high malformation, the rectum can end above the pelvic floor. / / [figura bc10-cloaca-septacao.png]
- ✗ Anti 1794506376871: Each **helper T-cell pattern** is pushed by its own cytokine: / / - Th1: {{c1::IFN-γ}} / - Th2: {{c1::IL-4}} / - Th17: TGF-β plus {{c1::IL-6}}
  verso: A pattern that starts first keeps itself going, and its cytokines block the other patterns. / TGF-β …
  Davi disse deste: “sublinhado”

### 1.6 organizador · `organizador-uma-palavra-por-aspecto` · voltou 2×
Organizador em pé: título que nomeia o eixo, linha vazia, uma linha por item com pista de 1 a 2 palavras e resposta de preferência 1 (máximo 2); nenhuma linha sem lacuna e qualificador (mostly, classically) fora; explicação vai ao verso. Uma palavra vale para a lacuna, não deixa o título sem verbo.
> “em organizadores, economizar palavras é essencial”
- ✓ Modelo 1794420136378: Three routes of **metastatic spread**: / / - {{c2::**carcinomas**}}: {{c1::**lymphatic**}} / - {{c3::**sarcomas**}}: {{c1::**hematogenous**}} / - {{c4::**ovarian carcinoma**}}: {{c1::**cavities**}}
  verso: Carcinomas reach the sentinel node first / Thin-walled veins are easy to penetrate, so sarcomas spread by blood / Ovarian carcinoma sheds cells into the peritoneum
- ✗ Anti 1794420129031: **Hallmarks of cancer** (Hanahan & Weinberg): / / - **sustained** {{c1::proliferative signaling}} / - **evading** growth suppressors / - **resisting** {{c1::cell death}} / - **replicative** {{c1::immortality}} / - **inducing** {{c1::angiogenesis}} / - **activating** invasion and metastasis
  verso: Enabling characteristics: genomic instability and tumor-promoting inflammation. / Emerging: …
  Davi disse deste: “deixa menor, quero uma só palavra para lembrar de cada aspecto, mantendo no máximo duas”

### 1.7 explica · `explica-porque-na-frente` · voltou 1×
A frente carrega o mecanismo (por quê, como, o que causa, onde se encaixa) e a lacuna cai no nome que esse mecanismo produz. Nome solto, verbo vazio (is involved in, is associated with, has) ou frase de lâmina com uma palavra apagada não passam; descritivo só em fato-chave ou leitura de figura, com o porquê no verso.
> “card superficial não me agrega entendimento do pq”
- ✓ Modelo 1791631347467: **HDAC inhibitors** prevent histones from being {{c2::__deacetylated__}}, maintaining genes such as tumor suppressors being {{c2::__transcribed__}}
  verso: [figura a4794dc612338ff62357e1a81d0dea71.jpg] / / - Approved for some lymphomas and multiple myeloma
- ✗ Anti 1794313585305: Gut immunity **tolerates** food and commensals by default and switches to **defense** only when a microbe {{c1::crosses the epithelium}}
  verso: Food is essential and commensals protect the gut, so attacking either would harm the host. / That …
  Davi disse deste: “mt genérico não explica mecanismo de vdd”

### 1.8 resposta-entregue · `resposta-entregue` · voltou 1×
Tapar a lacuna e tentar responder sem saber: não pode sair por contexto, oposição, sigla, raiz ou cognato, termo repetido, via exclusiva, oração final ou irmão visível. A pista é o mecanismo ou atributo que só quem sabe liga ao nome; rótulo vazio também é defeito (indução fraca).
> “indução ruim, acerto por contexto, não por saber”
- ✓ Modelo 1793476864632: **Systemic mycoses** / / - Oval yeasts in macrophages: {{c1::Histoplasma}} / - Buds around a mother cell ( pilot wheel ): {{c1::Paracoccidioides}} / - Thick capsule with India ink: {{c1::Cryptococcus}}
  verso: All three are inhaled and start in the lung. / / Histoplasma comes from **bird and bat** droppings and can mimic tuberculosis. / Paracoccidioides affects rural **Latin America** and causes mouth …
- ✗ Anti 1792713388840: The liver occupies most of the right {{c1:: hypochondrium }} and the epigastrium, reaching the left hypochondrium
  Davi disse deste: “resposta tá na pergunta”

### 1.9 lacuna · `lacuna-no-que-se-decora` · voltou 1×
A lacuna fica no nome específico que vale decorar, que o mecanismo visível induz; nunca em verbo, adjetivo inferível, resposta genérica, detalhe secundário ou ideia que é para entender.
> “tem que cobrar decoreba num ou dois bons clozes E explicar um processo bem”
- ✓ Modelo 1791716407251: {{c1::**Foreign-body**}}** granulomas** surround material that macrophages cannot readily degrade
  verso: Large or indigestible material persists despite attempts at phagocytosis. / A retained suture illustrates this mechanism.
- ✗ Anti 1794491892634: Septic shock is the leading __cause of death__ in {{c1::**intensive care**}} units, with mortality of **25 to 50%**
  verso: Incidence rises with invasive procedures and more immunosuppressed patients. / DIC raises the …
  Davi disse deste: “cloze no lugar errado, era para estar na doença”

### 1.10 conteudo · `autoral-pequeno` · voltou 1×
Autoral rápido de ler: frente curta e verso de 1 a 3 linhas (referência: até 45 palavras no total, contado card a card, medir e avisar); cortar rótulo de abertura, parênteses, sigla repetida, detalhe lateral e terceira linha de verso, mantendo o elo do mecanismo. O limite é do card, não do deck.
> “cards autorais tão vindo mt grandes, adereça isso com prioridade pro revisore”
- ✓ Modelo 1794688536712: Entre as lâminas do **mesocolo transverso** correm as artérias e veias {{c1::**cólicas médias**}}
  verso: The middle colic artery is a branch of the superior mesenteric artery / / [figura coment2011-kh-colica-media.jpg]
- ✗ Anti 1794506377721: In the **neuroendocrine loop** of inflammation, IL-1 and IL-6 drive the hypothalamus (CRH) and the pituitary ({{c2::ACTH}}), and the adrenal releases {{c1::cortisol}}, which dampens the immune response
  verso: CRH is corticotropin-releasing hormone and ACTH is adrenocorticotropic hormone. / The loop is …
  Davi disse deste: “cards autorais tão vindo mt grandes adereça isso com prioridade pro revisore”

### 1.11 contexto · `contexto-card-sozinho`
Lido sozinho, meses depois e embaralhado, o card diz de que órgão, doença, processo ou fase (inclusive que é desenvolvimento) está falando; receptor e ligante com a célula de cada lado; qualificar qual núcleo, nervo ou giro.
> “um card tem que fazer sentido sozinho”
- ✓ Modelo 1793984252802: In a **healing wound**, oxygen stays low after the inflammatory phase because {{c1::**proliferating cells**}} building new tissue consume it
  verso: Inflammatory cells and proliferating repair cells consume oxygen while local vessels are damaged. Hypoxia stabilizes HIF-1, increasing VEGF expression and promoting capillary growth. / / [figura …
- ✗ Anti 1791023363069: Progenitor cells that migrate down into the gland become {{c1::secretory}} cells, renewed more slowly than surface cells
  Davi disse deste: “não fica claro que é de gastro”

### 1.12 aula-certa · `aula-certa-base-antes-de-clinica`
Só entra o que ensina um item desta aula e dura: processos antes de clínica, no máximo um card clínico por condição que a aula ou a prova cita; tratamento, conduta, epidemiologia, Step 2 e trivia ficam fora. AnKing entra como é, escolhido por servir a um item da aula, não por ser HY.
> “quero manter a ideia de que o anking tem que servir para algo específico da aula, de verdade”
- ✓ Modelo 1791000313954: **Vitamin K deficiency** may occur in {{c1::**newborns**}} due to __lack__ of {{c1::**colonic bacteria**}} that normally synthesize vitamin K
  verso: Vitamin K injection is given prophylactically to all newborns at birth to prevent hemorrhagic disease of the newborn
- ✗ Anti 1792166988890: What is the most common primary immunodeficiency ? {{c1::Selective IgA deficiency}}
  Davi disse deste: “excesso de card de clínica: isso aqui tudo é legal, mas eu vou aprender mais para frente no momento quero aprender a base bem”

### 1.13 conteudo · `cobrir-o-que-a-prova-pede`
Deck completo deixa reconstruir a aula e responder a prova, não só repetir cada lâmina. Deck raso é o que dá o resultado sem o porquê, e organizador ou visão geral não substitui os cards do porquê. Antes da busca, a lista ganha os cards de ligação que mais faltaram: visão geral ou organizador de cada conjunto que o deck cobre em vários cards parecidos (nos casos de Davi, grupos de três ou mais); contraste de cada par que se confunde (H1 × H2, hemaglutinação × inibição, simpático × parassimpático); o básico que a aula pressupõe e a prova cobra (o que inerva cada órgão, anatomia dos ductos); AnKing do tema e IO das estruturas do material de veterano, de preferência Kenhub com IO de qualidade. Card pedido em comentário é acrescentado, nunca troca o que existe.
> “deck ficou raso / faltou coisa no deck que cai na prova também, relações de livro/material de veterano/ prova / é essencial complementar / deck está raso!!!!!!!!!!!!! falta o porquê, não só o final”
- ✓ Modelo 1794790684914: __Inervação da língua__: / / 1/3 **posterior**, {{c2::**sensibilidade/gustação**}}: {{c1::**glossofaríngeo (IX)**}} / Músculos, {{c2::**motricidade**}}: {{c1::**hipoglosso (XII)**}}
  verso: IX carries both general sensation and taste / XII supplies tongue muscles except palatoglossus, supplied by X / / [figura c0112-1794790684914-focal-v2.jpg]
- ✗ Anti 1795688936884: Above the __esophageal hiatus__, fibers from both vagi form the {{c1::**esophageal plexus**}} and then regroup as anterior and posterior vagal trunks.
  verso: Esophageal plexus / It wraps the thoracic esophagus; the vagal trunks leave it at the hiatus / / …
  Davi disse deste: “nesse deck faltou card que menciona a inervação simpática e parassimpática dos órgãos não ficou claro para mim o quê inerva o quê”

### 1.14 lacuna · `lacuna-curta`
Cada lacuna tem 1 a 3 palavras (preferir uma ou duas), de preferência no fim da frase. Resposta longa se resolve deixando parte visível; pergunta de raciocínio cobra o termo, nunca a frase.
> “não quero ter que ficar com 5 palavras por cloze”
- ✓ Modelo 1794420136378: Three routes of **metastatic spread**: / / - {{c2::**carcinomas**}}: {{c1::**lymphatic**}} / - {{c3::**sarcomas**}}: {{c1::**hematogenous**}} / - {{c4::**ovarian carcinoma**}}: {{c1::**cavities**}}
  verso: Carcinomas reach the sentinel node first / Thin-walled veins are easy to penetrate, so sarcomas spread by blood / Ovarian carcinoma sheds cells into the peritoneum
- ✗ Anti 1795115396793: **Local invasion by a carcinoma** / / Loss of E-cadherin adhesion → {{c1::**Proteolysis of basement membrane and matrix**}} → {{c2::**Attachment to newly exposed matrix sites**}} → Directed migration through stroma.
  verso: Proteases clear a route and expose matrix-binding sites. Chemotactic cues and tumor-cell motility …
  Davi disse deste: “DEIXAR MENOS PALAVRAS POR CLOZE”

### 1.15 lacuna · `uma-resposta-so`
Só uma resposta pode completar a lacuna: sem x ou y, sem descrição ampla que admita várias. Tapar, pensar numa alternativa plausível e acrescentar na frente a função, o trajeto ou o critério que a elimina.
> “CLOZE PODE TER VÁRIAS RESPOSTAS”
- ✓ Modelo 1790981519924: **Intestinal lymph carrying chylomicrons** enters the left venous angle through the {{c1::**thoracic duct**}}.
  verso: Lacteals drain through intestinal lymphatics and the cisterna chyli into the thoracic duct. It empties at the junction of the left internal jugular and subclavian veins. / / [figura …
- ✗ Anti 1794688540912: A **bolsa omental** é a parte da cavidade peritoneal que fica {{c1::atrás do estômago}} e do omento menor
  verso: Its anterior wall is the stomach with the lesser omentum / / [figura …
  Davi disse deste: “cloze genérico: gate para isso pdoeria ter mts coisas como resposta do cloze, baixando a indução”

## 2. Modelo por tipo de card

### T1 · `t1-causa-mecanismo-consequencia`
Lembrar qual agente ou ação produz qual efeito e por quê: cadeia curta visível (intervenção, modificação, efeito), lacuna no agente ou no efeito nomeado, verso com a consequência para o sistema.
- ✓ Modelo 1791631347467: **HDAC inhibitors** prevent histones from being {{c2::__deacetylated__}}, maintaining genes such as tumor suppressors being {{c2::__transcribed__}}
  verso: [figura a4794dc612338ff62357e1a81d0dea71.jpg] / / - Approved for some lymphomas and multiple myeloma

### T2 · `t2-processo-em-ordem`
Reconstruir de onde vem, as etapas e o resultado: sequência real da aula visível entre as lacunas, o mesmo ato em substratos diferentes no mesmo índice e várias lacunas no mesmo fato quando cada uma é recuperável.
- ✓ Modelo 1792786399910: **siRNA silencing** / / Long **dsRNA cut** into siRNAs: {{c2::Dicer}} / Target **mRNA cut** in RISC: {{c2::Argonaute}}
  verso: **One guide strand** directs the complex to complementary mRNA. Extensive pairing permits cleavage by a catalytically active Argonaute. / / [figura nebli-bm54-sirna-via-p22-20261025.jpeg]

### T3 · `t3-contraste-criterio-comum`
Separar dois conceitos que se confundem: os dois lados na mesma frente, o mesmo critério visível em cada lado, mesmo índice (ou índices cruzados escolhidos por Davi), sem que um lado entregue o outro por oposição.
- ✓ Modelo 1795088287276: For** cartilage-forming tumors** the __benign__ name is {{c1::**chondroma**}} and the __malignant__ name is {{c1::**chondrosarcoma**}}.
  verso: The root names cartilage; cartilage is mesenchymal, so the malignant form takes -sarcoma and the benign one keeps -oma

### T4 · `t4-conjunto-organizado`
Recuperar os itens de um eixo definido pela aula ou fonte e o papel de cada um: título que nomeia o eixo, linha vazia, critério concreto por linha, lacuna no nome, agrupamento pelo que se recupera junto.
- ✓ Modelo 1793476864632: **Systemic mycoses** / / - Oval yeasts in macrophages: {{c1::Histoplasma}} / - Buds around a mother cell ( pilot wheel ): {{c1::Paracoccidioides}} / - Thick capsule with India ink: {{c1::Cryptococcus}}
  verso: All three are inhaled and start in the lung. / / Histoplasma comes from **bird and bat** droppings and can mimic tuberculosis. / Paracoccidioides affects rural **Latin America** and causes mouth …

### T5 · `t5-fato-chave-situado`
Lembrar um nome, número ou estrutura que vale saber: contexto que torna a resposta única, uma informação vizinha de graça quando possível, verso com o porquê, o tipo, a ordem ou o par, e figura focal.
- ✓ Modelo 1794688536712: Entre as lâminas do **mesocolo transverso** correm as artérias e veias {{c1::**cólicas médias**}}
  verso: The middle colic artery is a branch of the superior mesenteric artery / / [figura coment2011-kh-colica-media.jpg]

### T6 · `t6-leitura-de-figura`
Identificar na figura real o achado, a estrutura ou o valor: pergunta direta que depende da figura, figura focal e grande, verso dizendo como se lê; a descrição não pode entregar a imagem nem o cloze cobrir a estrutura.
- ✓ Modelo 1794499367757: [figura u19fa01-s40-curvas-abc.png] / / On these dose-response curves, which two reach the __same__ **maximal efficacy**? {{c1::**A and B**}}
  verso: Read **efficacy** at the plateau (Emax). Read **potency** along the concentration axis at half of each drug’s own Emax. A and B reach the same plateau, despite different concentrations.

### T7 · `t7-associacao-clinica`
Um card por condição com o achado ou mecanismo que sempre se associa a ela: condição visível, lacuna no achado, verso com sinônimo ou consequência em uma linha e figura.
- ✓ Modelo 1791628675571: The __diagnostic finding__ of {{c2:: chromoblastomycosis }} is brown, thick-walled {{c1::sclerotic bodies}} in pus, crusts or tissue
  verso: Seen on direct KOH examination of crusts or scrapings, and on biopsy / Also called muriform cells or copper pennies; they divide by septation / / [figura mb48-corpos-escleroticos.png]

## 3. Também vale (puxar o exemplar quando o card for desse tipo)

- **conteudo** `custo-efetividade`: Um card carrega mais de uma coisa útil sem custo extra: consequência em sequência, a informação vizinha deduzida ou retomada no verso; sem virar frase-parágrafo com dois objetivos. ✓1790972069911
- **conteudo** `uma-informacao-por-card`: Um objetivo por card: segunda frase com outro fato sai ou vira outro card; dentro do mesmo fato pode haver várias lacunas, cada uma com seu índice. ✓1795688945810 ✗1792697326995
- **contexto** `sigla-e-termo-explicados`: Sigla nunca sozinha na frente ou na lacuna (nome por extenso na frente ou no verso) e termo obscuro ou sinônimo explicado no verso. ✓1792261811401 ✗1791627548276
- **deck** `comando-corrige-a-dimensao-e-a-familia`: Comando repetido sem fala significa que a dimensão continua errada: corrigir aquela dimensão e os mesmos defeitos nos vizinhos; comando Shift em destaques avalia o deck de origem inteiro. Pedido de organizador cria card novo, sem sobrescrever o antigo.
- **explica** `principio-sem-metatexto-nem-experimento`: Escrever o fato ou o princípio direto, para levar para a vida: sem In the lecture view, sem narrar experimento, gráfico ou ano; o experimento que prova vai no máximo numa linha do verso. ✗1795119151604
- **explica** `reescrita-preserva-o-acerto`: Ao cumprir um comando, mudar só a dimensão pedida: manter fato, lacuna, relação elogiada e o elo causal; reescrita com can/may ou in models indica que o porquê saiu. Elogio preserva o atributo, mas a ressalva da mesma fala é corrigida. ✓1794500223206
- **explica** `especifico-nao-generico`: Nomear a célula, molécula, sinal e efeito concretos da fonte e dizer como acontece; frase que valeria para qualquer coisa ou lógica abstrata é reprovada. ✓1794491899516 ✗1791625427783
- **idioma** `idioma-ingles-anatomia-portugues`: Cards em inglês como o AnKing; anatomia sempre com frente (e caixa do Kenhub) em português e verso em inglês, declarado ou não no plano. ✓1794688536712
- **imagem** `imagem-procurar-antes-de-desistir`: Pedido de imagem ou conceito visual: procurar pelo significado do card (PT e EN) no AnKing da coleção, livro ou atlas da UC pela legenda, Kenhub, lâmina e cadáver antes de declarar sem figura; retirar figura sem pôr outra é pedido retirado, não cumprido. ✓1791000307177 ✗1794500221660
- **imagem** `imagem-variada-sem-repetir`: Não repetir a mesma figura entre cards: cada card com o alvo próprio; em anatomia variar ao longo do deck entre esquema do Kenhub, cadáver e lâmina da aula, uma forma por card; em percurso, atlas que rotule tudo o que o card cita.
- **io-kenhub** `io-mascara-caixa-seta`: Em IO, a seta fina para na borda da estrutura certa, a caixa fica em área livre ou margem (nunca sobre a anatomia), a máscara cobre o texto inteiro e carrega nos dois lados; comando de escrita em IO de livro ou desenho significa trocar pelo Kenhub. ✓1792697327353 ✗1795688935883
- **io-kenhub** `io-comentario-embaixo`: Todo IO tem uma linha curta embaixo (4 a 12 palavras, função ou relação, um negrito, sem repetir o nome): em inglês no geral; no Kenhub da UC07 em português, com fato que nenhum card do deck diz, verificado e visível na figura, que fica o maior possível sem rolar. ✗1792351068777
- **lacuna** `dica-de-categoria-sem-inicial`: Pergunta ampla ganha dica curta de categoria (2 a 3 palavras) dentro do cloze; iniciais nunca, e alternativas que facilitam a escolha também não (par de categorias como yeast/mold só quando Davi o aprovou naquele tipo de card). ✓1793301690845 ✗1792064618158
- **lacuna** `lacunas-juntas-no-mesmo-indice`: Duas lacunas que são partes do mesmo fato (par, nome e atributo, dois exemplos) ficam no mesmo índice; c1 e c2 só para fatos independentes ou sentidos de cobrança diferentes, com cada frente fazendo sentido. Cabe mais de um cloze por card, sempre com eixo. ✓1792166970014
- **negrito** `negrito-sem-excesso-nem-tema`: Poucos destaques, só no fragmento que separa uma linha ou card do vizinho: nunca linha, critério ou expressão inteira, nunca o tema do deck, palavra de estrutura da frase ou palavra que não induz; não deixar o destaque só no título. ✓1791625427907 ✗1794420110910
- **organizador** `organizador-lacunas-por-indice`: Até 3 lacunas por índice; lista maior ganha c2 (e seguintes) na mesma nota, em grupos que a aula reconhece. Família de partes de um todo fica num card só; se Davi pedir a lista inteira de uma vez, um índice único em todas. ✓1793199677933 ✗1794790685914
- **organizador** `quando-usar-organizador`: Organizador quando há confusão ou conjunto (pares parecidos, família de fatos, lista da aula, passos de técnica); mecanismo com duas condições e um desfecho é card normal que conta o processo; estruturas numa figura são IO com o organizador ao lado. ✓1792695019915 ✗1794313584255
- **organizador** `organizador-pista-concreta-que-induz`: Cada linha tem um critério concreto da fonte que induz o nome: rótulo genérico, linha que não cumpre a relação do título, cloze no detalhe secundário ou pista com a raiz da resposta são reprovados. ✓1794491899516 ✗1792677734151
- **organizador** `organizador-fonte-e-lista-completa`: Classificação sempre vinda de fonte usada no deck, nunca inventada; lista apresentada como completa traz todos os itens da fonte (ou diz examples), com um card que mostre o conjunto inteiro quando a lista se enumera. ✗1792695054792
- **organizador** `organizador-vai-e-volta`: Em pares estrutura e função ou nervo, e quando o eixo importa, cobrar nos dois sentidos: o par é c1 e a estrutura, o sistema ou a palavra que discrimina é c2. ✓1794790684914 ✗1794225832822
- **precisao** `precisao-sem-absoluto-falso`: Conferir mecanismo e relação na fonte (mais de uma se houver dúvida): sem absoluto falso, regra que não é regra ou exclusividade inventada; qualificar limite, gravidade e variação. Correção sugerida por exemplar não certifica o conteúdo.
- **precisao** `nome-anatomico-certo`: Nome conferido em duas fontes, o mínimo inequívoco na figura e específico (qual núcleo, nervo com número romano, qual ducto); a linha de organizador separa território sensitivo de motor quando for o caso. ✓1794495633565
- **repeticao** `repeticao-um-fato-um-card`: Um fato, um card: buscar nos decks vivos antes de criar; o secundário vira linha de verso de outro; cards parecidos ganham resposta e contexto próprios ou se fundem. Duplicata se reconhece por duas frentes que dão a mesma pista e escondem a mesma resposta; preservar o preferido e o histórico. ✗1792677741726
- **verso** `verso-curto-e-limpo`: Verso de 1 a 3 linhas curtas que caiba no campo de visão: frases diretas uma por linha, lista em linhas sem hífen ou marcador, sem travessão, Aplicação: ou excesso de ; e :, texto acima da imagem e dois <br> ao fim. O que sobra vai ao Tab. ✓1791625434983 ✗1794500231434

## 4. No banco, para quando precisar (5 famílias específicas)

`coerencia-do-deck`, `io-nome-completo-e-organizador`, `separar-sem-perder-historico`, `tabela-de-comparacao`, `traducao-so-anatomia-nomenclatura`
