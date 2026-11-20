# Especificação — UC19 04 Farmacodinâmica: índice terapêutico, perda do efeito farmacológico, farmacogenética
# (UC19 P1, Farmacologia; 43 lâminas da Prof. Emer, casos clínicos 1-3, artigo de farmacogenética; aula TB 23/11).
# Pipeline v20: todo card aponta os itens da lista.json que faz lembrar. Ordem = lâminas.
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar

PIPELINE_VERSAO = 20
REESCRITA_MOTIVOS = {
 "ak-gilbert": {"Text": "negrito/sublinhado tirados de dentro das lacunas; mesmo fato"},
 "ak-mu": {"Text": "negrito tirado de dentro da lacuna; mesmo fato"},
 "ak-leuprolida": {"Text": "itálico tirado de dentro da lacuna; negrito reduzido a leuprolida e 'continuous'; mesmo fato", "Extra": "acrescentada a linha do mecanismo que a aula/Rang ensina (estímulo contínuo faz down-regulation do receptor de GnRH); Extra original preservado"},
 "ak-insulina-intern": {"Text": "negrito e parêntese tirados de dentro da lacuna; mesmo fato"},
 "ak-taquifilaxia": {"Text": "lista de exemplos saiu da lacuna (8 palavras) e foi para o Extra; mesmo fato", "Extra": "exemplo que estava na lacuna passou para o Extra"},
 "ak-bzd-toler": {"Text": "sublinhado tirado de dentro da lacuna e posto no mecanismo (downregulating); mesmo fato"},
 "ak-permissivo": {"Text": "exemplo saiu da lacuna e foi para o Extra; negrito só em 'presence of A'; mesmo fato", "Extra": "exemplo que estava na lacuna passou para o Extra"},
 "ak-aditivo": {"Text": "exemplo saiu da lacuna e foi para o Extra; negrito só em 'equal'; mesmo fato", "Extra": "exemplo que estava na lacuna passou para o Extra"},
 "ak-sinergismo": {"Text": "exemplo saiu da lacuna (resposta de 7 palavras) e foi para o Extra; negrito reduzido à palavra que discrimina ('greater than'); mesmo fato", "Extra": "exemplo que estava na lacuna passou para o Extra; acrescentado o exemplo da lâmina 15 (GR + PPARα permite menos corticoide); Extra original preservado"},
 "ak-tireoide-beta1": {"Text": "lacuna de 4 palavras com negrito dentro virou 'β1-adrenergic' sem destaque; negrito reduzido a 'cardiac output'; mesmo fato"},
 "ak-cinacalcete": {"Text": "lacuna de 4 palavras com sublinhado dentro ('Ca2+ sensing (CaSR)') virou 'calcium-sensing', sigla visível depois; mesmo fato"},
 "ak-zanamivir": {"Extra": "acrescentada uma linha com o exemplo da lâmina 4 (desenho racional do zanamivir); Extra original preservado",
                  "Text": "lacuna c2 de 4 palavras com negrito dentro ('influenza A and B') virou 'influenza' com dica de categoria; c1 sem itálico dentro; mesmo fato"},

}
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc19-fd04-20261120a"
SHORT = "u19fd04"
LESSON = "2026-uc19-farmacologia-04-farmacodinamica-ii"
DECK = "NEBLI::UC19::P1::Farmacologia::04 Farmacodinâmica: índice terapêutico, perda do efeito e farmacogenética"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20 + PLANO-FARMACO, 20/11/2026"
_IMGS = {k: f"u19fd04-{k}.png" for k in ("l11-quantal", "l3-alvos", "l6-alosterico", "l8-xyz", "l10-janela", "l16-amplificacao", "l18-arrestina",
                                         "l19-downreg", "l19-taqui-toler", "l21-progressao", "l23-celula-beta", "l29-enzimas",
                                         "l30-fenotipos", "l40-variantes")}
MEDIA = {v: f"img/{v}" for v in _IMGS.values()}
IMG = lambda k: f'<img src="{_IMGS[k]}" style="width:100%;max-width:850px;height:auto">'
IMGX = lambda k: "<br><br>" + IMG(k)
BUSCA = ("Três caminhos (20/11, depois de congelar a lista): seções FirstAid/B&B/Bootcamp/SketchyPharm de farmacodinâmica, índice "
         "terapêutico, interações e metabolismo (busca/secoes); palavra-chave em AnKing e Referências Externas (busca/anking.txt: "
         "TPMT, CYP2C19, ultrarrápido, dessensibilização/taquifilaxia/down-regulation, arrestina, leuprolida, SLCO1B1, UGT1A1, "
         "farmacogenética, ABCB1, up-regulation, tolerância); significado em todos os acervos e NEBLI vivo (busca/semantica.jsonl, 36 consultas). ")
LAC = "busquei nos três caminhos (seções, palavra-chave e significado, incluindo NEBLI vivo): "
EXCLUIDOS = [
 (1519084237823, "leuprolida contínua e efeitos colaterais: o mecanismo (down-regulation) já entra pela 1489959955843; libido/disfunção erétil é clínica"),
 (1462982063732, "aromatase converte andrógenos em estrogênio: dito com o porquê da aula em c-dht"),
 (1462981993876, "AIS por defeito do receptor: dito em c-ar-nuclear e na 1463529541032"),
 (1560780655468, "definição MCAT de tolerância: c-perda diz o mesmo com o tempo e a reversão pela dose"),
 (1705068285837, "álcool down-regula GABA e up-regula NMDA: mesmo princípio da 1484768590208, sem ganho"),
 (1485382095621, "piridostigmina na miastenia: nome de fármaco e conduta; o princípio (inibir a AChE compensa a perda de receptores) fica em c-mg"),
 (1468605635616, "microarranjo detecta SNP e CNV: técnica de laboratório, não ensina o efeito farmacológico"),
 (1509274655517, "cópia viva 1794499363008 (aula 01) associada"),
 (1462128153992, "conferência final: repete o associado 1791054012719 (UC03, hiperinsulinemia down-regula o receptor); instalado e retirado (suspenso, NEBLI::retirado::repete-sh-1791054012719)"),
 (1509036201184, "discinesia tardia: fonte marcada Only_Step_2 (gate duro); up-regulation fica com c-upreg, c-supersens e a clonidina do Ankisthesia"),
 (1578085507470, "mamas na AIS por aromatização: fonte marcada Only_Step_2 (gate duro); a linha foi para o Extra da 1463529541032"),
 (1472747925827, "intervalo sem nitrato: mesma resposta (tolerance) da 1484768590208 e conduta clínica; tolerância já coberta"),
 (1490066290359, "definição de potência: a cópia viva 1794499367507 (EC50 = potência, aula 01) está associada e c-mod-alost cobra potência"),
]
FORA_DO_RECORTE = []
B = {k: k for k in ("B1", "B2", "B3", "B4", "B5", "B6", "B7", "B8", "B9")}

