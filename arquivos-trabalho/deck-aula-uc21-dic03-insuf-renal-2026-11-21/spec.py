# Especificação — UC21 DIC I · Caso 03 Insuficiência renal (texto oficial do caso com 13 páginas = "lâminas").
# Deck-guia (F-20261120-CLAUDE-15) com visão geral do mecanismo e comparações em cada eixo (F-20261121-CLAUDE-01); AnKing primeiro.
import importlib.util as _ilu, json as _json, pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar

_s = _ilu.spec_from_file_location("varredura", HERE / "varredura.py"); V = _ilu.module_from_spec(_s); _s.loader.exec_module(V)
COPIA = _json.loads((HERE / "busca" / "copias-nebli.json").read_text())

PIPELINE_VERSAO = 20
SECOES_MOTIVO = "seções First Aid de glomerulopatias, nefrítica, nefrótica, barreira, TFG, SRAA, LES, lesão renal aguda, falência renal e excreção de ácido"
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc21-dic03-20261121a"
SHORT = "dic03"
LESSON = "2026-uc21-dic-03-insuficiencia-renal"
DECK = "NEBLI::UC21::Grandes insuficiências::03 Insuficiência renal"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20 + PLANO-UC21-DIC (visão geral e comparações), 21/11/2026"
FIGS = ["dic03-face-eritema.png", "dic03-maos-raynaud.png", "dic03-if-glomerulo.png", "dic03-he-glomerulo.png", "dic03-nefron.png", "dic03-barreira.png",
        "dic03-gnda-he.png", "dic03-humps.png", "dic03-hemacias-dismorficas.png", "dic03-acidez-distal.png", "dic03-creatinina-tfg.png"]
MEDIA = {n: f"img/{n}" for n in FIGS}
BUSCA = ("Três caminhos (21/11/2026): 24 seções do AnKing do tema (167 HY decididos em busca/varredura-anking.json, detalhe numérico fora pelo pedido de Davi); "
         "palavra e significado para os itens sem HY (busca/semantica.jsonl); cópias NEBLI vivas entram associadas. ")
EXCLUIDOS = []
FORA_DO_RECORTE = []
IMG = lambda n, w=760: f'<br><br><img src="{n}" style="width:100%;max-width:{w}px;height:auto">'
FIG = lambda n, w=760: f'<img src="{n}" style="width:100%;max-width:{w}px;height:auto"><br>'
PT = lambda *pares: "<br><br><b>Em português</b><br>" + "<br>".join(f"{a} = {b}" for a, b in pares)
L = lambda t: "busquei nas 24 seções do tema, por palavra e por significado em AnKing, externos e NEBLI vivo: " + t
COR_DE = {"V": "verde", "A": "azul", "R": "rosa"}

CARDS = []
for nid, (cod, bloco, slide, alvo, itens) in V.AK.items():
    if nid in COPIA:
        CARDS.append(sh(COPIA[nid], COR_DE[cod[0]], bloco, alvo, slide, f"cópia NEBLI viva da mesma nota AnKing HY ({nid}): {alvo}", itens=itens))
    else:
        CARDS.append(ak(f"ak-{nid}", int(nid), cod, bloco, alvo, slide, f"AnKing HY da seção do tema: {alvo}", itens=itens))
EXTRA_AK = {
 1488418582332: ("A-aula", "B1", 3, "Raynaud = vasoespasmo arteriolar ao frio ou estresse", ["L3e"]),
 1474686460035: ("A-aula", "B8", 12, "AINE corta as prostaglandinas que dilatam a arteríola aferente", ["F2p22", "L12b"]),
}
for nid, (cod, bloco, slide, alvo, itens) in EXTRA_AK.items():
    CARDS.append(ak(f"ak-{nid}", nid, cod, bloco, alvo, slide, f"AnKing achado pela busca do item: {alvo}", itens=itens))
