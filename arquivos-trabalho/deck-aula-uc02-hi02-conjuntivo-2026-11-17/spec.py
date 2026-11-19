# Especificação — 02 Tecido conjuntivo: células e matriz (UC02 P1, Histologia; 67 lâminas). Pipeline v20.
import json as _json, pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, kh, ORG, finalizar, acervo, _call

PIPELINE_VERSAO = 20
REESCRITA_MOTIVOS = {k: {"Extra": "crédito da figura (Physeo) retirado de baixo da imagem (gate de imagem); conteúdo igual"} for k in ("ak1468250306701",)}
REESCRITA_MOTIVOS["ak1468250399707"] = {"Extra": "a figura era a mesma do card do preprocolágeno (Davi: não repetir figura); troquei por uma linha que explica por que a fibrila se forma fora da célula"}
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc02-hi02-20261117a"
SHORT = "hi02"
LESSON = "2026-uc02-histologia-02-tecido-conjuntivo"
DECK = "NEBLI::UC02::P1::Histologia::02 Tecido conjuntivo: células e matriz"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20 (etapas travadas), 17/11/2026"
IMGS = ("hi02-corante-vital.png", "hi02-celula-gigante.png", "hi02-mastocitos.png", "hi02-plasmocitos.png", "hi02-reticulares-prata.png",
        "hi02-elasticas.png", "hi02-matriz-hidrofila.png", "hi02-proteoglicano.png", "hi02-agregado-proteoglicano.png", "hi02-integrina-fibronectina.png",
        "hi02-denso-modelado.png", "hi02-denso-nao-modelado.png", "hi02-frouxo-denso.png", "hi02-fagocitose.png", "hi02-sintese-colageno.png",
        "hi02-mesenquima.png", "hi02-celulas-conjuntivo.png", "hi02-infiltrados.png", "hi02-fibrocito.png", "hi02-nodulo-linfatico.png", "hi02-fibroblastos.png", "hi02-neutrofilos-eosinofilos.png", "hi02-frouxo-denso-pele.png", "hi02-frouxo-pele.png", "hi02-adipocitos.png", "hi02-linfocito.png", "hi02-frouxo.png", "hi02-colageno-me.png", "hi02-colageno-rosa.png", "hi02-peptidase.png")
MEDIA = {n: f"img/{n}" for n in IMGS}
IMG = lambda n: f'<br><br><img src="{n}" style="width:100%;max-width:850px;height:auto">'
FIG = lambda n: f'<br><img src="{n}" style="width:100%;max-width:850px;height:auto">'
BUSCA = ("Três caminhos (17/11/2026): seções de recurso do AnKing (busca/secoes: B&B Connective_Tissue e Extra, FirstAid Collagen, "
         "Collagen_synthesis, Elastin, Bootcamp Mast_Cell, Monocyte_and_Macrophage, FirstAid Plasma_cells); palavra-chave em AnKing e Referências "
         "Externas (busca/anking.txt); significado em todos os acervos, inclusive NEBLI-vivo (busca/semantica.jsonl). ")
EXCLUIDOS = [
 (1468250319201, "vitamina C na hidroxilação: repete a cópia NEBLI 1793875230349, associada"),
 (1479267390511, "macrófago vem do monócito: repete a cópia NEBLI 1791983680358, associada"),
 (1792603707092, "IO do tendão: já é nota da Anatomia 04 (janela C, em retrabalho); não mexer"),
 (1792603707080, "IO 'tecido conjuntivo elástico' do Kenhub: a figura não mostra fibras elásticas reconhecíveis"),
]
FORA_DO_RECORTE = ["Tecido adiposo: aula 03.", "Cartilagem, osso e sangue: aulas próprias da UC02.", "Doenças do colágeno e da elastina: clínica, fora do ciclo básico desta aula."]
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


def LAC(t):
    return f'busquei {t} no AnKing, nas Referências Externas (Histology, MCAT, Kenhub) e por significado no NEBLI vivo: nenhum card curto diz a relação deste item'


