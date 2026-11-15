# MODELOS DE AUTORAL — o que Davi já ensinou sobre card, com exemplares e anti-exemplares

**Leitura obrigatória INTEIRA em toda conversa, antes de escrever, corrigir ou revisar qualquer card** (F-20261112-CLAUDE-03: “PODE APLICAR A PROPOSTA 1 COM VÁRIOS EXEMPLARES, PARA TODA CONVERSA LER E SE GUIAR”; “TIRA ISSO DE PODER PULAR ESSA LEITURA PQ OUTRA CONVERSA LEU”; “o modelos autoral tem que ser realmente amplo, abordar os vários tipos de feedback que já deixei no anki […] o que é essencial ser analisado pra toda conversa o claude saber fazer autoral em conteúdo, forma da indução e formatação (negrito, tamanho comentário e sublinhado)”).

Fonte: os 967 comentários únicos que Davi deixou em 588 cards (`comentarios-cards.jsonl`, lidos inteiros em 12/11/2026), os X/“gostei”/“melhorei” e o estado dos cards que ele mesmo editou. Cada regra traz a fala literal dele e um par ✗/✓ com nid. O histórico nota a nota continua em `GUIA-2-EXEMPLARES.md`, `GUIA-3-ANTI.md` e `GUIA_CARDS.md` (consulta). **Comentário ou X novo que traga padrão que não está aqui entra aqui, na seção certa** (rodada de comentários, passo 5); o que ele substitui sai, para o arquivo ficar inteiro legível.

O pedido que resume tudo: “**isso aqui agrega algo no conhecimento ou está só para ficar bonito?** existem formas boas e ruins de criar cards” (1791627546552). “Um bom card **explica algo e ajuda a decorar**” (1791627549152). “Às vezes vc fica só seguindo regra ao invés de fazer as coisas bem feitas: aprende a fazer bons cards, AnKing-like em tamanho, linguagem, forma de apresentar e clareza” (1791716432060).

## Como usar (para cada autoral)

1. **O que este card quer ensinar?** Uma relação que dura (causa → efeito, etapa → resultado, critério → nome). Se a resposta for “um nome”, falta o porquê.
2. **Qual tipo de informação?** §T1–§T7 pela operação que a resposta exige.
3. **Leia as Partes A (conteúdo), B (indução) e C (formatação) e a seção do tipo.** Escolha o exemplar cuja relação é equivalente e copie a estrutura: onde fica o contexto, onde fica a lacuna, o que o verso acrescenta, onde vai o negrito.
4. **Escreva, tape a lacuna e tente acertar sem saber.** Se der pelo contexto, por oposição, pela sigla ou por um irmão visível, reescreva.
5. **Confira o checklist final** (fim do arquivo).
6. **Todo autoral é filho de um modelo elogiado** (F-20261112-CLAUDE-03: “cada autoral é filho de um modelo já consolidado que eu já elogiei; modelos por tipo de card”). Registre no `REVISAO-AUTORAIS.md`, na linha do autoral: `tipo: T<n>`, `MODELO <nid>` (um dos **Modelo** da seção §T<n> da Parte D), `ANTI <nid>` (qualquer **Anti** deste arquivo) e os trechos literais `modelo: "…"` e `anti: "…"` (≥ 30 caracteres copiados daqui), mais `semelhança:` (que relação do modelo foi herdada) e `adaptação:` (o que mudou). Gate `modelos_citados` (pipeline v19): modelo fora da seção do tipo, trecho que não existe no arquivo vigente ou autoral sem linha reprovam.

---

# PARTE 0 — ANÁLISE CRUZADA: o que Davi quer, o que é bom, o que é ruim

Lidos os 967 comentários de 588 cards e os 71 cards elogiados. Contagem de cards por queixa (um card pode ter várias): imagem 178 (30%); escrita estranha 64; verso ruim ou sem porquê 57, verso grande 10; negrito 60; organizador faltando ou ruim 31; sigla/termo obscuro 21; lacuna no lugar errado 20; card que não ensina 20; contexto faltando 15; lacuna longa 14; indução fraca 14; resposta visível 11; repetição 11; aula errada/clínica 7; duas respostas 5; iniciais 5. Somadas, as queixas de **indução** (lugar, tamanho, resposta visível, duas respostas, indução fraca, iniciais) chegam a ~70 cards — o segundo maior problema depois da imagem.

**1. O que ele quer de um card, na fala dele: “explica algo e ajuda a decorar”.** Os 71 elogiados têm sempre as duas metades: uma relação visível (por que, como, onde, de onde vem) e um nome curto na lacuna. Os condenados por “não ensina”, “bobo”, “o que isso sequer quer dizer?”, “só decoro” têm só uma metade: ou o nome solto (função do nervo I, “activation domain”), ou a explicação sem nada a decorar (“cloze em algo que não é para ser decorado, mas entendido”). Regra-síntese: **a frente carrega o mecanismo; a lacuna carrega o nome que esse mecanismo induz.**

**2. “Estranho” tem quatro causas recorrentes**, reconhecíveis cruzando os 64 comentários de escrita com o que ele mesmo mudou quando editou: (a) o card não diz o que quer ensinar (1791627549403: “O QUE EXPLICA? o que quer que eu decore?”); (b) palavra abstrata ou jargão (“subset”, “scaffolding”, “masking”, “zero efficacy”); (c) falta o contexto que situa (“não fica claro que é de gastro”, “faltou falar que era sobre embrio”); (d) ordem não natural ou “;” (a vasoconstrição da hemostasia). Nas edições dele a correção é sempre a mesma: **contexto primeiro, atributo concreto e observável no meio, nome no fim.**

**3. Induzir ≠ entregar — o ponto mais fino.** Ele reclama das duas pontas: “indução fraca / pouco induzível / não induz” (a frente não dá pista suficiente para buscar o nome: rótulos genéricos como “symmetry / envelope / size”) e “acerta pelo contexto / resposta por oposição / tá na pergunta” (a frente entrega). O ponto certo, visto nos elogiados (antifúngicos por alvo, RNAs por ação, micoses sistêmicas, HA × NA): **a pista é o mecanismo ou o atributo que só quem sabe liga ao nome** (“bind ergosterol” → polyenes; “oval yeasts in macrophages” → Histoplasma). Pista lexical (sigla, inicial, antônimo, termo repetido) é entrega; rótulo vazio é indução fraca.

**4. Mais conteúdo por card, mas recuperável.** Duas falas que parecem opostas — “pode ter mais de um cloze por card, assim economizamos cards”, “MAIS CLOZES POR VEZ” e “EXCESSO DE CLOZES”, “card mt longo”, “seria melhor dividir” — se resolvem nas edições que ele aprovou: **agrupar o que se recupera junto num índice, 2 a 4 lacunas por índice, cada lacuna de 1 a 3 palavras, dividir em c1/c2 quando passa disso** (efeito citopático 3+3; nervos espinais 5 números numa linha; enteric viruses c1/c2 cruzados). O que ele rejeita é quantidade sem eixo ou lacuna longa, não densidade.

**5. Verso: “profundos, mas pequenos”.** Reclama tanto do vazio (“só repete o card”, “cadê o porquê”, “poderia falar do morcego, não essa baboseira”) quanto do grande (“comentário gigantesco”, “se não nem leio”). Os versos elogiados têm **uma linha causal ou uma consequência e, se preciso, uma linha de vizinho/termo** (“Without B7, APCs cannot activate effector T cells”; “Less ergosterol, leaky membrane, growth stops”; micoses: uma linha por fungo com o gancho em negrito). Tudo o que passa disso vai ao Tab.

**6. Negrito: a evolução mostra a regra.** Em outubro a queixa era ausência (“FALTAM NEGRITOS”, “negrito tem que ser gate-hard”); depois, posição (“no lugar errado”, “não deixar só no título”); em novembro, excesso (“EXCESSO DE NEGRITO” nos organizadores com cada critério inteiro em negrito). As edições dele (salivary cells, memory T, micoses, mesogástrio, lobo quadrado) convergem: **negrito no universo ou no fragmento que separa uma linha da outra; sublinhado/itálico no atributo que leva à resposta; nunca a linha inteira; nunca dentro da lacuna.**

**7. Organizador é pedido quando há confusão ou conjunto, e reprovado quando inventa ou não induz.** Pedidos espontâneos (31 cards): pares que se confundem (HA × NA, IL-2 × IL-12, folículo × centro germinativo), conjuntos da aula (estímulos dos hormônios GI, CYP450, lábil/quiescente/permanente, camadas do cerebelo). Reprovações: classificação sem fonte (“meio arbitrária”), rótulos genéricos, lista incompleta (“lista tem que ter tudo, se não atrapalha”), deitado/numerado, iniciais, excesso de lacunas, título que não nomeia o eixo. E: pedido de organizador em comentário cria card novo, não sobrescreve o antigo.

**8. Imagem é o defeito mais frequente (30% dos cards comentados).** Quatro famílias: ausente em conceito visual; genérica com tudo (“pouca informação, mas direcionada”); pequena ou sem espaço; errada (seta errada, homem para card de mulher, imagem que não mostra o canalículo). Tudo o que ele elogiou em imagem é focal e grande o bastante para ler no celular.