for nid, cor, bloco, slide, alvo, itens in [
 (1791667096437, "azul", "B3", 9, "C5b com C6–C9 forma o complexo de ataque à membrana", ["F5p24"]),
 (1791667096563, "azul", "B3", 9, "o complexo de ataque mata por poro e lise osmótica", ["F5p24"]),
 (1795123624393, "azul", "B2", 1, "rim libera eritropoetina quando o O₂ cai", ["F5p17"]),
]:
    CARDS.append(sh(nid, cor, bloco, alvo, slide, f"cópia NEBLI viva achada pela busca do item: {alvo}", itens=itens))

CARDS += [
 # B2 · o rim normal (lâminas 1 e 8)
 au("hormonios-rim", "Besides filtering, the <b>kidney</b> makes renin (pressure), {{c1::erythropoietin}} (red cells) and {{c1::calcitriol}} (calcium)",
    "A-aula", "B2", "o rim como órgão endócrino", 1, "objetivo do caso e aula de veterano p. 8 e 17",
    extra="That is why chronic kidney failure brings <b>anemia</b> and bone disease" + PT(("erythropoietin", "eritropoetina"), ("calcitriol", "calcitriol, vitamina D ativa")),
    itens=["L1a", "F5p8", "F5p17"], lacuna=L("o AnKing tem cada hormônio solto; nenhum card reúne as funções endócrinas do rim")),
 au("numeros-filtracao", "The kidneys filter about {{c1::180}} L of plasma a day and excrete only 1–2 L of urine, so the <b>tubules</b> reabsorb about 99%",
    "A-aula", "B2", "a escala da filtração", 8, "pergunta 1b do caso e aula de veterano p. 10",
    extra="GFR about 120 mL/min; the kidneys get about <b>20%</b> of cardiac output",
    itens=["L8b", "F2p1", "F5p10"], lacuna=L("o AnKing dá a TFG normal, não o volume diário filtrado nem a fração reabsorvida")),
 au("volume-nao-mede", "A kidney can still pass 2 L of urine a day while barely filtering, because <b>urine volume</b> depends on <u>tubular reabsorption</u>, not on {{c1::clearance}} of wastes",
    "A-aula", "B2", "diurese preservada não prova função", 8, "pergunta 1c do caso",
    extra="A damaged tubule stops concentrating, so water keeps flowing while creatinine accumulates" + PT(("clearance", "depuração")),
    itens=["L8c"], lacuna=L("nenhum card separa volume urinário de depuração")),
 au("nefron", ORG("<b>Nephron</b> segments in order:<br><br>Filters the plasma: {{c1::glomerulus}}<br>Reabsorbs two-thirds of the filtrate: {{c1::proximal tubule}}<br>Concentrates the urine: {{c2::loop of Henle}}<br>Fine-tunes Na⁺ under aldosterone: {{c2::distal tubule}}"),
    "V-pilar", "B2", "o néfron e o papel de cada segmento", 8, "pergunta 2a do caso e aula de veterano p. 3–4",
    extra="The afferent arteriole brings blood in and the efferent takes it out, keeping filtration pressure" + IMG("dic03-nefron.png") + PT(("loop of Henle", "alça de Henle"), ("distal tubule", "túbulo distal")),
    itens=["F2p2", "F5p4", "F5p9", "F5p12", "F5p3"], lacuna=L("o AnKing tem números por segmento, nenhum organizador do néfron")),
 au("barreira", ORG("<b>Glomerular filtration barrier</b>, from blood to urine:<br><br>Pores that let water and solutes through: fenestrated {{c1::endothelium}}<br>Negative charge that repels albumin: {{c1::basement membrane}}<br>Slit diaphragms as the final size filter: {{c1::podocytes}}"),
    "V-pilar", "B2", "as três camadas da barreira e o critério de cada uma", 8, "pergunta 2b do caso e prova, questão 30",
    extra="Basement membrane = lamina rara interna, lamina densa, lamina rara externa<br>Mesangium supports the tuft but is not part of the barrier" + IMG("dic03-barreira.png") + PT(("basement membrane", "membrana basal"), ("podocytes", "podócitos")),
    itens=["L8d", "F5p7", "F5p16", "F5p5", "F5p6", "PRp14b", "LV4", "F2p3"], lacuna=L("o AnKing lista as camadas em cards soltos, sem o critério de cada uma")),
 au("mesangio", "Contractile and phagocytic cells between the <b>glomerular capillaries</b> clear immune complexes and, in glomerulonephritis, proliferate: {{c1::mesangial}} cells",
    "A-aula", "B3", "o papel do mesângio na glomerulonefrite", 8, "relatório do grupo p. 5 e Robbins p. 917",
    extra="They are related to smooth muscle cells and <b>pericytes</b>" + PT(("mesangial", "mesangiais")),
    itens=["LV5"], lacuna=L("o AnKing cita proliferação mesangial só na nefropatia por IgA")),
 # B1/B3 · o caso e a lesão imune (lâminas 3–9)
 au("raynaud-figura", FIG("dic03-maos-raynaud.png") + "<b>Fingers</b> that turn <u>white then blue</u> in the cold and hurt until they redden: {{c1::Raynaud}} phenomenon",
    "A-aula", "B1", "reconhecer o Raynaud da paciente", 4, "figura 1 do caso",
    extra="Arteriolar <b>vasospasm</b>; common in lupus and other connective tissue diseases" + PT(("Raynaud phenomenon", "fenômeno de Raynaud")),
    itens=["L3e"], lacuna=L("o AnKing descreve o Raynaud em texto, sem figura")),
 au("lupus-figura", FIG("dic03-face-eritema.png") + "A young woman with this <b>malar rash</b> sparing the nasolabial folds, arthritis and Raynaud most likely has {{c1::systemic lupus erythematosus}}",
    "V-pilar", "B1", "reconhecer o LES pela face", 4, "figura 2 do caso",
    extra="High-titer ANA (1:320) supports it; immune complexes then reach the <b>kidney</b>" + PT(("systemic lupus erythematosus", "lúpus eritematoso sistêmico")),
    itens=["L4a", "L3a"], lacuna=L("o AnKing descreve o eritema malar sem a foto")),
 au("edema-matinal", "<b>Nephritic edema</b> shows around the eyes in the morning because lying flat lets fluid gather in the <u>loose</u> {{c1::periorbital}} tissue; by evening it sinks to the legs",
    "A-aula", "B6", "por que o edema muda de lugar ao longo do dia", 3, "HMA do caso (edema palpebral matinal e de MMII vespertino)",
    extra="Retained salt and water follow <b>gravity</b>" + PT(("periorbital", "periorbitário")),
    itens=["L3c"], lacuna=L("o AnKing diz edema periorbitário, não por que muda de lugar")),
 au("if-figura", FIG("dic03-if-glomerulo.png") + "On a renal biopsy stained with a <b>fluorescent anti-human antibody</b>, green granular deposits in the glomerulus mean deposited {{c1::immune complexes}}",
    "V-prova", "B3", "ler a imunofluorescência da paciente", 7, "pergunta 9 do caso; aula de veterano p. 27",
    extra="Granular = immune complexes; linear = antibody against the basement membrane itself<br>Normal glomerulus: negative" + PT(("immune complexes", "imunocomplexos")),
    itens=["L7a", "F5p27", "F2p14"], lacuna=L("o AnKing diz que a nefrite lúpica é granular, sem a imagem nem o que a técnica marca")),
 au("he-figura", FIG("dic03-he-glomerulo.png") + "The patient's glomerulus on hematoxylin and eosin stain is <b>crowded with cells</b> and has few open capillary loops: an inflamed, {{c1::hypercellular}} glomerulus",
    "A-aula", "B3", "ler a HE da paciente", 7, "figura B da biópsia do caso",
    extra="Proliferating cells and leukocytes fill the loops, so filtration falls<br>A normal glomerulus shows open, thin loops" + IMG("dic03-gnda-he.png") + PT(("hypercellular", "hipercelular")),
    itens=["L7b", "F5p19"], lacuna=L("o AnKing descreve a hipercelularidade sem a lâmina")),
 au("gn-pos-x-lupica", ORG("<b>Immune-complex nephritis</b> by the antigen:<br><br>Streptococcal antigen weeks after impetigo or pharyngitis: {{c1::post-streptococcal}} glomerulonephritis<br>Nuclear antigen with anti-DNA antibodies: {{c1::lupus}} nephritis"),
    "V-pilar", "B3", "mesma síndrome, antígenos diferentes", 9, "aula de veterano p. 20–22 e pergunta 4 do caso",
    extra="Same mechanism: immune complex → complement → inflammation<br>Deposits: subepithelial <b>humps</b> × subendothelial wire loops" + IMG("dic03-humps.png") + PT(("post-streptococcal", "pós-estreptocócica"), ("lupus nephritis", "nefrite lúpica")),
    itens=["F5p20", "F5p22", "F5p18", "F5p21"], lacuna=L("o AnKing tem as duas doenças separadas; nenhum card as contrapõe pelo antígeno")),
 au("corticoide-reversivel", "<b>Corticosteroids</b> restored this patient's filtration within days because the injury was active {{c1::inflammation}}, not yet scar",
    "A-aula", "B3", "por que o quadro foi reversível", 8, "evolução do caso",
    extra="Once glomeruli scar, the loss of nephrons is <b>permanent</b>" + PT(("inflammation", "inflamação")),
    itens=["L8a"], lacuna=L("nenhum card liga a reversão à fase inflamatória")),
 # B4 · nefrítica × nefrótica e sedimento (lâminas 2 e 6)
 au("nefritica-x-nefrotica", ORG("<b>Glomerular syndromes</b>:<br><br>Inflamed, ruptured wall lets <u>red cells</u> through and filters less: {{c1::nephritic}}<br>Barrier loses <u>selectivity</u> and leaks over 3.5 g of protein a day: {{c1::nephrotic}}"),
    "V-pilar", "B4", "o contraste central do caso", 2, "competência do caso, pergunta 6 e prova, questão 10",
    extra="<b>Nephritic</b>: hematuria, red cell casts, hypertension, oliguria<br><b>Nephrotic</b>: hypoalbuminemia, edema, hyperlipidemia<br>This patient (1.8 g/day, dysmorphic red cells): nephritic" + PT(("nephritic", "nefrítica"), ("nephrotic", "nefrótica")),
    itens=["L2a", "F3p31", "F2p11", "PRp9", "F5p28"], lacuna=L("o AnKing define cada síndrome em cards separados; nenhum contrapõe as duas pelo mecanismo")),
 au("edema-dois-mecanismos", ORG("<b>Edema</b> by glomerular syndrome:<br><br>Nephritic: salt retention raises capillary {{c1::hydrostatic}} pressure<br>Nephrotic: albumin loss lowers plasma {{c1::oncotic}} pressure"),
    "V-pilar", "B6", "por que cada síndrome faz edema", 11, "pergunta 10b do caso e relatório p. 16",
    extra="Both fluids are <b>transudates</b>, poor in protein<br>Nephrotic edema is usually the larger one" + PT(("hydrostatic", "hidrostática"), ("oncotic", "oncótica")),
    itens=["L11a", "L3b"], lacuna=L("nenhum card contrapõe as forças de Starling das duas síndromes")),
 au("hemacia-dismorfica", "<b>Red cells</b> squeezed through <u>ruptured glomerular capillaries</u> reach the urine deformed: {{c1::dysmorphic}} red cells, proof of glomerular bleeding",
    "V-prova", "B4", "por que a hemácia sai deformada", 6, "sedimento do caso e aula de veterano p. 26",
    extra="Bleeding from bladder or ureter gives <b>normal</b> red cells" + IMG("dic03-hemacias-dismorficas.png") + PT(("dysmorphic", "dismórficas")),
    itens=["F5p26", "F2p10", "F5p25"], lacuna=L("o AnKing tem cilindros hemáticos, não a hemácia dismórfica")),
 # B5 · onde e quando (lâminas 2, 6, 12)
 au("pre-intra-pos", ORG("<b>Where the kidney fails</b>:<br><br>Too little blood reaching it: {{c1::prerenal}}<br>Damage to glomeruli, tubules or interstitium: {{c1::intrarenal}}<br>Urine cannot leave (obstruction): {{c1::postrenal}}"),
    "V-pilar", "B5", "localizar a falência", 2, "competência e pergunta 3a do caso",
    extra="This patient: <b>intrarenal</b> (glomerular), shown by dysmorphic red cells and casts; ultrasound excluded obstruction" + PT(("prerenal", "pré-renal"), ("postrenal", "pós-renal")),
    itens=["L2b", "LV1", "F2p6", "F2p13", "L6f"], lacuna=L("o AnKing tem cada tipo em cards de índice urinário; nenhum organizador dos três")),
 au("aguda-x-cronica", "<b>Acute</b> kidney injury develops over days, can reverse and leaves kidneys of {{c1::normal}} size; <b>chronic</b> disease lasts over 3 months and shrinks and scars them",
    "V-pilar", "B5", "aguda × crônica", 6, "ultrassom do caso e correção do relatório p. 20",
    extra="This patient recovered: acute injury, not chronic stage 4 as the group report said" + PT(("acute kidney injury", "lesão renal aguda")),
    itens=["F2p21", "F2p20", "L6f"], lacuna=L("o AnKing define DRC por 3 meses, sem contrapor com a aguda pelo tamanho e reversibilidade")),
 au("creatinina-curva", FIG("dic03-creatinina-tfg.png") + "Plasma creatinine stays near normal until GFR falls by about {{c1::half}}, then climbs steeply: the curve is a <b>hyperbola</b>",
    "V-prova", "B2", "a creatinina é marcador tardio", 12, "pergunta 11 do caso, aula de veterano p. 13 e prova, questão 29",
    extra="Creatinine ≈ constant production / GFR<br>Late in disease, small GFR losses send creatinine up fast" + PT(("half", "metade")),
    itens=["L11c", "F5p13", "F2p19", "PRp14"], lacuna=L("o AnKing diz que TFG à metade dobra a creatinina, sem a curva")),
 au("creatinina-musculo", "<b>Creatinine-based</b> GFR equations (CKD-EPI) include age and sex because creatinine comes from {{c1::muscle}} mass",
    "A-aula", "B2", "por que a equação usa idade e sexo", 12, "pergunta 11 do caso (CKD-EPI)",
    extra="The same creatinine means a lower GFR in someone with <b>less muscle</b>" + PT(("muscle", "músculo")),
    itens=["L12a"], lacuna=L("nenhum card explica as variáveis da equação")),
 # B6 · sódio, água e SRAA (lâminas 10–11)
 au("efetor", "In sodium balance the <b>kidney</b> controls output; when inflamed glomeruli filter less Na⁺, output falls below intake and volume rises: the failing component of the control loop is the {{c1::effector}}",
    "A-aula", "B6", "onde falha o balanço de sódio", 10, "pergunta 10a do caso",
    extra="Sensor and comparator still detect the overload; only the kidney cannot respond" + PT(("effector", "efetor")),
    itens=["L10a", "F2p15"], lacuna=L("nenhum card trata o rim como efetor do balanço")),
 au("sraa-glomerulo", "An <b>inflamed glomerulus</b> is underperfused, so its juxtaglomerular cells release {{c1::renin}} as if the body were <u>hypovolemic</u>, and angiotensin II and aldosterone add more salt and pressure",
    "A-aula", "B6", "por que o SRAA piora a glomerulonefrite", 11, "pergunta 10d do caso e relatório p. 17–18",
    extra="More volume → more hypertension, edema and heart failure" + PT(("renin", "renina")),
    itens=["L11b", "F2p17", "F2p18"], lacuna=L("o AnKing explica o SRAA em geral, não a ativação inadequada na glomerulonefrite")),
 # B7 · ácido-base (lâmina 6)
 au("acidez-titulavel", "The kidney clears the daily fixed acid in two steps: reclaiming filtered bicarbonate in the <b>proximal</b> tubule, and excreting H+ as titratable acid and ammonium in the {{c1::distal}} nephron, which makes new bicarbonate",
    "V-pilar", "B7", "como o rim excreta o ácido fixo", 6, "pergunta 7 do caso e aula de veterano p. 14–15",
    extra="Daily fixed acid about 70 to 80 mEq; filtered bicarbonate ~4,500 mEq/day must be reclaimed" + IMG("dic03-acidez-titulavel.png") + PT(("distal", "distal")),
    itens=["F5p14", "F5p15", "F2p12"], lacuna=L("o AnKing tem as etapas em cards de detalhe; nenhum dá as duas tarefas juntas")),
 au("gasometria-renal", "This patient's <b>blood gas</b> (pH 7.29, HCO₃⁻ 15, PCO₂ 30) is metabolic {{c1::acidosis}} with respiratory compensation, because failing kidneys retain fixed acid",
    "V-prova", "B7", "ler a gasometria do caso", 6, "pergunta 7c do caso",
    extra="Low PCO₂ is the <b>compensation</b>, not a primary disorder" + PT(("acidosis", "acidose")),
    itens=["L6d"], lacuna=L("o AnKing diz que a falência causa acidose, não lê a gasometria")),
 # B8 · sistema de saúde e comunicação (lâminas 5 e 12)
 au("referenciamento", "Treating new arthritis with <b>NSAIDs</b> and booking a return in 3 months delayed a lupus nephritis that needed {{c1::urgent}} referral",
    "R-detalhe", "B8", "o erro de referenciamento", 12, "pergunta 12 do caso e slides do grupo p. 54",
    extra="NSAIDs also lower renal perfusion in an already inflamed kidney" + PT(("urgent", "urgente")),
    itens=["L12b", "F3p54"], lacuna=L("nenhum card de referenciamento no acervo")),
 au("comunicacao", "A doctor who pressures the patient and sends her companion away breaks <b>patient-centred</b> care; the right move is to explain the risk of losing the kidneys and decide {{c1::together}}",
    "R-detalhe", "B8", "comunicação e autonomia", 5, "pergunta 12 do caso",
    extra="Her refusal came from fear and obligations, which listening would have revealed" + PT(("together", "junto")),
    itens=["L5a"], lacuna=L("nenhum card de comunicação no acervo")),
 au("proteina-sangue-urina", "<b>Protein and blood</b> in a urine of normal density point to a damaged {{c1::glomerular}} barrier, since neither crosses an intact one in quantity",
    "A-aula", "B4", "ler o exame de urina", 5, "urina tipo I do caso",
    extra="The next step is the sediment: dysmorphic red cells and casts confirm it" + PT(("glomerular", "glomerular")),
    itens=["L5b"], lacuna=L("nenhum card lê a urina tipo I como um todo")),
]

