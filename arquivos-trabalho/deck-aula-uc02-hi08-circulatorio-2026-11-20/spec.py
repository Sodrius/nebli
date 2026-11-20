# Especificação — 08 Sistema circulatório (UC02 P1, Histologia; 45 lâminas em 23 páginas de folheto). Pipeline v20.
# Morfologia: toda estrutura tem IO do Kenhub (módulo Sistemas corporais: vasos e coração) ou figura das lâminas e do simulado;
# a janela C (Anatomia 05 Circulatório e linfático) já tem cards vivos de túnicas, tipos de vaso e linfáticos: entram por associação.
import json as _json, pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, kh, ORG, finalizar, acervo, _call

PIPELINE_VERSAO = 20
REESCRITA_MOTIVOS = {"ak1521503693800": {"Extra": "fotos e créditos do Extra retirados (regra de imagem: largura e crédito); a causa fica, com a bomba muscular da aula"}, "kh-subendotelial-endocardio": {"Imagem Verso": "comentário do Kenhub dizia conjuntivo denso; o Junqueira e a monitoria dizem frouxo (Revisor Mestre)"}, "kh-mioelastica": {"Imagem Verso": "comentário ajustado: o curso conta esta camada na subendotelial, três subdivisões (monitoria questão 5)"}, "ak1470839425004": {"Extra": "gráfico grande do Extra retirado (regra de imagem: largura no celular); a frase do porquê fica igual"}}
_MOT_AK = "formatação tirada de dentro da lacuna ou crédito de figura retirado (regras de forma e de imagem); conteúdo igual"
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc02-hi08-20261120a"
SHORT = "hi08"
LESSON = "2026-uc02-histologia-08-circulatorio"
DECK = "NEBLI::UC02::P1::Histologia::08 Sistema circulatório"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20 (etapas travadas), 20/11/2026"
IMGS = ("hi08-elastica.png", "hi08-muscular.png", "hi08-vasa.png", "hi08-capilar.png", "hi08-purkinje.png", "hi08-tres-vasos.png",
        "hi08-arteria-veia.png", "hi08-arteriola-venula.png", "hi08-fenestrado.png", "hi08-pericito.png", "hi08-epicardio.png")
MEDIA = {n: f"img/{n}" for n in IMGS}
IMG = lambda n: f'<br><br><img src="{n}" style="width:100%;max-width:850px;height:auto">'
FIG = lambda n: f'<img src="{n}" style="width:100%;max-width:850px;height:auto"><br>'
BUSCA = ("Caminhos (20/11/2026): seções de recurso do AnKing (FirstAid Cardiovascular Anatomy *Blood_Vessels e OME Hemodynamics Arteries_and_Veins e Capillaries, por consulta direta às tags); "
         "palavra-chave em AnKing e Referências Externas, inclusive Kenhub (busca/anking.txt); significado em todos os acervos (busca/semantica.jsonl); NEBLI vivo lido no deck UC02 Anatomia 05 (janela C) e na aula 07. "
         "As notas longas do Mescher (Cloze-AnKingMa) foram lidas só como confirmação: cada uma junta vários fatos em várias lacunas, fora da regra de forma. ")
EXCLUIDOS = [
 (1792603707389, "IO 'endotélio da artéria': repete o IO do endotélio, já vivo"), (1792603707400, "IO 'endotélio de veia': repete o IO do endotélio"),
 (1792603707401, "IO 'membrana basal da veia': repete a membrana basal da artéria"), (1792603707402, "IO 'subendotélio de veia': repete o da artéria"),
 (1792603707406, "IO 'nervi vasorum de veia': repete o da artéria"), (1792603707409, "IO 'subendotélio' genérico: repete o da artéria"),
 (1792603707411, "IO 'membrana elástica interna': repete a lâmina elástica interna de artéria"), (1792603707412, "IO 'membrana elástica externa': repete a lâmina elástica externa de artéria"),
 (1792603707417, "IO 'vasa vasorum' genérico: repete os da artéria e da veia"), (1792603707421, "IO 'nervo autonômico' do coração: inervação não dada na aula"),
 (1792603707425, "IO 'lâmina atrial da valva AV': camadas da valva não estão nas fontes da aula"), (1792603707426, "IO 'lâmina fibrosa da valva AV': idem"),
 (1792603707427, "IO 'lâmina esponjosa da valva AV': idem"), (1792603707428, "IO 'lâmina ventricular da valva AV': idem"),
]
FORA_DO_RECORTE = ["Hemodinâmica, receptores adrenérgicos dos vasos e trocas de Starling: fisiologia cardiovascular (UC08).",
                   "Vasculites, aterosclerose e aneurismas: patologia (UC03 e adiante).",
                   "Anatomia do coração, das valvas e dos troncos linfáticos: janela C (Anatomia 05)."]
L = LESSON
_COR = {"V": "verde", "A": "azul", "R": "rosa"}


def K(nid, cod, bloco, alvo, slide, motivo, **kw):
    c = acervo(nid, cod, bloco, alvo, slide, motivo, lesson=L, run_id=RUN_ID, **kw)
    if not c.get("itens"):
        c["itens"] = list(kw.get("itens", []))
    return c


def KH(key, nid, cod, bloco, alvo, slide, motivo, itens, **kw):
    vivas = _call("findNotes", query=f'"tag:NEBLI::source::nid-{nid}" -"tag:NEBLI::retirado::*" -"tag:NEBLI::run::{RUN_ID}"')
    if vivas:
        return sh(vivas[0], _COR[cod[0]], bloco, alvo, slide, motivo + "; a nota já é de outra aula e entra aqui por associação", itens=list(itens))
    return kh("kh-" + key, nid, cod, bloco, alvo, slide, motivo, itens=list(itens), **kw)


def S(nid, cor, bloco, alvo, slide, motivo, itens):
    return sh(nid, cor, bloco, alvo, slide, motivo + "; cópia NEBLI viva de outra aula, entra por associação", itens=list(itens))