**9. Card lido sozinho, meses depois.** Contexto (15) e sigla/termo obscuro (21) são a mesma queixa: o card depende de algo que não está nele. Teste: lido do nada, num deck embaralhado, ele diz de que órgão, processo ou fase está falando e o que significa cada sigla?

**10. Custo de revisão.** Repetição (11), aula errada e clínica (7), Step 2, trivia (“em quê agrega na minha formação?”): cada card custa revisões por anos; só entra o que ensina a aula e dura. O secundário vai para o verso de outro card (“diminui a quantidade de cards sem diminuir a quantidade de informação”).

**11. Regras que mudaram (vale a mais recente).** Iniciais nas lacunas foram pedidas no começo (“dica tipo 1ª letra”) e depois proibidas (“TIRA ISSO DE PÔR INICIAL DO PIPELINE”); vale a dica de categoria curta, não a inicial. Índice único em todo organizador foi pedido e depois relativizado pelas edições dele com c1/c2 cruzados (enteric viruses, efeito citopático): o índice segue o que se recupera junto. Pedido de “mais clozes” e de “dividir” convivem pela regra 4.

**12. O que ele sinaliza como seu ideal**, juntando os maiores elogios (HDAC “ótimo card”, antifúngicos “BOM CARD!!!!!”, micoses sistêmicas “melhorei muito, deixa como bem exemplar… é um card rápido, que lembra muita coisa e organiza minha cabeça”, influenza “ESSE FICOU TOP!!!!!”, nistatina “ÓTIMO CARD, JÁ RETOMA MTS COISAS DE UMA SÓ VEZ, COM COMENTÁRIO BOM E QUE SE MANTÉM NO MEU CAMPO DE VISÃO”): **rápido de ler, poucas palavras que induzem, várias coisas lembradas de uma vez, verso curto que agrega e fica no campo de visão, figura que ensina.**

---

# PARTE A — CONTEÚDO: o que o card ensina

## A1. Card ensina um processo, não um nome solto

Davi: “o que isso sequer quer dizer? card bom explica algo e ajuda a decorar; esse cria conceitos específicos e me joga como se decorar qualquer coisa servisse” (1791627549152). “card ruim, não ensina nada, só decora; para ser bom, seria a explicação do porquê é lower limbs que são afetados + cloze em algo de decorar” (1791628675323). “card com informação não storytelling: não aprendo nada, só decoro algo meio inútil” (1791023299366). “card tem que explicar e daí colocar cloze” (1793984254825). “outro card que me faz decorar, mas não situa o conhecimento em algum lugar” (1791630174420). “card falta realmente ajudar num processo, onde isso se encaixa” (1791631346241).

**Exemplar 1791631347467 — HDAC.** Davi: “isso é um bom exemplo de card que poderia ser simples, mas ensina e ajuda a decorar com extrema eficácia: poderia ser só um card perguntando o que faz HDAC, mas já há informação sobre inibidores dessa enzima e o resultado do que acontece ao inibi-lo + um comentário que aprofunda ainda mais. ótimo card”.
`HDAC inhibitors prevent histones from being {{c1::deacetylated}} resulting in genes such as tumor suppressors being {{c2::transcribed}}`
Copiar: intervenção → modificação → efeito; o card carrega uma cadeia e o nome.

**Exemplar 1791575691218 — hifas.** Davi: “bom exemplo de card de mecanismo, me ajuda a compreender coisas básicas de vários tipos de fungos assim; para aula de aspectos gerais, é isso que espero: coisas que me ajudam a compreender o fenômeno como um todo, para depois aprofundar”.
`Hyphae grow by elongating at their {{c1::tips}}, and a hyphal fragment can start a new colony`

**Exemplar 1791762420550 — agonista parcial.** Davi: “exemplo de bom card: ele realmente ensina algo e tem um cloze”.
`{{c1::Partial opioid}} agonists can cause {{c2::opioid withdrawal}} symptoms if the patient is also taking a full opioid agonist`

**Anti 1791627549152 — domínio solto.**
✗ `An activator has a DNA-binding domain and an {{c1::activation domain}} that recruits Mediator and RNA polymerase II`
✓ `A LexA–Gal4 hybrid binds DNA through LexA; Gal4 supplies the {{c1::activation domain}} that recruits transcription machinery` (Davi: “gostei do card agora, tá melhor”).
Lição: mostrar o que a parte faz (modularidade), não só que ela existe.

**Anti 1791628675323 — localização sem porquê.**
✗ `…chromoblastomycosis mostly affects the {{c1::lower limbs}}`  ✓ a frente diz o porquê (implantação por trauma com solo/plantas) e a lacuna fica no que se decora.

**Anti 1791631346241 — enzima sem lugar no processo.**
✗ `{{c1::DNA methyltransferases}} use SAM to methylate cytosine at CpG sites, helping establish or maintain transcriptional silencing`
Lição: dizer onde aquilo se encaixa na sequência da aula (o que vem antes, o que causa depois).

## A2. Custo-efetividade: um card carrega mais de uma coisa útil, sem virar Frankenstein

Davi: “exemplo de card que poderia ter uma consequência, já em sequência, sobre o que acontece quando ele não é transcrito, ajudando a decorar mais algo sem custo; precisamos usar mais o conceito de custo-efetividade” (1791627550702). “bom exemplo de card que conjuga duas informações: não precisa de um card pro ileum ser distal three-fifths, porque se sei o card do jejunum já sei o outro” (1790972069911). “ÓTIMO CARD, JÁ RETOMA MTS COISAS DE UMA SÓ VEZ, COM COMENTÁRIO BOM E QUE SE MANTÉM NO MEU CAMPO DE VISÃO” (1792175044587). “é um card rápido, que lembra muita coisa e organiza minha cabeça” (1793476864632).

**Exemplar 1790972069911 — jejuno.** `The jejunum makes up the proximal {{c1::two-fifths}} of the small intestine beyond the duodenum` · verso: `The ileum makes up the distal three-fifths`.
**Exemplar 1791000313954 — vitamina K.** Davi: “isso é um bom card clínico + agrega conteúdo”. `Vitamin K deficiency may occur in {{c1::newborns}} due to lack of {{c1::colonic bacteria}} that normally synthesize vitamin K` · verso: profilaxia ao nascer.
**Exemplar 1792753624591 — variação antigênica.** Davi: “ESSE FICOU TOP!!!!! ÓTIMO CARD!!!!! ele ainda retoma mais coisa no comentário, com imagem top”. `Antigenic variation of influenza viruses occurs with changes to viral {{c1::hemagglutinin (HA)}} and {{c1::neuraminidase (NA)}}` · verso retoma drift/shift com figura.

**Anti 1791627550702 — consequência ausente.**
✗ `Insulin, via AKT, phosphorylates FOXO1 and keeps it out of the {{c1::nucleus}}, so {{c2::gluconeogenic}} genes stay off` foi julgado “mal escrito”; a lição dele é pôr a consequência em sequência, no mesmo card, sem custo extra.

**Anti 1792786396137 — card longo demais.** Davi: “card mt longo, faltou negrito, comentário ruim, sem imagem, sem objetivo claro; pode ser dividido em mais para me ajudar a realmente compreender esse processo e lembrar dele”.
Lição: mais de uma informação, sim; frase-parágrafo com dois processos, não. Dividir quando há dois objetivos.

## A3. Repetição: um fato, um card; o secundário vai para o verso de outro

Davi: “card repetido com outro do álcool; o certo é deixar a informação do álcool como complementar no verso desse. isso é importante: **diminui a quantidade de cards sem diminuir a quantidade de informação**, tornando meu tempo mais eficiente” (1792677741726). “TEM UM OUTRO CARD IGUAL A ESSE, CRIAR AQUELE ERA DESNECESSÁRIO” (1791716410077). “tem um outro card mt parecido com esse, deixar os dois diferentes para realmente não terem a mesma resposta” (1791625422408). “TEM UM CARD PARA IL2 E UM PARA IL12 QUE FICAM SE CONFUNDINDO, ALTERA OS DOIS PARA FAZEREM MAIS SENTIDO” (1791625429033). “tem um card outro igual a esse, que cobra a mesma coisa, o que indica que o sistema de identificar para que ter mais card não funcionou” (1791557943483).

**Anti 1792677741726 — dois cards para o envelope.** ✓ fundir: o álcool vai como linha do verso do card do solvente.
**Anti 1791625422408 / 1791625429033 — IL-2 × IL-12.** ✓ cada card ganha resposta e contexto próprios (IL-2: expansão clonal autócrina; IL-12: diferenciação Th1 por células dendríticas/macrófagos), e o verso de um cita o outro.
**Anti 1791557943483 — Candida duplicada.** ✓ antes de criar, buscar nos decks NEBLI vivos e nos irmãos; o mesmo alvo em duas fontes não justifica duas revisões.

## A4. Aula certa, base antes de clínica

Davi: “os cards de clínica desse deck ficaram excedentes: é bom que seja **um só card de clínica, com a principal informação do assunto, uma informação que vou me lembrar e associar sempre àquela doença**. ex: resistência à insulina na DM” (1790972071259). “excesso de card de clínica: isso aqui tudo é legal, mas eu vou aprender mais para frente; no momento quero aprender a base bem” (1792166988890). “aula errada para esse card” (1791716408660, 1792241811997). “card no deck errado, era para estar no deck de dermatoses cutâneas” (1791557945582). “acho que não era a aula para isso, isso não veio da aula” (1790974689756). “card step 2 não precisa entrar ainda; gate-hard, não entra step 2 only” (1793803589750).

