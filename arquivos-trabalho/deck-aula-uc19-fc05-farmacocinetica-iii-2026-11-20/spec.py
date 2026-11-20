# Especificação — UC19 05 Farmacocinética III: desenvolvimento de medicamentos, outras vias de administração, ensaios clínicos
# (UC19 P1, Farmacologia; 174 lâminas do Prof. Gilberto De Nucci em três blocos; aula TB 16/11).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar

PIPELINE_VERSAO = 20
REESCRITA_MOTIVOS = {}
REESCRITA_MOTIVOS["ak-poder-n"] = {"Text": "'increased' estava visível na frente ('is increased with increased'); reescrito com a mesma relação"}
REESCRITA_MOTIVOS["ak-meta-limite"] = {"Text": "negrito tirado das lacunas e hífen inicial tirado; mesmo fato"}
REESCRITA_MOTIVOS["ak-confusao-reduzir"] = {"Text": "negrito tirado das lacunas, hífen inicial tirado, lacuna 'Matching / stratification' reduzida a 'Matching'; mesmo fato"}
REESCRITA_MOTIVOS["ak-ocultacao"] = {"Text": "negrito tirado de dentro da lacuna; mesmo fato"}
REESCRITA_MOTIVOS["ak-estratificada"] = {"Text": "negrito tirado de dentro das lacunas; frase encurtada; mesmo fato"}
REESCRITA_MOTIVOS["ak-bloco"] = {"Text": "lacuna de 4 palavras reduzida a 'blocks'; negrito reduzido a 'blocked'; mesmo fato"}
REESCRITA_MOTIVOS["ak-randomizar"] = {"Text": "negrito tirado de dentro das lacunas; mesmo fato"}
REESCRITA_MOTIVOS["ak-vies-proc"] = {"Text": "lacuna de 7 palavras reduzida a 'differences'; negrito fora das lacunas; mesmo fato"}
REESCRITA_MOTIVOS["ak-placebo-cegar"] = {"Text": "negrito tirado de dentro das lacunas; mesmo fato"}
REESCRITA_MOTIVOS["ak-espacador-candida"] = {"Text": "pergunta de resposta composta virou frase com lacuna só em 'spacer' (o item da aula); bochecho fica visível"}
REESCRITA_MOTIVOS["ak-placebo-mensuracao"] = {"Text": "negrito tirado de dentro das lacunas; hífen inicial das linhas tirado; lacuna 'objective and standardized' reduzida a 'objective'"}
REESCRITA_MOTIVOS["ak-tipo1"] = {"Text": "pergunta e lacuna com a explicação '(false positive)' inteira viraram lacuna curta 'Type I'; mesmo fato"}
REESCRITA_MOTIVOS["ak-cegar"] = {"Text": "negrito tirado de dentro da lacuna; mesmo fato"}
REESCRITA_MOTIVOS["ak-f4-quando"] = {"Text": "negrito tirado de dentro da lacuna; mesmo fato"}
REESCRITA_MOTIVOS["ak-f2-quem"] = {"Text": "negrito reduzido à palavra que discrimina ('patients'); mesmo fato"}
REESCRITA_MOTIVOS["ak-f1-quem"] = {"Text": "negrito reduzido: saiu de 'patients with disease of interest' (frase inteira), ficou em 'healthy volunteers'; mesmo fato"}
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc19-fc05-20261120a"
SHORT = "u19fc05"
LESSON = "2026-uc19-farmacologia-05-farmacocinetica-iii"
DECK = "NEBLI::UC19::P1::Farmacologia::05 Farmacocinética III: desenvolvimento, outras vias e ensaios clínicos"
CRITERIOS = "MEMORY + MODELOS-AUTORAL (com Parte F) + GUIA-4 + pipeline v20 + PLANO-FARMACO, 20/11/2026"
_IMGS = {k: f"u19fc05-{k}.png" for k in ("fases", "nao-inferioridade", "im-iv", "baricidade", "nasal", "particulas", "espacador",
                                         "estrato-corneo", "microagulhas", "iontoforese", "kaplan-meier", "simpson", "meta-analise",
                                         "placebo-cirurgia", "fase1-pk", "insulina-inalada")}
MEDIA = {v: f"img/{v}" for v in _IMGS.values()}
IMG = lambda k: f'<img src="{_IMGS[k]}" style="width:100%;max-width:850px;height:auto">'
IMGX = lambda k: "<br><br>" + IMG(k)
PT = lambda s: f"<br><br><b>Em português</b>: {s}"
BUSCA = ("Três caminhos (20/11, depois de congelar a lista): seções B&B/First Aid de ensaios clínicos, viés, randomização, meta-análise, "
         "Bootcamp de entrega de fármacos e SketchyPharm de vias parenterais (busca/secoes); significado em todos os acervos e NEBLI vivo "
         "(busca/semantica.jsonl); cópias vivas das aulas 02-03 (primeira passagem, sublingual, estudo cruzado) e da UC08 (drenagem retal). ")
LAC = "busquei nos três caminhos (seções, palavra-chave e significado, incluindo NEBLI vivo): "
EXCLUIDOS = []
FORA_DO_RECORTE = []
B = {k: k for k in ("B1", "B2", "B3", "B4", "B5", "B6", "B7", "B8")}

