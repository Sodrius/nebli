# Especificação — UC21 DIC I · Caso 02 Insuficiência cardíaca (texto oficial do caso com 16 páginas = "lâminas").
# Pipeline v20: todo card aponta os itens da lista.json que faz lembrar. Deck-guia da doença do caso (F-20261120-CLAUDE-15):
# visão geral → etiologia → achados explicados → classificação → base fisiológica; AnKing primeiro ("prioriza anking sempre").
import importlib.util as _ilu, pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar

_spec = _ilu.spec_from_file_location("varredura", HERE / "varredura.py"); V = _ilu.module_from_spec(_spec); _spec.loader.exec_module(V)

PIPELINE_VERSAO = 20
REESCRITA_MOTIVOS = {}
SECOES_MOTIVO = "seções First Aid/Pathoma/Sketchy de IC, Frank-Starling, débito, bulhas, troca capilar, aterosclerose e infarto (busca/varredura-anking.json)"
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc21-dic02-20261121a"
SHORT = "dic02"
LESSON = "2026-uc21-dic-02-insuficiencia-cardiaca"
DECK = "NEBLI::UC21::Grandes insuficiências::02 Insuficiência cardíaca"
CRITERIOS = "MEMORY + MODELOS-AUTORAL (Partes A–G) + GUIA-4 + pipeline v20 + PLANO-UC21-DIC, 21/11/2026"
FIGS = ["dic02-ecg-supra-st.png", "dic02-estase-jugular.png", "dic02-frank-starling-curvas.png", "dic02-hipertrofia-concentrica.png",
        "dic02-infarto-peca.png", "dic02-miocardiopatia-dilatada.png", "dic02-miocito-hipertrofico.png", "dic02-placa-coronaria.png",
        "dic02-ruptura-trombose.png", "dic02-rx-cardiomegalia.png", "dic02-sarcomeros-serie-paralelo.png"]
MEDIA = {n: f"img/{n}" for n in FIGS}
BUSCA = ("Três caminhos (20–21/11/2026): 26 seções de recurso do AnKing do tema (181 HY decididos em busca/varredura-anking.json); "
         "palavra e significado em AnKing, Referências Externas e NEBLI vivo para os 41 itens sem HY (busca/semantica.jsonl); "
         "cópias NEBLI vivas da UC03 (Edema 23, Lesão celular 09, Acúmulos 11) entram associadas. ")
EXCLUIDOS = []
FORA_DO_RECORTE = []
IMG = lambda n, w=760: f'<br><br><img src="{n}" style="width:100%;max-width:{w}px;height:auto">'
PT = lambda *pares: "<br><br><b>Em português</b><br>" + "<br>".join(f"{a} = {b}" for a, b in pares)
L = lambda t: "busquei nas 26 seções do tema, por palavra e por significado em AnKing, externos e NEBLI vivo: " + t

COR_DE = {"V": "verde", "A": "azul", "R": "rosa"}

# linhas acrescentadas ao Extra de AnKing que só nomeia o achado: o porquê que o caso pergunta (RELATORIO-ANKING)
EXTRA_ADD = {
 "1471914942128": "Lying flat sends leg and abdominal blood to the chest; the failing LV cannot pump it on, so lung capillary pressure rises",
 "1471914954685": "At night the edema of the legs is reabsorbed, venous return rises and the weak LV pushes the extra volume into the lungs",
 "1471915155178": "Transudate in the interstitium and alveoli closes small airways that pop open in late inspiration, from the bases up",
 "1471915003682": "At 45° a column above the clavicle means high right atrial pressure: the jugular vein opens straight into the RA",
 "1471294366999": "The blood rushes into a dilated ventricle that is already full and its wall vibrates; it is not a stronger contraction",
 "1471915008286": "Hepatic vein pressure distends the liver and stretches Glisson's capsule, which is what hurts",
}

CARDS = []
# ──────────────── AnKing das seções do tema (decisão card a card em busca/varredura-anking.json) ────────────────
for nid, (cod, bloco, slide, alvo, itens) in V.AK.items():
    kw = {"itens": itens}
    if nid in EXTRA_ADD:
        kw["extra_add"] = EXTRA_ADD[nid]
    if nid in V.COPIA:
        CARDS.append(sh(V.COPIA[nid][0][0], COR_DE[cod[0]], bloco, alvo, slide,
                        f"cópia NEBLI viva da mesma nota AnKing HY ({nid}): {alvo}", itens=itens))
    else:
        CARDS.append(ak(f"ak-{nid}", int(nid), cod, bloco, alvo, slide, f"AnKing HY da seção do tema: {alvo}", **kw))
for nid, (bloco, slide, alvo, itens) in V.SH.items():
    CARDS.append(sh(V.COPIA[nid][0][0], "azul", bloco, alvo, slide, f"cópia NEBLI viva da mesma nota AnKing HY ({nid}): {alvo}", itens=itens))

