# Especificação — 04 Células do sangue e hematopoese (UC02 P1, Histologia; 98 lâminas + 59 da aula extra de hematopoese). Pipeline v20.
import json as _json, pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, kh, ORG, finalizar, acervo, _call

PIPELINE_VERSAO = 20
REESCRITA_MOTIVOS = {f"ak{n}": {"Extra": "crédito da figura (Wikimedia) retirado de baixo da imagem (gate de imagem); a mesma figura repetia em 8 cards e ficou só no card das linhagens mieloide e linfoide (Davi: não repetir figura)"} for n in [1479267324516, 1480558254326, 1480563819782, 1520729160540, 1480563839363, 1480563845392, 1480563853971, 1480563859218]}
_MOT_AK = "crédito da figura retirado de baixo da imagem (gate de imagem) ou formatação tirada de dentro da lacuna (regra de forma); conteúdo igual"
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc02-hi04-20261119a"
SHORT = "hi04"
LESSON = "2026-uc02-histologia-04-celulas-sangue-hematopoese"
DECK = "NEBLI::UC02::P1::Histologia::04 Células do sangue e hematopoese"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20 (etapas travadas), 19/11/2026"
IMGS = ('hi04-hematocrito.png', 'hi04-soro-plasma.png', 'hi04-membrana-hemacia.png', 'hi04-maturacao-eritroide.png', 'hi04-maturacao-mieloide.png', 'hi04-sitios.png', 'hi04-nichos.png', 'hi04-plaqueta.png', 'hi04-medula.png', 'hi04-neutrofilo-granulos.png', 'hi04-id-linfocito.png', 'hi04-id-monocito.png', 'hi04-id-basofilo.png')
MEDIA = {n: f"img/{n}" for n in IMGS}
IMG = lambda n: f'<br><br><img src="{n}" style="width:100%;max-width:850px;height:auto">'
FIG = lambda n: f'<br><img src="{n}" style="width:100%;max-width:850px;height:auto">'
BUSCA = ("Três caminhos (19/11/2026): seções de recurso do AnKing (busca/secoes: FirstAid Hematology 02_Anatomy: Hematopoiesis, Neutrophils, Erythrocytes, Thrombocytes, Monocytes, Eosinophils, Basophils, Lymphocytes); "
         "palavra-chave em AnKing e Referências Externas, inclusive Kenhub (busca/anking.txt); significado em todos os acervos, inclusive NEBLI-vivo (busca/semantica.jsonl). ")