CARDS = [
 # ── B1 Etapas do desenvolvimento
 au("c-fases", ORG("<b>Drug development</b>, who is tested:<br><br><u>Healthy</u> volunteers: {{c1::phase I}}<br><u>Few</u> with the disease: {{c1::phase II}}<br><u>Many</u> with the disease: {{c2::phase III}}<br><u>After</u> marketing: {{c2::phase IV}}"),
    "V-pilar", B["B1"], "Fases I a IV por quem é exposto", 2, "lâminas 2 e 5",
    extra="Each phase starts only when the previous one showed enough safety, so exposure grows as the unknown risk shrinks" + IMGX("fases") + PT("fase I a IV"),
    itens=["L2", "U7"], lacuna=LAC + "AnKing tem o objetivo de cada fase em cards separados (entram), não o quadro por quem é exposto"),
 ak("ak-f1-avalia", 1485913667420, "V-hy", B["B1"], "Fase I avalia segurança, toxicidade, PK e PD", 6, "lâminas 6-10", itens=["L6", "L29"]),
 ak("ak-f1-quem", 1485913672021, "V-hy", B["B1"], "Fase I: poucos voluntários sadios ou pacientes", 11, "lâmina 11", duplicacao_ok="ganho: quem participa da fase I; o par ak-f1-avalia cobra o que ela avalia", text="<b>Phase {{c1::I}}</b> of <u>clinical trials</u> uses a small number of <b>healthy volunteers</b> or patients with the disease of interest", itens=["L11"]),
 au("c-fase0", "Before phase I, a <b>phase 0</b> study gives a {{c1::microdose}} to a few healthy volunteers, showing human pharmacokinetics <u>without a drug effect</u>",
    "A-aula", B["B1"], "Fase 0", 5, "lâmina 5",
    extra="The dose is too low to act, so the risk is minimal and molecules with poor human kinetics are dropped early" + PT("microdose"),
    itens=["L5"], lacuna=LAC + "'phase 0', 'microdosing': zero notas"),
 au("c-animais", "Since 2022 the FDA no longer requires <b>animal testing</b> before human trials, accepting validated {{c1::non-animal}} alternatives",
    "R-detalhe", B["B1"], "Fim da exigência de teste em animais", 3, "lâminas 3-4",
    extra="Rodents are still used by the tens of thousands each year in toxicity testing" + PT("métodos sem animais"),
    itens=["L3", "L4"], lacuna=LAC + "'animal testing FDA': zero notas"),
 au("c-substituto", "<b>Accelerated approval</b> can rest on a {{c1::surrogate}} endpoint, a biological measure expected to predict clinical benefit, such as amyloid removal by lecanemab",
    "A-aula", B["B1"], "Desfecho substituto", 4, "lâmina 4",
    extra="Faster approval, but the predicted benefit may never come" + PT("desfecho substituto"),
    itens=["L4"], lacuna=LAC + "'surrogate endpoint': nenhuma nota de AnKing que defina"),
 ak("ak-f2-avalia", 1485913675748, "V-hy", B["B1"], "Fase II: dose, eficácia e efeitos adversos", 34, "lâmina 34", itens=["L34"]),
 ak("ak-f2-quem", 1485913680153, "V-hy", B["B1"], "Fase II: número moderado de pacientes", 34, "lâmina 34", duplicacao_ok="ganho: quem participa da fase II; o par cobra o que avalia", text="<b>Phase {{c1::II}}</b> of <u>clinical trials</u> uses a <i>moderate</i> number of <b>patients</b> with a disease of interest", itens=["L34"]),
 ak("ak-f3-quem", 1485913683821, "V-hy", B["B1"], "Fase III: muitos pacientes randomizados", 41, "lâmina 41", itens=["L41"]),
 ak("ak-f3-avalia", 1485913688921, "V-hy", B["B1"], "Fase III: eficácia contra o padrão", 41, "lâmina 41", duplicacao_ok="ganho: o que a fase III avalia; o par cobra quem participa", itens=["L41"]),
 ak("ak-f4-quando", 1485913693324, "V-hy", B["B1"], "Fase IV: vigilância pós-comercialização", 46, "lâmina 46", text="<b>Phase</b> {{c1::IV}} of <u>clinical trials</u> is the <b>postmarketing surveillance</b> of patients <i>after</i> a treatment is approved", itens=["L46"]),
 ak("ak-f4-avalia", 1485913697186, "V-hy", B["B1"], "Fase IV: efeitos adversos raros ou tardios", 46, "lâmina 46", duplicacao_ok="ganho: o que a fase IV detecta; o par cobra quando ocorre", itens=["L46"]),
 # ── B2 Exemplos de fases
 sh(1794562010061, "azul", B["B2"], "Estudo cruzado: o participante é o próprio controle (aula 03)", 12, "lâminas 12-14: placebo de um lado e fármaco do outro", itens=["L12"]),
 au("c-washout", "Each period of a <b>dose-escalation</b> phase I is separated by a {{c1::washout}}, so the previous dose does not <u>contaminate</u> the next",
    "A-aula", B["B2"], "Escalada de dose com washout", 16, "lâminas 16-20 (lodenafil)",
    extra="Raising the dose step by step lets the trial stop before toxicity" + PT("período de eliminação (washout)"),
    itens=["L16"], lacuna=LAC + "'washout dose escalation': zero notas"),
 au("c-fase1-pk", "This mean <b>plasma curve</b> after a short IV infusion in healthy volunteers is a typical phase I goal: describing the drug's {{c1::pharmacokinetics}}",
    "R-detalhe", B["B2"], "Curva de PK na fase I", 23, "lâminas 21-23 (RSD921)",
    extra=IMG("fase1-pk") + "<br><br>The fall is multi-exponential (log scale): distribution, then elimination" + PT("farmacocinética"),
    itens=["L21"], lacuna=LAC + "zero notas com a curva de fase I"),
 au("c-onco-fase1", "Phase I of <b>cytotoxic anticancer drugs</b> enrolls people with advanced cancer instead of healthy volunteers, because the {{c1::toxicity}} is acceptable only for those who may benefit",
    "A-aula", B["B2"], "Fase I em oncologia", 24, "lâminas 24-28 (RC-3095)",
    extra="The usual rule (healthy volunteers) has this exception" + PT("toxicidade"),
    itens=["L24"], lacuna=LAC + "o AnKing cita 'or patients' sem o porquê"),
 au("c-limiar", "In the <b>BIA 10-2474</b> phase I, single doses were safe but <u>repeated</u> doses of the highest dose caused brain injury: toxicity can appear only above a {{c1::threshold}}",
    "A-aula", B["B2"], "Efeito limiar e doses múltiplas", 32, "lâminas 32-33",
    extra="That is why escalation is cautious and multiple dosing is a separate step" + PT("limiar"),
    itens=["L32"], lacuna=LAC + "'phase I trial tragedy', 'threshold toxicity': zero notas"),
 au("c-nao-inferior", "When an effective therapy already exists, a <b>new drug</b> is accepted if the <u>confidence interval</u> of the difference stays within the pre-set {{c1::non-inferiority}} margin",
    "V-pilar", B["B2"], "Ensaio de não inferioridade", 39, "lâminas 35-40 e 44",
    extra="Placebo would be unethical, so the question becomes whether the new drug is not worse than an acceptable margin" + IMGX("nao-inferioridade") + PT("margem de não inferioridade"),
    itens=["L35", "L43"], lacuna=LAC + "'non-inferiority': zero notas"),
 ak("ak-itt", 1643653359366, "A-step", B["B2"], "Análise por intenção de tratar", 37, "lâminas 37 e 42", itens=["L37"]),
 au("c-itt-pp", "Analyzing <b>everyone</b> in the arm they were <u>randomized</u> to, dropouts included, is {{c1::intention-to-treat}}; analyzing only those who <u>followed the protocol</u> is {{c1::per-protocol}}",
    "V-pilar", B["B2"], "Intenção de tratar × por protocolo", 37, "lâminas 37, 42 e 44",
    extra="Intention-to-treat keeps the randomization and is conservative; non-inferiority should hold in both" + PT("intenção de tratar, por protocolo"),
    duplicacao_ok="ganho: contrasta ITT com PP (a fonte AnKing do PP é Only_Step_2); o AnKing ITT define só um lado",
    itens=["L37"], lacuna=LAC + "o AnKing do 'per-protocol' é Only_Step_2 (não entra); o de ITT entra"),
 au("c-piloto", "A small <b>pilot</b> trial only generates a {{c1::hypothesis}}; confirming it needs larger or pooled trials, as with inhaled heparin in COVID-19",
    "R-detalhe", B["B2"], "Piloto gera hipótese", 47, "lâminas 47-52",
    extra="The pilot suggested benefit; the six-trial meta-trial later confirmed it with enough power" + PT("hipótese"),
    itens=["L47"], lacuna=LAC + "'pilot study': zero notas"),
 # ── B3 Vias de administração
 sh(1794530054747, "verde", B["B3"], "Fatores que limitam a biodisponibilidade oral (aula 03)", 54, "lâminas 54-55", itens=["L54"]),
 sh(1794508491884, "azul", B["B3"], "Primeira passagem intestinal e hepática (aula 02)", 54, "lâmina 55; questão e2", itens=["L54", "Q-e2"]),
 sh(1794530051899, "verde", B["B3"], "Sublingual sem primeira passagem (aula 03)", 56, "lâmina 56; banco p38q2", itens=["L56", "Q-p38q2", "R1"]),
 sh(1794530051647, "azul", B["B3"], "Nitroglicerina sublingual (aula 03)", 56, "lâmina 56", itens=["L56", "R1"]),
 au("c-sublingual-saliva", "Excess saliva can make a person swallow a <b>sublingual</b> tablet, which then behaves like an {{c1::oral}} dose and <u>loses</u> the first-pass advantage",
    "A-aula", B["B3"], "Desvantagem da sublingual", 57, "lâminas 56-57",
    extra="Chronic use also irritates the mucosa" + PT("oral"),
    itens=["L56"], lacuna=LAC + "zero notas sobre desvantagens da sublingual"),
 au("c-sublingual-bucal", "Drugs are absorbed faster <b>under the tongue</b> than from the cheek because the sublingual mucosa is {{c1::thinner}}",
    "A-aula", B["B3"], "Sublingual × bucal", 56, "banco p12q5",
    extra="A thin, highly vascular mucosa lets the drug reach capillaries quickly" + PT("mais fina"),
    itens=["Q-p12q5"], lacuna=LAC + "'buccal sublingual mucosa thickness': zero notas"),
 au("c-sc", "Subcutaneous absorption depends on local blood flow, so it fails in peripheral <b>circulatory failure</b>; repeated injection causes {{c1::lipodystrophy}} and irregular absorption",
    "A-aula", B["B3"], "Subcutânea: desvantagens", 60, "lâminas 58-60; Rang (fluxo local)",
    extra="Self-injection is its strength: better adherence, lower cost, many sites" + PT("lipodistrofia"),
    itens=["L58", "R2", "Q-s2ii"], lacuna=LAC + "'subcutaneous absorption blood flow': AnKing só tem insulina SC (associada da aula 02)"),
 au("c-sc-linfa", "From the <b>subcutaneous</b> tissue, small molecules enter capillaries, while <u>large proteins</u> are absorbed mainly through {{c1::lymphatics}}",
    "A-aula", B["B3"], "Absorção SC por capilar e linfático", 58, "banco p40q3",
    extra="Large molecules cannot cross the capillary wall, but lymphatic capillaries are leaky" + PT("vasos linfáticos"),
    itens=["Q-p40q3"], lacuna=LAC + "'subcutaneous lymphatic absorption': zero notas"),
 au("c-autoadmin", "Of the injectable routes, the one suited to <b>self-administration</b> is the {{c1::subcutaneous}}; intramuscular is painful and needs technique",
    "A-aula", B["B3"], "Via injetável autoadministrável", 58, "apostila p. 19, exercício 6",
    extra="Insulin and heparin are self-injected under the skin" + PT("subcutânea"),
    itens=["A5c"], lacuna=LAC + "zero notas sobre autoadministração"),
 au("c-im", "<b>Intramuscular</b> absorption is faster than subcutaneous because muscle has more {{c1::blood flow}}, and an <u>oily vehicle</u> turns it into a slow-release depot",
    "A-aula", B["B3"], "Intramuscular: rápida e depósito", 61, "lâminas 61-63; apostila p. 11",
    extra="Suitable for irritant drugs; painful and not for self-injection" + PT("fluxo sanguíneo"),
    itens=["L61", "Q-s2ii"], lacuna=LAC + "'intramuscular depot': zero notas no AnKing"),
 au("c-im-iv-curva", "On this curve the <b>IV</b> dose peaks at time zero, while the {{c1::intramuscular}} dose rises to a later peak before both curves merge",
    "V-prova", B["B3"], "Curva IM × IV", 62, "lâmina 62; banco p14q3",
    extra=IMG("im-iv") + "<br><br>Only a route without an absorption phase starts at the maximum" + PT("intramuscular"),
    itens=["L62", "Q-p14q3"], lacuna=LAC + "zero notas com curva por via"),
 au("c-iv", "<b>Intravenous</b> administration has no absorption phase, so concentrations are precise and adjustable, but it also produces high {{c1::peak}} levels within seconds",
    "A-aula", B["B3"], "Endovenosa: vantagens e riscos", 64, "lâminas 64-65; apostila p. 11",
    extra="Some drugs act within the arm-to-tongue time (about 15 s)<br>Irritant drugs cause local thrombosis; infection is a risk" + PT("pico"),
    itens=["L64"], lacuna=LAC + "zero notas sobre vantagens da IV"),
 au("c-inconsciente", "An <b>unconscious</b> person cannot swallow safely, so drugs are given by the {{c1::intravenous}}, subcutaneous or intramuscular route",
    "A-aula", B["B3"], "Vias no paciente inconsciente (organizador: azul pela regra; cai em prova)", 64, "banco p30q4 e p41q4b3; apostila p. 11",
    extra="Parenteral routes also suit drugs destroyed in the gut, such as insulin and heparin" + PT("endovenosa"),
    itens=["Q-p30q4", "Q-p41q4b3", "A5a", "U6"], lacuna=LAC + "zero notas"),
 au("c-arterial", "<b>Intra-arterial</b> chemotherapy concentrates a drug in a tumor only if the tumor's {{c1::extraction}} fraction is high; otherwise it just reaches the systemic circulation",
    "A-aula", B["B3"], "Via arterial depende da extração", 66, "lâminas 66-68",
    extra="It can be combined with embolization and is used for thrombolysis" + PT("fração de extração"),
    itens=["L66"], lacuna=LAC + "'intra-arterial chemotherapy': zero notas"),
 au("c-intracavernosa", "<b>Intracavernous</b> injection is used in severe erectile dysfunction but raises the risk of {{c1::priapism}}",
    "R-detalhe", B["B3"], "Via intracavernosa", 69, "lâmina 69",
    extra="It requires training" + PT("priapismo"),
    itens=["L69"], lacuna=LAC + "zero notas sobre a via"),
 au("c-epidural", "Like the intramuscular route, the <b>epidural</b> route accepts irritant drugs and slow-release {{c1::depot}} formulations",
    "R-detalhe", B["B3"], "Via epidural", 70, "lâminas 70-71",
    extra="Epidural morphine reaches plasma through local vessels; 2 mL or 10 mL gave similar plasma curves" + PT("depósito"),
    itens=["L70"], lacuna=LAC + "zero notas sobre farmacocinética epidural"),
 au("c-intradural", "<b>Spinal</b> (intradural) injection is done below {{c1::L2}}, because the spinal cord ends above it",
    "A-aula", B["B3"], "Raquianestesia abaixo de L2", 72, "lâmina 72",
    extra="Used in obstetric, gynecologic, genitourinary and lower-limb orthopedic procedures" + PT("L2 (segunda vértebra lombar)"),
    itens=["L72"], lacuna=LAC + "o NEBLI tem o espaço epidural (UC07), não o nível da punção"),
 au("c-baricidade", "A <b>spinal anesthetic</b> denser than CSF ({{c1::hyperbaric}}) sinks to the lower side; one less dense ({{c1::hypobaric}}) rises to the upper side",
    "V-pilar", B["B3"], "Baricidade da solução intradural", 73, "lâminas 73-75",
    extra="Gravity moves the solution by its density relative to cerebrospinal fluid (CSF); isobaric stays where injected" + IMGX("baricidade") + PT("hiperbárica, hipobárica"),
    itens=["L73"], lacuna=LAC + "'hyperbaric spinal': ver busca/semantica.jsonl"),
 au("c-bacia", "For <b>hip surgery</b> with the person lying on the <u>healthy side</u>, a {{c1::hypobaric}} spinal solution rises to the operated side on top",
    "V-prova", B["B3"], "Questão da fratura de bacia", 74, "banco p9q3 e p40q3b2",
    extra="The answer recalled by students for this exam question is hypobaric" + PT("hipobárica"),
    duplicacao_ok="ganho: aplica a baricidade ao lado operado (questão de prova); c-baricidade cobra a definição",
    itens=["Q-p9q3", "Q-p40q3b2"], lacuna=LAC + "zero notas"),
 au("c-intraossea", "In <b>pediatric emergencies</b> without venous access, drugs can be given into the <u>bone marrow</u>: the {{c1::intraosseous}} route",
    "A-aula", B["B3"], "Via intraóssea", 76, "lâmina 76",
    extra="The marrow cavity drains into the systemic veins, so absorption is nearly as fast as IV" + PT("intraóssea"),
    itens=["L76"], lacuna=LAC + "ver busca/semantica.jsonl"),
 au("c-peritoneal", "The 1 to 2 m² surface of the <b>peritoneum</b> absorbs drugs and is used in peritoneal {{c1::dialysis}}",
    "R-detalhe", B["B3"], "Via intraperitoneal", 77, "lâmina 77",
    extra="Exchange occurs by diffusion, ultrafiltration and fluid reabsorption" + PT("diálise"),
    itens=["L77"], lacuna=LAC + "zero notas"),
 sh(1790974697781, "azul", B["B3"], "Reto acima da linha pectínea drena para a porta (UC08)", 78, "lâmina 78; apostila p. 12", itens=["L78", "A5b"]),
 sh(1790974698282, "azul", B["B3"], "Canal anal abaixo da linha pectínea drena para a sistêmica (UC08)", 78, "lâmina 78", itens=["L78", "A5b"]),
 au("c-retal", "<b>Rectal</b> administration avoids only part of first-pass metabolism, because the {{c1::superior}} rectal vein still drains to the portal system",
    "A-aula", B["B3"], "Retal evita parte da primeira passagem", 78, "lâminas 78-79; apostila p. 12; Rang",
    extra="Useful with vomiting, dysphagia, sedation and in children (rectal diazepam in status epilepticus)<br>Absorption is irregular" + PT("superior"),
    itens=["L78", "A5b", "R1"], lacuna=LAC + "a cópia AnKing da drenagem retal (UC08) não liga à farmacocinética"),
 au("c-nasal", "<b>Nasal</b> morphine reaches an early, high peak like a short IV infusion, because the nasal {{c1::mucosa}} is thin and richly vascular",
    "R-detalhe", B["B3"], "Via nasal", 80, "lâmina 80",
    extra=IMG("nasal") + PT("mucosa nasal"),
    itens=["L80"], lacuna=LAC + "zero notas"),
 au("c-intratecal", "<b>Intrathecal</b> injection places a drug straight into the CSF, bypassing the {{c1::blood-brain barrier}} (bupivacaine, methotrexate, baclofen)",
    "A-aula", B["B3"], "Intratecal contorna a barreira", 72, "Rang cap. 8",
    extra="A small dose then acts on the central nervous system" + PT("barreira hematoencefálica"),
    itens=["R6"], lacuna=LAC + "zero notas no AnKing"),
 au("c-deposito", "Adding <b>epinephrine</b> to a local anesthetic slows its absorption by local {{c1::vasoconstriction}}, so the effect lasts longer",
    "A-aula", B["B3"], "Retardar a absorção", 61, "Rang cap. 8; De Nucci p. 3",
    extra="Other depots: insulin with protamine or zinc, benzathine penicillin, steroid esters in oil" + PT("vasoconstrição"),
    itens=["R3", "U15"], lacuna=LAC + "ver busca/semantica.jsonl"),
 # ── B4 Pulmonar
 au("c-pulmao-area", "The <b>lung</b> absorbs drugs fast and with first-order kinetics because its <u>surface</u> is huge (about {{c1::80 to 100}} m²), thin and richly perfused",
    "A-aula", B["B4"], "Superfície pulmonar", 81, "lâmina 81",
    extra="It is permeable even to biological products such as insulin" + PT("80 a 100 m²"),
    itens=["L81"], lacuna=LAC + "zero notas"),
 au("c-inalado-dose", "<b>Inhaled</b> drugs act directly on the airways, so a much smaller {{c1::dose}} reaches high local levels with fewer systemic effects",
    "A-aula", B["B4"], "Vantagem da via inalatória", 82, "lâminas 82-83; Rang",
    extra="Used for asthma, lung infections, vaccines and peptides" + PT("dose"),
    itens=["L82", "R5", "U9"], lacuna=LAC + "ver busca/semantica.jsonl"),
 au("c-insulina-inalada", "<b>Normalizing</b> each curve to its own maximum, as in this inhaled insulin graph, hides differences in {{c1::intensity}} between products",
    "R-detalhe", B["B4"], "Leitura crítica da curva normalizada", 84, "lâminas 84-86",
    extra=IMG("insulina-inalada") + "<br><br>Unnormalized data showed inhaled insulin acting more like regular insulin" + PT("intensidade"),
    itens=["L84"], lacuna=LAC + "zero notas"),
 au("c-particulas", "<b>Inhaled particles</b> of about {{c1::1 to 5}} µm reach the bronchioles and alveoli, while <u>larger</u> ones impact in the upper airways",
    "V-pilar", B["B4"], "Tamanho de partícula e deposição", 87, "lâminas 87-88",
    extra="Large particles have inertia and hit the airway branchings" + IMGX("particulas") + PT("1 a 5 micrômetros"),
    itens=["L87"], lacuna=LAC + "ver busca/semantica.jsonl"),
 au("c-dispositivos", ORG("<b>Inhalation devices</b> by driving force:<br><br><u>Pressurized gas</u>: {{c1::nebulizer}}<br><u>Liquid propellant</u>: {{c1::metered-dose}} inhaler<br><u>Dry particles</u>: {{c1::dry powder}} inhaler"),
    "A-aula", B["B4"], "Tipos de inalação", 89, "lâminas 89-93",
    extra="Nebulizers are jet (compressed air) or ultrasonic" + PT("nebulizador, aerossol dosimetrado, inalador de pó seco"),
    itens=["L89"], lacuna=LAC + "zero notas que comparem dispositivos"),
 au("c-espacador", "A {{c1::spacer}} on a <b>metered-dose inhaler</b> traps <u>large particles</u> that would hit the throat, letting the small ones reach the small airways",
    "A-aula", B["B4"], "Espaçador", 96, "lâminas 94-96",
    extra=IMG("espacador") + "<br><br>In the inhaler the propellant turns into gas and aerosolizes the drug" + PT("espaçador"),
    itens=["L94"], lacuna=LAC + "ver busca/semantica.jsonl"),
 # ── B5 Transdérmica
 au("c-estrato", "The main <b>barrier</b> to drug absorption through the skin is the {{c1::stratum corneum}}: dead corneocytes in a lipid matrix ('bricks and mortar')",
    "V-pilar", B["B5"], "Barreira da pele", 97, "lâminas 97-98",
    extra="Drugs cross through the intercellular lipids or through the cells" + IMGX("estrato-corneo") + PT("estrato córneo"),
    itens=["L97"], lacuna=LAC + "ver busca/semantica.jsonl"),
 au("c-adesivo", "<b>Transdermal patches</b> give steady release and avoid first-pass metabolism, but only {{c1::lipid-soluble}} drugs cross intact skin",
    "A-aula", B["B5"], "Adesivo transdérmico", 99, "Rang cap. 8; objetivos p. 4",
    extra="Examples: nicotine, estrogen, testosterone, fentanyl" + PT("lipossolúveis"),
    itens=["R4", "U9"], lacuna=LAC + "ver busca/semantica.jsonl"),
 au("c-tecnologias", ORG("<b>Opening the stratum corneum</b>:<br><br><u>Ultrasound</u> cavitation: {{c1::sonophoresis}}<br><u>Current</u> on ions: {{c1::iontophoresis}}<br><u>Voltage pulses</u>: {{c1::electroporation}}"),
    "A-aula", B["B5"], "Tecnologias transdérmicas", 99, "lâminas 99-110",
    extra="Microneedles and patches complete the list" + PT("sonoforese, iontoforese, eletroporação"),
    itens=["L99"], lacuna=LAC + "'iontophoresis': ver busca/semantica.jsonl"),
 au("c-microagulhas", "{{c1::Microneedles}} cross the <b>stratum corneum</b> but stop short of the <u>dermal nerves</u>, so delivery through them is <u>painless</u>",
    "A-aula", B["B5"], "Microagulhas", 102, "lâminas 102-103",
    extra=IMG("microagulhas") + PT("microagulhas"),
    itens=["L102"], lacuna=LAC + "zero notas"),
 au("c-iontoforese", "In <b>iontophoresis</b> a cationic drug is placed under the {{c1::anode}}, whose same charge repels it into the skin",
    "A-aula", B["B5"], "Iontoforese", 105, "lâmina 105",
    extra=IMG("iontoforese") + "<br><br>Electromigration and electro-osmosis move the drug" + PT("ânodo (eletrodo positivo)"),
    itens=["L105"], lacuna=LAC + "ver busca/semantica.jsonl"),
 # ── B6 Ensaios clínicos
 au("c-cegamento", ORG("<b>Blinding</b>, who does not know the group:<br><br>Participant <u>only</u>: {{c1::single-blind}}<br>Participant and <u>investigator</u>: {{c1::double-blind}}<br>Also the <u>analyst</u>: {{c1::triple-blind}}"),
    "V-pilar", B["B6"], "Tipos de cegamento", 112, "lâmina 112; banco p34q1",
    extra="Whoever knows the group can bias expectation, assessment or analysis" + PT("simples, duplo e triplo-cego"),
    itens=["L112b", "Q-p34q1"], lacuna=LAC + "AnKing diz para que serve o cegamento (entra), não os níveis"),
 ak("ak-cegar", 1495654104234, "A-step", B["B6"], "Cegamento reduz viés de mensuração", 112, "lâmina 112", text="<b>Blinding</b> (the cardinal feature of RCTs) is critical in reducing {{c1::measurement bias}}", itens=["L112b"]),
 ak("ak-placebo-cegar", 1495654208552, "R-detalhe", B["B6"], "Placebo permite cegar", 112, "lâmina 112", text="Using a <u>placebo</u> allows you to {{c1::blind}} the interventions, helping reduce {{c2::measurement}} <b>bias</b> and {{c2::procedure}} <b>bias</b>", itens=["L112"]),
 ak("ak-vies-proc", 1495652147280, "R-detalhe", B["B6"], "Viés de procedimento reduzido por cegamento", 112, "lâmina 112", text="<b>Procedure bias</b> can be reduced by {{c1::blinding}} and by minimizing {{c1::differences}} between groups other than the intervention", itens=["L112"]),
 ak("ak-randomizar", 1495653531015, "A-step", B["B6"], "Randomização previne viés de seleção e confusão", 112, "lâmina 112", text="<b>Randomization</b> is critical in preventing {{c1::selection}} bias and {{c1::confounding}} bias", itens=["L112"]),
 ak("ak-bloco", 1495653627957, "R-detalhe", B["B6"], "Randomização em blocos", 112, "lâmina 112", text="Randomization in a <b>blocked</b> manner, within {{c1::blocks}} of 4-8 subjects, keeps an {{c2::equal}} number of treatment and control subjects throughout the study", itens=["L112"]),
 ak("ak-estratificada", 1495653722860, "R-detalhe", B["B6"], "Randomização estratificada", 112, "lâmina 112", text="Randomization in a <b>stratified</b> manner, within {{c1::strata}}, keeps an {{c2::equal}} balance of treatment and control subjects throughout the study", duplicacao_ok="ganho: estratificada × em blocos são duas formas de randomização com o mesmo objetivo", itens=["L112"]),
 ak("ak-ocultacao", 1495653950550, "R-detalhe", B["B6"], "Ocultação previne viés de seleção", 112, "lâmina 112", text="<b>Concealment</b> is critical in preventing {{c1::selection}} bias", itens=["L112"]),
 ak("ak-cruzado-confusao", 1523210794789, "R-detalhe", B["B6"], "Estudo cruzado elimina confusão", 112, "lâmina 112 (paralelo × cruzado)", itens=["L112"]),
 au("c-daniel", "The <b>Book of Daniel</b> describes an early comparative test: youths fed vegetables and water versus the king's food, compared after {{c1::ten}} days",
    "R-detalhe", B["B6"], "Daniel: comparação antiga", 113, "lâmina 113",
    extra="The vegetable group looked healthier, an early controlled comparison" + PT("dez dias"),
    itens=["L113"], lacuna=LAC + "zero notas"),
 au("c-lind", "<b>Lind</b>'s 1753 trial found citrus best against scurvy, but his boiled citrus syrup later failed because heat destroyed {{c1::vitamin C}}",
    "A-aula", B["B6"], "Lind e o escorbuto", 117, "lâminas 117-118",
    extra="A trial tests the intervention actually given, not its supposed equivalent" + PT("vitamina C"),
    itens=["L117"], lacuna=LAC + "o AnKing tem escorbuto por falta de vitamina C, não o ensaio"),
 au("c-padrao-ouro", "Even the <b>blinded randomized trial</b>, the gold standard, can carry {{c1::systematic}} error from its design, outcome or analysis",
    "A-aula", B["B6"], "RCT não está acima de crítica", 119, "lâmina 119",
    extra="Randomization and blinding control some biases, not all" + PT("erro sistemático (viés)"),
    itens=["L119"], lacuna=LAC + "zero notas"),
 au("c-km", "On a <b>Kaplan-Meier</b> curve, a participant who leaves without the event is {{c1::censored}}: counted while followed, not as an event",
    "A-aula", B["B6"], "Kaplan-Meier e censura", 123, "lâminas 122-123 e 43",
    extra=IMG("kaplan-meier") + "<br><br>Curves are compared with the log-rank test" + PT("censurado"),
    itens=["L122", "L43"], lacuna=LAC + "ver busca/semantica.jsonl"),
 au("c-evidencia", "<b>Evidence-based medicine</b> is only valid if the evidence is {{c1::complete}}, because <u>unpublished</u> negative studies bias the pooled result",
    "A-aula", B["B6"], "Evidência completa", 127, "lâmina 127",
    extra="If only positive studies appear, the pooled evidence favors the treatment" + PT("completa"),
    itens=["L127"], lacuna=LAC + "ver busca/semantica.jsonl"),
 # ── B7 Armadilhas de interpretação
 au("c-multiplas", "Testing <b>many hypotheses</b> at p < 0.05 produces chance 'significant' results, about one in every {{c1::20}} tests, as with astrological signs and hospital admissions",
    "V-pilar", B["B7"], "Comparações múltiplas", 115, "lâminas 114-116",
    extra="Each sign had diagnoses with p < 0.05 that vanished in the validation cohort" + PT("um em cada 20"),
    itens=["L114"], lacuna=LAC + "ver busca/semantica.jsonl"),
 au("c-patrocinio", "In <b>industry-sponsored</b> head-to-head antipsychotic trials, the {{c1::sponsor's}} drug usually wins, so each drug 'beats' the next in a circle",
    "A-aula", B["B7"], "Viés de patrocínio", 126, "lâminas 120-126",
    extra="Dose, outcome and population can be chosen to favor whoever pays" + PT("do patrocinador"),
    itens=["L120"], lacuna=LAC + "zero notas"),
 au("c-simpson", "Option A did better for both <b>small and large</b> kidney stones yet worse overall, because it was used more on <u>large stones</u>: {{c1::Simpson's}} paradox",
    "V-pilar", B["B7"], "Paradoxo de Simpson", 131, "lâminas 128-131",
    extra=IMG("simpson") + "<br><br>A confounder unevenly spread between groups reverses the pooled result; compare within strata" + PT("paradoxo de Simpson"),
    itens=["L128"], lacuna=LAC + "'Simpson paradox': zero notas"),
 ak("ak-confusao", 1495652212001, "A-step", B["B7"], "Viés de confusão", 128, "lâminas 128-131", itens=["L128"]),
 ak("ak-confusao-reduzir", 1495652337054, "A-step", B["B7"], "Como reduzir confusão", 128, "lâminas 128-131", text="<u>Confounding bias</u> is reduced by <b>randomization</b> and also by:<br><br>{{c1::Matching}} or stratification of exposure groups<br>{{c1::Crossover}} designs<br>{{c1::Restriction}} of characteristics", itens=["L128"]),
 au("c-meta-poder", "<b>Five trials</b> with p > 0.20 each can give a summary p < 0.02 when pooled in a meta-analysis, because pooling raises statistical {{c1::power}}",
    "V-pilar", B["B7"], "Meta-análise aumenta o poder", 133, "lâminas 132-134",
    extra=IMG("meta-analise") + "<br><br>A small effect missed by each trial becomes detectable" + PT("poder estatístico"),
    itens=["L132"], lacuna=LAC + "AnKing define meta-análise (entra), não o ganho de poder"),
 ak("ak-meta-def", 1526260823854, "A-step", B["B7"], "Definição de meta-análise", 132, "lâmina 132", itens=["L132"]),
 ak("ak-meta-forca", 1526260945147, "R-detalhe", B["B7"], "Meta-análise aumenta a força da evidência", 132, "lâmina 132", itens=["L132"]),
 ak("ak-meta-limite", 1526261008364, "A-step", B["B7"], "Limites da meta-análise", 137, "lâminas 137-138", text="<b>Meta-analyses</b> are limited by:<br><br>{{c1::Quality}} of individual studies<br>Bias in study {{c1::selection}}", itens=["L137"]),
 ak("ak-poder", 1489634191520, "A-step", B["B7"], "Poder = 1 − β", 174, "lâmina 174", itens=["L174"]),
 ak("ak-poder-n", 1489634219015, "R-detalhe", B["B7"], "Poder aumenta com o tamanho da amostra", 174, "lâmina 174", text="The <b>power</b> of a study rises with a {{c1::larger}} sample size", itens=["L174", "L132"]),
 au("c-heterogeneidade", "<b>Pooling raw data</b> from different studies without stratifying by study can reverse the effect; the differences between studies, the {{c1::heterogeneity}}, must be analyzed",
    "A-aula", B["B7"], "Meta-análise mal feita", 137, "lâminas 137-138 (circuncisão e HIV)",
    extra="The crude pooled odds ratio of 1.06 became 1.43 when stratified by study" + PT("heterogeneidade"),
    itens=["L137"], lacuna=LAC + "zero notas"),
 au("c-efetividade", "<b>Real-world</b> studies measure {{c1::effectiveness}} in usual practice, whereas randomized trials measure efficacy under ideal conditions",
    "A-aula", B["B7"], "Efetividade × eficácia", 135, "lâminas 135-136",
    extra="Adherence and ordinary patients can shrink the trial effect" + PT("efetividade"),
    itens=["L135"], lacuna=LAC + "ver busca/semantica.jsonl"),
 au("c-conflito", "Drug and device <b>companies</b> paid US physicians about $13 billion in 2024, a source of {{c1::conflict}} of interest",
    "R-detalhe", B["B7"], "Conflito de interesse", 148, "lâminas 148-149",
    extra="Prescription drug advertising cost another $10 billion" + PT("conflito de interesse"),
    itens=["L148"], lacuna=LAC + "zero notas"),
 au("c-ioannidis", "A <b>published finding</b> is less likely to be true when studies are {{c1::small}}, effects are modest, many relations are tested and financial interest is high",
    "A-aula", B["B7"], "Ioannidis", 174, "lâmina 174",
    extra="Each factor raises the share of false positives and bias" + PT("pequenos"),
    itens=["L174"], lacuna=LAC + "zero notas"),

 ak("ak-tipo1", 1489633959231, "A-step", B["B7"], "Erro tipo I = falso positivo", 114, "lâminas 114-116: comparações múltiplas",
    text="What <u>type of error</u> states that there is <b>an effect</b> when none exists?<br><br>{{c1::Type I}} error (false positive)", itens=["L114"]),
 ak("ak-alfa", 1489634100393, "A-step", B["B7"], "α = probabilidade do erro tipo I", 114, "lâminas 114-116", itens=["L114"]),
 ak("ak-publicacao", 1495652473199, "R-detalhe", B["B6"], "Viés de publicação", 127, "lâmina 127", itens=["L127"]),
 ak("ak-placebo-mensuracao", 1495651409544, "R-detalhe", B["B8"], "Placebo e métodos objetivos reduzem viés de mensuração", 139, "lâminas 139-147",
    text="<u>Measurement bias</u> can be reduced by:<br><br>Using a(n) {{c1::placebo}} <b>group</b><br>Using {{c1::objective}} and standardized methods of <u>data collection</u>", itens=["L139"]),
 ak("ak-espacador-candida", 1523302344176, "R-detalhe", B["B4"], "Espaçador e bochecho evitam candidíase oral", 96, "lâmina 96: espaçador",
    text="To prevent <b>oral thrush</b> after inhaled corticosteroids, use a {{c1::spacer}} and <u>rinse the mouth</u>", duplicacao_ok="ganho: consequência clínica do espaçador (menos deposição na orofaringe); c-espacador cobra o mecanismo", itens=["L94"]),
 ak("ak-benzatina", 1503601179202, "R-detalhe", B["B3"], "Penicilina benzatina IM (depósito)", 61, "Rang: sal pouco solúvel prolonga a ação", itens=["R3"]),
 # ── B8 Placebo
 au("c-cirurgia-placebo", "<b>Arthroscopy</b> for knee osteoarthritis and partial meniscectomy for degenerative tears did no better than {{c1::placebo}} surgery with skin incisions only",
    "A-aula", B["B8"], "Cirurgia placebo", 145, "lâminas 139-147 e 150-160",
    extra=IMG("placebo-cirurgia") + "<br><br>Without a sham arm, the improvement would have been credited to the operation" + PT("placebo"),
    itens=["L139", "L150"], lacuna=LAC + "zero notas"),
 au("c-placebo-injecao", "In osteoarthritis trials, a <b>placebo</b> given by {{c1::injection}} relieves pain more than a placebo pill",
    "A-aula", B["B8"], "Via do placebo muda o efeito", 162, "lâminas 161-164",
    extra="Placebo also beat no treatment, so the effect is not only natural history" + PT("injeção"),
    itens=["L161"], lacuna=LAC + "zero notas"),
 au("c-diclofenaco", "In knee osteoarthritis in primary care, <b>diclofenac</b> relieved pain no better than {{c1::paracetamol}} and caused more adverse effects",
    "R-detalhe", B["B8"], "Comparação com ativo", 166, "lâminas 165-168",
    extra="Comparing with an active drug asks whether the stronger option is worth its extra risk" + PT("paracetamol"),
    itens=["L165"], lacuna=LAC + "zero notas"),
 au("c-placebo-aberto", "In chronic low back pain, an {{c1::open-label}} <b>placebo</b>, given while telling participants it is a placebo, still reduced pain and disability",
    "A-aula", B["B8"], "Placebo aberto", 171, "lâminas 169-173",
    extra="The ritual and expectation act even without deception" + PT("placebo aberto"),
    itens=["L169"], lacuna=LAC + "zero notas"),
]

