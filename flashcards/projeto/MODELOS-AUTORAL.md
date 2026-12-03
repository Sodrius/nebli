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

**5. Verso: “profundos, mas pequenos”.** Reclama tanto do vazio (“só repete o card”, “cadê o porquê”, “poderia falar do morcego, não essa baboseira”) quanto do grande (“comentário gigantesco”, “se não nem leio”). Os versos elogiados têm **uma linha causal ou uma consequência e, se preciso, uma linha de vizinho/termo** (“Without B7, APCs cannot activate effector T cells”; “Less ergosterol, leaky membrane, growth stops”; micoses: uma linha por fungo com o gancho em negrito). O Tab desenvolve o que ajuda a entender a fundo aquele card: retoma os pré-requisitos, explica o mecanismo específico e aprofunda as relações diretas, com a extensão que o raciocínio pedir. Vale para cada irmão cloze e cada IO (F-20261120-CODEX-01; [guia do Tab](../../GUIA-EXPLICACOES-TAB.md)).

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

## A1b. Explicar, não descrever: o porquê vai na frente (F-20261116-CLAUDE-03)

Davi (16/11): “tem vindo com mts cards descritivos superficiais”; “pé pra ser mais que realmente explica, quando autoral. é necessário isso. card superficial não me agrega entendimento do pq”. Cruza com E1 (“explicar e pôr cloze, ao invés de puxar uma frase”) e E4 (“pode ser mais específico, do como isso ocorre”).

**Teste:** leia a frente sem a lacuna e pergunte “por quê?” ou “como?”. Se a frente já responde (causa, condição, mecanismo, consequência), o card explica. Se ela só diz o que a coisa é, onde fica, que existe ou que “participa/está associada”, é descritivo: reescrever com o `porque` do item da lista. Descritivo só é aceitável em fato-chave (T5) e leitura de figura (T6), e aí o verso dá o porquê.

Sinais de descritivo: verbo vazio (“is involved in”, “plays a role”, “is associated with”, “is found in”, “has”); lacuna num nome que a frente não faz deduzir; mecanismo só no verso; frase da lâmina com uma palavra apagada.

✗ `<b>EBV</b> infects {{c1::B cells}}` · ✓ `<b>EBV</b> enters {{c1::B cells}} through CD21, so its latent proteins can drive them to proliferate` (receptor → tropismo → consequência).
✗ `T cells that survive the contraction become long-lived {{c1::memory}} cells` (1791625427783, “tá mt geralzão”) · ✓ dizer o que muda na célula e por que responde mais rápido.
✗ `In tuberculous granulomas, macrophage-mediated immune injury contributes to central {{c1::necrosis}}` (1791910088199, “do como isso ocorre”) · ✓ macrófago ativado por IFN-γ libera enzimas e radicais, a hipóxia do centro completa a necrose caseosa.
Modelos de como deve ficar: HDAC (1791631347467), Tregs/CTLA-4 (1791625434983), receptor → tropismo (1792695019413), desbridamento (1793984255474).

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

**17/11, unicidade em cada ocorrência (1794688531431 e 1794688540912).** Davi: “CLOZE PODE TER VÁRIAS RESPOSTAS / COLOCAR CLOZE PARA ANALISAR ISSO EM TODO AUTORAL TODA VEZ QUE RODA O PIPELINE”; “cloze genérico: gate para isso / poderia ter mts coisas como resposta do cloze, baixando a indução”. O revisor registra a resposta efetiva, a pista que permanece visível, uma alternativa plausível e por que essa alternativa não satisfaz a frase. “Uma resposta só” sem esse confronto não é análise. ✗ `A bolsa omental fica {{c1::atrás do estômago}}` admite muitas descrições espaciais corretas. ✓ `Atrás do estômago e do omento menor, o espaço que permite seu deslizamento é a {{c1::bolsa omental}}`. O gate `revisao_feedback.conferir` vincula esse parecer aos campos finais por hash e exige análise de cada ocorrência; o julgamento semântico continua humano.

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
**Anti 1794508483284 — fórmula no lugar da frase** (Davi, 16/11: “parar de escrever como fórmula matemática, me ajuda a compreender”). ✗ `If C<sub>x</sub> {{c2::<}} GFR, there is net tubular {{c1::reabsorption}} of X` → ✓ `If the kidney clears a filtered substance {{c2::more slowly}} than it filters plasma (GFR), the tubules are taking part of it back: net tubular {{c1::reabsorption}}`.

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

**Exemplar 1793784423639 (edição de Davi, 16/11: “NEGRITO ZUADO: melhorei”).** Antes: `<b>Vasodilation and leakage</b>: {{c1::histamine}}` (critério inteiro em negrito em cada linha). Depois, feito por ele: `<b>Mast-cell:</b><br><br>{{c2::<b>Vasodilation</b>}} and leakage: {{c1::<b>histamine</b>}}<br>{{c2::<b>Bronchoconstricting</b>}} lipids: {{c1::<b>leukotrienes</b>}}` → negrito só na palavra que diferencia a linha, e essa palavra virou lacuna c2: o organizador passa a ser cobrado nos dois sentidos (efeito → mediador e mediador → efeito).
**Exemplar 1794245993191 (edição de Davi: “olha como negrito tá ruim, vou arrumar”).** Antes: `Lesão do <b>cerebelo</b> {{c2::medial}} causa déficit motor {{c1::bilateral}} do <b>tronco</b> e da <b>musculatura proximal</b>`. Depois: `Lesão do <u>cerebelo</u> {{c2::<b>medial</b>}} causa déficit motor {{c1::<b>bilateral</b>}} do tronco e da musculatura proximal` → o negrito saiu das palavras de contexto e foi para as duas que carregam a relação (medial → bilateral).

**20/11, ao bater o olho (F-20261120-CLAUDE-03).** Davi: “o negrito e sublinhado devem direcionar o olhar para aquilo mais importante do card, que deve me chamar atenção ao bater o olho. porém, não pode ter em excesso / já tem vários exemplares que ensinam isso, aprende”. O teste antes de fechar cada card: olhando só os trechos destacados, sem ler o resto, dá para saber do que o card trata e qual pista leva à resposta? Negrito = o que é mais importante (o objeto ou a palavra que discrimina); sublinhado = o atributo/mecanismo que puxa a resposta. Se o olho cai em palavra de contexto, ou se há tanto destaque que nada se sobressai, está errado. Copiar as edições do próprio Davi: 1791023355444 (salivary), 1793784423639 (mastócito), 1794245993191 (cerebelo medial → bilateral), 1792788316281 (repressor), 1793476864632 (micoses).

**Regra vigente desde 26/11 (vale a mais recente; F-20261126-CLAUDE-01).** Davi: “negrito tem vindo zuado nos decks como um todo”. Causa: o lint do pipeline exigia negrito de contexto fora da lacuna e reprovava negrito dentro dela, e Davi corrigia justamente isso. Nas 26 correções de “negrito” da rodada de 25/11 que ele aprovou (“ESTOU GOSTANDO DE COMO O NEGRITO TÁ FICANDO TEM QUE JÁ SAIR ASSIM DO PIPELINE”, 1794322622946): **a resposta vai em negrito dentro do cloze; o assunto/pista que puxa a resposta vai sublinhado; negrito fora da lacuna só no qualificador que discrimina.** Ex.: `<u>Parietal cell</u> secretion is stimulated by {{c1::<b>parasympathetic</b>}} innervation` (1791023256746); `As artérias cerebrais <b>anteriores</b> são ramos terminais das artérias carótidas {{c1::<b>internas</b>}}` (1792350079734). Trava: `lint_cards.check_v21_destaques` (gate 7). O texto abaixo é o histórico até 25/11.

Regra prática (até 25/11): 1–2 destaques por frase (até 1 por linha no organizador); negrito = a palavra que carrega a relação ou que separa uma linha da outra; sublinhado ou itálico = o atributo que leva à resposta; nunca a frase ou o critério inteiro (gate `excesso_negrito`, que desde 16/11 reprova também a linha de organizador com ≥ 3 palavras e ≥ 80% em negrito: 1792677737476, Davi: “EXCESSO DE NEGRITO, COLOCA GATE CONTRA ISSO”). Negrito dentro da lacuna, só como nas duas edições de Davi acima: na palavra discriminante que é a própria resposta, nunca para enfeitar uma lacuna genérica (Anti 1791014714525). Na tradução de AnKing, o destaque da fonte é preservado (gate `destaque_anking`).

**17/11, dirigir o olhar (1794688986933).** Davi: “o negrito deve direcionar o meu olhar para aquilo que me ajuda a acertar o card mais fácil, que não é o que tem sido feito”; “esse deck todo de peritônio tá com negrito mal feito” (1794688546936). ✗ destacar apenas `colo transverso` e `mesocolo transverso`, deixando indistintas as origens das duas pregas. ✓ situar o colo transverso e discriminar `estômago` × `parede posterior` com sublinhado, cobrando os nomes das pregas. O revisor explica a função de **cada trecho efetivamente em negrito** na frente e no verso; não basta contar tags. `revisao_feedback.conferir` reprova trecho não analisado ou parecer de outra versão. `excesso_negrito` inclui a primeira linha e linhas em `<div>/<li>`, além de `<br>`.

**Comando Shift.** Ao sinalizar negrito e sublinhado ruins, corrigir o card marcado e avaliar todos os cards do deck de origem. Usar o X/gostei para escolher exemplos reais e ler a frente com a lacuna tapada. O destaque deve levantar o critério que distingue a resposta. Conferir também o verso e os irmãos da nota.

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

Forma: frases diretas, uma por linha (`<br>`); lista em linhas, **sem hífen nem marcador no início** (1790974689756, Davi, 16/11: “tirar esse - dos comentários sempre”; gate `verso_com_hifen`); sem travessão, sem “Aplicação:”, sem excesso de “;” e “:”; texto acima da imagem, nunca embaixo; dois `<br>` de espaço depois da última linha.

**Exemplar pedido por Davi 1792753611767 (16/11: “poderia agregar um conhecimento melhor no comentário, explica o porquê… para mts cards isso seria útil, coloca como exemplar”).** Frente: `About {{c1::90}}% of adults infected with HBV clear it in an acute infection lasting about 6 months`. ✗ verso que só ressalvava (“Persistence of HBsAg beyond six months defines chronic infection; an acute episode does not have to last six months”). ✓ verso que explica por que o número é esse: `Adults mount a strong CD8 T-cell response that kills infected hepatocytes, so most clear the virus, with acute hepatitis as the cost<br>Newborns are immunotolerant, so about 90% of perinatal infections become chronic`. Lição: card com número pede no verso o mecanismo que produz o número e o contraste que o faz durar.

**Exemplar 1793984255474 (Davi: “card ficou bom, explica processo e lembra nome importante para a aula!!!”; e “comentário tem que explicar o porquê”).** O verso que só descrevia virou o porquê: `Dead tissue keeps inflammation going and blocks cell migration, so it must be removed before repair can start<br>Granulation tissue is red and granular because of its many new capillary loops`.

## C3b. Comentário embaixo de todo IO (identificação de estrutura)

Davi (15–16/11): “TODOS OS IO TEM QUE TER COMENTÁRIO EMBAIXO, FAZER PARA OS QUE JÁ ESTÃO NO NEBLI E PARA OS QUE SÃO KENHUB AINDA” (1792446946966); “esse tipo de card pode ter um comentário sobre a funcionalidade daquela estrutura, umas 5 palavras embaixo, coisa pouca, agregaria; coloca para todos os do kenhub com IO, na formatação anking” (1792572870645); “OS COMENTÁRIOS DOS IOS TEM QUE SER PADRÃO ANKING, EM FORMATAÇÃO E CONTEÚDO” (1792572870701); “mencionando alguma relação importante da estrutura” (1792351073200).
Forma: uma linha em inglês, 4 a 12 palavras, a função ou a relação principal, um negrito no termo que carrega a função, sem repetir o nome, sem ponto final, sem negação nem ressalva; figura antiga fica embaixo. Gerador e gate: `python3 -m nebli.io_comentario gerar|aplicar|verificar`.
**UC07 (Davi, 16/11, F-20261116-CLAUDE-02):** “quero adicionar um comentário sobre algo não tratado em nenhum card do deck para cada IO do kenhub, assim aumentamos a área de conteúdo coberta”; “troca pra pt”; “quero só ver a imagem e o comentário na tela inteira o maior possível”. Na UC07 a linha é **em português** e traz um fato que nenhum card do deck já diz (função, relação, o que passa, o que irriga, consequência da lesão), conferido por um verificador factual antes de gravar; o verso do IO mostra só a figura, o maior possível, e essa linha, sem rolar. Gerador e gate: `arquivos-trabalho/uc07-prova-2026-11-16/io_comentario_pt.py gerar|aplicar|verificar`. ✗ `Por ele emerge o nervo <b>abducente</b>` no sulco ponto-mesencefálico (fato do vizinho, o sulco bulbopontino) · ✓ `Limite entre ponte e <b>mesencéfalo</b> na face anterior do tronco encefálico`.
✗ `The corpus callosum is a major commissural white-matter bundle joining the cerebral hemispheres. Its arch is a key landmark in midsagittal views.`
✓ `Largest <b>commissure</b>: links the two cerebral hemispheres` · `Brings <b>spinal proprioception</b> into the ipsilateral cerebellum` · `Joins superior sagittal and straight sinuses, then drains to the <b>transverse sinuses</b>`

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

**Modelos de organizador de lista (Davi, 26/11: “para aulas com listas de diversos fatores ou consequências relacionadas a um processo […] é bom que tenham cards organizadores com essas listas […] no estilo do card que fala dos efeitos de alteração dos vírus (lise, shape, adesão…). lista me ajuda a organizar a ideia, mas o card tem que ter extrema qualidade. tipo o card que fala sobre tríade da inflamação crônica”).**
- **Modelo 1793199677933** · `<b>Cytopathic effect</b> includes altered:<br><br>- {{c1::shape}}<br>- {{c1::adhesion}}<br>- {{c1::lysis}}<br>- {{c2::membrane fusion}}<br>- {{c2::inclusion bodies}}<br>- {{c2::apoptosis}}` — título nomeia o processo; itens em pé; dois índices dividem a lista em metades recuperáveis.
- **Modelo 1791983679330** · `The characteristic <b>triad</b> of chronic inflammation is:<br><br>1. {{c2::<b>scarring</b>}}<br>2. {{c2::<b>mononuclear infiltrate</b>}}<br>3. {{c2::<b>tissue destruction</b>}}` — conjunto fechado e pequeno, resposta em negrito.
- Na lista (v21), o item que enumera leva `elementos`; o gate 13 exige um card que traga **todos** (“lista tem que ter tudo, se não atrapalha”). O organizador **não substitui** os cards individuais do porquê de cada elemento.


