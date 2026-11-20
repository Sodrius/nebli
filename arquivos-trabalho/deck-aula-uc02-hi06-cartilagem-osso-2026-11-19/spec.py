# Especificação — 06 Tecido cartilaginoso e ósseo (UC02 P1, Histologia; 159 lâminas, duas aulas). Pipeline v20.
# Morfologia: toda estrutura das lâminas, do simulado e do laminário tem IO do Kenhub (módulo Cartilagem e osso) ou figura da lâmina.
# A janela C (Anatomia 08 Generalidades dos ossos) já tem cards vivos de ossificação e periósteo: entram por associação.
import json as _json, pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, kh, ORG, finalizar, acervo, _call

PIPELINE_VERSAO = 20
REESCRITA_MOTIVOS = {**{f"ak{n}": {"Text": "formatação tirada de dentro das lacunas (regra de forma); conteúdo igual"} for n in (1497379531634, 1497378883453, 1497379005837, 1497378692922)}, "ak1497379939080": {"Text": "lacuna reduzida a remodeling, com and resorption fora dela (regra de forma: lacuna até 3 palavras); conteúdo igual"}, "ak1497379168285": {"Text": "negrito tirado de dentro das lacunas (regra de forma); conteúdo igual"}, "ak1497379561184": {"Text": "lacuna reduzida a monocyte/macrophage, com lineage precursors fora dela e sem negrito (regra de forma: lacuna até 3 palavras); conteúdo igual"}}
_MOT_AK = "formatação tirada de dentro da lacuna ou crédito de figura retirado (regras de forma e de imagem); conteúdo igual"
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc02-hi06-20261119a"
SHORT = "hi06"
LESSON = "2026-uc02-histologia-06-cartilagem-osso"
DECK = "NEBLI::UC02::P1::Histologia::06 Tecido cartilaginoso e ósseo"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20 (etapas travadas), 19/11/2026"
IMGS = ("hi06-pericondrio-camadas.png", "hi06-matrizes.png", "hi06-capsular.png", "hi06-zona-clara.png", "hi06-espicula-mista.png", "hi06-osso-primario.png", "hi06-osso-lamelar.png", "hi06-picrosirius.png")
MEDIA = {n: f"img/{n}" for n in IMGS}
IMG = lambda n: f'<br><br><img src="{n}" style="width:100%;max-width:850px;height:auto">'
FIG = lambda n: f'<img src="{n}" style="width:100%;max-width:850px;height:auto"><br>'
BUSCA = ("Caminhos (19/11/2026): seções de recurso do AnKing (busca/secoes: FirstAid Musculoskeletal 19_Bone_formation e 20_Cell_biology_of_bone); "
         "palavra-chave em AnKing e Referências Externas, inclusive Kenhub (busca/anking.txt); NEBLI vivo lido nos decks UC02 Anatomia 08 e 10 e nas aulas 02 e 04 de histologia. ")
EXCLUIDOS = [
 (1792603707123, "IO 'núcleo de condrócito' do Kenhub: repete o IO do condrócito"),
 (1792603707125, "IO 'camada calcificada' da cartilagem articular: zonas da cartilagem articular não são dadas na aula"),
 (1792603707130, "IO 'camada tangencial' da cartilagem articular: não dada na aula"),
 (1792603707131, "IO 'camada transicional' da cartilagem articular: não dada na aula"),
 (1792603707132, "IO 'camada radial' da cartilagem articular: não dada na aula"),
 (1792603707135, "IO 'epiderme' na lâmina da orelha: estrutura de outra aula"),
 (1792603707154, "IO 'artéria e veia periosteais': vasos nomeados não são dados na aula"),
 (1792603707155, "IO 'feixe neurovascular cortical': detalhe além da aula (o canal de Havers com vasos entra)"),
 (1792603707156, "IO 'feixe neurovascular medular': detalhe além da aula"),
 (1792603707157, "IO 'endósteo osteonal': a aula trata o endósteo como um só (IO do endósteo entra)"),
 (1792603707158, "IO 'endósteo medular': a aula trata o endósteo como um só (IO do endósteo entra)"),
 (1792603707137, "IO 'lamelas circunferenciais': repete os IO das externas e internas, que entram"),
 (1792603707152, "IO 'lamela óssea': repete as lamelas concêntricas do ósteon, que entram"),
]
FORA_DO_RECORTE = ["Doenças ósseas (osteomalacia, raquitismo, osteoporose em detalhe, tumores): patologia; só a osteoporose por falta de estrógeno entra pelo AnKing.",
                   "Hormônios do osso (paratormônio, calcitonina, hormônio do crescimento) em detalhe: fisiologia endócrina; o RANKL entra.",
                   "Articulações: anatomia da janela C."]
L = LESSON
_COR = {"V": "verde", "A": "azul", "R": "rosa"}


def K(nid, cod, bloco, alvo, slide, motivo, **kw):
    c = acervo(nid, cod, bloco, alvo, slide, motivo, lesson=L, run_id=RUN_ID, **kw)
    if not c.get("itens"):
        c["itens"] = list(kw.get("itens", []))
    return c


def KH(key, nid, cod, bloco, alvo, slide, motivo, itens):
    vivas = _call("findNotes", query=f'"tag:NEBLI::source::nid-{nid}" -"tag:NEBLI::retirado::*" -"tag:NEBLI::run::{RUN_ID}"')
    if vivas:
        return sh(vivas[0], _COR[cod[0]], bloco, alvo, slide, motivo + "; a nota já é de outra aula e entra aqui por associação", itens=list(itens))
    return kh("kh-" + key, nid, cod, bloco, alvo, slide, motivo, itens=list(itens))


def S(nid, cor, bloco, alvo, slide, motivo, itens):
    return sh(nid, cor, bloco, alvo, slide, motivo + "; cópia NEBLI viva de outra aula, entra por associação", itens=list(itens))


def LAC(t):
    return (f'busquei {t} por palavra-chave no AnKing e nas Referências Externas, inclusive Kenhub (busca/anking.txt), e li os decks vivos UC02 Anatomia 08 e 10 '
            'e as aulas 02 e 04 de histologia: nenhum card curto diz a relação deste item')