import json as _json
_R = _json.loads((HERE / "revisao-fix.json").read_text(encoding="utf-8"))
_RET = {"c-daniel", "c-conflito", "c-evidencia", "c-animais", "sh-1794562010061"}
CARDS = [c for c in CARDS if c["key"] not in _RET]
def _org(t):
    if t.startswith('<div data-nebli-organizacao="true">'):
        return ORG(t[len('<div data-nebli-organizacao="true">'):-len('</div>')])
    return t
for _c in CARDS:
    if _c["key"] in _R["fix"]:
        _t, _x = _R["fix"][_c["key"]]
        _c["text"] = _org(_t); _c["extra"] = _x + "<br><br>"
    if _c["key"] == "ak-publicacao":
        _c["extra_add"] = "Evidence-based medicine is only valid when the evidence is complete, negative and unpublished studies included"
        _c["itens"] = ["L127"]
    if _c["key"] == "c-lind":
        _c["extra"] = "A trial tests the intervention actually given, not its supposed equivalent<br>An older comparison: Daniel's vegetable diet versus the king's food" + PT("vitamina C")
        _c["itens"] = ["L117", "L113"]
    if _c["key"] == "c-patrocinio":
        _c["itens"] = _c["itens"] + ["L148"]
    if _c["key"] == "c-im-iv-curva":
        _c["itens"] = list(dict.fromkeys(_c["itens"] + ["Q-p14q3"]))
    if _c["key"] == "c-nasal":
        _c["duplicacao_ok"] = "ganho: compara o pico nasal com a infusão; c-im-iv-curva lê a curva da via sem absorção"
    if _c["key"] == "c-inalado-dose":
        _c["duplicacao_ok"] = "ganho: a via inalatória escapa da primeira passagem; c-sublingual-saliva cobra a perda quando o comprimido é engolido"