EXCLUIDOS = [
 (1792603707366, "IO 'roseta de eritrócitos' do Kenhub: rouleaux não é dado na aula"),
 (1792603707371, "IO 'bastonete eosinófilo' do Kenhub: a aula só descreve o bastonete neutrófilo"),
 (1792603707022, "IO 'sangue' do Kenhub: vaso cheio de sangue, não ensina as células"),
 (1794755111367, "figura de referência do esfregaço do Kenhub, sem máscara de pergunta"),
]
FORA_DO_RECORTE = ["Grupos sanguíneos ABO e Rh: imunologia (UC03).", "Cascata de coagulação em detalhe: bioquímica e fisiologia.", "Anemias, leucemias e trombocitopenias: clínica."]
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
 # ───────── B1 · sangue, hematócrito, plasma ─────────
 au("conjuntivo-circulante", "Blood is a connective tissue whose cells float in a liquid extracellular matrix, the {{c1::plasma}}, moved through a closed system by the heart",
    "A-aula", "B1", "sangue como conjuntivo", 5, "definição da lâmina 5, da monitoria e do Junqueira",
    extra="Blood volume is about 7% of body weight.",
    itens=["L5", "F25p1", "F3p3", "F38p238"], lacuna=LAC('"blood connective tissue plasma matrix"')),
 au("funcoes-org", ORG("<b>Blood</b> functions:<br><br>Carries O2, nutrients, hormones and wastes: {{c1::transport}}<br>Brings leukocytes and antibodies to tissues: {{c1::defense}}<br>Buffers pH, clots and distributes heat: {{c1::homeostasis}}"),
    "A-aula", "B1", "funções do sangue", 6, "lista da lâmina 6 e da monitoria", organizador=True,
    extra="Circulating through the whole body, it links distant organs.",
    itens=["L6", "F25p1", "F28p1"], lacuna=LAC('"functions of blood transport defense homeostasis"')),
 au("hematocrito", "Centrifuged blood with anticoagulant settles by density, and the fraction of its volume taken by the red bottom layer of erythrocytes is the {{c1::hematocrit}}",
    "V-prova", "B1", "hematócrito", 8, "lâmina 8, resumo P1 e Junqueira (camadas cobradas na P1)",
    extra="About 40 to 50% in men and 35 to 45% in women<br>A thin grey layer of leukocytes and platelets lies above it" + IMG("hi04-hematocrito.png"),
    itens=["L8", "F3p3", "F38p238", "F25p2"], lacuna=LAC('"hematocrit centrifuged blood layers"')),
 au("plasma-composicao", "Plasma is about 90% water with 7% proteins, and its small solutes equilibrate with interstitial fluid, so plasma composition mirrors the {{c1::extracellular}} fluid",
    "R-detalhe", "B1", "composição do plasma", 10, "lâmina 10 e Junqueira",
    extra="The rest is salts and organic compounds such as glucose, amino acids and hormones.",
    itens=["L10", "F38p239", "F25p2"], lacuna=LAC('"plasma composition water proteins"')),
 au("proteinas-plasma-org", ORG("<b>Plasma proteins</b> by role:<br><br>Made in the liver, holds water in the vessels: {{c1::albumin}}<br>Gamma globulins: {{c1::antibodies}}<br>Converted into fibrin in the clot: {{c1::fibrinogen}}"),
    "V-pilar", "B1", "proteínas do plasma", 11, "lâmina 11, questões orientadoras e V/F da aula (albumina não coagula)", organizador=True,
    extra="Lack of albumin causes generalized edema<br>Prothrombin is the other clotting protein",
    itens=["L11", "F28p1", "F38p239", "L95"], lacuna=LAC('"plasma proteins albumin globulins fibrinogen"')),

 # ───────── B2 · coagulação e soro ─────────
 au("trombina-fibrina", "In clotting, prothrombin becomes thrombin, which converts soluble fibrinogen into {{c1::fibrin}}, whose polymerized net traps blood cells",
    "A-aula", "B2", "da protrombina à fibrina", 12, "lâminas 12–13 e resumo P1",
    extra="Platelets and about 16 plasma proteins take part in the cascade.",
    itens=["L12", "L13", "F3p4", "F38p239"], lacuna=LAC('"thrombin converts fibrinogen to fibrin"')),
 au("soro-plasma", "Blood left to clot without anticoagulant uses up its <b>fibrinogen</b> in the clot, so the fluid left on top is {{c1::serum}}, not plasma",
    "V-prova", "B2", "soro × plasma", 16, "lâmina 16, monitoria, orientadoras e V/F da aula (soro e plasma diferem)",
    extra="Plasma is collected with anticoagulant and keeps the clotting factors." + IMG("hi04-soro-plasma.png"),
    itens=["L16", "F25p2", "F28p1", "F3p4", "L95"], lacuna=LAC('"serum versus plasma clotting factors"')),

 # ───────── B3 · esfregaço e coloração ─────────
 au("romanowsky", "In blood smears stained with Romanowsky mixtures such as Giemsa, acidophilic structures turn pink, basophilic ones blue, and those taking the purple {{c1::azures}} are called azurophilic",
    "V-prova", "B3", "corantes do esfregaço", 23, "lâmina 23, resumo P1 e Junqueira; base de toda a leitura de leucócitos",
    extra="Eosin is the acid dye and methylene blue the basic one<br>A smear spreads a drop thin so cells lie apart",
    itens=["L21", "L23", "F3p4", "F38p239"], lacuna=LAC('"Romanowsky Giemsa azurophilic blood smear"')),
 K(1520729572199, "A-aula", "B3", "diferencial de leucócitos", 24, "porcentagens da lâmina 24", itens=["L24", "F38p243"]),
 K(1480563877239, "A-aula", "B3", "contagem de leucócitos", 24, "número de leucócitos", itens=["L24", "L40"]),

 # ───────── B4 · hemácias ─────────
 K(1479265720028, "A-aula", "B4", "função da hemácia", 26, "transporte de gases", itens=["L26", "L31"]),
 K(1479267245077, "A-aula", "B4", "hemácia sem núcleo", 26, "anucleada", itens=["L26", "F25p2", "F18p7"]),
 K(1479267249308, "A-aula", "B4", "hemácia sem organelas", 26, "sem organelas", itens=["L26", "F18p7"]),
 sh(1791647353546, "azul", "B4", "hemácia sem mitocôndria", 26, "A-aula: cópia NEBLI viva (UC01) de por que a hemácia não usa corpos cetônicos", itens=["L26"]),
 sh(1794624624456, "azul", "B4", "90% da glicose na glicólise", 34, "A-aula: cópia NEBLI viva (UC01) da glicólise na hemácia", itens=["L34", "F38p240"]),
 K(1479267251984, "V-pilar", "B4", "forma bicôncava", 28, "forma da hemácia", itens=["L28", "F38p240", "F18p7"]),
 au("membrana-hemacia", "The biconcave shape is held by a <b>cytoskeleton</b> of {{c1::spectrin}} and actin anchored to the membrane, so its defects make spherical, fragile red cells",
    "A-aula", "B4", "citoesqueleto da hemácia", 29, "lâmina 29 e Junqueira",
    extra="This is hereditary spherocytosis, cleared early by spleen macrophages" + IMG("hi04-membrana-hemacia.png"),
    itens=["L29", "F38p240"], lacuna=LAC('"spectrin ankyrin red cell shape spherocytosis"')),
 au("hemacia-acidofila", "Red cells are packed with hemoglobin, a basic protein, so in smears they take up eosin and look {{c1::acidophilic}}",
    "A-aula", "B4", "por que a hemácia é rosa", 31, "resumo P1 e Junqueira",
    extra="Hemoglobin carries O2 as oxyhemoglobin and CO2 as carbaminohemoglobin.",
    itens=["L31", "F3p4", "F38p240"], lacuna=LAC('"erythrocyte acidophilic hemoglobin eosin"')),
 K(1479267257908, "A-aula", "B4", "vida de 120 dias", 32, "sobrevida da hemácia", itens=["L32", "F25p2", "F18p8"]),
 K(1476661124964, "A-aula", "B4", "remoção pelos macrófagos", 32, "destino da hemácia velha", itens=["L32", "F38p241", "F28p1"], fields_override={"Text": "<div>After ~120 days, <b>red blood cells</b> are removed by <u>macrophages</u> of the {{c1::reticuloendothelial}}<b> system</b> </div>"}),
 au("anemia", "Anemia means too little functional {{c1::hemoglobin}} for the tissues, from bleeding, low marrow output or faster destruction of red cells",
    "A-aula", "B4", "anemia", 32, "lâmina 32, questões orientadoras e Junqueira",
    extra="The red cell count may even be normal if each cell carries little hemoglobin.",
    itens=["L32", "F28p1", "F38p240", "F3p5"], lacuna=LAC('"anemia definition causes"')),
 K(1478915642894, "V-prova", "B4", "reticulócito", 33, "cobrado na P1 2023 e nas V/F da aula", itens=["L33", "F4p3", "L95", "F38p239"], fields_override={"Text": "<div>{{c1::Reticulocytes}} are <b>young RBCs</b> released from the bone marrow</div>"}),
 K(1478915656264, "A-aula", "B4", "reticulócito azulado", 33, "RNA residual", itens=["F38p261"]),
 au("reticulocito-poucos", "Reticulocytes stay only about a day in the blood before maturing, so normally they are just {{c1::0.5 to 2.5}}% of red cells",
    "V-prova", "B4", "poucos reticulócitos", 33, "falsa das V/F da aula e da P1 2023 (grandes quantidades)",
    extra="Many reticulocytes suggest the marrow is replacing lost cells, as after bleeding.",
    itens=["L95", "F4p3", "F38p239", "F38p261"], lacuna=LAC('"reticulocyte percentage normal"')),
 sh(1794895121212, "rosa", "B4", "10% pela via das pentoses", 34, "R-detalhe: cópia NEBLI viva (UC02 Bioquímica) da via das pentoses na hemácia", itens=["L34", "F38p240"]),
 KH("eritrocito", 1792603707369, "A-aula", "B4", "eritrócito", 28, "IO do Kenhub", itens=["L28", "F17p1"]),

 # ───────── B5 · leucócitos ─────────
 K(1479267342960, "A-aula", "B5", "mononucleares e granulócitos", 38, "classificação dos leucócitos", itens=["L38", "L40", "F25p3"], fields_override={"Text": "<div><b>Leukocytes</b> (WBCs) are divided into {{c1::mononuclear}}<u> cells</u> and {{c2::granulocytes}} </div>"}),
 au("granulocitos-org", ORG("<b>Leukocytes</b> by specific granules:<br><br>Granules with a lobed nucleus: {{c1::granulocytes}}<br>No specific granules, regular nucleus: {{c1::agranulocytes}}"),
    "V-pilar", "B5", "granulócitos × agranulócitos", 38, "lâminas 38–40, orientadoras e V/F da aula (linfócito não é granulócito)", organizador=False,
    extra="Granulocytes: neutrophil, eosinophil, basophil<br>Agranulocytes: lymphocyte, monocyte<br>All have azurophilic granules, which are lysosomes",
    itens=["L38", "L40", "F28p1", "F3p5", "L95", "F38p241", "F18p9"], lacuna=LAC('"granulocytes agranulocytes classification"')),
 K(1480563880997, "R-detalhe", "B5", "leucopenia", 92, "nome da diminuição", itens=["L92"]),
 K(1480563883544, "R-detalhe", "B5", "leucocitose", 92, "nome do aumento", itens=["L92"]),
 au("diapedese", "Leukocytes leave venules by actively squeezing between endothelial cells with amoeboid movements, a process called {{c1::diapedesis}}",
    "V-prova", "B5", "diapedese", 49, "lâmina 49, Liao e V/F da aula (diapedese é ativa)",
    extra="They are guided by chemotaxis, moving toward higher concentrations of signals from the injured tissue.",
    itens=["L49", "L48", "L95", "F18p14", "F3p3", "F38p243"], lacuna=LAC('"diapedesis leukocyte migration"')),
 sh(1791780341641, "azul", "B5", "inflamação aguda com neutrófilos", 41, "A-aula: cópia NEBLI viva (UC03) da inflamação aguda", itens=["L41"]),
 sh(1791983679757, "azul", "B5", "inflamação crônica", 41, "A-aula: cópia NEBLI viva (UC03) da inflamação crônica", itens=["L41"]),

 # ───────── B6 · neutrófilos ─────────
 sh(1792242114274, "verde", "B6", "neutrófilo mais comum", 42, "V-hy: cópia NEBLI viva (UC03) do leucócito mais numeroso", itens=["L42", "F25p4"]),
 au("neutrofilo-nucleo", "The neutrophil nucleus has 2 to 5 lobes joined by thin chromatin threads, while a young neutrophil, whose nucleus is still a curved rod, is a {{c1::band}} cell",
    "A-aula", "B6", "lóbulos e bastonete", 42, "lâminas 42–44, Junqueira e Liao",
    extra="Lobes increase as the cell ages.",
    itens=["L42", "F38p243", "F18p13", "F18p10"], lacuna=LAC('"neutrophil lobes band cell"')),
 KH("neutrofilo", 1792603707379, "V-prova", "B6", "neutrófilo", 42, "IO do Kenhub (reconhecimento no simulado)", itens=["L42", "F29p9", "F17p1"]),
 KH("multilobulado", 1792603707377, "A-aula", "B6", "núcleo multilobulado", 42, "IO do Kenhub", itens=["L42"]),
 KH("banda-neutrofila", 1792603707367, "A-aula", "B6", "bastonete", 44, "IO do Kenhub", itens=["L42", "F41p51"]),
 au("cromatina-sexual", "In female neutrophils a small drumstick appendix on the nucleus is condensed, untranscribed sex chromatin, the {{c1::Barr body}}",
    "R-detalhe", "B6", "corpúsculo de Barr", 42, "lâminas 42–43, Liao e Junqueira",
    extra="It is one of the two female sex chromosomes, kept inactive as heterochromatin.",
    itens=["L42", "F18p13", "F38p243"], lacuna=LAC('"neutrophil drumstick Barr body"')),
 KH("cromatina-sexual", 1792603707376, "R-detalhe", "B6", "cromatina sexual", 42, "IO do Kenhub", itens=["L42"]),
 au("granulos-neutrofilo-org", ORG("<b>Neutrophil granules</b>:<br><br>Small, numerous, antibacterial enzymes: {{c1::specific}} granules<br>Larger, fewer, true lysosomes: {{c1::azurophilic}} granules<br>Phosphatases and metalloproteinases: {{c1::tertiary}} granules"),
    "A-aula", "B6", "três grânulos do neutrófilo", 46, "lâmina 46, monitoria e Junqueira", organizador=True,
    extra="NADPH oxidase adds reactive oxygen species that kill engulfed microbes." + IMG("hi04-neutrofilo-granulos.png"),
    itens=["L46", "F25p4", "F3p6", "F38p243"], lacuna=LAC('"neutrophil specific azurophilic tertiary granules"')),
 sh(1792242115096, "azul", "B6", "neutrófilo fagocita", 51, "A-aula: cópia NEBLI viva (UC03)", itens=["L51", "F25p4"]),
 sh(1792242114595, "azul", "B6", "neutrófilos na infecção bacteriana", 51, "A-aula: cópia NEBLI viva (UC03)", itens=["L51", "F38p244"]),
 sh(1791780359733, "rosa", "B6", "quimiotáticos de neutrófilo", 48, "R-detalhe: cópia NEBLI viva (UC03) dos quimiotáticos", itens=["L48"]),

 # ───────── B7 · eosinófilos ─────────
 K(1479267428229, "A-aula", "B7", "núcleo bilobulado", 56, "eosinófilo", itens=["L56", "F18p11"]),
 au("eosinofilo-granulos", "Eosinophil granules are large and stain with eosin because their crystalloid core is rich in {{c1::major basic protein}}, an arginine-rich protein",
    "A-aula", "B7", "por que o grânulo é rosa", 56, "lâmina 56 e Junqueira",
    extra="Its granules also hold eosinophil cationic protein and peroxidase, toxic to parasites.",
    itens=["L56", "F38p245", "F3p6"], lacuna=LAC('"eosinophil major basic protein granule"')),
 KH("eosinofilo", 1792603707368, "V-prova", "B7", "eosinófilo", 56, "IO do Kenhub (reconhecimento no simulado)", itens=["L56", "F29p9", "F17p1"]),
 KH("granulos-eosinofilos", 1792603707375, "A-aula", "B7", "grânulos eosinófilos", 56, "IO do Kenhub", itens=["L56"]),
 sh(1791780353019, "verde", "B7", "eosinófilo contra helmintos", 58, "V-hy: cópia NEBLI viva (UC03)", itens=["L58", "F38p246"]),
 K(1479267441906, "A-aula", "B7", "fagocita complexos antígeno-anticorpo", 58, "Junqueira e Liao (a monitoria diz que não fagocita)", itens=["L58", "F38p246", "F18p15", "F25p5"]),
 sh(1791780353397, "azul", "B7", "proteína básica principal", 58, "A-aula: cópia NEBLI viva (UC03)", itens=["L58"]),

 # ───────── B8 · basófilos ─────────
 K(1479267449622, "V-prova", "B8", "grânulos de heparina e histamina", 63, "lâminas 63–64 e P1 2023", itens=["L63", "L64", "F38p246", "F25p6"], fields_override={"Text": "<div>The granules of <u>basophils</u> contain {{c1::heparin}} (anticoagulant) and {{c2::histamine}} (vasodilator) </div>"}),
 au("basofilo-aspecto", "Basophils are the rarest leukocytes, and their large granules of sulfated {{c1::heparin}} take the basic dye so densely that they hide the nucleus" + FIG("hi04-id-basofilo.png"),
    "V-prova", "B8", "reconhecer o basófilo", 63, "lâminas 63–64, simulado e monitoria",
    extra="Less than 1% of leukocytes, which makes them hard to find in a smear.",
    itens=["L63", "L64", "F29p9", "F25p6", "F18p16"], lacuna=LAC('"basophil granules obscure nucleus"')),
 KH("basofilo", 1792603707364, "A-aula", "B8", "basófilo", 63, "IO do Kenhub", itens=["L63", "F17p1"]),
 K(1479267458173, "A-aula", "B8", "basófilos e alergia", 68, "função", itens=["L68", "L64"]),
 sh(1791629596372, "azul", "B8", "IgE em mastócito e basófilo", 64, "A-aula: cópia NEBLI viva (UC03)", itens=["L64", "L68"]),
 au("basofilo-mastocito", "Basophils act like tissue mast cells, binding IgE and releasing histamine, yet they arise from different {{c1::bone marrow}} precursors, so they are not the same cell",
    "R-detalhe", "B8", "basófilo × mastócito", 68, "lâmina 68 e Junqueira",
    extra="Basophils circulate, mast cells live in connective tissue.",
    itens=["L68", "F38p246"], lacuna=LAC('"basophil versus mast cell origin"')),

 # ───────── B9 · linfócitos ─────────
 K(1479267508916, "A-aula", "B9", "núcleo redondo denso", 73, "morfologia do linfócito", itens=["L73"], duplicacao_ok="ganho: morfologia do linfócito; o autoral cobra a função imune", fields_override={"Text": "<div>What <i>class</i> of cells have a <b>round, densely stained nucleus</b> with a <b>small amount of cytoplasm</b>? </div><br><div>{{c1::Lymphocytes}} (e.g., B cells, T cells, NK cells)</div>"}),
 au("linfocito-pequeno", "A small lymphocyte is about the size of a red cell, with a round dark nucleus filling it and only a thin {{c1::blue}} rim of cytoplasm" + FIG("hi04-id-linfocito.png"),
    "V-prova", "B9", "reconhecer o linfócito", 73, "lâminas 73–74, simulado, Junqueira e monitoria",
    extra="The nucleus may show a notch, which does not make it a monocyte.",
    itens=["L73", "F29p1", "F29p9", "F29p10", "F38p248", "F25p7"], lacuna=LAC('"small lymphocyte smear identification"')),
 KH("linfocito-pequeno", 1792603707370, "A-aula", "B9", "linfócito pequeno", 73, "IO do Kenhub", itens=["L73", "F17p1"]),
 KH("linfocito-grande", 1792603707365, "R-detalhe", "B9", "linfócito grande", 73, "IO do Kenhub", itens=["F29p12"]),
 au("linfocitos-org", ORG("<b>Lymphocytes</b> by function:<br><br>Become plasma cells that make antibodies: {{c1::B}} cells<br>CD4 helpers and CD8 killers: {{c1::T}} cells<br>Kill infected and tumor cells without priming: {{c1::NK}} cells"),
    "A-aula", "B9", "B, T e NK", 75, "lâminas 75–77, monitoria e Junqueira", organizador=True,
    extra="NK = natural killer<br>They look alike in smears and are told apart by surface molecules",
    itens=["L75", "L77", "L71", "F25p7", "F18p17", "F3p7"], lacuna=LAC('"B T NK lymphocytes functions"')),
 au("linfocito-recircula", "Unlike other leukocytes, which die in the tissues, {{c1::lymphocytes}} return from tissues to the blood and recirculate, some living for years",
    "R-detalhe", "B9", "linfócitos recirculam", 74, "Junqueira e lâmina 74",
    extra="That explains their very variable life span, from days to years.",
    itens=["F38p249", "F38p248"], duplicacao_ok="ganho: o que distingue o linfócito dos outros leucócitos (recircula); o AnKing pergunta a morfologia", lacuna=LAC('"lymphocytes recirculate"')),

 # ───────── B10 · monócitos ─────────
 K(1479267380639, "A-aula", "B10", "núcleo em rim", 79, "monócito", itens=["L79", "F18p18"]),
 au("monocito-maior", "Monocytes are the largest leukocytes in a smear, room for over two red cells, and their kidney-shaped nucleus looks pale because the chromatin is {{c1::loose}}" + FIG("hi04-id-monocito.png"),
    "V-prova", "B10", "reconhecer o monócito", 82, "lâmina 82, simulado e V/F da aula e da P1 2023 (são os maiores)",
    extra="Loose chromatin fits a cell that is not terminal.",
    itens=["L82", "L79", "F29p10", "F29p11", "L95", "F4p3", "F38p249", "F18p12"], lacuna=LAC('"monocyte largest leukocyte kidney nucleus"')),
 KH("monocito", 1792603707372, "A-aula", "B10", "monócito", 79, "IO do Kenhub", itens=["L79", "F17p1"]),
 KH("azurofilos-monocito", 1792603707374, "R-detalhe", "B10", "grânulos azurófilos do monócito", 79, "IO do Kenhub", itens=["L79"]),
 sh(1791983680358, "verde", "B10", "monócito vira macrófago", 80, "V-hy: cópia NEBLI viva (aula 02 e UC03)", itens=["L80", "F25p8", "F28p1"]),
 au("monocito-nao-terminal", "Unlike granulocytes, which are terminal cells, the monocyte is an {{c1::intermediate}} stage that circulates briefly and becomes a macrophage in the tissue",
    "A-aula", "B10", "monócito não é terminal", 80, "lâmina 80, tabela da aula e Junqueira",
    extra="The book gives about 8 hours in blood, the slide about 20 hours.",
    itens=["L80", "F38p267", "F38p251"], lacuna=LAC('"monocyte not terminal cell"')),

 # ───────── B11 · plaquetas ─────────
 K(1479267324516, "V-pilar", "B11", "plaquetas de megacariócitos", 84, "origem das plaquetas", itens=["L84", "F25p9", "F28p1", "F18p19"], fields_override={"Extra": "Megakaryocytes release platelets in the pulmonary circulation"}),
 K(1479267329028, "A-aula", "B11", "vida das plaquetas", 86, "sobrevida", itens=["L86", "F38p251"]),
 au("plaqueta-estrutura", "A platelet has a pale blue {{c1::hyalomere}}, with a marginal bundle of microtubules, around a purple granulomere that stores its granules",
    "R-detalhe", "B11", "hialômero e granulômero", 86, "Junqueira e resumo P1",
    extra="Actin and myosin later retract the clot." + IMG("hi04-plaqueta.png"),
    itens=["L86", "F38p251", "F3p7"], lacuna=LAC('"platelet hyalomere granulomere"')),
 sh(1793986739464, "rosa", "B11", "grânulos alfa", 87, "R-detalhe: cópia NEBLI viva (UC03)", itens=["L87", "F38p251"]),
 sh(1793986734190, "rosa", "B11", "grânulos densos", 87, "R-detalhe: cópia NEBLI viva (UC03)", itens=["L87", "F38p251"]),
 au("hemostasia-org", ORG("<b>Platelets in hemostasis</b>, in order:<br><br>Stick to exposed collagen as a plug: {{c1::primary}} aggregation<br>Release ADP that recruits more platelets: {{c1::secondary}} aggregation<br>Fibrin net traps cells: {{c1::clot}}"),
    "A-aula", "B11", "etapas da hemostasia", 87, "lâminas 87–88 e Junqueira", organizador=True,
    extra="The clot then retracts by platelet actin and myosin and is removed by plasmin.",
    itens=["L87", "F38p252", "F28p1"], lacuna=LAC('"platelet primary secondary aggregation clot"')),
 KH("megacariocito", 1792603707384, "A-aula", "B11", "megacariócito", 84, "IO do Kenhub", itens=["L84", "F41p55"]),

 # ───────── B12 · medula ─────────
 au("medula-vermelha-amarela", "Red marrow fills the spaces of spongy bone and makes blood cells, while marrow that stops producing fills with {{c1::adipocytes}} and becomes yellow",
    "V-prova", "B12", "medula vermelha × amarela", 91, "lâmina 91, orientadoras, Junqueira e Liao",
    extra="Yellow marrow keeps stem cells and can turn red again after bleeding<br>Marrow is sampled from the sternum or iliac crest, and the tibia in children" + IMG("hi04-medula.png"),
    itens=["L91", "F28p1", "F38p259", "F18p37", "F41p9", "F41p16"], lacuna=LAC('"red yellow bone marrow adipocytes"')),
 sh(1794791971170, "azul", "B12", "medula vermelha", 91, "A-aula: cópia NEBLI viva do IO do Kenhub", itens=["L91"]),
 sh(1794791971444, "azul", "B12", "medula amarela", 91, "A-aula: cópia NEBLI viva do IO do Kenhub", itens=["L91"]),

 # ───────── B13 · hematopoese: conceito e sítios ─────────
 au("celulas-terminais", "Blood cells are highly specialized, short-lived and unable to divide, so they must be replaced continuously from undifferentiated {{c1::progenitor}} cells of the marrow",
    "A-aula", "B13", "por que há hematopoese contínua", 99, "aula de hematopoese (lâmina 3) e Junqueira",
    extra="This continuous production is hematopoiesis.",
    itens=["F41p3", "F38p254", "F18p36", "F41p59"], lacuna=LAC('"hematopoiesis continuous replacement short lived cells"')),
 au("sitios-org", ORG("<b>Hematopoiesis</b> by period:<br><br>Embryo, first weeks: {{c1::yolk sac}}<br>Fetus, peak at 3 to 4 months: {{c1::liver}}<br>From birth on: {{c1::bone marrow}}"),
    "V-pilar", "B13", "sítios ao longo da vida", 99, "lâminas 6–8 da hematopoese, resumo P1, Junqueira e lista de questões", organizador=True,
    extra="Spleen and thymus also help in the fetus<br>In adults red marrow stays in sternum, vertebrae, ribs and skull" + IMG("hi04-sitios.png"),
    itens=["F41p7", "F41p8", "F3p11", "F38p254", "F27p3", "F18p37"], lacuna=LAC('"sites of hematopoiesis yolk sac liver marrow"')),
 K(1480558254326, "A-aula", "B13", "célula-tronco CD34", 99, "célula-tronco hematopoética", itens=["F41p5", "F38p255"], fields_override={"Extra": ""}),
 K(1480563819782, "V-pilar", "B13", "mieloide × linfoide", 99, "duas linhagens", itens=["F41p5", "F38p255", "F18p39"], fields_override={"Extra": "<img src=\"3cc3628727cfe2c485b0540e5caf20c4.jpg\" width=\"680\">"}),
 au("blasto-morfologia", "Stem and progenitor cells look alike, like large lymphocytes, so the first cell with a lineage-specific look is the precursor, or {{c1::blast}}",
    "A-aula", "B13", "precursoras (blastos)", 99, "Junqueira (p. 255) e Liao",
    extra="Potency and self-renewal fall at each step while specialization rises.",
    itens=["F38p255", "F38p256", "F18p39"], lacuna=LAC('"hematopoietic precursor blast first morphology"')),
 au("nichos", "Anchored to matrix near the bone, hematopoietic stem cells stay quiescent in the {{c1::osteoblastic}} niche, while maturing cells are released near the sinusoids of the vascular niche",
    "V-prova", "B13", "nicho osteoblástico × vascular", 99, "lâmina 14 da hematopoese, falsa da P1 2023 e lista de questões",
    extra="The P1 marked false that the osteoblastic niche matures and releases blood cells." + IMG("hi04-nichos.png"),
    itens=["F41p14", "F41p21", "F4p3", "F27p3", "F3p12", "F18p38", "F38p259"], lacuna=LAC('"osteoblastic niche quiescence vascular niche release"')),
 au("medula-estroma", "The marrow stroma is a mesh of reticular cells and type III collagen crossed by {{c1::sinusoid}} capillaries, and its cells secrete the cytokines that drive hematopoiesis",
    "A-aula", "B13", "estroma da medula", 99, "lâmina 12 da hematopoese e Junqueira",
    extra="Adipocytes make up about half of adult red marrow.",
    itens=["F41p12", "F38p259", "F3p12"], lacuna=LAC('"bone marrow stroma reticular sinusoids"')),

 # ───────── B14 · regulação ─────────
 au("fatores-crescimento", "Hematopoietic growth factors bind <b>membrane receptors</b> and, through second messengers, switch on genes for proliferation, differentiation and {{c1::maturation}}",
    "A-aula", "B14", "como agem os fatores", 121, "lâminas 28–29 da hematopoese e Junqueira",
    extra="Early factors act on many lineages, late ones on a single lineage.",
    itens=["F41p28", "F41p29", "F38p256", "F18p40"], lacuna=LAC('"hematopoietic growth factor receptor signaling"')),
 au("epo", "Kidney interstitial cells sense low blood {{c1::oxygen}} and release erythropoietin, which keeps red-cell precursors alive and drives hemoglobin synthesis",
    "V-pilar", "B14", "eritropoetina", 121, "lâminas 32, 40 e 46 da hematopoese, Junqueira, Liao e lista de questões",
    extra="In hypoxia HIF-1α escapes degradation and turns on the EPO gene<br>So lung disease raises the red-cell count",
    itens=["F41p32", "F41p40", "F41p46", "F38p261", "F38p258", "F18p45", "F27p3"], lacuna=LAC('"erythropoietin kidney hypoxia HIF"')),
 K(1520729160540, "A-aula", "B14", "trombopoetina no fígado", 121, "regulador das plaquetas", itens=["F41p34", "F38p268"], fields_override={"Text": "<b>Thrombopoietin</b> <i>stimulates</i> {{c1::megakaryocyte}} proliferation and is <i>made</i> in the {{c1::liver}}", "Extra": "Megakaryocytes release platelets in the pulmonary circulation"}),
 au("tpo-regulacao", "Thrombopoietin is made at a constant rate and is bound and removed by platelets, so its free level, and megakaryocyte output, rise when platelets are {{c1::few}}",
    "A-aula", "B14", "regulação da TPO", 121, "lâmina 34 da hematopoese",
    extra="TPO = thrombopoietin, the main regulator of megakaryocytes and platelets.",
    itens=["F41p34", "F38p268"], lacuna=LAC('"thrombopoietin regulation platelet mass"')),
 au("g-csf", "Infection products such as LPS, IL-1 and TNF make endothelium, fibroblasts and macrophages release {{c1::G-CSF}}, which multiplies and activates neutrophils",
    "A-aula", "B14", "G-CSF", 121, "lâmina 36 da hematopoese, Liao e lista de questões",
    extra="G-CSF = granulocyte colony-stimulating factor<br>It also delays neutrophil apoptosis",
    itens=["F41p36", "F18p43", "F27p3", "F38p258", "F3p12"], lacuna=LAC('"G-CSF neutrophil production infection"')),
 au("fatores-transcricao", "Lineage choice is made by {{c1::transcription}} factors, which switch on the genes of one lineage and switch off those of the others",
    "R-detalhe", "B14", "fatores de transcrição", 121, "lâmina 38 da hematopoese e Liao",
    extra="They act at every step, together with the growth factors outside the cell.",
    itens=["F41p38", "F18p40"], lacuna=LAC('"transcription factors lineage commitment"')),
 au("b12-folato", "Red-cell maturation needs DNA synthesis and hemoglobin, so lack of vitamin B12, folic acid or {{c1::iron}} impairs it",
    "A-aula", "B14", "nutrientes da hematopoese", 121, "lâmina 5 da hematopoese e lista de questões (B12)",
    extra="B12 and folate feed DNA synthesis, iron goes into heme.",
    itens=["F41p5", "F27p3"], lacuna=LAC('"vitamin B12 folate iron erythropoiesis"')),

 # ───────── B15 · maturação ─────────
 K(1480563839363, "A-aula", "B15", "eritroblastos", 141, "linhagem eritroide", itens=["F41p52"], fields_override={"Text": "<div><b>Myeloid stem cells</b> may differentiate into {{c1::erythroblasts}}, which mature into <b>RBCs</b></div>", "Extra": ""}),
 K(1480563845392, "A-aula", "B15", "mieloblastos", 141, "linhagem granulocítica", itens=["F41p50"], fields_override={"Text": "<div><b>Myeloid stem cells</b> may differentiate into {{c1::myeloblasts}}, which mature into <b>granulocytes</b> </div>", "Extra": "e.g., neutrophils, basophils, eosinophils"}),
 K(1480563853971, "A-aula", "B15", "monoblastos", 141, "linhagem monocítica", itens=["F38p267"], fields_override={"Text": "<div><div><b>Myeloid stem cells</b> may differentiate into {{c1::monoblasts}}, which mature into <b>monocytes</b></div></div>", "Extra": ""}),
 K(1480563859218, "A-aula", "B15", "megacarioblastos", 141, "linhagem megacariocítica", itens=["F41p55"], fields_override={"Text": "<div><div><b>Myeloid stem cells</b> may differentiate into {{c1::megakaryoblasts}}, which mature into <b>megakaryocytes</b></div></div>", "Extra": ""}),
 au("diferenciacao-geral", "As blood cells mature, the nucleus shrinks and its chromatin {{c1::condenses}}, while the cytoplasm fills with the final product",
    "A-aula", "B15", "o que muda na maturação", 141, "lâmina 48 da hematopoese, Liao e resumo P1",
    extra="Hemoglobin in red cells, specific granules in granulocytes.",
    itens=["F41p48", "F3p13"], lacuna=LAC('"maturation chromatin condensation nucleus shrinks"')),
 au("eritroide-org", ORG("<b>Erythroid maturation</b>, middle steps:<br><br>Smaller cell, blue cytoplasm full of ribosomes: {{c1::basophilic}} erythroblast<br>Hemoglobin plus RNA gives grey cytoplasm: {{c1::polychromatic}} erythroblast<br>Pink cytoplasm, pyknotic nucleus about to leave: {{c1::orthochromatic}} erythroblast"),
    "V-pilar", "B15", "maturação eritroide", 141, "lâminas 33 de sangue e 52 da hematopoese, Junqueira e Liao", organizador=True,
    extra="Proerythroblast before, reticulocyte and red cell after<br>Mitoses occur only in the first stages" + IMG("hi04-maturacao-eritroide.png"),
    itens=["L33", "F41p52", "F38p260", "F18p44", "F3p13"], lacuna=LAC('"erythroid maturation basophilic polychromatic orthochromatic"')),
 au("perda-nucleo", "Losing the nucleus leaves room for more hemoglobin, cuts the cell's own O2 use and makes it smaller and more {{c1::deformable}}",
    "A-aula", "B15", "por que a hemácia perde o núcleo", 141, "lâmina 54 da hematopoese e resumo P1",
    extra="A macrophage at the center of the erythroblastic island eats the extruded nuclei.",
    itens=["F41p54", "F3p13", "F38p260"], duplicacao_ok="ganho: por que a hemácia perde o núcleo; o card da anemia pergunta o que falta ao tecido", lacuna=LAC('"advantages enucleation red cell"')),
 au("mieloide-org", ORG("<b>Granulocyte maturation</b>, in order:<br><br>First specific granules appear: {{c1::promyelocyte}}<br>Deeply notched nucleus: {{c1::metamyelocyte}}<br>Curved rod nucleus, last step before lobes: {{c1::band}}"),
    "V-pilar", "B15", "maturação mieloide", 141, "lâminas 49–50 da hematopoese, Junqueira, Liao e resumo P1", organizador=True,
    extra="Myeloblast, then myelocyte, come between<br>From myeloblast to blood takes about 11 days" + IMG("hi04-maturacao-mieloide.png"),
    itens=["F41p50", "F38p263", "F18p42", "F3p13"], duplicacao_ok="ganho: a sequência de maturação; o card do núcleo pergunta a forma do neutrófilo jovem", lacuna=LAC('"myeloblast promyelocyte myelocyte metamyelocyte band"')),
 au("desvio-esquerda", "When infection or a growth factor speeds neutrophil release, immature forms such as band cells reach the blood, a {{c1::left shift}}",
    "V-prova", "B15", "desvio à esquerda", 141, "lâmina 51 da hematopoese, P1 2023 (questão 2), Junqueira e lista de questões",
    extra="The marrow reserve is used up before maturation ends.",
    itens=["F41p51", "F4p3", "F27p3", "F38p265"], duplicacao_ok="ganho: o porquê (demanda acelera a saída); o AnKing só nomeia", lacuna=LAC('"left shift band cells infection"')),
 au("megacariocito-endomitose", "Megakaryocytes replicate their DNA without dividing, by {{c1::endomitosis}}, becoming giant polyploid cells whose cytoplasm will form many platelets",
    "A-aula", "B15", "endomitose", 141, "lâminas 55–57 da hematopoese, monitoria, Junqueira e Liao",
    extra="Demarcation membranes outline each future platelet." ,
    itens=["F41p55", "F41p57", "F25p9", "F38p267", "F38p268", "F18p46"], lacuna=LAC('"megakaryocyte endomitosis polyploid"')),
 au("proplaquetas", "Megakaryocytes sit next to marrow {{c1::sinusoids}} and push long processes into their lumen, whose tips break off as platelets",
    "A-aula", "B15", "liberação das plaquetas", 141, "lâmina 57 da hematopoese, Junqueira e Liao",
    extra="Platelets are released continuously, not only when clotting is needed.",
    itens=["F41p57", "F38p268", "F18p46", "L95"], lacuna=LAC('"proplatelets sinusoid megakaryocyte"')),
]