# ──────────────── AnKing fora das seções, achado pela busca por item ────────────────
EXTRA_AK = {
 1470945381155: ("A-aula", "B4", 12, "o segmento ST é o período isoelétrico com o ventrículo todo despolarizado", ["L12a"]),
 1518312689465: ("A-aula", "B7", 5, "cianose periférica = fluxo baixo e extremidades frias", ["L5d", "L8a"]),
 1472078731516: ("A-aula", "B2", 2, "miocardiopatia dilatada = hipertrofia excêntrica, sarcômeros em série", ["F6p18", "L2b"]),
 1576555060493: ("V-prova", "B3", 10, "cicatriz pós-infarto traz IC, trombo mural e arritmia", ["F7p6", "F7p7"]),
 1471899029714: ("V-pilar", "B3", 4, "o infarto começa pelo subendocárdio", ["LV12"]),
 1471461030608: ("A-aula", "B2", 2, "ANP sai do átrio distendido por volume e pressão", ["LV3"]),
 1471461048669: ("A-aula", "B2", 2, "ANP reduz a reabsorção de Na⁺ no ducto coletor", ["LV3"]),
 1471548079484: ("A-aula", "B2", 2, "BNP sai do ventrículo sob tensão", ["LV3"]),
 1475353367528: ("V-prova", "B5", 5, "azotemia pré-renal por fluxo renal baixo na IC", ["LV6", "LV10"]),
 1520708594283: ("R-detalhe", "B3", 4, "a contratilidade some em 60 s de isquemia total", ["LV12"]),
 1509817593491: ("A-aula", "B3", 3, "T. cruzi causa a miocardiopatia dilatada de Chagas", ["F6p19"]),
}
for nid, (cod, bloco, slide, alvo, itens) in EXTRA_AK.items():
    CARDS.append(ak(f"ak-{nid}", nid, cod, bloco, alvo, slide, f"AnKing achado pela busca do item: {alvo}", itens=itens))

SH_EXTRA = [
 (1791169088281, "rosa", "B5", 5, "fígado em noz-moscada na IC direita", ["LV9"]),
 (1792117367771, "azul", "B8", 6, "célula hipóxica faz glicólise anaeróbia e acumula ácido lático", ["PRp10b", "L6a"]),
 (1792117367222, "azul", "B8", 6, "falta de ATP é o que lesa a célula hipóxica", ["PRp10"]),
 (1794532255364, "azul", "B8", 4, "alcalose respiratória vem da hiperventilação, que baixa o CO₂", ["L4c"]),
 (1794532255613, "azul", "B8", 4, "CO₂ baixo reduz o HCO₃⁻ por ação de massa", ["L4c", "F2p16"]),
 (1790972065836, "rosa", "B3", 3, "Chagas: miocardiopatia dilatada, megacólon e megaesôfago", ["F6p19"]),
 (1792238915824, "rosa", "B8", 9, "na radiografia PA o átrio direito forma a borda direita", ["F6p3"]),
 (1792117376722, "azul", "B3", 4, "necrose de coagulação é a do infarto isquêmico", ["F7p7"]),
 (1792117361568, "azul", "B3", 4, "o infarto causa necrose irreversível do miócito", ["F7p7"]),
 (1795144209720, "rosa", "B2", 2, "o átrio guarda grânulos de peptídeo natriurético", ["LV3"]),
 (1792240569916, "azul", "B2", 2, "estiramento e agonistas α-adrenérgicos disparam a hipertrofia", ["F7p8", "F2p3"]),
]
for nid, cor, bloco, slide, alvo, itens in SH_EXTRA:
    CARDS.append(sh(nid, cor, bloco, alvo, slide, f"cópia NEBLI viva achada pela busca do item: {alvo}", itens=itens))