**Anti 1792166988890 — imunodeficiência mais comum num deck de base.** ✓ fica fora até a aula de clínica.
**Anti 1791716408660 — tipo IV no deck de granuloma.** ✓ o card mora na aula de hipersensibilidade e é associado, se preciso.
**Anti 1793803589750 — conduta antes de contraste (Step 2).** ✓ fora.

## A4b. AnKing a serviço da aula; processos de verdade, clínica bem menos (F-20261112-CLAUDE-06)

Davi: “TÁ TENDO EXCESSO DE CLÍNICA, QUE NÃO É O FOCO DE MTS AULAS, MAS FALTANDO PROCESSOS DE VERDADE / CLÍNICA CABE, MAS BEM MENOS / TEMOS QUE AUMENTAR A QUANTIDADE DE CARDS DIRETAMENTE RELACIONADOS À AULA / TÁ ENTRANDO UNS NADA A VER SÓ POR SEREM CLÍNICA”; “quero manter a ideia de que o anking tem que servir para algo específico da aula, de verdade”. Cruzado com “excesso de card de clínica: quero aprender a base bem” (1792166988890) e “é bom que seja um só card de clínica, com a principal informação do assunto” (1790972071259).

- O deck se mede por **quantos processos da aula ele faz reconstruir**, não por quantos HY tem. Cada card aponta o item da aula que faz lembrar (gate 5).
- AnKing entra porque **ensina um item da aula**; HY alto não basta. Seção do recurso de uma doença numa aula de processo: puxar o card de mecanismo; quadro e tratamento ficam fora ou no verso.
- Clínica: no máximo um card por condição que a aula ou a prova cita, com a associação que sempre se faz (Modelo 1791000313954). Tratamento, fármaco, epidemiologia, diagnóstico e conduta ficam fora salvo a aula ensinar (gate 10 mede ≤ 5% na frente dos cards).

**Anti 1472161037446 — tratamento numa aula de processo (70 Choque, 12/11).** ✗ `What is the treatment for hypovolemic shock? {{c1::IV fluids}}` — a aula ensina o mecanismo do choque, não a conduta.
**Anti 1474060029957 — tratamento genérico.** ✗ `Treatment of DIC involves addressing the {{c1::underlying cause}}` — não ensina processo nenhum da aula.
**Anti — micoses (UC03 P3, 12/11).** ✗ `Which fungicidal agent is used to treat onychomycosis? {{c1::Oral terbinafine}}`; `Candidal {{c1::endocarditis}} is commonly seen in {{c2::IV drug users}}` — entraram “por serem HY/clínica”, sem item da aula.

## A5. Precisão: sem absoluto falso, sem regra que não é regra

Davi: “card dá a impressão de que é só assim, o que é errado: há outras formas de secretar muco” (1790980913981). “trofia é desenvolvimento, não crescimento, porque atrofia não é crescimento” (1784308062198). “lado ou anormal? não sei e o card não explica, só confunde” (1784308057390). “isso é algo específico tb de subcutânea? cutânea não tem tb?” (1791628672372). “não seria mold phase?” (1791744812583). “uma lista assim tem que conter todos os casos, porque se não vou me confundir” (1792695054792). “lista tem que ter tudo, se não atrapalha” (1792624477502).

**Anti 1790980913981 — Brunner como se fosse a única fonte de muco.** ✓ qualificar (“submucosal Brunner glands add alkaline mucus”) e o verso cita as outras.
**Anti 1792695033589 — “every RNA virus must provide an RdRp”.** ✓ `Most RNA viruses without a DNA intermediate copy their genome using a viral {{c1::RNA-dependent RNA polymerase}}`.
**Anti 1792695054792 — lista incompleta apresentada como completa.** ✓ ou a lista é completa pela fonte, ou diz “examples” e cita a fonte.
**Anti 1784308062198 — “-trofia = nutrição”.** ✓ `Em atrofia e hipertrofia, -trofia indica {{c1::desenvolvimento}} do tecido`.

## A6. O card faz sentido sozinho, daqui a muito tempo

Davi: “um card tem que fazer sentido sozinho; isso do E não faz sentido sozinho” (1792624465974). “faltou especificar contexto do fígado quando for fazer o card daqui muuuito tempo” (1792713412056). “faltou falar que era sobre embrio” (1792659586974). “não fica claro que é de gastro” (1791023363069). “FALTOU ESPECIFICAR O CONTEXTO DE GRANULOMAS, FIZ ISSO, SALVA NA MEMÓRIA” (1792081423941). “card não faz mt sentido lido do nada” (1792695031215). “RdRp fica difícil de compreender do nada; ainda vc não consegue fazer cards que ensinam mt do nada” (1792695052983).

**Exemplar 1792081423941 (edição de Davi).** ✗ `The peripheral T-cell rim supports macrophages mainly through {{c1::cytokine signaling}}` → ✓ `In granulomas, the peripheral T-cell rim supports macrophages…`.
**Anti 1791023363069.** ✗ `Progenitor cells that migrate down into the gland become {{c1::secretory}} cells` → ✓ `In gastric glands, progenitor cells migrating toward the base become {{c1::secretory cells}}`.
**Anti 1792659586974.** ✗ `Origin of the gut wall layers: …` → ✓ `Embryonic origin of the gut wall layers: …` (embriologia diz na frente que é desenvolvimento).
**Anti 1792624465974.** ✗ `high E (lidocaine)` → ✓ `extraction ratio` por extenso.

---

# PARTE B — INDUÇÃO: a forma da frase e da lacuna

## B1. A lacuna fica no que se decora, não no que se entende

Davi: “o card aqui ficou com cloze em algo que não é para ser decorado, mas entendido” (1791628672372). “cloze em palavras que não são as mais específicas a serem decoradas” (1791627546552). “fiz um ajuste no card, aprende o que foi: cloze no que realmente é para decorar” (1791716407251). “cloze num local terrível” (1791631343592). “cloze num lugar ruim” (1791629594347, 1792677732026, 1792329948440, 1792659590325, 1793301691345). “tem que cobrar decoreba num ou dois bons clozes E explicar um processo bem” (1792695019665).

**Exemplar 1791716407251 (edição de Davi).** `{{c1::Foreign-body}} granulomas surround material that macrophages cannot readily degrade` — o nome a decorar na lacuna; o mecanismo visível.
**Anti 1791631343592.** ✗ `Histone N-terminal tails stick out of the nucleosome, so enzymes can {{c1::acetylate}} them and loosen the chromatin` (verbo).  ✓ lacuna na enzima ou na consequência nomeada.
**Anti 1791629587772.** ✗ `…die by {{c1::apoptosis}}` (genérico) → ✓ `…is {{c1::negative selection}}` (Davi: “me ensinando mais”).
**Anti 1793301691345.** ✗ `…assembly stops at the {{c1::scarcest}} component` (adjetivo inferível).
**Anti 1792659590325.** ✗ `…the fast-growing loop and the {{c1::liver}}` → ✓ cobrar o mecanismo (crescimento do intestino médio e do fígado excede a cavidade).
**Anti 1792677732026.** ✗ `…genomes and proteins are {{c1::assembled}} into particles` (verbo que a frase completa).

## B2. Uma resposta só

Davi: “nesse tipo de card, é horrível que haja x ou y, o certo é que haja uma palavra só; duas palavras não aumentam o valor pedagógico, só atrapalham” (1784308057250). “HÁ OUTRA RESPOSTA POSSÍVEL: B7 E CD28, tem que ser uma única resposta” (1791625431258). “várias respostas possíveis: fere o princípio da unicidade” (1790981519924). “cloze aqui poderia ter várias respostas, não ficou um bom cloze, único” (1790999838053). “tem duas respostas possíveis para os clozes, o que me deixa na dúvida e desorganiza meu pensamento” (1791625430082).

**Exemplar 1790981519924 (corrigido).** ✗ `From the lymph, chylomicrons reach the blood through the {{c1::thoracic duct}}` (cabe “lymphatics”) → ✓ `Intestinal lymph carrying chylomicrons enters the left venous angle through the {{c1::thoracic duct}}` (o trajeto situado elimina a outra resposta).
**Anti 1791625431258 — CD40 × B7.** ✓ a frente diz a função (troca de classe na célula B) e o verso separa os dois pares.
**Anti 1790999838053.** ✗ `Strong colonic contractions… are {{c1::mass movements}}` (cabe “peristalsis”) → ✓ critério que só o nome cumpre (poucas vezes ao dia, empurram até o reto).

## B3. A resposta não pode estar na frente

Davi: “card tem a resposta nele mesmo” (1791054012018). “há a resposta por oposição aqui” (1791023819869). “CARD QUE ACERTA PELO CONTEXTO” (1791575026669). “indução ruim, acerto por contexto, não por saber” (1791631345113). “card entrega a resposta em si mesmo completando a ideia” (1792330092316). “terceira parte do card entrega o cloze” (1792083296387). “card ruim: cloze é só a sigla e tá dada a resposta” (1791627549027). “resposta tá na pergunta” (1792713388840). “card obviamente dá a resposta nela mesma” (1791625435907).