CARDS += [
 au("reserva-neutrofilos", "In <b>infection</b>, more neutrophils reach the blood because production rises and they spend less time in the marrow {{c1::reserve}} compartment",
    "R-detalhe", "B15", "compartimentos dos neutrófilos", 141, "falta do revisor (Junqueira p. 265)",
    extra="Exercise or epinephrine instead releases the marginated pool, with no extra production",
    itens=["F38p265"], lacuna=LAC('"neutrophil marrow reserve compartment infection"')),
 au("nome-neutrofilo", "Eosinophil granules bind the acid dye and basophil granules the basic dye, whereas <b>neutrophil</b> specific granules stain {{c1::neutral}}, which names the cell",
    "V-prova", "B6", "origem do nome neutrófilo", 42, "falsa da P1 2023 (nome viria de neutralizar)",
    extra="The P1 marked false that the name comes from neutralizing microbes",
    itens=["F4p3"], lacuna=LAC('"neutrophil name neutral staining"')),
 au("linfocito-funcional", "Among the leukocytes, the {{c1::lymphocytes}} are the main <b>functional cells</b> of the immune system, recognizing foreign molecules and fighting them with antibodies or cytotoxicity",
    "A-aula", "B9", "linfócitos e imunidade", 71, "lâmina 71 e P1 2023",
    extra="Monocytes are also agranulocytes but act as phagocytes and antigen presenters",
    itens=["L71", "F4p3"], lacuna=LAC('"lymphocytes main functional cells immune system"'),
    duplicacao_ok="ganho: o papel do linfócito no sistema imune; os outros cards cobram a morfologia e a recirculação"),
 au("plaquetas-contagem", "Platelets circulate at {{c1::150 to 450}} thousand per microliter of <b>blood</b> and last about 10 days",
    "R-detalhe", "B11", "número de plaquetas", 84, "falta do revisor (lâmina 24 e Junqueira p. 243 e 252)",
    extra="Red cells are 4 to 5.4 million per microliter in women and 4.6 to 6 million in men",
    itens=["L24", "F38p243", "F38p252"], lacuna=LAC('"platelet count normal range"')),
 au("fatores-fonte-org", ORG("<b>Hematopoietic growth factors</b> by main source:<br><br>Kidney interstitial cells: {{c1::erythropoietin}}<br>Liver: {{c1::thrombopoietin}}<br>Endothelium, fibroblasts and macrophages: {{c1::G-CSF}}"),
    "A-aula", "B14", "fonte dos fatores", 121, "falta do revisor (lâminas 29–36 da hematopoese e Junqueira tab. 13.2)", organizador=True,
    extra="G-CSF = granulocyte colony-stimulating factor<br>They act on red cells, megakaryocytes and granulocytes",
    itens=["F41p29", "F41p32", "F41p34", "F41p36", "F38p258"], lacuna=LAC('"growth factor sources erythropoietin thrombopoietin G-CSF"'),
    duplicacao_ok="ganho: compara as fontes dos três fatores; os avulsos cobram a ação de cada um"),
 au("sangue-periferico", "Compared with bone marrow, full of precursors, <b>peripheral blood</b> holds only mature circulating cells and proportionally more {{c1::erythrocytes}}",
    "R-detalhe", "B13", "sangue periférico × medula", 99, "falta do revisor (resumo P1 p. 13)",
    extra="Peripheral blood has proportionally fewer platelets and leukocytes than marrow",
    itens=["F3p13"], lacuna=LAC('"peripheral blood versus bone marrow composition"')),
 au("bilirrubina", "When macrophages digest old red cells, the heme of hemoglobin is turned into {{c1::bilirubin}} and the <b>iron</b> is reused",
    "A-aula", "B4", "destino da hemoglobina", 32, "falta do revisor (questões orientadoras Q6)",
    extra="Globin is broken down into amino acids",
    itens=["F28p1", "F38p241"], lacuna=LAC('"heme bilirubin iron recycled macrophage"')),
 au("identifica-granulocito-org", ORG("<b>Identify the granulocyte</b> in a smear:<br><br>2 to 5 lobes, small pale granules: {{c1::neutrophil}}<br>Bilobed nucleus, large pink granules: {{c1::eosinophil}}<br>Large dark granules hide the nucleus: {{c1::basophil}}"),
    "V-pilar", "B5", "reconhecer os granulócitos", 56, "falta do revisor: leitura cobrada no simulado e na P1 2023 (identificar elementos figurados)", organizador=True,
    extra="Agranulocytes: monocyte, kidney nucleus and largest cell, and lymphocyte, round dark nucleus, size of a red cell",
    itens=["L56", "L63", "F4p3"], lacuna=LAC('"identify granulocytes smear"'),
    duplicacao_ok="ganho: compara os três granulócitos pelos critérios; os IO cobram cada célula isolada"),
 K(1473385326286, "V-prova", "B14", "EPO no rim na hipóxia", 121, "HY trazido pelo revisor; cobrado nas listas e na P1", itens=["F41p32", "F41p40", "F27p3"], fields_override={"Text": "<div>{{c1::Erythropoietin (EPO)}} is a <u>hormone</u> synthesized in the <u>kidneys</u> in response to {{c2::hypoxia}}</div>"}),
 K(1480563965313, "A-aula", "B15", "desvio à esquerda", 141, "HY trazido pelo revisor", itens=["F41p51", "F4p3"], fields_override={"Text": "A(n) {{c1::left}}<b> shift</b> is an <u>increase</u> in <b>neutrophil</b> <i>precursors</i>, such as band cells and metamyelocytes, in peripheral blood"}),
 K(1487642722079, "A-aula", "B6", "NADPH oxidase", 46, "HY trazido pelo revisor (lâmina 46)", itens=["L46", "F38p246"]),
]