# ──────────────── Autorais: o fio do caso e o que o acervo não tem ────────────────
CARDS += [
 # B2 · o que é IC e como ela se compensa (lâminas 1–2: objetivos e competências do caso)
 au("enchimento-alto", "A <b>failing heart</b> can keep a normal output, but only by raising its {{c1::filling pressure}}, and that back pressure is what congests the lungs and veins",
    "V-pilar", "B2", "a definição de IC que explica a congestão", 1, "Robbins p. 541: a segunda metade da definição de IC",
    extra="Low output = <b>forward</b> failure; congestion = <b>backward</b> failure" + PT(("filling pressure", "pressão de enchimento")),
    itens=["LV1", "LV4"], lacuna=L("o AnKing define IC por congestão e baixa perfusão, nenhum card liga o débito mantido à pressão de enchimento")),
 au("compensacoes", ORG("<b>Heart failure</b> keeps output up by:<br><br>More stretch, more force: {{c1::Frank-Starling}}<br>Thicker or larger chamber: {{c1::remodeling}}<br><u>Norepinephrine</u> and RAAS: {{c1::neurohumoral}} activation"),
    "V-pilar", "B2", "as três compensações da IC", 2, "Robbins p. 541 e aula de veterano MLBG p. 5: as compensações",
    extra="All three help early and raise <b>cardiac work</b> and O₂ use later" + PT(("remodeling", "remodelamento"), ("neurohumoral", "neuro-humoral")),
    itens=["LV2", "F7p5", "F7p3"], lacuna=L("o acervo tem cada compensação solta; nenhum organizador reúne as três")),
 au("descompensa", ORG("A stable <b>heart failure</b> decompensates when load rises or the pump worsens:<br><br>Uncontrolled <u>blood pressure</u>: more {{c1::afterload}}<br>Extra salt or skipped diuretic: more {{c1::preload}}<br>New ischemia or arrhythmia: less {{c1::contractility}}"),
    "A-aula", "B2", "por que uma IC estável descompensa", 1, "objetivo do caso: causas e fatores de descompensação",
    extra="This patient: <b>BP 160 × 110</b> despite treatment" + PT(("afterload", "pós-carga"), ("preload", "pré-carga")),
    itens=["L1a"], lacuna=L("o AnKing de IC aguda traz quadro e conduta, nenhum card liga os desencadeantes à carga ou à bomba")),
 au("sraa-piora", "<b>Chronic</b> sympathetic and RAAS activation worsens heart failure: <u>vasoconstriction</u> raises {{c1::afterload}}, <u>salt retention</u> raises {{c1::preload}}, and wall stress climbs",
    "V-prova", "B2", "por que a compensação neuro-humoral piora a IC", 2, "prova da UC21, questão 26",
    extra="That is why blocking RAAS helps: the response was <b>maladaptive</b>" + PT(("afterload", "pós-carga"), ("preload", "pré-carga")),
    itens=["PRp13", "LV11"], lacuna=L("o AnKing diz que SRAA e ADH pioram o edema, nenhum card dá as duas cargas e a tensão da parede")),
 au("sarcomeros", "<b>Pressure</b> overload adds sarcomeres in {{c1::parallel}}, thickening the wall; <b>volume</b> overload adds them in {{c1::series}}, enlarging the chamber",
    "V-pilar", "B2", "como o estímulo decide o tipo de hipertrofia", 2, "competência 4 e aula de veterano PSG p. 17–18",
    extra="Concentric = parallel; eccentric = series" + IMG("dic02-sarcomeros-serie-paralelo.png") + PT(("in parallel", "em paralelo"), ("in series", "em série")),
    itens=["L2b", "F6p18", "F2p15"], lacuna=L("o AnKing tem a excêntrica em série, nenhum card contrasta os dois arranjos pelo estímulo")),
 au("capilar-nao-acompanha", "In a <b>hypertrophied heart</b> the <u>capillaries do not multiply</u> with the myocytes, so the thick wall becomes {{c1::ischemic}} and fibrosis follows",
    "A-aula", "B2", "por que a hipertrofia acaba falhando", 2, "aula de veterano PSG p. 17 e Robbins p. 541",
    extra="The hypertrophied heart also <b>consumes more O₂</b>" + PT(("ischemic", "isquêmica")),
    itens=["F6p17", "F2p3"], lacuna=L("nenhum card liga hipertrofia a capilar insuficiente e fibrose")),
 au("miocito-nao-divide", "The heart grows by <b>enlarging each myocyte</b> (wider cells, bigger nuclei) because adult cardiomyocytes hardly {{c1::divide}}",
    "A-aula", "B2", "por que o coração cresce por hipertrofia e repara por fibrose", 2, "aula de veterano MLBG p. 9 e PSG p. 17",
    extra="For the same reason an infarct heals as a <b>scar</b>" + IMG("dic02-miocito-hipertrofico.png") + PT(("divide", "se dividir")),
    itens=["F7p9", "F7p7"], lacuna=L("nenhum card explica a hipertrofia pela incapacidade de dividir com a figura do miócito")),
 au("flash-diastolica", "A <b>stiff</b> hypertrophied LV <u>cannot stretch</u>, so extra volume goes straight back to the lungs: the {{c1::flash}} pulmonary edema of diastolic failure",
    "A-aula", "B7", "por que a IC diastólica faz edema súbito", 1, "Robbins p. 544",
    extra="More common in the elderly, women and hypertensives" + PT(("flash pulmonary edema", "edema pulmonar súbito")),
    itens=["LV7", "F6p15"], lacuna=L("o AnKing de disfunção diastólica não fala do edema súbito")),
 au("aguda-cronica", "Heart failure that appears <b>within hours</b> after an infarct or valve rupture, before hypertrophy or fluid retention can develop, is {{c1::acute}} heart failure",
    "A-aula", "B7", "aguda × crônica", 1, "Robbins p. 541",
    extra="<b>Chronic</b> failure builds up over months as compensations take hold" + PT(("acute", "aguda")),
    itens=["LV13"], lacuna=L("o AnKing tem quadro de IC aguda descompensada, nenhum card separa aguda de crônica pelo tempo de compensar")),
 au("fe-40", "An echo ejection fraction of {{c1::40}}% or less classifies heart failure as <b>reduced ejection fraction</b> (normal about 65–70%)",
    "V-pilar", "B7", "o corte da FE reduzida", 10, "laudo do eco do caso e relatório do grupo p. 3",
    extra="EF = stroke volume / end-diastolic volume<br>Diastolic failure keeps the EF <b>preserved</b>",
    itens=["F2p3b", "L10a"], lacuna=L("o AnKing dá a fórmula e a direção da FE, nenhum card dá o corte de 40%")),
 au("dois-starlings", "<b>Starling forces</b> govern fluid exchange across the {{c1::capillary}} wall; the <b>Frank-Starling</b> law links fiber stretch to the force of the ventricle",
    "A-aula", "B6", "não confundir os dois Starling", 2, "competência 3 do caso: “não é a mesma coisa”",
    extra="Edema comes from the first; congestion from the failure of the second" + PT(("capillary", "capilar")),
    itens=["L2a"], lacuna=L("nenhum card contrapõe as duas leis com o mesmo nome")),
 # B1/B3 · o caso e a etiologia (lâminas 3–4)
 au("dor-infarto", "<b>Crushing chest pain</b> over 20 minutes radiating to the <u>left arm</u>, with sweating and nausea, is the classic presentation of acute {{c1::myocardial infarction}}",
    "V-pilar", "B1", "a apresentação típica do infarto", 3, "HMA de 2025 do caso",
    extra="Ischemic visceral pain is referred to the arm dermatomes; sweating and nausea come from the <b>autonomic</b> discharge" + PT(("myocardial infarction", "infarto do miocárdio")),
    itens=["L3a"], lacuna=L("o AnKing equivalente (1471898879429) é Only_Step_2 e fica fora pela regra")),
 au("caso-linha-tempo", "A hypertensive smoker survives an <b>anterior infarct</b>; a year later dyspnea, JVD and leg edema reveal biventricular failure from {{c1::ischemic cardiomyopathy}}",
    "V-pilar", "B1", "a linha do tempo do paciente", 4, "pergunta 1 do caso e relatório do grupo p. 1",
    extra="Infarct → scar → remodeling → low EF → congestion, <b>left then right</b>" + PT(("ischemic cardiomyopathy", "miocardiopatia isquêmica")),
    itens=["F2p1", "L4b"], lacuna=L("o caso é a ligação; nenhum card reconstrói a sequência infarto → IC")),
 au("risco-muito-alto", "A hypertensive patient who has <b>already had an infarct</b> is at {{c1::very high}} cardiovascular risk, whatever his other risk factors",
    "A-aula", "B3", "risco de quem já tem doença cardiovascular", 3, "aula de veterano MLBG p. 15–16 e prova, questão 20",
    extra="Established disease proves atherosclerosis; Framingham scores estimate <b>10-year</b> risk in those without it",
    itens=["F7p16", "F7p15"], lacuna=L("o AnKing tem prevenção com estatina, nenhum card estratifica pelo evento prévio")),
 au("placa-figura", "Coronary cross-section with a thickened <b>intima</b> and a <u>lipid core</u> seen as empty clefts narrowing the lumen: the lesion of {{c1::atherosclerosis}}",
    "A-aula", "B3", "reconhecer a placa coronária", 3, "aula de veterano PSG p. 23 e MLBG p. 10",
    extra="The fat dissolves in processing and leaves <b>clefts</b>" + IMG("dic02-placa-coronaria.png") + PT(("atherosclerosis", "aterosclerose")),
    itens=["F6p23", "F7p10"], lacuna=L("o AnKing descreve a placa em texto, sem a lâmina coronária")),
 au("ruptura-trombo", "<b>Rupture</b> of a coronary plaque exposes <u>subendothelial collagen</u>, and the {{c1::thrombus}} that forms on it occludes the artery and infarcts its territory",
    "V-pilar", "B3", "da placa ao infarto", 4, "aula de veterano PSG p. 24 e pergunta 3 do caso",
    extra="Plaque rupture → thrombosis → occlusion → ischemia → <b>infarct</b>" + IMG("dic02-ruptura-trombose.png") + PT(("thrombus", "trombo")),
    itens=["F6p24", "F2p4"], lacuna=L("o AnKing tem a ruptura (associada da UC03), nenhum card mostra a sequência com a lâmina")),
 au("infarto-peca", "In this <b>ventricular cross-section</b> the yellow, softened area is an acute infarct: necrosis is confined to the {{c1::territory}} of the occluded coronary",
    "A-aula", "B3", "reconhecer o infarto na peça", 4, "aula de veterano PSG p. 25",
    extra="Necrosis starts in the <b>subendocardium</b> and spreads outward over hours" + IMG("dic02-infarto-peca.png") + PT(("myocardial infarction", "infarto do miocárdio")),
    itens=["F6p25"], lacuna=L("nenhum card de infarto com a peça macroscópica")),
 au("recusa-autonomia", "A <b>conscious</b> patient who refuses catheterization during an infarct is informed and persuaded, not overruled; consent may be bypassed only when death is {{c1::imminent}}",
    "R-detalhe", "B9", "autonomia × paternalismo na recusa", 4, "pergunta 12 do caso e relatório do grupo p. 17",
    extra="Brazilian Code of Medical Ethics, art. 31" + PT(("imminent risk of death", "iminente risco de morte")),
    itens=["L4f", "L15b", "F2p17"], lacuna=L("o AnKing tem capacidade de decisão, nenhum card dá o limite do Código de Ética")),
 # B5 · achados explicados (lâminas 4–9)
 au("nicturia", "In heart failure, <b>lying down at night</b> improves kidney perfusion and mobilizes edema, so the patient wakes to urinate: {{c1::nocturia}}",
    "A-aula", "B5", "por que a IC causa nictúria", 5, "queixas do paciente em 2026",
    extra="By day the output goes to muscles and fluid pools in the legs" + PT(("nocturia", "nictúria")),
    itens=["L5a"], lacuna=L("nenhum card de nictúria na IC")),
 au("peso-sodio", "In heart failure a <b>gain of several kilograms</b> before edema is visible reflects retained {{c1::sodium}} and water",
    "A-aula", "B5", "o ganho de peso é líquido", 5, "o paciente ganhou mais de 6 kg em 6 meses",
    extra="RAAS and ADH retain it; weight rises before the <b>pitting</b> appears" + PT(("sodium", "sódio")),
    itens=["L5b"], lacuna=L("o acervo tem edema por retenção de sódio, nenhum card liga ao ganho de peso")),
 au("empachamento", "<b>Right</b> heart failure raises <u>portal pressure</u> and swells the liver and bowel wall, so meals bring early {{c1::fullness}} and nausea",
    "A-aula", "B5", "por que a IC direita causa empachamento", 5, "queixas do paciente em 2026",
    extra="Severe bowel edema can even impair <b>absorption</b>" + PT(("early fullness", "empachamento")),
    itens=["L5c"], lacuna=L("o acervo tem congestão hepática passiva, nenhum card explica o sintoma digestivo")),
 au("ictus", "The cardiac apex is the LV, so a <b>dilated LV</b> pushes the apical impulse {{c1::down and out}}, to the 6th intercostal space lateral to the midclavicular line",
    "A-aula", "B5", "por que o ictus desvia", 5, "exame físico do paciente em 2026",
    extra="Normal: 5th space at the midclavicular line" + PT(("down and out", "para baixo e para fora")),
    itens=["L5g"], lacuna=L("nenhum card de ictus desviado por dilatação do VE")),
 au("congestao-por-lado", ORG("<b>Congestion</b> by failing side:<br><br>Left ventricle backs up into the {{c1::lungs}}<br>Right ventricle backs up into the {{c1::systemic veins}}"),
    "V-pilar", "B5", "IC esquerda × direita pelo território congesto", 10, "pergunta 4 do caso e aula de veterano MLBG p. 2 e 11",
    extra="<b>Left</b>: dyspnea, orthopnea, PND, crackles, S3<br><b>Right</b>: JVD, painful liver, ascites, leg edema" + PT(("systemic veins", "veias sistêmicas")),
    itens=["L10d", "F7p2", "F7p11"], lacuna=L("o AnKing tem os sinais de cada lado, nenhum organizador põe o princípio do território lado a lado")),
 au("estase-figura", "In a patient reclined at <b>45°</b>, a <u>distended neck vein</u> visible above the clavicle shows high right atrial pressure: {{c1::jugular venous distension}}",
    "V-pilar", "B5", "reconhecer a estase jugular", 7, "figura 03 do caso",
    extra="A sign of <b>right</b> heart failure" + IMG("dic02-estase-jugular.png") + PT(("jugular venous distension", "estase jugular")),
    itens=["L7a", "L5e"], lacuna=L("o AnKing nomeia a estase em texto, sem figura")),
 au("edema-sacral", "In a <b>bedridden</b> patient with right heart failure, pitting edema collects over the {{c1::sacrum}} and back, the lowest parts of the body",
    "V-prova", "B6", "onde o edema aparece no acamado", 9, "prova da UC21, 2ª internação: edema dorsal com cacifo",
    extra="Transudate follows <b>gravity</b>: ankles if standing, sacrum if lying" + PT(("sacrum", "sacro")),
    itens=["PRp3", "PRp2"], lacuna=L("o AnKing fala de edema dependente sem dizer onde fica no acamado")),
 au("transudato-exsudato", "Fluid in the alveoli: <b>pneumonia</b> fills them with protein-rich {{c1::exudate}}; <b>heart failure</b> floods them with protein-poor {{c1::transudate}}",
    "V-prova", "B6", "edema alveolar cardiogênico × inflamatório", 8, "prova da UC21, questões 2 e 7",
    extra="Heart failure: normal permeability, high hydrostatic pressure<br>Pneumonia: inflamed, <b>leaky</b> capillary" + PT(("exudate", "exsudato"), ("transudate", "transudato")),
    itens=["PRp5", "PRp8"], lacuna=L("o acervo tem as causas de edema por Starling, nenhum card contrapõe o alvéolo das duas doenças")),
 # B7 · classificar (lâmina 10: pergunta 2)
 au("perfis", ORG("<b>Hemodynamic profile</b> at the bedside:<br><br>Perfusion (capillary refill, pulse, skin): {{c1::warm}} or {{c1::cold}}<br>Congestion (JVD, crackles, edema): {{c2::wet}} or {{c2::dry}}"),
    "V-pilar", "B7", "os dois eixos do perfil hemodinâmico", 10, "pergunta 2 do caso e aula de veterano MLBG p. 21–22",
    extra="This patient: capillary refill 5 s and cyanosis (<b>cold</b>) with JVD, crackles and edema (<b>wet</b>)" + PT(("warm/cold", "quente/frio"), ("wet/dry", "úmido/seco")),
    itens=["F7p21", "F7p22", "L5d"], lacuna=L("o AnKing não traz a classificação à beira do leito")),
 au("quente-umido", "A decompensated patient with <u>JVD, crackles and edema</u> but <b>high blood pressure</b> and normal capillary refill is {{c1::warm and wet}}",
    "V-prova", "B7", "o perfil mais comum, cobrado na prova", 10, "prova da UC21, questão 6",
    extra="Congestion with preserved perfusion: the <b>most common</b> profile" + PT(("warm and wet", "quente e úmido")),
    itens=["PRp7", "F7p22"], lacuna=L("nenhum card aplica o perfil a um paciente")),
 au("nyha", ORG("<b>NYHA class</b> by the effort that brings symptoms:<br><br>No symptoms with ordinary activity: {{c1::I}}<br>Symptoms with less than ordinary activity: {{c1::III}}<br>Symptoms at rest: {{c1::IV}}"),
    "V-pilar", "B7", "as classes funcionais", 10, "pergunta 2 do caso e aula de veterano MLBG p. 14",
    extra="Class II: slight limitation with ordinary effort<br>This patient stopped between floors: <b>class III</b>",
    itens=["F7p14"], lacuna=L("o AnKing diz só que a NYHA mede limitação funcional")),
 au("acc-aha", ORG("<b>Heart failure stage</b> (American College of Cardiology):<br><br>{{c1::B}} = structural disease without symptoms<br>{{c1::C}} = structural disease with symptoms<br>{{c1::D}} = refractory despite treatment"),
    "A-aula", "B7", "os estágios evolutivos", 10, "aula de veterano MLBG p. 17",
    extra="A = risk factors with a normal heart<br>Stages never go back; this patient is stage <b>C</b>",
    itens=["F7p17"], lacuna=L("nenhum card de estágios A–D no acervo")),
 au("framingham", "<b>Framingham criteria</b> diagnose heart failure with {{c1::2}} major criteria, or 1 major plus {{c1::2}} minor",
    "A-aula", "B7", "o critério clínico de IC", 10, "aula de veterano MLBG p. 12",
    extra="<b>Major</b>: PND/orthopnea, JVD, crackles, cardiomegaly, S3, hepatojugular reflux<br><b>Minor</b>: exertional dyspnea, night cough, leg edema, hepatomegaly",
    itens=["F7p12"], lacuna=L("o AnKing tem o refluxo hepatojugular, nenhum card dá a regra de Framingham")),
 au("rx-borda-ve", "On a <b>PA chest x-ray</b> the <u>left heart border</u> is formed mostly by the {{c1::left ventricle}}, so LV dilation pushes the silhouette past half the chest",
    "A-aula", "B8", "ler a cardiomegalia na radiografia", 9, "radiografia do caso e aula de veterano PSG p. 3",
    extra="Cardiothoracic ratio > 0.5 = <b>cardiomegaly</b>" + IMG("dic02-rx-cardiomegalia.png") + PT(("left ventricle", "ventrículo esquerdo")),
    itens=["F6p3", "L9b", "F3p32", "F3p41"], lacuna=L("o NEBLI vivo tem o átrio direito na borda direita; nenhum card dá o VE na borda esquerda com a radiografia")),
 au("hipertrofia-concentrica", "A heart with a very <b>thick LV wall</b> and a small cavity after years of <u>hypertension</u> shows {{c1::concentric}} hypertrophy",
    "V-pilar", "B3", "a marca da hipertensão no coração", 10, "eco do caso (hipertrofia de VE e AE) e aula de veterano PSG p. 20",
    extra="LV wall ≥ 1.3 cm; the stiff wall fills poorly and the <b>left atrium</b> enlarges" + IMG("dic02-hipertrofia-concentrica.png") + PT(("concentric", "concêntrica")),
    itens=["F6p20", "L10c", "F7p8", "F2p3"], lacuna=L("o AnKing liga concêntrica à disfunção diastólica, sem a peça nem a hipertensão do caso")),
 au("dilatada-peca", "A heart with <b>all cavities enlarged</b> and walls of normal or thin thickness has a {{c1::dilated}} cardiomyopathy",
    "A-aula", "B3", "reconhecer a dilatação na peça", 10, "aula de veterano PSG p. 21 e eco do caso (cardiomegalia global)",
    extra="Sarcomeres in <b>series</b>; the heart is heavy even without a thick wall" + IMG("dic02-miocardiopatia-dilatada.png") + PT(("dilated cardiomyopathy", "miocardiopatia dilatada")),
    itens=["F6p21", "F7p6"], lacuna=L("o AnKing descreve a dilatada em texto, sem a peça")),
 # B6 · sal × água, pressão venosa (lâmina 11)
 au("sal-agua", "In heart failure <b>salt</b> worsens edema more than free water: the <u>Na⁺/K⁺ pump</u> keeps Na⁺ {{c1::extracellular}}, so retained salt expands only plasma and interstitium",
    "V-pilar", "B6", "por que sal preocupa mais que água", 11, "pergunta 5c do caso",
    extra="Free water spreads over <b>all compartments</b>, two-thirds inside cells" + PT(("extracellular", "extracelular")),
    itens=["L11a"], lacuna=L("o acervo tem edema por retenção de sódio, nenhum card explica pelo compartimento")),
 au("pressao-venosa", "<b>Venous pressure</b> rises in heart failure because <u>blood dams</u> behind the failing ventricle and the underperfused kidney retains {{c1::salt and water}}",
    "V-pilar", "B6", "por que a pressão venosa sobe", 11, "pergunta 5a do caso",
    extra="Higher venous pressure raises capillary <b>hydrostatic</b> pressure and filtration" + PT(("salt and water", "sal e água")),
    itens=["L11b"], lacuna=L("o AnKing tem o SRAA ativado, nenhum card junta represamento e retenção")),
 # B4 · ECG (lâmina 13: figura B da pergunta 8)
 au("supra-st", "During the <b>plateau</b> the healthy ventricle is all depolarized, but <u>injured myocardium</u> cannot hold that potential, so the {{c1::ST segment}} rises in an acute infarct",
    "V-pilar", "B4", "por que o ST sobe no infarto", 13, "pergunta 8 do caso e relatório p. 11–12",
    extra="Injury current between healthy and ischemic muscle" + IMG("dic02-ecg-supra-st.png") + PT(("ST segment", "segmento ST")),
    itens=["L6b", "F2p12"], lacuna=L("o AnKing diz que o transmural eleva o ST, nenhum card explica pelo platô")),
 # B2 · Frank-Starling no coração que falha (lâmina 14)
 au("plato-starling", "In advanced heart failure the ventricle works on the <b>flat part</b> of a depressed Starling curve, so retained fluid raises only {{c1::congestion}}, not stroke volume",
    "V-prova", "B2", "por que reter mais líquido não ajuda", 14, "pergunta 9 do caso, relatório p. 14 e prova, questão 22",
    extra="Past the optimal fiber length, more stretch adds pressure, not force" + IMG("dic02-frank-starling-curvas.png") + PT(("flat part", "platô")),
    itens=["F2p14", "F3p34", "PRp12"], lacuna=L("o AnKing desloca a curva para baixo, nenhum card fala da parte plana")),
 au("laplace", "By <b>Laplace's law</b>, wall stress rises with pressure and chamber {{c1::radius}} and falls with wall thickness, so hypertrophy brings stress back down",
    "A-aula", "B2", "a lei que liga pressão, dilatação e hipertrofia", 14, "pergunta 10 do caso",
    extra="Dilation and hypertension both raise <b>O₂ demand</b>" + PT(("radius", "raio"), ("wall stress", "tensão da parede")),
    itens=["L14a"], lacuna=L("o AnKing diz que o diâmetro aumenta o consumo de O₂, nenhum card dá a lei de Laplace")),
 # B8 · gasometrias (lâmina 6)
 au("gasometrias", ORG("<b>The two blood gases</b> of this patient:<br><br>Infarct pain and anxiety, pH 7.48, low PCO₂: respiratory {{c1::alkalosis}}<br>Low output a year later, pH 7.30, HCO₃⁻ 16: metabolic {{c1::acidosis}}"),
    "V-pilar", "B8", "ler as duas gasometrias", 6, "pergunta 11 do caso e relatório p. 16",
    extra="The second comes from <b>lactate</b> of hypoperfused tissue; low PCO₂ is the compensation",
    itens=["L4c", "L6a", "F2p16"], lacuna=L("o acervo tem os distúrbios em abstrato, nenhum card lê as gasometrias do caso")),
]