CARDS = [
 # ── B1 Do fármaco ao efeito (lâminas 3-4)
 au("c-cadeia", "A <b>drug's effect</b> runs through a chain, drug → {{c1::target}} → cellular response → therapeutic effect, so <u>whatever changes it</u> (number, coupling, genotype) changes the response to the same dose",
    "V-pilar", B["B1"], "Cadeia fármaco-alvo-resposta-efeito", 3, "lâmina 3: fio da aula inteira",
    extra="Target = receptor, enzyme, channel or transporter<br>The lecture is about what changes each link",
    itens=["L3", "L26"], lacuna=LAC + "'drug target response chain', 'pharmacological target': o AnKing não traz a cadeia nem a ideia de que mudar o alvo muda a resposta"),
 au("c-alvos", "Among <b>registered drug targets</b>, the two largest classes are {{c1::enzymes}} (about 47%) and {{c1::G-protein-coupled receptors}} (about 30%)",
    "R-detalhe", B["B1"], "Classes de alvos por frequência", 3, "lâmina 3 (gráfico de Hopkins e Groom)",
    extra="Ion channels 7%; transporters and nuclear receptors 4% each" + IMGX("l3-alvos"),
    itens=["L3b"], lacuna=LAC + "'drug targets enzymes GPCR percentage': nenhum card dá a proporção; a aula 01 tem as classes por função (associada)"),
 sh(1794499362409, "azul", B["B1"], "Alvos por função (aula 01)", 3, "aula 01: classes de alvo; a lâmina 3 retoma", itens=["L3"]),
 au("c-ligacao", "Most drugs bind their target through <b>weak</b> {{c1::noncovalent}} bonds (ionic, dipole, van der Waals, hydrophobic), so binding is <u>reversible</u> and needs a complementary shape",
    "A-aula", B["B1"], "Forças da interação fármaco-alvo", 4, "lâmina 4 (procaína: forças eletrostáticas, dipolo, van der Waals, hidrofóbica)",
    extra="Covalent binding is the exception, and it makes the action irreversible (aspirin acetylating COX)",
    itens=["L4"], lacuna=LAC + "'drug receptor binding noncovalent', 'van der Waals drug': AnKing só tem forças em contexto de proteína, não de ligação fármaco-alvo"),
 ak("ak-zanamivir", 1516324778471, "R-detalhe", B["B1"], "Zanamivir inibe neuraminidase", 4, "lâmina 4: exemplo de desenho racional",
    text="<b>Zanamivir</b> and <b>oseltamivir</b> are drugs that inhibit {{c1::neuraminidase}} of {{c2::influenza::virus}} A and B",
    itens=["L4b"], extra_add="Zanamivir was the first neuraminidase inhibitor, designed from the enzyme's 3D structure (rational drug design)"),
 # ── B2 Retomada da aula 01 (lâminas 5-9)
 sh(1794499366146, "azul", B["B2"], "Ortostérico × alostérico (aula 01)", 5, "aula 01; lâmina 5 retoma", itens=["L5"]),
 au("c-mod-alost", "A <b>positive allosteric modulator</b> <u>binds away</u> from the agonist's site, yet the agonist now reaches the same effect at a lower concentration: its {{c1::potency}} increases",
    "A-aula", B["B2"], "Modulador alostérico positivo aumenta a potência", 6, "lâmina 6 e prova 2021 (gráfico a)",
    extra="The agonist curve shifts left (A + C)<br>A negative allosteric modulator lowers it (A + D)" + IMGX("l6-alosterico"),
    itens=["L6", "Q-alost"], duplicacao_ok="ganho: aqui a potência é o efeito do modulador alostérico sobre o agonista (lâmina 6, prova 2021), não a definição de EC50 da aula 01",
    lacuna=LAC + "'positive allosteric modulator potency', 'allosteric shift curve left': AnKing só traz exemplos de fármaco (cinacalcete, benzodiazepínico)"),
 ak("ak-cinacalcete", 1494990914793, "A-step", B["B2"], "Ativador alostérico (cinacalcete)", 6, "lâmina 6: ativador alostérico; HY1", itens=["L5"],
    text="<b>{{c2::Cinacalcet}}</b> is an <u>allosteric</u> activator of the {{c1::calcium-sensing}} receptor (CaSR) on the <b>parathyroid gland</b>"),
 sh(1794499367259, "verde", B["B2"], "Eficácia = efeito máximo (aula 01)", 7, "aula 01; lâmina 7", itens=["L7"]),
 sh(1794499367507, "azul", B["B2"], "EC50 = potência (aula 01)", 7, "aula 01; lâmina 7", itens=["L7"]),
 sh(1794499367757, "azul", B["B2"], "Curvas A e B com mesma eficácia (aula 01)", 7, "aula 01; lâmina 7", itens=["L7"]),
 au("c-xyz", "On these dose-response curves, which is more <b>potent</b>, drug (Y) or drug (Z)? {{c1::Y}}",
    "V-prova", B["B2"], "Leitura de potência na curva (X, Y, Z)", 8, "lâmina 8 e Questões UC19 q1 (gabarito A)",
    extra=IMG("l8-xyz") + "<br><br>Y sits further left, even with a lower plateau<br>X and Z share the highest plateau: same efficacy",
    itens=["L8", "Q-p5q1", "U14"], lacuna=LAC + "'which drug is more potent curve': o card de curva da aula 01 pergunta eficácia (A e B), não potência"),
 sh(1794499368231, "azul", B["B2"], "Antagonista neutro no receptor constitutivo (aula 01)", 9, "aula 01; lâmina 9", itens=["L9"]),
 sh(1794499368489, "verde", B["B2"], "Agonistas pleno, parcial, inverso (aula 01)", 9, "aula 01; lâmina 9", itens=["L9"]),
 sh(1794499368835, "azul", B["B2"], "Modelo de dois estados (aula 01)", 9, "aula 01; lâmina 9", itens=["L9"]),
 au("c-gabaa", "<b>Inverse agonists</b> are known at many 7-transmembrane receptors, but among <u>ion channels</u> only at the {{c1::GABA-A}} receptor",
    "R-detalhe", B["B2"], "Agonista inverso em canal: só GABA-A", 9, "lâmina 9 (Townsend)",
    extra="An inverse agonist needs constitutive activity to push the response below baseline",
    itens=["L9b"], lacuna=LAC + "'inverse agonist GABA-A', 'inverse agonist ion channel': zero notas"),
 # ── B3 Índice e janela terapêutica (lâminas 10-13)
 sh(1794499374385, "verde", B["B3"], "IT = TD50/ED50 (aula 01)", 10, "aula 01; lâminas 10-11", itens=["L10", "Q-o4"]),
 sh(1794499374639, "azul", B["B3"], "IT alto = mais seguro (aula 01)", 10, "aula 01; lâminas 10-11", itens=["L10"]),
 sh(1794499375182, "verde", B["B3"], "Janela terapêutica (aula 01, curva quantal)", 11, "aula 01; lâminas 10-11 (figura das curvas quantais)", itens=["L10b", "L11", "Q-o4"]),
 au("c-janela-escolha", "A drug is well suited when the concentrations that produce its effect fall {{c1::inside}} the <b>therapeutic window</b>, so it works before reaching adverse-effect levels",
    "V-prova", B["B3"], "Fármaco adequado: efeito dentro da janela", 10, "lâmina 10 e prova 2021 (gabarito B)",
    extra="Window = minimum effective to minimum toxic concentration<br>Effect only above the window means toxicity first" + IMGX("l10-janela"),
    itens=["L10b", "Q-janela", "Q-o4", "U9"], lacuna=LAC + "'therapeutic window drug choice': AnKing define janela, não usa para escolher fármaco"),
 au("c-quantal", "In <b>quantal</b> dose-response curves, ED<sub>50</sub> and TD<sub>50</sub> are the doses that produce the therapeutic and the toxic effect in {{c1::half}} of the individuals",
    "A-aula", B["B3"], "ED50/TD50 vêm de curvas populacionais", 11, "lâmina 11",
    extra="Curves far apart give a wide therapeutic index; curves close together, a narrow one",
    itens=["Q-o4"], lacuna=LAC + "'quantal dose response', 'ED50 population': AnKing traz só a fórmula do IT"),
 au("c-it-tolerancia", "Raising the dose to overcome <b>tolerance</b> is acceptable for a wide-index drug, but for a <u>narrow-index</u> drug such as digoxin or lithium a small increase already reaches the {{c1::toxic}} range",
    "V-pilar", B["B3"], "Tolerância × IT estreito: não subir a dose", 12, "lâmina 12; Questões UC19 q2 (digoxina); orientadoras q40",
    extra="Narrow index: effective and toxic doses are close<br>Look for the cause instead: renal function, interactions, plasma level",
    itens=["L12", "Q-p6q2", "Q-q40"], lacuna=LAC + "'narrow therapeutic index increase dose tolerance': zero notas com a conduta"),
 sh(1794499374885, "azul", B["B3"], "Fármacos de IT estreito (aula 01)", 13, "aula 01; lâmina 13", itens=["L13"]),
 au("c-monitor", "<b>Narrow-index drugs</b> are adjusted by measuring {{c1::plasma levels}} or effect (INR for warfarin), because small changes in clearance move them into the toxic range",
    "A-aula", B["B3"], "IT estreito exige monitorar", 13, "lâmina 13 (digoxina, varfarina)",
    extra="Digoxin toxicity: arrhythmia, nausea, confusion, visual changes",
    itens=["L13", "Q-p6q2"], lacuna=LAC + "'drug level monitoring narrow index': AnKing cita monitorização só dentro do mnemônico, sem o porquê"),
 # ── B4 Regulação e respostas aumentadas (lâminas 14-16)
 au("c-regulacao", "<b>Receptors</b> are not fixed: chronic agonist or antagonist exposure, disease and polymorphisms change their {{c1::number}} and coupling, so the response to the same dose varies",
    "V-pilar", B["B4"], "Receptor regulado por homeostase, doença e fármaco", 14, "lâmina 14",
    extra="This is the basis of tolerance, rebound and genetic differences in response",
    itens=["L14"], lacuna=LAC + "'receptor regulation number', 'receptor density varies': AnKing só traz exemplos isolados (hormônios)"),
 ak("ak-tireoide-beta1", 1462038633475, "A-step", B["B4"], "Hormônio tireoidiano up-regula β1", 14, "lâmina 14: número de receptores regulado; HY2", text="Thyroid hormones <i>increase</i> <b>cardiac output</b> by <u>inducing synthesis</u> (upregulation) of {{c1::β1-adrenergic}} receptors in the heart", itens=["L14"]),
 sh(1791054012719, "rosa", B["B4"], "Obesidade down-regula receptor de insulina (UC03)", 14, "estado patológico muda o número de receptores (lâmina 14)", itens=["L14"]),
 au("c-supersens", "<u>Loss of an inhibitory protein</u> in the signaling pathway, or a more active kinase cascade, <b>amplifies</b> the response to an agonist: {{c1::supersensitivity}}",
    "A-aula", B["B4"], "Supersensibilidade", 15, "lâmina 15",
    extra="Each occupied receptor now produces more signal",
    itens=["L15"], lacuna=LAC + "'supersensitivity mechanism': AnKing só traz discinesia tardia (associada)"),
 au("c-upreg", "<b>Chronic antagonist</b> use or denervation <u>deprives receptors of their agonist</u>, and the cell inserts more of them: {{c1::up-regulation}}",
    "V-pilar", B["B4"], "Up-regulation por privação do agonista", 15, "lâmina 15",
    extra="Stopping the antagonist abruptly exposes the extra receptors to the endogenous agonist: rebound",
    itens=["L15b"], lacuna=LAC + "'upregulation chronic antagonist denervation': zero notas com o mecanismo geral"),
 ak("ak-clonidina", 1605211694212, "R-detalhe", B["B4"], "Supersensibilização após clonidina", 15, "lâmina 15: uso prolongado leva a up-regulation", origin="Ankisthesia", itens=["L15b"]),
 ak("ak-sinergismo", 1490066222678, "A-step", B["B4"], "Interação sinérgica", 15, "lâmina 15-16 (sinergismo); HY3",
    text="What type of <u>drug interaction</u> is it when A and B together give an effect <b>greater than</b> the sum of their individual effects?<br><br>{{c1::Synergistic}}", itens=["L15c"], extra_add="Example: clopidogrel with aspirin<br>GR + PPARα together give a stronger anti-inflammatory effect, allowing lower corticosteroid doses"),
 ak("ak-aditivo", 1490066214478, "R-detalhe", B["B4"], "Interação aditiva", 15, "contraste do sinergismo; HY3 da mesma seção", text="What type of <u>drug interaction</u> is it when A and B together give an effect <b>equal</b> to the sum of their individual effects?<br><br>{{c1::Additive}}", itens=["L15c"], extra_add="Example: aspirin and acetaminophen"),
 ak("ak-permissivo", 1490066217772, "R-detalhe", B["B4"], "Interação permissiva", 15, "contraste do sinergismo; HY3 da mesma seção", text="What type of <u>drug interaction</u> is it when the <b>presence of A</b> is required for the full effect of B?<br><br>{{c1::Permissive}}", itens=["L15c"], extra_add="Example: cortisol on catecholamine responsiveness"),
 au("c-amplif", "<b>One</b> agonist-bound GPCR activates <u>several</u> G-proteins and adenylyl cyclases, each making many cAMP: this {{c1::amplification}} lets a few occupied receptors produce a large response",
    "A-aula", B["B4"], "Amplificação da cascata", 16, "lâmina 16",
    extra=IMG("l16-amplificacao"),
    itens=["L16"], lacuna=LAC + "'signal amplification GPCR cascade': AnKing traz só o segundo mensageiro de cada receptor"),
 # ── B5 Respostas diminuídas (lâminas 17-21, 42; Rang)
 ak("ak-dessens", 1610988344275, "A-aula", B["B5"], "Ativação prolongada leva a dessensibilização", 17, "lâmina 17", origin="Ankisthesia", itens=["L17", "Q-dessens"],
    extra_add="Here desensitization is at the receptor; enzyme induction is a different, pharmacokinetic tolerance"),
 au("c-progressao", ORG("<b>Prolonged agonist exposure</b>, step by step:<br><br>Receptor uncoupled by β-arrestin, number unchanged: {{c1::desensitization}}<br>Receptor internalized and degraded, number falls: {{c1::down-regulation}}<br>No receptors left, even high doses fail: chronic {{c1::refractoriness}}"),
    "V-pilar", B["B5"], "Dessensibilização → down-regulation → refratariedade", 21, "lâminas 17 e 21; objetivo 9",
    extra="Desensitization reverses in minutes; after down-regulation, new receptors must be made" + IMGX("l21-progressao"),
    itens=["L17", "L21", "L20", "Q-o9", "Q-dessens", "R1"], lacuna=LAC + "'desensitization downregulation refractoriness': o AnKing não tem a sequência; Ankisthesia só a primeira etapa"),
 au("c-arrestina", "After a <b>GPCR kinase</b> <u>phosphorylates</u> the agonist-bound receptor, {{c1::β-arrestin}} binds its inner face and blocks the G-protein: homologous desensitization",
    "V-pilar", B["B5"], "GRK e β-arrestina", 18, "lâmina 18; Rang cap. 3",
    extra="β-arrestin also drives the receptor's endocytosis<br>This underlies tolerance to opioids" + IMGX("l18-arrestina"),
    itens=["L18", "R4"], lacuna=LAC + "'arrestin', 'GRK', 'receptor kinase': zero notas em todos os acervos"),
 au("c-hetero", "When PKA or PKC activated by <b>one receptor</b> also phosphorylate <u>other receptors</u>, those lose their response too: {{c1::heterologous}} desensitization",
    "A-aula", B["B5"], "Dessensibilização heteróloga", 18, "Rang cap. 3; prova 2021 (receptor A dessensibilizado pela ativação de B)",
    extra="Homologous: the GRK acts only on the receptor the agonist activated<br>Both are reversible and protect the cell from overstimulation",
    itens=["R4", "Q-dessens"], lacuna=LAC + "'heterologous desensitization': zero notas"),
 au("c-destino", "An <b>internalized receptor</b> that returns from the endosome restores the response, whereas one sent to the {{c1::lysosome}} is <u>degraded</u> and must be made again",
    "A-aula", B["B5"], "Reciclagem × degradação do receptor", 19, "lâmina 19",
    extra="Recycling = resensitization; degradation = down-regulation" + IMGX("l19-downreg"),
    itens=["L19"], lacuna=LAC + "'receptor internalization lysosome': só o receptor de insulina (associado como exemplo)"),
 ak("ak-insulina-intern", 1462128134720, "R-detalhe", B["B5"], "Receptor de insulina internalizado: degradado ou reciclado", 19, "lâmina 19: destino do receptor", text="After phosphorylating intracellular proteins, the <b>insulin receptor</b> is {{c1::internalized}} by endocytosis and either degraded, stored, or recycled", itens=["L19"]),
 ak("ak-insulina-down", 1462128153992, "A-step", B["B5"], "Insulina down-regula o próprio receptor", 17, "lâmina 17: down-regulation por agonista", itens=["L17"]),
 ak("ak-bzd-toler", 1484768590208, "A-step", B["B5"], "Tolerância a benzodiazepínico por down-regulation", 17, "lâmina 17: tolerância por perda de receptores", text="<b>Benzodiazepines</b> can cause {{c1::tolerance}} by <u>downregulating</u> GABA<sub>A</sub> receptors", itens=["L17", "L17b"]),
 au("c-perda", ORG("<b>Loss of drug response</b> by time and cause:<br><br>Falls within minutes of closely repeated doses: {{c1::tachyphylaxis}}<br>Fades over days to weeks, overcome by a higher dose: {{c1::tolerance}}<br>Change in the microbe or tumor cell: {{c2::resistance}}"),
    "V-pilar", B["B5"], "Taquifilaxia × tolerância × resistência", 42, "lâminas 17, 19 e 42; objetivo 9; prova 2021 (taquifilaxia)",
    extra="Tachyphylaxis is an acute form of tolerance" + IMGX("l19-taqui-toler"),
    itens=["L17b", "L19b", "L42", "Q-o9", "Q-taqui", "U17", "U9"],
    duplicacao_ok="ganho: o organizador separa os três termos pelo tempo e pela causa; os AnKing de taquifilaxia definem só um deles",
    lacuna=LAC + "'tachyphylaxis tolerance resistance': AnKing define taquifilaxia isolada; ninguém compara os três"),
 ak("ak-taquifilaxia", 1490066226073, "A-step", B["B5"], "Taquifilaxia: queda aguda com doses repetidas", 17, "lâmina 17; HY3", text="What type of <i>drug interaction</i> is an <u>acute decrease</u> in response to a drug after <b>repeated</b> administration?<br><br>{{c1::Tachyphylactic}}", itens=["L17b"], extra_add="Examples: nitrates, niacin, phenylephrine, LSD, MDMA"),
 ak("ak-taqui-aguda", 1695594779845, "R-detalhe", B["B5"], "Taquifilaxia = tolerância aguda", 42, "lâmina 42", origin="Ankisthesia", itens=["L42"]),
 ak("ak-opioide-toler", 1484950340052, "R-detalhe", B["B5"], "Tolerância opioide não atinge miose e constipação", 17, "lâmina 17: tolerância a opioides", itens=["L17b"]),
 ak("ak-depleção", 1605210863862, "R-detalhe", B["B5"], "Taquifilaxia por depleção de catecolamina", 17, "Rang cap. 2: depleção de mediadores", origin="Ankisthesia", itens=["R2", "R1"]),
 au("c-refrat", "Unlike resistance, which arises in microbes or tumor cells, <b>refractoriness</b> is a failure of the {{c1::host's}} own system to respond, even to high doses or several drug classes",
    "A-aula", B["B5"], "Refratariedade × resistência", 20, "lâmina 20",
    extra="Example: hypertension that persists despite 3 or 4 antihypertensive classes",
    itens=["L20"], lacuna=LAC + "'refractory', 'refractoriness drug': zero notas com o conceito"),
 au("c-tiazida", "<b>Thiazides</b> lower blood pressure less over weeks because the falling pressure <u>slowly activates</u> the {{c1::renin-angiotensin}} system: tolerance by physiological adaptation",
    "R-detalhe", B["B5"], "Tolerância por adaptação fisiológica", 20, "Rang cap. 2",
    itens=["R3", "R1"], lacuna=LAC + "'thiazide tolerance renin': AnKing traz a tiazida como fármaco, não a tolerância"),
 ak("ak-leuprolida", 1489959955843, "A-step", B["B5"], "GnRH contínuo inibe (down-regulation)", 21, "Rang cap. 2: translocação de receptores com uso terapêutico; HY1",
    text="<b>Leuprolide</b>, goserelin, triptorelin, and buserelin are <u>GnRH analogues</u> with {{c1::antagonist}} properties when used in a <b>continuous</b> fashion", itens=["R5"], extra_add="Continuous exposure down-regulates the pituitary GnRH receptors, the opposite of physiological pulses"),
 au("c-inducao", "Repeated barbiturates or ethanol <u>induce the enzymes</u> that degrade them, so the same dose gives lower plasma levels: {{c1::pharmacokinetic}} <b>tolerance</b>",
    "R-detalhe", B["B5"], "Tolerância por indução do metabolismo", 21, "Rang cap. 2",
    extra="Pharmacodynamic tolerance happens at the receptor instead",
    itens=["R6", "R1"], lacuna=LAC + "'pharmacokinetic tolerance enzyme induction': AnKing tem indutores do CYP soltos, não a tolerância"),
 # ── B6 Estados patológicos (lâminas 22-24; casos 1-2)
 sh(1794828447823, "azul", B["B6"], "α2 acoplado a Gi (UC07)", 22, "lâmina 22-23", itens=["L22", "L23"]),
 sh(1794828450214, "azul", B["B6"], "α2 baixa AMPc (UC07)", 22, "lâmina 23", itens=["L23"]),
 sh(1794828452902, "azul", B["B6"], "α2 nas ilhotas reduz insulina (UC07)", 22, "lâmina 22; caso 1", itens=["L22", "C1"]),
 au("c-alfa2", "A <b>gain-of-function</b> variant that overexpresses the <u>Gi-coupled</u> {{c1::α2A}} receptor on β cells keeps cAMP low and blocks insulin release: diabetes in a lean person without autoimmunity",
    "V-prova", B["B6"], "Ganho de função do α2A", 22, "lâminas 22-23; caso clínico 1 (gabarito B)",
    extra="Neither β-cell destruction nor peripheral resistance: secretion is inhibited at the source" + IMGX("l23-celula-beta"),
    itens=["L22", "L23", "C1", "Q-c1"], lacuna=LAC + "'alpha2 gain of function diabetes': zero notas; os associados dão só o acoplamento"),
 sh(1791054014447, "rosa", B["B6"], "GLP-1 estimula insulina (UC03)", 23, "lâmina 23: incretinas pela via Gs", itens=["L23"]),
 sh(1792166976595, "azul", B["B6"], "Miastenia: autoanticorpo contra AChR (UC03)", 24, "lâmina 24", itens=["L24"]),
 au("c-mg", "In <b>myasthenia gravis</b> <u>fewer nicotinic receptors</u> remain at the end plate, so {{c1::acetylcholinesterase}} inhibitors help by letting more ACh reach the receptors left",
    "A-aula", B["B6"], "Perda de receptores e compensação", 24, "lâmina 24",
    itens=["L24"], lacuna=LAC + "AnKing tem o nome dos inibidores, não o porquê da compensação"),
 au("c-dht", "In <b>androgen insensitivity</b>, DHT is preferred over testosterone because {{c1::aromatase}} <u>cannot convert it</u> to estrogen, so high doses do not feminize",
    "A-aula", B["B6"], "DHT não é aromatizada", 24, "lâmina 24",
    itens=["L24b", "C2b"], lacuna=LAC + "'DHT aromatase cannot', 'androgen insensitivity treatment': zero notas"),
 ak("ak-ais-lh", 1463529541032, "A-step", B["B6"], "Receptor androgênico defeituoso: T e LH altos", 24, "caso clínico 2 (paradoxo hormonal)", itens=["C2b"],
    extra_add="The excess testosterone is aromatized to estradiol, which explains the gynecomastia (case 2)"),
 ak("ak-ar-x", 1517719509989, "R-detalhe", B["B6"], "Receptor androgênico no cromossomo X", 24, "caso clínico 2 (gabarito C)", itens=["C2"]),
 au("c-ar-nuclear", "The <b>androgen receptor</b> is a ligand-activated {{c1::nuclear}} receptor: a mutation in its <u>ligand-binding domain</u> lowers affinity for testosterone and DHT, so male genes are not transcribed",
    "V-prova", B["B6"], "Receptor androgênico: nuclear, domínio de ligação", 24, "caso clínico 2 (gabarito C)",
    extra="Gene on Xq11-q12: X-linked recessive, so maternal aunts can be affected",
    itens=["C2", "Q-c2"], lacuna=LAC + "'androgen receptor ligand-binding domain': AnKing traz só o fenótipo"),
 au("c-cag", "A <b>long CAG repeat</b> in exon 1 of the androgen receptor gene lowers its transcriptional activity, a loss of function behind {{c1::Kennedy}} disease",
    "R-detalhe", B["B6"], "Repetição CAG no receptor androgênico", 24, "caso clínico 2 (distrator D)",
    extra="Kennedy disease = spinobulbar muscular atrophy, not early virilization",
    itens=["C2c"], lacuna=LAC + "'Kennedy disease', 'spinobulbar': zero notas"),
 # ── B7 Resistência (lâmina 25; caso 3)
 au("c-resist-mec", ORG("<b>Drug resistance</b> in microbes and tumor cells:<br><br>Drug pumped back out of the cell: {{c1::efflux pump}}<br>Drug destroyed, as penicillin by β-lactamase: {{c1::inactivating enzyme}}<br>Target altered so the drug binds poorly: {{c1::target mutation}}"),
    "V-pilar", B["B7"], "Mecanismos de resistência", 25, "lâmina 25",
    itens=["L25"], lacuna=LAC + "'mechanisms of drug resistance': AnKing tem um exemplo por antibiótico, nenhum quadro geral"),
 sh(1791668523865, "azul", B["B7"], "β-lactamase e PBP (UC03)", 25, "lâmina 25: enzima inativadora e alvo alterado", itens=["L25"]),
 sh(1791668525639, "rosa", B["B7"], "Bomba de efluxo de tetraciclina (UC03)", 25, "lâmina 25: efluxo", itens=["L25"]),
 sh(1791668524639, "rosa", B["B7"], "Resistência adquirida por mutação ou transferência (UC03)", 25, "lâmina 25: alteração genética", itens=["L25"]),
 au("c-resist-curva", "<b>Resistance</b> shifts the dose-response curve to the {{c1::right}} and often flattens its maximum, because less drug reaches or binds the target and some cells stop responding",
    "A-aula", B["B7"], "Resistência na curva dose-resposta", 25, "lâmina 25; Questões UC19 q3",
    extra="Right shift = lost potency; lower plateau = lost efficacy",
    itens=["L25", "Q-p7q3"], lacuna=LAC + "'resistance dose response curve shift': zero notas"),
 sh(1794499370759, "azul", B["B7"], "Curva à direita = perda de potência (aula 01)", 25, "lâmina 25: resistência desloca a curva para a direita", itens=["L25b"]),
 sh(1794499371537, "azul", B["B7"], "Curva rebaixada = perda de eficácia (aula 01)", 25, "lâmina 25: resistência achata o efeito máximo", itens=["L25b"]),
 sh(1794499363008, "rosa", B["B7"], "Platina faz ligação cruzada no DNA (aula 01)", 25, "caso clínico 3: cisplatina", itens=["C3"]),
 au("c-intr-adq", "<b>Tumor cells</b> already insensitive <u>before</u> exposure have {{c1::intrinsic}} resistance; when a tumor that shrank on cisplatin grows again <u>months later</u>, the resistance is {{c1::acquired}}",
    "V-pilar", B["B7"], "Resistência intrínseca × adquirida", 32, "caso clínico 3; Questões UC19 q3; lâmina 32",
    extra="Acquired: less drug accumulates, more DNA repair, apoptosis fails<br>Tumor heterogeneity makes intrinsic resistance common",
    itens=["C3", "Q-c3", "Q-p7q3", "L32c"], lacuna=LAC + "'intrinsic acquired resistance chemotherapy': zero notas"),
 # ── B8 Farmacogenética (lâminas 26-36, 39-40, 43; artigo)
 au("c-pk-pd", "A polymorphism in a <b>metabolizing enzyme or transporter</b> changes how much drug reaches the target (its {{c1::concentration}}); one in the <b>receptor</b> changes the {{c1::response}} that a given amount produces",
    "V-pilar", B["B8"], "Polimorfismo farmacocinético × farmacodinâmico", 26, "lâmina 26",
    itens=["L26"], lacuna=LAC + "'polymorphism pharmacokinetics pharmacodynamics': zero notas"),
 au("c-3grupos", ORG("<b>Pharmacogenetic variants</b> act on proteins that:<br><br>Inactivate or activate the drug: {{c1::metabolizing enzymes}}<br>Carry it across membranes: {{c1::transporters}}<br>Respond to it: {{c1::receptors}}"),
    "A-aula", B["B8"], "Três grupos de polimorfismo", 28, "lâmina 28; artigo (seções 3-5)",
    itens=["L28"], lacuna=LAC + "zero notas que organizem a farmacogenética"),
 au("c-cyp", "About <b>three quarters</b> of drug metabolism is done by {{c1::cytochrome P450}} enzymes, which sit in the smooth ER membrane, mostly in the liver",
    "A-aula", B["B8"], "CYP450 domina o metabolismo", 29, "lâminas 29 e 43",
    extra="Next come UGT (15%) and esterases (9%)<br>The human genome has 57 CYP genes" + IMGX("l29-enzimas"),
    itens=["L29", "L43"], lacuna=LAC + "AnKing lista fármacos metabolizados pelo CYP, não a proporção"),
 sh(1794534364534, "rosa", B["B8"], "REL destoxifica fármacos (UC01)", 29, "lâmina 29: CYP no REL", itens=["L29"]),
 sh(1794508490882, "azul", B["B8"], "Fase I (aula 02)", 29, "lâminas 29 e 43", itens=["L29b", "L43"]),
 sh(1794508491136, "rosa", B["B8"], "Fase I gera metabólito ainda ativo (aula 02)", 29, "lâmina 43", itens=["L29b"]),
 sh(1794508491382, "azul", B["B8"], "Fase II (aula 02)", 29, "lâminas 29 e 43", itens=["L29b", "L43"]),
 sh(1794508491634, "rosa", B["B8"], "Fase II gera metabólito inativo (aula 02)", 29, "lâmina 43", itens=["L29b"]),
 au("c-fenotipos", ORG("<b>Metabolizer phenotype</b> for a drug the enzyme inactivates:<br><br>Extra gene copies, level below the window, no effect: {{c1::rapid}}<br>Usual enzyme, level in the window: {{c1::intermediate}}<br>Gene deleted or mRNA unstable, level above it, toxicity: {{c1::slow}}"),
    "V-pilar", B["B8"], "Fenótipos metabolizadores", 30, "lâmina 30; artigo fig. 1; Questões UC19 q4",
    extra="For a prodrug that the enzyme activates, the outcomes reverse" + IMGX("l30-fenotipos"),
    itens=["L30", "Q-p8q4"], lacuna=LAC + "'poor metabolizer', 'ultrarapid': zero notas que organizem os fenótipos"),
 sh(1794508489608, "verde", B["B8"], "Metabolizador lento: ativo acumula, pró-fármaco não ativa (aula 02)", 30, "lâmina 30; Questões UC19 q4; Clearance II q10", itens=["L30", "Q-p8q4", "Q-cl2q10"]),
 sh(1794508488409, "azul", B["B8"], "Nortriptilina e CYP2D6 (aula 02)", 30, "artigo p. 4-5", itens=["A7"]),
 au("c-ultra", "<b>Several active copies</b> of the CYP2D6 gene make an {{c1::ultrarapid}} metabolizer: more enzyme clears nortriptyline faster, and the standard dose fails",
    "A-aula", B["B8"], "Ultrarrápido por duplicação gênica", 30, "lâmina 30; artigo p. 4-5; lâmina 40 (CNV)",
    extra="About 10% of people in Portugal, Spain and Italy<br>Dose may need 140 to 180% of the standard",
    itens=["L30b", "A7"], lacuna=LAC + "'ultrarapid', 'gene duplication CYP2D6': zero notas"),
 sh(1794508488658, "azul", B["B8"], "Varfarina: VKORC1 e CYP2C9 (aula 02)", 30, "artigo p. 3", itens=["A5"]),
 au("c-cyp2c9", "<b>Warfarin</b> is inactivated by CYP2C9, so carriers of the <u>low-activity</u> *2 or *3 alleles keep more active drug and need a lower {{c1::maintenance}} dose to avoid bleeding",
    "A-aula", B["B8"], "CYP2C9 e dose de varfarina", 30, "artigo p. 3; De Nucci p. 13",
    itens=["A5", "U15"], lacuna=LAC + "AnKing cita o polimorfismo (associado), não o efeito na dose"),
 sh(1794508492460, "rosa", B["B8"], "Clopidogrel ativado pelo CYP2C19 (aula 02)", 30, "artigo p. 4: CYP2C19", itens=["A6"]),
 au("c-ibp", "<b>Proton pump inhibitors</b> are cleared by CYP2C19, so <u>poor metabolizers</u> keep higher drug levels and reach a higher gastric {{c1::pH}} with the same dose",
    "R-detalhe", B["B8"], "CYP2C19 e inibidor de bomba", 30, "artigo p. 4",
    extra="Article: pH 4.5 in poor vs 2.1 in extensive metabolizers, with better H. pylori eradication",
    itens=["A6"], lacuna=LAC + "'CYP2C19 PPI': zero notas no AnKing; Ankisthesia só lista enzimas"),
 au("c-tpmt", "<b>TPMT</b> inactivates thiopurines (azathioprine, 6-mercaptopurine) by methylation, so people <u>lacking it</u> accumulate active drug and develop severe {{c1::myelosuppression}} at usual doses",
    "A-aula", B["B8"], "Deficiência de TPMT", 30, "artigo p. 4-5",
    extra="Homozygous deficient patients (0.3%) receive 6 to 10% of the dose",
    itens=["A8"], lacuna=LAC + "'TPMT', 'thiopurine methyltransferase': zero notas em todos os acervos"),
 sh(1794508494982, "azul", B["B8"], "Isoniazida e NAT2 (aula 02)", 30, "orientadoras FC1 q4", itens=["Q-fc1q4"]),
 sh(1794508495234, "azul", B["B8"], "Acetilador lento e isoniazida (aula 02)", 30, "orientadoras FC1 q4 (gabarito B)", itens=["Q-fc1q4"]),
 au("c-pgp-dig", "<b>P-glycoprotein</b> pumps digoxin back out in gut and kidney, so variants of its gene (ABCB1) change digoxin {{c1::bioavailability}} and renal clearance by 25 to 35%",
    "A-aula", B["B8"], "Polimorfismo de transportador (P-gp)", 32, "lâmina 32; artigo p. 5",
    extra="Transporters in gut, liver and kidney set absorption and elimination<br>Digoxin has a narrow index, so this matters",
    itens=["L32", "A9"], lacuna=LAC + "'ABCB1 polymorphism digoxin': zero notas"),
 ak("ak-mdr1", 1518398979159, "R-detalhe", B["B8"], "P-gp codificada pelo MDR1", 32, "artigo p. 5 (ABCB1)", itens=["A9"]),
 sh(1794508479237, "azul", B["B8"], "P-gp gera resistência a quimioterápico (aula 02)", 32, "lâmina 32 (paclitaxel)", itens=["L32b"]),
 sh(1794508479585, "azul", B["B8"], "OATP1B1 leva estatina ao hepatócito (aula 02)", 32, "artigo p. 5", itens=["A10"]),
 au("c-oatp", "The SLCO1B1 *5 variant of the hepatic <b>uptake</b> transporter OATP1B1 lets <u>less statin</u> into hepatocytes, so plasma levels rise while the drug's site of action, the {{c1::liver}}, gets less",
    "R-detalhe", B["B8"], "OATP1B1*5 e estatina", 32, "artigo p. 5",
    itens=["A10"], lacuna=LAC + "'SLCO1B1': zero notas"),
 ak("ak-mu", 1484950235435, "A-step", B["B8"], "Receptor μ medeia os efeitos opioides", 34, "lâmina 34", text="The {{c1::μ}}-opioid receptor mediates <i>most</i> of the clinical and adverse effects of <b>opioids</b>", itens=["L34"]),
 au("c-oprm1", "Carriers of the <b>OPRM1 A118G</b> variant express about <u>half as many</u> {{c1::μ-opioid}} receptors, so the same morphine dose gives weaker analgesia",
    "A-aula", B["B8"], "OPRM1 A118G", 34, "lâmina 34",
    extra="The variant removes a glycosylation site and adds a CpG methylation site<br>Tapentadol and methadone are less affected",
    itens=["L34"], lacuna=LAC + "'mu opioid receptor polymorphism': zero notas"),
 au("c-vus", "In a <b>genetic panel</b>, a variant <u>without enough evidence</u> to classify its effect is a variant of {{c1::uncertain significance}} (VUS); a negative panel does not rule out the condition",
    "R-detalhe", B["B8"], "Variante de significado incerto", 35, "lâmina 35 (laudo de painel NGS)",
    itens=["L35"], lacuna=LAC + "'variant of uncertain significance': zero notas"),
 au("c-oncotype", "A breast tumor's <b>21-gene expression score</b> (Oncotype DX) predicts who will benefit from {{c1::chemotherapy}}, sparing low scores a useless course",
    "R-detalhe", B["B8"], "Perfil de expressão do tumor prevê benefício", 36, "lâmina 36",
    itens=["L36"], lacuna=LAC + "'Oncotype', 'gene expression recurrence score': zero notas"),
 au("c-pgx-def", "People on the same dose differ in response through disease, environment and genotype; the <b>inherited</b> part of this variation is studied by {{c1::pharmacogenetics}}",
    "V-pilar", B["B8"], "Variabilidade de resposta e farmacogenética", 39, "lâmina 39; artigo p. 1; ementa",
    extra="In the US, adverse drug reactions cause over 2 million hospitalizations a year",
    itens=["L39", "A1", "U7"], lacuna=LAC + "'pharmacogenetics': zero notas no AnKing"),
 au("c-pgx-genomics", "Studying <b>one gene</b>'s effect on drug response is pharmacogenetics; studying <b>many genes</b> and their interactions together is {{c1::pharmacogenomics}}",
    "R-detalhe", B["B8"], "Farmacogenética × farmacogenômica", 39, "artigo p. 2",
    itens=["A2"], lacuna=LAC + "'pharmacogenomics': zero notas"),
 au("c-polimorf", "A DNA sequence variant counts as a {{c1::polymorphism}} when it is <u>stable in the population</u> at a frequency of <b>1% or more</b>",
    "A-aula", B["B8"], "Definição de polimorfismo", 40, "artigo p. 2",
    itens=["A3"], lacuna=LAC + "'polymorphism frequency 1%': zero notas"),
 au("c-polimorf-mec", "A <b>polymorphism</b> changes how a drug is handled either by making the protein's {{c1::mRNA}} <u>unstable</u>, so less protein is made, or by changing the protein's shape and activity",
    "A-aula", B["B8"], "Como o polimorfismo muda a proteína", 40, "artigo p. 2; De Nucci p. 13",
    itens=["A4", "U15"], lacuna=LAC + "zero notas que expliquem o efeito do polimorfismo na proteína"),
 au("c-variantes", ORG("<b>Variant types</b> in pharmacogenetics:<br><br>One base changed, the most common: {{c1::single-nucleotide}} polymorphism<br>A few bases added or lost, as the TA repeat of UGT1A1: {{c1::insertion/deletion}}<br>Whole gene duplicated or lost, as CYP2D6 up to 13 copies: {{c1::copy number}} variation"),
    "A-aula", B["B8"], "SNP, indel e CNV", 40, "lâmina 40",
    extra=IMG("l40-variantes"),
    itens=["L40"], lacuna=LAC + "'copy number variation pharmacogenetics': só o card de microarranjo (técnica)"),
 ak("ak-gilbert", 1486522470445, "R-detalhe", B["B8"], "Gilbert: baixa atividade da UGT", 40, "lâmina 40: UGT1A1 (repetição TA)", text="{{c1::Gilbert}} <b>syndrome</b> is due to {{c2::mildly low}} <b>UDP-glucuronosyltransferase</b> activity", itens=["L40"]),
 au("c-beta2", "Carriers homozygous for {{c1::Arg16}} in the <b>β2-adrenergic receptor</b> <u>desensitize more</u> under continuous isoproterenol and respond differently to albuterol",
    "R-detalhe", B["B8"], "Polimorfismo do receptor β2", 40, "artigo p. 6",
    extra="A receptor polymorphism changes the response at the same concentration (pharmacodynamics)",
    itens=["A11"], lacuna=LAC + "'beta2 receptor polymorphism': zero notas"),
 au("c-subgrupo", "Testing new drugs in <b>genetically characterized</b> groups could rescue a drug that failed overall but works in a responsive {{c1::subgroup}}",
    "R-detalhe", B["B8"], "Perspectiva: fármaco para subgrupo genético", 40, "artigo p. 6",
    extra="Validating which genetic markers matter is still the main limit",
    itens=["A12"], lacuna=LAC + "zero notas sobre farmacogenética no desenvolvimento de fármacos"),
 # ── B9 Atividade intrínseca × eficácia clínica (lâmina 41)
 au("c-ativ-efic", "<b>Intrinsic activity</b> is measured {{c1::in vitro}} on the drug–receptor complex, from 0 (antagonist) to 1 (full agonist); <b>clinical efficacy</b> is an outcome measured in people over weeks to years",
    "A-aula", B["B9"], "Atividade intrínseca × eficácia clínica", 41, "lâmina 41",
    itens=["L41"], lacuna=LAC + "'intrinsic activity in vitro clinical efficacy': zero notas"),
]