CARDS = [
 # ───────── B1 · cartilagem: funções e características ─────────
 au("conjuntivos-especiais-org", ORG("<b>Specialized connective tissues</b> by their matrix:<br><br>Cells that store fat with little matrix: {{c1::adipose}} tissue<br>Firm, avascular, highly hydrated matrix: {{c1::cartilage}}<br>Mineralized, rigid matrix: {{c1::bone}}"),
    "A-aula", "B1", "conjuntivos especializados", 3, "lâmina 3", organizador=True,
    extra="All come from mesenchyme and consist of cells in a matrix they produce<br>Blood-forming tissue is the fourth special type",
    itens=["L3", "L11", "L12", "L67"], lacuna=LAC('"specialized connective tissue cartilage bone adipose"')),
 au("cartilagem-funcoes-org", ORG("<b>Cartilage functions</b>:<br><br>Keeps the trachea open and the ear in shape: {{c1::support}} of soft tissues<br>Covers bone ends so they glide and cushion shocks: lining of {{c1::joint}} surfaces<br>Template that bone replaces in the embryo: formation and {{c1::growth}} of long bones"),
    "A-aula", "B1", "funções da cartilagem", 9, "lâminas 7–9, resumo e Liao", organizador=True,
    extra="The firm, hydrated matrix bears pressure and stays smooth.",
    itens=["L9", "F1p1", "F22p93"], lacuna=LAC('"cartilage functions support joint growth"')),
 au("cartilagem-avascular", "Cartilage is usually avascular and has no lymphatics or nerves, so its cells are fed by {{c1::diffusion}} through the hydrated matrix from capillaries of the perichondrium",
    "V-pilar", "B1", "nutrição por difusão", 13, "lâminas 12–13, Junqueira e P3 (hialina sem vasos nem nervos)",
    extra="Articular cartilage is fed by synovial fluid instead<br>A few blood vessels may cross cartilage to supply other tissues, but lymphatics never do",
    itens=["L12", "L13", "F42p146", "F42p148", "F16p6g"], lacuna=LAC('"cartilage avascular nutrition diffusion perichondrium"')),
 au("espessura-limitada", "Nutrients reach chondrocytes only by diffusion through the matrix, so the lack of capillaries limits the maximum {{c1::thickness}} of cartilage",
    "A-aula", "B1", "espessura limitada", 26, "lâmina 26 e Junqueira",
    extra="Deep cells are farthest from the perichondrial capillaries.",
    itens=["L26", "F42p148"], lacuna=LAC('"cartilage thickness limited diffusion"')),
 au("matriz-funcional", ORG("<b>Cartilage matrix</b>, about 95% of the volume, is mostly water (60 to 80%) and then:<br><br>15%, resists tension: {{c1::collagen}}<br>9%, holds the water: {{c1::proteoglycans}}<br>5%, binds cells to the matrix: {{c1::glycoproteins}}"),
    "V-pilar", "B1", "matriz como elemento funcional", 14, "lâminas 14 e 38 e falsa da lâmina 63 (pouca matriz)", organizador=True,
    extra="Cells are only 3 to 5% of the tissue, so firmness and resilience come from the matrix.",
    itens=["L14", "L38", "L63"], lacuna=LAC('"cartilage matrix composition percent"')),
 au("pericondrio-ausente", "Most cartilage is wrapped in perichondrium, but {{c1::articular}} cartilage and fibrocartilage have none",
    "V-prova", "B1", "onde falta pericôndrio", 15, "lâminas 15 e 20, P3 e falsa da lâmina 63 (sempre pericôndrio)",
    extra="Articular cartilage is fed by synovial fluid<br>Fibrocartilage merges with dense connective tissue",
    itens=["L15", "L20", "L63", "F16p6f", "F16p6g", "F22p98"], lacuna=LAC('"articular cartilage no perichondrium"')),
 K(1468250242901, "V-pilar", "B1", "colágeno tipo II", 28, "colágeno da cartilagem", itens=["L28", "L31", "L32"]),
 K(1488235653746, "A-aula", "B1", "cartilagem articular hialina", 15, "superfície articular de hialina", itens=["L15", "F1p1"]),
 au("tipos-cartilagem-org", ORG("<b>Cartilage types</b> by matrix fiber:<br><br>Fine type II collagen fibrils only: {{c1::hyaline}}<br>Type II plus a network of fibers that recoil after stretching: {{c1::elastic}}<br>Thick bundles of type I collagen: {{c1::fibrocartilage}}"),
    "V-pilar", "B1", "três tipos de cartilagem", 16, "lâminas 16 e 60, Junqueira e lâmina 63", organizador=True,
    extra="Hyaline is the most common and forms the embryo's first skeleton.",
    itens=["L16", "L63", "F42p146", "F22p94"], lacuna=LAC('"types of cartilage hyaline elastic fibrocartilage"')),

 # ───────── B2 · pericôndrio ─────────
 au("pericondrio-vasos", "Cartilage has no capillaries of its own, so the dense connective sheath around it, the {{c1::perichondrium}}, carries the blood and lymphatic vessels that nourish it and remove its wastes",
    "V-pilar", "B2", "função do pericôndrio", 20, "lâmina 20, P3 e Junqueira",
    extra="It is rich in type I collagen and is also the source of new chondrocytes.",
    itens=["L20", "F42p147", "F22p98", "F1p6"], lacuna=LAC('"perichondrium vessels nutrition cartilage"')),
 au("pericondrio-camadas", "The perichondrium has an outer {{c1::fibrous}} layer of collagen and fibroblasts and an inner chondrogenic layer whose cells divide and become chondroblasts",
    "V-prova", "B2", "camadas do pericôndrio", 19, "lâmina 19, P3 (camada condrogênica interna) e gabarito da monitoria",
    extra="The inner layer is continuous with the cartilage.",
    itens=["L19", "F16p6f", "F1p4", "F1p9", "F42p147", "F21p4"], lacuna=LAC('"perichondrium fibrous chondrogenic layers"')),
 KH("pericondrio", 1792603707129, "V-pilar", "B2", "pericôndrio", 20, "IO do Kenhub", ["L20", "F2p1", "F2p5", "F21p4"]),
 KH("pericondrio-fibrosa", 1792603707122, "A-aula", "B2", "camada fibrosa do pericôndrio", 19, "IO do Kenhub", ["L19", "F1p10"]),

 # ───────── B3 · condroblastos e condrócitos ─────────
 au("condrogenese", "In chondrogenesis, <b>mesenchymal</b> cells round up, retract their processes and multiply into basophilic {{c1::chondroblasts}} that start to secrete matrix",
    "V-prova", "B3", "condrogênese", 11, "lâmina 11, Junqueira e P3 (condroblasto não vem de fibroblasto)",
    extra="Cartilage arises from mesenchyme, not from fibroblasts<br>The secreted matrix then pushes the cells apart",
    itens=["L11", "F42p148", "F16p6h"], lacuna=LAC('"chondrogenesis mesenchymal cells chondroblasts"')),
 au("condroblasto-reserva", "Young <b>chondroblasts</b> store {{c1::lipids and glycogen}} to fuel their intense secretion of matrix",
    "R-detalhe", "B3", "reservas do condroblasto", 22, "lâmina 22",
    extra="They are the matrix-secreting cells at the periphery of the cartilage.",
    itens=["L21"], lacuna=LAC('"chondroblast lipid glycogen"')),
 au("condroblasto-condrocito", "Chondroblasts near the perichondrium and chondrocytes deep in the matrix are the same cell line at different stages of {{c1::maturity}}, and both secrete matrix",
    "A-aula", "B3", "condroblasto × condrócito", 21, "lâminas 21–22 e gabarito da monitoria (condroblasto não é célula-tronco)",
    extra="The chondroblast is already a differentiated cell, not a stem cell.",
    itens=["L21", "F1p6", "F1p9"], lacuna=LAC('"chondroblast chondrocyte maturity"')),
 KH("condroblasto", 1792603707124, "A-aula", "B3", "condroblasto", 21, "IO do Kenhub", ["L21", "F21p4"]),
 KH("condrocito", 1792603707115, "V-pilar", "B3", "condrócito", 24, "IO do Kenhub", ["L24", "L28", "F21p4", "F16p7i"]),
 KH("lacuna-cartilagem", 1792603707118, "A-aula", "B3", "lacuna", 23, "IO do Kenhub", ["L23", "L42"]),
 au("condrocito-forma", "Near the surface of cartilage the cells are flattened, while the more mature chondrocytes deeper inside are {{c1::rounded}}",
    "R-detalhe", "B3", "forma do condrócito", 24, "lâmina 24 e Junqueira",
    extra="This gradient shows cells moving inward as they mature.",
    itens=["L24", "F42p148"], lacuna=LAC('"chondrocyte shape periphery rounded deep"')),
 au("condrocito-superficie", "Chondrocytes live far from any vessel, and folds on their surface enlarge the area for {{c1::exchange}} with the matrix",
    "R-detalhe", "B3", "reentrâncias do condrócito", 25, "lâmina 25 e Junqueira",
    extra="The folds are larger and more frequent in young chondrocytes.",
    itens=["L25", "F42p148"], lacuna=LAC('"chondrocyte surface folds exchange"')),
 au("condrocito-anaerobio", "With no capillaries, oxygen tension in cartilage is low, so chondrocytes break down glucose {{c1::anaerobically}}, producing lactate",
    "A-aula", "B3", "metabolismo anaeróbio", 26, "lâmina 26 e Junqueira",
    extra="This is why cartilage can be thick only up to a limit.",
    itens=["L26", "F42p148"], lacuna=LAC('"chondrocyte anaerobic metabolism low oxygen"')),
 au("grupo-isogeno", "Daughter cells of a single chondroblast stay close because the rigid matrix holds them, forming an {{c1::isogenous}} group",
    "V-prova", "B3", "grupo isógeno", 27, "lâminas 27 e 42, simulado, P3 e falsa da lâmina 63 (não vem de fibroblastos)",
    extra="Up to eight cells, often sharing one lacuna<br>They form by interstitial growth",
    itens=["L27", "L42", "L63", "F2p6", "F2p7", "F16p6h", "F22p97"], lacuna=LAC('"isogenous group chondrocytes one chondroblast"')),
 KH("grupo-isogeno", 1792603707117, "V-pilar", "B3", "grupo isógeno", 27, "IO do Kenhub", ["L27", "F2p6", "F2p7", "F1p10"]),
 au("condronectina", "Chondrocytes secrete type II collagen, proteoglycans and {{c1::chondronectin}}, a glycoprotein that binds cells, collagen and glycosaminoglycans together",
    "A-aula", "B3", "condronectina", 39, "lâminas 28 e 39, Junqueira e gabarito da monitoria",
    extra="It also responds to mechanical, electric and chemical signals and directs chondrocyte synthesis.",
    itens=["L28", "L39", "F1p3", "F1p9"], lacuna=LAC('"chondronectin glycoprotein cartilage"')),

 # ───────── B4 · matriz ─────────
 au("colageno-tensao", "In cartilage matrix, type II collagen fibrils resist {{c1::tension}}, while the water held by proteoglycans resists compression",
    "A-aula", "B4", "colágeno resiste à tensão", 32, "lâminas 32 e 37 e Liao",
    extra="Collagen and elastin are flexible, so firmness comes from the glycosaminoglycans.",
    itens=["L32", "L37", "F22p93"], lacuna=LAC('"type II collagen tension cartilage"')),
 au("proteoglicano-escova", "A proteoglycan is a protein core from which unbranched chains of {{c1::glycosaminoglycans}} radiate like the bristles of a brush",
    "A-aula", "B4", "estrutura do proteoglicano", 34, "lâmina 34 e Junqueira",
    extra="In cartilage the chains are chondroitin sulfate and keratan sulfate.",
    itens=["L34", "L31", "F42p147"], lacuna=LAC('"proteoglycan core protein glycosaminoglycan brush"')),
 au("agregado-hialuronico", "Up to 200 proteoglycans bind one long molecule of {{c1::hyaluronic acid}}, forming giant aggregates that keep cartilage matrix rigid",
    "A-aula", "B4", "agregados de proteoglicanos", 35, "lâmina 35, Junqueira e resumo",
    extra="The aggregates attach to the type II collagen fibrils.",
    itens=["L35", "L31", "F42p147", "F1p3"], lacuna=LAC('"proteoglycan aggregate hyaluronic acid"')),
 au("agua-solvatacao", "Negatively charged glycosaminoglycans hold a large amount of {{c1::water}}, which lets cartilage absorb mechanical shocks like a spring",
    "V-pilar", "B4", "água de solvatação", 37, "lâminas 37–38, Junqueira, P3 e falsa da lâmina 63 (não é o colágeno que segura a água)",
    extra="Water makes up 60 to 80% of the matrix and also lets small molecules diffuse.",
    itens=["L37", "L38", "L63", "F42p146", "F16p6g"], lacuna=LAC('"glycosaminoglycans water of solvation shock absorption"')),
 au("matrizes-org", ORG("<b>Hyaline matrix</b> around an isogenous group, from the cells outward:<br><br>Narrow ring, most basophilic: {{c1::capsular}} matrix<br>Surrounding the whole group: {{c1::territorial}} matrix<br>Between groups, palest: {{c1::interterritorial}} matrix"),
    "A-aula", "B4", "matriz capsular, territorial e interterritorial", 40, "lâminas 40–41, resumo e Liao", organizador=True,
    extra="Proteoglycans are most concentrated near the cells." + IMG("hi06-matrizes.png"),
    itens=["L40", "L41", "F1p4", "F22p101", "F1p7"], lacuna=LAC('"capsular territorial interterritorial matrix"')),
 au("capsular-basofilia", "The capsular matrix right around chondrocytes stains deep purple because it is rich in {{c1::sulfated}} glycosaminoglycans",
    "A-aula", "B4", "basofilia da matriz capsular", 41, "lâmina 41 e Junqueira",
    extra="Its collagen is type VI (one student summary says IV, which is wrong).",
    itens=["L41", "F42p147"], lacuna=LAC('"capsular matrix basophilia sulfated glycosaminoglycans"')),
 KH("matriz-territorial", 1792603707128, "A-aula", "B4", "matriz territorial", 40, "IO do Kenhub", ["L40", "F1p8"]),
 kh("kh-matriz-interterritorial", 1792603707126, "A-aula", "B4", "matriz interterritorial", 40, "IO do Kenhub; nome PT corrigido de intraterritorial para interterritorial (lâminas 40 e 41)", nome="Matriz interterritorial", itens=["L40"]),
 KH("matriz-cartilaginosa", 1792603707113, "A-aula", "B4", "matriz cartilaginosa", 31, "IO do Kenhub", ["L31"]),

 # ───────── B5 · crescimento ─────────
 au("crescimento-org", ORG("<b>Cartilage growth</b>:<br><br>Mitosis of chondrocytes inside the existing mass: {{c1::interstitial}} growth<br>New chondroblasts from the perichondrium added at the surface: {{c1::appositional}} growth"),
    "V-pilar", "B5", "intersticial × aposicional", 43, "lâminas 43–46, P3, Liao e falsa da lâmina 63", organizador=True,
    extra="New cells at once make matrix, so the cartilage grows much more than its cell count",
    itens=["L43", "L46", "L63", "F16p6h", "F22p95", "F22p96", "F2p7"], lacuna=LAC('"interstitial appositional cartilage growth"')),
 au("aposicao-adulto", "As the matrix stiffens, chondrocytes can no longer push it apart, so after early life cartilage grows almost only by {{c1::apposition}} from the perichondrium",
    "A-aula", "B5", "intersticial só no início", 46, "lâmina 46 e Junqueira",
    extra="Interstitial growth persists mainly in the epiphyseal plate.",
    itens=["L46", "F42p149"], lacuna=LAC('"interstitial growth early appositional later"')),

 # ───────── B6 · tipos ─────────
 K(1497378642558, "A-aula", "B6", "molde de hialina", 48, "molde cartilaginoso da endocondral", itens=["L48", "L137"]),
 KH("hialina-traqueia", 1792603707127, "V-pilar", "B6", "cartilagem hialina da traqueia", 47, "IO do Kenhub", ["F2p1", "F2p2", "F2p13", "F21p4", "F1p1"]),
 au("elastica", "Elastic cartilage bends and springs back because, besides type II collagen, its matrix has a network of {{c1::elastic fibers}}, as in the ear and epiglottis",
    "V-prova", "B6", "cartilagem elástica", 51, "lâmina 51, simulado, Liao, Junqueira e lâmina 63 (epiglote)",
    extra="Like hyaline cartilage it has perichondrium and grows mainly by apposition, unlike the false item of slide 63.",
    itens=["L51", "L63", "F2p2", "F2p3", "F22p99", "F42p149", "F1p2"], lacuna=LAC('"elastic cartilage elastic fibers ear epiglottis"')),
 au("orceina", "The <b>elastic fibers</b> of elastic cartilage barely show in routine staining, so they are revealed with a special stain such as {{c1::orcein}}",
    "V-prova", "B6", "corar a elástica", 51, "simulado (elástica não corada em HE) e Junqueira",
    extra="With hematoxylin and eosin the matrix looks bluish, with pink areas where elastin concentrates.",
    itens=["F2p3", "F2p13", "F42p149"], lacuna=LAC('"elastic cartilage orcein stain"')),
 au("hialina-basofila", "Chondrocytes in lacunae inside a bluish-purple, <b>basophilic</b> matrix with no visible fibers identify {{c1::hyaline}} cartilage",
    "V-prova", "B6", "reconhecer hialina", 47, "simulado (matriz basófila da hialina) e Liao",
    extra="Its fine type II collagen fibrils have the same refractive index as the ground substance, so they do not show.",
    itens=["F2p13", "F2p1", "F22p97", "F42p146"], lacuna=LAC('"hyaline cartilage basophilic matrix recognize"')),
 KH("elastica-orelha", 1792603707133, "V-pilar", "B6", "cartilagem elástica da orelha", 51, "IO do Kenhub", ["L51", "F2p2", "F2p3", "F21p4"]),
 KH("fibras-elasticas", 1792603707134, "A-aula", "B6", "fibras elásticas", 51, "IO do Kenhub", ["L51"]),
 au("fibro-fileiras", FIG("hi06-fibrocartilagem-disco.png") + "In this intervertebral disc, chondrocytes lie in {{c1::rows}} between parallel bundles of collagen, the pattern of fibrocartilage",
    "V-prova", "B6", "condrócitos em fileiras", 56, "lâminas 54 e 56, simulado e P3 (tendão × fibrocartilagem)",
    extra="Rounded nuclei in lacunae mark chondrocytes, unlike the elongated nuclei of tendon fibrocytes.",
    itens=["L54", "L56", "F2p4", "F2p5", "F16p7i", "F22p100", "F1p8"], lacuna=LAC('"fibrocartilage chondrocytes rows collagen bundles"')),
 au("fibro-intermediaria", "Fibrocartilage has no perichondrium and always merges with the {{c1::dense connective}} tissue around it, being intermediate between that tissue and hyaline cartilage",
    "A-aula", "B6", "fibrocartilagem intermediária", 55, "lâminas 53 e 55 e Junqueira",
    extra="Its matrix mixes type I collagen of dense connective tissue with type II of hyaline cartilage.",
    itens=["L55", "L57", "L52", "F42p149"], lacuna=LAC('"fibrocartilage intermediate dense connective tissue no perichondrium"')),
 au("fibro-acidofila", "Fibrocartilage matrix stains pink because it is packed with type I {{c1::collagen}} fibers, with ground substance only around the lacunae",
    "A-aula", "B6", "matriz acidófila da fibrocartilagem", 58, "lâmina 58 e Junqueira",
    extra="The scarce glycosaminoglycans would stain purple.",
    itens=["L58", "L57"], lacuna=LAC('"fibrocartilage acidophilic collagen ground substance"')),
 au("fibro-locais", "Intervertebral discs, the pubic symphysis and tendon insertions into bone are made of {{c1::fibrocartilage}}, which resists tension and compression",
    "V-prova", "B6", "onde há fibrocartilagem", 59, "lâmina 59 e falsas da lâmina 63 (tendão não é fibrocartilagem, fibrocartilagem não forma ossos)",
    extra="A tendon itself is dense regular connective tissue.",
    itens=["L59", "L52", "L63", "F1p2"], lacuna=LAC('"fibrocartilage intervertebral disc pubic symphysis"')),
 KH("fibrocartilagem", 1792603707120, "V-pilar", "B6", "fibrocartilagem", 56, "IO do Kenhub", ["L56", "L54", "F2p4", "F21p4"]),
 KH("fasciculos-colageno", 1792603707116, "A-aula", "B6", "fascículos colágenos", 57, "IO do Kenhub", ["L57"]),
 au("nucleo-pulposo", "The soft, water-rich center of an intervertebral disc, full of hyaluronic acid, is the {{c1::nucleus pulposus}}, surrounded by the fibrocartilage of the annulus fibrosus",
    "R-detalhe", "B6", "disco intervertebral", 59, "Junqueira",
    extra="It cushions pressure on the vertebrae.",
    itens=["F42p150"], lacuna=LAC('"nucleus pulposus annulus fibrosus"')),

 # ───────── B7 · degeneração e regeneração ─────────
 au("degeneracao", "With aging, the matrix of hyaline cartilage tends to {{c1::calcify}}, and its chondrocytes die",
    "A-aula", "B7", "calcificação degenerativa", 61, "lâmina 61 e Junqueira",
    extra="Crystals block diffusion to the cells.",
    itens=["L61", "F42p149"], lacuna=LAC('"cartilage degeneration calcification aging"')),
 au("regeneracao", "Cartilage has no vessels and few cells, so it repairs poorly and large lesions heal with a {{c1::scar}} of dense connective tissue made by the perichondrium",
    "V-prova", "B7", "regeneração ruim", 62, "lâmina 62, P3 e gabarito da monitoria",
    extra="Small lesions in children may be repaired with new cartilage.",
    itens=["L62", "F16p6h", "F42p149", "F1p5", "F1p9", "F1p10"], lacuna=LAC('"cartilage regeneration poor scar perichondrium"')),

 # ───────── B8 · osso: definição, funções e matriz ─────────
 au("osso-mineral", "What sets bone apart from other connective tissues is its {{c1::mineralized}} matrix, which makes it rigid enough to support and protect",
    "V-pilar", "B8", "mineralização define o osso", 67, "lâmina 67 e falsas da lâmina 158",
    extra="Bone is not cartilage that mineralized, nor an epithelium.",
    itens=["L67", "L158", "F42p152"], lacuna=LAC('"bone mineralized matrix defines"')),
 au("osso-ativo", "Despite its rigidity, bone is richly vascularized and metabolically very {{c1::active}}",
    "V-prova", "B8", "osso metabolicamente ativo", 67, "lâmina 67 e falsa da lâmina 158",
    extra="It is constantly remodeled and exchanges calcium with the blood.",
    itens=["L67", "L158"], lacuna=LAC('"bone metabolically active vascularized"')),
 au("reservatorio-calcio", "Bone stores calcium and phosphate and releases them as needed, so it keeps their concentration in the {{c1::blood}} constant",
    "A-aula", "B8", "reserva de cálcio", 68, "lâminas 68 e 159 e Junqueira",
    extra="Young, less mineralized lamellae exchange calcium most easily.",
    itens=["L68", "L159", "F42p164", "F6p1"], lacuna=LAC('"bone calcium reservoir calcemia"')),
 au("alavanca", "Bones act as {{c1::levers}} for skeletal muscles, turning their contraction into useful movement",
    "R-detalhe", "B8", "osso como alavanca", 68, "mapa mental e Junqueira",
    extra="Bone also protects organs and houses the blood-forming marrow.",
    itens=["F6p1", "F42p152"], lacuna=LAC('"bone lever muscles movement"')),
 S(1794896693684, "azul", "B8", "99% do cálcio", 68, "A-aula: osso guarda quase todo o cálcio (Anatomia 08)", ["L68"]),
 au("matriz-ossea-proporcao", "Bone matrix is roughly half {{c1::inorganic}}, mostly hydroxyapatite, and half organic, mostly type I collagen",
    "A-aula", "B8", "partes da matriz óssea", 70, "lâminas 70–73 e mapa mental",
    extra="The mineral resists compression and the collagen resists tension.",
    itens=["L70", "F6p1", "L158"], lacuna=LAC('"bone matrix inorganic organic proportion"')),
 au("hidroxiapatita", "The calcium phosphate crystals of bone are {{c1::hydroxyapatite}}, and their hydration shell lets ions exchange with the interstitial fluid",
    "A-aula", "B8", "hidroxiapatita", 72, "lâmina 72 e Junqueira",
    extra="Magnesium, sodium and citrate appear in small amounts.",
    itens=["L72", "F42p154", "F22p103"], lacuna=LAC('"hydroxyapatite hydration shell ion exchange"')),
 K(1468250234549, "A-aula", "B8", "colágeno tipo I do osso", 73, "colágeno do osso", itens=["L73", "L158", "F42p155"]),
 au("osso-quebradico", "Bone stripped of mineral bends like a tendon, and bone stripped of collagen becomes {{c1::brittle}}, so hydroxyapatite and collagen together give hardness and toughness",
    "V-prova", "B8", "mineral + colágeno", 74, "lâminas 74 e 102, Junqueira e lâmina 158",
    extra="Acid removes the mineral but leaves collagen intact.",
    itens=["L74", "L102", "L158", "F42p155"], lacuna=LAC('"decalcified bone flexible collagen removed brittle"')),
 KH("matriz-ossea", 1792603707114, "A-aula", "B8", "matriz óssea", 69, "IO do Kenhub", ["L69"]),
 KH("osteoide", 1792603707148, "V-pilar", "B8", "osteoide", 69, "IO do Kenhub", ["L69", "F42p163"]),

 # ───────── B9 · células ─────────
 S(1794791979243, "verde", "B9", "células do osso", 75, "V-pilar: organizador osteoblasto, osteócito, osteoclasto (Anatomia 08)", ["L75"]),
 K(1497379370911, "A-aula", "B9", "origem do osteoblasto", 76, "osteoblasto da célula mesenquimal", itens=["L76"]),
 au("osteoprogenitora", "Osteoblasts come from {{c1::osteoprogenitor}} cells of mesenchymal origin, whereas osteoclasts come from hematopoietic precursors",
    "V-prova", "B9", "origens das células ósseas", 105, "lâminas 76, 94 e 105, P3 e lâmina 159",
    extra="So osteoblasts and osteoclasts do not share a progenitor.",
    itens=["L76", "L105", "L159", "F16p4b"], lacuna=LAC('"osteoprogenitor osteoblast hematopoietic osteoclast origin"')),
 au("osteoblasto-camada", "Osteoblasts line bone surfaces side by side in a single layer, like a simple {{c1::epithelium}}",
    "R-detalhe", "B9", "osteoblastos em camada", 77, "lâmina 77 e Junqueira",
    extra="Inactive osteoblasts flatten.",
    itens=["L77", "F42p153", "F22p108"], lacuna=LAC('"osteoblasts single layer epithelium"')),
 au("osteoblasto-basofilo", "Active osteoblasts are cuboidal with strongly {{c1::basophilic}} cytoplasm, full of rough endoplasmic reticulum making collagen",
    "A-aula", "B9", "basofilia do osteoblasto", 79, "lâmina 79 e Junqueira",
    extra="Inactive osteoblasts become flat and less basophilic.",
    itens=["L79", "F42p153"], lacuna=LAC('"osteoblast basophilic cytoplasm rough endoplasmic reticulum"')),
 K(1497379168285, "A-aula", "B9", "osteoblasto e fosfatase alcalina", 81, "osteoblasto secreta colágeno e fosfatase alcalina", itens=["L81", "L83"], fields_override={"Text": "<b>Osteo</b>{{c1::blasts}} build bone by <i>secreting</i> {{c2::collagen}}, and catalyze {{c3::mineralization}} via secretion of {{c4::alkaline phosphatase (ALP)}}"}),
  au("marcadores-osteoblasto", "Besides alkaline phosphatase, osteoblasts make a bone protein whose blood level also tracks bone formation, {{c1::osteocalcin}}",
    "A-aula", "B9", "marcadores da atividade osteoblástica", 81, "lâmina 81 e Junqueira",
    extra="Osteocalcin also stimulates osteoblasts, locally and at a distance.",
    itens=["L81", "F42p153", "F6p1"], lacuna=LAC('"osteocalcin alkaline phosphatase osteoblast activity markers"')),
 au("osteoide", "The freshly made bone matrix lying between osteoblasts and mineralized bone, not yet calcified, is the {{c1::osteoid}}",
    "V-prova", "B9", "osteoide", 82, "lâminas 69 e 82, Junqueira e lâmina 158",
    extra="It mineralizes soon after, trapping some osteoblasts.",
    itens=["L69", "L158", "F42p153", "F22p108"], lacuna=LAC('"osteoid unmineralized matrix"')),
 KH("osteoblasto", 1792603707147, "V-pilar", "B9", "osteoblasto", 77, "IO do Kenhub", ["L77", "F21p7"]),
 au("junções-osso", "Osteoblasts and osteocytes communicate through {{c1::gap}} junctions at the tips of their processes",
    "R-detalhe", "B9", "junções comunicantes", 83, "lâminas 83–84 e 87 e Liao",
    extra="Small molecules and ions pass from cell to cell.",
    itens=["L83", "L87", "F22p109"], lacuna=LAC('"osteoblast osteocyte gap junctions"')),
 au("osteocito-origem", "An osteoblast trapped in the matrix it secreted slows its synthesis and becomes an {{c1::osteocyte}} inside a lacuna",
    "V-prova", "B9", "osteócito vem do osteoblasto", 85, "lâminas 85–89, P3 e falsas da lâmina 159",
    extra="Each lacuna holds one osteocyte<br>It has little rough endoplasmic reticulum and condensed chromatin",
    itens=["L85", "L86", "L89", "L159", "F16p4b", "F22p109"], lacuna=LAC('"osteoblast trapped becomes osteocyte"')),
 KH("osteocito", 1792603707141, "V-pilar", "B9", "osteócito", 86, "IO do Kenhub", ["L86", "F2p9", "F21p7"]),
 au("canaliculos", "Nothing diffuses through mineralized matrix, so osteocytes are fed through {{c1::canaliculi}} that hold their processes and link them to the capillaries",
    "V-pilar", "B9", "canalículos", 87, "lâmina 87, Junqueira e simulado",
    extra="Transport works only over about 100 µm.",
    itens=["L87", "F42p152", "F2p8", "F2p9"], lacuna=LAC('"osteocyte canaliculi nutrition mineralized matrix"')),
 KH("canaliculo", 1792603707136, "A-aula", "B9", "canalículo ósseo", 87, "IO do Kenhub", ["L87", "F2p8", "F2p9"]),
 au("osteocito-manutencao", "Osteocytes maintain the bone matrix, so when they die the matrix around them is {{c1::resorbed}}",
    "A-aula", "B9", "osteócito mantém a matriz", 90, "lâmina 90 e Junqueira",
    extra="Their synthetic activity is low but essential.",
    itens=["L90", "F42p153"], lacuna=LAC('"osteocyte death matrix resorption"')),
 au("mecanotransducao", "Osteocytes sense the mechanical forces applied to bone and signal its remodeling, a process called {{c1::mechanotransduction}}",
    "A-aula", "B9", "mecanotransdução", 91, "lâmina 91",
    extra="They can be quiescent, forming or resorbing, the last helping keep blood calcium.",
    itens=["L91"], lacuna=LAC('"osteocyte mechanotransduction"')),
 K(1497379561184, "V-pilar", "B9", "origem do osteoclasto", 94, "fusão de precursores monócito-macrófago", itens=["L94", "L93", "L159"], fields_override={"Text": "Osteo{{c1::clasts}} differentiate from a <u>fusion</u> of {{c2::monocyte/macrophage}} lineage precursors"}),
 K(1463675577271, "A-aula", "B9", "RANKL", 95, "osteoblasto expressa RANKL que ativa osteoclasto", itens=["L95"]),
 K(1497379531634, "A-aula", "B9", "ácido e colagenase", 101, "o que o osteoclasto secreta", itens=["L101", "L102"], fields_override={"Text": 'Osteo{{c1::clasts}} <i>dissolve</i> bone by <u>secreting</u> {{c2::H<sup>+</sup>}} and {{c3::collagenases}}'}),
 KH("osteoclasto", 1792603707139, "V-pilar", "B9", "osteoclasto", 93, "IO do Kenhub", ["L93", "F21p7"]),
 au("howship", "A resorbing osteoclast sits in a shallow pit it digs in the matrix, the {{c1::Howship}} lacuna",
    "V-prova", "B9", "lacuna de Howship", 96, "lâminas 96–98 e Junqueira",
    extra="The osteoclast is large, about 100 µm, and polarized toward the bone.",
    itens=["L96", "F42p153"], lacuna=LAC('"Howship lacuna osteoclast resorption pit"')),
 KH("howship", 1792603707150, "A-aula", "B9", "lacuna de Howship", 96, "IO do Kenhub", ["L96"]),
 au("zona-clara", "The osteoclast's clear zone, a ring rich in actin, {{c1::seals}} the resorption compartment so acid and enzymes act only there",
    "A-aula", "B9", "zona clara", 97, "lâmina 97 e Junqueira",
    extra="The sealed space is acidified by a proton pump.",
    itens=["L97", "F42p154"], lacuna=LAC('"osteoclast clear zone sealing actin"')),
 au("borda-franzida", "Facing the bone inside the sealed zone, the osteoclast's {{c1::ruffled}} border multiplies its membrane to secrete acid and enzymes",
    "A-aula", "B9", "borda franzida", 98, "lâmina 98 e Junqueira",
    extra="After resorbing, osteoclasts die by apoptosis.",
    itens=["L98", "L101", "F42p154"], lacuna=LAC('"osteoclast ruffled border"')),
 KH("borda-pregueada", 1792603707168, "A-aula", "B9", "borda pregueada", 98, "IO do Kenhub", ["L98"]),
 au("celulas-revestimento", "When bone deposition stops, osteoblasts left flat on the surface become bone {{c1::lining}} cells",
    "R-detalhe", "B9", "células de revestimento", 105, "lâmina 105",
    extra="They can be reactivated for remodeling.",
    itens=["L105", "L75"], lacuna=LAC('"bone lining cells inactive osteoblasts"')),

 # ───────── B10 · ossos, periósteo e endósteo ─────────
 S(1794791977420, "azul", "B10", "osso como órgão", 106, "A-aula: osso reúne vários tecidos (Anatomia 08)", ["L106"]),
 S(1794791984841, "azul", "B10", "superfícies do osso", 108, "A-aula: periósteo por fora e endósteo por dentro (Anatomia 08)", ["L108"]),
 S(1794791986191, "azul", "B10", "lâminas do periósteo", 109, "A-aula: camadas fibrosa e interna (Anatomia 08)", ["L109"]),
 S(1794791983266, "azul", "B10", "fibras de Sharpey", 109, "A-aula: fibras perfurantes prendem o periósteo (Anatomia 08)", ["L109"]),
 au("periosteo-osteogenico", "The inner, {{c1::osteogenic}} layer of the periosteum holds osteoprogenitor cells that become osteoblasts for growth and fracture repair",
    "V-prova", "B10", "periósteo osteogênico", 109, "lâmina 109 e P3 (periósteo é osteogênico e vascularizado)",
    extra="The outer layer has collagen fibers, fibroblasts and vessels.",
    itens=["L109", "L110", "F16p4c", "F42p156"], lacuna=LAC('"periosteum osteogenic layer osteoprogenitor"')),
 au("endosteo", "A thin layer of flat osteogenic cells, the {{c1::endosteum}}, lines the spongy bone cavities, the marrow canal and the Haversian and Volkmann canals",
    "V-prova", "B10", "endósteo", 110, "lâmina 110 e P3 (o endósteo também reveste os canais de Havers)",
    extra="Periosteum and endosteum nourish bone and supply new osteoblasts.",
    itens=["L110", "F16p4c", "F42p156", "F22p110"], lacuna=LAC('"endosteum lines Haversian canals marrow cavity"')),
 KH("periosteo", 1792603707102, "V-pilar", "B10", "periósteo", 107, "IO do Kenhub", ["L107", "L108"]),
 KH("periosteo-fibrosa", 1792603707159, "A-aula", "B10", "camada fibrosa do periósteo", 109, "IO do Kenhub", ["L109"]),
 KH("periosteo-osteogenica", 1792603707160, "A-aula", "B10", "camada osteogênica do periósteo", 109, "IO do Kenhub", ["L109"]),
 KH("endosteo", 1792603707145, "A-aula", "B10", "endósteo", 110, "IO do Kenhub", ["L110"]),

 # ───────── B11 · tipos de tecido ósseo ─────────
 au("compacto-esponjoso", "Compact and spongy bone are told apart by eye, since their {{c1::histological}} structure is the same",
    "A-aula", "B11", "compacto × esponjoso", 112, "lâmina 112 e Junqueira",
    extra="Long-bone ends are spongy under a thin compact shell, the shaft is mostly compact.",
    itens=["L112", "F42p156", "F22p113"], lacuna=LAC('"compact spongy bone macroscopic same histology"')),
 KH("osso-esponjoso", 1792603707151, "A-aula", "B11", "osso esponjoso", 112, "IO do Kenhub", ["L112"]),
 KH("trabecula", 1792603707144, "A-aula", "B11", "trabécula óssea", 112, "IO do Kenhub", ["L112", "F22p113"]),
 KH("cavidade-medular", 1792603707149, "A-aula", "B11", "cavidade medular", 114, "IO do Kenhub", ["L114"]),
 au("medula-amarela", "Marrow in bone cavities is red and blood-forming in the newborn, and with age it is infiltrated by fat and turns {{c1::yellow}}",
    "R-detalhe", "B11", "medula vermelha e amarela", 114, "lâmina 114 e Junqueira",
    extra="Yellow marrow makes few blood cells.",
    itens=["L114", "F42p156"], lacuna=LAC('"red yellow marrow age fat"')),
 au("osso-primario", FIG("hi06-osso-primario.png") + "Osteocytes scattered at random in a matrix whose collagen runs in all directions mark this as primary, or {{c1::woven}}, bone",
    "V-prova", "B11", "osso primário", 117, "lâminas 116–118, simulado e P3",
    extra="It is the first bone formed, in the embryo and in fracture repair, and is later replaced by lamellar bone<br>It has less mineral and more osteocytes",
    itens=["L116", "L117", "L118", "L159", "F2p11", "F2p12", "F16p5d", "F22p111"], lacuna=LAC('"woven primary bone random collagen osteocytes"')),
 au("primario-adulto", "In adults, primary bone persists only near skull sutures, in tooth {{c1::sockets}} and at some tendon insertions",
    "R-detalhe", "B11", "onde há osso primário no adulto", 116, "lâmina 116, P3 e Junqueira",
    extra="It also reappears in a fracture callus.",
    itens=["L116", "F16p5d", "F42p156"], lacuna=LAC('"primary bone adult tooth sockets sutures"')),
 K(1497378883453, "A-aula", "B11", "osso primário no adulto", 116, "fraturas", itens=["L116"], fields_override={"Text": 'In adults, <u>woven</u> bone is seen {{c1::after fractures}} and in {{c2::Paget disease}}'}),
 au("osso-lamelar", FIG("hi06-osso-lamelar.png") + "Osteocytes aligned in concentric layers around vascular canals mark this as {{c1::lamellar}}, or secondary, bone",
    "V-prova", "B11", "osso lamelar", 120, "lâminas 118–122, simulado e P3",
    extra="Collagen fibers form lamellae 3 to 7 µm thick, parallel within each lamella and changing direction between them.",
    itens=["L118", "L120", "L122", "L159", "F2p12", "F16p5d", "F22p111"], lacuna=LAC('"lamellar secondary bone osteocytes concentric"')),
 au("sistemas-org", ORG("<b>Lamellar systems</b> of the long-bone shaft:<br><br>Concentric around a vascular canal: {{c1::Haversian}} systems<br>Parallel under periosteum and endosteum: {{c1::circumferential}} lamellae<br>Remnants of old osteons between them: {{c1::interstitial}} lamellae"),
    "V-pilar", "B11", "sistemas de lamelas", 122, "lâmina 122, Junqueira e Liao", organizador=True,
    extra="The external circumferential system is the thicker one.",
    itens=["L122", "L128", "F42p157", "F42p158", "F22p112"], lacuna=LAC('"Haversian circumferential interstitial lamellae"')),
 S(1794791980943, "azul", "B11", "ósteon", 123, "A-aula: ósteon é a unidade do osso compacto (Anatomia 08)", ["L123"]),
 S(1794791981791, "azul", "B11", "canais de Havers", 123, "A-aula: canais de Havers com vasos e nervos (Anatomia 08)", ["L123"]),
 S(1794808095533, "azul", "B11", "Havers × Volkmann", 123, "A-aula: canal central longitudinal e perfurantes transversais (Anatomia 08)", ["L123", "F42p157"]),
 KH("osteon", 1792603707143, "V-pilar", "B11", "ósteon", 123, "IO do Kenhub", ["L123", "L125", "F2p8", "F16p4a", "F21p6"]),
 KH("canal-central", 1792603707140, "V-pilar", "B11", "canal de Havers", 123, "IO do Kenhub", ["L123", "F2p8", "F16p4a"]),
 KH("lamelas-concentricas", 1792603707138, "A-aula", "B11", "lamelas concêntricas", 122, "IO do Kenhub", ["L122", "F2p8"]),
 KH("lamelas-externas", 1792603707161, "A-aula", "B11", "lamelas circunferenciais externas", 122, "IO do Kenhub", ["L122"]),
 KH("lamelas-internas", 1792603707162, "A-aula", "B11", "lamelas circunferenciais internas", 122, "IO do Kenhub", ["L122"]),
 KH("lamelas-intersticiais", 1792603707142, "A-aula", "B11", "lamelas intersticiais", 122, "IO do Kenhub", ["L122"]),
 KH("volkmann", 1792603707146, "A-aula", "B11", "canal de Volkmann", 123, "IO do Kenhub", ["L123"]),
 au("linha-cimento", "Groups of lamellae are separated by mineralized matrix with very little collagen, the {{c1::cement}} line that outlines each osteon",
    "R-detalhe", "B11", "substância cimentante", 124, "lâmina 124 e Junqueira",
    extra="It marks where a remodeling unit stopped.",
    itens=["L124", "F42p157"], lacuna=LAC('"cement line osteon"')),
 KH("linha-cimentacao", 1792603707153, "R-detalhe", "B11", "linha de cimentação", 124, "IO do Kenhub", ["L124"]),

 # ───────── B12 · intramembranosa ─────────
 S(1794791973293, "verde", "B12", "ossos membranosos", 131, "V-hy: calvária, clavícula e face (cópia viva do AnKing 1497378973098, Anatomia 08)", ["L131", "L132"]),
 K(1497379005837, "V-pilar", "B12", "osso membranoso sem cartilagem", 133, "intramembranosa forma osso primário direto", itens=["L133", "L130", "L159"], fields_override={"Text": 'In {{c3::membranous}} ossification, {{c1::woven}} bone is formed {{c4::directly (without cartilage)::how?}} before later being <i>remodeled </i>to {{c2::lamellar}} bone'}),
 S(1794896697436, "azul", "B12", "mesênquima vira osteoblasto", 133, "A-aula: intramembranosa sem molde (Anatomia 08)", ["L133", "F22p114"]),
 au("centro-primario-intra", "The spot of a connective membrane where bone first forms is the primary ossification {{c1::center}}, from which bone spreads radially",
    "R-detalhe", "B12", "centro de ossificação primária", 134, "lâmina 134 e Junqueira",
    extra="Several centers fuse, giving a spongy look at first.",
    itens=["L134", "F42p159"], lacuna=LAC('"primary ossification center membrane"')),
 au("fontanelas", "Soft spots of a newborn's skull, where the connective membranes are not yet replaced by bone, are the {{c1::fontanelles}}",
    "R-detalhe", "B12", "fontanelas", 134, "Junqueira",
    extra="The flat skull bones form by intramembranous ossification.",
    itens=["F42p159"], lacuna=LAC('"fontanelles newborn skull membrane"')),
 KH("intramembranosa", 1792603707169, "V-pilar", "B12", "ossificação intramembranosa", 136, "IO do Kenhub", ["L136", "F21p7"]),

 # ───────── B13 · endocondral e crescimento ─────────
 S(1794791974818, "verde", "B13", "ossos endocondrais", 137, "V-hy: esqueleto axial, apendicular e base do crânio (cópia viva do AnKing 1497378575778, Anatomia 08)", ["L137", "L131"]),
 K(1497378692922, "A-aula", "B13", "osso primário depois lamelar", 140, "endocondral troca cartilagem por osso primário e depois lamelar", itens=["L140", "L128"], fields_override={"Text": 'In {{c1::endochondral}} ossification, <b>osteoblasts</b> and <b>osteoclasts</b> <i>replace</i> cartilage with a matrix of {{c2::woven}} bone and then remodel to {{c3::lamellar}} bone'}),
 au("endocondral-cartilagem", "In endochondral ossification, chondrocytes enlarge and die by apoptosis as their thinned matrix {{c1::calcifies}}, leaving empty cavities",
    "V-pilar", "B13", "primeiro processo da endocondral", 139, "lâmina 139 e Junqueira",
    extra="Calcified matrix stops nutrients from reaching the cells.",
    itens=["L139", "F42p159", "F16p5e"], lacuna=LAC('"endochondral chondrocyte hypertrophy apoptosis calcification"')),
 au("endocondral-osso", "Capillaries and osteogenic cells invade the cavities, and osteoblasts lay bone on the calcified cartilage septa, so cartilage is {{c1::replaced}} by bone, not transformed into it",
    "V-pilar", "B13", "segundo processo da endocondral", 140, "lâmina 140, Junqueira e P3",
    extra="The cartilage septa serve only as scaffolding.",
    itens=["L140", "L137", "F42p159", "F16p5e"], lacuna=LAC('"endochondral replaced not transformed osteoblasts calcified septa"')),
 au("espicula-mista", "A bone spicule with a core of calcified cartilage, basophilic, under a coat of acidophilic bone is a {{c1::mixed}} spicule",
    "A-aula", "B13", "espícula mista", 140, "lâmina 140 e Junqueira",
    extra="It is really a wall seen in section.",
    itens=["L140", "F42p162"], lacuna=LAC('"mixed spicule calcified cartilage bone"')),
 au("picrosirius", FIG("hi06-picrosirius.png") + "In picrosirius with hematoxylin, calcified cartilage with type II collagen stains purple and the new bone laid on it, with type I collagen, stains {{c1::red}}",
    "A-aula", "B13", "colágeno II × I na endocondral", 148, "lâmina 148 e Junqueira",
    extra="Marrow cells and fat cells fill the spaces between the trabeculae.",
    itens=["L148", "F42p162"], lacuna=LAC('"picrosirius endochondral type II purple type I red"')),
 au("colar-osseo", "The first bone of a long bone forms by intramembranous ossification of the perichondrium around the shaft, the bone {{c1::collar}}",
    "A-aula", "B13", "colar ósseo", 143, "Junqueira",
    extra="Vessels from it then carry osteogenic cells into the calcified cartilage.",
    itens=["F42p159", "L143"], lacuna=LAC('"periosteal bone collar"')),
 KH("colar-osseo", 1792603707167, "A-aula", "B13", "colar ósseo", 143, "IO do Kenhub", ["L143"]),
 S(1794791975740, "azul", "B13", "centros primário e secundários", 143, "A-aula: primário na diáfise, secundários nas epífises (Anatomia 08)", ["L143", "F42p161", "F22p115"]),
 KH("endocondral", 1792603707119, "V-pilar", "B13", "ossificação endocondral", 138, "IO do Kenhub", ["L138", "F21p7", "F42p160"]),
 au("cartilagem-persistente", "Once the epiphyses ossify, cartilage remains as articular cartilage, which never forms bone, and as the epiphyseal {{c1::plate}}, which makes the bone grow in length",
    "V-prova", "B13", "cartilagem articular e disco epifisário", 146, "lâmina 146, Junqueira, simulado e falsa da lâmina 159 (crescimento não é radial)",
    extra="Width grows instead by apposition under the periosteum.",
    itens=["L146", "L159", "F42p161", "F2p10"], lacuna=LAC('"articular cartilage epiphyseal plate length growth"')),
 au("placa-20-anos", "Ossification of the epiphyseal plate at around age {{c1::20}} stops growth in length",
    "A-aula", "B13", "fim do crescimento", 146, "lâmina 146 e Junqueira",
    extra="Sex hormones speed this closure, so early puberty shortens final height.",
    itens=["L146", "F42p161", "F42p165"], lacuna=LAC('"epiphyseal plate closure age 20"')),
 K(1497379898641, "A-aula", "B13", "estrógeno fecha a placa", 146, "fechamento da placa epifisária", itens=["L146", "F42p165"]),
 KH("placa-epifisaria", 1792603707121, "V-pilar", "B13", "placa epifisária", 146, "IO do Kenhub", ["L146", "F2p10"]),
 au("zonas-1-org", ORG("<b>Epiphyseal plate</b>, from the epiphysis toward the shaft:<br><br>Unchanged hyaline cartilage: {{c1::resting}} zone<br>Flattened chondrocytes dividing in stacked columns: {{c1::proliferation}} zone<br>Swollen chondrocytes storing glycogen, matrix thinned to septa: {{c1::hypertrophic}} zone"),
    "V-pilar", "B13", "zonas do disco epifisário I", 149, "Junqueira, Liao e P3 (zonas de repouso, seriada, hipertrófica e calcificada)", organizador=True,
    extra="The proliferation zone is also called the seriate zone.",
    itens=["L149", "F42p162", "F22p116", "F16p5e", "F21p6"], lacuna=LAC('"epiphyseal plate zones resting proliferation hypertrophic"')),
 au("zonas-2-org", ORG("<b>Epiphyseal plate</b>, toward the shaft, after the hypertrophic zone:<br><br>Septa mineralize and the last chondrocytes die: {{c1::calcified cartilage}} zone<br>Capillaries and osteoblasts lay bone on the septa: {{c1::ossification}} zone"),
    "V-pilar", "B13", "zonas do disco epifisário II", 149, "Junqueira, Liao e P3", organizador=True,
    extra="This sequence is endochondral ossification repeated at each step of growth.",
    itens=["L149", "F42p162", "F22p117", "F16p5e"], lacuna=LAC('"calcified cartilage zone ossification zone"')),
 KH("zona-repouso", 1792603707173, "A-aula", "B13", "zona de repouso", 149, "IO do Kenhub", ["L149"]),
 KH("zona-proliferacao", 1792603707171, "A-aula", "B13", "zona de proliferação", 149, "IO do Kenhub", ["L149"]),
 KH("coluna-condrocitos", 1792603707165, "A-aula", "B13", "coluna de condrócitos", 149, "IO do Kenhub", ["L149", "F2p7"]),
 KH("zona-hipertrofica", 1792603707172, "A-aula", "B13", "zona hipertrófica", 149, "IO do Kenhub", ["L149"]),
 KH("condrocito-hipertrofico", 1792603707170, "A-aula", "B13", "condrócito hipertrófico", 139, "IO do Kenhub", ["L139"]),
 KH("zona-calcificada", 1792603707174, "A-aula", "B13", "zona de cartilagem calcificada", 149, "IO do Kenhub", ["L149"]),
 KH("cartilagem-calcificada", 1792603707164, "A-aula", "B13", "cartilagem calcificada", 140, "IO do Kenhub", ["L140", "F16p5e"]),
 KH("zona-ossificacao", 1792603707163, "A-aula", "B13", "zona de ossificação", 149, "IO do Kenhub", ["L149"]),
 au("largura-diafise", "The shaft of a long bone grows in {{c1::width}} as bone is laid down under the periosteum while the inner surface is resorbed, widening the marrow canal",
    "A-aula", "B13", "crescimento em largura", 151, "lâminas 132 e 151 e Junqueira",
    extra="Periosteal growth is intramembranous.",
    itens=["L151", "L132", "F42p162"], lacuna=LAC('"long bone width growth periosteal apposition"')),
 S(1794896713185, "azul", "B13", "aposição e reabsorção", 151, "A-aula: osteoblastos por fora e osteoclastos por dentro (Anatomia 08)", ["L151"]),

 # ───────── B14 · remodelação e reparo ─────────
 au("plasticidade", "Bone reshapes its inner structure to the forces on it, as when orthodontic pressure moves a tooth by resorption on one side and bone {{c1::formation}} on the other",
    "A-aula", "B14", "plasticidade do osso", 153, "lâmina 153 e Junqueira",
    extra="Remodeling continues for life, much faster in children.",
    itens=["L153", "L128", "F42p164"], lacuna=LAC('"bone plasticity remodeling orthodontic"')),
 au("remodelacao-celulas", "Bone remodeling needs both cell types, osteoclasts resorbing old bone and {{c1::osteoblasts}} laying down new lamellae",
    "V-prova", "B14", "remodelação", 153, "falsa da lâmina 159 e Liao",
    extra="New osteons form inside resorption canals.",
    itens=["L159", "F22p118", "L128"], lacuna=LAC('"bone remodeling osteoclasts osteoblasts"')),
 au("calo-mole", "After a fracture, macrophages clear the clot, then granulation tissue, dense connective tissue and cartilage fill the gap as a soft {{c1::callus}}",
    "V-prova", "B14", "calo mole", 154, "lâmina 154, Liao e Junqueira",
    extra="Periosteum and endosteum near the break proliferate intensely.",
    itens=["L154", "F22p119", "F42p164"], lacuna=LAC('"fracture repair soft callus granulation cartilage"')),
 au("calo-osseo", "Osteoprogenitor cells turn the soft callus into a bony callus of {{c1::primary}} bone, which loading later remodels into lamellar bone",
    "V-prova", "B14", "calo ósseo", 155, "lâmina 155, P3 (osso primário no calo), Liao e Junqueira",
    extra="Unlike other connective tissues, bone heals without a scar.",
    itens=["L155", "F16p5d", "F42p164", "F42p163", "F22p119"], lacuna=LAC('"bony callus primary bone remodeled lamellar"')),
 K(1497379939080, "A-aula", "B14", "estrógeno e osteoporose", 153, "remodelação com predomínio da reabsorção", itens=["F42p165"], fields_override={"Text": "<b>Estrogen deficiency</b> leads to increased cycling of bone {{c2::remodeling}} and resorption, increasing risk of {{c1::osteoporosis}}"}),
]