Davi: “card organizador serve precisamente para isso: comparar coisas diferentes e organizar na minha cabeça as ideias” (1791631343842). “coisas parecidas assim precisam de organizador para não confundir” (1792695019915). “BOM CARD!!!!! ajuda a organizar bem as ideias; melhor tipo de card para conceitos mt juntos” (1792065031181). “tópicos mal escritos, tem que ficar em pé, tipo os cards de constrição esofágica” (1791984889849). “tríade assim tem que vir em tópicos com c1 c2 c1” (1791628675824). “pode ter mais de um cloze por card, estilo tópico, assim economizamos cards” (1792330249686). “MAIS CLOZES POR VEZ” (1792695033836). “EXCESSO DE CLOZES” (1792175889534). “excesso de clozes, seria melhor dividir; deixei bom agora, aprende” (1793199677933). “ajusta e agrupa 2 clozes por card” (1792695057292). “esses cards organizadores não podem ter classificação inventada por vc, tem que ter uma fonte” (1792677733803). “a organização dos gate-hards tem que vir de uma organização feita em alguma fonte usada para construir o deck” (1792624459224). “card mt away, não organiza nada” (1792677738580). “card de conexão ruim, não me ajuda a organizar a ideia” (1792695018289). “boa ideia de card, mal aplicado no nome do que organiza” (1792695057292). “COMEÇA A POR ESSE ESPAÇO NOS ORGANIZADORES” (1792787231967). “quando eu pedir pra criar um organizador num comentário é importante que vc crie outro card ao invés de só escrever por cima, para eu não perder o card anterior” (1790999836655). “TEM QUE TER UM ORGANIZADOR DE PERMANENTE, QUIESCENTE E LÁBIL ALÉM DOS 3 CARDS QUE JÁ HÁ” (1793875226722). “FALTOU COBRIR TUDO DA IMAGEM NOS ESCOLHIDOS E COLOCAR 2 CARDS DE 3 CLOZES POR CARD” (1793875232776).

Formato: título que diz o eixo → linha vazia → uma linha por item com o critério visível (3–8 palavras) e a lacuna no nome a lembrar. Mesmo índice para o que se recupera junto; **no máximo 3 lacunas por card** (Davi, 16/11, F-20261116-CLAUDE-02: “organizador também vamos limitar para 3 clozes por card, mais que isso quebra em várias notas com quantidade similares de cards”; vale desde 16/11 e substitui o “até ~4”: lista maior vira várias notas com número parecido de lacunas, cada uma com o título do eixo, a antiga suspensa e etiquetada); conjunto maior se divide em grupos que a aula reconhece (c1/c2). Classificação sempre de fonte. Organizador de comparação coexiste com os avulsos que ensinam mecanismo próprio; avulsos cobertos pelo organizador são suspensos.

**C4b — duas lacunas na mesma frase: um índice só, por padrão** (Davi, 16/11, F-20261116-CLAUDE-03: “que funda alguns clozes (c1 + c1 ao invés de c1 + c2), nos casos que cabe”, para “a mesma quantidade de informação com menos cards”). Em frase que não é organizador, as duas lacunas ficam no mesmo índice (uma nota, um card) sempre que são partes do mesmo fato: par que se opõe, par que se completa, nome e atributo da mesma estrutura, dois exemplos da mesma regra. Só ficam em c1 e c2 quando são dois fatos independentes e cada um é item próprio da lista (ver um não ajuda a lembrar o outro) e, mesmo assim, só se a frase visível de cada card continuar fazendo sentido sozinha. ✗ `o esfíncter {{c1::pré-capilar}} regula o fluxo no {{c2::leito capilar}}` (dois cards para um fato) → ✓ mesmo índice, ou uma lacuna só. Organizador segue C4 (até 3 lacunas, mesmo índice para o que se recupera junto).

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
**Anti 1794508492958 — lacuna no que não importa** (Davi, 16/11: “reescreve o card para me ajudar a decorar os inibidores, somente, não o que eles inibem; é desimportante o que eles inibem, importante é quem são”). ✗ `ketoconazole, clarithromycin: {{c1::CYP3A4}}` → ✓ `- antifungal: {{c1::ketoconazole}}<br>- macrolide antibiotic: {{c1::clarithromycin}}` (a classe do fármaco é a pista; o nome é a lacuna).
**Anti 1792624477502 — lista incompleta.** ✗ CYP450 com dois exemplos → ✓ “lista tem que ter tudo, se não atrapalha”: a lista da fonte inteira, em grupos.

**Tabela de comparação (1795655493587, 03/12).** Davi aprovou a ideia e pediu uma “tabela organizada para melhorar visualização”. Quando as linhas compartilham eixos, colocar os critérios no cabeçalho e cada item em sua própria linha. Preservar as respostas, a associação por índice e a legibilidade com as lacunas mascaradas. No choque, cada irmão recupera débito, resistência e pressão de enchimento juntos para aquele tipo.

## C5. Imagem: real, direcionada, legível, no verso acima do nada

Davi: “uma boa imagem tem pouca informação, mas direcionada em específico para o card” (1790972070958). “aqui a imagem não me ajuda a entender o que é o canaliculus” (1791023364492). “card sobre mulher e imagem de homem” (1790978724448). “imagem tem que ter, baseando-se nos que já tem” (1792659598025). “TAMANHO DA IMAGEM: COLOCA GATE PARA AVALIAR ISSO, estão saindo mt pequenas” (1793199677071). “tirar fonte sempre de debaixo da imagem (gate-hard) porque isso distrai” (1793199677071). “tamanho da imagem poderia ser reduzido, para caber sem eu ter que descer quando abrir o card” (1790972067861). “aumenta as imagens e dá um espaço entre comentário e imagem” (1792659591802). “imagens ruins para identificação; teria sido melhor puxar de algum livro ou do Histology Guide” (1790980912277). “quebra ao meio a imagem, assim fica mais atômico” (1791826292220). “seta para o local errado” (1790973210308). “olha o nome e garante que tá batendo” (1792713393203). “BELO USO DA TABELA” (1791557941758). “cabe bem uma tabela com os tipos de papillae” (1791023352068). “TAMANHO DAS TABELAS NESSES CARDS NÃO FICOU ADEQUADO, LETRA PODE FICAR MAIOR E TER MENOS ESPAÇO PRAS LATERAIS” (1791628675198).

**Variância de imagem em anatomia (F-20261114-CLAUDE-02).** Davi: “dá para colocar, nos cards teóricos, imagem do kenhub + imagem de cadáver dos decks de referência + imagem do próprio slide / assim, há variância na forma de ver a estrutura, melhorando o deck / aplica essa forma como padrão: ir variando conforme houverem imagens boas”. No deck de anatomia, a mesma estrutura é vista de três formas ao longo do deck: esquema do Kenhub, foto de cadáver dos acervos de referência e a peça da lâmina da aula. **Uma forma por card** (não três figuras empilhadas no verso), sempre a figura focal e legível; quando só há uma forma boa, usa-se ela. Alguns IO também alternam entre a figura do Kenhub e a peça da aula.

**Busca ampliada, 01/12 (F-20261201-CODEX-02).** Davi: “variedade e qualidade conforme o que já indiquei”. Buscar pela relação que a figura deve ensinar, com sinônimos PT/EN: AnKing da coleção, livro/atlas da UC, Kenhub rotulado, lâmina e cadáver. Na vascularização, o pedido 1794790688963 permite também internet e YouTube, atlas do Drive e Machado. Comparar vistas e origens, abrir as melhores candidatas e escolher pelo alvo, pela legibilidade e pela variedade útil no deck. A prancha dos painéis finais deve mostrar relações diferentes, sem repetir imagem genérica em cada card. Figura retirada por falta de candidata adequada é pedido retirado, não imagem melhorada.

**Exemplar 1790981521328** (Davi: “imagem top, esse card ficou muito bom”): a figura mostra só o ramo cobrado.
**Exemplar 1793199692880** (Davi: “bom tamanho da imagem”): micrografia focal que ocupa a largura útil.
**Exemplar 1793984252802** (Davi: “BOA IMAGEM”): gráfico temporal da lâmina que mostra a relação cobrada.
**Exemplar 1791627547602** (Davi: “boa imagem”): promotor com Pol II e fatores gerais, nada além.
**Anti 1791023364492.** ✗ figura que não mostra o canalículo cobrado.
**Anti 1793199677071.** ✗ 380 px fixos + `<small>Aula MB60, slide 22</small>` embaixo → ✓ painel do slide 22, `width:100%;max-width:850px;height:auto`, fonte só no registro da corrida.
**Anti — esquema desenhado.** ✗ `influenza-ha-na-20261031.png` (desenho do executor) → ✓ `mb58-na-slide134` (painel real).
**Anti 1793472242503** (Davi: “imagem péssima, CARD ESTRANHO”): captura de quatro parágrafos de texto no lugar de uma curva.
**Anti 1794495621569 — figura repetida** (Davi, 16/11: “trocar imagem, para não ficar repetindo entre cards”): o mesmo esquema dos seios em seis cards da aula 06. ✓ cada card de percurso com uma figura diferente: vista sagital do Kenhub (sagital inferior → veia cerebral magna → reto), vista superior (confluência → transversos), corte do seio sigmoide, veia jugular interna.
**Anti 1792338878331 — figura sem seta ou rótulo.** “card todo zuado, não aparece o cloze”. ✗ A base abre, mas os campos apontam para máscaras ausentes ou com grafia diferente do arquivo. ✓ Confrontar os nomes exatos de pergunta e resposta com a mídia do Anki, verificar que cada máscara carrega por cima da base e conferir a ponta e o rótulo nos dois lados. Ao instalar, usar a grafia devolvida pelo Anki, que pode gravar o arquivo em minúsculas.

**Exemplar de pedido 1792351070557 — percurso com figura que nomeia tudo** (Davi: “nesses cards que fala de percurso, dá para colocar imagem do kenhub indicando cada nome de cada estrutura que aparece no card e no comentário, para eu me guiar; faz isso para todos do deck”): figura de atlas com vários rótulos (`Referências::…::Kenhub::Atlas rotulado`) em que cada nome da frente e do verso aparece.
**Formatação (1794790689063, 03/12).** Conferir a disposição dos elementos. Em cloze, olhar primeiro o negrito e o sublinhado. Em IO, conferir se a seta aponta para o alvo, se a caixa está bem posicionada e se a máscara cobre o trecho inteiro do texto. Aplicar a regra de escrita quando o pedido for sobre a formulação da pergunta.

**Regra de comando em IO (1792328884293):** Davi, 16/11: “PARA IO, O ‘E’, DE ESCRITA RUIM, SIGNIFICA TROCAR PRO KENHUB”. IO com figura de livro ou desenho e comando de escrita → a figura do Kenhub da mesma estrutura, com a máscara do Kenhub.
**Anti 1792696996782 — imagem errada** (Davi: “IMAGEM ERRADA”): card da fossa romboide com a figura do bulbo superior destacado. ✓ figura em que a fossa romboide aparece nomeada (atlas do tronco encefálico, vista posterior).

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
**Modelo 1793984255474** (“card ficou bom, explica processo e lembra nome importante para a aula!!!”). `A <b>necrotic wound</b> is debrided until a red, moist bed appears, the {{c1::granulation tissue}} that shows healing is progressing` · verso: o porquê do desbridamento e da cor.
**Modelo 1795205212979** (Davi, 03/12: “esse card está bom”). `Without <b>mismatch repair</b>, slips in <u>tandem repeated</u> DNA stay uncorrected, a hallmark called {{c1::microsatellite instability}}` · relaciona falha de reparo, deslizamento nas repetições e nome do fenômeno.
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
**Modelo 1794420124582** (“melhorei, aprende”, 20/11). `Progression of a <b>stratified epithelium</b> toward cancer:<br><br>- {{c1::<b>hyperplasia</b>}}<br>- {{c1::<b>dysplasia</b>}}<br>- <b>carcinoma in situ</b><br>- <b>invasive cancer</b>: breach of the {{c1::basement membrane}}` → processo cujos passos têm nome: a sequência dos nomes é a pista, lacuna nos passos iniciais e no elo que muda a categoria; a descrição de cada passo vai ao verso.
**Modelo 1795688943633** (edição de Davi, 27/11: “MUDEI UNS CARDS, APRENDE”). `The {{c2::inferior hypogastric}} plexus receives {{c3::sympathetic}} fibers from the hypogastric nerves and parasympathetic fibers from S2–S4 through the {{c1::pelvic splanchnic}} nerves` → várias lacunas no mesmo fato, cada uma com seu índice.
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
**Modelo 1795088287276** (“melhorei”, 20/11). `For <b>cartilage-forming tumors</b> the <u>benign</u> name is {{c1::chondroma}} and the <u>malignant</u> name is {{c1::chondrosarcoma}}.` → par benigno/maligno do mesmo tecido no mesmo índice, benign/malignant sublinhados, sem frase de regra antes.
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
**Modelo 1792588686955** (“melhorei”; desde 16/11 dividido em duas notas de 3 e 2 lacunas pela regra de no máximo 3). `Há {{c1::8}} pares de nervos espinais cervicais, {{c1::12}} torácicos, {{c1::5}} lombares, {{c1::5}} sacrais e {{c1::1}} coccígeo`
**Modelo 1793986738340** (“melhorei”). `Platelet aggregation: / Pro-aggregation - {{c2::TXA2}} - released by platelets / Anti-aggregation - {{c1::PGI2}} and {{c1::NO}} - released by endothelial cells`
**Modelo 1792659588301** (“melhorei o negrito”). `Mesentery of the stomach: / - <b>ventral</b> mesogastrium gives the {{c1::lesser omentum}} / - <b>dorsal</b> mesogastrium gives the {{c1::greater omentum}}`
**Modelo 1792787420154** (“deixa como exemplar, muito melhor desse jeito”). padrões de infecção viral, uma linha por padrão com o critério temporal visível.
**Modelo 1793784423639** (edição de Davi, “NEGRITO ZUADO: melhorei”). `<b>Mast-cell:</b><br><br>{{c2::<b>Vasodilation</b>}} and leakage: {{c1::<b>histamine</b>}}<br>{{c2::<b>Bronchoconstricting</b>}} lipids: {{c1::<b>leukotrienes</b>}}<br>Late {{c2::<b>inflammatory</b>}} proteins: {{c1::<b>cytokines</b>}}` → organizador nos dois sentidos: a palavra que discrimina cada linha é negrito e lacuna c2.
**Modelo 1794420136378** (edição de Davi, 20/11: “em organizadores, economizar palavras é essencial / melhorei, aprende”). `Three routes of <b>metastatic spread</b>:<br><br>- <b>carcinomas</b>: {{c1::lymphatic}}<br>- <b>sarcomas</b>: {{c1::hematogenous}}<br>- <b>ovarian carcinoma</b>: {{c1::cavities}}` → pista de uma ou duas palavras em negrito, resposta de uma palavra; qualificadores (mostly, classically, seeding of body) saem da frente.
**Modelo 1794790684914** (“melhorei, aprende”, 26/11). `<u>Inervação</u> do 1/3 <b>posterior da língua</b>: - {{c2::sensibilidade}}: {{c1::glossofaríngeo (IX)}} - {{c2::motricidade}}: {{c1::hipoglosso (XII)}}` → vai e volta.
**Modelo 1795688938258** (edição de Davi, 27/11). `{{c2::Sympathetic}} ganglia by gut segment / Stomach and duodenum: {{c1::celiac}} / …` → o sistema também é lacuna.
**Modelo 1794491899516** (Davi, 01/12: “AGORA FICOU TOP”, após críticas repetidas à escrita). `Initiating events in <b>DIC</b><br><br><u>Placental material</u> releases {{c1::<b>tissue factor</b>}} into the circulation<br><u>Severe burns</u> injure the {{c1::<b>endothelium</b>}}, reducing local anticoagulant activity` · cada exemplo é uma pista concreta para seu primeiro elo, sem tradução da própria resposta.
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
**Modelo 1794688536712** (“bom card como um todo!!!”, 25/11). `Entre as lâminas do <b>mesocolo transverso</b> correm as artérias e veias {{c1::cólicas médias}}` (anatomia: frente PT, verso EN).
**Modelo 1792332212625** (“isso sim é uma boa imagem”, 25/11). nervos VI, VII e VIII saindo do sulco {{c1::bulbo-pontino}} com a figura da face do tronco.
**Modelo 1795688945810** (edição de Davi, 27/11). `Above the <b>pectinate line</b>, <u>visceral sensation</u> detects {{c1::<b>distension</b>}}` → ele cortou a segunda frase: uma informação por card.
**Modelo 1791000307177** (Davi, 01/12: “TOPPPPPPP”). `Release of the <b>enzymatic component</b> of <u>pancreatic secretion</u> is primarily stimulated by {{c1::<b>cholecystokinin (CCK)</b>}}` · verso compara secretina e CCK nas células ductais e acinares; a figura mostra os dois compartimentos. Copiar a pista concreta (qual componente) e a comparação curta no verso.
Anti do tipo: **Anti 1792339386764** (“card mt bobo”); **Anti 1791575683767** (trivia); **Anti 1791627548276** (sigla sozinha); **Anti 1792713388840** (resposta na pergunta).

