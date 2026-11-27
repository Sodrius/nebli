# Especificação — UC21 DIC I · Caso 04 Insuficiência hepática (texto oficial do caso com 15 páginas = "lâminas").
# Deck-guia (F-20261120-CLAUDE-15) com visão geral do mecanismo e comparações em cada eixo (F-20261121-CLAUDE-01); AnKing primeiro.
import importlib.util as _ilu, json as _json, pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar

_s = _ilu.spec_from_file_location("varredura", HERE / "varredura.py"); V = _ilu.module_from_spec(_s); _s.loader.exec_module(V)
COPIA = _json.loads((HERE / "busca" / "copias-nebli.json").read_text())

PIPELINE_VERSAO = 20
SECOES_MOTIVO = "seções First Aid de cirrose e hipertensão portal, doença hepática alcoólica, icterícia, bilirrubina, encefalopatia e arquitetura hepática"
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc21-dic04-20261121a"
SHORT = "dic04"
LESSON = "2026-uc21-dic-04-insuficiencia-hepatica"
DECK = "NEBLI::UC21::Grandes insuficiências::04 Insuficiência hepática"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20 + PLANO-UC21-DIC (visão geral e comparações), 21/11/2026"
FIGS = ["dic04-spiders.png", "dic04-ginecomastia-ascite.png", "dic04-liquido-ascitico.png", "dic04-cirrose-nodulos.png", "dic04-hepatite-alcoolica.png", "dic04-eda-varizes.png"]
MEDIA = {n: f"img/{n}" for n in FIGS}
BUSCA = ("Três caminhos (21/11/2026): 22 seções do AnKing do tema (91 HY decididos em busca/varredura-anking.json; tratamento e detalhe laboratorial fora pelo pedido de Davi); "
         "palavra e significado para os itens sem HY (busca/semantica.jsonl); cópias NEBLI vivas entram associadas. ")