BOLD = {"conjuntivo-circulante": "connective tissue", "hematocrito": "density", "plasma-composicao": "equilibrate", "trombina-fibrina": "prothrombin",
        "romanowsky": "Romanowsky", "hemacia-acidofila": "basic protein", "anemia": "functional", "reticulocito-poucos": "about a day",
        "diapedese": "amoeboid", "neutrofilo-nucleo": "young neutrophil", "cromatina-sexual": "drumstick", "eosinofilo-granulos": "crystalloid core",
        "basofilo-aspecto": "rarest", "basofilo-mastocito": "mast cells", "linfocito-pequeno": "red cell", "linfocito-recircula": "return",
        "monocito-maior": "largest", "monocito-nao-terminal": "terminal cells", "plaqueta-estrutura": "marginal bundle", "medula-vermelha-amarela": "stops producing",
        "celulas-terminais": "unable to divide", "blasto-morfologia": "lineage-specific", "nichos": "quiescent", "medula-estroma": "reticular cells",
        "epo": "Kidney", "tpo-regulacao": "bound and removed", "g-csf": "Infection", "fatores-transcricao": "Lineage choice", "b12-folato": "DNA synthesis",
        "diferenciacao-geral": "nucleus shrinks", "perda-nucleo": "more hemoglobin", "desvio-esquerda": "immature forms", "megacariocito-endomitose": "without dividing",
        "proplaquetas": "long processes"}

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