import json as _json
OV = _json.loads((HERE / "extra-override.json").read_text()) if (HERE / "extra-override.json").exists() else {}
for c in CARDS:
    if c["key"] in OV:
        c["fields_override"] = OV[c["key"]]
        c.pop("extra_add", None)
# ──────────────── parecer do revisor único (21/11): correções coladas e faltas da completude ────────────────
_RA = _json.loads((HERE / "revisor-aplicado.json").read_text())
for c in CARDS:
    if c["key"] in _RA["fix"]:
        c["text"], c["extra"] = _RA["fix"][c["key"]]["text"], _RA["fix"][c["key"]]["extra"]
for n in _RA["new"]:
    CARDS.append(au(n["key"], n["text"], n["cod"], n["bloco"], n["alvo"], n["slide"], "falta apontada pelo revisor único: " + n["alvo"],
                    extra=n["extra"], itens=n["itens"], lacuna=L("o revisor achou o item sem card que explique; o acervo só nomeia o achado")))
REESCRITA_MOTIVOS = _json.loads((HERE / "reescrita-motivos.json").read_text()) if (HERE / "reescrita-motivos.json").exists() else {}

import re as _re_ff
_FF = _json.loads((HERE / "formatacao-aplicada.json").read_text())
for c in CARDS:
    if c["key"] in _FF:
        t, x = _FF[c["key"]]
        if t: c["text"] = t
        if x == "__SEM_IMAGEM__": c["extra"] = _re_ff.sub(r'(<br>)*<img[^>]*>', '', c["extra"])
        elif x: c["extra"] = x