**Anti 1791023819869 — oposição.** ✗ `During peristalsis, circular muscle immediately behind the bolus {{c1::contracts}}` (sai por oposição ao relaxamento à frente).
**Anti 1791575026669 — contexto.** ✗ `The upper esophageal sphincter {{c1::relaxes}} ahead of the pharyngeal wave, then {{c2::contracts}}…`.
**Anti 1791627549027 — sigla.** ✗ `…recognizes one to four copies of the {{c1::upstream activating sequence (UAS)}}` (a sigla na lacuna e o nome dado).
**Anti 1792713388840 — termo repetido.** ✗ `O fígado ocupa principalmente o {{c1::hipocôndrio}} direito… estendendo-se ao {{c1::hipocôndrio}} esquerdo.` → ✓ `O fígado ocupa principalmente o hipocôndrio {{c1::direito}} e o {{c1::epigástrio}}, podendo estender-se ao lado esquerdo.`
**Anti 1792083296387.** ✗ `In paracoccidioidomycosis, protection depends on {{c1::cell-mediated}} immunity` com a frase final revelando a resposta.

Teste obrigatório: tapar a lacuna e responder **sem saber**. Se acertar por contexto, por oposição, por sigla, por termo já escrito ou pela linha de cima, reescrever.

## B4. Lacuna curta: 1 a 3 palavras, de preferência no fim

Davi: “se há mais de 4 palavras no cloze tem que mostrar uma ou o tanto que for para o cloze ser de no máximo 3” (1792328894044). “card é bom de até 3 palavras, no máximo duas por vez” (1792695057292). “cloze mt grande: poderia ser só increase intestinal surface” (1790980910230). “cloze pode ser mais curto, ficou ruim de lembrar; cloze também fica melhor, quando dá, no fim da frase” (1790980911405). “poderia ser só gânglio inferior do nervo {{c1::glossofaríngeo}}; não quero ter que ficar com 5 palavras por cloze” (1792342683551). “AO INVÉS DE SUBSTÂNCIA BRANCA DO CEREBELO, O CLOZE DEVERIA SER ‘SUBSTÂNCIA BRANCA’” (1792697441328). “melhorei; gate para clozes com mts palavras: evitar quando der” (1792695024689).

**Anti 1791625435907.** ✗ `Tregs depend on {{c1::IL-2 secreted by activated conventional T cells}}` → ✓ `Tregs rely on {{c1::IL-2}} from other activated T cells to survive`.
**Anti 1792786400257.** ✗ `…silence its target by {{c1::Argonaute-mediated mRNA cleavage}}` → ✓ `{{c1::Argonaute}} cleaves the target mRNA`.
**Anti 1791630175095.** ✗ `{{c1::nonhomologous end joining (NHEJ) enzymes}}` → ✓ `error-prone {{c1::nonhomologous end joining}}`.
**Anti 1790980911405.** ✗ `Cells born in the crypt differentiate as they migrate {{c1::up the villus}}…` (lacuna de expressão no meio).

## B5. Dica de categoria quando a pergunta é ampla; nunca alternativas nem iniciais

Davi: “nesse tipo de cloze é bom que tenha dica no card virado antes, em específico, algo direto no cloze, tipo [part of duodenum and height related to the spine], mas mais curto, duas ou três palavras para direcionar, porque se não fica mt genérico” (1790973218382). “aqui poderia ter dica também, tipo branch of the SMA” (1790981522079). “faltou uma dica no cloze tipo: fase intestinal” (1791014714650). “card pode ter um só cloze e dica tipo yeast/mold no cloze antes de eu tentar acertar; a dica guia, assim o próprio card não entrega a resposta” (1791557940633). “PODE TIRAR INICIAIS. TIRA ISSO DE PÔR INICIAL DO PIPELINE TB, MESMO QUANDO É MAIS DE 3 CLOZES” (1792064618158).

**Exemplar 1790981522079.** `The {{c1::ileocolic::SMA branch}} artery supplies the terminal ileum, the cecum and, through its appendicular branch, the appendix`
**Exemplar 1792170508078.** `In eukaryotes, {{c2::RNA polymerase II}} may be inhibited by {{c1::α-amanitin::toxin}}`
**Anti 1792064618158 — iniciais.** ✗ `{{c1::pityriasis versicolor::p…}}` → ✓ sem inicial; a pista vem do critério visível da linha.
**Anti — alternativas.** ✗ `{{c1::thicker::thicker / thinner}}` → ✓ sem alternativa; dica de categoria (`::drug property`) só quando ambíguo. (Calibração Q6: “potency or efficacy” facilita demais.)

## B6. Linguagem simples, concreta, de livro; frase em ordem natural

Davi: “palavras mt abstratas, difíceis de lembrar; para lembrar, simplicidade e rigor valem mais” (1791716425502). “linguagem autoral ainda não está 100% AnKing-like, tipo ‘subset????’” (1791625431633). “card de novo com padrão de usar uma expressão forte que fica estranha e ambígua: quem não tem intrinsic activity? receptor or antagonist?” (1791762418773). “O QUE SCAFFOLDING SIGNIFICA DE FORMA PRÁTICA? existem palavras melhores” (1792787231967). “frase tem que ser mais compreensível” (1792695052983). “escrita zuada: parece que as palavras não são tão claras, o cloze quer dizer algo complexo” (1793984250726). “tipo de card ruim, com ponto e vírgula” (1791023270891). “cards autorais desse deck ficaram com linguagem pouco induzível” (1792786400608). “falta de escrita que capta a atenção” (1790999837929). “detalhe deixou card mt grande sem necessidade, isso aqui é meio away” (1791730463385).

**Exemplar 1793984250726 (corrigido).** ✗ `The first step of primary hemostasis is {{c1::transient vasoconstriction}}…; which is mediated by {{c2::reflex neural}} stimulation and {{c3::endothelin-1}} release` → ✓ `Right after a vessel is injured, the first step of hemostasis is a brief {{c1::vasoconstriction}}, triggered by a {{c3::neural}} reflex and by {{c2::endothelin}} from the endothelium`. Ordem: o que acontece → por quê; uma palavra por lacuna; sem “;”.
**Anti 1791630173170.** ✗ `Some lncRNAs assemble several proteins into one complex, acting as {{c1::scaffolds}}.` → ✓ `An lncRNA that binds several proteins into one complex acts as a {{c1::scaffold}}.`
**Anti 1792787231967 — jargão.** ✗ Xist “scaffolding” → ✓ `Recruiting silencing proteins onto its own chromosome: {{c1::Xist}}` (ação observável).
**Anti 1791762418773.** ✗ `An antagonist occupies the receptor but has zero {{c1::efficacy}}` (ambíguo) → ✓ `Affinity is the ability to bind the target, whereas {{c1::intrinsic activity}} is the ability to activate it once bound` (1791762418025).
**Anti 1791730463385.** ✗ `…compact {{c1::nucleoid}} through DNA interaction with the proteins HU and H-NS` → ✓ cortar o detalhe lateral.

## B7. Sigla nunca sozinha; termo obscuro explicado

Davi: “de novo, sigla só o card” (1791627548276). “quando for assim, não dá para deixar sigla fora do card” (1791631344117). “sigla de fora não dá” (1791631344241). “RdRp fica difícil de compreender do nada” (1792695052983). “faltou explicar o que é B1” (1791629590097). “faltou uma explicação do que é esse right crus” (1790972065436). “não sei o que é evaginação sacular” (1784300091178). “tem que ter no comentário a tradução disso, que é outro nome (nanquim)” (1791630910669). “num card assim, pode ter no comentário alguma informação dessa área, tipo o que é somestésica” (1792261811401). “comentário pode explicar suscetível, permissiva…” (1792753617695).

**Anti 1791627548276.** ✗ `…a subunit of the general factor {{c1::TFIID}}` → ✓ nome por extenso (transcription factor II D) na frente ou no verso.
**Anti 1791629590097.** ✗ `B-1 cells are marked by surface {{c1::CD5}}` → ✓ verso define B-1 (célula B inata, peritônio, IgM natural).
**Exemplar 1792261811401 (corrigido).** `O giro {{c1::pós}}-central é a área {{c2::somestésica}} primária` · verso diz o que é somestesia.

---

# PARTE C — FORMATAÇÃO

## C1. Negrito: contexto e ação fora da lacuna, só o fragmento que discrimina

Davi: “negrito tem que ser gate-hard, checado card a card” (1792659585105). “alguns cards autorais faltam negrito e sublinhado como no AnKing” (1791023270196). “FALTAM NEGRITOS: voltar colocando negritos em todos os autorais que faltam, seguindo o padrão do AnKing em detalhes” (1791575024496). “negrito no lugar errado; estuda o negrito dos AnKings, aprende e aprende a copiar” (1792695033589). “MT GRANDE O CARD, FALTOU DISTRIBUIR NEGRITO E NÃO DEIXAR SÓ NO TÍTULO” (1792695036313). “EXCESSO DE NEGRITO” (1792756972610, 1793199675147). “coloquei um negrito, aprende isso para entender o que fiz e porquê melhora tanto o card” (1791023355444). “MELHOREI O NEGRITO” (1791625427907). “outro exemplo de negrito que deveria se manter” (1794245986715). “negrito quando traduz também deve se manter” (1794245993191). “deck todo do kenhub faltando negrito, traduções do anking também” (1794245990717).