## §T6. Leitura de figura ou gráfico
Operação: identificar na figura real o achado, a estrutura ou o valor. Herdar: pergunta direta sobre a figura; verso que diz como se lê; figura focal e grande.
**Modelo 1791826286795** (“melhorei”). `Which drugs have the same maximal efficacy? {{c1::A and B}}` · verso: altura do platô (eficácia) × EC50 (potência)
**Modelo 1790981521328** (“imagem top, esse card ficou muito bom”). `The inferior pancreaticoduodenal artery is the first branch of the {{c1::superior mesenteric}} artery` + figura do ramo
**Modelo 1792081484462** (X). `Post-primary pulmonary TB favors the {{c1::apices}}, where oxygen tension is relatively high` + radiografia
**Modelo 1791627547602** (“boa imagem”). `The {{c1::promoter}} is where {{c2::RNA polymerase II::polymerase}} and general transcription factors bind upstream of a gene` + figura do promotor
**Exemplar 1794499367757** (“MELHOREI, APRENDE”). Três curvas de dose–resposta antecedem a pergunta sobre quais atingem a mesma eficácia máxima. O gráfico é indispensável para responder A e B. O verso explica a leitura pela altura do platô e pela concentração a meia resposta do próprio fármaco.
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

1. Ensina uma relação (A1) e **explica**: a frente responde por quê/como, não só o quê (A1b); tem lugar no processo da aula; não repete outro card (A3); é desta aula e do ciclo básico (A4).
2. Faz sentido sozinho daqui a meses: órgão/processo/desenvolvimento na frente (A6).
3. Lacuna no nome que se decora, 1–3 palavras, de preferência no fim (B1, B4).
4. Uma resposta só; sem “x ou y”; dica de categoria só se ambíguo; sem iniciais (B2, B5).
5. Tapei a lacuna: não dá para acertar por contexto, oposição, sigla, termo repetido ou linha vizinha (B3).
6. Frase simples, ordem natural, sem “;”, sem jargão vago, sem absoluto falso (B6, A5); sigla com nome (B7).
7. Negrito em 1–2 palavras que carregam a relação ou separam a linha, só o fragmento que discrimina; sublinhado/itálico no atributo que induz; dentro da lacuna só na palavra discriminante (edições de Davi 1793784423639, 1794245993191); nada de critério ou linha inteira em negrito (C1, C2; gate `excesso_negrito`).
8. Verso de 1–3 linhas com porquê / consequência / vizinho / termo explicado, sem repetir a frente, sem travessão nem hífen no início da linha, texto acima da imagem, dois `<br>` no fim (C3). IO: uma linha de função/relação embaixo (C3b).
9. Organizador: título com o eixo, linha vazia, critério visível por linha, cloze no essencial, classificação com fonte, índices pelo que se recupera junto (C4).
10. Conceito visual com figura real recortada no alvo, legível no celular, sem fonte embaixo (C5); inglês (anatomia: frente PT, verso EN) (C6).

---

# PARTE E — EXEMPLARES AMPLIADOS (15/11): o que Davi marcou com X, elogiou ou reprovou desde 08/11

Davi (15/11, F-20261115-CLAUDE-07): “sinto que poucos exemplares tem sido lidos no pipeline também, engorda esse arquivo com vários feedbacks que já dei para vc e deixei no anki, de coisas que gostei, não gostei / tanto para o deck como um todo quanto para o card individual / […] ainda generoso”. Fonte: 124 cards com X (“gostei”, registro do complemento `tab-log.jsonl`) que ainda não estavam aqui e os comentários de 08–15/11. As Partes A–D continuam valendo; aqui ficam mais pares por defeito, para o executor achar um caso parecido com o que está escrevendo. Deck como um todo: GUIA-4 §2–§3.

## E1. Explicar e pôr a lacuna, não puxar uma frase e pôr cloze

Davi (mucosas, 15/11): “OS CARDS DESSE DECK FICARAM RUINS, PODERAIM EXPLICAR E PÔR CLOZE, AO INVÉS DE PUXAR UMA FRASE E POR ISSO PÔR CLOZE” (1794313585558); “AO INVÉS DE ESTATAR UM FATO, SERIA MELHOR EXPLICAR COM UM CLOZE DE QUALIDADE” (1794313585305); “card não fica claro, tem que ser mais explicativo, tá saindo zuado” (1794313587358); “não ficou claor” (1791780605649); “não ficou nada claro aqui” (1794313587889). Antes (08–12/11): “card meia boca O QUE ESSE CARD QUER ENSINAR? volta na aula, pensa e reensina” (1792787430076); “cards do kenhub não estão ensinando, só colocando fatos” (1792697132505); “MANTÉM CONTEÚDO, MELHORA CARD” (1793984247875).

O teste: a frente diz **o que acontece e por quê** com palavras do processo, e a lacuna cai no nome que esse processo produz. Frase de lâmina com uma palavra apagada não passa.

**Anti 1794313585305 — fato estatado.** ✗ `The <b>gut immune system</b> stays <b>tolerant</b> to {{c1::food}} antigens and {{c1::bacteria}} while still responding to pathogens` (a frente só repete a lâmina; as lacunas saem do próprio enunciado). ✓ `Gut immunity tolerates food and commensals by default and switches to defense only when a microbe {{c1::crosses the epithelium}}` · verso com o porquê (comida é essencial, comensal protege; por isso o receptor fica abaixo da superfície apical e o neutrófilo só chega depois da invasão).
**Anti 1794313585558 — frase puxada.** ✗ `<b>Gut dendritic cells</b> become <b>tolerogenic</b> under {{c1::retinoic acid}}, a vitamin A derivative made by epithelium and dendritic cells` ✓ o que a célula faz de diferente e o que isso causa: `Gut dendritic cells make little IL-12 or IL-4 and mostly {{c1::TGF-β}}, so the T cells they activate lean toward regulation` · verso: o programa “soft” vem do microambiente (ácido retinoico).
**Anti 1794313587358 — organizador que não explica.** ✗ `Naive CD4 T cells in gut TGF-β: / - TGF-β alone, no IL-12: {{c1::Th3}} and other Tregs / - plus IL-6: {{c1::Th17}}` ✓ a mudança contada como processo: `In the TGF-β-rich gut, naive CD4 T cells stay regulatory; when infection adds {{c1::IL-6}} from activated macrophages and dendritic cells, they become Th17 cells`.
**Anti 1791780605649 — sequência sem o elo.** ✗ `In the Peyer's patch follicle, antigen-presenting cells such as {{c1::dendritic cells}} receive antigens sampled by M cells` ✓ a ordem do transporte, com o que cada célula faz: `Over a <b>Peyer patch</b>, M cells carry luminal antigen across the epithelium to {{c1::dendritic cells}} in their basal pocket, which present it to follicle T cells` + figura da célula M (Junqueira 14-13d); a célula M já é lacuna de outro card do deck, por isso aqui a lacuna é o elo seguinte.

**Exemplar 1791625421906 (X).** `The <b>same pathogen</b> can cause localized or disseminated disease depending on which {{c1::<b>T helper subset</b>}} dominates the response` · verso: `TB: granuloma (Th1) × miliar / Leishmaniasis: cutaneous × visceral` → um princípio que explica duas doenças; a lacuna é o agente que decide.
**Exemplar 1791716432998 (X).** `Necrosis of macrophages infected by <i><b>M. tuberculosis</b></i> releases {{c1::<b>bacilli</b>}} that can infect new cells` · verso: `The same immune response that contains bacilli can damage host tissue.`
**Exemplar 1793301690845 (X).** `In a <b>lytic viral infection</b>, the host machinery is diverted to viral genomes and proteins, so the cell usually stops {{c1::dividing::cell activity}}` · verso: `Synthesis is not switched off, it is redirected to viral proteins.<br>Transforming viruses do the opposite and push the cell into the cycle.` → causa visível, efeito na lacuna, vizinho que confunde no verso.
**Exemplar 1792659588552 (X, depois de “IMAGEM”).** `<b>Rotation of the stomach</b> in the embryo pulls the dorsal mesogastrium left, opening the {{c1::<b>omental bursa</b>}} behind it` → movimento → consequência → nome.
**Exemplar 1792713404505 (X).** `Após passar atrás da primeira parte do duodeno, o <b>colédoco</b> percorre um sulco na {{c1::cabeça do pâncreas}}.` · verso: `That is why a tumor in the pancreatic head blocks bile flow` → o fato de posição ganha a consequência que o faz durar.
**Exemplar 1792713405305 (X).** `A <b>prega espiral</b> ajuda a manter o ducto cístico {{c1::aberto}}, permitindo a passagem da bile.` · verso: `Also called the Heister valves<br>It also resists sudden emptying when abdominal pressure rises, as in coughing`.
**Exemplar 1791575024195 (X).** `A <b>slow wave</b> that reaches only the {{c1::<b>contractile</b>}} threshold, with no spike potentials, still causes a weak contraction` · verso compara os dois limiares (Ca²⁺ pequeno → contração fraca; spikes → forte).
**Exemplar 1791557940956 (X).** `Unlike plant (cellulose) and bacterial (peptidoglycan) walls, the <b>fungal cell wall</b> is built of {{c1::<b>chitin</b>}} and β-glucans` → o contraste com os vizinhos na própria frente torna a resposta única.

## E2. Card normal, organizador, IO: escolher pelo que a aula pede

Davi: “não precisa ser organizador, só um car dnormal para explicar o mecanismo serviria perfeitamente” (1794313584255); “TODOS ESSES CARDS DESSA FAMÍLIA PODEM SER SÓ 1 ORGANIZADOR” (1792697136205); “isso aqui fica melhor como IO vários IO, um por impressão, cria e mantém o organizador” (1792713394868); “falta um organizador de crispr” (1791630174794); “falta um organizador passo a passo de crispr” (1792786398983); “falta um organizador de cerebelo” (1792697440304); “colocar cloze nos três e deixar como lista, tipo em tópicos, padrão melhorar para isso” (1793875231200); “gostei dos cards organizadores, mas pode ter mais cloze por card” (1792588686961).

Regra que sai daí: **mecanismo com duas condições e um desfecho** (saudável × infectado; com × sem IL-6) é card normal que conta o processo; **família de fatos paralelos** (vários números, várias partes, vários passos de uma técnica) é um organizador; **estruturas numa figura** são IO, um por estrutura, e o organizador fica ao lado.

**Anti 1794313584255.** ✗ `<b>Physiological inflammation</b> of the gut lamina propria: / - <b>healthy gut</b>: lymphocytes and {{c1::plasma cells}}, no damage / - <b>pathogen invasion</b>: rapid influx of {{c1::neutrophils}}` ✓ `The healthy gut lamina propria is full of lymphocytes and plasma cells yet causes no damage: a regulated, {{c1::physiological}} inflammation against food and commensals` + um card próprio para o neutrófilo que chega quando o patógeno cruza o epitélio.
**Exemplar 1792166969765 (X).** `How the <b>immune system</b> fails:<br><br>1. Too weak a response: {{c1::<b>immunodeficiency</b>}}<br>2. Adaptive response against self: {{c1::<b>autoimmunity</b>}}<br>3. Innate inflammation with no trigger: {{c1::<b>autoinflammatory</b>}} disease` · verso: o vizinho (hipersensibilidade) e a aula onde ele mora.
**Exemplar 1792166970767 (X).** `<b>Peripheral tolerance</b> of mature T cells:<br><br>1. {{c1::<b>Anergy</b>}} (antigen without costimulation)<br>2. Suppression by {{c1::<b>regulatory T</b>}} cells<br>3. {{c1::<b>Deletion</b>}} by apoptosis` · verso: `Each mechanism has a single-gene disease when it fails: FOXP3 (IPEX) for Treg, FAS (ALPS) for deletion`.
**Exemplar 1794421451623 (X).** `<b>Diencéfalo</b>, partes:<br><br><b>Acima</b> do sulco da parede do III ventrículo: {{c1::tálamo}}<br><b>Abaixo</b> desse sulco: {{c1::hipotálamo}}<br><b>Atrás</b>: {{c1::epitálamo}}<br><b>Lateral</b>, invisível na vista medial: {{c1::subtálamo}}` → critério espacial em negrito, uma palavra por linha.
**Exemplar 1792081475762 (X).** causas de inflamação granulomatosa em três grupos da fonte (infecção, corpo estranho, causa desconhecida), c1/c2 alternados dentro de cada grupo.
**Exemplar 1790974689880 (X).** `Three external features distinguish the <b>large intestine</b> from the small intestine` com c1/c2/c3 um por traço · verso: `The rectum has none of them` → o vizinho que falta vira uma linha.
**Exemplar 1792713409954 (X).** `Principais regiões de <b>anastomoses portossistêmicas</b>:` com quatro linhas · verso: cada região → a variz que ela produz, uma por linha com o gancho em negrito.
**Exemplar 1792787433932 (X).** `<b>What viral virulence factors permit</b>` com o efeito em negrito e o nome na lacuna (`<b>Access to a host niche</b>: {{c1::colonization}}`).

## E3. Verso: o porquê, o vizinho, o exemplo que Davi pediu