EXCLUIDOS = []
FORA_DO_RECORTE = []
IMG = lambda n, w=760: f'<br><br><img src="{n}" style="width:100%;max-width:{w}px;height:auto">'
FIG = lambda n, w=760: f'<img src="{n}" style="width:100%;max-width:{w}px;height:auto"><br>'
PT = lambda *pares: "<br><br><b>Em português</b><br>" + "<br>".join(f"{a} = {b}" for a, b in pares)
L = lambda t: "busquei nas 22 seções do tema, por palavra e por significado em AnKing, externos e NEBLI vivo: " + t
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
 A("dois-problemas", "<b>Cirrhosis</b> causes two independent problems: losing working hepatocytes, so synthesis and clearance fail, and a stiff scarred liver that raises {{c1::portal}} pressure",
   "V-pilar", "B4", "a visão geral da cirrose", 1, "objetivo do caso e Robbins p. 843",
   "Each sign of the patient belongs to one of the two: jaundice, bleeding, encephalopathy, estrogen signs <b>×</b> ascites, varices, spleen" + PT(("portal pressure", "pressão portal")),
   ["L1a", "F2p18"], "o AnKing trata cirrose e hipertensão portal em cards soltos; nenhum dá as duas faces juntas"),
 A("agressao-falencia-cirrose", ORG("<b>Liver disease</b> in three steps:<br><br>Hepatocytes dying, enzymes leak: {{c1::injury}}<br>Albumin, clotting and ammonia clearance lost: {{c1::failure}}<br>Fibrous bands surround {{c1::regenerative nodules}}"),
   "V-pilar", "B4", "agressão × falência × cirrose", 1, "pergunta 3 do caso",
   "This patient had all three: high AST and GGT, low albumin with long PT, and a small nodular liver" + PT(("injury", "agressão"), ("failure", "falência")),
   ["L1a"], "nenhum card separa as três etapas"),
 A("reserva-hepatica", "Signs of <b>liver failure</b> appear only after about {{c1::80 to 90}}% of hepatic function is lost, because the liver has a large reserve",
   "A-aula", "B4", "por que a falência chega tarde", 1, "Robbins p. 843", "So a cirrhotic can look well for years and then <b>decompensate</b> quickly",
   ["LV1"], "nenhum card dá a reserva funcional do fígado"),
 A("massa-muscular", "Thin arms and legs with a swollen belly in <b>cirrhosis</b>: muscle {{c1::wasting}} from poor protein synthesis and catabolism, plus ascites",
   "A-aula", "B4", "por que emagrece com barriga grande", 3, "HMA do caso", "Weight may even rise because of <b>ascitic fluid</b>" + PT(("wasting", "consumo muscular")),
   ["L3c"], "nenhum card de sarcopenia na cirrose"),
 A("ictericia-tipos", FIG("dic04-ictericia.png") + ORG("<b>Jaundice</b> by where bilirubin backs up:<br><br>Too much heme (hemolysis): {{c1::prehepatic}}<br>Sick hepatocytes: {{c1::hepatic}}<br>Bile cannot leave (obstruction): {{c1::posthepatic}}"),
   "V-pilar", "B5", "os três tipos de icterícia", 4, "pergunta 4 do caso e figura 1",
   "Prehepatic: unconjugated, clear urine<br>Hepatic: both rise<br>Posthepatic: conjugated, dark urine, pale stools" + PT(("prehepatic", "pré-hepática"), ("posthepatic", "pós-hepática")),
   ["L11c", "L3b"], "o AnKing tem cada tipo separado; nenhum organizador dos três"),
 A("rn-x-cirrotico", "A newborn with hemolytic disease has jaundice with {{c1::clear}} urine, because unconjugated bilirubin is bound to albumin and not filtered; the <b>cirrhotic</b>'s conjugated bilirubin darkens the urine",
   "V-pilar", "B5", "icterícia hemolítica × hepática", 11, "pergunta 4a e 4b do caso",
   "Unconjugated = water-insoluble; conjugated = water-soluble and filtered" + PT(("clear", "clara")),
   ["L11c", "L3b"], "o AnKing tem solubilidade e urina escura soltas; nenhum card contrapõe as duas icterícias do caso"),
 A("bilirrubina-caso", "In this patient <b>direct bilirubin</b> is high (6.5) and indirect nearly normal: the liver still conjugates, and the defect is in {{c1::excretion}} into bile",
   "V-prova", "B5", "ler a bilirrubina do caso", 6, "exames do caso e correção do relatório p. 7",
   "The group report said indirect bilirubin rose; the exam shows the opposite" + PT(("excretion", "excreção")),
   ["L6a", "F2p7"], "nenhum card lê a bilirrubina do caso"),
 A("figado-pequeno", "A small liver with an irregular contour on <b>ultrasound</b> reflects {{c1::fibrosis}} retracting the organ around nodules",
   "A-aula", "B3", "ler o ultrassom", 6, "laudo do ultrassom do caso", "Fresh at autopsy it would be firm, small and <b>micronodular</b>" + PT(("fibrosis", "fibrose")),
   ["L6d", "L14c"], "nenhum card lê o ultrassom da cirrose"),
 A("estrogenio-figura", FIG("dic04-spiders.png") + "Red papules with radiating vessels on the <b>chest</b> of a cirrhotic: {{c1::spider}} angiomas from estrogen the liver no longer clears",
   "A-aula", "B4", "reconhecer as aranhas vasculares", 5, "figura 2 do caso",
   "Same cause: palmar erythema and gynecomastia" + IMG("dic04-ginecomastia-ascite.png") + PT(("spider angiomas", "aranhas vasculares")),
   ["L5a", "L4a"], "o AnKing descreve os sinais em texto, sem a foto"),
 A("colateral-figura", FIG("dic04-colateral.png") + "Dilated veins radiating over a <b>distended abdomen</b> in cirrhosis are portosystemic {{c1::collaterals}}",
   "A-aula", "B6", "reconhecer a circulação colateral", 5, "figura 5 do caso",
   "Periumbilical veins carry portal blood to the systemic veins (caput medusae when around the umbilicus)" + PT(("collaterals", "colaterais")),
   ["L4b"], "o AnKing cita cabeça de medusa sem a foto"),
 A("ascite-mecanismos", ORG("<b>Ascites</b> in cirrhosis builds from:<br><br>High sinusoidal pressure pushes fluid out: portal {{c1::hypertension}}<br>Low albumin cannot hold it: low {{c1::oncotic}} pressure<br>Kidney sees low effective volume: {{c2::RAAS}} retains sodium"),
   "V-pilar", "B6", "os mecanismos da ascite", 11, "pergunta 5a do caso e slides do grupo p. 18",
   "Liver lymph also overflows through the capsule<br>RAAS = renin-angiotensin-aldosterone system" + PT(("oncotic pressure", "pressão oncótica")),
   ["L11d", "F3p18"], "o AnKing diz que a hipertensão portal causa ascite, sem a soma dos mecanismos"),
 A("gasa", FIG("dic04-liquido-ascitico.png") + "<b>Clear yellow ascites</b> with serum minus ascitic albumin of at least 1.1 g/dL is a transudate pushed out by {{c1::portal hypertension}}",
   "V-pilar", "B7", "GASA alto × baixo", 7, "pergunta 5b do caso",
   "<b>Below 1.1</b>: peritoneal cause, such as infection or tumor<br>This patient: 1.4" + PT(("portal hypertension", "hipertensão portal")),
   ["L7a", "F2p9"], "nenhum card de GASA no acervo"),
 A("pbe", "<b>Spontaneous bacterial peritonitis</b> needs at least {{c1::250}} neutrophils/mm³ in ascitic fluid; this patient had 180, so no infection",
   "A-aula", "B7", "critério de PBE", 7, "tabela do líquido ascítico do caso",
   "Gut bacteria crossing a congested bowel wall infect the ascites", ["L7b"], "nenhum card de PBE no acervo"),
 A("portal-consequencias", ORG("<b>Portal hypertension</b> leads to:<br><br>Fluid in the peritoneum: {{c1::ascites}}<br>Collaterals that can rupture and bleed: {{c1::varices}}<br>A congested, enlarged {{c1::spleen}}"),
   "V-pilar", "B6", "as consequências da hipertensão portal", 8, "Robbins p. 847 e pergunta 6a do caso",
   "Varices form in the distal esophagus, where portal and systemic veins meet" + IMG("dic04-varizes.png") + PT(("varices", "varizes"), ("spleen", "baço")),
   ["LV3", "L2a", "L8a", "F2p10"], "o AnKing tem as consequências soltas; nenhum organizador"),
 A("melena", "Black, tarry, foul-smelling stool after <b>upper GI bleeding</b> is {{c1::melena}}: blood digested along the gut",
   "A-aula", "B6", "o que é melena", 8, "evolução 2 do caso", "Hematemesis is the same blood vomited before digestion" + PT(("melena", "melena")),
   ["L8c"], "nenhum card de melena no acervo"),
 A("sangue-amonia", "<b>Bleeding varices</b> worsen encephalopathy because blood in the gut is protein that bacteria turn into {{c1::ammonia}}, which bypasses the liver through collaterals",
   "V-prova", "B4", "por que a hemorragia precipita a encefalopatia", 8, "pergunta 7b do caso",
   "Encephalopathy is reversible once ammonia falls; shock and low liver perfusion make clearance worse" + PT(("ammonia", "amônia")),
   ["L8d"], "o AnKing cita proteína da dieta, não o sangue digestivo nem os atalhos"),
 A("gaso-mista", "This patient's <b>gas after the bleed</b> (pH 7.12, PCO₂ 55, HCO₃⁻ 6.5) is a {{c1::mixed}} acidosis: lactate from shock plus CO₂ retained in coma",
   "V-pilar", "B7", "ler a gasometria do caso", 9, "pergunta 8b do caso",
   "Shock, coagulopathy, encephalopathy and this acidosis together led to death" + PT(("mixed acidosis", "acidose mista")),
   ["L9a", "F2p18"], "nenhum card lê a gasometria do caso"),
 A("figado-irrigacao", ORG("<b>Liver blood supply</b>:<br><br>Portal vein, about 70%: {{c1::nutrients}} from the gut<br>Hepatic artery, about 30%: {{c1::oxygen}}"),
   "V-pilar", "B2", "a dupla irrigação", 10, "pergunta 1d do caso",
   "Everything absorbed passes the liver before the systemic circulation (first-pass)" + PT(("nutrients", "nutrientes")),
   ["L10c", "F2p4"], "nenhum card da dupla irrigação com a função de cada vaso"),
 A("figado-metabolismo", ORG("<b>Liver</b> handling of nutrients:<br><br>Stores glucose as {{c1::glycogen}} and makes new glucose<br>Turns amino-acid nitrogen into {{c1::urea}}<br>Exports albumin and {{c1::clotting factors}}"),
   "V-pilar", "B2", "o metabolismo que a falência perde", 10, "pergunta 1b do caso",
   "Losing each one explains a sign: hypoglycemia, high ammonia, edema and bleeding" + PT(("clotting factors", "fatores de coagulação")),
   ["F2p3", "F2p1"], "nenhum organizador das funções metabólicas do fígado"),
 A("sinusoide", "Hepatocyte proteins reach the plasma directly because the <b>sinusoid</b> has a fenestrated, discontinuous endothelium over the space of {{c1::Disse}}",
   "A-aula", "B2", "a especialização da circulação hepática", 10, "pergunta 1e do caso",
   "In cirrhosis collagen fills this space and the fenestrae close (capillarization)" + PT(("space of Disse", "espaço de Disse")),
   ["L10d", "LV4"], "o AnKing fala do espaço de Disse pelas estreladas, não pela troca"),
 A("cirrose-figura", FIG("dic04-cirrose-nodulos.png") + "This liver section shows bands of <b>fibrosis</b> surrounding islands of hepatocytes: the regenerative {{c1::nodules}} of cirrhosis",
   "V-pilar", "B3", "reconhecer a cirrose na lâmina", 10, "figura 9B do caso",
   "Nodules lose the normal lobule, so blood and bile flow are disorganized" + PT(("nodules", "nódulos")),
   ["L10a", "L14c"], "o AnKing descreve a cirrose em texto, sem a lâmina"),
 A("hepatite-figura", FIG("dic04-hepatite-alcoolica.png") + "Inflammation, injured hepatocytes and eosinophilic inclusions in <b>zone 3</b> of a heavy drinker's liver: alcoholic {{c1::hepatitis}}",
   "A-aula", "B3", "reconhecer a hepatite alcoólica na lâmina", 10, "figura 9A do caso",
   "Steatosis → hepatitis → cirrosis is the sequence of alcohol injury<br>Steatosis alone reverses with abstinence" + PT(("alcoholic hepatitis", "hepatite alcoólica")),
   ["L10a"], "o AnKing descreve Mallory em texto, sem a lâmina"),
 A("etanol-vias", ORG("<b>Ethanol</b> metabolism in the hepatocyte:<br><br>Ethanol to acetaldehyde, in the cytosol: {{c1::alcohol}} dehydrogenase<br>Acetaldehyde to acetate, in the mitochondrion: {{c1::aldehyde}} dehydrogenase<br>Heavy drinking adds the microsomal system: {{c2::MEOS}} (CYP2E1)"),
   "V-pilar", "B3", "as vias do etanol", 11, "pergunta 2b do caso",
   "MEOS = microsomal ethanol-oxidizing system; it uses NADPH and makes free radicals" + PT(("dehydrogenase", "desidrogenase")),
   ["L11a", "F2p6", "F2p5"], "nenhum organizador das vias do etanol no acervo do tema"),
 A("nadh-lactato", "Excess <b>NADH</b> from ethanol diverts pyruvate to {{c1::lactate}} and blocks gluconeogenesis, so drinkers get lactic acidosis and fasting hypoglycemia",
   "V-pilar", "B3", "álcool → acidose e hipoglicemia", 12, "pergunta 8a do caso",
   "NADH also favors ketone bodies and fat synthesis (steatosis)" + PT(("lactate", "lactato")),
   ["L11b", "F2p14", "F2p15"], "o AnKing cita hipoglicemia de jejum, não o mecanismo pelo NADH"),
 A("broncoaspiracao", "Crackles and low saturation after <b>hematemesis</b> in a drowsy patient suggest {{c1::aspiration}} of blood into the lungs",
   "A-aula", "B1", "o pulmão depois da hemorragia", 12, "pergunta 7c do caso",
   "Lower consciousness removes airway protection" + PT(("aspiration", "broncoaspiração")),
   ["L12c", "F2p13"], "nenhum card de aspiração no acervo do tema"),
 A("ast-mitocondria", "AST rises more than ALT in <b>alcoholic liver disease</b> because most AST sits in {{c1::mitochondria}} damaged by acetaldehyde",
   "A-aula", "B3", "por que AST > ALT", 13, "pergunta 9a do caso e relatório p. 16",
   "ALT also needs vitamin B6, often low in drinkers; both are B6-dependent aminotransferases" + PT(("mitochondria", "mitocôndrias")),
   ["F2p16", "L13a"], "o AnKing dá AST > ALT sem o porquê"),
 A("balonizacao", "A hepatocyte injured by alcohol loses <b>ATP</b>, its Na⁺/K⁺ pump fails, sodium and water enter and it swells: {{c1::ballooning}}",
   "A-aula", "B3", "o mecanismo da balonização", 14, "pergunta 10a do caso",
   "Swollen pale hepatocytes mark ongoing alcoholic hepatitis" + PT(("ballooning", "balonização")),
   ["L14a"], "o AnKing descreve a balonização sem a bomba"),
 A("documentos", ORG("<b>Documents</b> in hospital care:<br><br>Signed on admission, generic duties: {{c1::responsibility}} term<br>Agreement to a specific, explained procedure: {{c1::informed consent}}<br>Wishes recorded in advance for incapacity: {{c1::living will}}"),
   "R-detalhe", "B8", "os três documentos", 9, "pergunta 11 do caso",
   "Consent is a process of information, not a signature on admission" + PT(("living will", "testamento vital"), ("informed consent", "TCLE")),
   ["L9b", "F2p19", "L14d"], "nenhum card no acervo"),
 A("necropsia", "Outside legal cases such as violent or suspicious death, a clinical autopsy needs the {{c1::family}}'s consent, even in a <b>university hospital</b>",
   "R-detalhe", "B8", "necropsia e autorização", 9, "pergunta 12 do caso",
   "The wife was right to ask and to complain to the ombudsman" + PT(("family", "família")),
   ["L9c", "F2p20", "F2p21"], "nenhum card no acervo"),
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
        if x: c["extra"] = x