Os cards que Davi editou mostram o padrão (HTML real):

**Exemplar 1791023355444 (edição de Davi).** `<b>Salivary cells</b> with <u>round nuclei</u> and <u>dark apical granules</u> are {{c1::serous}} cells`
→ negrito no universo (Salivary cells); sublinhado nos dois atributos que induzem a resposta.

**Exemplar 1791625427907 (Davi: “MELHOREI O NEGRITO”).** `<b>Memory</b> {{c2::T-cell}} trafficking / <b>Lymph-node</b> homing: {{c1::central memory}} / <b>Peripheral-tissue</b> surveillance: {{c1::effector memory}}`
→ em cada linha só o fragmento que separa uma da outra (Lymph-node × Peripheral-tissue); nunca a linha inteira.

**Exemplar 1793476864632 (Davi: “melhorei muito, deixa como bem exemplar; bom uso de negrito, de itálico e sublinhado; tem poucas palavras, mas que induzem bem; comentário agrega, com negrito para direcionar o olhar”).**
Frente: `<b>Systemic mycoses</b> / - <i>Oval yeasts</i> in macrophages: {{c1::Histoplasma}} / - Buds around a mother cell (<i>pilot wheel</i>): {{c1::Paracoccidioides}} / - <i>Thick capsule</i> with India ink: {{c1::Cryptococcus}}`
Verso: `All three are inhaled and start in the lung. / Histoplasma comes from <b>bird and bat</b> droppings and can mimic tuberculosis. / Paracoccidioides affects rural <b>Latin America</b> and causes mouth ulcers. / Cryptococcus comes from <b>pigeon droppings</b> and causes meningitis in AIDS.`
→ negrito só no título; itálico no traço morfológico que discrimina; no verso, negrito no gancho de cada linha.

**Exemplar 1792659588301 (Davi: “melhorei o negrito”).** `- <b>ventral</b> mesogastrium gives the {{c1::lesser omentum}} / - <b>dorsal</b> mesogastrium gives the {{c1::greater omentum}}` → uma palavra em negrito por linha, a que faz a diferença.

**Exemplar 1792713391529 (Davi: “negrito mal posicionado, vou melhorar”).** `Na face visceral do fígado, o <b>lobo quadrado</b> fica entre a fossa da {{c1::vesícula biliar}} e a fissura do {{c1::ligamento redondo}}.` → negrito no objeto da pergunta.

**Exemplar 1792788316281.** `A <b>eukaryotic repressor</b> beside an activator can <u>cover its activation domain</u> and prevent recruitment of {{c1::coactivators}}.` → negrito no agente; sublinhado no mecanismo que induz a resposta.

**Anti 1792756972610 — EXCESSO DE NEGRITO.** ✗ `<b>Rotavirus diarrhea</b> / <b>NSP4 raises enterocyte Ca²⁺</b>: {{c1::secretory}} / <b>Lactase loss leaves luminal lactose</b>: {{c1::osmotic}}` (critério inteiro de cada linha em negrito) → ✓ só `NSP4`/`Ca²⁺` e `lactose` destacados.
**Anti 1793199675147 — EXCESSO DE NEGRITO + “NADA DIDÁTICO”.** ✗ todas as linhas do organizador de diagnóstico viral em negrito.
**Anti 1791014714525 — negrito na lacuna.** ✗ `{{c1::<b>gastric</b>}}` → ✓ `During the {{c1::gastric}} phase, <b>stomach distension and nutrients</b> stimulate <b>acid secretion</b>…`.
**Anti 1792695036313 — negrito só no título.** ✓ distribuir pelo contexto de cada item.

Regra prática: 1–2 destaques por frase (até 1 por linha no organizador); negrito = onde estou / quem age; sublinhado ou itálico = o atributo que leva à resposta; nunca dentro de `{{c::}}`; nunca a frase inteira. Na tradução de AnKing, o destaque da fonte é preservado (gate `destaque_anking`).

## C2. Sublinhado e itálico: o atributo que induz

Davi: “cards autorais poderiam ter negrito + sublinhado no padrão AnKing” (1791023355944). “faltando negrito e itálico em card autoral” (1791023303193). “negrito + sublinhado zuados; aprende como o AnKing faz profundamente e cria uma ideia para ter em todos os cards” (1791627547475). “FAZ UMA ANÁLISE PARA APRENDER COMO USAR NEGRITO E SUBLINHADO, ONDE FICA BOM” (1792788316281).

Uso: sublinhado no traço observável ou no mecanismo que separa a resposta do vizinho (`<u>round nuclei</u>`, `<u>cover its activation domain</u>`); itálico no nome de padrão morfológico ou no termo-imagem (`<i>pilot wheel</i>`, `<i>Thick capsule</i>`). Um ou dois por card. Não sublinhar só para enfeitar.

## C3. Comentário (verso): profundo, mas pequeno, com o porquê

Davi: “comentários têm sido mt grandes: eles têm que ser **profundos, mas pequenos, porque se não nem leio**” (1792695026035). “comentários tem sido mt grandes” (1792657543181). “comentário gigantesco” (1792695052637). “o bom card tem o porquê no comentário” (1792083296387). “comentário só repete o card; poderia ser tanta coisa: pq ele é assim, o que causa, alguma relação dele com qualquer coisa útil” (1791628676074). “um bom comentário explicaria o porquê ao invés de só falar que deriva” (1791625433083). “COMENTÁRIO PODERIA FALAR DO MORCEGO, NÃO ESSA BABOSEIRA” (1791630905518). “COMENTÁRIO PODE AGREGAR ALGO SOBRE A DOENÇA REALMENTE” (1791628675198). “poderia aprofundar mais no comentário, não fazer uns comentários away: como faz isso?” (1791716418424). “FALTA MENCIONAR O QUE ISSO FAZ NO COMENTÁRIO, O QUE LIGA COM FOXP3” (1791625435783). “comentário poderia explicar o que é cada um dos clozes” (1791631346842). “não ficou clara a diferença disso pro reader writer” (1791631347092). “falta mencionar a diferença de folículo e germinal center” (1791629593971). “excesso de ; e : no comentário” (1790972070958). “comentário com IA ; : ,” (1790981526502). “tirar o travessão de todos os comentários e deixar eles diretos” (1791625435907). “comentário tem que estar em tópicos aqui” (1792659604802). “deixa o comentário especificando em tópicos” (1793784424989). “colocar ordem de forma sucinta no comentário” (1793984252425). “quero que dê dois enters de espaço da última coisa escrita” (1792786400608). “o comentário também ficou abaixo da imagem, o que é ruim” (1790972069412). “TEM MTS COMENTÁRIOS VINDO ZUADOS: ESTUDA OS DO ANKING, ENTENDA O PADRÃO” (1793301692919). “esse comentário do Tab com 1, 2, 3 e 4 não gostei; dá para achar formas melhores de explicar com storytelling” (1791014716874).

Tamanho: **1 a 3 linhas curtas** (até ~40 palavras; acima de 51 reprova no lint v9). O verso faz uma destas coisas, de preferência com algo que a frente não tem:
- **porquê / mecanismo** (por que é assim);
- **consequência** (o que acontece se falhar, o que causa adiante);
- **vizinho que confunde** e a diferença (CD40 × B7; folículo × centro germinativo; DNMT1 × reader–writer);
- **termo obscuro explicado** (B-1, right crus, somestésica, nanquim = India ink);
- **ordem pedida** em linhas (contínuo → fenestrado → sinusoide);
- **o exemplo concreto** que Davi associa (morcego no Histoplasma; RSV na proteína F).

Forma: frases diretas, uma por linha (`<br>`); tópicos quando é lista; sem travessão, sem “Aplicação:”, sem excesso de “;” e “:”; texto acima da imagem, nunca embaixo; dois `<br>` de espaço depois da última linha.

**Exemplar 1791625434983.** verso: `Without B7, APCs cannot activate effector T cells` (consequência em uma linha).
**Exemplar 1792695019413.** verso: `Receptors are ordinary host molecules (CD4, ICAM-1, CD21, sialic acid)<br>No receptor, no infection, even if the cell is permissive`.
**Exemplar 1791625422657.** verso: `Macrophages secrete IL-12 causing differentiation to Th1<br>Th1 cells then secrete IFN-γ to stimulate macrophages`.
**Exemplar 1791557942606.** verso: `Less ergosterol, leaky membrane, growth stops`.
**Exemplar 1792175044587** (Davi: “COMENTÁRIO BOM E QUE SE MANTÉM NO MEU CAMPO DE VISÃO”): verso curto que retoma as utilizações da nistatina.

**Anti 1791630905518.** ✗ verso vazio sobre via respiratória → ✓ `Microconidia in soil with <b>bird and bat</b> droppings are inhaled`.
**Anti 1791628676074.** ✗ verso repete a frente (Actinomyces anaeróbio) → ✓ por que vive na gengiva e o que causa.
**Anti 1792695052637 / 1792657543181.** ✗ verso de 5+ linhas → ✓ duas linhas com o essencial; o resto vai ao Tab.
**Anti 1791625435783.** ✗ IPEX sem dizer o que FOXP3 faz → ✓ `FOXP3 drives Treg development; without Tregs, autoimmunity starts in infancy`.

## C4. Organizador: em pé, um eixo, uma linha por item, cloze no essencial