Davi: “PENSA E ENTENDE PORQUE O COMENTÁRIO TÁ RUIM” (1791557942932); “PODERIA ter tb o porquê no verso” (1791630910143); “poderia aprofundar um pouco mais no comentário” (1791983682407); “comentário pode ter o vírus que dá isso” (1793199690258); “coloca no comentário o principal hormônio que estimula isso” (1792659602475); “coloca no comentário o papel como célula produtora de colágeno também” (1792659605303); “coloca no comentário como teria dna no citoplasma para ser transcrito” (1792695031916); “COMENTÁRIO TEM QUE EXPLICAR SUCINTAMENTE ESSE PROCESSO COM BASE NA DIFERENÇA DELE PRO NORMAL” (1791625425478); “COMENTÁRIO TEM QUE EXPLICAR O QUE O COMPLEXO FAZ” (1792082068909); “falta comentário explorando mais essa bactéria ou outro card que explorasse outro aspecto dela” (1792175891859); “NÃO FICA CLARO PORQUE É PDGF E NÃO TGF B” (1791983683760); mucosas: comando de comentário em 8 notas (versos que repetiam a frente ou citavam fármaco).

Padrão dos pedidos: o verso responde à pergunta que o card deixa no ar — **por que esse número, por que esse e não o vizinho, o que esse complexo faz, qual o exemplo clássico, qual o hormônio que dispara.** Duas linhas bastam.

**Exemplar 1793199690258 (X depois do pedido).** `Which viral <u>virulence factor</u> causes<b> respiratory cell fusion</b> and <b>multinucleated giant cell</b> production? {{c1::F (fusion) protein}}` · verso: `Respiratory syncytial virus (RSV) is the classic respiratory example: its F protein promotes fusion of infected cells` → o exemplo que Davi pediu, numa linha.
**Exemplar 1793301694840 (X).** `<b>CMV</b> infects white blood cells and blocks expression of {{c1::MHC I}}, <u>inhibiting cytotoxic T-cell killing</u>` · verso: `Hiding MHC I escapes CD8 T cells but removes the brake on NK cells.` → a consequência que liga a outra aula.
**Exemplar 1793986746609 (X).** `<b>Bleeding time</b> is normally between {{c1::2}} and {{c1::7}} minutes` · verso: `A prolonged bleeding time points to a platelet problem, that is, primary hemostasis.` → o número ganha o uso.
**Exemplar 1794245981390 (X).** `Lesão do <b>nervo</b> {{c2::<b>facial</b>}} pode abolir a {{c1::<b>gustação</b>}} dos dois terços anteriores da língua` · verso: `Taste fibers leave with the chorda tympani.` → o porquê anatômico em seis palavras.
**Exemplar 1794245962340 (X).** `Regra dos 4: lesão do tronco que atinge <b>núcleos ou nervos cranianos motores</b> causa perda {{c1::ipsilateral}} do nervo atingido` · verso: `Cranial nerve signs point to the side of the lesion; long-tract signs point to the other side.`
**Exemplar 1791625424957 (X).** `What protein is associated with <b>MHC I</b>? {{c1::β2-microglobulin}}` · verso: `Whereas <b>MHC II</b> is associated with <b>invariant chain</b>` → o par que confunde.
**Exemplar 1792677742577 (X).** `Which type of viral genome is <b>not infectious by itself</b>? {{c1::(-) RNA::dsDNA, (+) RNA, (-) RNA}}` · verso explica por que cada alternativa errada é infecciosa ((+) RNA vai ao ribossomo; dsDNA é transcrito).
**Exemplar 1792166978741 (X).** `{{c1::B}}-cell deficiencies cause recurrent bacterial infections / {{c1::T}}-cell deficiencies produce fungal and viral infections` · verso: `<b><u>B</u></b>-cell deficiency = <b><u>B</u></b>acterial` → mnemônico curto no verso é bem-vindo.
**Anti 1794323899219 (mucosas, comando de comentário).** ✗ verso `Blocking this adhesion (natalizumab, vedolizumab) keeps effectors out of the gut` (fármaco numa aula de processo) ✓ `MAdCAM-1 is the addressin of gut venules, so only cells imprinted with α4β7 leave the blood there`.
**Anti 1791780353019 (comando de comentário).** ✗ `They are the effector cells of parasitic infections and some hypersensitivity reactions` (genérico) ✓ o mecanismo: Th2 → IL-5 recruta; o eosinófilo solta proteína básica principal sobre o verme grande demais para fagocitar.

## E4. Específico, não geralzão

Davi: “COMENTÁRIO PODERIA EXPLICAR MAIS FALTOU CARD MAIS ESPECÍFICO DE MEMÓRIA IMUNE, ESSE TÁ MT GERALZÃO” (1791625427783); “pode ser mais específico e me ensinar mais sobre a candida fazer algo semi clínico: explicar a clínica pela fisiopatologia associada Às características microscópicas” (1791630907168); “pode ser mais específico, do como isso ocorre” (1791910088199); “PODERIA SER MAIS ESPECÍFICO” (1793875228027).

**Anti 1791625427783.** ✗ `T cells that survive the contraction become long-lived {{c1::memory}} cells that respond faster to the same antigen` (vale para qualquer coisa) ✓ o que muda na célula de memória e por que responde mais rápido (mais precursores, limiar de ativação menor, receptores de migração próprios), em card próprio.
**Anti 1791910088199.** ✗ `In tuberculous granulomas, macrophage-mediated immune injury contributes to central {{c1::necrosis}}` ✓ dizer **como**: macrófagos ativados por IFN-γ liberam enzimas e radicais; a hipóxia do centro completa a necrose caseosa.
**Anti 1793875228027.** ✗ `Matrix proteoglycans bind and store {{c1::growth factors}}` ✓ nomear o fator e o efeito (heparan sulfato guarda FGF-2, que é liberado quando a matriz é degradada na ferida).
**Anti 1791630907168.** ✗ `Candida attaches to host cells through surface {{c1::adhesins}}` ✓ a clínica explicada pela morfologia (hifa invade o epitélio → placa que não sai ao raspar; levedura comensal × hifa invasora).

## E5. Negrito: ruim, bom, e o que Davi marcou

Davi: “negrito ruim / / bom conteúdo” (1794313586606); “negrito ruim” (1794495618774); “negrito” (1792697443254); “mt negrito zuado” (mucosas, 15/11). Ver C1 (edições de Davi 1793784423639 e 1794245993191).

**Anti 1794313586606.** ✗ `<b>Secretory IgA</b> protects mucosae mainly by {{c1::neutralization}}, blocking microbial adhesion and toxins without complement or inflammation` (negrito só no sujeito; o que separa a IgA dos outros anticorpos, proteger sem inflamar, fica apagado) ✓ `<b>Secretory IgA</b> protects mucosae by {{c1::neutralization}}: it blocks microbial adhesion and toxins <u>without complement or inflammation</u>`.
**Exemplar 1790980916029 (X).** `<u>Straight crypts</u>, abundant goblet cells and <u>no villi</u> identify this H&E section as {{c1::<b>colon</b>}}` → sublinhado nos dois traços que decidem.
**Exemplar 1790981516405 (X).** `The {{c1::<b>gastroduodenal</b>}}<b> artery</b> gives rise to the <u>anterior superior</u> and <u>posterior superior</u><b> pancreaticoduodenal arteries</b>` → negrito no objeto, sublinhado no que separa os ramos.
**Exemplar 1791625426108 (X).** `{{c1::<b>Lepromatous</b>}}<b> leprosy</b> is associated with a strong {{c2::<b>Th<sub>2</sub></b>}}<b>-cell</b> response, allowing for {{c2::<u>humoral</u>}}<u> immunity</u>`.

## E6. Imagem: pequena, repetida, errada de vista

Davi: “IMAGEM EPQUEAN OLHA TODAS QUE HÁ E CORRIGE / quando clico no q pode ser por imagem pequena tb se ela for pequena, provavelmente e por isso” (1793199676008); “TAMANHO DAS IMAGENS TEM QUE SER AVALIADO COM GATE” (1792170504428); “TAMANHO DA IMAGEM EM CADA CARD TEM QUE SER GATE: TÁ SENDO MT PEQUENO” (1793986752415); “imagem pequena, todas do deck” (1793889229414); “VISAO AQUI DA IMAGEM DEVERIA SER POSTERIOR, NÃO CRANIO CAUDAL” (1792713388228); “CARD ruim: melhor uma imagem de um neurônio assim e uma explicação melhor” (1792697134942); “imagem pode melhorar: para decks de anato, variedade de imagens ajuda” (1792697439955).

**Anti mucosas (comando de imagem em 1794313583756, 1794313584807, 1791147098269).** ✗ o mesmo esquema do GALT com os círculos do slide em três cards; foto de linfócitos intraepiteliais com as setas cortadas na borda; card dos cílios sem figura. ✓ uma região diferente da figura de base para cada card, sem marcação do slide (vilosidade com IEL; linfático até o linfonodo mesentérico); a célula M do Junqueira (14-13d) só no card da célula M; o epitélio respiratório com o muco subindo no card do escalador mucociliar.
**Exemplar 1793199695176 (X).** figura do coilócito na frente, a pergunta sobre o que a figura mostra, verso com como se reconhece (`clear halo around a wrinkled nucleus`).
**Exemplar 1793875229774 (X).** granulação com a figura do tecido vermelho e granular, verso com o que atrasa a fase (vitamina C, cobre).

## E7. Coerência entre cards do mesmo deck

Davi: “esse card não faz sentido com o outro card que vem falar que o lado mais lateral afeta o mais ipsilateral / imagens poderiam melhorar, mt repetidas” (1794245991415); “tem um outro card mt parecido com esse, deixar os dois diferentes” (A3). Mucosas (15/11): dois cards de muco caliciforme, dois de resistência à colonização, dois de hipótese da higiene, dois de fumaça e cílio no mesmo deck.

Antes de fechar o deck, ler as frentes na ordem e perguntar: algum card contradiz, repete ou é o mesmo fato com outra frase? Repetido sai do deck da aula (fica na aula de origem, se for associado) ou vira linha de verso; contradição se resolve na fonte.

## E8. Precisão e nome certo

Davi: “ISSO TÁ CORRETO? conferir com várias fontes” (1792713407379); “NÃO SERIA DUCTO HEPÁTICO COMUM” (1792713402378); “NOME GENÉRICO!!!! VÁRIOS CARDS DO KENHUB O NOME ESTÁ ERRADO” (1792264996814); “quando é assim, pde ser só fissura mediana anterior” (1792697131149); “aqui é só sulco anterolateral... roda esse ajuste para todo o deck de neuroanato” (1792697131903).

Conferir em duas fontes todo nome e toda relação anatômica antes de instalar; o nome é o mínimo inequívoco na figura (sem “da medula espinal” quando a figura já é da medula).

---

# PARTE F — Rodada de comentários de 20/11 (F-20261120-CLAUDE-12): o que Davi apontou de novo

Davi: “pode corrigir tudo bem, inclusive os mesmos defeitos em outros cards que vc perceber / também aprende para não errar mais isso”. 98 pendências (`arquivos-trabalho/comentarios-2026-11-20`). O ✓ abaixo é correção do executor (não aprovação), salvo onde diz edição de Davi.

## F1. Organizador: uma palavra por aspecto (três falas na mesma aula)

Davi: “deixa menor, quero uma só palavra para lembrar de cada aspecto, mantendo no máximo duas” (1794420129031); “de novo, prefiro uma só palavra para lembrar de uma ideia inteira, como demonstrei anteriormente em outros organizadores” (1794420131282); “em organizadores, economizar palavras é essencial” (Modelo 1794420136378); “colocar clozes 2 a 2” (1794420112580); “coloca entre parênteses uma palavra por critério” (1794420140579).
**Anti 1794420129031.** ✗ `- <b>sustained</b> {{c1::proliferative signaling}} … - <b>evading</b> growth suppressors` (lacunas de duas palavras e linhas sem lacuna) → ✓ `<b>Sustained</b> {{c1::proliferation}} / <b>Evading</b> {{c1::suppressors}} / <b>Resisting</b> {{c1::death}} / <b>Replicative</b> {{c2::immortality}} / <b>Inducing</b> {{c2::angiogenesis}} / <b>Activating</b> {{c2::invasion}}`.
**Anti 1794420140579.** ✗ `T: {{c1::size and/or local extent of the primary tumor}}` → ✓ `T: primary tumor ({{c1::size}})` / `N: lymph nodes ({{c1::regional}})` / `M: metastasis ({{c1::distant}})`, explicação no verso.
**Anti 1794420112580 — quatro lacunas num índice.** ✓ c1, c1, c2, c2. Para dividir nota já estudada, só **acrescentar** o índice novo nas linhas de baixo; tirar índice esvazia card com histórico.
Teste antes de fechar organizador: pista ≤ 2 palavras, resposta ≤ 2 (preferir 1), nenhuma linha sem lacuna, ≤ 3 lacunas por índice, qualificador (mostly, generally, classically) fora. Pergunta de raciocínio também: a lacuna é o termo, nunca a frase (14 autorais da Pt75 tinham respostas de até 15 palavras).

## F2. Negrito: o tema do deck não é destaque; a pista sublinhada, o nome em negrito

Davi: “ESSE DECK INTEIRO FICOU COM POUCO NEGRITO, MENOS QUE O ANKING, NO GERAL UMA PALVRA SÓ POR CLOZE” e “NEGRITO NO DECK INTEIRO” (Choque/CIVD); “negrito” de novo no Mesos depois da correção de 17/11 (1794688823157); “NEGRITO E SULINHADO EM LOCAIS RUINS, MAS BOM CARD” (1794420110910); “NEGRITO” no Modelo dos RNAs (1792787231967).
**Anti 1794491889492.** ✗ `In progressive <b>shock</b>, hypoxia shifts cells…` (o único destaque é o tema, igual em todo card) → ✓ `In <b>progressive shock</b>, cells switch to <u>anaerobic glycolysis</u>, and the resulting {{c1::lactic acidosis}}…`. Teste: olhando só os destaques de três cards seguidos, se todos dizem “shock”, está errado.
**Anti 1794688823157.** ✗ `Suspende as alças do <b>delgado</b>: {{c1::mesentério}}` (negrito na pista) → ✓ `Suspende as alças do <u>delgado</u>: {{c1::<b>mesentério</b>}}` (como nas edições de Davi 1794245993191 e 1793784423639: pista sublinhada, nome a lembrar em negrito).
**Anti 1794420110910.** ✗ `<u>new tissue growth</u> … <u>characteristics</u>` (sublinhado em palavra que não induz) → ✓ `distinguish it from <u>hyperplasia and repair</u>`.
**Anti 1794506375794.** ✗ `<i>activation</i> brake…: {{c1::CTLA-4}}` com negrito só no título → ✓ `Limits <b>activation</b> by taking B7 from CD28: {{c1::CTLA-4}}`.
**Anti 1794499369934.** ✗ negrito no exemplo (`<b>G-protein</b>`) → ✓ no critério (`<b>favors one pathway</b>`).
**Modelo 1792787231967, fala “NEGRITO” (20/11):** um negrito por linha no fragmento que discrimina (`<b>ligand</b>`, `<b>Perfectly</b> base-pairing`, `<b>own chromosome</b>`), estrutura preservada. “Perfectly” é acréscimo do executor (não pedido de Davi) para separar siRNA de miRNA; a aprovação dele vale para a versão de 10/11.
Nunca negrito em palavra de estrutura da frase (pares, camada, componentes, “Qual estrutura a seta indica?”).