BOLD = {"cartilagem-avascular": "usually avascular", "alavanca": "useful movement", "espessura-limitada": "only by diffusion", "matriz-funcional": "95%", "fibro-fileiras": "intervertebral disc", "osso-primario": "at random", "osso-lamelar": "concentric layers", "picrosirius": "calcified cartilage", "pericondrio-ausente": "wrapped in perichondrium",
        "pericondrio-vasos": "capillaries", "pericondrio-camadas": "inner chondrogenic layer", "condroblasto-condrocito": "same cell line", "condrocito-forma": "Near the surface",
        "condrocito-superficie": "folds", "condrocito-anaerobio": "oxygen tension", "grupo-isogeno": "single chondroblast", "condronectina": "binds cells",
        "colageno-tensao": "resists compression", "proteoglicano-escova": "protein core", "agregado-hialuronico": "giant aggregates", "agua-solvatacao": "Negatively charged",
        "capsular-basofilia": "deep purple", "aposicao-adulto": "matrix stiffens", "elastica": "springs back", "fibro-intermediaria": "no perichondrium",
        "fibro-acidofila": "stains pink", "fibro-locais": "Intervertebral discs", "nucleo-pulposo": "water-rich", "degeneracao": "aging", "regeneracao": "few cells",
        "osso-mineral": "other connective tissues", "osso-ativo": "rigidity", "reservatorio-calcio": "stores", "marcadores-osteoblasto": "tracks bone formation", "matriz-ossea-proporcao": "roughly half",
        "hidroxiapatita": "hydration shell", "colageno-osso": "90%", "osso-quebradico": "stripped of mineral", "osteoprogenitora": "hematopoietic precursors",
        "osteoblasto-camada": "single layer", "osteoblasto-basofilo": "rough endoplasmic reticulum", "osteoide": "not yet calcified", "junções-osso": "communicate",
        "osteocito-origem": "trapped", "canaliculos": "Nothing diffuses", "osteocito-manutencao": "maintain", "mecanotransducao": "mechanical forces",
        "howship": "shallow pit", "zona-clara": "actin", "borda-franzida": "Facing the bone", "celulas-revestimento": "deposition stops",
        "periosteo-osteogenico": "inner", "endosteo": "flat osteogenic cells", "compacto-esponjoso": "by eye", "medula-amarela": "infiltrated by fat",
        "primario-adulto": "In adults", "linha-cimento": "very little collagen", "centro-primario-intra": "first forms", "fontanelas": "newborn",
        "endocondral-cartilagem": "die by apoptosis", "endocondral-osso": "not transformed", "espicula-mista": "calcified cartilage", "colar-osseo": "perichondrium",
        "cartilagem-persistente": "never forms bone", "placa-20-anos": "growth in length", "largura-diafise": "under the periosteum", "plasticidade": "orthodontic",
        "remodelacao-celulas": "both cell types", "calo-mole": "soft", "calo-osseo": "bony callus"}


