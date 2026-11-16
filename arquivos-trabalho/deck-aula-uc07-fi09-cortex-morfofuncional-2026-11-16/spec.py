# Especificação — 09 Organização morfofuncional do córtex cerebral (UC07 P1, Fisiologia; 30 lâminas). Pipeline v20.
# UC07: frente em português, verso em inglês (REGRAS-UC07; Davi 16/11 "Tudo em PT"); cores por origem (AnKing azul, demais rosa).
import pathlib as _pl, re as _re, sys as _sys, json as _json
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1])); _sys.path.insert(0, str(HERE))
from nebli.spec_lib import ak, au, sh, ORG, finalizar, acervo

PIPELINE_VERSAO = 20
REESCRITA_MOTIVOS = _json.loads((HERE / "reescrita-motivos.json").read_text()) if (HERE / "reescrita-motivos.json").exists() else {}
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc07-fi09-20261116a"
SHORT = "uc07f09"
LESSON = "2026-uc07-fisiologia-09-organizacao-cortex"
DECK = "NEBLI::UC07::P1::Fisiologia::09 Organização morfofuncional do córtex cerebral"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 16/11/2026"
_IMGS = ["s20", "s03", "s05", "s06", "s07", "s09", "s10", "s13", "s14", "s15", "s16", "s18", "s24", "s27"]
MEDIA = {f"uc07f09-{s}.jpg": f"img/uc07f09-{s}.jpg" for s in _IMGS}
IMG = lambda s, w=700: f'<img src="uc07f09-{s}.jpg" style="width:100%;max-width:{w}px;height:auto">'
BUSCA = ("Três caminhos (16/11/2026): seções do AnKing (B&B Cerebral Cortex, First Aid Cerebral cortex regions, Six layer neocortex, "
         "Aphasia, Homunculus, Physeo Aphasia); palavra-chave em AnKing e externos (busca/anking.txt); notas NEBLI vivas e Reserva histórica UC07 13. ")
EXCLUIDOS = [
 (1481562730251, "negligência hemiespacial: clínica que a aula não deu"),
 (1481514116771, "afasia global: além do que a aula deu"),
 (1480995042711, "campo ocular frontal e olhar: outra aula (vias/oculomotricidade)"),
 (1481244840641, "hemianopsia por ACP: neuroimagem/irrigação (outras aulas)"),
 (1481513290052, "lesão frontal e desinibição: clínica além da aula"),
]
FORA_DO_RECORTE = []
A_ = "A-uc07f09"
L = dict(lesson=LESSON, run_id=RUN_ID)


def AK(nid, cod, slide, alvo, motivo, itens, **kw):
    r = acervo(nid, cod, A_, alvo, slide, motivo, itens=itens, **L, **kw)
    r.setdefault("itens", itens)
    return r


def SH(nid, cor, slide, alvo, motivo, itens, reav=False):
    return sh(nid, cor, A_, alvo, slide, motivo, reavaliar=reav, itens=itens)


def RES(nid, slide, alvo, itens):  # nota PT da Reserva histórica UC07 (suspensa pela refação): migra para a aula, com histórico
    return SH(nid, "azul", slide, alvo, "nota PT da Reserva histórica UC07 (refação 05/11), reaproveitada com o histórico", itens, reav=True)


def LAC(o_que):
    return f"busquei {o_que} no AnKing (seções B&B/First Aid do córtex), externos e NEBLI vivo/Reserva: nenhum card cobra a relação"


