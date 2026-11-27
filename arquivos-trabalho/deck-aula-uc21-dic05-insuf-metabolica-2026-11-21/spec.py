# Especificação — UC21 DIC I · Caso 05 Insuficiência metabólica (texto oficial do caso com 10 páginas = "lâminas").
# Deck-guia (F-20261120-CLAUDE-15) com visão geral do mecanismo e comparações em cada eixo (F-20261121-CLAUDE-01); AnKing primeiro.
import importlib.util as _ilu, json as _json, pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar

_s = _ilu.spec_from_file_location("varredura", HERE / "varredura.py"); V = _ilu.module_from_spec(_s); _s.loader.exec_module(V)
COPIA = _json.loads((HERE / "busca" / "copias-nebli.json").read_text())

PIPELINE_VERSAO = 20
SECOES_MOTIVO = "seções First Aid de diabetes (tipos, cetoacidose, estado hiperosmolar, complicações), insulina, glucagon, corpos cetônicos e trocas de potássio"
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc21-dic05-20261121a"
SHORT = "dic05"
LESSON = "2026-uc21-dic-05-insuficiencia-metabolica"
DECK = "NEBLI::UC21::Grandes insuficiências::05 Insuficiência metabólica"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20 + PLANO-UC21-DIC (visão geral e comparações), 21/11/2026"
FIGS = ["dic05-robbins-deficiencia.png", "dic05-acantose.png", "dic05-ilhota.png", "dic05-dm1-autoimune.png", "dic05-resistencia.png"]
MEDIA = {n: f"img/{n}" for n in FIGS}
BUSCA = ("Três caminhos (21/11/2026): 31 seções do AnKing do tema (159 HY decididos em busca/varredura-anking.json; tratamento e detalhe laboratorial fora pelo pedido de Davi); "
         "palavra e significado para os itens sem HY (busca/semantica.jsonl); cópias NEBLI vivas entram associadas. ")
EXCLUIDOS = []
FORA_DO_RECORTE = []
IMG = lambda n, w=760: f'<br><br><img src="{n}" style="width:100%;max-width:{w}px;height:auto">'
FIG = lambda n, w=760: f'<img src="{n}" style="width:100%;max-width:{w}px;height:auto"><br>'
PT = lambda *pares: "<br><br><b>Em português</b><br>" + "<br>".join(f"{a} = {b}" for a, b in pares)
L = lambda t: "busquei nas 31 seções do tema, por palavra e por significado em AnKing, externos e NEBLI vivo: " + t
COR_DE = {"V": "verde", "A": "azul", "R": "rosa"}

CARDS = []
for nid, (cod, bloco, slide, alvo, itens) in V.AK.items():
    if nid in COPIA:
        CARDS.append(sh(COPIA[nid], COR_DE[cod[0]], bloco, alvo, slide, f"cópia NEBLI viva da mesma nota AnKing HY ({nid}): {alvo}", itens=itens))
    else:
        CARDS.append(ak(f"ak-{nid}", int(nid), cod, bloco, alvo, slide, f"AnKing HY da seção do tema: {alvo}", itens=itens))

def A(key, text, cod, bloco, alvo, slide, motivo, extra, itens, lac):
    return au(key, text, cod, bloco, alvo, slide, motivo, extra=extra, itens=itens, lacuna=L(lac))