def LAC(t):
    return (f'busquei {t} por palavra-chave no AnKing e nas Referências Externas, inclusive Kenhub (busca/anking.txt), por significado (busca/semantica.jsonl) '
            'e li o deck vivo UC02 Anatomia 05: nenhum card curto diz a relação deste item')


TUN = ["L3", "F15p8", "F16p3", "F18p10", "F27p2", "F19p184", "F39p222"]
CARDS = [
 # ───────── B1 · sistema, túnicas, endotélio ─────────
 S(1794831489544, "azul", "B1", "sequência dos vasos", 1, "A-aula: artéria, arteríola, capilar, vênula, veia (Anatomia 05)", ["L1", "F19p181", "F19p183", "F39p220"]),
 S(1794849530804, "azul", "B1", "circuito fechado", 1, "A-aula: sistema fechado (Anatomia 05)", ["L1", "F19p182"]),
 K(1470839343366, "A-aula", "B1", "artérias sob alta pressão", 2, "a curva de pressão da lâmina 4", itens=["L2"]),
 K(1470839393888, "A-aula", "B1", "veias sob baixa pressão", 2, "a curva de pressão da lâmina 4", itens=["L2"]),
 S(1794831489795, "verde", "B1", "três túnicas", 3, "V-pilar: íntima, média e adventícia (Anatomia 05)", TUN),
 KH("intima-arteria", 1792603707394, "V-pilar", "B1", "túnica íntima", 3, "IO do Kenhub", TUN),
 KH("media-arteria", 1792603707395, "V-pilar", "B1", "túnica média", 3, "IO do Kenhub", TUN),
 KH("adventicia-arteria", 1792603707396, "V-pilar", "B1", "túnica adventícia", 3, "IO do Kenhub", TUN),
 KH("membrana-basal", 1792603707390, "R-detalhe", "B1", "membrana basal do endotélio", 3, "IO do Kenhub", ["L3"]),
 KH("subendotelio", 1792603707391, "A-aula", "B1", "camada subendotelial", 3, "IO do Kenhub", ["L3", "F19p184"]),
 KH("lei", 1792603707392, "V-pilar", "B1", "lâmina elástica interna", 3, "IO do Kenhub", ["L3", "F39p222", "F16p12"]),
 KH("lee", 1792603707393, "A-aula", "B1", "lâmina elástica externa", 3, "IO do Kenhub", ["L3", "F16p12"]),
 KH("nervi-vasorum", 1792603707397, "R-detalhe", "B1", "nervos da adventícia", 3, "IO do Kenhub", ["L3"]),
 KH("endotelio", 1792603707408, "V-pilar", "B1", "endotélio", 4, "IO do Kenhub", ["L4", "F15p8", "F16p3"]),
 au("lei-fenestras", "The internal elastic lamina, the outermost part of the intima, has openings, the <b>fenestrae</b>, that let {{c1::nutrients diffuse}} to the cells deeper in the wall",
    "A-aula", "B1", "lâmina elástica interna fenestrada", 3, "lâminas 3 e 6 e Junqueira",
    extra="In sections it looks wavy because the artery contracts at death.",
    itens=["L3", "F39p222", "L6"], lacuna=LAC('"internal elastic lamina fenestrae diffusion"')),
 au("adventicia-colageno", "The adventitia is mostly {{c1::type I}} collagen with elastic fibers, and it blends into the <b>connective tissue</b> of the organ the vessel crosses",
    "R-detalhe", "B1", "composição da adventícia", 3, "Junqueira",
    extra="The basal lamina has type IV collagen and the media reticular fibers, type III.",
    itens=["F39p222", "F19p184"], lacuna=LAC('"adventitia type I collagen continuous with organ"')),
 au("endotelio-juncoes", "Endothelial cells, polygonal and aligned with the <b>blood flow</b>, are sealed to their neighbors by {{c1::occluding}} junctions, whose tightness varies with the vessel",
    "V-pilar", "B1", "zônulas de oclusão do endotélio", 4, "lâmina 4, Junqueira e P4",
    extra="That is why each vessel type lets a different amount of fluid and protein through.",
    itens=["L4", "F39p228", "F15p2"], lacuna=LAC('"endothelial cells occluding junctions permeability"')),
 au("endotelio-trombo", "An intact endothelium keeps platelets away from the <b>subendothelial</b> connective tissue, so when it is injured, as in atherosclerosis, a {{c1::thrombus}} forms",
    "A-aula", "B1", "endotélio antitrombogênico", 4, "Junqueira",
    extra="Pieces of the thrombus can break off and block distant vessels, an embolism.",
    itens=["F39p221"], lacuna=LAC('"endothelium antithrombogenic platelets subendothelial thrombus"')),
 au("endotelio-eca", "Angiotensin I is <b>converted</b> into angiotensin II on the surface of {{c1::endothelial}} cells, which also release nitric oxide and endothelins",
    "R-detalhe", "B1", "funções do endotélio", 4, "Junqueira",
    extra="They also inactivate bradykinin and serotonin and split lipoproteins with surface lipases.",
    itens=["F39p221", "F39p220"], lacuna=LAC('"endothelium converts angiotensin I to II nitric oxide"')),
 S(1794849534204, "verde", "B1", "endotélio na imagem", 4, "V-pilar: IO do endotélio (Anatomia 05)", ["L4"]),

 # ───────── B2 · artérias ─────────
 S(1794831490866, "verde", "B2", "três tipos de artéria", 4, "V-pilar: elásticas, musculares e arteríolas pela função (Anatomia 05)", ["L4b", "F19p185", "F27p3"]),
 K(1470839340859, "A-aula", "B2", "artéria tem elastina e músculo", 4, "lâminas 5 a 16", itens=["L4b"]),
 au("vasa-vasorum", "Large vessels carry their own small vessels in the adventitia, the <b>vasa vasorum</b>, because their walls are too {{c1::thick}} to be fed by diffusion from the lumen",
    "V-pilar", "B2", "vasa vasorum", 5, "lâmina 5, Junqueira, monitoria e P4",
    extra="The intima and inner media of arteries still get their oxygen from the lumen.",
    itens=["L5", "F39p222", "F21p1", "F15p1"], lacuna=LAC('"vasa vasorum thick wall diffusion"')),
 KH("vasa-arteria", 1792603707398, "V-pilar", "B2", "vasa vasorum da artéria", 5, "IO do Kenhub", ["L5", "F15p1"]),
 au("vasa-imagem", FIG("hi08-vasa.png") + "The arrow points to small vessels in the <b>adventitia</b> of a large vessel, which supply its wall, the {{c1::vasa vasorum}}",
    "A-aula", "B2", "vasa vasorum na imagem", 5, "simulado, questões 8 e 11",
    extra="They branch in the adventitia and the outer media.",
    itens=["F1p4", "F1p6", "L5"], lacuna=LAC('"vasa vasorum image adventitia"')),
 au("elastica-funcao", "During systole the elastic laminae of large arteries <b>stretch</b>, and in diastole they {{c1::recoil}} and keep the pressure up, so blood flow becomes more uniform",
    "V-pilar", "B2", "função das artérias elásticas", 6, "lâmina 6, Junqueira e Liao",
    extra="That is why pressure varies less and less with distance from the heart.",
    itens=["L6", "F39p224", "F39p223", "F19p185"], lacuna=LAC('"elastic arteries stabilize flow systole diastole"')),
 au("elastica-laminas", "The <b>tunica media</b> of the {{c1::aorta}}, the artery leaving the left ventricle, is a stack of fenestrated elastic laminae, with smooth muscle cells between them",
    "R-detalhe", "B2", "lâminas da aorta", 6, "lâmina 6, Junqueira e resumo",
    extra="About 40 at birth and 70 in the adult by Junqueira, 30 to 60 by the course summary, and their elastin makes the vessel yellowish.",
    itens=["L6", "F39p224", "F27p3"], lacuna=LAC('"aorta elastic laminae number media"')),
 S(1794849537501, "azul", "B2", "lamelas elásticas na imagem", 6, "A-aula: IO das lamelas elásticas (Anatomia 05)", ["L6", "F18p10"]),
 KH("art-elastica", 1792603707415, "V-pilar", "B2", "artéria elástica", 6, "IO do Kenhub", ["L6", "F18p10", "F1p1", "F1p10"]),
 au("elastica-imagem", FIG("hi08-elastica.png") + "This vessel's media is filled with <b>dark, wavy concentric laminae</b>, so the artery type is {{c1::elastic}}",
    "V-pilar", "B2", "artéria elástica na imagem", 6, "simulado, questões 1, 10 e 19, e P4",
    extra="The stain is for elastin, and examples are the aorta and the common carotid.",
    itens=["F1p1", "F1p5", "F1p10", "F15p1", "F16p14", "L8"], lacuna=LAC('"elastic artery image elastin stain"')),
 au("muscular-media", "Muscular arteries have a prominent wavy internal elastic lamina and a media made almost only of <b>smooth muscle</b>, so they {{c1::control}} the flow to each organ",
    "V-pilar", "B2", "artéria muscular", 7, "lâminas 7 e 8, Junqueira, monitoria e P4",
    extra="Examples are the radial, tibial, axillary and splenic arteries.",
    itens=["L7", "L4b", "F39p225", "F21p1", "F27p3", "F19p185"], lacuna=LAC('"muscular artery smooth muscle controls flow internal elastic lamina"')),
 au("muscular-lee", "In the <b>larger muscular arteries</b>, the border between the media and the adventitia is marked by the {{c1::external elastic lamina}}",
    "A-aula", "B2", "lâmina elástica externa", 7, "Junqueira e P4",
    extra="Arterioles have neither the external lamina nor, the smallest ones, the internal one.",
    itens=["F39p226", "F16p12"], lacuna=LAC('"external elastic lamina larger muscular arteries"')),
 KH("art-muscular", 1792603707414, "V-pilar", "B2", "artéria muscular", 7, "IO do Kenhub", ["L7", "F18p10"]),
 au("muscular-imagem", FIG("hi08-muscular.png") + "This artery has a media of <b>smooth muscle</b> and a thick, wavy internal elastic lamina just under the endothelium, so it is a {{c1::muscular}} artery",
    "V-pilar", "B2", "artéria muscular na imagem", 7, "simulado, questões 2, 5 e 7",
    extra="The lamina looks wavy because the artery contracts at death.",
    itens=["F1p1", "F1p3", "F1p4", "L7", "L8", "F15p1", "F16p14"], lacuna=LAC('"muscular artery image"')),
 au("weigert", "In hematoxylin and eosin the elastic laminae are pale, so to show them the artery is stained by the method of {{c1::Weigert}}, which dyes <b>elastin</b> dark",
    "A-aula", "B2", "coloração de elastina", 8, "lâmina 8 e P4",
    extra="In that stain the internal and external laminae of a muscular artery appear black.",
    itens=["L8", "F16p12"], lacuna=LAC('"Weigert elastic stain artery"')),
 au("arteriola", "An arteriole, under 0.5 mm, has a wall about as thick as its {{c1::lumen}} is wide, with only a few layers of smooth muscle and almost no <b>adventitia</b>",
    "V-pilar", "B2", "arteríola", 9, "lâmina 9, Junqueira, resumo e monitoria",
    extra="Its muscle tone sets how much blood reaches each capillary bed.",
    itens=["L9", "F39p226", "F27p3", "F21p2"], lacuna=LAC('"arteriole wall thickness lumen few muscle layers"')),
 K(1470849965601, "V-pilar", "B2", "arteríola: maior queda de pressão", 9, "lâminas 4 e 9 e monitoria (determinantes da resistência)", itens=["L9", "L2", "F21p2"]),
 S(1794831491120, "verde", "B2", "arteríola: maior resistência", 9, "V-pilar: maior resistência (Anatomia 05)", ["L9", "F21p2"]),
 au("pequena-arteria", "A <b>small artery</b> differs from an arteriole by a better developed {{c1::tunica media}} and a wider lumen",
    "A-aula", "B2", "pequenas artérias", 9, "lâmina 9 (pequenas artérias)",
    extra="Below about 0.5 mm the vessel becomes an arteriole, with only a few muscle layers.",
    itens=["L9"], lacuna=LAC('"small artery arteriole media lumen"')),
 au("seio-carotideo", "A dilation of the internal carotid with a thinner media and many nerve endings, which senses <b>blood pressure</b>, is the {{c1::carotid sinus}}",
    "R-detalhe", "B2", "seio carotídeo", 9, "Junqueira",
    extra="Its signals reach the brain, which adjusts vessel tone to keep pressure normal.",
    itens=["F39p225"], lacuna=LAC('"carotid sinus baroreceptor thin media"')),
 KH("arteriola", 1792603707418, "V-pilar", "B2", "arteríola", 9, "IO do Kenhub", ["L9", "F18p10"]),
 S(1794831494390, "azul", "B2", "metarteríola", 10, "A-aula: metarteríola entre arteríola e capilar (Anatomia 05)", ["L10", "F39p231", "F19p186"]),
 S(1794831494646, "azul", "B2", "esfíncter pré-capilar", 10, "A-aula: esfíncteres pré-capilares (Anatomia 05)", ["L10", "F19p186"]),
 S(1794831494080, "azul", "B2", "comunicações arteriovenosas", 10, "A-aula: anastomose, glomérulo e sistema porta (Anatomia 05)", ["L10", "F39p226", "F21p3"]),
 au("porta", ORG("<b>Portal systems</b>, two capillary beds in series:<br><br>With a vein between the beds: {{c1::liver}} and pituitary<br>With an arteriole between the beds: {{c1::renal glomerulus}}"),
    "A-aula", "B2", "sistemas porta", 10, "lâmina 10, Junqueira e monitoria (questões 12 e 19)", organizador=True,
    extra="So the blood is processed twice before going back to the heart.",
    itens=["L10", "F21p3"], lacuna=LAC('"portal system venous arterial two capillary beds"')),

 # ───────── B3 · capilares ─────────
 K(1470839391407, "V-pilar", "B3", "parede do capilar", 11, "lâmina 11", itens=["L11", "F39p228"]),
 K(1470839385654, "A-aula", "B3", "maior área total", 11, "Junqueira: diâmetro total 800 vezes o da aorta", itens=["L11", "F39p232"]),
 K(1470839425004, "A-aula", "B3", "menor velocidade", 11, "Junqueira: 0,3 mm/s nos capilares", itens=["L11", "F39p232"], fields_override={"Extra": "Because capillaries have the <u>largest</u> total cross-sectional area"}),
 S(1794831493073, "azul", "B3", "capilar troca", 11, "A-aula: local de troca (AnKing via Anatomia 05)", ["L11"]),
 au("capilar-troca", "Capillaries are the site of <b>exchange</b> because blood flows {{c1::slowest}} there, across a wall of a single endothelial layer",
    "V-pilar", "B3", "por que o capilar troca", 11, "lâmina 11 e Junqueira",
    extra="Their combined diameter is about 800 times that of the aorta.",
    itens=["L11", "F39p232"], lacuna=LAC('"capillary slow flow thin wall exchange"')),
 au("pericito", FIG("hi08-pericito.png") + "The nucleus marked with a question mark lies outside the endothelial cell, inside its <b>basal lamina</b>, and belongs to a {{c1::pericyte}}",
    "V-pilar", "B3", "pericito", 11, "lâmina 11, Junqueira, resumo e monitoria",
    extra="Pericytes contain actin and myosin, so they contract, and after injury they form new vessels and connective tissue cells.",
    itens=["L11", "F39p229", "F39p230", "F27p4", "F21p2"], lacuna=LAC('"pericyte basal lamina contractile repair"')),
 au("capilar-imagem", FIG("hi08-capilar.png") + "The vessel in the dashed circle, a single <b>endothelial ring</b> around one red blood cell, is a {{c1::capillary}}",
    "A-aula", "B3", "capilar na imagem", 11, "simulado, questões 6, 16, 21 e 23",
    extra="Its diameter, 7 to 9 µm, fits about one red cell.",
    itens=["F1p3", "F1p8", "F1p11", "F1p12", "F15p12", "F16p9"], lacuna=LAC('"capillary image red cell"')),
 KH("capilar", 1792603707260, "A-aula", "B3", "capilar", 11, "IO do Kenhub", ["L11"]),
 au("capilar-bhe", "In the nervous system, continuous capillaries sealed by occluding junctions and with very few <b>vesicles</b> form the {{c1::blood-brain}} barrier",
    "A-aula", "B3", "capilar contínuo do SNC", 12, "monitoria (questão 11) e Junqueira",
    extra="That is why many drugs and toxins do not reach the brain.",
    itens=["F21p3", "F39p230"], lacuna=LAC('"continuous capillary nervous system blood-brain barrier"')),
 au("tres-tunicas-excecao", "Only {{c1::capillaries}} and the venules that follow them lack the three tunics, since their wall is just endothelium on its <b>basal lamina</b>",
    "A-aula", "B3", "exceções às três túnicas", 11, "Junqueira e monitoria (questão 17)",
    extra="All other vessels have intima, media and adventitia in different proportions.",
    itens=["F39p220", "F21p4"], lacuna=LAC('"capillaries postcapillary venules no three tunics"')),
 S(1794831492818, "verde", "B3", "três tipos de capilar", 12, "V-pilar: contínuo, fenestrado e sinusoide (Anatomia 05)", ["L12", "L13", "L14", "F21p3", "F27p4", "F19p186"]),
 au("continuo", "Continuous capillaries, in muscle, connective and nervous tissue, have no pores, so molecules cross by {{c1::pinocytic vesicles}} or between cells joined by <b>occluding junctions</b>",
    "V-pilar", "B3", "capilar contínuo", 12, "lâmina 12, Junqueira e P4",
    extra="Their basal lamina is continuous too.",
    itens=["L12", "F39p230", "F16p1", "F15p2"], lacuna=LAC('"continuous capillary pinocytic vesicles occluding junctions"')),
 au("fenestrado", FIG("hi08-fenestrado.png") + "The arrows point to pores in a thin endothelium, each closed by a diaphragm thinner than a membrane, over a <b>continuous</b> basal lamina: a {{c1::fenestrated}} capillary",
    "V-pilar", "B3", "capilar fenestrado", 13, "lâmina 13, Junqueira e monitoria",
    extra="Found in kidney, intestine and endocrine glands, where exchange is fast.",
    itens=["L13", "F39p230", "F21p3"], lacuna=LAC('"fenestrated capillary diaphragm kidney intestine endocrine"')),
 au("glomerular", "The renal <b>glomerulus</b> has fenestrated capillaries without diaphragms, so only a thick, continuous {{c1::basal lamina}} separates blood from the tissue",
    "R-detalhe", "B3", "capilar glomerular", 13, "Junqueira",
    extra="That is the filtration barrier of the kidney.",
    itens=["F39p230"], lacuna=LAC('"glomerular capillary no diaphragm basal lamina"')),
 au("sinusoide", "Sinusoidal capillaries, in liver and <b>blood-forming</b> organs, have wide gaps between endothelial cells and a {{c1::discontinuous}} basal lamina, so even cells can cross",
    "V-pilar", "B3", "capilar sinusoide", 14, "lâmina 14, Junqueira e P4",
    extra="Their wide, tortuous path also slows the blood, and macrophages sit between the endothelial cells.",
    itens=["L14", "F39p230", "F39p231", "F15p2"], lacuna=LAC('"sinusoid discontinuous basal lamina liver bone marrow"')),
 KH("sinusoide", 1792603707386, "A-aula", "B3", "capilar sinusoide", 14, "IO do Kenhub", ["L14"]),

 # ───────── B4 · veias, vênulas, artéria × veia ─────────
 S(1794831495148, "azul", "B4", "tipos de veia", 15, "A-aula: vênulas, veias médias e grandes (Anatomia 05)", ["L15", "F19p187"]),
 S(1791780354380, "azul", "B4", "local da diapedese", 15, "A-aula: extravasamento de leucócitos nas vênulas pós-capilares (AnKing via UC03)", ["L15", "F21p2"]),
 au("venula-pos", "Postcapillary venules have the {{c1::loosest}} endothelial junctions of the vascular system, so plasma and leukocytes leave the blood there during <b>inflammation</b>",
    "V-pilar", "B4", "vênula pós-capilar", 15, "lâmina 15, Junqueira e monitoria (diapedese)",
    extra="Their wall is only endothelium with pericytes.",
    itens=["L15", "F39p230", "F39p232", "F21p2", "F27p5"], lacuna=LAC('"postcapillary venule leaky junctions inflammation diapedesis"')),
 au("veia-parede", "<b>Veins</b>, because of their low pressure, have no {{c1::elastic laminae}} and only a thin media",
    "V-pilar", "B4", "parede da veia", 15, "lâmina 15, Liao, monitoria e P4",
    extra="Their adventitia is the thickest tunic, rich in collagen, and the lumen is wide for a thin wall.",
    itens=["L15", "F19p187", "F21p4", "F15p1", "F27p5", "F27p7"], lacuna=LAC('"vein thin media thick adventitia low pressure"')),
 au("tunica-espessa", ORG("<b>Thickest tunic</b> of the wall:<br><br>Artery: the {{c1::media}}, smooth muscle that withstands high pressure<br>Vein: the {{c1::adventitia}}, collagen, since low pressure needs no strong muscle"),
    "V-pilar", "B4", "túnica mais espessa", 16, "resumo, monitoria (questões 2, 8 e 15), Junqueira e P4", organizador=True,
    extra="That is the first thing to look at to tell artery from vein on a slide.",
    itens=["F27p7", "F21p2", "F21p4", "F15p1", "L16", "F39p233"], lacuna=LAC('"thickest tunic artery media vein adventitia"')),
 au("veia-grande", "In large veins near the heart, the thick adventitia carries {{c1::longitudinal}} bundles of <b>smooth muscle</b>, while the media stays thin",
    "A-aula", "B4", "veia de grande calibre", 15, "monitoria (questões 8 e 15), Junqueira e laminário",
    extra="They help push blood back to the heart against gravity.",
    itens=["F21p4", "F39p233", "F18p10"], lacuna=LAC('"large vein adventitia longitudinal smooth muscle"')),
 K(1470850165637, "A-aula", "B4", "veias: maior capacitância", 15, "parede fina e luz ampla (lâmina 15)", itens=["L15"]),
 S(1794831496468, "azul", "B4", "veias guardam o sangue", 15, "A-aula: 64% do sangue nas veias (Anatomia 05)", ["L15"]),
 KH("veia-media", 1792603707413, "V-pilar", "B4", "veia de médio calibre", 15, "IO do Kenhub", ["L15", "F18p10"]),
 KH("intima-veia", 1792603707403, "A-aula", "B4", "íntima da veia", 15, "IO do Kenhub", ["L15"]),
 KH("media-veia", 1792603707404, "A-aula", "B4", "média da veia", 15, "IO do Kenhub", ["L15"]),
 KH("adventicia-veia", 1792603707405, "V-pilar", "B4", "adventícia da veia", 15, "IO do Kenhub", ["L15", "F15p1"]),
 KH("vasa-veia", 1792603707407, "A-aula", "B4", "vasa vasorum da veia", 16, "IO do Kenhub", ["L16"]),
 au("vasa-veias", "The vasa vasorum are more <b>numerous in veins</b> than in arteries, because venous blood in the lumen carries little {{c1::oxygen}} for the wall",
    "A-aula", "B4", "vasa vasorum nas veias", 16, "lâmina 16 e Junqueira",
    extra="Arterial blood in the lumen still feeds the inner wall of arteries, so their vasa vasorum reach less deep.",
    itens=["L16", "F39p222"], lacuna=LAC('"vasa vasorum more frequent in veins"')),
 au("arteria-veia", FIG("hi08-arteria-veia.png") + "Vessel 1 has the <b>thicker muscular wall</b> and a round lumen, and vessel 2 a thinner wall for the size of its lumen, so vessel 1 is the {{c1::artery}}",
    "V-pilar", "B4", "artéria × veia na imagem", 17, "lâminas 16 e 17, simulado e P4",
    extra="Vessel 2 is the vein, whose wall is much thinner than the artery's.",
    itens=["L17", "L16", "F21p5", "F21p6", "F1p6", "F1p7", "F1p8", "F1p9", "F15p12", "F16p9"], lacuna=LAC('"artery vein image thick wall round lumen"')),
 au("arteriola-venula", FIG("hi08-arteriola-venula.png") + ORG("<b>Small vessels</b> by number:<br><br>Vessel 1, a thick ring of muscle around a narrow lumen: {{c1::arteriole}}<br>Vessel 2, a thin wall around a wider lumen: {{c1::venule}}"),
    "V-pilar", "B4", "arteríola × vênula na imagem", 18, "lâmina 18 e simulado",
    extra="The arteriole wall is about as thick as its lumen is wide.",
    itens=["L18", "F1p2", "F1p5", "F1p7", "F1p9", "F1p10", "F1p11"], organizador=True, lacuna=LAC('"arteriole venule image"')),
 KH("venula", 1792603707416, "A-aula", "B4", "vênula", 18, "IO do Kenhub", ["L18", "F18p10"]),
 au("valvula", "Venous valves are half-moon folds of the tunica {{c1::intima}} that project into the lumen and keep blood from <b>flowing back</b>",
    "V-pilar", "B4", "válvulas venosas", 18, "lâmina 18 e P4",
    extra="They are covered by endothelium on both faces.",
    itens=["L18", "F15p3", "F16p5", "F21p4"], lacuna=LAC('"venous valve fold of intima"')),
 KH("valvula", 1792603707399, "V-pilar", "B4", "válvula da veia", 18, "IO do Kenhub", ["L18"]),
 S(1794831495646, "azul", "B4", "bomba muscular", 19, "A-aula: músculos comprimem as veias e as válvulas impedem o refluxo (Anatomia 05)", ["L19"]),

 # ───────── B5 · linfáticos ─────────
 S(1794831632721, "azul", "B5", "funções do sistema linfático", 19, "A-aula: drena o líquido intersticial (Anatomia 05)", ["L19b", "F39p235"]),
 S(1794849571626, "azul", "B5", "onde não há linfáticos", 19, "A-aula: SNC, medula óssea e outros (Anatomia 05)", ["L19b", "F39p235"]),
 S(1794831632972, "verde", "B5", "sequência linfática", 20, "V-pilar: capilar, vaso, linfonodo, tronco e ducto (Anatomia 05; P4)", ["L20", "F15p15"]),
 S(1794849575580, "azul", "B5", "ducto torácico", 20, "A-aula: desemboca no ângulo venoso esquerdo (Anatomia 05)", ["L20", "F39p235"]),
 S(1791141193164, "azul", "B5", "linfa devolve o filtrado", 20, "A-aula: o excesso filtrado volta pela linfa (UC01)", ["L19b"]),
 au("linfatico-capilar", "Lymphatic capillaries begin as blind tubes of endothelium with an incomplete basal lamina and no {{c1::occluding}} junctions, so <b>interstitial fluid</b> enters freely",
    "V-pilar", "B5", "capilar linfático", 21, "lâmina 21, Junqueira e P4",
    extra="Overlapping endothelial edges act as small valves that let fluid in but not out.",
    itens=["L21", "F39p235", "F15p3", "F16p5"], lacuna=LAC('"lymphatic capillary no occluding junctions blind basal lamina incomplete"')),
 au("linfatico-ancoragem", "When the tissue swells, anchoring <b>filaments</b> tied to the connective tissue pull the lymphatic capillary {{c1::open}}, so more interstitial fluid enters",
    "A-aula", "B5", "filamentos de ancoragem", 21, "Junqueira",
    extra="They also keep the thin wall from collapsing.",
    itens=["F39p235"], lacuna=LAC('"anchoring filaments lymphatic capillary open"')),
 au("linfatico-vaso", "<b>Lymphatic vessels</b> resemble veins, but their {{c1::tunics}} are not clearly separated and they have many more valves",
    "V-pilar", "B5", "vaso linfático", 21, "lâmina 21, Junqueira, resumo e P4",
    extra="Their wall is thinner than a vein's, and between valves they look beaded.",
    itens=["L21", "F39p235", "F27p8", "F15p3", "F16p5"], lacuna=LAC('"lymphatic vessel valves no distinct tunics"')),
 S(1794831633571, "azul", "B5", "válvulas dos coletores", 21, "A-aula: válvulas numerosas (Anatomia 05)", ["L21"]),
 KH("linfatico", 1792624062515, "V-pilar", "B5", "vaso linfático", 21, "IO do Kenhub", ["L21", "L22", "F15p7", "F16p4"]),
 K(1521503693800, "R-detalhe", "B5", "varizes", 21, "lâmina 21 (varizes): válvulas incompetentes", itens=["L21"], fields_override={"Extra": "Due to chronically increased <b>intraluminal pressure</b> or loss of strength of the vessel wall, so blood flows back and pools<br>Standing still for long periods favors them, since the muscle pump is idle"}),
 au("tres-vasos", FIG("hi08-tres-vasos.png") + ORG("<b>Small vessels</b> in loose connective tissue:<br><br>Blue arrow, thick wall and small round lumen: {{c1::arteriole}}<br>Red arrow, thin wall and wide lumen: {{c1::venule}}<br>Green arrow, thinnest wall and no blood cells: {{c1::lymphatic}} vessel"),
    "V-pilar", "B5", "arteríola, vênula e linfático", 22, "lâmina 22, simulado questão 25 e P4", organizador=True,
    extra="Lymphatics have a wide, irregular lumen with lymph instead of red cells.",
    itens=["F1p13", "L20", "L22", "F15p7", "F16p4"], lacuna=LAC('"arteriole venule lymphatic image"')),

 # ───────── B6 · coração (monitoria, laminário e Junqueira) ─────────
 S(1794831501020, "verde", "B6", "camadas do coração", 23, "V-pilar: endocárdio, miocárdio e epicárdio (Anatomia 05)", ["F21p2", "F18p10", "F19p188", "F27p6", "F39p233"]),
 KH("endocardio", 1792603707420, "V-pilar", "B6", "endocárdio", 23, "IO do Kenhub", ["F18p10", "F21p2"]),
 KH("endotelio-endocardio", 1792603707423, "A-aula", "B6", "endotélio do endocárdio", 23, "IO do Kenhub", ["F39p233"]),
 KH("subendotelial-endocardio", 1792603707430, "A-aula", "B6", "camada subendotelial do endocárdio", 23, "IO do Kenhub", ["F39p233"], fields_override={"Imagem Verso": '<img src="khref-3674ec13f45b178ddbaf-back.jpg"><div class="kh-com" style="margin-top:10px">Thin <b>loose connective tissue</b> with elastic fibers and some smooth muscle</div>'}),
 KH("mioelastica", 1792603707424, "R-detalhe", "B6", "camada mioelástica", 23, "IO do Kenhub", ["F39p233"], fields_override={"Imagem Verso": '<img src="khref-163b777e43dc21eebd50-back.jpg"><div class="kh-com" style="margin-top:10px">Smooth muscle and elastic fibers under the endothelium; the course counts it as part of the <b>subendothelial layer</b>, so the endocardium has three layers</div>'}),
 KH("subendocardica", 1792603707429, "V-pilar", "B6", "camada subendocárdica", 23, "IO do Kenhub", ["F21p2", "F39p233"]),
 KH("miocardio", 1792603707419, "V-pilar", "B6", "miocárdio", 23, "IO do Kenhub (músculo cardíaco)", ["F18p10", "F21p2"]),
 KH("anel-fibroso", 1792603707422, "A-aula", "B6", "anel fibroso", 23, "IO do Kenhub", ["F21p2", "F39p233"]),
 au("subendocardica-purkinje", "The deepest layer of the endocardium, the <b>subendocardial</b> layer, carries veins, nerves and the {{c1::Purkinje}} fibers of the conduction system",
    "V-pilar", "B6", "camada subendocárdica", 23, "monitoria e Junqueira",
    extra="Above it lie the endothelium and a thin subendothelial layer with some smooth muscle.",
    itens=["F21p2", "F39p233", "F27p6"], lacuna=LAC('"subendocardial layer Purkinje fibers"')),
 au("purkinje-imagem", FIG("hi08-purkinje.png") + "The arrow points to large, pale fibers with few <b>peripheral myofibrils</b> just under the endocardium, the {{c1::Purkinje}} fibers",
    "A-aula", "B6", "fibras de Purkinje na imagem", 23, "simulado questão 24 e Junqueira",
    extra="They are pale because they are rich in glycogen, which washes out in preparation.",
    itens=["F1p12", "F39p234"], lacuna=LAC('"Purkinje fibers image"')),
 S(1795144211295, "azul", "B6", "Purkinje no Kenhub", 23, "A-aula: IO das fibras de Purkinje (aula 07)", ["F39p234"]),
 au("esqueleto-isolante", "Because the <b>cardiac skeleton</b> electrically insulates the atria from the ventricles, the impulse can only cross through the {{c1::atrioventricular bundle}}",
    "V-pilar", "B6", "esqueleto fibroso", 23, "monitoria e Junqueira",
    extra="So the ventricles contract after the atria, and the skeleton also anchors the valves.",
    itens=["F21p2", "F39p233"], lacuna=LAC('"cardiac skeleton electrical insulator"')),
 S(1794849549552, "azul", "B6", "pericárdio fibroso", 23, "A-aula: camada externa resistente do pericárdio (Anatomia 05; monitoria questão 4)", ["F21p2"]),
 S(1794831631896, "azul", "B6", "esqueleto fibroso fixa as valvas", 23, "A-aula: conjuntivo denso que fixa as valvas (Anatomia 05)", ["F21p2"]),
 au("valva-endotelio", "Heart valves are a core of dense connective tissue covered on both faces by {{c1::endothelium}}, with their bases attached to the <b>fibrous rings</b>",
    "A-aula", "B6", "valvas cardíacas", 23, "Junqueira e monitoria",
    extra="Valves are folds of the endocardium, so they are lined by endothelium, and they have no blood vessels.",
    itens=["F39p233", "F21p2"], lacuna=LAC('"heart valve dense connective core endothelium both sides"')),
 au("epicardio", FIG("hi08-epicardio.png") + ORG("<b>Heart wall</b> by colored box:<br><br>Green, flat cells on the surface: {{c1::mesothelium}}<br>Red, connective tissue and fat under it: {{c1::epicardium}}<br>Yellow, cardiac muscle: {{c1::myocardium}}"),
    "V-pilar", "B6", "epicárdio", 23, "Junqueira, monitoria e Liao",
    extra="Between it and the parietal layer a little fluid lets the heart move.",
    itens=["F39p233", "F21p2", "F21p4", "F19p188", "F18p10"], organizador=True, lacuna=LAC('"epicardium mesothelium visceral pericardium"')),
 au("nodo-sinoatrial", "Cells of the <b>sinoatrial node</b>, the pacemaker, are smaller than atrial muscle cells, {{c1::spindle-shaped}} and poor in myofibrils",
    "R-detalhe", "B6", "nodo sinoatrial", 23, "Junqueira",
    extra="From there the impulse reaches the atrioventricular node, the bundle of His and the Purkinje fibers.",
    itens=["F39p234"], lacuna=LAC('"sinoatrial node pacemaker cells"')),
]