_geral_path = HERE / "geral-aplicada.json"
if _geral_path.exists():
    _geral = _json.loads(_geral_path.read_text())
    for c in CARDS:
        if c["key"] in _geral["fix"]:
            ajuste = _geral["fix"][c["key"]]
            c["text"], c["extra"] = ajuste["text"], ajuste["extra"]
    for n in _geral["new"]:
        CARDS.append(au(n["chave"], n["frente"], n["cor"], n["bloco"], n["alvo"], n["slide"],
                        n["motivo"], extra=n["verso"], itens=n["itens"], lacuna=L(n["motivo"])))

finalizar(CARDS, HERE, BUSCA)

VERSO = {}
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {"supra-st": "ganho: o AnKing 1470945381155 define o ST como período isoelétrico; este card explica por que ele sobe no infarto", "rx-borda-ve": "ganho: o AnKing 1471898912568 diz que o VE é a câmara mais infartada; este card lê a borda esquerda na radiografia do paciente", "placa-figura": "ganho: reconhecer a placa coronária na lâmina da aula de veterano; o AnKing 1471811875076 só define aterosclerose em texto"}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {
 "dic02-ecg-supra-st.png": "derivação II do infarto (figura B da pergunta 8): ST acima da linha de base",
 "dic02-estase-jugular.png": "pescoço com a jugular distendida (figura 03 do caso)",
 "dic02-frank-starling-curvas.png": "curvas de Frank-Starling normal, contratilidade aumentada e diminuída (pergunta 9)",
 "dic02-rx-cardiomegalia.png": "radiografia do paciente em 2026: silhueta cardíaca aumentada e trama congesta",
 "dic02-sarcomeros-serie-paralelo.png": "ventrículo normal, dilatado e com hipertrofia concêntrica, com sarcômeros em série e em paralelo",
 "dic02-miocito-hipertrofico.png": "miócitos hipertróficos largos com núcleos grandes e inserto normal",
 "dic02-placa-coronaria.png": "coronária com placa na íntima e fendas de lipídeo",
 "dic02-ruptura-trombose.png": "placa rota com trombose (Masson)",
 "dic02-infarto-peca.png": "corte transversal com área de infarto na parede do VE",
 "dic02-hipertrofia-concentrica.png": "corte com parede do VE espessa e cavidade pequena",
 "dic02-miocardiopatia-dilatada.png": "coração com cavidades dilatadas",
}
REVISAO = {}
ESCOPO = {"objetivo": "insuficiência cardíaca como doença inteira, do infarto à congestão biventricular", "centrais": [["núcleo do caso: falha da bomba, congestão por lado, formas de apresentação e os achados do paciente", "congestiva-x-nao", "hipertensao-endotelio", "troponina-c", "shunt-edema", "troponina-2026", "enchimento-alto", "compensacoes", "sraa-piora", "sarcomeros", "ak-1471811875076", "dor-infarto", "caso-linha-tempo", "ruptura-trombo", "gasometrias", "estase-figura", "transudato-exsudato", "edema-sacral", "fe-40", "congestao-por-lado", "perfis", "quente-umido", "nyha", "hipertrofia-concentrica", "ak-1471289939766", "ak-1471294040253", "sal-agua", "pressao-venosa", "supra-st", "plato-starling"]],
          "exemplos": ["B1"], "outras_aulas": ["UC03 23 Edema", "UC03 09 Lesão celular", "UC02 Histologia 07 Muscular"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
# ordem pela compreensão do mecanismo (revisão geral, F-20261121-CLAUDE-02): ordem.json lista as chaves; as que faltarem vão ao fim na ordem dos slides
if (HERE / "ordem.json").exists():
    _ORD = {k: i for i, k in enumerate(_json.loads((HERE / "ordem.json").read_text()))}
    CARDS.sort(key=lambda c: (_ORD.get(c["key"], 10**6), int(_re.search(r"\d+", c["evid"]).group())))