CARDS += [
 A("visao-geral", ORG("<b>Without insulin</b> the body acts as if fasting while glucose is high:<br><br><u>Muscle and fat</u> stop taking up glucose: {{c1::hyperglycemia}}<br><u>Fat</u> is broken down and the liver burns it: {{c1::ketoacidosis}}<br><u>Glucose in urine</u> drags water out: {{c1::dehydration}}"),
   "V-pilar", "B4", "visão geral da falta de insulina", 1, "objetivos e competências do caso; Robbins figura 24-39",
   "Every finding of this patient belongs to one of the three" + IMG("dic05-robbins-deficiencia.png") + PT(("ketoacidosis", "cetoacidose"), ("dehydration", "desidratação")),
   ["L1a", "L2a", "LV3"], "o AnKing tem cada consequência solta; nenhum organizador junta as três"),
 A("triade", ORG("<b>Classic triad</b> of untreated diabetes:<br><br><u>Glucose in urine</u> pulls water out: {{c1::polyuria}}<br><u>Water loss</u> raises plasma osmolality and thirst: {{c1::polydipsia}}<br><u>Calories lost</u> and stores burned: {{c1::polyphagia}}"),
   "V-pilar", "B4", "a tríade e o porquê de cada sinal", 3, "HMA do caso e Robbins p. 1151",
   "Weight still falls: fat and muscle are burned for fuel" + PT(("polyuria", "poliúria"), ("polydipsia", "polidipsia")),
   ["LV1", "L3a"], "o AnKing explica a poliúria, não a tríade inteira"),
 A("dm1-x-dm2", ORG("<b>Diabetes</b> by what fails:<br><br><u>Autoimmune</u> loss of beta cells, no insulin: {{c1::type 1}}<br><u>Resistance</u> to insulin with tiring beta cells: {{c1::type 2}}"),
   "V-pilar", "B3", "DM1 × DM2", 7, "pergunta 1a e 3 do caso",
   "<b>Type 1</b>: young, thin, autoantibodies, ketoacidosis<br><b>Type 2</b>: older, obese, acanthosis, hyperosmolar state<br>This patient: type 1" + PT(("type 1", "tipo 1")),
   ["L7a", "L7j"], "o AnKing define cada tipo em cards separados; nenhum contrapõe"),
 A("insulina-niveis", "Plasma <b>insulin</b> is near zero in type 1 diabetes, but in type 2 it starts {{c1::high}} while beta cells compensate the resistance",
   "A-aula", "B6", "insulina no DM1 × DM2", 8, "pergunta 7 do caso",
   "Later in type 2 the beta cells tire and insulin falls to normal or low" + PT(("high", "alta")),
   ["L8h"], "o AnKing cita o esgotamento, não o curso da insulina"),
 A("cad-x-ehh", ORG("<b>Hyperglycemic crises</b>:<br><br><u>No insulin</u>, fat burns freely: {{c1::ketoacidosis}}<br><u>Some portal insulin</u> holds back ketones while glucose climbs: {{c1::hyperosmolar}} state"),
   "V-pilar", "B6", "cetoacidose × estado hiperosmolar", 8, "pergunta 7 do caso",
   "<b>Ketoacidosis</b>: type 1, young, Kussmaul, develops in days<br><b>Hyperosmolar</b>: type 2, older, severe dehydration and coma, over weeks" + PT(("hyperosmolar state", "estado hiperosmolar")),
   ["L8g", "F2p14"], "o AnKing diz que o hiperosmolar não tem cetose, sem contrapor as duas crises"),
 A("anabolico", ORG("<b>Insulin</b> actions:<br><br><u>Builds</u> glycogen, fat and protein: {{c1::anabolic}}<br><u>Blocks</u> lipolysis, glycogenolysis and proteolysis: {{c1::anticatabolic}}"),
   "V-pilar", "B2", "ações anabólicas × anticatabólicas", 7, "pergunta 2b do caso",
   "Without insulin both fail, so stores are spent: weight loss and ketones" + PT(("anticatabolic", "anticatabólica")),
   ["L7e"], "o AnKing lista ações soltas; nenhum separa anabólica e anticatabólica"),
 A("contrarreguladores", ORG("<b>Hormones that raise glucose</b> against insulin:<br><br><u>From alpha cells</u>, acts on the liver in minutes: {{c1::glucagon}}<br><u>From the adrenal medulla</u> in stress: {{c1::epinephrine}}<br><u>From the adrenal cortex</u>, over hours: {{c1::cortisol}}"),
   "V-pilar", "B2", "os contrarreguladores", 7, "pergunta 2c do caso",
   "Without insulin they act unopposed, so infection deepens the crisis<br>Growth hormone also opposes insulin" + PT(("epinephrine", "adrenalina")),
   ["L7f"], "o AnKing tem o glucagon; nenhum organizador dos contrarreguladores"),
 A("dependentes", "Brain, red cells and liver take up glucose <b>without insulin</b>, so when it is missing they still get fuel while {{c1::muscle}} and fat starve",
   "A-aula", "B2", "tecidos dependentes × independentes", 7, "pergunta 2f do caso",
   "Advantage: steady supply to the brain<br>Disadvantage: no control, so excess glucose enters nerve, retina and kidney freely" + PT(("muscle", "músculo")),
   ["L7i"], "o AnKing dá o mnemônico, sem a vantagem e a desvantagem"),
 A("limiar-renal", "Glucose appears in <b>urine</b> once the filtered load exceeds the {{c1::transport maximum}} of the proximal sodium-glucose cotransporters",
   "A-aula", "B4", "por que aparece glicosúria", 8, "pergunta 4c do caso",
   "Threshold about 180 mg/dL in plasma<br>Some nephrons saturate before others, so glucose appears before the whole kidney is saturated" + PT(("transport maximum", "transporte máximo")),
   ["L8c", "F2p10"], "nenhum card do limiar renal de glicose no acervo do tema"),
 A("diurese-osmotica", "Large volumes of clear urine in a <b>dehydrated</b> diabetic: glucose left in the tubule holds water in the lumen, an {{c1::osmotic}} diuresis, even with high antidiuretic hormone",
   "V-pilar", "B5", "por que urina muito desidratado", 8, "pergunta 6c do caso e correção do relatório p. 13",
   "Not diabetes insipidus: the hormone is high and the urine is full of glucose<br>Water is lost more than sodium, so plasma sodium and osmolality rise" + PT(("osmotic diuresis", "diurese osmótica")),
   ["L8f", "F2p13", "L5f"], "o AnKing explica a poliúria, não a urina abundante na desidratação"),
 A("potassio", "In ketoacidosis serum <b>potassium</b> is high, yet body stores are depleted because {{c1::osmotic diuresis}} loses it in urine while it shifts out of cells",
   "V-pilar", "B5", "potássio sérico × corporal", 5, "pergunta 6b do caso",
   "Without insulin and with acidosis potassium leaves cells, so intracellular potassium is low<br>Giving insulin pushes it back and can drop serum potassium fast" + PT(("osmotic diuresis", "diurese osmótica")),
   ["L5c"], "o AnKing dá o potássio sérico alto, não o estoque baixo"),
 A("gaso-caso", "This patient's gas (pH 7.01, bicarbonate 9, PaCO₂ 24) shows <b>metabolic acidosis</b> with respiratory {{c1::compensation}}",
   "A-aula", "B5", "ler a gasometria do caso", 5, "pergunta 5 do caso",
   "Bicarbonate was spent buffering ketoacids<br>Deep, fast Kussmaul breathing blows off carbon dioxide" + PT(("compensation", "compensação")),
   ["L5b"], "nenhum card lê a gasometria do caso"),
 A("pre-renal", "<b>Creatinine</b> 2.3 in a dehydrated diabetic with intact kidneys is {{c1::prerenal}} injury: less volume, less perfusion, less filtration",
   "A-aula", "B5", "a lesão renal do caso", 5, "pergunta 6a do caso",
   "It reverses with fluids, as it did here<br>Mild proteinuria can be functional in hypovolemia" + PT(("prerenal", "pré-renal")),
   ["L5d", "L8e", "F2p12"], "nenhum card de lesão pré-renal no acervo do tema"),
 A("cetogenese", "Without insulin, <b>lipolysis</b> floods the liver with fatty acids, and {{c1::glucagon}} steers their oxidation to ketone bodies",
   "V-pilar", "B4", "a cadeia da cetogênese", 8, "pergunta 5 do caso e Robbins p. 1151",
   "Ketone production outruns use, and dehydration keeps the kidney from excreting them" + PT(("ketone bodies", "corpos cetônicos")),
   ["L8d"], "o AnKing tem os elos soltos; nenhum junta lipólise e glucagon"),
 A("sintomas-cad", "A drowsy young diabetic with vomiting, belly pain and <b>deep breathing</b> whose breath smells fruity of {{c1::acetone}} is in ketoacidosis",
   "A-aula", "B4", "reconhecer a cetoacidose", 3, "HMA e exame do caso",
   "Ketones irritate the gut, acidosis drives breathing, and hyperosmolality with acidosis dulls the brain" + PT(("acetone", "acetona")),
   ["L3e"], "o AnKing do hálito vem da seção Only_Step_2 ou sem o quadro"),
 A("fitas", "Paper strips read at once in primary care showed glucose and {{c1::ketones}} in the <b>urine</b>: hyperglycemia above the threshold and fat being burned",
   "A-aula", "B3", "o exame da UBS", 3, "HMA do caso",
   "Blood glucose 260 mg/dL by fingerstick" + PT(("ketones", "cetonas")),
   ["L3b"], "nenhum card no acervo"),
 A("leucocitose", "<b>Leukocytosis</b> with many band forms means the marrow is releasing young neutrophils against a {{c1::bacterial}} infection",
   "A-aula", "B7", "ler o hemograma do caso", 5, "tabela de exames do caso",
   "This patient: 33% bands, C-reactive protein 82, abscess with Streptococcus pyogenes" + PT(("bacterial", "bacteriana")),
   ["L5e", "L6a"], "nenhum card do desvio à esquerda no acervo do tema"),
 A("acantose-figura", FIG("dic05-acantose.png") + "Dark, velvety skin in the <b>neck folds</b> of an obese patient is a skin sign of insulin {{c1::resistance}}",
   "A-aula", "B3", "reconhecer a acantose", 7, "slides do grupo p. 3",
   "High insulin stimulates skin cells to grow<br>Points to type 2, not type 1" + PT(("resistance", "resistência")),
   ["F3p3", "F2p2"], "o AnKing não traz a figura"),
 A("ilhota-figura", "In the <b>islet of Langerhans</b>, insulin comes from {{c1::beta cells}} and glucagon from alpha cells",
   "A-aula", "B2", "a ilhota", 7, "slides do grupo p. 4",
   "Delta cells make somatostatin, which restrains both" + IMG("dic05-ilhota.png") + PT(("beta cells", "células beta")),
   ["F3p4"], "o AnKing dá as porcentagens, sem a figura"),
 A("insulite", "In type 1 diabetes, T cells and macrophages infiltrate the islets, an {{c1::insulitis}} that kills <b>beta cells</b>",
   "A-aula", "B7", "a destruição autoimune", 7, "slides do grupo p. 5 e Robbins p. 1143",
   "Symptoms appear only when most beta cells are gone" + IMG("dic05-dm1-autoimune.png") + PT(("insulitis", "insulite")),
   ["F3p5"], "o AnKing descreve o infiltrado, sem a figura"),
 A("resistencia-figura", "In <b>obesity</b>, inflamed fat exports {{c1::fatty acids}} that pile up in muscle and block insulin signaling",
   "A-aula", "B3", "a origem da resistência", 7, "slides do grupo p. 6 (Lehninger)",
   "This is the root of type 2 diabetes" + IMG("dic05-resistencia.png") + PT(("fatty acids", "ácidos graxos")),
   ["F3p6"], "coberto só em parte pelo AnKing, sem a figura"),
 A("micro-x-macro", ORG("<b>Chronic complications</b> of diabetes:<br><br><u>Thick basement membranes</u> in retina, kidney and nerve: {{c1::microvascular}}<br><u>Faster atherosclerosis</u> in heart, brain and legs: {{c1::macrovascular}}"),
   "V-pilar", "B7", "complicações micro × macro", 9, "pergunta 9 do caso e Robbins p. 1147",
   "Blindness and dialysis come from the first, heart attack from the second<br>Damage progresses silently for years, so early diagnosis matters" + PT(("microvascular", "microvascular")),
   ["L9c", "L6b", "LV5", "L7c"], "o AnKing tem cada complicação solta; nenhum organizador"),
 A("mecanismos", ORG("<b>How excess glucose</b> damages cells:<br><br><u>Glucose binds proteins</u> without enzymes: {{c1::glycation}}<br><u>Aldose reductase</u> makes sorbitol and spends NADPH: {{c1::polyol}} pathway"),
   "V-pilar", "B7", "mecanismos moleculares das complicações", 9, "pergunta 9 do caso e relatório p. 18",
   "A diacylglycerol-activated kinase and the hexosamine pathway add to the damage<br>All converge on oxidative stress<br>NADPH = reduced nicotinamide adenine dinucleotide phosphate" + PT(("glycation", "glicação")),
   ["L9d", "F2p18"], "o AnKing tem glicação e sorbitol soltos; nenhum organizador"),
 A("adolescente", "Threatening a <b>teenager</b> with blindness and amputation deepens his {{c1::denial}}; exploring his shame and goals is what improves adherence",
   "A-aula", "B8", "adesão do adolescente", 9, "pergunta 10 do caso",
   "Person-centered care: illness experience, shared plan, ongoing relationship" + PT(("denial", "negação")),
   ["L6c", "L9e", "L3c"], "nenhum card no acervo"),
 A("etica", "Blaming a mother for her son's severity breaks article 23 of the <b>Code of Medical Ethics</b>: treating people without {{c1::civility}} or consideration",
   "R-detalhe", "B8", "a comunicação do médico", 4, "pergunta 12 do caso",
   "Telling the severity is a duty; blame is not" + PT(("civility", "civilidade")),
   ["L4e", "L9g", "F2p20"], "nenhum card no acervo"),
 A("carboidratos", "In type 1 diabetes, matching each insulin dose to the meal by <b>carbohydrate</b> {{c1::counting}} gives the patient control",
   "R-detalhe", "B8", "cuidado não farmacológico", 9, "pergunta 11 do caso",
   "Exercise is encouraged: it raises muscle uptake, so watch for hypoglycemia" + PT(("carbohydrate counting", "contagem de carboidratos")),
   ["L9f", "F2p19"], "nenhum card no acervo"),
]