## F3. Resposta entregue: sigla, raiz, cognato, oposição

**Anti 1794491893642.** ✗ `…activate {{c1::complement}}, and its fragments C3a and C5a…` (a sigla soletra o sistema) → ✓ `whose <u>anaphylatoxins</u> help activate the endothelium`; C3a/C5a no verso.
**Anti 1794491888736.** ✗ `hypoxia spreads…: {{c1::progressive}}` / `no longer reverses: {{c1::irreversible}}` (pista com a raiz) → ✓ critério da lâmina (`reaches vital organs`, `can no longer prevent death`).
**Anti 1792696998605.** ✗ `…separada do bulbo… pelo sulco {{c1::bulbopontino}}` (ponte + bulbo visíveis formam o nome) → ✓ lacuna em nome que a frente não monta.
**Anti 1794420112229.** ✗ `{{c2::papillary}} pattern… {{c1::papilloma}}` (no c1, papillary visível dá papilloma) → ✓ descrever as projeções e cobrar o nome.
**Anti 1794420135880.** ✗ `implant {{c1::discontinuous}} with the primary, unlike… contiguity` (sai por oposição) → ✓ `grow as an <b>implant</b> <u>separate from the primary</u> form a {{c1::metastasis}}`.
Card aberto por **qualquer** comando (inclusive só de imagem) passa pelo teste de tapar a lacuna.

## F4. Tamanho: contar cada autoral, não só a média

Davi (1794506377721): “cards autorais tão vindo mt grandes, adereça isso com prioridade pro revisore”. ✗ 58 palavras (`In the <b>neuroendocrine loop</b> of inflammation, IL-1 and IL-6 drive the hypothalamus (CRH) and the pituitary ({{c2::ACTH}})…` + verso de três linhas) → ✓ 34 (`<b>IL-1 and IL-6</b> reach the hypothalamus, pituitary {{c2::ACTH}} rises, and the adrenal releases {{c1::cortisol}}, which brakes inflammation` · `ACTH is adrenocorticotropic hormone<br>The stronger the inflammation, the more cortisol: a closed loop`). Corta-se primeiro o rótulo de abertura e os parênteses; verso com uma linha de porquê; fato lateral sai. Autoral novo ou comentado acima de 45 palavras (frente + verso) é reprovação grave do revisor; os longos já entregues sem comentário ficam (F-20261120-CLAUDE-03).

## F5. Verso: o porquê, e a tradução do termo

“COLOCAR PQ NO COMENTÁRIO” (1794420121780) e 7 comandos de comentário na Pt75/Hi05: ✗ `Locally destructive, but rarely metastasize` → ✓ + `The brain lacks conventional lymphatic drainage and these tumors rarely enter systemic veins, so they spread through the CSF instead`. Comando de comentário só se cumpre quando o verso responde “por quê?”. “explica no comentário o processo, o porquê e como” (1794313585558): de onde vem o sinal → o que a célula faz → para que serve.
**Tradução só em anatomia e nomenclatura** (Davi, 25/11, 1794420140579: “TIRA TRADUÇÃO DE TODOS QUE NÃO ANATO E NOMENCLATURAS”; substitui o pedido de 20/11 em 1794420131528): o bloco `<b>Em português</b>` (termo = tradução) fica só em card de anatomia e em card que ensina nomenclatura (nomes de tumores benigno/maligno, tabela de nomes); nos demais ele sai. Tabela de nomenclatura vai em duas versões, inglês e português (1794420112829).
Cópia AnKing: a linha acrescentada pelo NEBLI entra sem hífen e **acima** das figuras (38 cópias do deck 70 estavam com hífen e embaixo).

## F6. Comentário de IO (UC07): fato novo, que aparece na figura

Davi (1792351068777): “temos que passar arrumando todos os kenhub / o comentário deles tá mt ruim tb”. 23 dos 50 IO da UC07 AN06 repetiam o cloze de outro card ou falavam do que não estava na figura. ✗ `Hematoma aqui vem de ruptura de <b>veias em ponte</b>…` (é a resposta de outro card) → ✓ `Abre-se por clivagem na camada de <b>células da borda dural</b>`. ✗ ligamento denticulado comentado numa figura do encéfalo → ✓ `Acompanha os vasos para dentro do córtex, formando o <b>espaço perivascular</b>`. Teste: a linha diz algo que nenhuma frente ou verso do deck diz, e o que ela descreve aparece na figura?

## F7. Imagem: livro da UC antes de declarar “sem figura”; um card, uma figura

Comandos de imagem que sobreviveram a várias rodadas se resolveram com o livro da UC (Abbas 6-6, 5-11, 1-14, 8-11; Junqueira 14-12b; Robbins 7-5, 7-9, 7-10, 7-12 a 7-17): procurar no PDF pela legenda (`FIGURA n-n` + termo) e recortar o painel. Figura “pequena” (1794420121046, 1794420137031) = painéis de 266 px lado a lado ou mapa de corpo inteiro: trocar por micrografia focal empilhada. Uma foto servindo a dois cards (fossas × prega lateral) → cada card com a figura do seu alvo. Tabela de quatro colunas → recompor os painéis em linhas. Esquema desenhado (SVG da crista neural) → micrografia real. Lâmina com letra de ~7 px no celular não serve mesmo recortada: melhor pendência declarada.

## F8. Contexto e especificidade

**Anti 1792588687068.** ✗ `O ramo do <b>sulco lateral</b> entre as partes triangular e opercular…` → ✓ `No <b>giro frontal inferior</b> do cérebro, o ramo do sulco lateral que separa a parte triangular da opercular é o {{c1::ascendente}}`.
**Anti 1794506376369** (“poderia ser mais específico”). ✗ `{{c1::danger signals}} lower Treg suppression and let it respond` → ✓ o efeito concreto que a fonte nomeia (`let it make {{c1::IL-2}} and proliferate`).
**Anti 1794506376871.** Título que promete uma relação (“reinforced by its own cytokine”) e linha que cobra outra (IL-6 não é produto do Th17) → conferir cada linha contra a relação do título (Th17: IL-21, lâmina 50; TGF-β + IL-6 no verso).

---

# PARTE G — Rodada de comentários 20/11b (F-20261120-CLAUDE-13): o que voltou depois da correção da manhã

52 pendências marcadas depois da rodada da manhã; 11 delas em cards que a manhã tinha dado como corrigidos (`arquivos-trabalho/comentarios-2026-11-20b`). O ✓ é correção do executor, não aprovação de Davi. A lição geral: **comando repetido sem fala = a dimensão continua errada**; corrigir outra dimensão do card (só a imagem, só o negrito) não fecha o pedido.

## G1. Comando de escrita se cumpre mudando a estrutura, não as palavras
**Anti 1794323273167** (escrita estranha duas vezes). ✗ `<b>Intestinal dendritic cells</b> can extend processes between epithelial cells to sample luminal antigen while preserving the seal with {{c1::tight junctions}}` (lacuna presa a oração pendurada) → ✓ `Without an M cell, a gut <b>dendritic cell</b> samples the lumen by slipping a process <u>between enterocytes</u>, keeping the gap sealed with its own {{c1::tight junctions}}`. Ordem: contexto → o agente faz X → nome.
**Anti 1794420135379.** ✗ `Main DNA check of each cell cycle <b>checkpoint</b>:` (título sem verbo) → ✓ `What each cell cycle checkpoint looks for in the DNA:`. “Uma palavra por aspecto” vale para a lacuna, não para o título: ler o título em voz alta.

## G2. Uma palavra por aspecto: a palavra é o que a fonte mede
**Anti 1794420140579** (“ARRUMA O N, tá estranho”). ✗ `N: lymph nodes ({{c1::regional}})` (não é o que a letra mede; e “regional” visível entrega `distant` por oposição) → ✓ `N: lymph nodes ({{c1::involvement}})`, verso com a escala TX/T0/T1–T4, NX/N0/N1–N3, M0/M1 (“COLOCA O CERTO NO COMENTÁRIO”).

## G3. Negrito: tampe a lacuna e conte os destaques que sobram
**Anti 1794491889244** (deck 70: “NO GERAL UMA PALAVRA SÓ POR CLOZE”). ✗ único negrito dentro da lacuna (`{{c1::<b>sympathetic</b>}}`) → ✓ `During <b>compensated shock</b>, <u>coronary and cerebral</u> vessels <b>keep their flow</b> because they respond little to {{c1::<b>sympathetic</b>}} vasoconstriction`. Os AnKing do mesmo tema marcam 2–3 termos por frente (condição e efeito). Zero destaque fora da lacuna é defeito.
**Anti 1791627547475.** ✗ `<b>links transcriptional activators</b> … <b>RNA polymerase II machinery</b>` (expressões inteiras) → ✓ `Which complex <u>links</u> DNA-bound <b>activators</b> to RNA polymerase II? {{c1::Mediator}}`.

## G4. “Descritivo” de novo: o elo que separa a resposta do vizinho vai para a frente
**Anti 1794491894709.** ✗ `In sepsis, many lymphocytes die by {{c1::<b>apoptosis</b>}}, leaving the patient immunosuppressed` (Anti 1791629587772 de volta) → ✓ `…die by {{c1::<b>apoptosis</b>}}, and macrophages that <u>engulf them without inflammation</u> release <b>IL-10</b>, deepening immunosuppression` · verso: `Necrotic cells would spill their contents and inflame instead`.

## G5. Pista lexical escondida: via, sigla e célula
**Anti 1791625435532.** ✗ `Treg-derived {{c1::TGF-β}} activates <u>SMAD2/3 signaling</u>` (a via exclusiva entrega a citocina) → ✓ `<b>Tregs</b> release {{c1::TGF-β}}, which acts <u>directly on T cells</u> and halts their proliferation`.
**Anti 1794506376110** (“tem que colocar se cd28 é em qual celula”). ✓ receptor e ligante sempre com a célula de cada lado: `the T cell's own {{c1::CD28}} for B7 on the dendritic cell`.

## G6. Imagem: a metade da relação que a lacuna cobra, legível, coerente com o verso
**Anti 1792659602979.** ✗ figura de onde a secretina é feita (células S) num card cuja lacuna é o HCO₃⁻ do pâncreas → ✓ figura da secretina agindo no ducto. **Anti 1793986733089.** ✗ figura que contradiz o verso (plaquetas sobre endotélio íntegro × “Platelets ignore intact endothelium”) → ✓ Robbins 4-5B (adesão via vWF ao colágeno exposto). **Anti 1794420143627.** ✗ recorte de 500 px ampliado 3×, sem cabeçalho, com metatexto “Top/Bottom” → ✓ Robbins 7-21 em alta resolução com os cabeçalhos. **Anti 1790974689756.** ✗ colo verde sem peritônio num card de “secundariamente retroperitoneal” → ✓ Moore 5.24D com o mesocolo fundido. **Anti 1794688823157.** ✗ foto com 1 dos 3 mesos do organizador → ✓ atlas com os três rotulados. Tabela pedida (“colocar tabela de nomes”, 1794420112829) cumpre comando de imagem quando conferida a 390 px.

## G7. Verso: o porquê da resposta da lacuna, não do tema
**Anti 1794688544613.** ✗ verso que só recebe a composição que saiu da frente → ✓ `Fluid rises with breathing to the diaphragmatic lymphatics, so these cells meet whatever leaks from the gut`. **Anti 1794491889743.** ✗ danos gerais do choque num card cuja resposta é anúria → ✓ `Long ischemia kills <b>tubular cells</b>, which slough and plug the tubules, so urine stops`.

## G8. Organizador pedido em comentário: dividir quando um nome entrega o outro
Pedido de 1792572870740 (“troca esse IO por um organizador das meninges e espaços meningiais com tudo”): duas notas novas, membranas (dura, aracnoide, pia) e espaços (extradural, subdural; subaracnóideo, subpial), porque “subaracnóideo” entrega “aracnoide”. O IO antigo fica suspenso com etiqueta `NEBLI::retirado::comentario-20261120b`, não apagado.

---

# PARTE H — Rodada de comentários 25/11 (F-20261125-CLAUDE-01): regras gerais novas e modelos

366 pendências (298 + 68 marcadas durante a rodada), `arquivos-trabalho/comentarios-2026-11-25`. O ✓ é correção do executor, não aprovação; os Modelos abaixo são elogios de Davi.

## H1. Regras gerais que valem para todo deck daqui para a frente
- **Tradução só em anatomia e nomenclatura** (“TIRA TRADUÇÃO DE TODOS QUE NÃO ANATO E NOMENCLATURAS”): ver F5. Tabela de nomenclatura em duas versões, inglês e português (1794420112829, “bela tabela!!”).
- **Metatexto proibido** (1795119230459): ✗ `In the lecture's view, alcohol kills hepatocytes…` ✓ o fato direto. **Experimento → resultado** (1795119151604): ✗ `In the mouse-skin experiment, croton oil given before the hydrocarbon…` ✓ o princípio que ele provou (iniciação precede promoção).
- **Autoral pequeno de verdade** (77, 78, Fisio 12: “MT GRANDES”): frente + verso ≤ 45 palavras; nos decks 77 e 78, 97 de 123 autorais passavam (máximo 80). Corta rótulo de abertura, parênteses com exemplos, expansão repetida de sigla e terceira linha de verso; **mantém o elo do mecanismo** (76: “É BOM QUE ELES CONTINUEM APROFUNDADOS”).
- **Direto, para levar para a vida** (81: “fica me dando lógica abstrata inventada por IA”; “genérico” em 6 cards): ✗ `What decides between response and tolerance is not the antigen but the state of the {{c1::…}}` ✓ o fato da fonte com nomes reais (célula, molécula, sinal) e a lacuna no nome.
- **Juntar quando o todo é o objetivo** (1794790685914: “coloca todos juntos as 4 partes do assoalho do hipotálamo. não precisava de 2 cards, tira minha visão do todo”): família de partes de uma mesma estrutura = um card só com a lista inteira (até 3 lacunas por índice, mais = c2 na mesma nota).
- **Vai e volta = hide one guess one** (1794790684914): cada item tem seu índice; a palavra discriminante também vira lacuna (Modelo 1793784423639).
- **Hide all guess all** (1794688533343): um índice só para a lista que se decora junta (órgãos intraperitoneais). Quando Davi pedir explicitamente um único card com a lista inteira, use o mesmo índice em todas as lacunas. Em 1794790687989 e 1794790688039, c1 a c7 produziu sete cards e fragmentou a vista horizontal que ele queria recuperar de uma vez. A frente correta reúne as sete camadas de lateral para medial em c1.
- **IO do Kenhub com nome completo** (1792572870679, 1792696998307): o qualificador volta e fica visível na frente (`_____ do quarto ventrículo`), a lacuna é o núcleo; gerador `nebli/kenhub/io_contexto.py` e `overlays(..., contexto=)`. **Nervo craniano sempre com o número** (1792697327353: “NERVO VESTIBULOCOCLEAR (VIII)”). **Especificar sempre** (1794495633565: “qual núcleo da base? especificar sempre coisa assim”).
- **Manter conteúdo, mudar escrita** (1792166987790): quando Davi pede só escrita, o fato e a lacuna ficam; muda a estrutura da frase.