CARDS = [
 # ───────── B1 · conceitos ─────────
 au("matriz-abundante", "Connective tissue cells lie scattered in a matrix they secrete, so most of the tissue is {{c1::extracellular matrix}}, the opposite of epithelium",
    "V-prova", "B1", "matriz abundante", 5, "característica definidora cobrada na P2 (prova 2023 e composta)",
    extra="It is also vascularized, and its vessels nourish the avascular epithelium above.",
    itens=["L5", "F9p1", "F8p1", "F18p65"], lacuna=LAC('"connective tissue abundant extracellular matrix"')),
 au("funcoes-org", ORG("<b>Connective tissue</b> functions:<br><br>Keeping organs in shape: {{c1::support}}<br>Holding ions and growth factors in the matrix: {{c1::storage}}<br>Medium through which nutrients reach the cells: {{c1::transport}}"),
    "A-aula", "B1", "funções do conjuntivo", 4, "lista da lâmina 4 sem card de acervo", organizador=True,
    extra="It also defends the body and repairs wounds, since immune cells and fibroblasts live in it.",
    itens=["L4", "F21p1"], lacuna=LAC('"functions of connective tissue support storage transport"')),
 KH("frouxo", 1792603707019, "A-aula", "B4", "conjuntivo frouxo", 7, "IO do Kenhub", itens=["L7", "L57"]),

 # ───────── B2 · células ─────────
 au("mesenquima", "Fibroblasts, adipocytes, chondroblasts and osteoblasts all arise locally from the undifferentiated {{c1::mesenchymal}} cell",
    "A-aula", "B2", "origem mesenquimal", 9, "item da lâmina 9, do resumo e do Junqueira", extra="Macrophages, mast cells and plasma cells instead come from bone marrow stem cells." + IMG("hi02-mesenquima.png"),
    itens=["L9", "F5p15", "F38p110", "F38p111"], lacuna=LAC('"mesenchymal cell gives rise fibroblast adipocyte"')),
 sh(1794420113380, "azul", "B2", "mesênquima origina o conjuntivo", 9, "A-aula: cópia NEBLI viva (UC03) do mesênquima como origem do conjuntivo", itens=["L9", "F5p15"]),
 au("residentes-transitorias", "Cells that live permanently in connective tissue, such as fibroblasts, macrophages and mast cells, are {{c1::resident}}, while leukocytes and plasma cells that arrive from blood for defense are {{c1::transient}}",
    "V-prova", "B2", "residentes × transitórias", 11, "classificação da lâmina 11 cobrada na P2 2023",
    extra="Transient cells cross the vessel wall by diapedesis when the tissue is attacked." + IMG("hi02-celulas-conjuntivo.png"),
    itens=["L11", "F18p71", "F21p8", "F5p18", "F9p1"], lacuna=LAC('"resident transient cells connective tissue"')),
 KH("fibroblasto", 1792603707077, "V-prova", "B2", "fibroblasto", 12, "IO do Kenhub", itens=["L12", "F17p2", "F33p6", "F33p7", "F21p10"]),
 au("fibroblasto-ativo", "Because it exports collagen and ground substance, the active <b>fibroblast</b> has a pale nucleus with a prominent nucleolus and a {{c1::basophilic}} cytoplasm full of rough endoplasmic reticulum",
    "A-aula", "B2", "morfologia do fibroblasto ativo", 14, "item das lâminas 12–16 sem card de acervo",
    extra="It is spindle-shaped with long processes, the most common cell of connective tissue." + IMG("hi02-fibroblastos.png"),
    itens=["L12", "L14", "L15", "L16", "F38p112", "F18p72", "F21p3", "F33p8"], lacuna=LAC('"active fibroblast basophilic RER nucleolus"')),
 au("fibrocito", "A quiescent fibroblast, with a small, dark, elongated nucleus and little rough endoplasmic reticulum, is a {{c1::fibrocyte}}, which turns active again during wound repair",
    "A-aula", "B2", "fibrócito", 13, "item da lâmina 13 e da P2 2023 sem card de acervo", extra="Low synthesis needs few organelles, so the cell shrinks." + IMG("hi02-fibrocito.png"),
    itens=["L13", "F38p113", "F5p16"], lacuna=LAC('"fibrocyte quiescent fibroblast"')),
 KH("fibrocito", 1792603707079, "A-aula", "B2", "fibrócito", 13, "IO do Kenhub", itens=["L13"]),
 au("miofibroblasto", "During wound repair, fibroblasts rich in actin and myosin, the {{c1::myofibroblasts}}, pull the wound edges together",
    "R-detalhe", "B2", "miofibroblasto", 14, "item da lâmina 14 e do Junqueira", extra="This is wound contraction, which shrinks the area the scar must fill.",
    itens=["L14", "F38p113"], lacuna=LAC('"myofibroblast wound contraction"')),
 sh(1791983680358, "verde", "B2", "monócito vira macrófago", 17, "V-hy: cópia NEBLI viva (UC03) do monócito que vira macrófago", itens=["L17", "F38p114", "F18p73"]),
 au("fagocitose", "A macrophage binds a bacterium with surface receptors, engulfs it with pseudopods and forms a {{c1::phagosome}} that fuses with lysosomes to digest it",
    "A-aula", "B2", "fagocitose", 20, "processo da lâmina 20 sem card de acervo que dê as etapas",
    extra="Its cytoplasm is full of lysosomes, endosomes and vacuoles; it can be fixed or wandering." + IMG("hi02-fagocitose.png"),
    itens=["L18", "L20", "F18p73"], lacuna=LAC('"macrophage phagocytosis pseudopod phagosome lysosome"')),
 sh(1791743341958, "verde", "B2", "o que o macrófago fagocita", 18, "V-hy: cópia NEBLI viva (UC03) da fagocitose pelo macrófago", itens=["L18"]),
 au("fagocitario-mononuclear-org", ORG("<b>Mononuclear phagocytes</b> named by tissue:<br><br>Lining liver sinusoids: {{c1::Kupffer}} cells<br>In the central nervous system: {{c1::microglia}}<br>Fused on bone surfaces: {{c1::osteoclasts}}"),
    "A-aula", "B2", "sistema fagocitário mononuclear", 31, "lista da lâmina 31 e do Junqueira (tab. 5.2); absorve os avulsos AnKing de cada nome", organizador=True,
    extra="All come from monocytes; in the skin they are Langerhans cells.",
    itens=["L31", "F38p114", "F5p16"], lacuna=LAC('"mononuclear phagocyte system Kupffer microglia osteoclast"')),
 au("corante-vital", "Macrophages are revealed by injecting a vital dye such as trypan blue, which they {{c1::phagocytose}} and store in cytoplasmic granules",
    "R-detalhe", "B2", "corante vital", 19, "figura da lâmina 19 e do Junqueira", extra="Blue granules beside the pancreatic duct mark the macrophages." + IMG("hi02-corante-vital.png"),
    itens=["L19", "F38p113"], lacuna=LAC('"vital dye trypan blue macrophage"')),
 au("celula-gigante", "Particles too large for one macrophage are surrounded by macrophages that fuse into a {{c1::multinucleated giant cell}}" + FIG("hi02-celula-gigante.png"),
    "V-prova", "B2", "célula gigante multinucleada", 21, "lâmina 21, simulado Q25–Q26 e apostila de lâminas",
    extra="Huge cytoplasm with many nuclei at the periphery is how it is recognized.",
    itens=["L21", "F33p13", "F33p18", "F17p3", "F38p114"], lacuna=LAC('"multinucleated giant cell fusion macrophages"')),
 KH("macrofago", 1792603707106, "A-aula", "B2", "macrófago", 18, "IO do Kenhub", itens=["L18", "F21p10"]),
 au("mastocito-metacromasia", "Mast cell granules are rich in sulfated glycosaminoglycans such as heparin, so they turn a blue basic dye purple: {{c1::metachromasia}}",
    "A-aula", "B2", "metacromasia", 22, "item da lâmina 22 sem card de acervo", extra="The nucleus is often hidden by the dark granules." + IMG("hi02-mastocitos.png"),
    itens=["L22", "F38p115", "F18p74"], lacuna=LAC('"mast cell metachromasia heparin"')),
 au("mastocito-mediadores-org", ORG("<b>Mast cell</b> granule contents:<br><br>Makes venules leaky: {{c1::histamine}}<br>Anticoagulant glycosaminoglycan: {{c1::heparin}}<br>Calls eosinophils to the site: {{c1::eosinophil chemotactic factor}}"),
    "A-aula", "B2", "mediadores do mastócito", 24, "lista da lâmina 24", organizador=True,
    extra="Leukotrienes are made on demand from membrane lipids, not stored.",
    itens=["L23", "L24", "F5p17"], lacuna=LAC('"mast cell granules histamine heparin ECF"')),
 sh(1791983686130, "azul", "B2", "mastócito liga IgE", 23, "A-aula: cópia NEBLI viva (UC03) do receptor de IgE do mastócito", itens=["L23", "F38p116"]),
 sh(1791743342082, "azul", "B2", "liberação imediata de histamina", 23, "A-aula: cópia NEBLI viva (UC03) da degranulação imediata", itens=["L23"]),
 KH("mastocito", 1792603707105, "A-aula", "B2", "mastócito", 22, "IO do Kenhub", itens=["L22", "F17p3", "F21p10"]),
 au("adipocito", "In connective tissue, a cell whose cytoplasm is one large lipid droplet pushing the nucleus to the edge is the {{c1::adipocyte}}",
    "R-detalhe", "B2", "adipócito", 25, "item da lâmina 25", extra="Adipocytes are richly vascularized; adipose tissue has its own lesson.",
    itens=["L25", "F18p75"], lacuna=LAC('"adipocyte lipid droplet connective tissue"')),
 au("infiltrado-agudo-cronico", "An infiltrate of neutrophils marks {{c1::acute}} inflammation, whereas plasma cells, lymphocytes and macrophages mark {{c1::chronic}} inflammation",
    "V-prova", "B2", "infiltrado agudo × crônico", 28, "lâmina 28 e P2 (plasmócitos na inflamação crônica)",
    extra="Cells arrive in sequence: neutrophils within hours, plasma cells when the injury persists." + IMG("hi02-infiltrados.png"),
    itens=["L28", "F8p6", "F18p76", "F21p4", "F38p118"], lacuna=LAC('"acute inflammation neutrophils chronic plasma cells"')),
 au("plasmocito", "<b>Plasma cells</b>, derived from B lymphocytes, export antibodies, so their cytoplasm is basophilic with abundant rough endoplasmic reticulum and a pale {{c1::Golgi}} area beside the nucleus",
    "A-aula", "B2", "plasmócito", 29, "item das lâminas 29–30, do Junqueira e da P2 composta",
    extra="Antibodies are glycoproteins: made in the rough endoplasmic reticulum, glycosylated in the Golgi." + IMG("hi02-plasmocitos.png"),
    itens=["L29", "F38p117", "F18p77", "F8p5", "F5p17"], lacuna=LAC('"plasma cell RER Golgi antibody"')),
 K(1486952603043, "A-aula", "B2", "plasmócito = linfócito B diferenciado", 29, "origem do plasmócito (P2 composta)", itens=["L29", "F8p5"]),
 sh(1791983685307, "azul", "B2", "roda de carroça", 30, "A-aula: cópia NEBLI viva (UC03) do núcleo do plasmócito", itens=["L30"]),
 KH("plasmaticas", 1792603707085, "A-aula", "B2", "plasmócitos", 29, "IO do Kenhub", itens=["L29", "F21p11"]),
 au("leucocitos-org", ORG("<b>Leukocytes</b> in connective tissue:<br><br>Multilobed nucleus, first in acute inflammation: {{c1::neutrophil}}<br>Pink granules, called in by mast cells: {{c1::eosinophil}}<br>Round dark nucleus, thin rim of cytoplasm: {{c1::lymphocyte}}"),
    "R-detalhe", "B2", "leucócitos no conjuntivo", 32, "lâminas 32–35 e monitoria prática", organizador=True,
    extra="Granulocytes have specific granules, while lymphocytes and monocytes do not." + IMG("hi02-neutrofilos-eosinofilos.png"),
    itens=["L32", "L33", "L34", "L35", "F21p11", "F18p78"], lacuna=LAC('"neutrophil eosinophil lymphocyte connective tissue"')),
 au("linfocitos-org", ORG("<b>Lymphocytes</b> by response:<br><br>Become plasma cells, humoral: {{c1::B}} cells<br>Kill virus-infected cells, cellular: {{c1::T}} cells<br>Kill tumor cells without prior priming: {{c1::NK}} cells"),
    "R-detalhe", "B2", "linfócitos B, T e NK", 36, "lista da lâmina 36 e do resumo", organizador=True,
    extra="Lymphocytes are the only leukocytes that return to the blood.",
    itens=["L36", "F5p18"], lacuna=LAC('"B T NK lymphocytes humoral cellular innate"')),
 au("nodulos-linfaticos", "In the walls of the gut, airways and urinary tract, temporary clusters of lymphocytes, plasma cells and macrophages in connective tissue are {{c1::lymphatic nodules}}",
    "R-detalhe", "B2", "nódulos linfáticos", 37, "item da lâmina 37", extra="They form where microbes most often enter." + IMG("hi02-nodulo-linfatico.png"),
    itens=["L37"], lacuna=LAC('"lymphatic nodule mucosa connective tissue"')),

 # ───────── B3 · matriz ─────────
 au("matriz-org", ORG("<b>Extracellular matrix</b> of connective tissue:<br><br>Fibers that resist tension: {{c1::collagen}} fibers<br>Fibers that stretch and recoil: {{c1::elastic}} fibers<br>Hydrated gel between cells and fibers: {{c1::ground substance}}"),
    "V-pilar", "B3", "componentes da matriz", 39, "composição da lâmina 39 e da P2", organizador=True,
    extra="Reticular fibers, thin type III collagen, belong to the collagen system.",
    itens=["L39", "F18p66", "F21p6", "F8p5"], lacuna=LAC('"extracellular matrix collagen elastic ground substance"')),
 K(1468250205492, "A-aula", "B3", "colágeno mais abundante", 40, "dado da lâmina 40", itens=["L40", "F18p67"]),
 K(1468250234549, "A-aula", "B3", "colágeno I em osso, pele, tendão", 41, "tipo I", itens=["L41", "F38p120"]),
 K(1468250242901, "A-aula", "B3", "colágeno II na cartilagem", 41, "tipo II", itens=["L41", "F38p120"]),
 K(1468250262595, "V-pilar", "B3", "colágeno IV na lâmina basal", 41, "tipo IV", itens=["L41", "Q0274"]),
 au("colageno-classes-org", ORG("<b>Collagens</b> by how their molecules assemble:<br><br>Long banded fibrils, such as types I, II and III: {{c1::fibril-forming}}<br>Short links binding fibrils to each other: {{c1::fibril-associated}}<br>Types XIII and XVII crossing the cell membrane: {{c1::transmembrane}}"),
    "A-aula", "B3", "classes de colágeno", 41, "tabela da lâmina 41 e da monitoria", organizador=True,
    extra="Type IV forms a mesh and type VII anchors the basal lamina.",
    itens=["L41", "F21p1", "F38p119", "F38p120"], duplicacao_ok="ganho: compara as classes pela montagem; o avulso só localiza o tipo IV", lacuna=LAC('"fibril-forming fibril-associated transmembrane collagen"')),
 sh(1794629468987, "verde", "B3", "síntese do colágeno em ordem", 43, "V-pilar: cópia NEBLI viva (UC01 Proteínas II) do organizador da síntese do colágeno", itens=["L43", "F5p19", "F38p122"]),
 K(1468250287632, "A-aula", "B3", "Gly-X-Y", 43, "sequência do colágeno", itens=["L43", "F38p119"]),
 K(1468250306701, "A-aula", "B3", "preprocolágeno", 43, "primeira etapa", itens=["L43", "F38p122"]),
 K(1468250370572, "A-aula", "B3", "RER na síntese", 43, "onde ocorre", itens=["L43"]),
 K(1468250310013, "A-aula", "B3", "hidroxilação", 43, "etapa", itens=["L43", "F38p122"]),
 K(1476583833764, "A-aula", "B3", "vitamina C na hidroxilação", 43, "cofator", itens=["L43", "F38p122"]),
 K(1468250327871, "R-detalhe", "B3", "glicosilação", 43, "etapa", itens=["L43"]),
 K(1468250335702, "A-aula", "B3", "tripla hélice", 43, "etapa", itens=["L43", "F38p121"]),
 K(1468250346923, "A-aula", "B3", "exocitose do procolágeno", 43, "etapa", itens=["L43", "F38p123"]),
 K(1468250377043, "A-aula", "B3", "procolágeno peptidase", 43, "etapa extracelular", itens=["L43", "F38p123", "Q0360"]),
 K(1468250399707, "V-prova", "B3", "fibrilas fora da célula", 43, "cobrado na P2 (colágeno termina fora da célula)", itens=["L43", "Q0360", "F9p5"], fields_override={"Extra": "Procollagen peptidase cuts the terminal peptides outside the cell, so tropocollagen self-assembles there."}),
 K(1468250383192, "A-aula", "B3", "ligações cruzadas", 43, "reforço da fibrila", itens=["L43", "F5p19"]),
 K(1468250390306, "A-aula", "B3", "lisil oxidase e cobre", 43, "enzima das ligações cruzadas", itens=["L43", "F38p120"]),
 au("peptideo-registro", "Procollagen keeps its terminal {{c1::registration peptides}}, which keep it soluble so it cannot polymerize inside the fibroblast",
    "A-aula", "B3", "por que a fibrila só se forma fora", 43, "mecanismo do Junqueira (p. 122) sem card de acervo",
    extra="Procollagen peptidases cut them outside the cell, and tropocollagen then self-assembles." + IMG("hi02-sintese-colageno.png"),
    itens=["L43", "F38p122", "F38p123", "F5p19"], lacuna=LAC('"registration peptides procollagen soluble"')),
 au("reticulares", "<b>Reticular fibers</b> are thin type III collagen fibrils coated with sugars, which is why they are invisible in hematoxylin and eosin and turn black with {{c1::silver}}" + FIG("hi02-reticulares-prata.png"),
    "V-prova", "B3", "fibras reticulares", 45, "lâminas 45–46, simulado Q14 e monitoria",
    extra="They form the soft scaffold of spleen, lymph nodes and red bone marrow; also PAS-positive.",
    itens=["L45", "L46", "F38p124", "F38p125", "F38p126", "F18p68", "F21p2", "F33p8", "F33p16"], lacuna=LAC('"reticular fibers argyrophilic silver type III"')),
 K(1468250259504, "A-aula", "B3", "colágeno III das reticulares", 45, "tipo III", itens=["L45"]),
 KH("fibras-reticulares", 1792603707112, "A-aula", "B3", "fibras reticulares", 46, "IO do Kenhub", itens=["L46", "F21p9"]),
 KH("fibras-colagenas", 1792603707076, "A-aula", "B3", "fibras colágenas", 42, "IO do Kenhub", itens=["L42", "F33p11", "F33p17", "F21p9", "F38p124"]),
 K(1468531878098, "A-aula", "B3", "onde há elastina", 47, "distribuição da elastina", itens=["L47", "F38p136"]),
 K(1468531898082, "A-aula", "B3", "tropoelastina e fibrilina", 47, "arcabouço de fibrilina", itens=["L47", "F38p127"]),
 K(1468531904527, "A-aula", "B3", "ligações cruzadas da elastina", 47, "por que é elástica", itens=["L47", "F38p128"]),
 K(1468531885671, "R-detalhe", "B3", "aminoácidos da elastina", 47, "composição", itens=["L47"]),
 au("fibras-elasticas-id", "Thin, dark, wavy fibers that branch among the pale collagen in this stain are {{c1::elastic}} fibers" + FIG("hi02-elasticas.png"),
    "V-prova", "B3", "reconhecer fibras elásticas", 47, "questão da P2 (q-0366) e simulado Q16, Q23",
    extra="They give resilience to skin, lungs and large arteries.",
    itens=["L47", "Q0366", "F9p9", "F33p9", "F33p12", "F33p17", "F18p69"], lacuna=LAC('"elastic fibers histology image"')),
 au("sistema-elastico", "Elastic fibers mature in stages: bundles of fibrillin microfibrils alone are {{c1::oxytalan}} fibers, elastin then deposits among them, and in mature fibers elastin fills the core",
    "R-detalhe", "B3", "sistema elástico", 47, "Junqueira e resumo de veterano",
    extra="Oxytalan fibers resist traction but do not stretch; elasticity comes from elastin.<br>The monitoria says more microfibrils mean more elasticity; the book says the opposite.",
    itens=["F38p127", "F38p128", "F5p20", "F21p2"], lacuna=LAC('"oxytalan elaunin elastic fibers stages"')),
 au("substancia-hidrofila", "Ground substance glycosaminoglycans carry many negative charges that bind {{c1::sodium}} ions, which drag water in, so the matrix is a hydrated gel",
    "V-prova", "B3", "por que a matriz é hidrófila", 51, "lâminas 48–51, P2 2023 (lacuna 'íons sódio') e monitoria",
    extra="The bound water resists compression and lets nutrients diffuse to the cells." + IMG("hi02-matriz-hidrofila.png"),
    itens=["L48", "L51", "F38p129", "F18p70", "F21p2", "F5p21", "F9p5", "F8p1"], lacuna=LAC('"glycosaminoglycan negative charge sodium water"')),
 au("hialuronidase", "Viscous ground substance is a barrier to microbes, so bacteria that secrete {{c1::hyaluronidase}} spread by breaking it down",
    "A-aula", "B3", "substância fundamental como barreira", 48, "lâmina 48 e Junqueira (p. 130)",
    extra="It is colorless and transparent, so it is not seen in routine sections.",
    itens=["L48", "F38p130", "F38p128"], lacuna=LAC('"hyaluronidase bacteria ground substance barrier"')),
 au("proteoglicano-glicoproteina", "A protein core bearing many long unbranched glycosaminoglycan chains, like a bottle brush, is a {{c1::proteoglycan}}, whereas a protein with short branched sugar chains is a {{c1::glycoprotein}}",
    "V-prova", "B3", "proteoglicano × glicoproteína", 49, "lâmina 49, q-0360 e P2 composta",
    extra="Proteoglycans are 80 to 90% sugar and hold water; glycoproteins such as fibronectin mainly mediate adhesion." + IMG("hi02-proteoglicano.png"),
    itens=["L49", "F38p129", "Q0360", "F8p5", "F9p5"], lacuna=LAC('"proteoglycan glycoprotein difference"')),
 au("agregado-proteoglicano", "Many proteoglycans bound by link proteins to one long {{c1::hyaluronic acid}} molecule form a huge aggregate that traps water",
    "A-aula", "B3", "agregado de proteoglicanos", 50, "figura da lâmina 50", extra="Hyaluronic acid is the only glycosaminoglycan that is not sulfated." + IMG("hi02-agregado-proteoglicano.png"),
    itens=["L50", "F5p21"], lacuna=LAC('"proteoglycan aggregate hyaluronic acid link protein"')),
 au("integrina-fibronectina", "Fibroblasts grip the matrix through {{c1::integrins}}, which bind fibronectin outside the cell and actin filaments inside",
    "A-aula", "B3", "ancoragem célula–matriz", 53, "lâminas 52–53 e Junqueira", extra="The link transmits force and signals both ways, orienting the cell." + IMG("hi02-integrina-fibronectina.png"),
    itens=["L52", "L53", "F38p130", "F38p131", "F38p132", "F5p22"], lacuna=LAC('"integrin fibronectin actin cell matrix"')),

 # ───────── B4 · classificação ─────────
 au("propriamente-dito-org", ORG("<b>Connective tissue proper</b> by its fibers:<br><br>Thin fibers, many cells, little resistance: {{c1::loose}}<br>Thick collagen bundles in one direction: dense {{c1::regular}}<br>Thick collagen bundles in every direction: dense {{c1::irregular}}"),
    "V-pilar", "B4", "classificação do propriamente dito", 55, "classificação da lâmina 55 e das provas", organizador=True,
    extra="Regular = modelado, irregular = não modelado." + IMG("hi02-frouxo-denso-pele.png"),
    itens=["L55", "F18p79", "F21p5", "F21p7", "F33p14", "F33p15", "F21p12"], lacuna=LAC('"loose dense regular irregular connective tissue"')),
 au("especializados-org", ORG("<b>Specialized connective tissues</b> (besides cartilage, bone and blood):<br><br>Yellow and stretchy, in the ligamenta flava: {{c1::elastic}}<br>Silver-stained mesh of lymphoid organs: {{c1::reticular}}<br>Jelly of the umbilical cord: {{c1::mucous}}"),
    "A-aula", "B4", "conjuntivos especializados", 55, "classificação da lâmina 55", organizador=True,
    extra="Adipose and embryonic mesenchyme are also in this group.",
    itens=["L55", "F38p136", "F38p137"], lacuna=LAC('"elastic reticular mucous connective tissue"')),
 KH("tecido-reticular", 1792603707108, "R-detalhe", "B4", "tecido conjuntivo reticular", 55, "IO do Kenhub", itens=["F38p136"]),
 au("frouxo-funcao", "Loose connective tissue has every component and many fibroblasts and macrophages, so it is flexible and well vascularized but weak against {{c1::traction}}, fit for lying under epithelia and around vessels",
    "V-prova", "B4", "conjuntivo frouxo", 57, "lâmina 57 e P2 (frouxo do vilo)",
    extra="It also fills the spaces between muscle fibers and gland units." + IMG("hi02-frouxo-pele.png"),
    itens=["L57", "F18p80", "F38p134", "F9p8", "F33p1"], duplicacao_ok="ganho: propriedade mecânica e localização; o organizador só classifica", lacuna=LAC('"loose connective tissue properties"')),
 au("denso-funcao", "Dense connective tissue trades cells for thick collagen bundles, so it is less {{c1::flexible}} but resists tension",
    "V-prova", "B4", "conjuntivo denso", 59, "lâmina 59 e P2 composta (incorreta: matriz escassa)",
    extra="Its matrix is abundant, not scant: mostly collagen.",
    itens=["L59", "F8p1", "F18p81"], duplicacao_ok="ganho: o porquê da resistência do denso; o AnKing só diz que o colágeno é a proteína mais abundante", lacuna=LAC('"dense connective tissue less flexible tension"')),
 au("frouxo-denso-id", "Beneath the epidermis, a band with <u>many cells and thin fibers</u> lies over one with <u>thick bundles and few nuclei</u>: {{c1::loose}} over dense irregular tissue" + FIG("hi02-frouxo-denso.png"),
    "V-prova", "B4", "reconhecer frouxo × denso", 60, "lâmina 60, P2 2023 (A frouxo, B denso não modelado) e simulado",
    extra="Count cells and look at fiber thickness first.",
    itens=["L60", "F9p7", "F33p3", "F33p4", "F33p5", "F17p3", "F21p13"], lacuna=LAC('"loose versus dense connective tissue image"'),
    duplicacao_ok="ganho: leitura da lâmina; o organizador cobra a classificação pelo critério"),
 au("denso-modelado", "In tendons fibroblasts lay collagen bundles parallel to the pull, a dense {{c1::regular}} tissue that resists force in one direction",
    "V-prova", "B4", "denso modelado", 61, "lâminas 61 e 64, simulado e Junqueira",
    extra="Nuclei of fibrocytes line up between the parallel bundles." + IMG("hi02-denso-modelado.png"),
    itens=["L61", "L64", "F38p134", "F38p135", "F5p22", "F33p10", "F33p12"], lacuna=LAC('"dense regular connective tissue tendon parallel"'),
    duplicacao_ok="ganho: o porquê da orientação (fibroblasto alinha as fibras à força); o organizador só nomeia"),
 au("denso-nao-modelado", "In the dermis and organ capsules collagen bundles run in every direction, a dense {{c1::irregular}} tissue that resists pull from any side",
    "V-prova", "B4", "denso não modelado", 62, "lâminas 62–63, simulado e monitoria",
    extra="Found also in nerve sheaths and the capsules of spleen, kidney and lymph nodes." + IMG("hi02-denso-nao-modelado.png"),
    itens=["L62", "L63", "F33p2", "F33p9", "F33p11"], lacuna=LAC('"dense irregular connective tissue dermis capsule"'),
    duplicacao_ok="ganho: o porquê da trama em várias direções e os exemplos"),
 KH("regular-denso", 1792603707082, "A-aula", "B4", "denso modelado", 64, "IO do Kenhub", itens=["L64"]),
 KH("irregular-denso", 1792603707081, "A-aula", "B4", "denso não modelado", 63, "IO do Kenhub", itens=["L63"]),
 KH("denso", 1792603707018, "A-aula", "B4", "conjuntivo denso", 59, "IO do Kenhub", itens=["L59"]),
]

