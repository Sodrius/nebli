# Especificação — 09 Tecido nervoso (UC02 P1, Histologia; ~100 lâminas em 22 páginas de folheto, texto por OCR). Pipeline v20.
# Morfologia: toda estrutura tem IO do Kenhub (módulos Tipos de tecidos e Sistemas corporais) ou figura da monitoria e do Junqueira.
import json as _json, pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, kh, ORG, finalizar, acervo, _call

PIPELINE_VERSAO = 20
REESCRITA_MOTIVOS = {"kh-celula-ganglionar": {"Nome EN": "nome inglês do Kenhub dizia retinal ganglion cell; a figura é de gânglio (Revisor Mestre)"}} | {k: {"Text": "formatação tirada de dentro das lacunas (regra de forma); conteúdo igual"} for k in ("ak1479430467205", "ak1479430438522", "ak1484101503807", "ak1479430664554", "ak1479430673149")}
_MOT_AK = "formatação tirada de dentro da lacuna ou crédito de figura retirado (regras de forma e de imagem); conteúdo igual"
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc02-hi09-20261120a"
SHORT = "hi09"
LESSON = "2026-uc02-histologia-09-nervoso"
DECK = "NEBLI::UC02::P1::Histologia::09 Tecido nervoso"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20 (etapas travadas), 20/11/2026"
IMGS = ("hi09-astrocitos.png", "hi09-cerebelo.png", "hi09-plexo.png")
MEDIA = {n: f"img/{n}" for n in IMGS}
IMG = lambda n: f'<br><br><img src="{n}" style="width:100%;max-width:850px;height:auto">'
FIG = lambda n: f'<img src="{n}" style="width:100%;max-width:850px;height:auto"><br>'
BUSCA = ("Caminhos (20/11/2026): seções de recurso do AnKing (busca/secoes: neurônio, glia, mielina, cerebelo, barreira, nervo, meninges, sinapse); "
         "palavra-chave em AnKing e Referências Externas, inclusive Kenhub (busca/anking.txt); significado em todos os acervos (busca/semantica.jsonl); NEBLI vivo lido nas aulas da UC07 e da UC02. "
         "As notas longas do Mescher (Cloze-AnKingMa) foram lidas só como confirmação: cada uma junta vários fatos em várias lacunas, fora da regra de forma. ")
EXCLUIDOS = [
 (1792603707215, "IO 'neurônio unipolar': tipo não dado nos slides (só os três da aula)"), (1792603707216, "IO 'neurônio anaxônico': não dado na aula"),
 (1792603707218, "IO 'processo central de neurônio unipolar': repete o processo do pseudounipolar"), (1792603707219, "IO 'processo periférico de neurônio unipolar': idem"),
 (1792603707221, "IO 'ramo dendrítico': repete dendritos"), (1792603707222, "IO 'ramo dendrítico primário': ordem dos ramos não dada"),
 (1792603707223, "IO 'ramo dendrítico secundário': idem"), (1792603707224, "IO 'ramo dendrítico terciário': idem"),
 (1792603707237, "IO 'sinapse' genérico: o botão e a fenda entram"), (1792603707238, "IO 'sinapse axoaxonal': tipos de sinapse ficam no card de texto"),
 (1792603707239, "IO 'sinapse axossomática': idem"), (1792603707240, "IO 'sinapse axodendrítica': idem"),
 (1792603707242, "IO 'neurotransmissores': esquema de fisiologia, sem estrutura a reconhecer"), (1792603707243, "IO 'neurorreceptor': idem"),
 (1792603707244, "IO 'terminal pós-sináptico': idem"), (1792603707252, "IO 'camada celular do perineuro': subdivisão não dada"),
 (1792603707253, "IO 'camada fibrosa do perineuro': subdivisão não dada"), (1792603707258, "IO 'vasa nervorum': não dado na aula"),
 (1792603707259, "IO 'nervi nervorum': não dado na aula"), (1792603707261, "IO 'conjuntivo interfascicular': é o epineuro, que entra"),
 (1792603707266, "IO 'nucléolo de célula ganglionar': repete o núcleo do neurônio"), (1792603707267, "IO 'núcleo de célula ganglionar': repete o núcleo do neurônio"),
 (1792603707288, "IO 'neurônios' genérico do córtex: repete o corpo celular"),
]
FORA_DO_RECORTE = ["Potencial de ação, canais iônicos e neurotransmissores em detalhe: neurofisiologia (UC07).",
                   "Sistema nervoso autônomo (vias, mediadores): UC07.",
                   "Tratos, núcleos e funículos da medula e do bulbo: neuroanatomia (UC07); hipocampo e áreas de Brodmann: idem."]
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
            'e li os decks vivos da UC07 e da UC02: nenhum card curto diz a relação deste item')