_geral_path = HERE / "geral-aplicada.json"
if _geral_path.exists():
    _geral = _json.loads(_geral_path.read_text())
    for c in CARDS:
        if c["key"] in _geral["fix"]:
            ajuste = _geral["fix"][c["key"]]
            c["text"], c["extra"] = ajuste["text"], ajuste["extra"]
    for n in _geral["new"]:
        CARDS.append(A(n["chave"], n["frente"], n["cor"], n["bloco"], n["alvo"], n["slide"],
                       n["motivo"], n["verso"], n["itens"], n["motivo"]))

finalizar(CARDS, HERE, BUSCA)
REESCRITA_MOTIVOS = _json.loads((HERE / "reescrita-motivos.json").read_text()) if (HERE / "reescrita-motivos.json").exists() else {}
OV = _json.loads((HERE / "extra-override.json").read_text()) if (HERE / "extra-override.json").exists() else {}
for c in CARDS:
    if c["key"] in OV:
        c["fields_override"] = OV[c["key"]]
VERSO = {}
DUPLICACAO = {"sangue-amonia": "ganho: o AnKing 1486522695665 diz que a amônia causa a encefalopatia; este card explica por que a hemorragia a precipita (proteína do sangue e atalhos portossistêmicos)"}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {
 "dic04-eda-varizes.png": "varizes esofágicas na endoscopia (figura 8 do caso)",
 "dic04-spiders.png": "aranhas vasculares no tórax (figura 2 do caso)",
 "dic04-ginecomastia-ascite.png": "ginecomastia e ascite (figura 4 do caso)",
 "dic04-liquido-ascitico.png": "líquido ascítico amarelo-citrino do paciente (figura 7A)",
 "dic04-cirrose-nodulos.png": "fibrose em ponte com nódulos de regeneração (figura 9B)",
 "dic04-hepatite-alcoolica.png": "inflamação e hepatócitos lesados com Mallory (figura 9A)",
}
REVISAO = {}
ESCOPO = {"objetivo": "cirrose alcoólica descompensada: falência hepatocelular e hipertensão portal", "centrais": [["núcleo do caso", "__VERDES__"]],
          "exemplos": ["B1"], "outras_aulas": ["UC08 Fígado (anatomia e histologia)", "UC03 Edema"]}
_verdes = [c["key"] for c in CARDS if _re.match(r"\s*V-(pilar|prova)", str(c.get("motivo", "")))]
ESCOPO["centrais"] = [["núcleo do caso: fígado normal, álcool, falência, icterícia e hipertensão portal"] + _verdes]
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
# ordem pela compreensão do mecanismo (revisão geral, F-20261121-CLAUDE-02): ordem.json lista as chaves; as que faltarem vão ao fim na ordem dos slides
if (HERE / "ordem.json").exists():
    _ORD = {k: i for i, k in enumerate(_json.loads((HERE / "ordem.json").read_text()))}
    CARDS.sort(key=lambda c: (_ORD.get(c["key"], 10**6), int(_re.search(r"\d+", c["evid"]).group())))