CARDS.append(sh(1791054010222, "azul", "B3", "definição de diabetes (hiperglicemia por falha de secreção ou de ação)", 7, "cópia NEBLI viva da lição antiga deste caso: definição de diabetes", itens=["L7a"]))
_RA = _json.loads((HERE / "revisor-aplicado.json").read_text())
for c in CARDS:
    if c["key"] in _RA["fix"]:
        c["text"], c["extra"] = _RA["fix"][c["key"]]["text"], _RA["fix"][c["key"]]["extra"]
for n in _RA["new"]:
    CARDS.append(au(n["key"], n["text"], n["cod"], n["bloco"], n["alvo"], n["slide"], "falta apontada pelo revisor único: " + n["alvo"],
                    extra=n["extra"], itens=n["itens"], lacuna=L("o revisor achou o item sem card que explique; o acervo só nomeia")))

_FF = _json.loads((HERE / "formatacao-aplicada.json").read_text())
for c in CARDS:
    if c["key"] in _FF:
        t, x = _FF[c["key"]]
        if t: c["text"] = t
        if x: c["extra"] = x

_GA = _json.loads((HERE / "geral-aplicada.json").read_text()) if (HERE / "geral-aplicada.json").exists() else {"fix": {}, "new": []}
for n in _GA["new"]:
    CARDS.append(au(n["chave"], n["frente"], n["cor"], "B4", n["motivo"][:60], n["slide"], "revisão geral (F-20261121-CLAUDE-02): " + n["motivo"],
                    extra=n["verso"], itens=n["itens"], lacuna=L("revisão geral: pergunta do caso, prova ou comparativo sem card")))