## H2. Modelos novos (elogios de 25/11)
**Modelo 1792332212625** (§T5, “exemplo de bom card!!!! isso sim é uma boa imagem”). `Os nervos abducente, facial e vestibulococlear (<u>VI, VII e VIII</u>) emergem, do medial para o lateral, do sulco {{c1::<b>bulbo-pontino</b>}}` → figura da face do tronco que mostra os três saindo do sulco.
**Modelo 1792343756253** (§T5, “boa imagem!”). `O <b>nervo hipoglosso</b> emerge do bulbo entre a <u>pirâmide</u> e a {{c1::oliva}}` → figura com pirâmide, oliva e radículas, não o trajeto periférico.
**Modelo 1792345641471** (§T5, “GOSTEI DESSE TIPO DE IMAGEM”). `A face <u>ventral</u> do <b>tálamo</b> é limitada pelo sulco {{c1::hipotalâmico}}` → figura que mostra só a relação cobrada.
**Modelo 1793986733089** (§T1, “BOA IMAGEM”). `Reflex <b>vasoconstriction</b> after vessel injury makes blood flow {{c1::turbulent}}, which pushes platelets from the center onto the exposed <b>matrix</b>`.
**Modelo 1793986751415** (§T5, “GOSTEI DO CARD E DO TAB”). `What is the effect of <b>estrogen</b> on <u>production</u> of <b>coagulation factors</b>? {{c1::Increased production}}`.
**Modelo 1794500221909** (§T6, “IMAGEM ÓTIMA!!!!!!”). `Which <u>second messenger</u> is released upon binding of <b>secretin</b> to its receptor? {{c1::cAMP}}` → figura da célula ductal com cAMP abrindo o CFTR.
**Modelo 1794322622946** (§T1, “ESTOU GOSTANDO DE COMO O NEGRITO TÁ FICANDO TEM QUE JÁ SAIR ASSIM DO PIPELINE”). `An <b>imperforate anus</b> can result when the {{c1::anal membrane}} <u>persists</u> or when the <b>urorectal septum</b> divides the cloaca abnormally.`
**Modelo 1794688536712** (§T5, “bom card como um todo!!!!!!!!!!!! boa ideia, bom cloze, comentário, imagem... tudo”). `Entre as lâminas do <b>mesocolo transverso</b> correm as artérias e veias {{c1::cólicas médias}}`.
**Modelo 1795111511021** (§T4, “NEGRITO BOM CARD”). Organizador por fluxo: `Blood converging on one <u>central vein</u>: {{c1::classic lobule}}`.
**Modelo 1794421452608** (§T4, “boa ideia de card!!!!”). `<b>Polígono de Willis</b>: <b>Une</b> os dois sistemas carotídeos: comunicante {{c1::anterior}}` → a pista é a função de cada artéria.
**Modelo 1794495625017** (§T4, “belo card!!!”). `Artéria <u>meníngea média</u>: {{c1::<b>epidural</b>}}` → pista curta sublinhada, espaço em negrito na lacuna.

## H3. Anti novos
**Anti 1794878263996** (experimento no lugar do princípio): ✗ `In 1908 a <b>bacteria-proof filtrate</b> of blood from leukaemic birds already transmitted the disease…` ✓ o princípio (um vírus pode transmitir leucemia).
**Anti 1794844465977** (raiz visível no organizador): ✗ `Keeping the infection alive: immune {{c1::evasion}}` ✓ pista que não contém a raiz.
**Anti 1792697136054** (Modelo alterado depois): ✗ versão com “;” ✓ restaurar o texto que Davi aprovou e só acrescentar negrito.
**Anti 1792328931894** (legenda do Kenhub como card): ✗ `é um sulco profundo que divide incompletamente a medula` ✓ o porquê (no fundo as metades seguem unidas pela {{comissura branca}}).

---

# PARTE I — Rodada de comentários 26/11 (aberta pelo Codex, fechada pelo Claude): famílias

`arquivos-trabalho/comentarios-2026-11-26-codex` (+ `claude/`). O ✓ é correção do executor, não aprovação de Davi.

## I1. Reescrita que perde o porquê (família “ficou pouco explicativo”)
Davi: “ESSES QUE ESTOU MARCANDO PARA ESCREVER FICARAM POUCO EXPLICATIVOS, É BOM QUE ELES CONTINUEM APROFUNDADOS E ME AJUDEM A ENTENDER O MECANISMO” (1795185227182). Ao cumprir um comando de escrita, a primeira proposta deixou a frase mais “correta” e tirou o elo causal.
**Anti 1795185226179.** ✗ `When Ras and Myc are expressed in the same tissue, tumors appear earlier than with either oncogene alone, illustrating {{c1::oncogene cooperation}}` (fato do gráfico, sem o porquê; verso “visible in the steep fall in tumor-free mice”, metatexto de figura) → ✓ `Ras alone pushes cells into <u>senescence</u> and Myc alone lacks a growth signal, so tumors appear far earlier when both act: {{c1::<b>oncogene cooperation</b>}}`. Modelo da família: HDAC 1791631347467 (a cadeia fica na frente).
Mesma família (rodada comentarios-2026-11-26-codex): 1794844466828 (NF-κB: “in liver tumor models … can protect” → mecanismo direto na hepatite crônica), 1795223752442 (PD-1/PD-L1: “restore effector function” sem dizer que só solta um freio de resposta já existente).
Indicação: comando de escrita muda a estrutura da frase, nunca tira o elo causal que já estava na frente; reescrita com “can/may” e “in models” é sinal de que o porquê saiu.

## I2. Experimento no lugar do princípio, de novo
**Anti 1795185229251.** ✗ `An activating mutation in {{c1::Ras}} from a human bladder tumor can transform mouse fibroblasts after DNA transfer` · verso `The recipient cells were mouse fibroblasts` (repete a frente) → ✓ `A single <u>point-mutated</u> proto-oncogene is enough to transform a cell, and the first human oncogene shown this way was {{c1::<b>Ras</b>}}` · verso com o experimento numa linha e o porquê (Ras preso em GTP). Mesma família de H3 (1794878263996).

## I3. Elogios novos
**Modelo 1794790684914** (§T4, Davi: “melhorei, aprende”). `<u>Inervação</u> do 1/3 <b>posterior da língua</b>: - {{c2::sensibilidade}}: {{c1::glossofaríngeo (IX)}} - {{c2::motricidade}}: {{c1::hipoglosso (XII)}}` → vai e volta: a função também é lacuna (c2), o nervo é c1.
Elogios confirmados de Modelos já listados: 1793986751415 (“GOSTEI DO CARD E DO TAB”), 1794495625017 (“belo card!!!!!!!!!”), 1794421452608 (“boa ideia de card!!!!”).

## I4. Famílias da rodada e onde cada card está (rodada comentarios-2026-11-26-codex)

**imagem** · Modelo 1790981521328 · Anti 1791023364492. Indicação: Imagem: abrir cada candidata e só aceitar a que mostra o alvo da lacuna, legível a 390 px.
Mesma família (rodada comentarios-2026-11-26-codex): 1784308068109, 1791023360920, 1791625423808, 1791625425478, 1791630906367, 1791630910843, 1792170504179, 1792330093160, 1792340185788, 1792347662168, 1792350103411, 1792588686964, 1792588686967, 1792588687093, 1792659587805, 1792659592302, 1792659600805, 1792695031916, 1792753634202, 1793875228027, 1793986733589, 1793986748414, 1794245992290, 1794420134078, 1794421452247, 1794491888167, 1794491888736, 1794491889244, 1794491889492, 1794491889743, 1794491900919, 1794508491884, 1794520560593, 1794688532663, 1794688544613, 1794688547763, 1794790684864, 1794790684914, 1794791911225, 1794791911427, 1794791911606, 1794791912794, 1794844464646, 1794850942873, 1795111511372, 1795119156028, 1795119232505, 1795185236953, 1795185241131, 1795185243627, 1795205209976, 1795205212979, 1795205216876, 1795223740291, 1795223751841, 1795688937759, 1795688938011, 1795688939381, 1795688939886, 1795688941758, 1795688944885

**escrita** · Modelo 1791631347467 · Anti 1795185226179. Indicação: Comando de escrita muda a estrutura da frase, nunca tira o elo causal que já estava na frente.
Mesma família (rodada comentarios-2026-11-26-codex): 1790980915172, 1792347669041, 1792347676817, 1792447781790, 1792447783666, 1792697322628, 1792697326126, 1794420125627, 1794421452478, 1794421452608, 1794500225484, 1794534418256, 1794561712460, 1794688531431, 1794688539811, 1794688545113, 1794688986933, 1794790687989, 1794790688039, 1794790688713, 1794791913690, 1794828454272, 1794830719216, 1794844464398, 1794844466828, 1794850943318, 1795119228854, 1795119229353, 1795185225930, 1795185226179, 1795185227182, 1795185228252, 1795185229251, 1795185230325, 1795185231278, 1795185231599, 1795185235706, 1795185236202, 1795185238280, 1795185241703, 1795185242303, 1795185242805, 1795185243304, 1795205204777, 1795223736564, 1795223743893, 1795223747894, 1795655512361, 1795688931881, 1795688932633, 1795688933249, 1795688939634, 1795688941510

**comentario** · Modelo 1791625434983 · Anti 1791628676074. Indicação: Comentário responde o porquê da resposta da lacuna em 1 a 3 linhas, sem repetir a frente.
Mesma família (rodada comentarios-2026-11-26-codex): 1790981523773, 1791625431007, 1791983683760, 1792350101581, 1792697132305, 1792697328803, 1793986751415, 1793986756890, 1794420112829, 1794420139578, 1794421451974, 1794422069981, 1794495625017, 1794500226533, 1794790684614, 1794790685863, 1794828458427, 1795111511722, 1795223742940, 1795688932384, 1795688942008

**negrito** · Modelo 1793784423639 · Anti 1792756972610. Indicação: Negrito na resposta dentro do cloze e pista sublinhada fora dela.
Mesma família (rodada comentarios-2026-11-26-codex): 1791014714399, 1792329948440, 1792347662469, 1792588686981, 1792659607326, 1792695035712, 1792696997757, 1794421452178, 1794491899516, 1794495633565, 1794499368835, 1795119151604, 1795119231504, 1795119237606, 1795223741879, 1795223752442, 1795688931635, 1795688940382

**organizador** · Modelo 1793875228525 · Anti 1792175889534. Indicação: Lista que se decora junta vai num organizador só, com um índice para todas as lacunas.
Mesma família (rodada comentarios-2026-11-26-codex): 1795655492262, 1795655492562

---

# PARTE J — Rodada de comentários 27/11 (Claude): famílias e edições de Davi

`arquivos-trabalho/comentarios-2026-11-27` (105 pendências; diagnóstico em `familias.json`). O ✓ é correção do executor, salvo onde diz edição de Davi.

## J1. Edições de Davi (“MUDEI UNS CARDS, APRENDE”, 1795688945810) — Modelos novos
**Modelo 1795688945810** (§T5, edição de Davi). Antes: `Above the <b>pectinate line</b>, <u>visceral sensation</u> detects {{c1::<b>distension</b>}}. Below it, pudendal fibers carry pain, touch and temperature.` Depois, por ele: só a primeira frase → **uma informação por card**; a segunda frase sai (ou vira outro card).
**Modelo 1795688943633** (§T2, edição de Davi). `The {{c2::inferior hypogastric}} plexus receives {{c3::sympathetic}} fibers from the hypogastric nerves and parasympathetic fibers from S2–S4 through the {{c1::pelvic splanchnic}} nerves` → **várias lacunas no mesmo fato** (o plexo, o sistema e o nervo), cada uma com seu índice.
**Modelo 1795688938258** (§T4, edição de Davi). `{{c2::Sympathetic}} ganglia by gut segment / Stomach and duodenum: {{c1::celiac}} / …` → **o sistema também é lacuna** (c2), como no vai e volta (Modelo 1794790684914).
Indicação: uma informação por card; dentro dela, mais lacunas; o eixo do organizador (sistema, estrutura) também se cobra.

## J2. Deck de anatomia sempre em português (família anato-portugues)
Davi: “deck anato tem que vir sempre em português” (1795688937510); “port” (1795688943010).
**Anti 1795688937510.** ✗ caixa do Kenhub `Right recurrent laryngeal nerve` e frentes `The anterior vagal trunk sends branches…` no deck de inervação do digestório (a rodada de 26/11 leu “colocar deck para ser todo inglês” como ordem de traduzir) → ✓ caixa com o Nome PT e frente `Pelo <u>omento menor</u>, o <b>tronco vagal anterior</b> manda o ramo {{c1::<b>hepático</b>}} ao fígado e às vias biliares`; verso continua em inglês. Modelo da família: 1794688536712.
Mesma família (rodada comentarios-2026-11-27): 1795688943010.
Indicação: Anatomia é sempre frente em português e verso em inglês, declarado ou não no plano (trava `lint_cards.idioma_problemas`, gate 7).

## J3. Faltou o card que a prova pede (família conteudo-faltando)
Davi: “nesse deck faltou card que menciona a inervação simpática e parassimpática dos órgãos não ficou claro para mim o quê inerva o quê” (1795688936884); “tem que ter comparando simpático x parassimpático pra essas estruturas” (1795688938258); “falta um card com visão geral da inervação do tgi” (1795688941510); “card que cobra que eu saiba nomear a ordem” (1792447803187); “cards de inervação tem mts genéricos a prova me cobra saber […] o que inerva cada coisa” (1792697328203); “faltou card com o básico dessas coisas, tipo simpático x parassimpático” (1794791912794); “faltam cards para vias? […] sinto falta de organização nisso” (1792588686967); “FAZER MAIS ORGANIZADOR SOBRE O POLÍGONO DE WILLIS” (1794421452608).
**Anti 1795688936884.** ✗ cada nervo do digestório num card solto, nenhum que deixe escrever “descreva a inervação do estômago” (P2-8a) → ✓ um organizador por órgão: `Inervação do <b>estômago</b>: <u>Simpática</u>: nervo esplâncnico {{c1::<b>maior</b>}} → gânglio {{c1::<b>celíaco</b>}} / <u>Parassimpática</u>: troncos {{c2::<b>vagais</b>}} anterior e posterior`, mais a visão geral e a ordem dos gânglios pré-vertebrais. Modelo da família: 1794790684914.
Mesma família (rodada comentarios-2026-11-27): 1792447803187, 1792588686967, 1792697328203, 1794421452608, 1794791912794, 1795688938258.
Indicação: questão de prova que pede “descreva a inervação de X” vira um organizador por órgão com simpático e parassimpático lado a lado; pedido de visão geral vira organizador do caminho inteiro.