_NEWDEF = {
 "c-f1-pergunta": ("A-aula", "B1", "O que a fase I avalia", 7, "lâminas 6-8", ["L6"]),
 "c-f1-naolinear": ("R-detalhe", "B1", "Farmacocinética da fase I", 9, "lâmina 9", ["L6"]),
 "c-registro": ("A-aula", "B1", "Fase III sustenta o registro; fase II prova de conceito", 41, "lâminas 34 e 41", ["L34", "L41"]),
 "c-oral-curva": ("A-aula", "B3", "Curva oral: pico tardio e menor", 54, "lâmina 54; banco p14q3", ["L54"]),
 "c-absorcao-local": ("A-aula", "B3", "Lipossolubilidade e fluxo na absorção", 59, "objetivo FC s2ii; Rang cap. 8", ["Q-s2ii"]),
 "c-nao-clinico": ("A-aula", "B1", "Etapa não clínica", 2, "lâminas 2-5", ["L2", "L3", "L4"]),
 "c-classif-ensaios": ("A-aula", "B6", "Classificação dos ensaios", 112, "lâmina 112", ["L112"]),
 "c-lado-placebo": ("R-detalhe", "B2", "Fase I tópica: fármaco de um lado, placebo do outro", 12, "lâminas 12-14", ["L12"]),
}
for _k, (_cod, _b, _alvo, _sl, _mot, _it) in _NEWDEF.items():
    _t, _x = _R["new"][_k]
    CARDS.append(au(_k, _org(_t), _cod, B[_b], _alvo, _sl, _mot, extra=_x + "<br><br>", itens=_it,
                    lacuna=LAC + "item apontado pelo revisor; AnKing sem o recorte da aula"))