for _c in CARDS:
    if _c["kind"] not in ("autoral", "compartilhado") and _c["key"].startswith("ak"):
        REESCRITA_MOTIVOS.setdefault(_c["key"], {}).setdefault("Extra", _MOT_AK)
        REESCRITA_MOTIVOS[_c["key"]].setdefault("Text", _MOT_AK)
finalizar(CARDS, HERE, BUSCA)
for c in CARDS:
    if c["kind"] == "autoral" and not c.get("busca"):
        c["busca"] = BUSCA + "Para este card: " + c.get("lacuna", "")

VERSO = {}
DUPLICACAO = {}
IMAGENS_VISTAS = {
 "hi04-hematocrito.png": "lâmina 8: tubos de hematócrito antes e depois de centrifugar, com plasma, leucócitos e hemácias rotulados",
 "hi04-soro-plasma.png": "lâmina 16: tubo com anticoagulante (plasma, camada leucocitária, eritrócitos) × sem anticoagulante (soro, coágulo)",
 "hi04-membrana-hemacia.png": "lâmina 29: esquema do citoesqueleto da hemácia com espectrina, anquirina, actina e bandas 3 e 4.1",
 "hi04-maturacao-eritroide.png": "aula de hematopoese, lâmina 52: estágios da maturação eritroide em esquema e foto, com setas de proliferação e maturação",
 "hi04-maturacao-mieloide.png": "aula de hematopoese, lâmina 50: mieloblasto a segmentado nas séries basofílica, neutrofílica e eosinofílica",
 "hi04-sitios.png": "aula de hematopoese, lâmina 7: gráfico dos sítios (saco vitelino, fígado, baço, medula; esterno, vértebras, fêmur)",
 "hi04-nichos.png": "aula de hematopoese, lâmina 14: medula na tíbia com nicho vascular (sinusoide) e osteoblástico",
 "hi04-plaqueta.png": "lâmina 87: esquema da plaqueta com sistema canalicular, grânulos alfa e densos, microtúbulos e granulômero",
 "hi04-medula.png": "lâmina 91: micrografia da medula com adipócitos (espaços claros) entre células hematopoéticas",
 "hi04-neutrofilo-granulos.png": "lâmina 46: eletromicrografia do neutrófilo com grânulos específicos e azurófilos rotulados",
 "hi04-id-linfocito.png": "simulado questão 1: linfócito pequeno entre hemácias, sem rótulo",
 "hi04-id-monocito.png": "lâmina 82: monócito com núcleo em rim entre hemácias, recortado sem o título, o encarte e a marca d'água",
 "hi04-id-basofilo.png": "simulado questão 9: basófilo com grânulos escuros sobre o núcleo, sem rótulo",
}
REVISAO = {}
ESCOPO = {"objetivo": "Sangue como conjuntivo, plasma e soro, esfregaço e corantes, hemácias, os cinco leucócitos e plaquetas; hematopoese: sítios, medula e nichos, fatores (EPO, TPO, G-CSF), maturação eritroide, mieloide e megacariocítica.",
          "centrais": [["sangue", "hematocrito", "soro-plasma", "romanowsky"], ["células", "granulocitos-org", "linfocito-pequeno", "monocito-maior", "basofilo-aspecto"],
                       ["hematopoese", "sitios-org", "nichos", "epo", "eritroide-org", "mieloide-org", "desvio-esquerda"]],
          "exemplos": ["doença pulmonar e EPO", "infecção e desvio à esquerda"], "outras_aulas": ["imunologia (UC03)", "bioquímica da hemácia (UC01 e UC02)", "tecido linfoide"]}
ESCOPO["centrais"].append(["núcleo verde: características e reconhecimento cobrados em prova", *_VERDES])
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