Davi: “card organizador serve precisamente para isso: comparar coisas diferentes e organizar na minha cabeça as ideias” (1791631343842). “coisas parecidas assim precisam de organizador para não confundir” (1792695019915). “BOM CARD!!!!! ajuda a organizar bem as ideias; melhor tipo de card para conceitos mt juntos” (1792065031181). “tópicos mal escritos, tem que ficar em pé, tipo os cards de constrição esofágica” (1791984889849). “tríade assim tem que vir em tópicos com c1 c2 c1” (1791628675824). “pode ter mais de um cloze por card, estilo tópico, assim economizamos cards” (1792330249686). “MAIS CLOZES POR VEZ” (1792695033836). “EXCESSO DE CLOZES” (1792175889534). “excesso de clozes, seria melhor dividir; deixei bom agora, aprende” (1793199677933). “ajusta e agrupa 2 clozes por card” (1792695057292). “esses cards organizadores não podem ter classificação inventada por vc, tem que ter uma fonte” (1792677733803). “a organização dos gate-hards tem que vir de uma organização feita em alguma fonte usada para construir o deck” (1792624459224). “card mt away, não organiza nada” (1792677738580). “card de conexão ruim, não me ajuda a organizar a ideia” (1792695018289). “boa ideia de card, mal aplicado no nome do que organiza” (1792695057292). “COMEÇA A POR ESSE ESPAÇO NOS ORGANIZADORES” (1792787231967). “quando eu pedir pra criar um organizador num comentário é importante que vc crie outro card ao invés de só escrever por cima, para eu não perder o card anterior” (1790999836655). “TEM QUE TER UM ORGANIZADOR DE PERMANENTE, QUIESCENTE E LÁBIL ALÉM DOS 3 CARDS QUE JÁ HÁ” (1793875226722). “FALTOU COBRIR TUDO DA IMAGEM NOS ESCOLHIDOS E COLOCAR 2 CARDS DE 3 CLOZES POR CARD” (1793875232776).

Formato: título que diz o eixo → linha vazia → uma linha por item com o critério visível (3–8 palavras) e a lacuna no nome a lembrar. Mesmo índice para o que se recupera junto; até ~4 lacunas por índice; conjunto maior se divide em grupos que a aula reconhece (c1/c2). Classificação sempre de fonte. Organizador de comparação coexiste com os avulsos que ensinam mecanismo próprio; avulsos cobertos pelo organizador são suspensos.

**Exemplar 1792065031181 — antifúngicos por alvo.** `Antifungals by target: / - bind ergosterol: {{c1::polyenes}} / - block ergosterol synthesis: {{c1::azoles}} / - block β-glucan synthesis: {{c2::echinocandins}} / - block nucleic acid synthesis: {{c2::flucytosine}}`
**Exemplar 1792787231967 — RNAs reguladores.** `<b>Regulatory RNAs</b> act by:<br><br>Folding into a ligand-sensitive shape: {{c1::riboswitch}}<br>Base-pairing with a target RNA: {{c1::siRNA}}<br>Recruiting silencing proteins onto its own chromosome: {{c1::Xist}}`
**Exemplar 1792695019915 — HA × NA.** `Influenza and sialic acid: / {{c1::Hemagglutinin}}: binds it to enter / {{c1::Neuraminidase}}: cleaves it to leave` (Davi: “agora ficou top”).
**Exemplar 1792753605841 (Davi: “melhorei, aprende”).** `<b>Enteric viruses:</b><br><br>- <b>localized</b>: {{c1::rotavirus}}, {{c2::norovirus}}<br>- <b>systemic</b>: {{c2::poliovirus}} (CNS), {{c1::hepatitis A}} (liver)` · verso: `Both start in the intestinal epithelium, but only systemic ones go on to viremia.` Índices escolhidos por ele: não uniformizar.
**Exemplar 1793301692166 (Davi: “MELHOREI, APRENDE”).** `<b>Multinucleated cells</b> can form by two mechanisms:<br><br>- Viral fusion: {{c1::syncytium}}.<br>- Macrophage in a granuloma: {{c1::giant cell}}.`
**Exemplar 1793199677933 (Davi: “deixei bom agora, aprende”).** efeito citopático em dois grupos de três (c1 morfologia/adesão/lise; c2 fusão/inclusões/apoptose), em vez de seis lacunas juntas.
**Exemplar 1792713403703 (Davi: “lindo card”).** `Trajeto da bile: Ductos hepáticos direito e esquerdo → Ducto {{c1::hepático comum}} + ducto {{c1::cístico}} → Ducto colédoco → {{c1::Ampola}} hepatopancreática → Papila duodenal maior` (cadeia espacial).
**Exemplar 1792588686955 (Davi: “melhorei”).** `Há {{c1::8}} pares de nervos espinais cervicais, {{c1::12}} torácicos, {{c1::5}} lombares, {{c1::5}} sacrais e {{c1::1}} coccígeo` (cinco números num card, pela ordem).
**Exemplar 1793986738340 (Davi: “melhorei”).** `Platelet aggregation: / Pro-aggregation - {{c2::TXA2}} - released by platelets / Anti-aggregation - {{c1::PGI2}} and {{c1::NO}} - released by endothelial cells`.
**Exemplar 1791762419322 (Davi: “bom exemplo de card organizador de ideias”).** `Pharmacological agonism includes full, partial, {{c1::inverse}} and biased agonists`.

**Anti 1793784421465 — cloze no detalhe.** ✗ `IV: T cells activating {{c1::macrophages::m…}}` → ✓ `IV · direct cytotoxicity or macrophage activation: {{c1::T cells}}` (Davi: “indução fraca, tem que induzir o mais importante”).
**Anti 1792677734151 — rótulos sem relação.** ✗ `Structural description of a virion: Capsid {{c1::symmetry}} / {{c2::Envelope}} / {{c1::Size}}` (Davi: “INDUÇÃO RUIM dos clozes”, “indução fraca”).
**Anti 1792175889534 — EXCESSO DE CLOZES.** ✗ cinco formas clínicas de esporotricose em c1 com iniciais.
**Anti 1791984889849 — deitado.** ✗ `1) acute phase: …, 2) subacute…` → ✓ em pé.
**Anti 1792787428653 — “CARD RUIM, indução fraca”.** ✗ `The pattern of a viral infection depends on: the virus… {{c1::tropism::t…}} / the {{c1::route::r…}} / the host {{c1::immune response::i…}}` (rótulos genéricos sem critério que induza).
**Anti 1792624477502 — lista incompleta.** ✗ CYP450 com dois exemplos → ✓ “lista tem que ter tudo, se não atrapalha”: a lista da fonte inteira, em grupos.

## C5. Imagem: real, direcionada, legível, no verso acima do nada

Davi: “uma boa imagem tem pouca informação, mas direcionada em específico para o card” (1790972070958). “aqui a imagem não me ajuda a entender o que é o canaliculus” (1791023364492). “card sobre mulher e imagem de homem” (1790978724448). “imagem tem que ter, baseando-se nos que já tem” (1792659598025). “TAMANHO DA IMAGEM: COLOCA GATE PARA AVALIAR ISSO, estão saindo mt pequenas” (1793199677071). “tirar fonte sempre de debaixo da imagem (gate-hard) porque isso distrai” (1793199677071). “tamanho da imagem poderia ser reduzido, para caber sem eu ter que descer quando abrir o card” (1790972067861). “aumenta as imagens e dá um espaço entre comentário e imagem” (1792659591802). “imagens ruins para identificação; teria sido melhor puxar de algum livro ou do Histology Guide” (1790980912277). “quebra ao meio a imagem, assim fica mais atômico” (1791826292220). “seta para o local errado” (1790973210308). “olha o nome e garante que tá batendo” (1792713393203). “BELO USO DA TABELA” (1791557941758). “cabe bem uma tabela com os tipos de papillae” (1791023352068). “TAMANHO DAS TABELAS NESSES CARDS NÃO FICOU ADEQUADO, LETRA PODE FICAR MAIOR E TER MENOS ESPAÇO PRAS LATERAIS” (1791628675198).

**Variância de imagem em anatomia (F-20261114-CLAUDE-02).** Davi: “dá para colocar, nos cards teóricos, imagem do kenhub + imagem de cadáver dos decks de referência + imagem do próprio slide / assim, há variância na forma de ver a estrutura, melhorando o deck / aplica essa forma como padrão: ir variando conforme houverem imagens boas”. No deck de anatomia, a mesma estrutura é vista de três formas ao longo do deck: esquema do Kenhub, foto de cadáver dos acervos de referência e a peça da lâmina da aula. **Uma forma por card** (não três figuras empilhadas no verso), sempre a figura focal e legível; quando só há uma forma boa, usa-se ela. Alguns IO também alternam entre a figura do Kenhub e a peça da aula.