CARDS += [
 au("funcoes-protecao-org", ORG("<b>Connective tissue</b> also guards the body:<br><br>Shields adjacent tissues from damage: {{c1::protection}}<br>Fibroblasts and new vessels rebuild a wound: {{c1::repair}}<br>Resident and arriving immune cells act here: {{c1::inflammation}}"),
    "A-aula", "B1", "funções de defesa", 4, "falta do revisor (F21 p.1, lâmina 4): as outras duas funções da lista", organizador=True,
    extra="Repair and inflammation both depend on cells that live in or reach connective tissue",
    itens=["L4", "F21p1"], lacuna=LAC('"connective tissue protection repair inflammation"')),
 au("colageno-64nm", "In electron micrographs, <b>collagen fibrils</b> show cross-bands every {{c1::64}} nm because tropocollagen molecules overlap in a staggered array",
    "R-detalhe", "B3", "estriação de 64 nm", 42, "falta do revisor (Junqueira p.121, lâmina 42)",
    extra="Overlap and gap regions take up stain differently, giving light and dark bands<br>Lysyl oxidase cross-links lock this staggered packing" + IMG("hi02-colageno-me.png"),
    itens=["L42", "F38p121"], lacuna=LAC('"collagen fibril 64 nm banding staggered"')),
 au("glicoproteinas-org", ORG("<b>Multiadhesive glycoproteins</b> of the matrix:<br><br>Binds collagen and cell integrins in connective tissue: {{c1::fibronectin}}<br>Anchors epithelial cells to the basal lamina: {{c1::laminin}}"),
    "A-aula", "B3", "glicoproteínas multiadesivas", 52, "falta do revisor (lâmina 52, resumo p.22, Junqueira p.131)", organizador=True,
    extra="Both have separate binding sites for cells, collagen and heparan sulfate",
    itens=["L52", "F5p22", "F38p131"], lacuna=LAC('"fibronectin laminin multiadhesive glycoproteins"')),
 au("colagenase", "<b>Type I fibrils</b> are very stable and turn over slowly, and their breakdown starts when specific enzymes, the {{c1::collagenases}}, cut the triple helix",
    "R-detalhe", "B3", "renovação e degradação do colágeno", 43, "falta do revisor (resumo p.19, Junqueira p.124)",
    extra="Other proteases then finish digesting the fragments",
    itens=["F5p19", "F38p124"], lacuna=LAC('"collagenase degradation collagen turnover"')),
 au("edema", "When mast-cell histamine makes <b>venules leaky</b>, plasma leaves the vessels and the tissue swells: {{c1::edema}}",
    "A-aula", "B2", "edema na inflamação", 23, "falta do revisor (resumo p.18, Junqueira p.118)",
    extra="Vasodilation adds redness and heat<br>Pain and loss of function complete the five classic signs",
    itens=["F5p18", "F38p118"], lacuna=LAC('"histamine venule permeability edema inflammation"')),
 au("proteoglicano-golgi", "<b>Proteoglycan</b> sugar chains are started in the rough endoplasmic reticulum and finished and sulfated in the {{c1::Golgi}}, which gives the matrix its negative charge",
    "A-aula", "B3", "síntese do proteoglicano", 49, "falta do revisor (resumo p.21, Junqueira p.130)",
    extra="The protein core is made entirely in the rough endoplasmic reticulum",
    itens=["F5p21", "F38p130"], lacuna=LAC('"proteoglycan synthesis Golgi sulfation"'),
    duplicacao_ok="ganho: outra pergunta (onde se sulfata o proteoglicano); o plasmócito pergunta o halo claro"),
 au("colageno-acidofilo", "In hematoxylin and eosin, <b>thick type I</b> collagen fibers stain {{c1::pink}} with eosin, so they are called acidophilic, while thin reticular fibers stay invisible",
    "V-prova", "B3", "colágeno acidófilo", 42, "falta do revisor: cobrado nas questões práticas de prova (monitoria p.9, simulado p.11)",
    extra="Reticular fibers need silver to show up" + IMG("hi02-colageno-rosa.png"),
    itens=["F38p124", "F21p9", "F33p11"], lacuna=LAC('"collagen fibers acidophilic eosin pink"')),
 au("linfocito-id", "Small cells whose round, dark nucleus nearly fills them, with a <b>thin rim</b> of bluish cytoplasm, are {{c1::lymphocytes}}" + FIG("hi02-linfocito.png"),
    "V-prova", "B2", "reconhecer linfócito", 35, "falta do revisor: leitura cobrada em prova prática (monitoria p.11) e lâmina 35",
    extra="They are the only leukocytes that return to the blood",
    itens=["L35", "F21p11"], lacuna=LAC('"lymphocyte identification image"'),
    duplicacao_ok="ganho: leitura da imagem; o organizador de leucócitos só descreve"),
 au("granulocitos-agranulocitos", "<b>Leukocytes</b> with specific granules are neutrophils, eosinophils and {{c1::basophils}}, and those without them are lymphocytes and {{c1::monocytes}}",
    "R-detalhe", "B2", "granulócitos × agranulócitos", 32, "falta do revisor (lâminas 32 e 34: basófilo e monócito)",
    extra="Basophils carry histamine granules like mast cells",
    itens=["L32", "L34"], lacuna=LAC('"granulocytes agranulocytes basophil monocyte"'),
    duplicacao_ok="ganho: classifica os leucócitos pelos grânulos; os outros cards perguntam origem e função"),
]