def _negrito(t, termo):
    partes = _re.split(r"(\{\{c\d+::.*?\}\}|<[^>]+>)", t)
    for i, p in enumerate(partes):
        if not p.startswith("{{") and not p.startswith("<") and termo in p:
            partes[i] = p.replace(termo, f"<b>{termo}</b>", 1)
            return "".join(partes)
    raise SystemExit(f"negrito: {termo!r} não achado")


for c in CARDS:
    if c["kind"] == "autoral" and c["key"] in BOLD and "<b>" not in _re.sub(r"<img[^>]*>", "", c["text"]):
        c["text"] = _negrito(c["text"], BOLD[c["key"]])

_OVP = HERE / "revisao-aplicada.json"
_OV = _json.loads(_OVP.read_text(encoding="utf-8")) if _OVP.exists() else {}
for c in CARDS:
    if c["kind"] == "autoral" and c["key"] in _OV:
        _f, _v = _OV[c["key"]]
        if _f:
            c["text"] = _f
        if _v:
            c["extra"] = _v

for _c in CARDS:
    if _c["kind"] == "compartilhado":
        REESCRITA_MOTIVOS.setdefault(_c["key"], {}).update({
            "Text": "cópia NEBLI viva associada: o texto já foi reescrito na aula de origem; esta corrida não altera o campo",
            "Extra": "cópia NEBLI viva associada: o verso já foi reescrito na aula de origem; esta corrida não altera o campo"})