CARDS = [
 # ── B1 · Córtex e cognição
 RES(1792588687105, 1, "área de Brodmann = citoarquitetura", ["L1"]),
 au("cognicao", 'A <b>cognição</b> (planejar, raciocinar, falar, lembrar, decidir) é função fundamental do {{c1::córtex cerebral}}',
    "A-aula", A_, "córtex e cognição", 2, "lâmina 2; exercício q3", itens=["L2", "E3"], lacuna=LAC("cognition, cerebral cortex function, telencephalon"),
    extra="The telencephalon integrates conscious perception, voluntary behavior, language and memory.<br><br>"),
 # ── B2 · Camadas e neurônios
 au("piramidal", 'Na célula <b>{{c1::piramidal}}</b> do córtex, o dendrito apical sobe até a superfície e o axônio desce para a substância branca',
    "A-aula", A_, "célula piramidal", 3, "lâminas 3–4 (desenho de Cajal); Machado p244", itens=["L3", "L4"], lacuna=LAC("pyramidal cell, apical dendrite"),
    extra="Pyramidal axons are the cortical output; the giant ones (Betz cells) are in the precentral gyrus.<br><br>" + IMG("s03", 500)),
 au("camadas-org", ORG('<b>Camadas do isocórtex</b>, da superfície para dentro:<br><br>- camada I: {{c1::molecular}}<br>- camadas II e III: granular externa e piramidal externa<br>- camada IV: {{c1::granular interna}}<br>- camada V: {{c1::piramidal interna}}<br>- camada VI: multiforme'),
    "V-pilar", A_, "seis camadas", 5, "lâmina 5; Machado p243", itens=["L5"], lacuna=LAC("six layers, molecular, granular, pyramidal"),
    extra="Golgi stains whole neurons, Nissl the cell bodies and Weigert the myelinated fibers.<br><br>" + IMG("s05", 500)),
 AK(1481513183925, "A-aula", 5, "camada IV recebe o tálamo", "lâmina 5; Machado p244", ["L5", "M-IV-V"]),
 AK(1481513169307, "A-aula", 5, "camada V origina o corticoespinal", "lâmina 7; Machado p244", ["L7", "M-IV-V"]),
 au("celulas", 'No <b>córtex</b>, as células {{c1::granulares}} (estreladas) recebem as fibras que chegam, e as {{c1::piramidais}} mandam o axônio para fora',
    "A-aula", A_, "granular × piramidal", 5, "Machado p244", itens=["M-CEL"], lacuna=LAC("granule cell, stellate cell, interneuron cortex"),
    extra="Granule cells crowd layers II and IV; pyramidal cells crowd layers III and V.<br><br>"),
 au("granular-agranular", 'O córtex <b>motor</b> primário é isocórtex {{c1::agranular}}: camada V espessa e quase sem camada IV, ao contrário do córtex <b>sensitivo</b>',
    "A-aula", A_, "sensitivo granular × motor agranular", 6, "lâmina 6; Machado p245", itens=["L6", "M-GRAN"], lacuna=LAC("agranular cortex, granular cortex, motor cortex layer"),
    extra="Sensory areas are granular because layer IV receives the thalamus; association areas keep all six layers balanced (homotypic).<br><br>" + IMG("s06")),
 au("isocortex", 'O {{c1::isocórtex}} (neocórtex, 90% do córtex) tem <b>seis camadas</b>; o alocórtex do hipocampo e do úncus tem menos',
    "R-detalhe", A_, "isocórtex × alocórtex", 5, "Machado p243–245", itens=["M-ISO"], lacuna=LAC("isocortex, allocortex, neocortex six layers"),
    extra="Allocortex is phylogenetically old (archicortex and paleocortex).<br><br>"),
 au("projecao-org", ORG('<b>Neurônios piramidais</b> pelo destino do axônio:<br><br>- córtex, estriado e claustro: {{c1::intratelencefálicos}}<br>- tronco encefálico e medula (camada Vb): {{c1::extratelencefálicos}}<br>- só o tálamo (camada VI): {{c1::corticotalâmicos}}'),
    "A-aula", A_, "IT, ET e CT", 7, "lâmina 7", itens=["L7"], lacuna=LAC("intratelencephalic, extratelencephalic, corticothalamic neurons"),
    extra="Abbreviated IT, ET and CT; IT neurons sit in layers II/III, V and VI.<br><br>" + IMG("s07", 700)),
 # ── B3 · Colunas
 au("coluna", 'Uma <b>coluna cortical</b> atravessa as {{c1::seis camadas}}, perpendicular à superfície, e reúne neurônios que respondem ao mesmo tipo de estímulo',
    "V-pilar", A_, "o que é coluna", 8, "lâminas 8 e 10", itens=["L8", "L10"], lacuna=LAC("cortical column, minicolumn, macrocolumn"),
    extra="Minicolumns group into macrocolumns, the repeating unit of the cortex in humans and mice.<br><br>" + IMG("s10")),
 au("colunas-tamanho", 'Uma <b>macrocoluna</b> mede {{c1::600–800}} µm de largura e uma minicoluna, {{c2::60–90}} µm',
    "R-detalhe", A_, "tamanho das colunas", 23, "lâmina 23", itens=["L23"], lacuna=LAC("macrocolumn width, minicolumn width"),
    extra="About ten minicolumns side by side make one macrocolumn.<br><br>"),
 au("area17", 'Na <b>área 17</b> (visual primária), a camada {{c1::IV}} é tão espessa que se subdivide (4A, 4B, 4C), porque recebe a radiação óptica',
    "A-aula", A_, "camada 4 da área 17", 9, "lâmina 9", itens=["L9"], lacuna=LAC("area 17 layer 4C, striate cortex"),
    extra="Area 18, next to it, has no such subdivision.<br><br>" + IMG("s09", 500)),
 au("colunas-areas", ORG('<b>Colunas funcionais</b> nas áreas primárias:<br><br>- visual (V1): orientação e {{c1::dominância ocular}}<br>- auditiva: {{c1::frequência}} do som<br>- somestésica: tipo de {{c1::receptor}} (adaptação lenta ou rápida)'),
    "A-aula", A_, "colunas por área", 11, "lâmina 11", itens=["L11"], lacuna=LAC("ocular dominance column, tonotopy, somatosensory column"),
    extra="In each case one column holds neurons with the same preference, and neighbors shift it step by step.<br><br>"),
 # ── B4 · Hierarquia, associação e linguagem
 au("hierarquia", ORG('<b>Áreas corticais</b> pela hierarquia:<br><br>- recebe uma modalidade (sensação): {{c1::primária}}<br>- interpreta uma modalidade (unimodal): {{c1::secundária}}<br>- integra modalidades (supramodal): {{c1::terciária}}'),
    "V-prova", A_, "primária, secundária, terciária", 12, "lâminas 12 e 28; Machado p245; P1 q13", itens=["L12", "L28", "P1Q13"], lacuna=LAC("primary, unimodal association, multimodal association cortex"),
    extra="The most important supramodal area is the prefrontal cortex.<br>Speech follows the same ladder: basic sound, speech, cross-modal, cognitive control.<br><br>"),
 au("lesao-secundaria", '<b>Lesão</b> de uma área cortical {{c1::secundária}} preserva a sensação, mas impede reconhecer o objeto por aquela modalidade (agnosia)',
    "V-prova", A_, "lesão da área secundária", 12, "P1 Turma A q13; Machado p246", itens=["P1Q13", "M-AGN"], lacuna=LAC("agnosia, association cortex lesion"),
    extra="Example: astereognosis, a ball felt but not recognized by touch, yet recognized by sight.<br><br>"),
 AK(1481513298325, "A-aula", 12, "astereognosia", "Machado p246; P1 q13", ["M-AGN"]),
 SH(1792261811050, "azul", 12, "giro pré-central = motor primário", "nota viva da UC07 Anatomia 04", ["PGQ11", "R-V1"]),
 RES(1792261811401, 12, "giro pós-central = somestésica", ["PGQ11", "PGQ7", "M-S1"]),
 RES(1792348045290, 12, "áreas 3, 1, 2", ["M-S1", "L1"]),
 RES(1792425514086, 12, "área 4 = motor primário", ["L1", "R-V1"]),
 RES(1792425516634, 12, "área 6 = pré-motor", ["L1"]),
 RES(1792425519283, 12, "área 8 = campo ocular frontal", ["L1"]),
 RES(1792425524214, 12, "área 17 = visual primário", ["L1", "R-V1", "PGQ24"]),
 RES(1792425552761, 12, "área 41 = auditivo primário", ["L1", "PGQ7"]),
 RES(1792588687106, 12, "áreas 24 e 32 = cíngulo", ["L1"]),
 RES(1792348045042, 12, "associação somestésica integra S1", ["L12"]),
 RES(1792348044488, 12, "pré-motor planeja", ["L12"]),
 RES(1792348044792, 12, "pré-frontal organiza o comportamento", ["L12"]),
 AK(1481513133224, "A-aula", 12, "face lateral no pré/pós-central", "Machado p249 (homúnculo)", ["M-S1"]),
 AK(1481513150417, "A-aula", 12, "membro inferior medial", "Machado p249 (homúnculo)", ["M-S1"]),
 au("associacao-comissural", 'Fibras de {{c1::associação}} ligam áreas do <b>mesmo hemisfério</b>; fibras {{c2::comissurais}}, como o corpo caloso, ligam os dois hemisférios',
    "V-prova", A_, "associação × comissura", 13, "lâminas 13 e 16; provas com gabarito q13", itens=["L13", "PGQ13"], lacuna=LAC("association fibers, commissural fibers"),
    extra="Association bundles: superior longitudinal (arcuate), occipitofrontal, uncinate and cingulum.<br>The fornix is also commissural, not association.<br><br>" + IMG("s13")),
 RES(1792425556586, 14, "áreas 44 e 45 = Broca", ["L14", "A-BROCA"]),
 SH(1794421451975, "azul", 14, "Broca: fala motora", "nota viva da UC07 Anatomia 04", ["L14", "PGQ24"]),
 RES(1792425530791, 14, "área 22 = Wernicke", ["L14"]),
 AK(1481513321374, "A-aula", 14, "Wernicke: compreensão", "lâmina 14", ["L14"]),
 AK(1555293130977, "V-pilar", 14, "fascículo arqueado liga Broca e Wernicke", "lâmina 14; Machado p257", ["L14"], origin="MCAT",
    extra_add="Wernicke (comprehension) passes information to Broca (expression) along it.<br>The angular gyrus links reading to this circuit.<br><br>"),
 AK(1481514027447, "A-aula", 14, "afasia de Broca", "Machado p257", ["M-AFASIA"]),
 AK(1481514043142, "A-aula", 14, "afasia de Wernicke", "Machado p257", ["M-AFASIA"]),
 AK(1481514071974, "A-aula", 14, "afasia de condução", "lâmina 14 (fascículo arqueado)", ["L14", "M-AFASIA"]),
 # ── B5 · Comissuras e lateralização
 au("caloso-evolucao", 'O <b>corpo caloso</b> só existe nos mamíferos {{c1::placentários}}; nos outros vertebrados os hemisférios se ligam pela comissura anterior',
    "R-detalhe", A_, "evolução das comissuras", 15, "lâmina 15", itens=["L15"], lacuna=LAC("corpus callosum evolution, eutherian, marsupial"),
    extra="Marsupials such as the opossum and kangaroo still route interhemispheric fibers through the anterior commissure.<br><br>" + IMG("s15", 500)),
 au("comissura-anterior", 'O <b>corpo caloso</b> liga áreas simétricas dos dois hemisférios, exceto os lobos temporais, ligados pela comissura {{c1::anterior}}',
    "A-aula", A_, "comissura anterior", 16, "lâmina 16; Machado p242", itens=["L16"], lacuna=LAC("anterior commissure temporal lobes"),
    extra="The corpus callosum is the largest fiber bundle of the nervous system.<br><br>" + IMG("s16", 600)),
 AK(1523891894395, "A-aula", 16, "lesão do corpo caloso", "Machado p242", ["M-SPLIT"]),
 au("assimetrias", ORG('<b>Assimetrias cerebrais</b>:<br><br>- mão preferida, linguagem, faces, atenção espacial: {{c1::funcionais}}<br>- tamanho, células, expressão gênica: {{c1::estruturais}}<br>- conexões entre áreas: de {{c1::conectividade}}'),
    "R-detalhe", A_, "tipos de assimetria", 17, "lâmina 17", itens=["L17"], lacuna=LAC("brain asymmetry functional structural connectional"),
    extra="The planum temporale (Wernicke region) is usually larger on the left.<br><br>"),
 AK(1554652736911, "V-prova", 18, "esquerdo: linguagem e lógica", "lâmina 18; Machado p257; provas com gabarito q7", ["L18", "PGQ7"], origin="MCAT",
    extra_add="Asymmetry is in association areas only; primary motor and sensory areas work the same on both sides.<br><br>" + IMG("s18", 500)),
 AK(1554653004452, "V-prova", 18, "direito: espaço e criatividade", "lâmina 18; Machado p257", ["L18"], origin="MCAT"),
 AK(1481513305585, "A-aula", 18, "hemisfério dominante esquerdo", "lâmina 18; Machado p257", ["L18", "M-DOM"]),
 au("dominancia-maos", 'As áreas da <b>linguagem</b> ficam no hemisfério esquerdo em {{c1::96}}% dos destros e em cerca de {{c2::70}}% dos canhotos',
    "R-detalhe", A_, "dominância e mão", 18, "Machado p257", itens=["M-DOM"], lacuna=LAC("handedness language dominance percentage"),
    extra="In left-handers, about 15% have language on the right and 15% on both sides.<br><br>"),
 au("linguagem-esquerda", 'Na <b>linguagem</b>, fonemas e variação de volume ativam os dois hemisférios, mas palavras, frases e sentenças ficam dominantes à {{c1::esquerda}}',
    "A-aula", A_, "de bilateral a esquerdo", 19, "lâminas 19, 21 e 22", itens=["L19", "L21", "L22"], lacuna=LAC("language lateralization phonemes sentences"),
    extra="Lateralization grows from childhood to adulthood.<br>Recognizing gestures and words activates similar left frontal and temporal regions.<br><br>"),
 au("exner", 'A <b>escrita</b> ativa o giro frontal médio esquerdo, a área de {{c1::Exner}}',
    "R-detalhe", A_, "área de Exner", 20, "lâmina 20", itens=["L20"], lacuna=LAC("Exner area writing"),
    extra="It sits just above Broca area, next to the motor area of the hand.<br><br>"),
 # ── B6 · Redes
 au("redes-org", ORG('<b>Grandes redes corticais</b>:<br><br>- repouso e introspecção (pré-frontal medial, cíngulo posterior): {{c1::modo padrão}}<br>- detectar o que é relevante (ínsula, cíngulo anterior): {{c1::saliência}}<br>- tarefa com objetivo (pré-frontal dorsolateral, parietal posterior): {{c1::executiva}} central'),
    "V-pilar", A_, "três redes", 24, "lâminas 24–26", itens=["L24", "L25", "L26"], lacuna=LAC("default mode network, salience network, central executive network"),
    extra="The default mode network has high energy use and left predominance; the salience network is older and bilateral, slightly right.<br><br>" + IMG("s24", 500)),
 au("saliencia-alterna", 'A rede de {{c1::saliência}} <b>alterna</b> o cérebro entre a rede de modo padrão e a executiva, que têm atividade anticorrelacionada',
    "A-aula", A_, "saliência alterna as redes", 27, "lâmina 27", itens=["L27"], lacuna=LAC("salience network switching default executive"),
    extra="When the executive network rises for a task, the default mode network falls, and vice versa.<br><br>" + IMG("s27", 500)),
 au("redes-autonomico", 'A <b>rede de modo padrão</b> associa-se ao sistema nervoso {{c1::parassimpático}}, e as redes de saliência e executiva, ao simpático',
    "A-aula", A_, "redes e SNA", 25, "lâminas 24–26", itens=["L24", "L25", "L26"], lacuna=LAC("default mode network parasympathetic"),
    extra="The central executive network is described as neuroprotective and antidepressant.<br><br>"),
 # ── B7 · Doenças (exemplo)
 au("redes-doencas", '<b>Alzheimer</b>, esquizofrenia e depressão maior comprometem sobretudo as áreas corticais de {{c1::associação}} e suas redes',
    "R-detalhe", A_, "redes nas doenças", 29, "lâminas 29–30", itens=["L29", "L30"], lacuna=LAC("Alzheimer default mode network association cortex"),
    extra="In Alzheimer disease the loss is wider than in normal aging.<br><br>"),
 # ── faltas do revisor (16/11)
 au("broca-wernicke-local", 'A <b>área de Broca</b> ocupa o giro {{c1::frontal inferior}} do hemisfério dominante, e a <b>área de Wernicke</b>, a parte posterior do giro {{c2::temporal superior}}',
    "V-prova", A_, "onde ficam Broca e Wernicke", 14, "provas com gabarito q7; apostila p38; lâmina 14", itens=["PGQ7", "L14", "A-BROCA"], lacuna=LAC("Broca inferior frontal gyrus location, Wernicke superior temporal gyrus"),
    extra="Broca (areas 44 and 45, opercular and triangular parts) programs speech; Wernicke (area 22) comprehends it.<br>The arcuate fasciculus links them.<br><br>"),
 au("lesao-primaria", '<b>Lesão</b> da área cortical {{c1::primária}} de uma modalidade tira a própria <b>sensação</b>, como a cegueira cortical por lesão de V1',
    "V-prova", A_, "lesão da área primária", 12, "P1 Turma A q13; Machado p242", itens=["P1Q13", "L12"], lacuna=LAC("primary cortex lesion cortical blindness"),
    extra="The primary area receives the thalamic input, so losing it removes the sensation.<br>Secondary lesions keep sensation but impair synthesis; tertiary lesions impair integration across modalities.<br><br>"),
 au("fasciculos-org", ORG('<b>Fascículos de associação</b> do hemisfério:<br><br>- liga Broca a Wernicke, curvando-se sobre a ínsula: longitudinal {{c1::superior}} (arqueado)<br>- liga o frontal ao temporal anterior, em gancho: {{c1::uncinado}}<br>- liga o occipital ao frontal, passando pelo temporal: occipitofrontal {{c1::inferior}}'),
    "A-aula", A_, "fascículos de associação", 13, "lâmina 13", itens=["L13"], lacuna=LAC("superior longitudinal, uncinate, inferior occipitofrontal fasciculus"),
    extra="The cingulum and the superior occipitofrontal fasciculus complete the five association bundles of the slide.<br><br>"),
]