## J4. Uma informação por card; mais lacunas (família uma-info-mais-clozes)
Davi: “isso tinha que ter mais cards, tá passando do limite de uma info por card” (1795688939886); “coloca mais clozes” (1795688932384).
**Anti 1795688939886.** ✗ `The celiac plexus receives sympathetic fibers from the greater and lesser splanchnic nerves. Its main parasympathetic input is the celiac branch of the {{c1::posterior}} vagal trunk.` → ✓ `O <b>plexo celíaco</b> recebe o <u>parassimpático</u> pelo ramo celíaco do tronco vagal {{c1::<b>posterior</b>}}` + card novo para as fibras vagais que o atravessam sem sinapse. Modelo: 1795688945810 (J1).
Mesma família (rodada comentarios-2026-11-27): 1795688932384.

**Conferência factual de 01/12:** o Modelo 1794790684914 foi elogiado pela estrutura de vai e volta; IX leva sensibilidade **e gustação** do terço posterior, enquanto XII é motor para a língua, exceto palatoglosso (X). O título do organizador deve separar território sensitivo de musculatura, sem sugerir que XII só inerva o terço posterior. Fonte e campos revistos na rodada `comentarios-2026-12-01/textos/propostas.json`.

## J5. Vai e volta nos organizadores de pares (família vai-e-volta)
Davi: “VAI E VOLTA” (1792347669041, 1794225832822).
**Anti 1794225832822.** ✗ `<b>Reto lateral</b>: nervo {{c1::abducente}}` (só um sentido) → ✓ `{{c2::<b>Reto lateral</b>}}: nervo {{c1::<b>abducente (VI)</b>}}`. Modelo: 1794790684914.
Mesma família (rodada comentarios-2026-11-27): 1792347669041.

## J6. Escrita: duas frases na frente viram uma relação (família escrita)
Davi: “não fica claro o que quer explicar. isso é um bom card, mas mal escrito. conecta checkpoint, ponto e proteína de cada (tem que ter o que checa em cada ponto)” (1794420135379); “mais cloes por vez e sem entregar resposta no card” (1792697326126).
**Anti 1792697326126.** ✗ `V1 e V2 são {{c1::sensitivos}} e V3 é {{c2::misto}}, pois leva também a raiz motora da {{c3::mastigação}}` (a oração final entrega “misto”) → ✓ organizador `{{c1::Oftálmico}} (V1): {{c2::sensitivo}} / {{c1::Maxilar}} (V2): {{c2::sensitivo}} / {{c3::Mandibular}} (V3): {{c2::misto}}`, a raiz motora no verso. Modelo da família: 1791631347467.
Mesma família (rodada comentarios-2026-11-27): 1791631346967, 1792348880739, 1792439182903, 1792447781790, 1794420135379, 1794506375794, 1794791913690, 1795223748390, 1795688938011, 1795688939011, 1795688940382, 1795688941252, 1795688941510.

## J7. Verso que responde a pergunta do card (família comentario)
**Anti 1791744820056.** ✗ verso `The capsule is made of glucuronoxylomannan` (nome solto) → ✓ `The capsule polysaccharide, glucuronoxylomannan, is shed into tissue and blood and dampens macrophages and dendritic cells<br>Less antigen presentation means a weak Th1 response, so the yeast is not cleared`. Modelo: 1791625434983.
Mesma família (rodada comentarios-2026-11-27): 1790999832528, 1791625435783, 1793986746609, 1795119232254, 1795185243304, 1795688932136, 1795688932882, 1795688940635, 1795688943633; e, pela varredura, 40 notas da UC07 com verso vazio.

## J8. Destaques no deck inteiro (família destaques, comando r)
**Anti 1792347662168.** ✗ `O <b>estriado <u>dorsal</u> (neoestriado)</b> é formado pelo núcleo caudado e pelo {{c1::putâmen}}` → ✓ `O <u>estriado dorsal</u> (neoestriado) une o núcleo caudado e o {{c1::<b>putâmen</b>}}…`. Modelo: 1793784423639.
Mesma família (rodada comentarios-2026-11-27): 1792350086885, 1792713395706, 1793986737639, 1794495622445, 1794791911427, 1794844462323, 1795185238280, 1795205203573, 1795688939381; e, pelo comando r, 1.180 notas dos 12 decks de origem com a resposta em negrito dentro do cloze.

## J9. Kenhub: caixa e seta fora da anatomia; figura grande no zoom de Davi
Davi: “ficou em cima da imagem o balão azul” (1792697327353); “seta e caixa na frente” (1795688935883); “TIRA SETA” (1792447795512); “ERRADA A SETA” (1792440398245, três vezes); “AUMENTAR IMAGEM NESSES CASOS, AINDA TÁ PEQUENA. NO GERAL USO AUMENTO EM 60% NO ANKI, SAIBA DISSO PARA AJUSTAR TAMANHO DE IMAGEM E TEXTO SEMPRE / COLOCA GATE PARA ISSO” (1794746565229).
**Anti 1792697327353.** ✗ caixa azul do nervo VIII sobre o encéfalo → ✓ caixa em área livre ou numa faixa de margem, seta fina que para na borda da estrutura. **Anti 1794746565229.** ✗ figura quadrada com metade de margem branca e CSS calibrado a 100% → ✓ margem recortada e CSS conferido simulando o zoom de 60% (`nebli.kenhub.tamanho`; correção explícita de Davi em 28/11). Modelos: 1792332212625 (figura), 1790981521328 (tamanho).
Mesma família (rodada comentarios-2026-11-27): 1792244824618, 1792697132305, 1794688545113, 1795688942008, 1795688936133, 1795688935008, 1794688539811; tamanho: 1790981523773, 1792713399954, 1792713406304, 1794421451974, 1795688935635, 1795688940883, 1795688942258.

## J10. Imagem: procurar no AnKing antes de declarar “sem figura”
Davi: “tem uma imagem top do anking que cobre isso” (1794500221660). Os cards remarcados com `q` depois de “sem_figura” em 26/11 tinham sido procurados só em livro e Kenhub. Indicação: procurar primeiro no AnKing da coleção pelo significado do card (Pathoma, B&B, First Aid), depois livro e Kenhub. Modelo: 1790981521328 · Anti 1791023364492.

## J11. Indicações e cards por família (literal de `familias.json`, rodada comentarios-2026-11-27)
**imagem** · Modelo 1790981521328 · Anti 1791023364492. Indicação: Imagem: procurar primeiro no AnKing da coleção pelo significado do card, depois livro e Kenhub; abrir cada candidata e só aceitar a que mostra o alvo.
Mesma família (rodada comentarios-2026-11-27): 1791630906367, 1791630910843, 1792170504179, 1792350103411, 1792695031916, 1792753634202, 1794245992290, 1794420124327, 1794420125627, 1794491888167, 1794491888736, 1794491889244, 1794491889492, 1794491897343, 1794500221660, 1794500227284, 1794508491884, 1794534418256, 1794561712460, 1794790684238, 1794844464646, 1794844466828, 1795119156028, 1795119229353, 1795119231504, 1795119232505, 1795185229251, 1795185231278, 1795185241131, 1795205209976, 1795205212979, 1795205216876, 1795223740291, 1795223751841, 1795688939634
**corte-horizontal-um-card** · Modelo 1792065031181 · Anti 1794790687989. Indicação: Nota retirada por ter sido substituída perde também as tags de comando ao ser retirada.
Mesma família (rodada comentarios-2026-11-27): 1794790687989, 1794790688039, 1795655512361
**escrita** · Modelo 1791631347467 · Anti 1795185226179. Indicação: Comando de escrita: uma relação por frente, contexto → mecanismo → nome na lacuna; duas frases na frente viram dois cards.
Mesma família (rodada comentarios-2026-11-27): 1791631346967, 1792348880739, 1792439182903, 1792447781790, 1792697326126, 1794420135379, 1794506375794, 1794791913690, 1795223748390, 1795688938011, 1795688939011, 1795688940382, 1795688941252, 1795688941510
**comentario** · Modelo 1791625434983 · Anti 1791628676074. Indicação: Comando de comentário só se cumpre quando o verso responde por que a resposta é aquela, em 1 a 3 linhas.
Mesma família (rodada comentarios-2026-11-27): 1790999832528, 1791625435783, 1791744820056, 1793986746609, 1795119232254, 1795185243304, 1795688932136, 1795688932882, 1795688940635, 1795688943633
**vai-e-volta** · Modelo 1794790684914 · Anti 1794225832822. Indicação: Organizador de pares estrutura → nervo/função: a estrutura vira c2 e o par c1.
Mesma família (rodada comentarios-2026-11-27): 1792347669041, 1794225832822
**destaques** · Modelo 1793784423639 · Anti 1792756972610. Indicação: Resposta em negrito dentro do cloze; pista sublinhada; negrito fora só no qualificador que discrimina.
Mesma família (rodada comentarios-2026-11-27): 1792347662168, 1792350086885, 1792713395706, 1793986737639, 1794495622445, 1794791911427, 1794844462323, 1795185238280, 1795205203573, 1795688939381
**conteudo-faltando** · Modelo 1794790684914 · Anti 1792624477502. Indicação: Questão de prova que pede ‘descreva a inervação de X’ vira um organizador por órgão com simpático e parassimpático lado a lado.
Mesma família (rodada comentarios-2026-11-27): 1792447803187, 1792588686967, 1792697328203, 1794421452608, 1794791912794, 1795688936884, 1795688938258
**uma-info-mais-clozes** · Modelo 1793199677933 · Anti 1792786396137. Indicação: Uma informação por card; várias palavras-chave do mesmo fato podem ser lacunas (c1, c2).
Mesma família (rodada comentarios-2026-11-27): 1795688932384, 1795688939886
**anato-portugues** · Modelo 1794688536712 · Anti 1795688937510. Indicação: Anatomia é sempre frente em português e verso em inglês, declarado ou não no plano.
Mesma família (rodada comentarios-2026-11-27): 1795688937510, 1795688943010
**kenhub-caixa-seta** · Modelo 1792332212625 · Anti 1792696996782. Indicação: Caixa azul nunca sobre a anatomia (faixa de margem se preciso); seta fina que para na borda da estrutura.
Mesma família (rodada comentarios-2026-11-27): 1792244824618, 1792440398245, 1792447795512, 1792697132305, 1792697327353, 1794688545113, 1795688935883, 1795688942008, 1795688936133, 1795688935008, 1794688539811
**tamanho-imagem** · Modelo 1790981521328 · Anti 1793199677071. Indicação: Conferir tamanho de figura simulando o zoom de 60% e recortar a margem branca.
Mesma família (rodada comentarios-2026-11-27): 1790981523773, 1792713399954, 1792713406304, 1794421451974, 1794746565229, 1795688935635, 1795688940883, 1795688942258
**elogio-edicao-davi** · Modelo 1790972069911 · Anti 1792786396137. Indicação: Uma informação por card; o sistema (simpático/parassimpático) também vira lacuna.
Mesma família (rodada comentarios-2026-11-27): 1795688945810
Mesma família imagem, chegou durante a rodada (comentarios-2026-11-27): 1795688931881
Mesma família tamanho-imagem, chegou no fim da rodada (comentarios-2026-11-27): 1794688530885 — “imagens várias ficaram com tamanho em desacordo / lembra que uso 60% de aumento”
Chegaram no fim da rodada (comentarios-2026-11-27): imagem 1791022173950 (“coloca mais uma imagem dessas veias num desenho de anatomia vascular”), 1794688535188; comentario 1792697327853
Escrita, reincidência no fim da rodada (comentarios-2026-11-27): 1795223752442 (“mal escrito!!!!! NÃO CONSIGO COMPREENDER!!”) → a condição e o porquê na frente: anti-PD-1 só funciona se os T já {{c1::recognize}} o tumor, porque remove um freio


# PARTE K — Rodada 01/12: preservar o acerto e corrigir a dimensão remarcada

O pedido foi “corrige os comentários do anki com qualidade usando a skill pra isso, grava pra não ter mais esses problemas e aplica no final, porque estarei usando o anki”. Propostas e readback em `arquivos-trabalho/comentarios-2026-12-01`.

## K1. Elogio localizado não dispensa a correção pedida na mesma fala
**Modelo 1794500223206**, elogio à relação causal: “TOPPP SÓ ESPECIFICA QUE É NO PÂNCRAS”. A cadeia bicarbonato → lúmen negativo → Na⁺ paracelular deve permanecer; acrescentar `In pancreatic ducts` resolve o contexto ausente. Não reescrever a relação elogiada só para mostrar serviço.
**Anti 1792753633641**, “genérico, faltou pq on comentário”: ✗ Sabin sem explicar por que é atenuada → ✓ mutações reduzem a tradução em tecido nervoso e a neurovirulência; reversão rara explica por que não cabe afirmar que nunca atinge o sistema nervoso. Modelo estrutural HDAC 1791631347467: a intervenção tem efeito concreto.
Indicação: Comentário responde o mecanismo da resposta específica; elogio preserva o atributo aprovado e não apaga a ressalva da mesma fala.

## K2. Um Modelo pode ensinar formato sem ser fonte da anatomia
**Anti 1794790684914**, “garante que esses cards de inervação da língua tão certos / FAZ IGUAL FIZ NO OUTRO”: ✗ `Inervação do 1/3 posterior` seguido de sensibilidade IX e motricidade XII sem delimitar os eixos → ✓ título `Inervação da língua`, linha sensitiva do terço posterior (IX) e linha motora dos músculos (XII), com exceção palatoglosso/X no verso. Modelo de formato: 1793784423639 (vai e volta); a verdade de cada relação é conferida na fonte.
Indicação: Separar território sensitivo de controle motor no título e nas linhas; elogio de formato não certifica conteúdo factual.

## K3. Preservar os índices com histórico ao separar o que aparece junto
**Anti 1794828454272**, “tinha que ter 2 cards”: duas relações na frente continuam interferindo mesmo quando há c1 e c2. Separar a apresentação de cada irmão preservando os índices; não remover índice já estudado para fabricar duas notas sem histórico. Conferir as duas frentes e versos renderizados antes de aplicar.
Indicação: Separação de frente exige teste de cada irmão; preservar todos os índices estudados e verificar que nenhum ficou vazio.

## K4. Famílias e indicações da rodada

**imagem** · Modelo 1790981521328 · Anti 1791023364492. O Modelo mostra a relação que a lacuna pede; os pedidos desta rodada incluem figura só do tema, painel amplo, alvo fora da seta e caixa com tamanho diferente entre os lados.
✗/✓ da família: Figura de corpo inteiro com seta fora do alvo → painel focal real com a estrutura e ponta conferidas.
Indicação: Figura deve mostrar a relação cobrada; abrir o painel e conferir ponta, rótulo e legibilidade antes de encerrar imagem.
Mesma família (rodada comentarios-2026-12-01): 1790979869860, 1791000310976, 1791023296792, 1791052036733, 1791625430082, 1791630907168, 1792173500395, 1792347662168, 1792439189978, 1792447781790, 1792659587226, 1792695019915, 1793199677933, 1793301694595, 1793784428840, 1793986756527, 1794322623244, 1794500224732, 1794500225484, 1794790684864, 1794790684914, 1794791913690, 1795185243304, 1795205209976, 1795223740914, 1795223743893, 1795688931881, 1795688932384, 1795688939011, 1795688939381, 1795688941252, 1795688941510, 1795859796240, 1795859796780, 1795859798230, 1795859799569