_VERDES = []
for _c in CARDS:
    if _c.get("cod", "").startswith("V-p"):
        _VERDES.append(_c["key"])
        if _c["cod"] == "V-prova" and "prova" not in _c["motivo"].lower():
            _c["motivo"] += " (cobrado na prova, no simulado ou nas questões das lâminas)"

for _c in CARDS:
    if _c["kind"] not in ("autoral", "compartilhado") and _c["key"].startswith("ak"):
        REESCRITA_MOTIVOS.setdefault(_c["key"], {}).setdefault("Extra", _MOT_AK)
        REESCRITA_MOTIVOS[_c["key"]].setdefault("Text", _MOT_AK)
_T6 = {i["id"] for i in _json.loads((HERE / "lista.json").read_text(encoding="utf-8"))["itens"] if i.get("tipo") == "T6"}
for _c in CARDS:
    if _c["kind"] == "autoral" and "<img" not in (_c.get("text", "") + _c.get("extra", "")):
        _c["itens"] = [i for i in _c.get("itens", []) if i not in _T6]
finalizar(CARDS, HERE, BUSCA)
for c in CARDS:
    if c["kind"] == "autoral" and not c.get("busca"):
        c["busca"] = BUSCA + "Para este card: " + c.get("lacuna", "")

VERSO = {}
DUPLICACAO = {"matriz-ossea-proporcao": "ganho: o card da cartilagem divide tensão e compressão entre colágeno II e água; este divide entre colágeno I e mineral do osso", "calo-osseo": "ganho: o card de imagem reconhece o osso primário; este cobra que o calo da fratura é feito dele e depois remodelado", "osteoblasto-basofilo": "ganho: o osteoblasto é basófilo pelo RER; aqui a basofilia vem dos GAG sulfatados da matriz capsular", "endocondral-cartilagem": "ganho: na endocondral a calcificação é programada; aqui é degenerativa, do envelhecimento", "remodelacao-celulas": "ganho: na endocondral o osteoblasto deposita osso sobre a cartilagem; aqui reconstrói lamelas na remodelação", "hialina-basofila": "ganho: o organizador dos tipos cobra a fibra de cada um; este cobra o reconhecimento da hialina na lâmina (simulado)"}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {
 "hi06-pericondrio-camadas.png": "lâmina 19: corte com o pericôndrio e as chaves fibrosa e condrogênica sobre a hialina, recortado sem o esquema",
 "hi06-matrizes.png": "lâmina 40: esquema do grupo isógeno com matriz capsular, territorial e interterritorial e um trecho da foto com MT e Int",
 "hi06-capsular.png": "lâmina 41: desenho de condrócitos com a matriz capsular rotulada, recortado sem o texto",
 "hi06-zona-clara.png": "lâmina 97: esquema do osteoclasto com zona clara destacada, borda pregueada e bomba de prótons",
 "hi06-espicula-mista.png": "lâmina 140: ossificação endocondral com cartilagem calcificada roxa coberta por osso, recortada sem os rótulos de texto",
 "hi06-osso-primario.png": "lâmina 118 (a): osso não lamelar com osteócitos distribuídos ao acaso, recortado sem o título",
 "hi06-osso-lamelar.png": "lâmina 118 (b): osso lamelar com lamelas concêntricas em volta de canais e osteócitos alinhados, recortado sem o título e sem a letra do painel",
 "hi06-picrosirius.png": "lâmina 148: disco epifisário em picrosirius-hematoxilina, cartilagem com colágeno II em roxo e osso novo com colágeno I em vermelho, recortado sem o texto",
}
REVISAO = {}
ESCOPO = {"objetivo": "Cartilagem (pericôndrio, células, matriz, crescimento, três tipos, degeneração e regeneração) e osso (matriz, células, periósteo e endósteo, compacto × esponjoso, primário × lamelar e Havers, ossificações, disco epifisário, remodelação e reparo).",
          "centrais": [["cartilagem", "cartilagem-avascular", "tipos-cartilagem-org", "grupo-isogeno", "crescimento-org"], ["osso", "osso-mineral", "osteocito-origem", "canaliculos", "sistemas-org"],
                       ["ossificação", "endocondral-cartilagem", "endocondral-osso", "zonas-1-org", "calo-osseo"]],
          "exemplos": ["disco intervertebral", "fratura"], "outras_aulas": ["anatomia dos ossos e articulações (janela C)", "hematopoese (aula 04)", "conjuntivo (aula 02)"]}
ESCOPO["centrais"].append(["núcleo verde: características e reconhecimento cobrados em prova", *_VERDES])
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