for c in CARDS:
    if c["key"] in _GA["fix"]:
        f = _GA["fix"][c["key"]]
        if c["key"].startswith("sh-"):
            c.setdefault("fields_override", {})["Text"] = f["text"]
        else:
            c["text"] = f["text"]
            if f["extra"]: c["extra"] = f["extra"]

finalizar(CARDS, HERE, BUSCA)
REESCRITA_MOTIVOS = _json.loads((HERE / "reescrita-motivos.json").read_text()) if (HERE / "reescrita-motivos.json").exists() else {}
OV = _json.loads((HERE / "extra-override.json").read_text()) if (HERE / "extra-override.json").exists() else {}
for c in CARDS:
    if c["key"] in OV:
        c["fields_override"] = OV[c["key"]]
VERSO = {}
DUPLICACAO = {}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {
 "dic05-robbins-deficiencia.png": "sequência metabólica da deficiência de insulina (Robbins figura 24-39)",
 "dic05-acantose.png": "acantose nigricans no pescoço (slides do grupo p. 3)",
 "dic05-ilhota.png": "ilhota de Langerhans com tipos celulares (slides do grupo p. 4)",
 "dic05-dm1-autoimune.png": "destruição autoimune da célula beta (slides do grupo p. 5)",
 "dic05-resistencia.png": "obesidade, inflamação e resistência no músculo (Lehninger, slides do grupo p. 6)",
}
REVISAO = {}
ESCOPO = {"objetivo": "DM1 descompensado em cetoacidose: falta de insulina e suas consequências", "centrais": [["núcleo do caso", "__VERDES__"]],
          "exemplos": ["B1"], "outras_aulas": ["UC01/UC02 Metabolismo e hormônios", "UC21 Caso 03 Rim"]}
_verdes = [c["key"] for c in CARDS if _re.match(r"\s*V-(pilar|prova)", str(c.get("motivo", "")))]
ESCOPO["centrais"] = [["núcleo do caso: insulina normal, DM1 × DM2, cetoacidose, água, potássio e complicações"] + _verdes]
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
# ordem pela compreensão do mecanismo (revisão geral, F-20261121-CLAUDE-02): ordem.json lista as chaves; as que faltarem vão ao fim na ordem dos slides
if (HERE / "ordem.json").exists():
    _ORD = {k: i for i, k in enumerate(_json.loads((HERE / "ordem.json").read_text()))}
    CARDS.sort(key=lambda c: (_ORD.get(c["key"], 10**6), int(_re.search(r"\d+", c["evid"]).group())))