_RA = _json.loads((HERE / "revisor-aplicado.json").read_text())
for c in CARDS:
    if c["key"] in _RA["fix"]:
        c["text"], c["extra"] = _RA["fix"][c["key"]]["text"], _RA["fix"][c["key"]]["extra"]
for n in _RA["new"]:
    CARDS.append(au(n["key"], n["text"], n["cod"], n["bloco"], n["alvo"], n["slide"], "falta apontada pelo revisor único: " + n["alvo"],
                    extra=n["extra"], itens=n["itens"], lacuna=L("o revisor achou o item sem card que explique; o acervo só nomeia")))

import re as _re_ff
_FF = _json.loads((HERE / "formatacao-aplicada.json").read_text())
for c in CARDS:
    if c["key"] in _FF:
        t, x = _FF[c["key"]]
        if t: c["text"] = t
        if x == "__SEM_IMAGEM__": c["extra"] = _re_ff.sub(r'(<br>)*<img[^>]*>', '', c["extra"])
        elif x == "__TROCA_IMAGEM__": c["extra"] = _re_ff.sub(r'<img[^>]*>', IMG("dic03-acidez-distal.png").replace("<br><br>", ""), c["extra"], count=1)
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
REESCRITA_MOTIVOS = _json.loads((HERE / "reescrita-motivos.json").read_text()) if (HERE / "reescrita-motivos.json").exists() else {}
OV = _json.loads((HERE / "extra-override.json").read_text()) if (HERE / "extra-override.json").exists() else {}
for c in CARDS:
    if c["key"] in OV:
        c["fields_override"] = OV[c["key"]]