CARDS += [
 ak("ak-erro-ii", 1489634064968, "A-step", B["B7"], "Erro tipo II (falso negativo)", 174, "lâmina 174: poder = 1 − β",
    text="Stating there is <b>no effect</b> when one does exist is a {{c1::type II}} error (false negative)", itens=["L174"]),
 ak("ak-beta", 1489634163206, "A-step", B["B7"], "β = probabilidade do erro tipo II", 174, "lâmina 174 usa 1 − β", itens=["L174"]),
 ak("ak-ic-nulo", 1523154017600, "A-step", B["B7"], "IC sem o valor nulo = significativo", 132, "lâminas 132-138 (OR com IC)", itens=["L132"]),
 sh(1794225824498, "azul", B["B3"], "Punção lombar entre L3 e L5 (UC07)", 72, "lâmina 72: abaixo de L2", itens=["L72"]),
]
REESCRITA_MOTIVOS["ak-publicacao"] = {"Extra": "acrescentada a linha do card retirado c-evidencia (lâmina 127: MBE só vale com evidência completa), que repetia este"}
REESCRITA_MOTIVOS["ak-erro-ii"] = {"Text": "pergunta virou afirmação e a resposta saiu de 4 palavras para 'type II' (cloze curto); mesmo fato"}
for _c in CARDS:
    if _c["kind"] == "compartilhado":
        _m = "cópia NEBLI viva de outra aula (alterada lá, em correção registrada daquela corrida); associada sem mudar nada nesta aula"
        REESCRITA_MOTIVOS.setdefault(_c["key"], {}).update({"Text": _m, "Extra": _m})