_REV = _json.loads((HERE / "rev_aplicar.json").read_text())
for _c in CARDS:
    if _c["key"] in _REV and _c["kind"] == "autoral":
        _c["text"] = _REV[_c["key"]]["text"] if _c["text"].startswith('<div data-nebli') == _REV[_c["key"]]["text"].startswith('<div data-nebli') else _c["text"]
        _c["extra"] = _REV[_c["key"]]["extra"]
from traducao_pt import TRAD as _TRAD
for _c in CARDS:
    if _c["key"] in _TRAD: _c.setdefault("fields_override", {})["Text"] = _TRAD[_c["key"]]
finalizar(CARDS, HERE, BUSCA)

VERSO = {}
DUPLICACAO = {"area17": "ganho: a camada IV da área 17 se subdivide; o AnKing só diz onde termina o tálamo", "ak1554653004452": "ganho: hemisfério direito; o par esquerdo é outro card", "ak1481514071974": "ganho: lesão do arqueado → afasia de condução; o MCAT diz o que ele liga"}
for _k, _v in DUPLICACAO.items():
    _c = next((c for c in CARDS if c["key"] == _k), None)
    if _c: _c["duplicacao_ok"] = _v
IMAGENS_VISTAS = {f"uc07f09-{s}.jpg": "figura da lâmina, vista na folha de contato antes de entrar" for s in _IMGS}
REVISAO = {}
ESCOPO = {"objetivo": "organização do córtex: camadas, colunas, hierarquia, associação, linguagem, lateralização e redes",
          "centrais": ["camadas", "colunas", "hierarquia", "linguagem", "lateralização", "redes"], "exemplos": ["redes em doenças"],
          "outras_aulas": ["giros e sulcos (Anatomia 04)", "sistema límbico (Fisiologia 08)"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