VERSO = {}
DUPLICACAO = {"uv-imunocomplexo": "ganho: explica como o imunocomplexo se forma no LES; o card da imunofluorescência só o reconhece na biópsia", "sindrome-pela-urina": "ganho: lê a síndrome pela urina e inclui o “nenhuma” da prova; o organizador nefrítica × nefrótica define pelo mecanismo", "rim-retem": "ganho: visão geral do que o rim falido retém; o AnKing só nomeia a hipercalemia"}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {
 "dic03-acidez-distal.png": "acidez titulável e amônio gerando bicarbonato novo (metade distal do esquema)",
 "dic03-face-eritema.png": "face da paciente com eritema malar (figura 2 do caso)",
 "dic03-maos-raynaud.png": "mãos da paciente com dedos cianóticos (figura 1 do caso)",
 "dic03-if-glomerulo.png": "imunofluorescência positiva do glomérulo da paciente",
 "dic03-he-glomerulo.png": "HE do glomérulo hipercelular da paciente",
 "dic03-nefron.png": "esquema do rim e do néfron com segmentos rotulados",
 "dic03-barreira.png": "glomérulo e esquema da barreira com endotélio, MBG, mesângio e podócito",
 "dic03-gnda-he.png": "glomerulonefrite difusa aguda × glomérulo normal",
 "dic03-humps.png": "humps subepiteliais na GN pós-estreptocócica",
 "dic03-hemacias-dismorficas.png": "hemácias dismórficas em microscopia eletrônica",
 "dic03-creatinina-tfg.png": "curva hiperbólica creatinina plasmática × RFG do caso",
}
REVISAO = {}
ESCOPO = {"objetivo": "insuficiência renal do caso: glomerulonefrite lúpica nefrítica e suas consequências", "centrais": [["núcleo do caso", "__VERDES__"]],
          "exemplos": ["B1"], "outras_aulas": ["UC02 Bioquímica 03 Depuração", "UC03 Imunologia 31 Complemento"]}
_verdes = [c["key"] for c in CARDS if _re.match(r"\s*V-(pilar|prova)", str(c.get("motivo", "")))]
ESCOPO["centrais"] = [["núcleo do caso: rim normal, lesão imune, síndromes e onde/quando o rim falha"] + _verdes]
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
# ordem pela compreensão do mecanismo (revisão geral, F-20261121-CLAUDE-02): ordem.json lista as chaves; as que faltarem vão ao fim na ordem dos slides
if (HERE / "ordem.json").exists():
    _ORD = {k: i for i, k in enumerate(_json.loads((HERE / "ordem.json").read_text()))}
    CARDS.sort(key=lambda c: (_ORD.get(c["key"], 10**6), int(_re.search(r"\d+", c["evid"]).group())))