finalizar(CARDS, HERE, BUSCA)
for c in CARDS:
    if c["kind"] == "autoral" and not c.get("busca"):
        c["busca"] = BUSCA + "Para este card: " + c.get("lacuna", "")

VERSO = {}
DUPLICACAO = {}
IMAGENS_VISTAS = {
 "u19fc05-fases.png": "lâmina 5: testes não clínicos e fases 0 a IV com o público de cada fase",
 "u19fc05-nao-inferioridade.png": "lâmina 44: desfecho primário com IC 95% por protocolo e por intenção de tratar contra a margem de não inferioridade (-16,8%)",
 "u19fc05-im-iv.png": "lâmina 62: meloxicam 15 mg IM (triângulo) × IV (círculo); pico IV no tempo zero, IM sobe e se junta",
 "u19fc05-baricidade.png": "lâmina 74: nível sensitivo no membro operado e não operado com solução hiper, hipo e isobárica",
 "u19fc05-nasal.png": "lâmina 80: morfina em infusão IV de 30 min (A) e nasal com quitosana (B)",
 "u19fc05-particulas.png": "lâmina 87: árvore brônquica com níveis de deposição por tamanho de partícula (10, 6, 3, 1 µm)",
 "u19fc05-espacador.png": "lâmina 96: inalador dosimetrado com espaçador e partículas grandes retidas na câmara",
 "u19fc05-estrato-corneo.png": "lâmina 98: modelo tijolos e argamassa do estrato córneo, vias intercelular e transcelular",
 "u19fc05-microagulhas.png": "lâmina 103: microagulhas atravessando o estrato córneo até a epiderme viva, sem chegar à derme",
 "u19fc05-iontoforese.png": "lâmina 105: fonte de corrente, ânodo e cátodo sobre a pele, fármaco empurrado em direção ao vaso",
 "u19fc05-kaplan-meier.png": "lâmina 123: curva de Kaplan-Meier de tempo sem recaída com sujeitos censurados (risperidona × quetiapina)",
 "u19fc05-simpson.png": "lâmina 131: tabela dos cálculos renais por tamanho e no total (paradoxo de Simpson)",
 "u19fc05-meta-analise.png": "lâmina 133: cinco ensaios com p 0,265 e sumário com p 0,013 (forest plot)",
 "u19fc05-placebo-cirurgia.png": "lâmina 145: escore de dor após desbridamento, lavagem e placebo, curvas sobrepostas por 2 anos",
 "u19fc05-fase1-pk.png": "lâmina 23: concentração plasmática média do RSD921 após infusão IV curta em 18 voluntários (escala log)",
 "u19fc05-insulina-inalada.png": "lâmina 84: perfis de ação da insulina inalada (Exubera) × análogo rápido × regular SC, normalizados ao máximo",
}
REVISAO = {}
ESCOPO = {"objetivo": "Fases do desenvolvimento, vias de administração e leitura crítica de ensaios clínicos",
          "centrais": [(c["alvo"], c["key"]) for c in CARDS if str(c.get("motivo", "")).startswith("V-")],
          "exemplos": [("ensaios do professor (dapaconazol, lodenafil, heparina)", "c-nao-inferior")],
          "outras_aulas": [("primeira passagem e sublingual", "02-03 Farmacocinética I-II")]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