**Exemplar 1790981521328** (Davi: “imagem top, esse card ficou muito bom”): a figura mostra só o ramo cobrado.
**Exemplar 1793199692880** (Davi: “bom tamanho da imagem”): micrografia focal que ocupa a largura útil.
**Exemplar 1793984252802** (Davi: “BOA IMAGEM”): gráfico temporal da lâmina que mostra a relação cobrada.
**Exemplar 1791627547602** (Davi: “boa imagem”): promotor com Pol II e fatores gerais, nada além.
**Anti 1791023364492.** ✗ figura que não mostra o canalículo cobrado.
**Anti 1793199677071.** ✗ 380 px fixos + `<small>Aula MB60, slide 22</small>` embaixo → ✓ painel do slide 22, `width:100%;max-width:850px;height:auto`, fonte só no registro da corrida.
**Anti — esquema desenhado.** ✗ `influenza-ha-na-20261031.png` (desenho do executor) → ✓ `mb58-na-slide134` (painel real).
**Anti 1793472242503** (Davi: “imagem péssima, CARD ESTRANHO”): captura de quatro parágrafos de texto no lugar de uma curva.

## C6. Idioma

Inglês, como o AnKing (Davi: “CARDS DO DECK FICARAM TRADUZIDOS: RESOLVER ISSO… CARD EM INGLÊS EM TODOS OS DECKS”, 1791743349160; “gostei desse, mas poderia estar em inglês”, 1791983679330). Anatomia: frente em português, comentário em inglês (“deck desse de anatomia deveria ser todo em português, com comentário em inglês”, 1792713392280).

---

# PARTE D — MODELOS POR TIPO DE CARD (todo autoral é filho de um destes)

Só entram aqui como **Modelo** cards que Davi elogiou explicitamente (X/gostei, “melhorei”, “bom card”, “top”, “ótimo”, “boa imagem”, “lindo card”). Para cada autoral: escolher o tipo pelo que a resposta exige, escolher o modelo cuja **relação** é equivalente (não só a aparência), herdar a estrutura (posição do contexto, da pista e da lacuna; tipo de verso; destaque) e trocar o conteúdo. Se nenhum modelo do tipo serve, o autoral não está pronto: repensar o tipo ou o conteúdo. Modelo novo só entra quando Davi elogia um card novo.

## §T1. Causa → mecanismo → consequência
Operação: lembrar qual agente/ação produz qual efeito e por quê. Herdar: cadeia curta visível; lacuna no agente ou no efeito nomeado; verso com a consequência para o sistema.
**Modelo 1791631347467** (“ótimo card”). `HDAC inhibitors prevent histones from being {{c1::deacetylated}} resulting in genes such as tumor suppressors being {{c2::transcribed}}`
**Modelo 1791625434983** (X). `Tregs constitutively express {{c1::CTLA-4}}, which strips B7 from antigen-presenting cells` · verso: `Without B7, APCs cannot activate effector T cells`
**Modelo 1792695019413** (X). `Adsorption binds a receptor that only some cells express, so the receptor largely determines viral {{c1::tropism}}`
**Modelo 1791557942606** (X). `Azoles inhibit the conversion of {{c1::lanosterol}} to {{c1::ergosterol}}` · verso: `Less ergosterol, leaky membrane, growth stops`
**Modelo 1790974691657** (X). `GI tract diverticula classically arise where the {{c1::vasa recta}} perforate the {{c2::muscularis externa}} (weak point in colonic wall)`
**Modelo 1791557945582** (X). `{{c1::Dermatophytes}} contain {{c2::keratinase}}, allowing them to subsist off keratin, a protein resistant to most organisms`
**Modelo 1793984252802** (“BOA IMAGEM”). `In a healing wound, oxygen stays low after the inflammatory phase because {{c1::proliferating cells}} building new tissue consume it`
**Modelo 1791575691218** (“é isso que espero”). `Hyphae grow by elongating at their {{c1::tips}}, and a hyphal fragment can start a new colony`
**Modelo 1791762420550** (“exemplo de bom card”). `{{c1::Partial opioid}} agonists can cause {{c2::opioid withdrawal}} symptoms if the patient is also taking a full opioid agonist`
Anti do tipo: **Anti 1792695019665** (gp120/gp41: “explicação ruim do mecanismo”); **Anti 1791631345113** (acerto por contexto); **Anti 1791628675323** (localização sem porquê).

## §T2. Processo ou formação em ordem
Operação: reconstruir de onde vem, as etapas e o resultado. Herdar: sequência real da aula; etapas visíveis entre as lacunas; mesmo ato em substratos diferentes no mesmo índice.
**Modelo 1792786399910** (“melhorei, anota como exemplar”). `siRNA silencing / Long dsRNA cut into siRNAs: {{c2::Dicer}} / Target mRNA cut in RISC: {{c2::Argonaute}}`
**Modelo 1792713404156** (“MELHOREI, aprende”). `O ducto {{c2::colédoco}} resulta da união do ducto {{c1::cístico}} com o ducto {{c1::hepático comum}}.`
**Modelo 1792713403703** (“lindo card”). `Trajeto da bile: … Ducto {{c1::hepático comum}} + ducto {{c1::cístico}} → Ducto colédoco → {{c1::Ampola}} hepatopancreática → Papila duodenal maior`
**Modelo 1793476863707** (X). `Gastric stem cells sit in the gland {{c1::isthmus::region}}: / - daughters moving up become {{c1::surface mucous}} cells / - daughters moving down become {{c1::mucous neck}}, parietal, chief and {{c1::enteroendocrine}} cells`
**Modelo 1792695018715** (X). `Viral cycle: - {{c1::adsorption}} - {{c1::penetration}} - {{c2::uncoating}} - synthesis of proteins and genome - {{c3::assembly}} and maturation - {{c3::release}}`
**Modelo 1793889229410** (X). `Na neurulação, as {{c2::pregas neurais}} fundem-se na linha mediana para formar o {{c1::tubo neural}}.`
**Modelo 1791744812583** (“ficou top esse card”). `In paracoccidioidomycosis, conidia from the environmental {{c1::mold}} form are inhaled, and in tissue the fungus becomes a {{c1::yeast}}`
**Modelo 1794245990215** (“MELHOREI, APRENDE”). `O cerebelo recebe a propriocepção {{c3::ipsilateral}} da {{c1::medula espinal}} pelo pedúnculo cerebelar {{c2::inferior}}`
Anti do tipo: **Anti 1792786400257** (passo isolado sem o ciclo); **Anti 1792695021189** (etapa sem o processo na frente); **Anti 1793984250726** (ordem invertida, “;”).

## §T3. Contraste por critério comum
Operação: separar dois conceitos que se confundem pelo sinal que os distingue. Herdar: os dois lados na mesma frente, critério visível em cada lado, mesmo índice (ou índices cruzados escolhidos por Davi).
**Modelo 1792166970014** (X). `Autoimmune diseases come from {{c1::adaptive}} immunity, and autoinflammatory diseases from {{c1::innate}} immunity`
**Modelo 1792175047836** (X). `Dermatophyte spores coating the outside of the hair shaft form an {{c1::ectothrix}} infection, and spores inside it an {{c1::endothrix}} infection`
**Modelo 1791575690369** (X). `Yeasts reproduce asexually mainly by {{c1::budding}}, which gives unequal cells, whereas {{c1::binary fission}} gives two equal cells`
**Modelo 1792697136054** (X). `O forame {{c1::intervertebral}}, lateral, dá saída ao nervo espinal; o forame {{c2::vertebral}}, central, aloja a medula`
**Modelo 1791628674574** (“melhorei o card”). `Sporothrix is a cigar-shaped budding {{c1::yeast::yeast/mold}} in tissue and a {{c1::mold::yeast/mold}} on plants and soil`
**Modelo 1791716425974** (“ajeitei, aprende”). `Neither {{c1::caseous necrosis}} nor {{c2::giant cells}} are required to diagnose a granuloma`
**Modelo 1793301692166** (“MELHOREI, APRENDE”). `<b>Multinucleated cells</b> can form by two mechanisms:<br><br>- Viral fusion: {{c1::syncytium}}.<br>- Macrophage in a granuloma: {{c1::giant cell}}.`
**Modelo 1792695019915** (“agora ficou top”). `Influenza and sialic acid: / {{c1::Hemagglutinin}}: binds it to enter / {{c1::Neuraminidase}}: cleaves it to leave`
**Modelo 1791625427907** (“MELHOREI O NEGRITO”). `<b>Memory</b> {{c2::T-cell}} trafficking / <b>Lymph-node</b> homing: {{c1::central memory}} / <b>Peripheral-tissue</b> surveillance: {{c1::effector memory}}`
Anti do tipo: **Anti 1791625431258** (CD40 × B7, duas respostas); **Anti 1791023819869** (resposta por oposição); **Anti 1791762418521** (potência × eficácia “quase um card perdido”).