BOLD = {"matriz-abundante": "Connective tissue", "mesenquima": "Fibroblasts", "residentes-transitorias": "live permanently",
        "fibrocito": "quiescent fibroblast", "miofibroblasto": "wound repair", "fagocitose": "macrophage", "corante-vital": "vital dye",
        "celula-gigante": "too large", "mastocito-metacromasia": "Mast cell", "adipocito": "lipid droplet", "infiltrado-agudo-cronico": "neutrophils",
        "nodulos-linfaticos": "temporary clusters", "peptideo-registro": "Procollagen", "fibras-elasticas-id": "wavy",
        "sistema-elastico": "fibrillin microfibrils", "substancia-hidrofila": "negative charges", "hialuronidase": "barrier",
        "proteoglicano-glicoproteina": "bottle brush", "agregado-proteoglicano": "link proteins", "integrina-fibronectina": "Fibroblasts",
        "frouxo-funcao": "Loose connective tissue", "denso-funcao": "Dense connective tissue", "frouxo-denso-id": "epidermis",
        "denso-modelado": "tendons", "denso-nao-modelado": "dermis"}


def _negrito(t, termo):
    partes = _re.split(r"(\{\{c\d+::.*?\}\}|<[^>]+>)", t)
    for i, p in enumerate(partes):
        if not p.startswith("{{") and not p.startswith("<") and termo in p:
            partes[i] = p.replace(termo, f"<b>{termo}</b>", 1)
            return "".join(partes)
    raise SystemExit(f"negrito: {termo!r} não achado")