import json as _json
_FIX = _json.loads((HERE / "revisao-fix.json").read_text(encoding="utf-8"))
_ORGS = ['c-progressao', 'c-quantal', 'c-perda', 'c-fenotipos', 'c-resist-mec', 'c-variantes', 'c-3grupos', 'c-intr-adq']
CARDS = [c for c in CARDS if c["key"] not in ("ak-clonidina", "ak-taqui-aguda", "c-subgrupo", "ak-insulina-down")]
for _c in CARDS:
    if _c["key"] in _FIX:
        _t, _x = _FIX[_c["key"]]
        _c["text"] = ORG(_t) if _c["key"] in _ORGS else _t
        _c["extra"] = _x
    if _c["key"] == "c-pgx-def":
        _c["itens"] = _c["itens"] + ["A12"]
    if _c["key"] == "c-xyz":
        _c["itens"] = _c["itens"] + ["Q-p5q1"]
    if _c["key"] == "c-quantal":
        _c["itens"] = ["L11", "Q-o4"]
    if _c["key"] == "ak-leuprolida":
        _c["text"] = "Continuous (not pulsatile) <b>GnRH analogue</b> exposure <u>internalizes</u> the pituitary gonadotropin-releasing hormone (GnRH) receptors, so leuprolide acts as an {{c1::antagonist}}"
    if _c["key"] == "ak-opioide-toler":
        _c["extra_add"] = "Tolerance is selective by effect: analgesia and euphoria fade, miosis and constipation persist"