## §T4. Conjunto organizado (organizador)
Operação: recuperar os itens de um eixo que a aula/fonte define e o papel de cada um. Herdar: título que nomeia o eixo, linha vazia, critério concreto por linha, lacuna no nome, 2–4 por índice, classificação da fonte.
**Modelo 1792065031181** (“BOM CARD!!!!!”). `Antifungals by target: / - bind ergosterol: {{c1::polyenes}} / - block ergosterol synthesis: {{c1::azoles}} / - block β-glucan synthesis: {{c2::echinocandins}} / - block nucleic acid synthesis: {{c2::flucytosine}}`
**Modelo 1792787231967** (“EXEMPLO DE BOM ORGANIZADOR”). `<b>Regulatory RNAs</b> act by:<br><br>Folding into a ligand-sensitive shape: {{c1::riboswitch}}<br>Base-pairing with a target RNA: {{c1::siRNA}}<br>Recruiting silencing proteins onto its own chromosome: {{c1::Xist}}`
**Modelo 1793476864632** (“melhorei muito, deixa como bem exemplar”). `<b>Systemic mycoses</b> / - <i>Oval yeasts</i> in macrophages: {{c1::Histoplasma}} / - Buds around a mother cell (<i>pilot wheel</i>): {{c1::Paracoccidioides}} / - <i>Thick capsule</i> with India ink: {{c1::Cryptococcus}}`
**Modelo 1792753605841** (“melhorei, aprende”). `<b>Enteric viruses:</b><br><br>- <b>localized</b>: {{c1::rotavirus}}, {{c2::norovirus}}<br>- <b>systemic</b>: {{c2::poliovirus}} (CNS), {{c1::hepatitis A}} (liver)`
**Modelo 1793199677933** (“deixei bom agora, aprende”). efeito citopático em dois grupos de três (c1 forma/adesão/lise; c2 fusão/inclusões/apoptose).
**Modelo 1792065182152** (“bom card organizador”). `Main systemic mycoses: - endemic, by dimorphic true pathogens: {{c1::paracoccidioidomycosis}} and {{c2::histoplasmosis}} - opportunistic, mainly in the immunocompromised: {{c2::cryptococcosis}}`
**Modelo 1793875228525** (X). `Wound healing phases by time and event: / - platelet plug and fibrin: {{c1::hemostasis}} / - neutrophils then macrophages: {{c1::inflammatory}} / - fibroblasts, collagen and new capillaries: {{c1::proliferative}} / - collagen remodeling: {{c1::maturation}}`
**Modelo 1792588686955** (“melhorei”). `Há {{c1::8}} pares de nervos espinais cervicais, {{c1::12}} torácicos, {{c1::5}} lombares, {{c1::5}} sacrais e {{c1::1}} coccígeo`
**Modelo 1793986738340** (“melhorei”). `Platelet aggregation: / Pro-aggregation - {{c2::TXA2}} - released by platelets / Anti-aggregation - {{c1::PGI2}} and {{c1::NO}} - released by endothelial cells`
**Modelo 1792659588301** (“melhorei o negrito”). `Mesentery of the stomach: / - <b>ventral</b> mesogastrium gives the {{c1::lesser omentum}} / - <b>dorsal</b> mesogastrium gives the {{c1::greater omentum}}`
**Modelo 1792787420154** (“deixa como exemplar, muito melhor desse jeito”). padrões de infecção viral, uma linha por padrão com o critério temporal visível.
Anti do tipo: **Anti 1793784421465** (cloze no detalhe secundário); **Anti 1792677734151** (rótulos sem relação); **Anti 1792175889534** (excesso de clozes); **Anti 1791984889849** (deitado); **Anti 1792787428653** (rótulos genéricos, indução fraca); **Anti 1792624477502** (lista incompleta); **Anti 1792756972610** (excesso de negrito).

## §T5. Fato-chave situado
Operação: lembrar um nome, número ou estrutura que vale saber naquele contexto. Herdar: contexto que torna a resposta única; quando possível, uma informação que dá a vizinha de graça; verso com o tipo, a ordem ou o par.
**Modelo 1790972069911** (“bom exemplo de card que conjuga duas informações”). `The jejunum makes up the proximal {{c1::two-fifths}} of the small intestine beyond the duodenum` · verso: `The ileum makes up the distal three-fifths`
**Modelo 1791023354943** (X). `About two-thirds of all saliva comes from the {{c1::submandibular}} glands`
**Modelo 1792659604802** (X). `Hepatic sinusoids are {{c1::discontinuous}} capillaries, allowing plasma macromolecules to reach hepatocytes.`
**Modelo 1791625434333** (X). `Which interleukin is primarily responsible for stimulating IgE production? {{c1::IL-4}}` · verso: `IL-13 also promotes IgE production by B cells`
**Modelo 1790981519924** (X). `Intestinal lymph carrying chylomicrons enters the left venous angle through the {{c1::thoracic duct}}.`
**Modelo 1792170508078** (X). `In eukaryotes, {{c2::RNA polymerase II}} may be inhibited by {{c1::α-amanitin::toxin}}`
**Modelo 1793875231450** (“MELHOREI O CARD, APRENDE”). `Scar formation results in {{c1::75%}} of tensile strength regained by {{c2::3}} months`
**Modelo 1790981524153** (“bom card”). `The three branches of the inferior mesenteric artery are the left colic, the {{c1::sigmoid}} and the superior rectal arteries`
**Modelo 1791625431383** (“MELHOREI O CARD”). `Class switching of IgM is mediated by CD40L and cytokines from {{c1::T helper}} cells`
Anti do tipo: **Anti 1792339386764** (“card mt bobo”); **Anti 1791575683767** (trivia); **Anti 1791627548276** (sigla sozinha); **Anti 1792713388840** (resposta na pergunta).

## §T6. Leitura de figura ou gráfico
Operação: identificar na figura real o achado, a estrutura ou o valor. Herdar: pergunta direta sobre a figura; verso que diz como se lê; figura focal e grande.
**Modelo 1791826286795** (“melhorei”). `Which drugs have the same maximal efficacy? {{c1::A and B}}` · verso: altura do platô (eficácia) × EC50 (potência)
**Modelo 1790981521328** (“imagem top, esse card ficou muito bom”). `The inferior pancreaticoduodenal artery is the first branch of the {{c1::superior mesenteric}} artery` + figura do ramo
**Modelo 1792081484462** (X). `Post-primary pulmonary TB favors the {{c1::apices}}, where oxygen tension is relatively high` + radiografia
**Modelo 1791627547602** (“boa imagem”). `The {{c1::promoter}} is where {{c2::RNA polymerase II::polymerase}} and general transcription factors bind upstream of a gene` + figura do promotor
Anti do tipo: **Anti 1790980914355** (descrição entrega a imagem); **Anti 1792244839896** (cloze cobre a estrutura); **Anti 1793472242503** (imagem de texto); **Anti 1792624458027** (gráfico sem figura).

## §T7. Associação clínica ou diagnóstica (um card por condição)
Operação: lembrar o achado ou o mecanismo que sempre se associa à condição. Herdar: “diagnostic finding of <doença>” ou condição visível; lacuna no achado; verso com sinônimo ou conduta em uma linha; figura.
**Modelo 1791628675571** (“MELHOREI, APRENDE”). `The diagnostic finding of chromoblastomycosis is brown, thick-walled {{c1::sclerotic bodies}} in pus, crusts or tissue` · verso: `Also called muriform cells or copper pennies`
**Modelo 1791000313954** (“bom card clínico + agrega conteúdo”). `Vitamin K deficiency may occur in {{c1::newborns}} due to lack of {{c1::colonic bacteria}} that normally synthesize vitamin K`
**Modelo 1791630905768** (“agora esse card está ótimo”). `{{c2::Histoplasma capsulatum::Which fungus}} characteristically presents on histology as {{c1::macrophages}} containing {{c1::oval}} bodies`
**Modelo 1791630904294** (“bom card”). `Paracoccidioidomycosis starts in the {{c1::lungs}} after inhalation and spreads to mucosa, lymph nodes and skin, forming {{c2::granulomas}}`
**Modelo 1792175044587** (“ÓTIMO CARD, JÁ RETOMA MTS COISAS DE UMA SÓ VEZ”). `Which polyene can treat oral and vaginal candidiasis? {{c1::Nystatin}}`
**Modelo 1792753624591** (“ESSE FICOU TOP!!!!!”). `Antigenic variation of influenza viruses occurs with changes to viral {{c1::hemagglutinin (HA)}} and {{c1::neuraminidase (NA)}}`
Anti do tipo: **Anti 1792166988890** (clínica antes da base); **Anti 1792175049737** (complicação inespecífica); **Anti 1791716408660** (aula errada).

## Checklist final de cada autoral (antes do revisor)

1. Ensina uma relação (A1) e tem lugar no processo da aula; não repete outro card (A3); é desta aula e do ciclo básico (A4).
2. Faz sentido sozinho daqui a meses: órgão/processo/desenvolvimento na frente (A6).
3. Lacuna no nome que se decora, 1–3 palavras, de preferência no fim (B1, B4).
4. Uma resposta só; sem “x ou y”; dica de categoria só se ambíguo; sem iniciais (B2, B5).
5. Tapei a lacuna: não dá para acertar por contexto, oposição, sigla, termo repetido ou linha vizinha (B3).
6. Frase simples, ordem natural, sem “;”, sem jargão vago, sem absoluto falso (B6, A5); sigla com nome (B7).
7. Negrito em 1–2 trechos de contexto/ação fora da lacuna, só o fragmento que discrimina; sublinhado/itálico no atributo que induz; nada dentro do cloze; nada de linha inteira em negrito (C1, C2).
8. Verso de 1–3 linhas com porquê / consequência / vizinho / termo explicado, sem repetir a frente, sem travessão, texto acima da imagem, dois `<br>` no fim (C3).
9. Organizador: título com o eixo, linha vazia, critério visível por linha, cloze no essencial, classificação com fonte, índices pelo que se recupera junto (C4).
10. Conceito visual com figura real recortada no alvo, legível no celular, sem fonte embaixo (C5); inglês (anatomia: frente PT, verso EN) (C6).