**destaques** · Modelo 1793784423639 · Anti 1794491889492. O Modelo negrita a resposta e a palavra que discrimina; nos cards antigos a resposta ficava sem destaque e o tema repetido no deck recebia a ênfase.
✗/✓ da família: <b>lower esophagus</b> … {{c1::azygos}} → <u>lower esophagus</u> … {{c1::<b>azygos</b>}}.
Indicação: Resposta em negrito dentro do cloze; pista sublinhada; avaliar o deck de origem inteiro sem negritar o tema por rotina.
Mesma família (rodada comentarios-2026-12-01): 1790981518578, 1792083501161, 1792350080385, 1792350086885, 1792695021541, 1792697327853, 1793984247575, 1794245991991, 1794499361707, 1794500223206, 1794520560246, 1794828443149, 1795119237606, 1795185236202, 1795688936636, 1795688940382, 1795859798781, 1795859800080

**verso** · Modelo 1791625434983 · Anti 1791628676074. O Modelo usa uma linha para a consequência de CTLA4 retirar B7; os versos marcados repetiam nomes ou não respondiam à dúvida causal específica da lacuna.
✗/✓ da família: Verso só repete os nomes de mediadores → PGI2 inibe agregação; PGE2 explica dor/febre e efeito dependente de receptor.
Indicação: Comentário responde o mecanismo da resposta específica; elogio preserva o atributo aprovado e não apaga a ressalva da mesma fala.
Mesma família (rodada comentarios-2026-12-01): 1792330092785, 1794791911225, 1795185231278, 1795185234278

**escrita** · Modelo 1791631347467 · Anti 1795185226179. O Modelo carrega a cadeia causal na frente; as notas remarcadas tinham alvo lateral, frases independentes juntas ou um contexto ausente que tornava o mecanismo difícil de situar.
✗/✓ da família: Duas relações visíveis em c1 e c2 → dois blocos exibidos de acordo com o irmão, preservando índices e histórico.
Indicação: Separação de frente exige teste de cada irmão; preservar todos os índices estudados e verificar que nenhum ficou vazio.
Mesma família (rodada comentarios-2026-12-01): 1792244862143, 1792258825530, 1792572870643, 1792697326126, 1792713392031, 1792753633641, 1792753635966, 1793986738340, 1794323273817, 1794420125627, 1794491892634, 1794688546189, 1794688986933, 1794791911427, 1794828454272, 1795688936133, 1795688940883, 1795688943633

**elogio** · Modelo 1794491899516 · Anti 1795185226179. Davi confirmou a versão com gatilhos concretos depois de rejeitar a escrita anterior; o elogio atual serve de Modelo e a nota permanece preservada.
✗/✓ da família: AGORA FICOU TOP no organizador CIVD → preservar os campos e registrar como Modelo; não reescrever por rotina.
Indicação: Elogio preserva a versão aprovada; crítica na mesma fala continua sendo pedido e recebe correção na dimensão específica.
Mesma família (rodada comentarios-2026-12-01): 1791000307177, 1794491899516

Entraram antes do fechamento (rodada comentarios-2026-12-01): 1794790684564, 1794323273167, 1792348880739, 1791629592997, 1794421452180, 1795088287971. As indicações das mesmas famílias acima se aplicam.

# PARTE L — Rodada 01/12b: busca visual pela relação e revisão factual

O pedido de Davi foi “variedade e qualidade conforme o que já indiquei”. O ✓ abaixo é correção do executor, não aprovação de Davi.

## L1. imagem

**Anti 1794790688963**, família guiada pelo Modelo 1790981521328. ✗ `Figura genérica da carótida em cada ramo` → ✓ `Painel do trajeto cervical/intracraniano, vista da órbita e mapa de ramos conforme cada objetivo`. O Modelo mostra o ramo cobrado; a figura só do tema não mostra a relação e se repete.
Indicação: Procurar figuras pela relação cobrada, comparar vistas e fontes, conferir alvo e legibilidade no painel final.
Mesma família (rodada comentarios-2026-12-01b): 1792350078186, 1792350080085, 1792350080685, 1792350081434, 1792350084809, 1792350090059, 1792350090361, 1792351061107, 1792351067555, 1792351073506, 1792351102084, 1792588687092, 1792588687095, 1792696998605, 1794421452409, 1794421452477, 1794421452605, 1794500219980, 1794790688963, 1794790689014, 1794790689063, 1794791914140, 1795119232254, 1795688939634, 1795859801605, 1795859802155.

## L2. escrita

**Anti 1792351102383**, família guiada pelo Modelo 1791631347467. ✗ `confluência dos {{seios}}` → ✓ `junção da foice com a tenda + recebe magna → {{reto}}`. O Modelo deixa o mecanismo visível e cobra um nome curto; as frentes antigas enumeram detalhes e escondem palavra genérica.
Indicação: Uma relação por frente, pista concreta que distingue o nome, sem palavra genérica nem resposta entregue.
Mesma família (rodada comentarios-2026-12-01b): 1792244861794, 1792258845028, 1792350085110, 1792351060806, 1792351102383, 1792588686981, 1795185236202, 1795223743893, 1795223751841, 1795688932882, 1795859796240, 1795859799569.

## L3. verso

**Anti 1792350077936**, família guiada pelo Modelo 1791625434983. ✗ `the professor gives to the ACA` → ✓ `continuidade da face medial ao bordo superior e contraste com o território lateral MCA`. O Modelo responde uma consequência específica; o verso antigo repete o tema ou fala de uma relação lateral.
Indicação: O verso explica a resposta específica por mecanismo, trajeto ou contraste, em poucas linhas e sem metatexto.
Mesma família (rodada comentarios-2026-12-01b): 1791716419826, 1792350076210, 1792350077936, 1792350092885, 1792351103935, 1794500231434, 1795185240876.

## L4. destaques

**Anti 1794421451630**, família guiada pelo Modelo 1793784423639. ✗ `{{c1::neuro-hipófise}} sem resposta negrita` → ✓ `{{c1::<b>neuro-hipófise</b>}} e pista sublinhada`. O Modelo negrita respostas e discrimina o eixo; o card antigo destaca o tema repetido e deixa a lacuna apagada.
Indicação: Resposta em negrito e pista sublinhada; conferir a função de cada destaque na frente e no verso.
Mesma família (rodada comentarios-2026-12-01b): 1792350098885, 1793875233025, 1794421451630, 1794844466828, 1795205203573.

## L5. conteudo

**Anti 1795119230459**, família guiada pelo Modelo 1791631347467. ✗ `álcool favorece cirrose, not DNA damage` → ✓ `lesão crônica e regeneração; acetaldeído e radicais também podem lesar DNA`. O Modelo ensina cadeia precisa; as pendências laterais trazem absolutos ou mecanismos não sustentados.
Indicação: Conferir o mecanismo na fonte e qualificar limites, gravidade e variação antes de transformar a regra em card.
Mesma família (rodada comentarios-2026-12-01b): 1793875226975, 1792659590077, 1792328922845, 1793784422216, 1795119230459, 1793986741489, 1791630906793, 1792347676516, 1791630906918, 1793986741988, 1794313586307, 1795205208302, 1795859797580.

Novas marcações recebidas antes do fechamento (rodada comentarios-2026-12-01b):
Mesma família imagem: 1793199674583, 1793199678680, 1795087764249, 1795088284168. Mantêm a indicação da famíliaL vigente acima.
Mesma família escrita: 1793199689555, 1793199678183, 1795088285236, 1795111512474, 1793199687232, 1795088284842, 1793199679508. Mantêm a indicação da famíliaL vigente acima.

**Anti1793199689555**, Davi: “EXPLICA A RELAÇÃO DISSO COM A SAÍDA DOS VÍRUS DA CÉLULA”. ✗ Apenas associar sincício a vírus envelopado → ✓ distinguir proteína de fusão exposta na membrana, brotamento que adquire envelope e propagação célula a célula sem vírion extracelular. Modelo estruturalHDAC1791631347467, cadeia curta com alvoespecífico.

Mesma família escrita, entraram antes do fechamento (rodada comentarios-2026-12-01b): 1793199674583, 1793199678680, 1793199689555, 1793199678183, 1795088285236, 1795111512474, 1795087764249, 1795088284168, 1793199687232, 1795088284842, 1793199679508.
✗ Anticorpos que bloqueiam hemácias confundidos com hemaglutinação direta → ✓ manter notas próprias para formação da rede (1795088284842) e botão após bloqueio (1793199678680). O elogio “bom card, mas mal escrito, boa ideia” aprova a ideia e mantém o pedido de simplificação; não equivale a aprovação dos campos novos.

## Organizador de conjuntos anatômicos e duplicata por alvo (03/12)

Davi, 1792347669041: “transforma isso num card organizador com lentiforme, putâmen, globo pálido, corpo estriado e o núcleo caudado quero entender as relações de conjunto”. **Anti 1792347669041.** Apenas dizer que o lentiforme reúne duas partes não explicita a relação entre os dois conjuntos. Usar o **Modelo 1792713404156** (§T2): os componentes induzem o nome da união. Para esse pedido, duas linhas recuperam núcleo lentiforme e corpo estriado macroscópico. Uma terceira distingue o uso funcional de estriado dorsal.

Davi, 1792351070557: “ficou com card duplicado disso, mas esse tá melhor exclui o outro e aprende a identificar esse tipo de confusão”. **Anti 1792351101732.** Sinais de duplicata: as duas frentes apresentam seio sagital inferior + veia cerebral magna e escondem a mesma resposta, seio reto. Comparar os irmãos com a lacuna tapada antes de decidir se um card separado amplia a cobertura. Preservar o card preferido e o histórico da retirada.

## Famílias da rodada 03/12

**imagem** · Modelo 1790981521328 · Anti 1791023364492. Indicação: Conferir alvo, contexto e legibilidade no recorte final a 390 px.

Mesma família (rodada comentarios-2026-12-03): 1791625427358, 1792350085110, 1792350086885, 1792350090059, 1792351102084, 1794245992290, 1794420133581, 1794420134078, 1794499365533, 1794508483284, 1794791914140, 1794844472298, 1795087764249, 1795088285236, 1795111512474, 1795205212979, 1795688942508, 1794420134577.

**escrita** · Modelo 1791631347467 · Anti 1795185226179. Indicação: Tapar a lacuna e verificar a pista contra uma resposta alternativa plausível.

Mesma família (rodada comentarios-2026-12-03): 1792350080085, 1792350084510, 1792351103935, 1792588687092, 1793199677681, 1793199678680, 1793199687232, 1795088284842, 1795223739795, 1795223743893, 1795688932882, 1795688937759, 1795859799569.

**comentario** · Modelo 1791625434983 · Anti 1791628676074. Indicação: Acrescentar consequência, relação ou contraste que esclarece a própria resposta.

Mesma família (rodada comentarios-2026-12-03): 1792351073506, 1792447783666, 1792695018715, 1792695054492, 1792697321676, 1793199689555, 1793986749439, 1794420130030, 1794421452247, 1794491899516, 1794790688963, 1794790689014, 1795688936636, 1795688943883, 1795859801605, 1795859802155, 1794421452477, 1794420131528.

**destaques** · Modelo 1793784423639 · Anti 1794491889492. Indicação: Negritar a resposta dentro da lacuna e destacar a pista específica na frente.

Mesma família (rodada comentarios-2026-12-03): 1784308065055, 1791023270891, 1792329764218, 1792344606620, 1792350076210, 1792350092885, 1792350098885, 1792351067555, 1792351101732, 1792439182903, 1792697327853, 1793199677332, 1793199678931, 1793786654079, 1794245993191, 1794421452474, 1794421452604, 1794421452605, 1794491894709, 1794500222959, 1794790689063, 1794828454272, 1794828458427, 1794828458677, 1794844464646, 1794958771922, 1795087764570, 1795119151604, 1795688934258, 1795688941510, 1795859800080, 1792347662168.

**organizador** · Modelo 1792713404156 · Anti 1792347669041. Indicação: Usar componentes de cada conjunto e explicitar a convenção anatômica usada.

Mesma família (rodada comentarios-2026-12-03): 1792347669041, 1795859796240.

**duplicata** · Modelo 1792713404156 · Anti 1792351101732. Indicação: Comparar cada irmão pela relação de recuperação antes de manter uma nota referencial extra.

Mesma família (rodada comentarios-2026-12-03): 1792351070557.

## Famílias da segunda rodada de 03/12

**escrita** · Modelo 1791631347467 · Anti 1795185226179. Indicação: Tapar a lacuna e verificar a pista contra uma resposta alternativa plausível.
Mesma família (rodada comentarios-2026-12-03b): 1792081480814, 1792258845028, 1792351102383, 1793199678680, 1794420135379, 1794520562545, 1795115396774, 1795115396783, 1795115396785, 1795115396787, 1795115396793, 1795115396802, 1795667017094, 1795724924879, 1795724925127, 1795724926251, 1795724926504, 1795724927452, 1795724929179, 1795724935529, 1795724937729, 1795724938231, 1795724941903.
**comentario** · Modelo 1791625434983 · Anti 1791628676074. Indicação: Acrescentar consequência, relação ou contraste que esclarece a própria resposta.
Mesma família (rodada comentarios-2026-12-03b): 1791716413152, 1792242114021, 1792347673970, 1793986740990, 1793986743767, 1793986755614, 1794420125378, 1795115396782, 1795115396794, 1795667017971, 1795724927804, 1795724928927, 1795724932605, 1795724932854, 1795724933104, 1795724933705, 1795724934327, 1795746080766.
**imagem** · Modelo 1790981521328 · Anti 1791023364492. Indicação: Conferir alvo, contexto e legibilidade no recorte final a 390 px.
Mesma família (rodada comentarios-2026-12-03b): 1791667097913, 1792350090059, 1792695053893, 1792697136205, 1793875228027, 1793986733939, 1793986740314, 1793986745590, 1793986756527, 1794790684238, 1794791912794, 1794791914140, 1795688931881, 1795688932882, 1795688939634, 1795724931354, 1795724936877.
**destaques** · Modelo 1793784423639 · Anti 1794491889492. Indicação: Negritar a resposta dentro da lacuna e destacar a pista específica na frente.
Mesma família (rodada comentarios-2026-12-03b): 1792350092885, 1792588686981, 1793986753564, 1794422083017, 1794475417583, 1794491889492, 1795087764249, 1795115396780, 1795115396795, 1795115396796, 1795115396801, 1795724928176, 1795724928430, 1795746079525.
**organizador** · Modelo 1792713404156 · Anti 1792347669041. Indicação: Colocar os eixos comuns no cabeçalho da tabela e agrupar no mesmo índice as respostas que se recuperam juntas.
Mesma família (rodada comentarios-2026-12-03b): 1793875232776, 1795655493587.