DUPLICACAO_REV = {
 "c-janela-escolha": "ganho: aplica a janela à escolha do fármaco (prova 2021, lâmina 10); o associado da aula 01 só a define",
 "c-refrat": "ganho: separa refratariedade de resistência pela origem (paciente × micróbio/tumor); o organizador c-progressao a põe na sequência do receptor",
 "c-pgx-genomics": "ganho: contrasta um gene × muitos; c-pgx-def cobra o genótipo como fator",
 "c-oatp": "ganho: o associado da aula 02 cobra o OATP1B1 pela interação com rifampicina; este pelo polimorfismo *5 do artigo",
}
for _c in CARDS:
    if _c["key"] in DUPLICACAO_REV:
        _c["duplicacao_ok"] = DUPLICACAO_REV[_c["key"]]
REESCRITA_MOTIVOS.setdefault("ak-leuprolida", {})["Text"] = "revisor: frente com lista de quatro fármacos passou a dizer o processo (exposição contínua internaliza o receptor de GnRH); mesma resposta"
REESCRITA_MOTIVOS.setdefault("ak-dessens", {})["Extra"] = "Revisor Mestre A24: linha que separa dessensibilização (receptor) de indução enzimática (tolerância farmacocinética); Extra original preservado"
REESCRITA_MOTIVOS.setdefault("ak-opioide-toler", {})["Extra"] = "acrescentado o porquê (tolerância seletiva por efeito), pedido do revisor; Extra original preservado"
for _c in CARDS:
    if _c["kind"] == "compartilhado":
        _m = "cópia NEBLI viva de outra aula (alterada lá, em correção registrada daquela corrida); associada sem mudar nada nesta aula"
        REESCRITA_MOTIVOS.setdefault(_c["key"], {}).update({"Text": _m, "Extra": _m})