BOLD = {}

for _c in CARDS:
    if _c["kind"] == "compartilhado":
        REESCRITA_MOTIVOS.setdefault(_c["key"], {}).update({
            "Text": "cópia NEBLI viva associada: o texto já foi reescrito na aula de origem; esta corrida não altera o campo",
            "Extra": "cópia NEBLI viva associada: o verso já foi reescrito na aula de origem; esta corrida não altera o campo"})

_OVP = HERE / "revisao-aplicada.json"
_OV = _json.loads(_OVP.read_text(encoding="utf-8")) if _OVP.exists() else {}
for c in CARDS:
    if c["kind"] == "autoral" and c["key"] in _OV:
        _f, _v = _OV[c["key"]]
        if _f:
            c["text"] = _f
        if _v:
            c["extra"] = _v

_VERDES = []
for _c in CARDS:
    if _c.get("cod", "").startswith("V-p"):
        _VERDES.append(_c["key"])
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
DUPLICACAO = {
 "sinusoide": "ganho: o organizador vivo da Anatomia 05 só nomeia os três tipos; este explica por que células atravessam o sinusoide",
 "linfatico-capilar": "ganho: o card vivo da Anatomia 05 cobra o fundo cego; este cobra a falta de junções de oclusão (P4) e por que o líquido entra",
 "purkinje-imagem": "ganho: o card da aula 07 explica a célula de Purkinje em texto; este a reconhece na imagem do simulado",
 "subendocardica-purkinje": "ganho: este cobra a camada onde ficam as fibras (monitoria); o da aula 07 cobra a célula",
 "linfatico-vaso": "ganho: o card vivo dos coletores cobra as válvulas; este cobra as túnicas indistintas",
 "continuo": "ganho: o card do endotélio cobra a junção em geral; este cobra como o capilar contínuo troca (P4)",
 "tres-tunicas-excecao": "ganho: o AnKing cobra o capilar por definição; este cobra a exceção ao padrão das três túnicas (Junqueira e monitoria)",
 "epicardio": "ganho: o organizador vivo da Anatomia 05 nomeia as camadas; este as reconhece na imagem da monitoria",
 "ak1470839385654": "ganho: o card da parede cobra o que é o capilar; este cobra a maior área total",
 "ak1470839425004": "ganho: este cobra a menor velocidade, consequência da maior área",
 "arteria-veia": "ganho: o AnKing cobra a artéria por definição; este a reconhece na imagem",
}
DUPLICACAO = {k: v for k, v in DUPLICACAO.items() if v and k.strip() == k}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {
 "hi08-elastica.png": "simulado questão 1: artéria elástica corada para elastina, lâminas escuras e onduladas enchendo a média; sem rótulo",
 "hi08-muscular.png": "lâmina 14: artéria muscular com lâmina elástica interna ondulada, média e adventícia rotuladas, recortada sem o título",
 "hi08-epicardio.png": "monitoria questão 20: parede do coração com caixas verde (mesotélio), vermelha (epicárdio) e amarela (miocárdio)",
 "hi08-vasa.png": "simulado questão 8: parede de vaso grande com seta branca nos vasa vasorum da adventícia",
 "hi08-capilar.png": "simulado questão 23: capilar com uma hemácia, circulado em tracejado, no tecido adiposo",
 "hi08-purkinje.png": "simulado questão 24: fibras de Purkinje claras sob o endocárdio, com seta preta, ao lado do miocárdio",
 "hi08-tres-vasos.png": "simulado questão 25: setas azul (arteríola), vermelha (vênula) e verde (linfático) em conjuntivo frouxo",
 "hi08-arteria-veia.png": "lâmina 33: artéria (1) e veia (2) lado a lado no pâncreas, recortada sem o título",
 "hi08-arteriola-venula.png": "lâmina 35: arteríola (1) e vênula (2) em conjuntivo, recortada sem o título",
 "hi08-fenestrado.png": "lâmina 26: eletromicrografia do endotélio fenestrado com setas nos poros fechados por diafragma",
 "hi08-pericito.png": "lâmina 22: capilar ao lado de ácino, com rótulos do núcleo e citoplasma endotelial; o rótulo do pericito foi trocado por um ponto de interrogação",
}
REVISAO = {}
ESCOPO = {"objetivo": "Histologia dos vasos: plano das três túnicas e endotélio; artérias elásticas, musculares e arteríolas; capilares contínuo, fenestrado e sinusoide com pericitos; vênulas, veias e válvulas, e como distinguir artéria de veia; vasos linfáticos; e as camadas do coração, pela monitoria e pelo Junqueira.",
          "centrais": [["túnicas", "lei-fenestras", "vasa-vasorum"], ["artérias", "elastica-funcao", "muscular-media", "arteriola"], ["capilares", "capilar-troca", "pericito", "sinusoide"], ["veias e linfáticos", "veia-parede", "venula-pos", "linfatico-capilar"]],
          "exemplos": ["varizes", "trombo na aterosclerose"], "outras_aulas": ["anatomia dos vasos e do coração (janela C)", "fisiologia cardiovascular (UC08)", "tecido muscular cardíaco (aula 07)"]}
ESCOPO["centrais"].append(["núcleo verde: características e reconhecimento cobrados em prova", *_VERDES])
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