CARDS = [
 # ───────── B1 · organização ─────────
 au("snc-snp", "The brain and spinal cord form the central nervous system, while nerves, nerve endings and {{c1::ganglia}} form the <b>peripheral</b> nervous system",
    "A-aula", "B1", "SNC e SNP", 1, "lâmina 1, prática, resumo e Junqueira",
    extra="Ganglia are clusters of neuron cell bodies outside the brain and spinal cord.",
    itens=["L1", "L2", "F1p3", "F2p1", "F21p143", "F41p170"], lacuna=LAC('"central peripheral nervous system ganglia nerves"')),
 au("glia-origem", "Neurons and almost all glia come from the <b>neural tube</b> and neural crest, but microglia come from {{c1::mesoderm}}, as they are macrophages",
    "V-pilar", "B1", "origem da micróglia", 2, "lâmina 2, monitoria (questão 6) e resumo",
    extra="Their precursors reach the brain through the blood from the bone marrow.",
    itens=["L2", "F27p2", "F27p6", "F2p4", "F1p17", "F21p155", "F41p179"], lacuna=LAC('"microglia mesoderm origin macrophage"')),

 # ───────── B2 · neurônio ─────────
 au("tipos-org", ORG("<b>Neuron types</b> by their processes:<br><br>Many dendrites and one axon, most neurons: {{c1::multipolar}}<br>One dendrite and one axon, retina and olfactory mucosa: {{c1::bipolar}}<br>One process that splits in two, sensory ganglia: {{c1::pseudounipolar}}"),
    "V-pilar", "B2", "três tipos de neurônio", 3, "lâminas 3 e 4, prática, resumo, laminário e Junqueira", organizador=True,
    extra="Bipolar neurons also sit in the cochlear and vestibular ganglia.",
    itens=["L3", "L4", "F1p11", "F2p2", "F21p149", "F41p171", "F20p7"], lacuna=LAC('"multipolar bipolar pseudounipolar neuron"')),
 au("pseudounipolar", "A sensory pseudounipolar neuron has its cell body in a {{c1::ganglion}}, and the signal caught by its <b>peripheral branch</b> passes straight into the central branch",
    "V-pilar", "B2", "neurônio pseudounipolar", 4, "lâmina 4, monitoria (questões 4 e 15) e Junqueira",
    extra="Both branches are axons, and the signal does not need to cross the cell body.",
    itens=["L4", "F27p1", "F27p7", "F41p171"], lacuna=LAC('"pseudounipolar peripheral central branch ganglion"')),
 au("funcao-org", ORG("<b>Neurons by function</b>:<br><br>Carry stimuli toward the brain and cord: {{c1::sensory}} neurons<br>Link other neurons, the most numerous: {{c1::interneurons}}<br>Command muscles and glands: {{c1::motor}} neurons"),
    "A-aula", "B2", "tipos pela função", 4, "lâmina 4, resumo e monitoria (questão 10)", organizador=True,
    extra="Sensory ones are pseudounipolar and motor ones multipolar, in the ventral cord.",
    itens=["L4", "F2p2", "F27p2", "F41p171"], lacuna=LAC('"sensory interneuron motor neuron function"')),
 KH("multipolar", 1792603707212, "V-pilar", "B2", "neurônio multipolar", 3, "IO do Kenhub", ["L3", "F20p7", "F2p5"]),
 KH("bipolar", 1792603707213, "A-aula", "B2", "neurônio bipolar", 3, "IO do Kenhub", ["L3"]),
 KH("pseudounipolar", 1792603707214, "V-pilar", "B2", "neurônio pseudounipolar", 3, "IO do Kenhub", ["L3", "L4"]),
 KH("processo-pseudo", 1792603707217, "R-detalhe", "B2", "processo do pseudounipolar", 4, "IO do Kenhub", ["L4"]),
 au("nissl", "The basophilic patches in a neuron's cell body, the <b>Nissl bodies</b>, are stacks of {{c1::rough endoplasmic reticulum}} with free ribosomes",
    "V-pilar", "B2", "corpúsculos de Nissl", 5, "lâmina 5, prática, monitoria (questão 1), simulado e Junqueira",
    extra="They serve the intense protein synthesis of the neuron and are largest in motor neurons.",
    itens=["L5", "F1p12", "F27p1", "F27p6", "F41p173", "F21p145", "F2p3"], lacuna=LAC('"Nissl bodies rough endoplasmic reticulum"')),
 au("nucleo-neuronio", "The neuron nucleus is large and pale because its <b>chromatin is loose</b>, and it shows one big, central {{c1::nucleolus}}",
    "A-aula", "B2", "núcleo do neurônio", 5, "lâmina 5, prática, resumo e Junqueira",
    extra="Loose chromatin and a big nucleolus mean a cell busy making proteins.",
    itens=["L5", "F1p12", "F2p2", "F41p173", "F21p146"], lacuna=LAC('"neuron nucleus pale loose chromatin nucleolus"')),
 au("pericario-trofico", "The cell body, or <b>perikaryon</b>, is the neuron's {{c1::trophic}} center, making the proteins that dendrites and axon depend on",
    "A-aula", "B2", "pericário centro trófico", 5, "lâmina 5 e Junqueira",
    extra="It also receives and integrates stimuli, and stores lipofuscin as the neuron ages.",
    itens=["L5", "F1p10", "F41p173", "F41p174", "F21p146"], lacuna=LAC('"perikaryon trophic center"')),
 au("dendritos", "Dendrites enlarge the neuron's <b>receiving surface</b>, thin out as they branch and, unlike the cell body, have no {{c1::Golgi}} apparatus",
    "R-detalhe", "B2", "dendritos", 5, "lâmina 5 e Junqueira",
    extra="A single Purkinje cell receives up to 200,000 axon terminals on its dendrites.",
    itens=["L5", "F41p174"], lacuna=LAC('"dendrites no Golgi apparatus surface"')),
 au("espinhas", "Dendritic spines, small actin-based projections, are the first site where incoming signals are processed and change with learning, the basis of <b>neuronal</b> {{c1::plasticity}}",
    "V-pilar", "B2", "espinhas dendríticas", 6, "lâmina 6, resumo, simulado (questão 9) e Junqueira",
    extra="They are seen only with silver stains.",
    itens=["L6", "F2p3", "F5p3", "F41p174"], lacuna=LAC('"dendritic spines plasticity first processing"')),
 au("cone-implantacao", "The axon leaves the cell body at the hillock, which lacks Nissl bodies, and its <b>initial segment</b>, rich in ion channels, is where the {{c1::action potential}} starts",
    "V-pilar", "B2", "cone de implantação", 6, "lâmina 6, monitoria (questões 5 e 14) e Junqueira",
    extra="There the excitatory and inhibitory inputs are summed into a single decision to fire.",
    itens=["L6", "F27p2", "F27p5", "F27p7", "F41p174", "F41p175"], lacuna=LAC('"axon hillock initial segment action potential ion channels"')),
 au("axonio", "Unlike dendrites, the single axon keeps a <b>constant diameter</b> and branches only at its end, the {{c1::telodendron}}",
    "A-aula", "B2", "axônio", 6, "lâmina 6, resumo e Junqueira",
    extra="Motor axons to the foot reach about 1 m.",
    itens=["L6", "F2p1", "F41p175"], lacuna=LAC('"axon constant diameter telodendron"')),
 au("axoplasma", "The axoplasm has no rough reticulum or polyribosomes, so the axon depends on proteins made in the <b>cell body</b> and carried by {{c1::axonal transport}}",
    "A-aula", "B2", "axoplasma pobre", 6, "lâmina 6 e Junqueira",
    extra="That is why the part of a cut axon separated from the cell body degenerates.",
    itens=["L6", "F41p175"], lacuna=LAC('"axoplasm no ribosomes depends on cell body"')),
 au("transporte-org", ORG("<b>Axonal transport</b> along microtubules:<br><br>From cell body to terminal, by kinesin: {{c1::anterograde}}<br>From terminal back to the cell body, by dynein: {{c1::retrograde}}"),
    "A-aula", "B2", "transporte axônico", 7, "lâmina 7, monitoria (questão 14), Liao e Junqueira", organizador=True,
    extra="Rabies virus climbs to the neuron cell body in the brain by retrograde transport.",
    itens=["L7", "F27p3", "F21p147", "F41p175"], lacuna=LAC('"anterograde kinesin retrograde dynein"')),
 S(1794532774613, "azul", "B2", "dineína no transporte retrógrado", 7, "A-aula: dineína (AnKing via UC01)", ["L7", "F21p147"]),
 KH("corpo-celular", 1792603707226, "V-pilar", "B2", "corpo celular", 5, "IO do Kenhub", ["L5", "F5p3", "F2p5"]),
 KH("nissl", 1792603707227, "V-pilar", "B2", "corpúsculos de Nissl", 5, "IO do Kenhub", ["L5", "F5p2", "F1p13"]),
 KH("nucleo-neuronio", 1792603707228, "A-aula", "B2", "núcleo do neurônio", 5, "IO do Kenhub", ["L5", "F20p8"]),
 KH("lipofuscina", 1792603707264, "R-detalhe", "B2", "lipofuscina", 5, "IO do Kenhub", ["L5", "F21p146"]),
 KH("dendritos", 1792603707220, "A-aula", "B2", "dendritos", 5, "IO do Kenhub", ["L5"]),
 KH("espinha", 1792603707225, "V-pilar", "B2", "espinha dendrítica", 6, "IO do Kenhub", ["L6", "F5p3"]),
 KH("cone", 1792603707229, "V-pilar", "B2", "cone de implantação", 6, "IO do Kenhub", ["L6"]),
 KH("segmento-inicial", 1792603707230, "A-aula", "B2", "segmento inicial", 6, "IO do Kenhub", ["L6"]),
 KH("axonio", 1792603707231, "V-pilar", "B2", "axônio", 6, "IO do Kenhub", ["L6", "F44p19", "F44p18"]),
 KH("telodendro", 1792603707235, "A-aula", "B2", "arborização terminal", 6, "IO do Kenhub", ["L6"]),

 # ───────── B3 · potencial e sinapse ─────────
 au("anestesico", "Local anesthetics bind the axon's {{c1::sodium}} channels, so no action potential can carry the <b>pain signal</b>",
    "R-detalhe", "B3", "canais de sódio", 8, "lâmina 8 e Junqueira",
    extra="At rest, the sodium-potassium pump keeps the inside negative, about −65 mV, and sodium entry makes the impulse.",
    itens=["L8", "F41p175"], lacuna=LAC('"local anesthetic sodium channel axon"')),
 au("sinapse-calcio", "At a chemical synapse, depolarization of the terminal opens <b>voltage-gated</b> {{c1::calcium}} channels, and that ion's entry triggers exocytosis of the synaptic vesicles",
    "V-pilar", "B3", "sinapse química", 9, "lâmina 9, monitoria (questões 7 e 14), resumo e Junqueira",
    extra="The neurotransmitter then binds receptors and depolarizes, or hyperpolarizes, the postsynaptic membrane.",
    itens=["L9", "F27p2", "F27p6", "F27p7", "F2p4", "F41p177", "F41p176", "F21p148"], lacuna=LAC('"synapse calcium channels exocytosis vesicles"')),
 au("sinapse-tipos", "A <b>synapse</b> is named by its target: axon to dendrite is axodendritic, axon to axon is axoaxonic, and axon to cell body is {{c1::axosomatic}}",
    "R-detalhe", "B3", "tipos de sinapse", 9, "Junqueira",
    extra="Electrical synapses, by gap junctions, are rare in mammals.",
    itens=["F41p176", "F41p177"], organizador=True, lacuna=LAC('"axosomatic axodendritic axoaxonic synapse"')),
 KH("botao", 1792603707236, "A-aula", "B3", "botão sináptico", 9, "IO do Kenhub", ["L9"]),
 KH("fenda", 1792603707241, "A-aula", "B3", "fenda sináptica", 9, "IO do Kenhub", ["L9"]),

 # ───────── B4 · glia ─────────
 au("glia-snc-org", ORG("<b>Central glia</b> by their job:<br><br>Link neurons to capillaries and help form the blood-brain barrier: {{c1::astrocytes}}<br>Myelinate segments of several axons: {{c1::oligodendrocytes}}<br>Phagocytose debris as the brain's macrophages: {{c1::microglia}}"),
    "V-pilar", "B4", "glia do SNC", 9, "lâminas 9 a 12, prática, monitoria (questão 16) e P4", organizador=True,
    extra="Ependymal cells line the ventricles and the central canal.",
    itens=["L9b", "L10", "L12", "F1p14", "F27p7", "F18p1", "F2p4", "F21p151", "F21p144"], lacuna=LAC('"astrocyte oligodendrocyte microglia function"')),
 au("glia-snp-org", ORG("<b>Peripheral glia</b> by their job:<br><br>Myelinate one segment of a single axon: {{c1::Schwann cells}}<br>Surround neuron cell bodies in ganglia: {{c1::satellite cells}}"),
    "V-pilar", "B4", "glia do SNP", 9, "lâminas 13 e 15, prática, monitoria e P4", organizador=True,
    extra="Glia outnumber neurons about ten to one and, unlike neurons, can still divide.",
    itens=["L9b", "L13", "L15", "F1p14", "F27p7", "F18p1", "F2p4"], lacuna=LAC('"Schwann satellite cells peripheral glia"')),
 au("glia-volume", "In the central nervous system there are about ten glial cells per neuron, yet, being small, they fill only about half of the <b>tissue volume</b>",
    "R-detalhe", "B4", "proporção da glia", 9, "lâmina 9 e Junqueira",
    extra="In hematoxylin and eosin only their nuclei show, so their shapes need silver stains.",
    itens=["L9b", "F41p178"], lacuna=LAC('"ten glial cells per neuron half volume"')),
 au("astrocito-tipos", FIG("hi09-astrocitos.png") + "Astrocyte 1 has fewer, longer, little-branched processes, typical of <b>white matter</b>, so it is the {{c1::fibrous}} astrocyte",
    "V-pilar", "B4", "astrócito fibroso × protoplasmático", 10, "lâmina 10, monitoria (questão 20), resumo e P4",
    extra="Astrocyte 2, with many short, branched processes, is protoplasmic, typical of gray matter.",
    itens=["L10", "F27p4", "F27p7", "F2p8", "F18p11", "F21p152", "F41p178", "F20p8"], organizador=True, lacuna=LAC('"fibrous protoplasmic astrocyte white gray matter"')),
 K(1479430467205, "A-aula", "B4", "astrócito sustenta e repara", 10, "lâmina 9 (funções da glia)", itens=["L9b", "L10"], fields_override={"Text": "<div>{{c2::Astrocytes}} are <u>glial cells</u> that provide {{c1::physical}}<b> support</b> and <b>repair</b> for the nervous system</div>"}),
 S(1793889229432, "azul", "B4", "GFAP", 10, "A-aula: marcador de astrócito (UC07)", ["L10", "F41p178"]),
 S(1793889229421, "azul", "B4", "astrócito e potássio", 10, "A-aula: controle iônico pelo astrócito (UC07)", ["L10", "F41p178"]),
 S(1793889229422, "azul", "B4", "astrócito capta neurotransmissor", 10, "A-aula: absorve excesso de neurotransmissor (UC07)", ["F41p178"]),
 S(1793889229420, "verde", "B4", "gliose reativa", 10, "V-pilar: astrócitos fazem a gliose (UC07)", ["F41p178", "F27p7"]),
 S(1794508486127, "verde", "B4", "BHE: junções de oclusão", 11, "V-pilar: endotélio não fenestrado com junções de oclusão (UC07; P4)", ["L11", "F17p6", "F18p8"]),
 S(1793889229430, "verde", "B4", "BHE: pés dos astrócitos", 11, "V-pilar: pés dos astrócitos (UC07; P4)", ["L11", "F17p6", "F18p8"]),
 au("bhe", "The <b>blood-brain barrier</b> is brain capillary endothelium sealed by {{c1::occluding}} junctions, with a continuous basal lamina and the vascular feet of astrocytes",
    "V-pilar", "B4", "barreira hematoencefálica", 11, "lâmina 11, prática, monitoria (questão 11) e P4",
    extra="It keeps many drugs, metabolites and toxins out of the brain.",
    itens=["L11", "F1p16", "F27p2", "F27p6", "F17p6", "F18p8", "F21p153", "F41p185"], organizador=True, lacuna=LAC('"blood-brain barrier occluding junctions astrocyte feet"')),
 au("gliose", "Neurons rarely divide, so spaces left by dead neurons in the brain are filled by proliferating astrocytes, a <b>glial scar</b> called {{c1::gliosis}}",
    "A-aula", "B4", "gliose", 10, "Junqueira, Liao e monitoria (questão 16)",
    extra="Peripheral glia, Schwann and satellite cells, also proliferate well.",
    itens=["F41p178", "F41p193", "F21p151", "F27p7"], lacuna=LAC('"gliosis astrocyte proliferation scar"')),
 au("oligo-poucos", "In silver-stained slides, oligodendrocytes are told from fibrous astrocytes by their {{c1::few}} <b>processes</b>",
    "A-aula", "B4", "oligodendrócito × astrócito", 10, "monitoria (questão 8) e resumo",
    extra="Oligo- means few.",
    itens=["F27p2", "F27p6", "F2p8", "F18p11"], lacuna=LAC('"oligodendrocyte few processes fibrous astrocyte"')),
 au("microglia-nucleo", "In hematoxylin and eosin, microglia are spotted by their small, dark, {{c1::elongated}} nuclei, unlike the round nuclei of the <b>other glia</b>",
    "A-aula", "B4", "núcleo da micróglia", 12, "lâmina 12, resumo e Junqueira",
    extra="When activated they retract their processes and act as antigen-presenting macrophages.",
    itens=["L12", "F2p9", "F41p179", "F21p155"], lacuna=LAC('"microglia elongated dark nucleus"')),
 S(1791983681660, "verde", "B4", "micróglia é fagócito mononuclear", 12, "V-pilar: micróglia vem dos fagócitos mononucleares (monitoria)", ["L12", "F27p6"]),
 S(1792241266331, "azul", "B4", "micróglia ativada", 12, "A-aula: ativada por lesão (UC03)", ["L12", "F41p180"]),
 au("ependimarias", "Ciliated cuboidal to columnar cells lining the <b>ventricles</b> and the central canal of the spinal cord, which move the cerebrospinal fluid, are the {{c1::ependymal}} cells",
    "V-pilar", "B4", "células ependimárias", 12, "lâmina 12, prática, simulado (questão 7), monitoria e P4",
    extra="The central canal is the lumen of the embryonic neural tube.",
    itens=["L12", "F1p17", "F1p29", "F5p2", "F27p4", "F27p6", "F21p156", "F41p179", "F20p9"], lacuna=LAC('"ependymal cells ventricles central canal cilia"')),
 S(1793966747219, "azul", "B4", "ependimárias revestem ventrículos", 12, "A-aula: ependimárias nos ventrículos (UC07)", ["L12"]),
 K(1479430557351, "A-aula", "B4", "ependimárias viram epitélio coroide", 12, "lâmina 12 e prática (plexo coroide produz LCR)", itens=["L12", "F1p17"]),
 KH("gliais", 1792603707246, "A-aula", "B4", "células gliais", 9, "IO do Kenhub", ["L9b", "F1p18", "F17p8"]),
 KH("astrocito", 1792603707314, "V-pilar", "B4", "astrócito", 10, "IO do Kenhub", ["L10", "F1p15", "F1p16", "F20p8"]),
 KH("oligodendrocito", 1792603707337, "V-pilar", "B4", "oligodendrócito", 13, "IO do Kenhub", ["L13", "F20p8"]),
 KH("microglia", 1792603707338, "V-pilar", "B4", "micróglia", 12, "IO do Kenhub", ["L12", "F20p8", "F2p9"]),
 KH("ependimarias", 1792603707360, "V-pilar", "B4", "células ependimárias", 12, "IO do Kenhub", ["L12", "F5p2", "F20p9", "F27p4"]),

 # ───────── B5 · mielina e condução ─────────
 au("mielina-celulas", "One oligodendrocyte myelinates segments of several axons in the central nervous system, while in <b>nerves</b> each myelin segment of one axon comes from a single {{c1::Schwann cell}}",
    "V-pilar", "B5", "oligodendrócito × Schwann", 13, "lâmina 13, prática, monitoria (questão 13) e P4",
    extra="P4 marks wrong that Schwann cells myelinate part of the spinal cord.",
    itens=["L13", "L14", "F1p17", "F1p20", "F27p3", "F27p6", "F17p6", "F18p6", "F41p178", "F41p187", "F21p154", "F21p160"], organizador=True, lacuna=LAC('"oligodendrocyte several axons Schwann cell one segment"')),
 au("mielina-isolante", "Myelin is many wrapped layers of a membrane rich in {{c1::lipids}}, so it insulates the axon and is <b>dissolved</b> in routine slides, leaving empty spaces",
    "A-aula", "B5", "composição da mielina", 13, "lâmina 13, prática, resumo e Junqueira",
    extra="Its thickness grows with axon diameter but is constant along one axon.",
    itens=["L13", "F1p6", "F1p20", "F2p10", "F41p187", "F17p6"], lacuna=LAC('"myelin lipid membrane layers dissolved"')),
 S(1793889229423, "verde", "B5", "oligodendrócito mieliniza no SNC", 13, "V-pilar: oligodendrócitos no SNC (UC07; P4)", ["L13", "F18p1"]),
 S(1793889229424, "verde", "B5", "oligodendrócito mieliniza muitos axônios", 13, "V-pilar: muitos axônios (UC07; monitoria 13)", ["L13", "F27p3"]),
 S(1795109662128, "azul", "B5", "Schwann vem da crista neural", 13, "A-aula: origem da célula de Schwann", ["L2"]),
 K(1479430438522, "A-aula", "B5", "oligodendrócito predomina na substância branca", 13, "prática (núcleos de glia na branca são oligodendrócitos)", itens=["F1p6", "L15b"], fields_override={"Text": "<div>{{c2::Oligodendrocytes}} are the <i>predominant</i> type of <u>glial cell</u> in {{c1::white}}<b> matter</b></div>"}),
 au("saltatoria", "Myelin is interrupted at the <b>nodes of Ranvier</b>, where alone the membrane depolarizes, so the impulse jumps between them in fast {{c1::saltatory}} conduction",
    "V-pilar", "B5", "condução saltatória", 14, "lâmina 14, prática e monitoria",
    extra="Without myelin conduction is continuous along the whole axon, and slower.",
    itens=["L14", "F1p20", "F27p3", "F21p154"], lacuna=LAC('"saltatory conduction nodes of Ranvier"')),
 S(1793889229436, "verde", "B5", "condução saltatória pelos nódulos", 14, "V-pilar: nódulos de Ranvier e condução saltatória (UC07)", ["L14"]),
 S(1793889229437, "azul", "B5", "canais de sódio nos nódulos", 14, "A-aula: sódio concentrado no nódulo (UC07)", ["L14"]),
 au("amielinica", "In unmyelinated fibers several thin axons sit in folds of one <b>Schwann cell</b> with no spiral wrapping, so they have no {{c1::nodes of Ranvier}}",
    "A-aula", "B5", "fibra amielínica", 14, "prática, Junqueira e Liao",
    extra="The thicker the axon, the more turns of wrapping it gets.",
    itens=["F1p20", "F41p186", "F41p187", "F21p161", "L19b"], lacuna=LAC('"unmyelinated fiber Schwann fold no nodes"')),
 au("mesaxonio", "The paired membranes that link the axon to the surface of its <b>Schwann cell</b>, inner and outer, form the {{c1::mesaxon}}",
    "R-detalhe", "B5", "mesaxônio", 13, "lâmina 13 e Junqueira",
    extra="Every fiber has one, myelinated or not.",
    itens=["L13", "F41p186", "F41p187"], lacuna=LAC('"mesaxon Schwann cell membrane"')),
 au("schmidt", "Cone-shaped clefts in peripheral myelin, where <b>Schwann cytoplasm</b> stayed trapped during wrapping, are the {{c1::Schmidt-Lanterman}} incisures",
    "R-detalhe", "B5", "incisuras de Schmidt-Lanterman", 14, "lâmina 14, Liao e Junqueira",
    extra="Seen with the light microscope along the myelin sheath.",
    itens=["L14", "F21p160", "F41p187"], lacuna=LAC('"Schmidt-Lanterman incisures"')),
 au("satelites", "Small flattened glial cells forming a <b>ring of dark nuclei</b> around each neuron cell body in a ganglion are the {{c1::satellite}} cells",
    "V-pilar", "B5", "células satélites", 15, "lâmina 15, prática, simulado e P4",
    extra="In autonomic ganglia the ring is often incomplete.",
    itens=["L15", "F1p25", "F44p26", "F44p27", "F18p6", "F21p159", "F41p188", "F41p189", "F2p11"], lacuna=LAC('"satellite cells ganglion ring nuclei"')),
 KH("schwann", 1792603707232, "V-pilar", "B5", "célula de Schwann", 13, "IO do Kenhub", ["L13", "F1p21"]),
 KH("nucleo-schwann", 1792603707256, "A-aula", "B5", "núcleo de Schwann", 13, "IO do Kenhub", ["L21", "F1p21"]),
 KH("bainha", 1792603707233, "V-pilar", "B5", "bainha de mielina", 13, "IO do Kenhub", ["L13", "F1p21"]),
 KH("espaco-mielina", 1792603707255, "A-aula", "B5", "espaço da mielina", 13, "IO do Kenhub", ["F2p10"]),
 KH("ranvier", 1792603707234, "V-pilar", "B5", "nódulo de Ranvier", 14, "IO do Kenhub", ["L14", "F1p21", "F27p4"]),
 KH("mielinico", 1792603707045, "A-aula", "B5", "axônio mielínico", 14, "IO do Kenhub", ["L19b", "F20p10"]),
 KH("amielinico", 1792603707257, "A-aula", "B5", "axônio amielínico", 14, "IO do Kenhub", ["L19b"]),
 KH("satelite", 1792603707268, "V-pilar", "B5", "célula satélite", 15, "IO do Kenhub", ["L15", "F18p6", "F44p26"]),

 # ───────── B6 · SNC ─────────
 au("substancias-org", ORG("<b>Central nervous tissue</b> in hematoxylin and eosin:<br><br>Large cells with pale nuclei and big nucleoli, a dotted look: {{c1::gray matter}}<br>Only small glial nuclei in a fibrous, holey background: {{c1::white matter}}"),
    "V-pilar", "B6", "substância cinzenta × branca", 15, "lâmina 15, prática, simulado, monitoria e P4", organizador=True,
    extra="White matter is pale because of myelin, and has no neuron cell bodies.",
    itens=["L15b", "F1p4", "F1p5", "F1p6", "F1p7", "F2p6", "F16p2", "F17p15", "F27p5", "F21p150", "F41p180"], lacuna=LAC('"gray white matter histology nuclei"')),
 au("medula-invertida", ORG("<b>Spinal cord</b> in cross section, the reverse of the brain:<br><br>Inside, H-shaped, with neuron cell bodies: {{c1::gray}} matter<br>Outside, only fibers: {{c1::white}} matter"),
    "V-pilar", "B6", "medula invertida", 18, "lâmina 18, prática, simulado, monitoria (questão 9) e Junqueira",
    extra="The crossbar of the H holds the central canal.",
    itens=["L18", "F1p27", "F1p28", "F1p30", "F27p2", "F27p6", "F2p9", "F41p181", "F5p1"], organizador=True, lacuna=LAC('"spinal cord gray matter inside H shape"')),
 au("cornos", "The anterior horns of the cord's gray matter hold large multipolar {{c1::motor}} neurons, whose axons form the <b>ventral roots</b>",
    "A-aula", "B6", "cornos anteriores", 18, "simulado (questões 3 e 4), prática e Junqueira",
    extra="The posterior horns receive fibers from sensory neurons in the dorsal root ganglia.",
    itens=["F5p1", "F5p4", "F1p30", "F41p181"], lacuna=LAC('"anterior horn motor neurons ventral root"')),
 au("cortex-cerebral", "The <b>cerebral cortex</b> is gray matter arranged in {{c1::six}} layers, and the cerebellar cortex in three",
    "R-detalhe", "B6", "camadas do córtex", 15, "lâminas 15 e 16 e Junqueira",
    extra="Its neurons integrate sensory input and start voluntary movement.",
    itens=["L15b", "L16", "F41p180", "F41p181", "F1p4"], lacuna=LAC('"cerebral cortex six layers"')),
 au("impregnacao", "Hematoxylin and eosin shows only nuclei in nervous tissue, so the shapes of neurons and glia are revealed by {{c1::silver}} <b>impregnation</b>, the Golgi method",
    "A-aula", "B6", "impregnação por prata", 16, "lâmina 16, prática e Junqueira",
    extra="Golgi and Cajal shared the Nobel prize in 1906 for this work, and Luxol fast blue is used for myelin.",
    itens=["L16", "F1p8", "F41p178"], lacuna=LAC('"silver impregnation Golgi neurons glia"')),
 au("cerebelo-org", FIG("hi09-cerebelo.png") + ORG("<b>Cerebellar cortex</b> layers by colored box:<br><br>Red, densely packed tiny neurons: {{c1::granular}} layer<br>Green, one row of large neurons: {{c1::Purkinje}} cell layer<br>Yellow, few cells among large dendrites: {{c1::molecular}} layer"),
    "V-pilar", "B6", "camadas do cerebelo", 17, "lâmina 17, monitoria (questões 2, 12 e 21), resumo e simulado", organizador=True,
    extra="The molecular layer is the outermost, the granular the innermost, over the white matter.",
    itens=["L17", "F27p1", "F27p3", "F27p5", "F2p6", "F2p7", "F44p17", "F44p20", "F20p9", "F41p181"], lacuna=LAC('"cerebellum molecular Purkinje granular layers"')),
 S(1792344676226, "azul", "B6", "camada molecular externa", 17, "A-aula: camada externa do córtex cerebelar (UC07)", ["L17", "F27p3"]),
 S(1792344675723, "azul", "B6", "camada de Purkinje média", 17, "A-aula: camada do meio (UC07; monitoria 2)", ["L17", "F27p1"]),
 S(1792344676724, "azul", "B6", "camada granulosa interna", 17, "A-aula: camada interna (UC07; monitoria 14)", ["L17", "F27p3"]),
 au("purkinje", "Purkinje cells, large neurons with a <b>fan of dendrites</b> in the molecular layer, each receiving up to 200,000 synapses, {{c1::integrate}} the signals of the cerebellum",
    "A-aula", "B6", "célula de Purkinje", 17, "lâmina 17, resumo, monitoria e Junqueira",
    extra="The granular layer neurons, the smallest in the body, relay incoming signals to them.",
    itens=["L17", "F2p3", "F2p7", "F27p6", "F41p181", "F41p174", "F44p16", "F44p24"], lacuna=LAC('"Purkinje cells integrate cerebellum dendrites"')),
 au("liquor", FIG("hi09-plexo.png") + "Folds of pia mater with dilated capillaries (CS, blood capillaries) covered by a simple cuboidal epithelium form the {{c1::choroid plexus}}, which secretes the <b>cerebrospinal fluid</b>",
    "V-pilar", "B6", "plexo coroide e líquor", 19, "lâmina 19, laminário, Liao e Junqueira",
    extra="The fluid returns to the blood through arachnoid villi into the venous sinuses.",
    itens=["L19", "F20p9", "F21p157", "F41p185", "F1p17"], lacuna=LAC('"choroid plexus cerebrospinal fluid secretion"')),
 au("meninges", "From outside in, the meninges are the dura mater, the arachnoid and the {{c1::pia mater}}, the one that clings to the <b>nervous tissue</b>",
    "A-aula", "B6", "meninges", 18, "lâmina 18, Liao e Junqueira",
    extra="Cerebrospinal fluid fills the subarachnoid space, a fluid cushion against trauma.",
    itens=["L18", "F21p158", "F41p182", "F41p184"], organizador=True, lacuna=LAC('"meninges dura arachnoid pia mater"')),
 KH("cinzenta", 1792603707286, "V-pilar", "B6", "substância cinzenta", 15, "IO do Kenhub", ["L15b", "F1p5", "F1p7", "F5p1", "F17p11", "F18p3", "F44p16"]),
 KH("branca", 1792603707287, "V-pilar", "B6", "substância branca", 15, "IO do Kenhub", ["L15b", "F1p27", "F1p28", "F5p1", "F17p11", "F18p3", "F20p8"]),
 KH("cortex", 1792603707290, "A-aula", "B6", "córtex cerebral", 16, "IO do Kenhub", ["L16"]),
 KH("piramidais", 1792603707289, "R-detalhe", "B6", "células piramidais", 16, "IO do Kenhub", ["L16"]),
 KH("molecular", 1792603707306, "V-pilar", "B6", "camada molecular", 17, "IO do Kenhub", ["L17", "F20p9", "F44p20"]),
 KH("purkinje-camada", 1792603707307, "V-pilar", "B6", "camada de Purkinje", 17, "IO do Kenhub", ["L17", "F44p20"]),
 KH("purkinje", 1792603707312, "V-pilar", "B6", "células de Purkinje", 17, "IO do Kenhub", ["L17", "F44p15", "F44p25", "F44p16", "F44p24", "F20p9"]),
 KH("granulosa", 1792603707305, "V-pilar", "B6", "camada granulosa", 17, "IO do Kenhub", ["L17", "F44p20"]),
 KH("canal", 1792603707353, "V-pilar", "B6", "canal central", 18, "IO do Kenhub", ["L18", "F5p2", "F1p29", "F20p9"]),
 KH("corno-anterior", 1792603707355, "A-aula", "B6", "corno anterior", 18, "IO do Kenhub", ["L18", "F5p1"]),
 KH("corno-posterior", 1792603707350, "A-aula", "B6", "corno posterior", 18, "IO do Kenhub", ["L18", "F5p1"]),
 KH("neuronio-motor", 1792603707361, "A-aula", "B6", "neurônio motor", 18, "IO do Kenhub", ["L18", "F1p30"]),
 KH("pia", 1792603707345, "R-detalhe", "B6", "pia-máter", 18, "IO do Kenhub", ["L18"]),
 KH("aracnoide", 1792603707354, "R-detalhe", "B6", "aracnoide", 18, "IO do Kenhub", ["L18"]),
 KH("dura", 1792603707347, "R-detalhe", "B6", "dura-máter", 18, "IO do Kenhub", ["L18"]),
 KH("subaracnoideo", 1792603707309, "R-detalhe", "B6", "espaço subaracnóideo", 19, "IO do Kenhub", ["L19"]),

 # ───────── B7 · SNP ─────────
 au("fibra-nervosa", "A nerve fiber is an axon with its <b>sheaths</b>, and in the central nervous system the enveloping cell is the {{c1::oligodendrocyte}}",
    "A-aula", "B7", "fibra nervosa", 19, "lâmina 19 e Junqueira",
    extra="In peripheral nerves it is the Schwann cell.",
    itens=["L19b", "F41p186"], lacuna=LAC('"nerve fiber axon sheaths oligodendrocyte"')),
 au("envoltorios-org", ORG("<b>Nerve sheaths</b> by what each one wraps:<br><br>The whole nerve, dense connective tissue: {{c1::epineurium}}<br>Each fascicle, flattened cells: {{c1::perineurium}}<br>Each fiber, reticular fibers: {{c1::endoneurium}}"),
    "V-pilar", "B7", "envoltórios do nervo", 20, "lâminas 20 e 21, prática, simulado (questão 10), monitoria e Junqueira", organizador=True,
    extra="Epineurium is mostly type I collagen and endoneurium type III, made by Schwann cells.",
    itens=["L20", "L21", "F1p22", "F1p23", "F5p3", "F5p4", "F27p1", "F27p3", "F27p4", "F27p6", "F2p4", "F44p22", "F44p23", "F21p162", "F41p187", "F20p10"], lacuna=LAC('"epineurium perineurium endoneurium"')),
 au("perineuro-barreira", "Perineurial cells are joined by <b>occluding junctions</b>, so the sheath around each fascicle acts as a {{c1::barrier}} to many macromolecules",
    "V-pilar", "B7", "perineuro como barreira", 20, "prática, Liao e Junqueira",
    extra="It protects the axons against harmful agents.",
    itens=["F1p22", "F21p162", "F41p187", "L20"], lacuna=LAC('"perineurium occluding junctions barrier"')),
 S(1792265021492, "azul", "B7", "perineuro envolve o fascículo", 20, "A-aula: perineuro (UC07)", ["L20"]),
 S(1792265021741, "azul", "B7", "endoneuro envolve a fibra", 20, "A-aula: endoneuro (UC07)", ["L20"]),
 au("nervo-misto", "Most nerves carry both afferent and efferent fibers, myelinated and unmyelinated, and are therefore called {{c1::mixed}} <b>nerves</b>",
    "A-aula", "B7", "nervo misto", 20, "lâmina 20 e Junqueira",
    extra="Nerves are whitish because of their myelin and collagen.",
    itens=["L20", "F41p187"], lacuna=LAC('"mixed nerve afferent efferent fibers"')),
 au("nervo-longitudinal", "In a longitudinal section a myelinated nerve looks <b>lace-like</b>, because the myelin dissolved, and can be mistaken for smooth muscle or {{c1::dense}} regular connective tissue",
    "R-detalhe", "B7", "nervo em corte longitudinal", 21, "resumo",
    extra="Nodes of Ranvier show as narrowings between two Schwann cells.",
    itens=["F2p11", "L21"], lacuna=LAC('"longitudinal nerve lace-like confused smooth muscle"')),
 au("ganglios", "Sensory ganglia hold large pseudounipolar neurons inside a full ring of satellite cells, while <b>autonomic ganglia</b> have {{c1::multipolar}} neurons",
    "A-aula", "B7", "gânglios sensitivos × autônomos", 21, "lâmina 21, prática e Junqueira",
    extra="Some autonomic ganglia lie inside organ walls, such as the gut, without a capsule.",
    itens=["L21", "F1p24", "F41p188", "F41p189"], lacuna=LAC('"sensory ganglion pseudounipolar autonomic multipolar"')),
 K(1484101511581, "A-aula", "B7", "cromatólise: Nissl disperso", 21, "Liao e Junqueira (resposta à lesão)", itens=["F21p163", "F41p193"]),
 K(1484101508761, "A-aula", "B7", "cromatólise: núcleo na periferia", 21, "Junqueira (núcleo deslocado)", itens=["F41p193"]),
 K(1484101503807, "A-aula", "B7", "cromatólise: mais síntese de proteína", 21, "Liao (mais retículo para reparar)", itens=["F21p163"], fields_override={"Text": "<div>Changes associated with <b>chromatolysis</b> reflect <u>increased</u> {{c1::protein}} <b>synthesis</b> in an effort to repair the damaged axon</div>"}),
 K(1479430649767, "R-detalhe", "B7", "lesão perto do corpo mata o neurônio", 21, "Junqueira (o pericário é o centro trófico)", itens=["F41p193"]),
 S(1793966747238, "azul", "B7", "degeneração walleriana distal", 21, "A-aula: degeneração do coto distal (UC07)", ["F21p164", "F41p193"]),
 K(1479430664554, "A-aula", "B7", "axônios do SNP regeneram", 21, "Liao e Junqueira (o SNP regenera)", itens=["F21p163", "F21p164", "F41p193"], fields_override={"Text": "<div><b>Axons</b> that are <u>myelinated</u> by {{c1::Schwann cells}} have the potential to <b>regenerate</b> following injury </div>"}),
 K(1479430673149, "A-aula", "B7", "axônios do SNC não regeneram", 21, "Liao (o SNC dificilmente regenera)", itens=["F21p163"], fields_override={"Text": "<div>Axons that are <u>myelinated</u> by {{c1::oligodendrocytes}} <i><u>do not</u></i> have the potential to <b>regenerate</b> following injury</div>"}),
 au("terminacoes", "Nerve endings are either sensory, acting as {{c1::receptors}}, or <b>motor</b>, such as the endings on muscle fibers",
    "A-aula", "B7", "terminações nervosas", 22, "lâmina 22",
    extra="Sensory endings start the afferent path and motor endings close the efferent one.",
    itens=["L22"], lacuna=LAC('"nerve endings sensory receptors motor"')),
 KH("fibras", 1792603707245, "A-aula", "B7", "fibras nervosas", 19, "IO do Kenhub", ["L19b", "F2p10"]),
 KH("nervo-transversal", 1792603707248, "A-aula", "B7", "nervo em corte transversal", 21, "IO do Kenhub", ["L21", "F2p10", "F20p10"]),
 KH("nervo-longitudinal", 1792603707247, "A-aula", "B7", "nervo em corte longitudinal", 21, "IO do Kenhub", ["L21", "F2p11"]),
 KH("epineuro", 1792603707250, "V-pilar", "B7", "epineuro", 20, "IO do Kenhub", ["L20", "F5p4", "F1p22", "F5p3", "F44p22", "F44p23"]),
 KH("perineuro", 1792603707249, "V-pilar", "B7", "perineuro", 20, "IO do Kenhub", ["L20", "F1p23", "F5p3", "F44p22"]),
 KH("endoneuro", 1792603707251, "V-pilar", "B7", "endoneuro", 20, "IO do Kenhub", ["L20", "F5p3"]),
 KH("fasciculo", 1792603707254, "A-aula", "B7", "fascículo nervoso", 21, "IO do Kenhub", ["L21"]),
 KH("celula-ganglionar", 1792603707263, "A-aula", "B7", "célula ganglionar", 21, "IO do Kenhub", ["L21", "F1p25", "F44p21", "F44p27"], fields_override={"Nome EN": "Ganglion cell"}),
 KH("corpo-ganglionar", 1792603707262, "R-detalhe", "B7", "corpo da célula ganglionar", 21, "IO do Kenhub", ["F1p25"]),
 KH("ganglio-parassimpatico", 1792603707265, "R-detalhe", "B7", "gânglio parassimpático", 21, "IO do Kenhub", ["L21"]),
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
 "gliose": "ganho: o card associado diz que os astrócitos fazem a gliose; este explica por que ela ocorre (neurônio não se divide)",
 "satelites": "ganho: o organizador da glia periférica nomeia a função; este reconhece a célula pelo anel de núcleos (P4 em imagem)",
 "mielina-celulas": "ganho: o organizador da glia periférica dá a função; este contrasta oligodendrócito e Schwann (monitoria questão 13 e P4)",
 "perineuro-barreira": "ganho: o organizador cobra o que cada envoltório envolve; este cobra por que o perineuro é barreira",
 "medula-invertida": "ganho: o outro organizador reconhece as substâncias pelas células; este cobra a posição invertida na medula",
 "bhe": "ganho: as cópias associadas cobram cada componente isolado; este junta os três, como a P4 cobra",
 "ak1479430649767": "ganho: o autoral pseudounipolar cobra que o sinal não atravessa o corpo celular; este AnKing cobra que a lesão perto do corpo celular mata o neurônio",
 "pseudounipolar_": "ganho: o AnKing cobra que a lesão perto do corpo celular mata o neurônio; este cobra que o sinal sensitivo não atravessa o corpo celular",
 "fibra-nervosa": "ganho: o organizador da glia do SNC dá a mielina; este define fibra nervosa e a célula envoltória central",
}
DUPLICACAO.pop("pseudounipolar_", None)
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {
 "hi09-astrocitos.png": "monitoria questão 20: dois astrócitos impregnados pela prata, 1 fibroso (prolongamentos longos e finos) e 2 protoplasmático (curtos e muito ramificados)",
 "hi09-cerebelo.png": "monitoria questão 21: córtex cerebelar em HE com caixas vermelha (granulosa), verde (Purkinje) e amarela (molecular)",
 "hi09-plexo.png": "Junqueira figura 9.23: plexo coroide em HE, capilares (CS) e epitélio cúbico, recortado sem a legenda",
}
REVISAO = {}
ESCOPO = {"objetivo": "Tecido nervoso: neurônio (pericário com Nissl, dendritos e espinhas, axônio, cone de implantação e transporte), tipos de neurônio, sinapse química, glia do SNC e do SNP, barreira hematoencefálica, mielina e condução, substâncias branca e cinzenta, córtex, cerebelo, medula, meninges e líquor, nervo e gânglios.",
          "centrais": [["neurônio", "nissl", "cone-implantacao", "tipos-org"], ["glia", "glia-snc-org", "glia-snp-org", "bhe"], ["mielina", "mielina-celulas", "saltatoria"], ["órgãos", "substancias-org", "cerebelo-org", "envoltorios-org"]],
          "exemplos": ["raiva pelo transporte retrógrado", "anestésico local nos canais de sódio", "gliose"], "outras_aulas": ["neuroanatomia e neurofisiologia (UC07)", "placa motora (aula 07)"]}
ESCOPO["centrais"].append(["núcleo verde: características e reconhecimento cobrados em prova", *_VERDES])
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