REESCRITA_MOTIVOS.setdefault("ak-gilbert", {})["Extra"] = "crédito da foto (Wikimedia) retirado de baixo da imagem: regra 'sem fonte embaixo'; conteúdo e figuras iguais"
REESCRITA_MOTIVOS.setdefault("ak-ais-lh", {})["Extra"] = "acrescentada a linha do caso clínico 2 (excesso de testosterona aromatizado explica a ginecomastia); Extra original preservado"
finalizar(CARDS, HERE, BUSCA)
for c in CARDS:
    if c["kind"] == "autoral" and not c.get("busca"):
        c["busca"] = BUSCA + "Para este card: " + c.get("lacuna", "")

VERSO = {}
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {
 "u19fd04-l11-quantal.png": "lâmina 11: curvas quantais (% de indivíduos) com ED50, TD50 e LD50",
 "u19fd04-l3-alvos.png": "lâmina 3: pizza de alvos de fármacos registrados (enzimas 47%, GPCR 30%), sem título nem linha da fonte",
 "u19fd04-l6-alosterico.png": "lâmina 6: agonista, inibidor competitivo, ativador e inibidor alostérico e as curvas A+C, A isolado, A+B, A+D",
 "u19fd04-l8-xyz.png": "lâmina 8: curvas X, Y e Z em escala log (X e Z mesmo platô; Y mais baixo e à esquerda de Z)",
 "u19fd04-l10-janela.png": "lâmina 10: porcentagem de pacientes × concentração, com resposta terapêutica, efeitos adversos e janela",
 "u19fd04-l16-amplificacao.png": "lâmina 16: um GPCR ativa várias proteínas G, adenilato ciclases, AMPc e quinases (sem legenda)",
 "u19fd04-l18-arrestina.png": "lâmina 18: receptor ativado, fosforilado pela GRK e mascarado pela proteína de máscara (arrestina)",
 "u19fd04-l19-downreg.png": "lâmina 19: endocitose, endossomo precoce, reciclagem ou endossomo tardio e degradação no lisossomo",
 "u19fd04-l19-taqui-toler.png": "lâmina 19: picos que diminuem a cada dose (taquifilaxia) × queda lenta com doses contínuas (tolerância)",
 "u19fd04-l21-progressao.png": "lâmina 21: receptor ativo → β-arrestina → vesícula internalizada → degradação lisossomal → refratariedade",
 "u19fd04-l23-celula-beta.png": "lâmina 23, recorte do eixo de membrana: α2R → Gi inibe a adenilato ciclase; incretinas → Gs a ativam; AMPc → PKA",
 "u19fd04-l29-enzimas.png": "lâmina 29: contribuição das enzimas no metabolismo (CYP450 73%, UGT 15%, esterase 9%)",
 "u19fd04-l30-fenotipos.png": "lâmina 30: metabolizadores rápidos, intermediários e lentos com a curva em relação ao intervalo terapêutico",
 "u19fd04-l40-variantes.png": "lâmina 40: SNP (TPMT*3A, ABCB1, CYP3A5*3), indels (UGT1A1) e CNV (CYP2D6, GSTM1)",
}
REVISAO = {}
ESCOPO = {"objetivo": "Por que a resposta ao mesmo fármaco varia e se perde: índice terapêutico, regulação do receptor, doença, resistência e farmacogenética",
          "centrais": [(c["alvo"], c["key"]) for c in CARDS if str(c.get("motivo", "")).startswith("V-")],
          "exemplos": [("ganho e perda de função do receptor (casos 1 e 2)", "c-alfa2")],
          "outras_aulas": [("potência, eficácia, agonismo e IT", "01 Introdução e mecanismos"), ("fases do metabolismo, P-gp, CYP2D6", "02 Farmacocinética I")]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