for c in CARDS:
    if c["kind"] == "autoral" and c["key"] in BOLD and "<b>" not in c["text"]:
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
            _c["motivo"] += " (reconhecimento cobrado em prova, no simulado e na apostila de lâminas)"

finalizar(CARDS, HERE, BUSCA)
for c in CARDS:
    if c["kind"] == "autoral" and not c.get("busca"):
        c["busca"] = BUSCA + "Para este card: " + c.get("lacuna", "")

VERSO = {}
DUPLICACAO = {}
IMAGENS_VISTAS = {
 "hi02-corante-vital.png": "lâmina 19: ácinos pancreáticos com macrófagos cheios de grânulos azuis junto ao ducto (DP)",
 "hi02-celula-gigante.png": "simulado Q25: célula gigante com muitos núcleos na periferia de um citoplasma enorme; sem rótulo",
 "hi02-mastocitos.png": "lâmina 22: mastócitos com grânulos roxo-escuros entre fibras musculares e vasos",
 "hi02-plasmocitos.png": "lâmina 30: plasmócitos com núcleo excêntrico e halo claro do Golgi, setas",
 "hi02-reticulares-prata.png": "simulado Q14: rede negra de fibras reticulares na impregnação pela prata; sem rótulo",
 "hi02-elasticas.png": "lâmina 47: fibras elásticas escuras e onduladas entre colágeno pálido; rótulo de texto cortado",
 "hi02-matriz-hidrofila.png": "lâmina 51: GAGs com Na+ e moléculas de água presas; faixas pretas laterais cortadas",
 "hi02-proteoglicano.png": "lâmina 49: esquema do proteoglicano em escova",
 "hi02-agregado-proteoglicano.png": "lâmina 50: agregado de proteoglicanos no ácido hialurônico com proteína de ligação rotulada",
 "hi02-integrina-fibronectina.png": "lâmina 53, painel C: fibronectina ligada à fibrila colágena e às integrinas, que se prendem à actina por proteína adaptadora; rótulos inteiros",
 "hi02-denso-modelado.png": "simulado Q2: feixes colágenos paralelos com núcleos enfileirados; sem rótulo",
 "hi02-denso-nao-modelado.png": "simulado Q6: feixes em várias direções, núcleos dispersos; sem rótulo",
 "hi02-frouxo-denso.png": "simulado Q10: epitélio com conjuntivo frouxo logo abaixo e denso não modelado ao lado; sem rótulo",
 "hi02-fagocitose.png": "lâmina 20: esquema do macrófago engolfando bactéria, fagossomo e degradação",
 "hi02-sintese-colageno.png": "lâmina 43: etapas intra e extracelulares da síntese do colágeno I",
 "hi02-mesenquima.png": "lâmina 9: célula mesenquimal indiferenciada e suas linhagens",
 "hi02-celulas-conjuntivo.png": "lâmina 11: desenho do conjuntivo com fibroblasto, macrófago, mastócito, plasmócito e leucócitos rotulados",
 "hi02-infiltrados.png": "lâmina 28: painéis A (plasmócitos, crônica) e B (neutrófilos, aguda) lado a lado, sem o painel de eosinófilos",
 "hi02-fibrocito.png": "lâmina 13: fibroblasto e fibrócitos rotulados entre fibras colágenas",
 "hi02-nodulo-linfatico.png": "lâmina 37: nódulo linfático (NL) na mucosa intestinal",
 "hi02-fibroblastos.png": "lâmina 12: fibroblastos ativos (F) com núcleo grande e prolongamentos",
 "hi02-neutrofilos-eosinofilos.png": "lâmina 33: neutrófilos (núcleo lobulado) e eosinófilos (grânulos rosa) com setas",
 "hi02-frouxo-denso-pele.png": "lâmina 59: pele com conjuntivo frouxo sob a epiderme e denso abaixo, rotulados (verso)",
 "hi02-frouxo-pele.png": "lâmina 57: conjuntivo frouxo sob a epiderme, rotulado (verso)",
 "hi02-adipocitos.png": "lâmina 25: adipócitos uniloculares com núcleo achatado na periferia (N) e capilar (C)",
 "hi02-linfocito.png": "lâmina 35: linfócito pequeno entre hemácias, núcleo redondo escuro",
 "hi02-colageno-me.png": "lâmina 42: microscopia eletrônica de fibrilas colágenas com estriação transversal, em corte longitudinal e transversal",
 "hi02-colageno-rosa.png": "simulado Q12 (primeira figura): feixes colágenos grossos e ondulados, rosa pela eosina; sem rótulo"
 ,"hi02-peptidase.png": "lâmina 43, parte extracelular: pró-colágeno peptidase cortando as pontas e fibrila formada",
 "hi02-frouxo.png": "simulado Q3 (segunda figura): conjuntivo frouxo com muitas células e fibras finas e delicadas; sem rótulo",
}
REVISAO = {}
ESCOPO = {"objetivo": "Tecido conjuntivo propriamente dito: células residentes e transitórias, matriz extracelular (colágenos, fibras reticulares e elásticas, substância fundamental) e classificação frouxo × denso modelado × não modelado.",
          "centrais": [["definição", "matriz-abundante", "residentes-transitorias"], ["matriz", "matriz-org", "substancia-hidrofila", "proteoglicano-glicoproteina"],
                       ["classificação", "propriamente-dito-org", "frouxo-funcao", "denso-funcao", "denso-modelado", "denso-nao-modelado"]],
          "exemplos": ["pâncreas com corante vital", "tendão e derme como exemplos de denso"], "outras_aulas": ["03 Tecido adiposo", "cartilagem e osso", "sangue", "UC03 inflamação e reparo"]}
ESCOPO["centrais"].append(["núcleo verde: características e reconhecimento cobrados em prova", *_VERDES])
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
